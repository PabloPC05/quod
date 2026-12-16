> Using Galicia_isd_donation_and_donor_irpf
> Using Isd_transfer_and_taxable_event
> Using Isd_donation_taxpayer
> Using Capital_gains_rules

# Test del Oracle — calificación de la donación, hecho imponible y ganancia del donante (Galicia, 2026)

Los esperados se deducen a mano del texto fijado en
`sources/` —Código Civil arts. 618, 619, 620, 622, 623 y 625 (`sources/aux/2026/BOE-A-1889-4763.md`);
Ley 29/1987 arts. 3, 4, 5 y 20.6 (`sources/isd_29_1987/2026/BOE-A-1987-28141.md`); Ley 35/2006
arts. 33.1, 33.3.b), 33.3.c), 34.1.a) y 36 (`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`)— y de
las reglas publicadas de `Capital_gains_rules.CapitalGainOrLoss`, `Isd_transfer_and_taxable_event` e
`Isd_donation_taxpayer`. Todos los datos son **sintéticos**; ninguna cifra corresponde a personas
reales ni se presenta ante la AEAT.

**Qué acredita este fichero y qué no.** Acredita que los esperados de sus casos 1 a 13 se derivan
del BOE fijado y del contrato declarado en la `catala-metadata` del módulo, no de las definiciones de
su implementación; del caso 14 solo acredita que su vector es el mismo que el del test del Coder.
No acredita una redacción ciega anterior al módulo: el módulo y este fichero entraron en el
repositorio en el mismo commit (`a8e5d957`), así que la separación es de contrato y no de
cronología, y la aceptación por un auditor independiente sigue pendiente (`AGENTS.md` §2 y §5.2).
El caso 14 lo añadió el integrador en la corrección posterior a la auditoría, no el rol Oracle: no
es una derivación independiente y espera una pasada ciega (ver «Límites de este fichero»).

## Convenciones de cálculo (las mismas en los catorce casos)

- **Ganancia del donante (art. 36 LIRPF).** La invoca el adaptador con título de transmisión
  lucrativo y transmisión existente, así que en `CapitalGainOrLoss`:
  `real_transmission_amount = Money.min of isd_transmission_value, normal_market_value` (art. 36,
  «sin que puedan exceder del valor de mercado»), `transmission_value_floor = normal_market_value`
  (art. 35.2, párrafo segundo; las salidas del suelo del art. 37.1.a y b exigen título **oneroso** y
  no operan aquí) y `transmission_value = max(real_transmission_amount, normal_market_value) −
  transmission_expenses_and_taxes`. Por eso **en todos los casos con importe se fija
  `isd_transmission_value = normal_market_value`**: con esa igualdad el valor de transmisión es el
  mismo sea cual sea la vía de la que lo tome el adaptador.
- **Valor de adquisición.** `acquisition_value = real_acquisition_amount +
  investment_and_improvement_costs + acquisition_expenses_and_taxes − amortizations`, con
  `real_acquisition_amount = acquisition_amount` si el título es `Onerous` y
  `= Money.min of isd_acquisition_value, acquisition_market_value` si es `Lucrative` (art. 36).
  Salvo en el caso 6 —que discrimina el tope de mercado del art. 36— las tres entradas de
  adquisición se fijan de modo que **las dos ramas del título den el mismo número**.
- **Ganancia = valor de transmisión − valor de adquisición** (art. 34.1.a).
- **`asset_kind`.** `OtherAsset` en todos los casos: el art. 37.1.a y b solo valoran la transmisión
  **onerosa** de valores, de modo que con transmisión lucrativa el tipo de bien no puede mover el
  importe del art. 36.
- **`transmission_amount`** (precio) es `$0.00` en las entregas gratuitas: el art. 36 no lo usa
  cuando el título es lucrativo.
- **Puerta del perceptor (art. 3.1.b) ISD).** `isd_donation_scope_applies` es el hecho imponible
  del art. 3.1.b) ISD con hechos coherentes del perceptor: `true` en
  {`LucrativeInterVivos`, `RemuneratoryInterVivos`, `OtherGratuitousInterVivos`} y **exactamente
  una** de `recipient_is_physical_person` / `recipient_is_legal_person` verdadera. `donee_taxpayer`,
  `donee_obligation_to_pay_tax` y `donee_presumed_taxable_base` solo existen dentro de esa puerta;
  fuera de ella son `Absent`, `false` y `Absent`. `civil_code_donation_scope_applies` sigue midiendo
  solo los arts. 618 y 619 CC y **no** es la puerta.
- **Sujeto pasivo dentro de la puerta.** Art. 5 ISD, chapeau: «cuando sean personas físicas», b)
  «el donatario o **el favorecido** por ellas». Con persona jurídica, art. 3.2 ISD: el incremento no
  está sujeto y no hay contribuyente que publicar.

## Caso 1. Donación del art. 618 con ganancia del donante

