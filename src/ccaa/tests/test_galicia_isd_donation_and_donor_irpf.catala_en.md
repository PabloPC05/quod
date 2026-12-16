> Using Galicia_isd_donation_and_donor_irpf
> Using Isd_transfer_and_taxable_event
> Using Isd_donation_taxpayer
> Using Capital_gains_rules

# Tests (Coder) — Donación genuina frente a retribución y donante como actor del IRPF

Cubre la puerta de la liberalidad sobre el sujeto pasivo del `W5-ISD-02` (arts. 618, 619 y 623 del
Código Civil y art. 3.1.a), 3.1.b) y 3.1.c) de la Ley 29/1987) y el donante como actor del IRPF
(arts. 33.1, 33.3.b), 33.3.c), 34.1.a) y 36 de la Ley 35/2006) en la cadena gallega de la donación
(`ADR 055`). Todos los casos son inventados, sin datos personales.

Fronteras: el valor transmitido del art. 4.2 se prueba en `$0`, `$0.01` y un importe negativo
(`ADR 003` §4.1 y §4.4). El importe del donante se prueba con ganancia y con pérdida para fijar que
el signo se conserva y que no se acota en `$0`.

Se fijan `asset_kind = OtherAsset`, `isd_transmission_value = normal_market_value` y
`transmission_expenses_and_taxes = $0` salvo donde el caso diga otra cosa: con título lucrativo, las
reglas del art. 37.1.a) y 37.1.b) exigen título oneroso y no pueden alterar el valor del art. 36.

## 1. Donación del art. 618 con ganancia del donante

```catala
#[test]
declaration scope Test_Donacion_Art618_Ganancia:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Donacion_Art618_Ganancia:
  # Liberalidad y aceptación acreditadas (arts. 618 y 623 CC), sin méritos ni contraprestación.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  # Art. 5.b) ISD: perceptor persona física, sin presunciones del art. 4.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0.00
  # Arts. 33.1, 34.1.a) y 36 LIRPF: adquisición onerosa por 30.000,00 y valor del ISD de 100.000,00.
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
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.isd_donation_scope_applies = true
  assertion result.civil_code_donation_scope_applies = true
  assertion result.hidden_remuneration_outside_donation_scope = false
  assertion result.donee_taxpayer = Present content DoneeOrFavouredParty
  assertion result.donee_obligation_to_pay_tax = true
  assertion result.donee_presumed_taxable_base = Absent
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # 100.000,00 − 30.000,00 = 70.000,00.
  assertion result.donor_capital_gain_or_loss = Present content $70,000.00
```

## 2. Donación del art. 618 con pérdida del donante

```catala
#[test]
declaration scope Test_Donacion_Art618_Perdida:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Donacion_Art618_Perdida:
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
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0.00
  # Adquisición onerosa por 50.000,00 y valor del ISD de 20.000,00.
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $50,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $20,000.00
  definition result.normal_market_value equals $20,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.isd_donation_scope_applies = true
  assertion result.civil_code_donation_scope_applies = true
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # 20.000,00 − 50.000,00 = −30.000,00: la pérdida conserva su signo y no se acota en `$0`.
  assertion result.donor_capital_gain_or_loss = Present content -$30,000.00
```

## 3. Donación remuneratoria del art. 619 CC

```catala
#[test]
declaration scope Test_Donacion_Remuneratoria_Art619:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Donacion_Remuneratoria_Art619:
  # Art. 619 CC: méritos o servicios que NO constituyen deuda exigible. Sigue siendo donación.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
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
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0.00
  # Adquisición lucrativa previa valorada en el ISD en 8.000,00; transmisión de 33.000,00.
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Lucrative
  definition result.acquisition_amount equals $0.00
  definition result.isd_acquisition_value equals $8,000.00
  definition result.acquisition_market_value equals $8,000.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $33,000.00
  definition result.normal_market_value equals $33,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.transfer_nature = RemuneratoryInterVivos
  assertion result.isd_donation_scope_applies = true
  assertion result.civil_code_donation_scope_applies = true
  assertion result.hidden_remuneration_outside_donation_scope = false
  assertion result.donee_taxpayer = Present content DoneeOrFavouredParty
  assertion result.donee_obligation_to_pay_tax = true
  # 33.000,00 − 8.000,00 = 25.000,00.
  assertion result.donor_capital_gain_or_loss = Present content $25,000.00
```

## 4. Retribución encubierta: servicios con deuda exigible