```catala
#[test]
declaration scope Test_Oracle_Donacion_618_Con_Ganancia:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Donacion_618_Con_Ganancia:
  # Art. 618 CC: liberalidad acreditada y disposición gratuita aceptada por el donatario.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  # Art. 3.1.b) ISD: no hay contraprestación, la entrega es «a título gratuito».
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  # Art. 5 ISD, chapeau: el favorecido es persona física; art. 3.2 ISD: no es persona jurídica.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  # Art. 4 ISD: sin presunción (los dos hechos del 4.1 y el del 4.2 se niegan).
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.independent_parties_price_evidence equals false
  # Valor de los bienes transmitidos (art. 9.1.b ISD): 200.000,00.
  definition result.transferred_assets_and_rights_value equals $200,000.00
  # Art. 35.1.a): el donante adquirió a título oneroso por 120.000,00.
  definition result.acquisition_amount equals $120,000.00
  # Art. 36, rama lucrativa (no operativa con título oneroso): mismo importe, por neutralidad.
  definition result.isd_acquisition_value equals $120,000.00
  definition result.acquisition_market_value equals $250,000.00
  # Art. 35.1.b): 10.000,00 de mejoras y 5.000,00 de gastos y tributos de la adquisición.
  definition result.investment_and_improvement_costs equals $10,000.00
  definition result.acquisition_expenses_and_taxes equals $5,000.00
  # Art. 35.1.b), párrafo segundo: 5.000,00 de amortizaciones minoran el valor de adquisición.
  definition result.amortizations equals $5,000.00
  # Art. 36: la donación no tiene precio; el valor real es el del ISD.
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $200,000.00
  definition result.normal_market_value equals $200,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  # Arts. 618 CC y 3.1.b) ISD: donación pura y simple, con aceptación.
  assertion result.transfer_nature = LucrativeInterVivos
  # CC 618 y 623: es donación de los arts. 618 o 619, así que el ámbito civil se abre.
  assertion result.civil_code_donation_scope_applies = true
  # Art. 3.1.b) ISD: naturaleza gratuita «inter vivos» y un único hecho del perceptor (persona
  # física), luego el hecho imponible de la donación queda abierto.
  assertion result.isd_donation_scope_applies = true
  # CC 619 in fine: no hay deuda exigible que saque la entrega del ámbito de la donación.
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Arts. 33.1 y 36 LIRPF: transmisión lucrativa y bienes que no son del art. 20.6 ISD.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # Adquisición 120.000,00 + 10.000,00 + 5.000,00 − 5.000,00 = 130.000,00; transmisión
  # 200.000,00 − 0,00 = 200.000,00; art. 34.1.a): 200.000,00 − 130.000,00 = 70.000,00.
  assertion result.donor_capital_gain_or_loss = Present content $70,000.00
  # Art. 5.b) ISD: el donatario persona física es el contribuyente.
  assertion result.donee_taxpayer = Present content DoneeOrFavouredParty
  # Art. 5.b) ISD, chapeau «cuando sean personas físicas»: hay donatario y está obligado al pago.
  assertion result.donee_obligation_to_pay_tax = true
  # Art. 4 ISD: sin presunción no hay base presumida; Absent, no $0.00.
  assertion result.donee_presumed_taxable_base = Absent
```

## Caso 2. Donación del art. 618 con pérdida del donante: −1.234,56

```catala
#[test]
declaration scope Test_Oracle_Donacion_618_Con_Perdida:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Donacion_618_Con_Perdida:
  # Art. 618 CC: donación acreditada y aceptada.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.independent_parties_price_evidence equals false
  # 98.765,44 de bienes y derechos transmitidos.
  definition result.transferred_assets_and_rights_value equals $98,765.44
  # Art. 35.1.a): el donante había adquirido por 100.000,00.
  definition result.acquisition_amount equals $100,000.00
  definition result.isd_acquisition_value equals $100,000.00
  definition result.acquisition_market_value equals $150,000.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  # Art. 36: valor del ISD = valor de mercado = 98.765,44 (< valor de adquisición: pérdida).
  definition result.isd_transmission_value equals $98,765.44
  definition result.normal_market_value equals $98,765.44
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  # Art. 618 CC: es donación aunque el donante pierda.
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.civil_code_donation_scope_applies = true
  # Art. 3.1.b) ISD: entrega gratuita y un único hecho del perceptor.
  assertion result.isd_donation_scope_applies = true
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Art. 33.1 LIRPF: la pérdida patrimonial también es variación relevante, no solo la ganancia.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # Art. 34.1.a): 98.765,44 − (100.000,00 + 0,00 + 0,00 − 0,00) = −1.234,56. El signo se conserva:
  # la pérdida se publica con su menos y no se recorta a cero.
  assertion result.donor_capital_gain_or_loss = Present content -$1,234.56
  # Art. 5.b) ISD: donatario persona física.
  assertion result.donee_taxpayer = Present content DoneeOrFavouredParty
  assertion result.donee_obligation_to_pay_tax = true
  # Art. 4 ISD: no hay presunción, luego no hay base presumida.
  assertion result.donee_presumed_taxable_base = Absent
```

## Caso 3. Donación remuneratoria del art. 619 (méritos o servicios sin deuda exigible)