```catala
#[test]
declaration scope Test_Retribucion_Encubierta:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Retribucion_Encubierta:
  # Art. 619 CC in fine: los servicios constituyen deuda exigible. La entrega es su pago y no una
  # donación; no puede obtener contribuyente, obligación ni base del scope de donaciones.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals true
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  # Las presunciones del art. 4 se afirman a propósito: aunque se afirmen, la retribución no pasa.
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $15,000.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $1,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $15,000.00
  definition result.isd_transmission_value equals $15,000.00
  definition result.normal_market_value equals $15,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.transfer_nature = PayableServicePayment
  assertion result.isd_donation_scope_applies = false
  assertion result.civil_code_donation_scope_applies = false
  assertion result.hidden_remuneration_outside_donation_scope = true
  assertion result.donee_taxpayer = Absent
  assertion result.donee_obligation_to_pay_tax = false
  assertion result.donee_presumed_taxable_base = Absent
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_or_loss = Absent
```

## 5. Venta onerosa a persona física

```catala
#[test]
declaration scope Test_Venta_Onerosa:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Venta_Onerosa:
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals true
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $40,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $60,000.00
  definition result.isd_transmission_value equals $60,000.00
  definition result.normal_market_value equals $60,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.transfer_nature = OnerousTransmission
  assertion result.isd_donation_scope_applies = false
  assertion result.civil_code_donation_scope_applies = false
  assertion result.hidden_remuneration_outside_donation_scope = false
  assertion result.donee_taxpayer = Absent
  assertion result.donee_obligation_to_pay_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_or_loss = Absent
```

## 6. Negocio gratuito residual: fuera del scope de donaciones, dentro del IRPF del donante

```catala
#[test]
declaration scope Test_Negocio_Gratuito_Residual:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Negocio_Gratuito_Residual:
  # Art. 3.1.b) ISD: sin liberalidad acreditada no hay donación civil, pero la entrega gratuita
  # sigue siendo transmisión lucrativa para el art. 33.1 LIRPF del donante (ADR 055 §2).
  definition result.liberality_proven equals false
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
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0.00
  # Adquisición onerosa por 20.000,00; valor del ISD 50.000,00; gastos de transmisión 1.000,00.
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $20,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $50,000.00
  definition result.normal_market_value equals $50,000.00
  definition result.transmission_expenses_and_taxes equals $1,000.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.transfer_nature = OtherGratuitousInterVivos
  # Art. 3.1.b) ISD: la entrega gratuita entra en el hecho imponible aunque no sea donación civil.
  assertion result.isd_donation_scope_applies = true
  assertion result.civil_code_donation_scope_applies = false
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Art. 5.b) ISD: el «favorecido» por la transmisión lucrativa equiparable es el contribuyente.
  assertion result.donee_taxpayer = Present content DoneeOrFavouredParty
  assertion result.donee_obligation_to_pay_tax = true
  assertion result.donee_presumed_taxable_base = Absent
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # 50.000,00 − 1.000,00 − 20.000,00 = 29.000,00.
  assertion result.donor_capital_gain_or_loss = Present content $29,000.00
```

## 7. Donación de bienes del art. 20.6 ISD: sin ganancia del donante

```catala
#[test]
declaration scope Test_Art20_6_Sin_Ganancia:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Art20_6_Sin_Ganancia:
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  # Art. 33.3.c) LIRPF: la donación de empresas o participaciones del art. 20.6 ISD no produce
  # ganancia o pérdida patrimonial en el donante.
  definition result.assets_covered_by_article_20_6 equals true
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $10,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $80,000.00
  definition result.normal_market_value equals $80,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.isd_donation_scope_applies = true
  assertion result.civil_code_donation_scope_applies = true
  assertion result.donee_taxpayer = Present content DoneeOrFavouredParty
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_or_loss = Absent
```

## 8. Adquirente persona jurídica (art. 3.2 ISD) en una donación del Código Civil

```catala
#[test]
declaration scope Test_Adquirente_Persona_Juridica:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Adquirente_Persona_Juridica:
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  # Art. 3.2 ISD: el incremento lo obtiene una persona jurídica y no está sujeto al impuesto.
  definition result.recipient_is_physical_person equals false
  definition result.recipient_is_legal_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $25,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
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
  definition result.independent_parties_price_evidence equals false
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.isd_donation_scope_applies = true
  assertion result.civil_code_donation_scope_applies = true
  # El donatario no es contribuyente del art. 5.b); el donante sigue siendo actor del IRPF.
  assertion result.donee_taxpayer = Present content LegalEntityNotSubjectArticle3Two
  assertion result.donee_obligation_to_pay_tax = false
  assertion result.donee_presumed_taxable_base = Absent
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  # 75.000,00 − 25.000,00 = 50.000,00.
  assertion result.donor_capital_gain_or_loss = Present content $50,000.00
```

## 9. Presunción del art. 4.2: el sujeto pasivo es el descendiente menor

```catala
#[test]
declaration scope Test_Presuncion_Art4_2:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Presuncion_Art4_2:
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
  # Art. 4.2 ISD: adquisición onerosa del ascendiente representante del menor, sin la prueba de
  # medios suficientes del menor.
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $250,000.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $100,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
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
  definition result.independent_parties_price_evidence equals false
  assertion result.isd_donation_scope_applies = true
  assertion result.civil_code_donation_scope_applies = true
  assertion result.donee_taxpayer = Present content MinorDescendantUnderArticle4Two
  assertion result.donee_obligation_to_pay_tax = true
  assertion result.donee_presumed_taxable_base = Present content $250,000.00
  # 250.000,00 − 100.000,00 = 150.000,00.
  assertion result.donor_capital_gain_or_loss = Present content $150,000.00
```

## 10. Presunción del art. 4.1 sin importe

```catala
#[test]
declaration scope Test_Presuncion_Art4_1_Sin_Importe:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Presuncion_Art4_1_Sin_Importe:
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
  # Art. 4.1 ISD: la Administración acredita la disminución y el incremento del relacionado dentro
  # del plazo de prescripción, sin la adquisición del art. 4.2.
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $500,000.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $200,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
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
  definition result.independent_parties_price_evidence equals false
  assertion result.isd_donation_scope_applies = true
  assertion result.civil_code_donation_scope_applies = true
  assertion result.donee_taxpayer = Present content DoneeOrFavouredParty
  assertion result.donee_obligation_to_pay_tax = true
  # Art. 4.1: el precepto presume el título y no fija importe; el valor transmitido no se publica.
  assertion result.donee_presumed_taxable_base = Absent
  # 500.000,00 − 200.000,00 = 300.000,00.
  assertion result.donor_capital_gain_or_loss = Present content $300,000.00
```

## 11. Frontera en `$0.00`

```catala
#[test]
declaration scope Test_Frontera_Cero:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Frontera_Cero:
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
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  # Frontera inferior del valor transmitido: `$0` publica la base con su importe, no `Absent`.
  definition result.transferred_assets_and_rights_value equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $0.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.isd_donation_scope_applies = true
  assertion result.civil_code_donation_scope_applies = true
  assertion result.donee_taxpayer = Present content MinorDescendantUnderArticle4Two
  assertion result.donee_presumed_taxable_base = Present content $0.00
  assertion result.donor_capital_gain_or_loss = Present content $0.00
```

## 12. Frontera en `$0.01` y valor transmitido negativo

```catala
#[test]
declaration scope Test_Frontera_Centimo:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Frontera_Centimo:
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
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0.01
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $0.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $0.01
  definition result.normal_market_value equals $0.01
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.isd_donation_scope_applies = true
  assertion result.civil_code_donation_scope_applies = true
  assertion result.donee_taxpayer = Present content MinorDescendantUnderArticle4Two
  assertion result.donee_presumed_taxable_base = Present content $0.01
  assertion result.donor_capital_gain_or_loss = Present content $0.01

#[test]
declaration scope Test_Valor_Transmitido_Negativo:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Valor_Transmitido_Negativo:
  # Dato fuera de dominio del llamador que el módulo no corrige: la base presumida conserva el
  # signo y no se acota en `$0` (ADR 003 §4.1 y §4.4).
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
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals -$1,234.56
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $0.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.isd_donation_scope_applies = true
  assertion result.civil_code_donation_scope_applies = true
  assertion result.donee_taxpayer = Present content MinorDescendantUnderArticle4Two
  assertion result.donee_obligation_to_pay_tax = true
  assertion result.donee_presumed_taxable_base = Present content -$1,234.56
```

## 13. Ente sin personalidad jurídica