```catala
#[test]
declaration scope Test_Oracle_Donacion_Remuneratoria_619:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Donacion_Remuneratoria_619:
  # Art. 619 CC: la donación por méritos o servicios prestados no exige liberalidad, pero sí
  # aceptación (arts. 622 y 623 CC).
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  # Art. 619 CC, «siempre que no constituyan deudas exigibles»: no hay deuda exigible.
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.independent_parties_price_evidence equals false
  # 30.000,00 de bienes y derechos transmitidos.
  definition result.transferred_assets_and_rights_value equals $30,000.00
  # Art. 36 LIRPF: el donante había adquirido a título lucrativo; valor del ISD 5.000,00, tope de
  # mercado 8.000,00 → 5.000,00. El importe oneroso se deja igual para que la expectativa no dependa
  # de la rama del título de adquisición.
  definition result.acquisition_amount equals $5,000.00
  definition result.isd_acquisition_value equals $5,000.00
  definition result.acquisition_market_value equals $8,000.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  # Art. 36: valor del ISD = valor de mercado = 30.000,00.
  definition result.isd_transmission_value equals $30,000.00
  definition result.normal_market_value equals $30,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Lucrative
  # Art. 619 CC, primera parte: «Es también donación» la de méritos o servicios no exigibles.
  assertion result.transfer_nature = RemuneratoryInterVivos
  # Arts. 618 y 619 CC: la remuneratoria es donación del Código Civil.
  assertion result.civil_code_donation_scope_applies = true
  # Art. 3.1.b) ISD: la donación remuneratoria es tan hecho imponible como la del art. 618, y el
  # perceptor es persona física y no jurídica.
  assertion result.isd_donation_scope_applies = true
  # Art. 619 CC in fine: la retribución encubierta es la otra rama, la de la deuda exigible.
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Art. 33.1 LIRPF: la donación remuneratoria es transmisión lucrativa igual que la del art. 618.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # Adquisición 5.000,00 (mín. de 5.000,00 y 8.000,00, art. 36); transmisión 30.000,00 − 0,00;
  # art. 34.1.a): 30.000,00 − 5.000,00 = 25.000,00.
  assertion result.donor_capital_gain_or_loss = Present content $25,000.00
  # Art. 5.b) ISD: el donatario o favorecido persona física.
  assertion result.donee_taxpayer = Present content DoneeOrFavouredParty
  assertion result.donee_obligation_to_pay_tax = true
  # Art. 4 ISD: sin presunción, sin base presumida.
  assertion result.donee_presumed_taxable_base = Absent
```

## Caso 4. Retribución encubierta: méritos o servicios que SÍ son deuda exigible

```catala
#[test]
declaration scope Test_Oracle_Retribucion_Encubierta:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Retribucion_Encubierta:
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  # Art. 619 CC, «siempre que no constituyan deudas exigibles»: aquí la deuda es exigible.
  definition result.service_constitutes_payable_debt equals true
  definition result.donee_bears_charge_below_value equals false
  # La deuda exigible describe la entrega con más precisión que la contraprestación genérica.
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  # Hechos del perceptor coherentes a propósito: el cierre de la puerta no puede depender de ellos.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  # Art. 4.2 ISD: se afirma la representación del ascendiente para probar que ni la presunción del
  # 4.2 rescata la sujeción de una entrega que no es hecho imponible de la donación.
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.independent_parties_price_evidence equals false
  # 45.000,00 pagados por los servicios prestados.
  definition result.transferred_assets_and_rights_value equals $45,000.00
  definition result.acquisition_amount equals $45,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $45,000.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $45,000.00
  definition result.isd_transmission_value equals $45,000.00
  definition result.normal_market_value equals $45,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  # Art. 619 CC in fine y art. 3.1.b) ISD: pagar una deuda exigible no es donación ni negocio gratuito.
  assertion result.transfer_nature = PayableServicePayment
  # CC 618 y 619: no es donación del Código Civil.
  assertion result.civil_code_donation_scope_applies = false
  # Art. 3.1.b) ISD: la naturaleza queda fuera del hecho imponible de la donación aunque haya
  # contraprestación, aceptación, persona física y hechos del art. 4.2 afirmados.
  assertion result.isd_donation_scope_applies = false
  # Art. 619 CC in fine: es exactamente la retribución encubierta que queda fuera del ámbito.
  assertion result.hidden_remuneration_outside_donation_scope = true
  # Art. 33.1 LIRPF: no hay alteración lucrativa, luego el donante no tiene ganancia por esta vía.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
  # Coherencia con la salida anterior: sin sujeto en el IRPF la ganancia no se publica.
  assertion result.donor_capital_gain_or_loss = Absent
  # Art. 5.b) ISD: fuera de la puerta no se publica sujeto pasivo alguno.
  assertion result.donee_taxpayer = Absent
  # Art. 5.b) ISD: la obligación del donatario no nace fuera del hecho imponible de la donación.
  assertion result.donee_obligation_to_pay_tax = false
  # Art. 4.2 ISD: la presunción se afirma como hecho, pero no cuantifica una entrega no gratuita.
  assertion result.donee_presumed_taxable_base = Absent
```

## Caso 5. Venta onerosa: fuera del hecho imponible de la donación

```catala
#[test]
declaration scope Test_Oracle_Venta_Onerosa_Donacion:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Venta_Onerosa_Donacion:
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  # Art. 3.1.b) ISD: hay contraprestación, la entrega no es «a título gratuito».
  definition result.onerous_consideration_paid equals true
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.independent_parties_price_evidence equals false
  definition result.transferred_assets_and_rights_value equals $150,000.00
  definition result.acquisition_amount equals $100,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $150,000.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $150,000.00
  # Art. 3.1.b) ISD: sin donación no hay valor del Impuesto sobre Sucesiones y Donaciones.
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $150,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  # Art. 3.1.b) ISD: la contraprestación onerosa publica la naturaleza onerosa.
  assertion result.transfer_nature = OnerousTransmission
  # CC 618 y 619: una venta no es donación del Código Civil.
  assertion result.civil_code_donation_scope_applies = false
  # Art. 3.1.b) ISD: el hecho imponible exige gratuidad; con precio no hay puerta que abrir.
  assertion result.isd_donation_scope_applies = false
  # Art. 619 CC in fine: tampoco es una retribución por deuda exigible.
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Art. 33.1 LIRPF: la alteración onerosa no es la ganancia lucrativa del art. 36.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
  # Sin actor del IRPF por esta vía, la ganancia no se publica.
  assertion result.donor_capital_gain_or_loss = Absent
  # Art. 5.b) ISD: no hay donatario en una compraventa.
  assertion result.donee_taxpayer = Absent
  assertion result.donee_obligation_to_pay_tax = false
  # Art. 4 ISD: sin transmisión lucrativa no hay presunción ni base presumida.
  assertion result.donee_presumed_taxable_base = Absent
```

## Caso 6. Negocio gratuito residual del art. 3.1.b) ISD: el favorecido sí está obligado al pago

```catala
#[test]
declaration scope Test_Oracle_Gratuito_Residual_3_1_b:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Gratuito_Residual_3_1_b:
  # Art. 618 CC: la liberalidad NO se acredita.
  definition result.liberality_proven equals false
  # Art. 623 CC: la aceptación tampoco se acredita.
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  # Art. 3.1.b) ISD: la entrega es gratuita (no hay contraprestación) y esa es la única condición
  # de la cláusula residual.
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  # Art. 5 ISD: el perceptor es persona física (el «favorecido» de la letra b) y no una sociedad).
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.independent_parties_price_evidence equals false
  # 50.000,00 de bienes y derechos transmitidos.
  definition result.transferred_assets_and_rights_value equals $50,000.00
  # Art. 36 LIRPF: el donante adquirió a título lucrativo por 60.000,00 (valor del ISD), pero el
  # art. 36 prohíbe exceder el valor de mercado: 60.000,00 > 20.000,00 → valor de adquisición
  # 20.000,00. El importe oneroso coincide con ese mínimo (20.000,00), de modo que la expectativa
  # solo se rompe si el adaptador ignora el tope de mercado del art. 36.
  definition result.acquisition_amount equals $20,000.00
  definition result.isd_acquisition_value equals $60,000.00
  definition result.acquisition_market_value equals $20,000.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  # Art. 36: valor del ISD = valor de mercado = 50.000,00.
  definition result.isd_transmission_value equals $50,000.00
  definition result.normal_market_value equals $50,000.00
  # Art. 35.2, párrafo primero: 750,00 de gastos satisfechos por el transmitente.
  definition result.transmission_expenses_and_taxes equals $750.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Lucrative
  # Art. 3.1.b) ISD: sin liberalidad ni aceptación no se publica la donación del art. 618 ni la del
  # art. 619, sino la cláusula residual de los negocios gratuitos «inter vivos».
  assertion result.transfer_nature = OtherGratuitousInterVivos
  # CC 618 y 619: no es donación del Código Civil, y por eso el ámbito civil está cerrado.
  assertion result.civil_code_donation_scope_applies = false
  # Art. 3.1.b) ISD: la puerta NO es la calificación civil sino la gratuidad «inter vivos», de modo
  # que aquí se abre aunque sea un negocio gratuito residual.
  assertion result.isd_donation_scope_applies = true
  # Art. 619 CC in fine: tampoco es retribución de una deuda exigible.
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Arts. 33.1 y 36 LIRPF: la entrega gratuita también es transmisión lucrativa, aunque no sea
  # donación civil, y el donante tiene ganancia.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # Adquisición mín.(60.000,00; 20.000,00) = 20.000,00; transmisión 50.000,00 − 750,00 = 49.250,00;
  # art. 34.1.a): 49.250,00 − 20.000,00 = 29.250,00.
  assertion result.donor_capital_gain_or_loss = Present content $29,250.00
  # Art. 5.b) ISD: «En las donaciones y demás transmisiones lucrativas «inter vivos» equiparables,
  # el donatario o el favorecido por ellas». Este negocio del art. 3.1.b) es una transmisión
  # lucrativa «inter vivos» equiparable y el perceptor es su favorecido: se publica el sujeto pasivo.
  assertion result.donee_taxpayer = Present content DoneeOrFavouredParty
  # Art. 5.b) ISD, chapeau «cuando sean personas físicas»: el favorecido persona física está obligado
  # al pago aunque la entrega no sea donación del Código Civil. El precepto no exige calificación
  # civil, solo sujeción al art. 3.1 y personalidad física.
  assertion result.donee_obligation_to_pay_tax = true
  # Art. 4 ISD: no se invoca presunción alguna, luego no hay base presumida que publicar.
  assertion result.donee_presumed_taxable_base = Absent
```

## Caso 7. Donación de bienes del art. 20.6 ISD: sin ganancia del donante