```catala
#[test]
declaration scope Test_Ente_Sin_Personalidad:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Ente_Sin_Personalidad:
  # Art. 5.b) ISD: «cuando sean personas físicas»; art. 3.2 ISD: «obtenidos por personas jurídicas».
  # Un ente sin personalidad —comunidad de bienes, herencia yacente— no cumple ninguna de las dos y
  # el adaptador no lo convierte en sociedad: no publica sujeto pasivo.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_physical_person equals false
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $10,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $60,000.00
  definition result.normal_market_value equals $60,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.isd_donation_scope_applies = false
  assertion result.civil_code_donation_scope_applies = true
  assertion result.donee_taxpayer = Absent
  assertion result.donee_obligation_to_pay_tax = false
  assertion result.donee_presumed_taxable_base = Absent
  # El donante sigue siendo actor del IRPF: 60.000,00 − 10.000,00 = 50.000,00.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
  assertion result.donor_capital_gain_or_loss = Present content $50,000.00
```

## 14. Hechos contradictorios del perceptor

```catala
#[test]
declaration scope Test_Perceptor_Contradictorio:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Perceptor_Contradictorio:
  # Arts. 3.2 y 5.b) ISD: persona física y persona jurídica a la vez es un dato fuera de dominio del
  # llamador. El adaptador no elige un desenlace por precedencia y no publica sujeto pasivo.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0.00
  definition result.asset_kind equals OtherAsset
  definition result.acquisition_title equals Onerous
  definition result.acquisition_amount equals $10,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $60,000.00
  definition result.normal_market_value equals $60,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $0.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.isd_donation_scope_applies = false
  assertion result.civil_code_donation_scope_applies = true
  assertion result.donee_taxpayer = Absent
  assertion result.donee_obligation_to_pay_tax = false
  assertion result.donee_presumed_taxable_base = Absent
  assertion result.donor_capital_gain_or_loss = Present content $50,000.00
```

## 15. Título sucesorio o seguro sobre la vida: fuera de la puerta del art. 3.1.b) ISD

```catala
#[test]
declaration scope Test_Titulo_Sucesorio:
  output result scope Galicia_isd_donation_and_donor_irpf.GaliciaIsdDonationAndDonorIrpf

scope Test_Titulo_Sucesorio:
  # ISD arts. 3.1.a) —«por herencia, legado o cualquier otro título sucesorio»— y 3.1.c) —«cantidades
  # por los beneficiarios de contratos de seguros sobre la vida»—: dos letras del hecho imponible que
  # la enumeración congelada agrupa en la única naturaleza `SuccessionOrLifeInsurance`, y que este
  # test ejerce con el mismo booleano porque no dispone de otra entrada. La entrega está sujeta al
  # ISD, pero por otra letra que la b), de modo que no es la donación ni el negocio gratuito «inter
  # vivos»: la puerta de este adaptador no se abre y no se publica actor alguno. El sujeto pasivo de
  # esos títulos es el causahabiente (art. 5.a) y, en el seguro, el beneficiario (art. 5.c): ambos
  # fuera del art. 5.b) que esta cadena modela. La base, las reducciones y la tarifa de esos títulos
  # son de otros tickets y el adaptador no las publica.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals true
  definition result.assets_covered_by_article_20_6 equals false
  # Art. 5.b) ISD: perceptor persona física, para que el cierre de la puerta no dependa de la
  # condición subjetiva del art. 3.2.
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
  # La calificación sí nombra el título: la naturaleza no se omite, solo se discrimina.
  assertion result.transfer_nature = SuccessionOrLifeInsurance
  # Art. 3.1.b) ISD: fuera del hecho imponible de la donación «inter vivos».
  assertion result.isd_donation_scope_applies = false
  # CC arts. 618 y 619: tampoco es donación del Código Civil.
  assertion result.civil_code_donation_scope_applies = false
  # CC art. 619 in fine: no hay retribución encubierta, hay título sucesorio.
  assertion result.hidden_remuneration_outside_donation_scope = false
  # Arts. 5.b) y 4.2 ISD: sin puerta no hay contribuyente, ni obligación, ni base.
  assertion result.donee_taxpayer = Absent
  assertion result.donee_obligation_to_pay_tax = false
  assertion result.donee_presumed_taxable_base = Absent
  # Art. 33.3.b) LIRPF: «no existe ganancia o pérdida patrimonial [...] con ocasión de transmisiones
  # lucrativas por causa de muerte del contribuyente». Con el seguro sobre la vida la ausencia de
  # ganancia tiene otra causa —no hay transmisión del contratante al beneficiario en el sentido del
  # art. 33.1—, y este caso no la distingue: el booleano de entrada no separa las dos letras.
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_or_loss = Absent
```