```catala
#[test]
declaration scope Test_Oracle_Articulo_20_6_Sin_Ganancia:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Articulo_20_6_Sin_Ganancia:
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  # Art. 33.3.c) LIRPF: la donación recae sobre empresas o participaciones del art. 20.6 ISD.
  definition result.assets_covered_by_article_20_6 equals true
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.independent_parties_price_evidence equals false
  # 120.000,00 de bienes y derechos transmitidos.
  definition result.transferred_assets_and_rights_value equals $120,000.00
  definition result.acquisition_amount equals $80,000.00
  definition result.isd_acquisition_value equals $80,000.00
  definition result.acquisition_market_value equals $100,000.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  # 120.000,00 − 80.000,00 = 40.000,00 de ganancia que el art. 33.3.c) LIRPF deja sin gravar.
  definition result.isd_transmission_value equals $120,000.00
  definition result.normal_market_value equals $120,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  # Art. 618 CC: sigue siendo una donación del Código Civil; el art. 20.6 ISD solo reduce la base.
  assertion result.transfer_nature = LucrativeInterVivos
  # CC 618: la calificación civil no la altera la reducción del art. 20.6 ISD.
  assertion result.civil_code_donation_scope_applies = true
  # Art. 3.1.b) ISD: sigue siendo una donación sujeta; el art. 20.6 ISD minora la base imponible,
  # no cierra el hecho imponible.
  assertion result.isd_donation_scope_applies = true
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Art. 33.3.c) LIRPF: «no existe ganancia o pérdida patrimonial» en estas transmisiones.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
  # Coherencia: apagada la sujeción, no se publica importe alguno (ni siquiera 40.000,00).
  assertion result.donor_capital_gain_or_loss = Absent
  # Art. 5.b) ISD: el donatario persona física sigue obligado al pago del ISD.
  assertion result.donee_taxpayer = Present content DoneeOrFavouredParty
  assertion result.donee_obligation_to_pay_tax = true
  # Art. 4 ISD: sin presunción no hay base presumida.
  assertion result.donee_presumed_taxable_base = Absent
```

## Caso 8. Adquirente persona jurídica: no sujeción del art. 3.2 ISD y sin base consumible

```catala
#[test]
declaration scope Test_Oracle_Donatario_Persona_Juridica:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Donatario_Persona_Juridica:
  # Art. 618 CC: hay liberalidad y aceptación, así que la entrega es donación civil.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  # Art. 3.2 ISD: el adquirente es persona jurídica; el hecho es explícito y no el reverso del
  # hecho de persona física, que aquí se niega.
  definition result.recipient_is_physical_person equals false
  definition result.recipient_is_legal_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  # Art. 4.2 ISD: se afirma la presunción para que la ausencia de base no sea la del silencio.
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.independent_parties_price_evidence equals false
  # 75.000,00 de bienes y derechos transmitidos: el importe existe, pero no es base consumible.
  definition result.transferred_assets_and_rights_value equals $75,000.00
  definition result.acquisition_amount equals $25,000.00
  definition result.isd_acquisition_value equals $25,000.00
  definition result.acquisition_market_value equals $100,000.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $75,000.00
  definition result.normal_market_value equals $75,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  # Art. 3.1.b) ISD y CC 618: la naturaleza de la entrega no cambia porque el donatario sea sociedad.
  assertion result.transfer_nature = LucrativeInterVivos
  # CC 618: la calificación civil no depende de la personalidad del donatario.
  assertion result.civil_code_donation_scope_applies = true
  # Art. 3.1.b) ISD: la gratuidad «inter vivos» existe y los hechos del perceptor son coherentes
  # (persona jurídica y no persona física), así que la puerta de la donación se abre; la no sujeción
  # del art. 3.2 se publica después, en el sujeto pasivo.
  assertion result.isd_donation_scope_applies = true
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Arts. 33.1 y 36 LIRPF: la ganancia es del donante persona física y no depende del donatario;
  # el art. 3.2 ISD solo excluye al adquirente del ISD.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # Art. 34.1.a): 75.000,00 − 25.000,00 = 50.000,00.
  assertion result.donor_capital_gain_or_loss = Present content $50,000.00
  # Art. 3.2 ISD: no hay contribuyente del art. 5; se publica la no sujeción, no una categoría falsa.
  assertion result.donee_taxpayer = Present content LegalEntityNotSubjectArticle3Two
  # Art. 5 ISD, chapeau «cuando sean personas físicas» y art. 3.2: con persona jurídica no hay
  # obligación de pago por este impuesto.
  assertion result.donee_obligation_to_pay_tax = false
  # Art. 4.2 ISD: la presunción se cuantifica «a favor de éstos», los descendientes menores; un
  # incremento obtenido por persona jurídica «no está sujeto» (art. 3.2) y no tiene base consumible.
  # El valor transmitido de 75.000,00 no se publica.
  assertion result.donee_presumed_taxable_base = Absent
```

## Caso 9. Presunción del art. 4.2 ISD: el sujeto pasivo es el descendiente menor

```catala
#[test]
declaration scope Test_Oracle_Presuncion_4_2_Menor:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Presuncion_4_2_Menor:
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  # Art. 5.b) ISD: el descendiente menor es persona física y no persona jurídica.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  # Art. 4.1 ISD: no se invoca la presunción de la Administración.
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  # Art. 4.2 ISD: adquisición a título oneroso realizada por el ascendiente como representante del
  # descendiente menor de edad.
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  # Art. 4.2 ISD, «a menos que se pruebe la previa existencia de bienes o medios suficientes del
  # menor»: no se prueba, de modo que la presunción se mantiene.
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  # Art. 4.3 ISD: la presunción se puso en conocimiento del interesado antes de la liquidación.
  definition result.presumption_communicated_before_liquidation equals true
  definition result.independent_parties_price_evidence equals false
  # Art. 4.2 ISD, «por el valor de los bienes o derechos transmitidos»: 250.000,00.
  definition result.transferred_assets_and_rights_value equals $250,000.00
  definition result.acquisition_amount equals $100,000.00
  definition result.isd_acquisition_value equals $100,000.00
  definition result.acquisition_market_value equals $300,000.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $250,000.00
  definition result.normal_market_value equals $250,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  # CC 618 y art. 3.1.b) ISD: la presunción del art. 4.2 no cambia la calificación civil.
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.civil_code_donation_scope_applies = true
  # Art. 3.1.b) ISD: entrega gratuita, perceptor coherente: la puerta está abierta.
  assertion result.isd_donation_scope_applies = true
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Art. 33.1 LIRPF: la transmisión lucrativa sigue generando la ganancia del donante.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # Art. 34.1.a): 250.000,00 − 100.000,00 = 150.000,00.
  assertion result.donor_capital_gain_or_loss = Present content $150,000.00
  # Art. 4.2 ISD: la transmisión se presume «a favor de éstos», el descendiente menor, que es el
  # contribuyente en lugar del favorecido ordinario del art. 5.b).
  assertion result.donee_taxpayer = Present content MinorDescendantUnderArticle4Two
  # Art. 5.b) ISD: el menor representado es persona física y está obligado al pago.
  assertion result.donee_obligation_to_pay_tax = true
  # Art. 4.2 ISD: la base presumida es el valor de los bienes transmitidos, 250.000,00.
  assertion result.donee_presumed_taxable_base = Present content $250,000.00
```

## Caso 10. Presunción del art. 4.1 ISD sola: presume el título, no el importe

```catala
#[test]
declaration scope Test_Oracle_Presuncion_4_1_Sin_Importe:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Presuncion_4_1_Sin_Importe:
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  # Art. 4.1 ISD: «de los registros fiscales o de los datos que obren en la Administración resultare
  # la disminución del patrimonio de una persona».
  definition result.wealth_decrease_recorded_by_administration equals true
  # Art. 4.1 ISD: «el incremento patrimonial correspondiente en el cónyuge, descendientes, herederos
  # o legatarios», dentro del plazo de prescripción del art. 25.
  definition result.related_party_wealth_increase_within_prescription equals true
  # Art. 4.2 ISD: no se invoca la presunción del ascendiente representante.
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.independent_parties_price_evidence equals false
  # 500.000,00 de bienes y derechos transmitidos: aunque el importe sea alto, el art. 4.1 no lo usa.
  definition result.transferred_assets_and_rights_value equals $500,000.00
  definition result.acquisition_amount equals $200,000.00
  definition result.isd_acquisition_value equals $200,000.00
  definition result.acquisition_market_value equals $400,000.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $500,000.00
  definition result.normal_market_value equals $500,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  # CC 618 y art. 3.1.b) ISD: la presunción del art. 4.1 confirma el título lucrativo.
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.civil_code_donation_scope_applies = true
  # Art. 3.1.b) ISD: entrega gratuita y perceptor coherente: puerta abierta.
  assertion result.isd_donation_scope_applies = true
  assertion result.hidden_remuneration_outside_donation_scope = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # Art. 34.1.a): 500.000,00 − 200.000,00 = 300.000,00.
  assertion result.donor_capital_gain_or_loss = Present content $300,000.00
  # Art. 5.b) ISD: sin presunción del art. 4.2 el contribuyente es el donatario ordinario.
  assertion result.donee_taxpayer = Present content DoneeOrFavouredParty
  assertion result.donee_obligation_to_pay_tax = true
  # Art. 4.1 ISD: presume «la existencia de una transmisión lucrativa» y no fija importe; la base se
  # determina por el art. 9.1.b) como en cualquier otra donación. Por eso Absent y no 500.000,00.
  assertion result.donee_presumed_taxable_base = Absent
```

## Caso 11. Fronteras del valor: $0.00 en la base presumida y $0.01 en la ganancia

```catala
#[test]
declaration scope Test_Oracle_Fronteras_Cero_Y_Un_Centimo:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Fronteras_Cero_Y_Un_Centimo:
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  # Art. 4.2 ISD: la presunción se cumple, de modo que la base se publica con su importe exacto.
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.independent_parties_price_evidence equals false
  # Frontera inferior del art. 4.2 ISD: valor de los bienes o derechos transmitidos = 0,00.
  definition result.transferred_assets_and_rights_value equals $0.00
  # Art. 35.1: adquisición de coste nulo.
  definition result.acquisition_amount equals $0.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  # Frontera del céntimo: valor del ISD = valor de mercado = 0,01.
  definition result.isd_transmission_value equals $0.01
  definition result.normal_market_value equals $0.01
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  # CC 618 y art. 3.1.b) ISD: donación mínima pero donación.
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.civil_code_donation_scope_applies = true
  # Art. 3.1.b) ISD: puerta abierta con un valor de un céntimo.
  assertion result.isd_donation_scope_applies = true
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Art. 33.1 LIRPF: hay alteración patrimonial aunque el importe sea de un céntimo.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # Art. 34.1.a): 0,01 − 0,00 = 0,01. Se publica el céntimo, no se redondea a cero ni a Absent.
  assertion result.donor_capital_gain_or_loss = Present content $0.01
  # Art. 4.2 ISD y art. 5.b) ISD: el descendiente menor representado es el contribuyente.
  assertion result.donee_taxpayer = Present content MinorDescendantUnderArticle4Two
  assertion result.donee_obligation_to_pay_tax = true
  # Art. 4.2 ISD: cero es un importe, no una ausencia de presunción: Present content $0.00.
  assertion result.donee_presumed_taxable_base = Present content $0.00
```

## Caso 12. Ente sin personalidad jurídica: entrega del art. 618 CC sin sujeto pasivo publicado

```catala
#[test]
declaration scope Test_Oracle_Ente_Sin_Personalidad_Donacion:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Ente_Sin_Personalidad_Donacion:
  # Art. 618 CC: liberalidad y aceptación acreditadas, de modo que la calificación civil es donación.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  # Art. 5 ISD, chapeau: el perceptor no es persona física. Art. 3.2 ISD: tampoco es persona
  # jurídica. Ninguna de las dos condiciones del perceptor se cumple.
  definition result.recipient_is_physical_person equals false
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  # Art. 4.2 ISD: se afirma la presunción para probar que tampoco ella fabrica un sujeto pasivo.
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.independent_parties_price_evidence equals false
  # 40.000,00 de bienes y derechos transmitidos.
  definition result.transferred_assets_and_rights_value equals $40,000.00
  # Art. 35.1.a): el donante adquirió por 15.000,00.
  definition result.acquisition_amount equals $15,000.00
  definition result.isd_acquisition_value equals $15,000.00
  definition result.acquisition_market_value equals $40,000.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  # Art. 36: valor del ISD = valor de mercado = 40.000,00.
  definition result.isd_transmission_value equals $40,000.00
  definition result.normal_market_value equals $40,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  # Arts. 618 CC y 3.1.b) ISD: la naturaleza de la entrega no depende de quién pueda aceptarla.
  assertion result.transfer_nature = LucrativeInterVivos
  # CC 618 y 619: la calificación civil es de donación aunque el perceptor no sea persona física ni
  # jurídica; el ámbito civil no es la puerta del sujeto pasivo.
  assertion result.civil_code_donation_scope_applies = true
  # Art. 3.1.b) ISD: la puerta exige exactamente una condición del perceptor verdadera. Aquí las
  # dos son falsas, así que el hecho imponible no se abre y no se resuelve por precedencia.
  assertion result.isd_donation_scope_applies = false
  # Art. 619 CC in fine: no hay retribución de deuda exigible.
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Arts. 33.1 y 36 LIRPF: la ganancia del donante no depende de la personalidad del adquirente.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # Art. 34.1.a): 40.000,00 − 15.000,00 = 25.000,00.
  assertion result.donor_capital_gain_or_loss = Present content $25,000.00
  # Fuera de la puerta no se publica sujeto pasivo, aunque haya presunción del art. 4.2 afirmada.
  assertion result.donee_taxpayer = Absent
  # Art. 5 ISD: sin contribuyente del art. 5.b) no hay obligación de pago.
  assertion result.donee_obligation_to_pay_tax = false
  # Art. 4.2 ISD: sin sujeto pasivo no hay base consumible aunque el valor transmitido sea 40.000,00.
  assertion result.donee_presumed_taxable_base = Absent
```

## Caso 13. Hechos contradictorios del perceptor: persona física y persona jurídica a la vez

```catala
#[test]
declaration scope Test_Oracle_Perceptor_Contradictorio:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Perceptor_Contradictorio:
  # Art. 618 CC: liberalidad y aceptación acreditadas.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  # Hechos contradictorios del llamador: el mismo adquirente sería persona física (art. 5, chapeau)
  # y persona jurídica (art. 3.2). El BOE no dice cuál gana y el contrato prohíbe resolver por
  # precedencia: las dos condiciones son verdaderas.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.independent_parties_price_evidence equals false
  # 60.000,00 de bienes y derechos transmitidos.
  definition result.transferred_assets_and_rights_value equals $60,000.00
  # Art. 35.1.a): el donante adquirió por 20.000,00.
  definition result.acquisition_amount equals $20,000.00
  definition result.isd_acquisition_value equals $20,000.00
  definition result.acquisition_market_value equals $60,000.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  # Art. 36: valor del ISD = valor de mercado = 60.000,00.
  definition result.isd_transmission_value equals $60,000.00
  definition result.normal_market_value equals $60,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  # Arts. 618 CC y 3.1.b) ISD: la naturaleza no depende de los hechos contradictorios del perceptor.
  assertion result.transfer_nature = LucrativeInterVivos
  # CC 618: la calificación civil tampoco depende de ellos.
  assertion result.civil_code_donation_scope_applies = true
  # Art. 3.1.b) ISD: con las dos condiciones verdaderas la puerta se cierra y no se elige entre el
  # art. 5.b) y el art. 3.2.
  assertion result.isd_donation_scope_applies = false
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Arts. 33.1 y 36 LIRPF: la ganancia del donante sigue siendo exigible.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # Art. 34.1.a): 60.000,00 − 20.000,00 = 40.000,00.
  assertion result.donor_capital_gain_or_loss = Present content $40,000.00
  # Fuera de la puerta no se publica sujeto pasivo, ni el donatario ni la no sujeción del art. 3.2.
  assertion result.donee_taxpayer = Absent
  # Art. 5 ISD: sin puerta no se afirma obligación de pago alguna.
  assertion result.donee_obligation_to_pay_tax = false
  # Art. 4 ISD: sin puerta tampoco hay base presumida que publicar.
  assertion result.donee_presumed_taxable_base = Absent
```

## Caso 14. Título sucesorio o seguro sobre la vida: el ISD sí, esta puerta no

Caso añadido en la corrección posterior a la auditoría, porque las seis naturalezas de la
calificación no estaban todas ejercidas. **Lo escribió el integrador, no el rol Oracle**, y lleva el
mismo vector que el caso 15 del test del Coder: no es una segunda derivación independiente y no
aporta evidencia de ceguera, solo cobertura de la naturaleza que faltaba. Queda pendiente de una
pasada ciega del rol Oracle desde el texto fijado. El escenario es una herencia: bienes por
100.000,00 y adquisición del causante por 30.000,00.

```catala
#[test]
declaration scope Test_Oracle_Titulo_Sucesorio:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Oracle_Titulo_Sucesorio:
  # ISD art. 3.1.a), «por herencia, legado o cualquier otro título sucesorio», y 3.1.c), «la
  # percepción de cantidades por los beneficiarios de contratos de seguros sobre la vida, cuando el
  # contratante sea persona distinta del beneficiario»: la entrega está sujeta al impuesto, pero no
  # por la letra b) que este adaptador modela. El booleano de entrada agrupa las dos letras y este
  # caso no las separa. CC art. 620: «Las donaciones que hayan de producir sus efectos por muerte
  # del donante participan de la naturaleza de las disposiciones de última voluntad, y se regirán
  # por las reglas establecidas en el capítulo de la sucesión testamentaria».
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals true
  definition result.assets_covered_by_article_20_6 equals false
  # Art. 5 ISD: en las adquisiciones «mortis causa» el contribuyente es el causahabiente (letra a) y
  # en los seguros sobre la vida el beneficiario (letra c); ninguno es el donatario o el favorecido
  # de la letra b) que esta cadena publica. Persona física, para no mezclar la puerta con el art. 3.2.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $30,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $100,000.00
  definition result.normal_market_value equals $100,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  # ISD arts. 3.1.a) y 3.1.c): la naturaleza se nombra y no se confunde con la donación.
  assertion result.transfer_nature = SuccessionOrLifeInsurance
  # Art. 3.1.b) ISD: no hay donación ni negocio gratuito «inter vivos».
  assertion result.isd_donation_scope_applies = false
  # CC arts. 618, 619 y 623: tampoco es donación del Código Civil.
  assertion result.civil_code_donation_scope_applies = false
  # CC art. 619: sin méritos, sin servicios y sin gravamen no hay retribución encubierta.
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Art. 33.3.b) LIRPF: «no existe ganancia o pérdida patrimonial [...] con ocasión de transmisiones
  # lucrativas por causa de muerte del contribuyente». Con el seguro sobre la vida la ausencia de
  # ganancia tiene otra causa —no hay transmisión del contratante al beneficiario en el sentido del
  # art. 33.1— y este caso no la distingue: el booleano de entrada no separa las dos letras.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
  # Sin sujeción no hay importe: 100.000,00 − 30.000,00 no es un esperado de este caso.
  assertion result.donor_capital_gain_or_loss = Absent
  # Art. 5.b) ISD: el donatario o el favorecido no es sujeto pasivo de un título sucesorio.
  assertion result.donee_taxpayer = Absent
  assertion result.donee_obligation_to_pay_tax = false
  assertion result.donee_presumed_taxable_base = Absent
```

## Límites de este fichero

- **Separación de contrato, no de cronología.** Los importes y las calificaciones se deducen del BOE
  fijado y del contrato declarado en la `catala-metadata` del adaptador, sin usar las definiciones de
  su implementación. El adaptador y este fichero entraron en el repositorio en el mismo commit
  (`a8e5d957`): este fichero no acredita una redacción ciega anterior al módulo y su aceptación
  independiente sigue pendiente.
- **Frontera negativa.** El importe negativo exigido (−1.234,56) se ancla en la ganancia del donante
  (caso 2), donde el signo se conserva por el art. 34.1.a) sin tope legal.
- **Las seis naturalezas quedan ejercidas.** `LucrativeInterVivos` (casos 1, 2, 7, 8, 9, 10, 11, 12
  y 13), `RemuneratoryInterVivos` (caso 3), `OtherGratuitousInterVivos` (caso 6),
  `PayableServicePayment` (caso 4), `OnerousTransmission` (caso 5) y `SuccessionOrLifeInsurance`
  (caso 14, escrito por el integrador en la corrección de la auditoría, no por el rol Oracle: cubre
  una naturaleza que este fichero declaraba fuera de alcance y que ninguna prueba de este adaptador
  tocaba —el módulo de calificación sí la ejercía en `src/isd/tests/`—, pero no es evidencia
  independiente).
- **Lo que el caso 14 no separa.** El booleano `title_is_succession_or_life_insurance` agrupa el
  art. 3.1.a) y el art. 3.1.c) ISD, de modo que el seguro sobre la vida no tiene aquí su propio
  caso ni su propio sujeto pasivo (art. 5.c): el beneficiario). La ausencia de ganancia del
  contratante en el seguro no se apoya en el art. 33.3.b) LIRPF —que habla de transmisiones por
  causa de muerte— sino en que no hay transmisión en el sentido del art. 33.1. Queda como `unknown`
  una prueba del seguro sobre la vida separada de la herencia.
- **Celda de la cuadrícula sin ejercer.** `OtherGratuitousInterVivos` con persona jurídica y
  `SuccessionOrLifeInsurance` con persona jurídica no tienen caso; el contrato dice que la primera
  publica la marca del art. 3.2 y la segunda queda fuera de la puerta, pero eso no se prueba aquí.
- **Sin contraste administrativo.** Ninguna cifra está contrastada con el Manual Práctico ni con
  Renta WEB Open.
