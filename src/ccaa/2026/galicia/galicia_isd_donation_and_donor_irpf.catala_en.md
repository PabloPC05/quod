> Module Galicia_isd_donation_and_donor_irpf
> Using Isd_transfer_and_taxable_event
> Using Isd_donation_taxpayer
> Using Capital_gains_rules

# Donación genuina frente a retribución y donante como actor del IRPF en la cadena gallega de la donación

Adaptador de integración de la donación «inter vivos». Decide dos cosas que ningún *scope* congelado
decide solo: si la entrega entra en el **hecho imponible del art. 3.1.b) ISD** —y solo entonces
publica el sujeto pasivo y la base del `W5-ISD-02`— y si el **donante** es actor del IRPF por la
ganancia o pérdida patrimonial de los arts. 33.1, 34.1.a) y 36 de la Ley 35/2006. Además discrimina
la donación del Código Civil de la retribución encubierta, que no puede obtener actor alguno.

No transcribe preceptos nuevos en su `catala-metadata` y no tiene ticket del Planner: compone
`IsdTransferClassification` y `IsdDonationTaxpayer` (`W5-ISD-01` y `W5-ISD-02`, congelados) y
`CapitalGainOrLoss` (`W1-08`, auditado). No eleva a `auditado` ninguno de ellos, no declara nada ante
la AEAT y no crea escalas, reducciones ni bonificaciones autonómicas.

Texto literal copiado sin modificar de `sources/aux/2026/BOE-A-1889-4763.md` (Código Civil,
BOE-A-1889-4763), `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
`ecc4d995586c21893790b4a1b83594d88cdb9b58`) y `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`
(BOE-A-2006-20764), las tres fijadas en `sources/MANIFEST.json`. Se omiten las notas de
consolidación que cierran los artículos, porque no forman parte del texto articulado.

## 1. Qué problema cierra

1. **`W5-ISD-02` no recibe la naturaleza de la entrega.** Su contrato afirma que el llamador ya
   calificó el título lucrativo (`ADR 012` §1 y §4) y por eso publica `DoneeOrFavouredParty` y
   `obligation_to_pay_tax = true` sobre cualquier entrega que se le presente. Una retribución
   encubierta —servicios con deuda exigible— no es donación, y el repositorio no tenía ninguna
   puerta ejecutable que impidiera que esa entrega obtuviera contribuyente, obligación y base
   consumible. Este módulo la cierra **fuera** del ticket congelado: invoca `IsdDonationTaxpayer`,
   pero publica sus salidas en `Absent`/`false` cuando la entrega no entra en el art. 3.1.b) ISD
   (`ADR 055` §1).
2. **El donante no tenía puerto de IRPF.** `W5-ISD-01` publica la sujeción del donante, pero nadie
   publicaba el importe de su ganancia o pérdida. Aquí se publica como `optional of money`, calculado
   por `CapitalGainOrLoss` con los valores del art. 36, para que el integrador lo enlace con
   `Tax_bases_integration.SavingsTaxBase.savings_capital_gain_or_loss`.

## 2. La donación del Código Civil

###### Artículo 618.

La donación es un acto de liberalidad por el cual una persona dispone gratuitamente de una cosa en favor de otra, que la acepta.

###### Artículo 619.

Es también donación la que se hace a una persona por sus méritos o por los servicios prestados al donante, siempre que no constituyan deudas exigibles, o aquella en que se impone al donatario un gravamen inferior al valor de lo donado.

###### Artículo 623.

La donación se perfecciona desde que el donante conoce la aceptación del donatario.

La clasificación de estas tres ramas la publica `IsdTransferClassification` (`W5-ISD-01`, `ADR 024`
§2 y §3): `LucrativeInterVivos` para el art. 618 y la donación modal, `RemuneratoryInterVivos` para
la donación por méritos o servicios que no constituyen deuda exigible, y `PayableServicePayment`
para la que sí la constituye. El módulo no reclasifica: **lee** esa naturaleza y la usa como puerta.

## 3. La retribución no pasa por el scope de la donación

El supuesto del art. 619 in fine es el que separa la liberalidad de la remuneración: cuando el
servicio prestado al donante constituye deuda exigible, la entrega **es el pago de esa deuda** y no
una donación. Un pago retributivo no puede publicar donatario, ni obligación del art. 5.b) ISD, ni
base presumida del art. 4.2 ISD.

El módulo lo declara con tres salidas y una puerta:

- `hidden_remuneration_outside_donation_scope` es `true` exactamente en `PayableServicePayment`.
- `civil_code_donation_scope_applies` es `true` solo en `LucrativeInterVivos` y
  `RemuneratoryInterVivos`: es la donación de los arts. 618 y 619 CC.
- `isd_donation_scope_applies` es la puerta del hecho imponible: las tres naturalezas gratuitas del
  art. 3.1.b) ISD —la donación civil y el negocio gratuito residual— con hechos coherentes del
  perceptor. Es la condición de `donee_taxpayer`, de `donee_obligation_to_pay_tax` y de
  `donee_presumed_taxable_base`; fuera de ella las tres son `Absent`, `false` y `Absent`. No se
  publica un contribuyente sobre una retribución, ni siquiera con una cuota cero.

La frontera entre las dos primeras no es la misma que la del art. 3.1.b) ISD, y el módulo no las
confunde. El art. 5.b) obliga al pago al «donatario o el favorecido» en las «donaciones y demás
transmisiones lucrativas «inter vivos» equiparables», de modo que el negocio gratuito residual
—`OtherGratuitousInterVivos`— **sí** tiene favorecido obligado al pago aunque no sea donación del
Código Civil: la puerta del impuesto se abre y la de la donación civil no. La entrega onerosa
(`OnerousTransmission`) y el título sucesorio o el seguro sobre la vida (`SuccessionOrLifeInsurance`)
quedan fuera de las dos: la primera no es gratuita y el segundo lo está por las letras a) y c) del
mismo artículo, no por la donación «inter vivos».

El negocio gratuito residual **sí** genera ganancia en el transmitente, porque el art. 33.1 LIRPF
grava cualquier alteración en la composición del patrimonio y no solo la donación civil (`ADR 055`
§2). La retribución encubierta, en cambio, no genera ganancia lucrativa alguna: es rendimiento de
quien la percibe y su pago no altera lucrativamente el patrimonio de quien la satisface.

## 4. El donante como actor del IRPF

El importe lo calcula el módulo auditado `CapitalGainOrLoss` con título de transmisión lucrativo y
transmisión existente; el adaptador no reimplementa los arts. 34, 35 ni 36:

Cuando la adquisición o la transmisión hubiera sido a título lucrativo se aplicarán las reglas del artículo anterior, tomando por importe real de los valores respectivos aquéllos que resulten de la aplicación de las normas del Impuesto sobre Sucesiones y Donaciones, sin que puedan exceder del valor de mercado.

`donor_capital_gain_or_loss` es `Present` solo cuando `W5-ISD-01` afirma la sujeción del donante:
`false` en el pago de una deuda exigible, en la contraprestación onerosa y en el título sucesorio, y
`false` en la donación de empresas o participaciones del art. 20.6 ISD, que el art. 33.3.c) LIRPF
deja sin ganancia. El signo se conserva: una pérdida es un importe negativo y no se acota en `$0`
(`ADR 003` §4.1 y §4.4).

**Límite heredado y declarado.** `CapitalGainOrLoss` aplica a la transmisión lucrativa el mínimo
entre valor del ISD y valor de mercado y después el suelo del art. 35.2, de modo que el valor de
transmisión resulta el de mercado cuando el del ISD es inferior. El adaptador no corrige ese módulo
auditado: hereda su aritmética y la declara como `unknown` en `ADR 055` §3 y §5.2, a la espera del
contraste con casos oficiales.

## 5. Decisiones de modelado

1. **La puerta vive en el adaptador, no en el ticket congelado.** `GALICIA` §1: no se reescribe una
   `catala-metadata` congelada por el Planner para tapar un hueco de cableado. La pregunta de si
   `W5-ISD-02` debe recibir la naturaleza queda en `ADR 055` §5.1.
2. **La puerta es un desenlace del texto, no una negación artificial.** No se niega una condición de
   otro módulo para evitar un `Conflict` (`AGENTS.md` §1.2): se publica el resultado del art. 3.1.b)
   ISD con la calificación auditada y se condiciona la salida propia.
3. **Las tres salidas no son la misma pregunta.** `isd_donation_scope_applies` responde al hecho
   imponible del art. 3.1.b) ISD; `civil_code_donation_scope_applies`, a los arts. 618 y 619 CC; la
   ganancia del donante, al art. 33.1 LIRPF. Un negocio gratuito sin liberalidad acreditada está
   dentro de la primera, fuera de la segunda y dentro de la ganancia; una retribución encubierta
   está fuera de las tres.
4. **`donee_taxpayer` es `optional`** para que el vértice sin hecho imponible no devuelva ninguna
   categoría de contribuyente; no se usa `DoneeOrFavouredParty` como valor «por defecto».
5. **La no sujeción del art. 3.2 no se disfraza.** Con una donación y un adquirente persona jurídica,
   el contribuyente publica `LegalEntityNotSubjectArticle3Two`, la obligación es `false` y la base es
   `Absent`, que es el contrato que ya fijó el `ADR 042` §1 para `W5-ISD-02`. Las dos condiciones del
   perceptor son excluyentes y se declaran por separado: un ente sin personalidad jurídica no cumple
   ninguna y la puerta no publica sujeto pasivo, igual que en `GaliciaIsdOrdinaryLiquidation`.
6. **Ningún importe se recalcula.** Los tres módulos invocados publican los importes; el adaptador
   solo decide si se publican. No hay producto, división ni redondeo nuevos (`ADR 003` §3.d).
7. **La puerta no afirma la obligación de pago.** `isd_donation_scope_applies` dice que la entrega
   es una transmisión gratuita «inter vivos» del art. 3.1.b) con el perceptor identificado —persona
   física o persona jurídica—, y por eso se publican las salidas del art. 5.b), incluida la no
   sujeción del art. 3.2. Que haya o no obligación lo publica `donee_obligation_to_pay_tax`, que es
   `false` con una persona jurídica aunque la puerta esté abierta: la exclusión del art. 3.2 es
   subjetiva y no una segunda condición del hecho imponible objetivo.
8. **Sin perceptor identificado no se publica sujeto pasivo.** Un ente sin personalidad jurídica no
   es persona física ni persona jurídica y el módulo no lo convierte en sociedad: la puerta queda en
   `false` y las tres salidas del donatario en `Absent`/`false`. Es la misma indeterminación que el
   adaptador de liquidación ordinaria declara con `Indeterminate` (`ADR 042` §2); aquí no se inventa
   un cuarto valor de contribuyente para nombrarla.
9. **La presunción del art. 4.2 se publica dentro de la puerta y no se re-decide.** El scope
   congelado ya devuelve `Absent` cuando el adquirente no está sujeto o cuando la excepción
   probatoria del menor destruye la presunción (`ADR 031` §1.1 y `ADR 042` §1.3). El adaptador no
   añade ni quita un requisito: si el llamador afirma los hechos del art. 4.2 sobre el negocio
   gratuito residual, la base se publica con esa presunción como hecho, porque el art. 4 presume el
   título y no la calificación civil.
10. **Lo que no modela.** La base imponible del art. 9.1.b), las reducciones del art. 20, la tarifa y
    el coeficiente son de `GaliciaIsdOrdinaryLiquidation` y de los tickets `W5-ISD-03` a
    `W5-ISD-GA-06`. El neto de la ganancia con los rendimientos del ahorro y con las pérdidas
    pendientes es contrato de `Tax_bases_integration.SavingsTaxBase`; el adaptador se detiene en el
    importe del donante.

```catala-metadata
# Arts. 618, 619 y 623 del Código Civil, arts. 3.1.a), 3.1.b), 3.1.c) y 5.b) de la Ley 29/1987 y
# arts. 33.1, 33.3.b), 34.1.a) y 36 de la Ley 35/2006: puerta de la liberalidad sobre el sujeto pasivo
# de la donación y donante como actor del IRPF. No crea preceptos: compone
# `IsdTransferClassification` (W5-ISD-01), `IsdDonationTaxpayer` (W5-ISD-02) y
# `CapitalGainOrLoss` (W1-08).
declaration scope GaliciaIsdDonationAndDonorIrpf:
  # CC arts. 618, 619 y 623 y art. 3.1.b) ISD: los hechos de la calificación, que resuelve
  # `IsdTransferClassification` con el orden del ADR 024 §6. El adaptador no recibe la naturaleza
  # como etiqueta.
  input liberality_proven content boolean
  input donee_acceptance_proven content boolean
  input merit_or_service_rendered_to_donor content boolean
  input service_constitutes_payable_debt content boolean
  input donee_bears_charge_below_value content boolean
  input onerous_consideration_paid content boolean
  input title_is_succession_or_life_insurance content boolean
  # Art. 33.3.c) LIRPF y art. 20.6 ISD: la donación de empresas o participaciones no genera ganancia
  # en el donante.
  input assets_covered_by_article_20_6 content boolean
  # Art. 5.b) ISD: «cuando sean personas físicas», el donatario o el favorecido. Es la condición
  # subjetiva del contribuyente y no una presunción de la naturaleza de la entrega.
  input recipient_is_physical_person content boolean
  # Art. 3.2 ISD: «Los incrementos de patrimonio [...] obtenidos por personas jurídicas, no están
  # sujetos a este impuesto». Es un hecho explícito y no el reverso de «persona física»: un ente sin
  # personalidad jurídica no es una persona jurídica y no se trata como sociedad.
  input recipient_is_legal_person content boolean
  # Art. 4.1 ISD: los dos hechos de la presunción y el plazo de prescripción al que remite.
  input wealth_decrease_recorded_by_administration content boolean
  input related_party_wealth_increase_within_prescription content boolean
  # Art. 4.2 ISD: la adquisición onerosa del ascendiente representante del menor y su excepción
  # probatoria.
  input onerous_acquisition_by_ascendant_as_minor_representative content boolean
  input minor_had_sufficient_prior_means_and_applied_them content boolean
  # Art. 4.3 ISD: el trámite de audiencia previo a la liquidación.
  input presumption_communicated_before_liquidation content boolean
  # Art. 4.2 ISD: la presunción alcanza al «valor de los bienes o derechos transmitidos».
  input transferred_assets_and_rights_value content money
  # Arts. 34.1.a), 35, 36 y 37 LIRPF: los hechos y los importes del cálculo general de la ganancia o
  # pérdida, ya determinados por el llamador. El título de transmisión lo fija el adaptador en
  # lucrativo y la transmisión en existente, porque la donación es una transmisión lucrativa.
  input asset_kind content Capital_gains_rules.CapitalAssetKind
  # Arts. 34.1.a) y 36 LIRPF: el donante pudo adquirir a título oneroso o lucrativo.
  input acquisition_title content Capital_gains_rules.TransferTitle
  input acquisition_amount content money
  input isd_acquisition_value content money
  input acquisition_market_value content money
  input investment_and_improvement_costs content money
  input acquisition_expenses_and_taxes content money
  input amortizations content money
  input transmission_amount content money
  input isd_transmission_value content money
  input normal_market_value content money
  input transmission_expenses_and_taxes content money
  input quotation_value content money
  input net_equity_value content money
  input three_year_average_results content money
  input independent_parties_price_evidence content boolean
  classification_scope scope Isd_transfer_and_taxable_event.IsdTransferClassification
  taxpayer_scope scope Isd_donation_taxpayer.IsdDonationTaxpayer
  donor_gain_scope scope Capital_gains_rules.CapitalGainOrLoss
  internal isd_gratuitous_transfer content boolean
  internal recipient_facts_coherent content boolean
  # Art. 3.1.b) ISD y CC arts. 618, 619 y 623: la naturaleza que publica la clasificación con los
  # hechos del llamador. Es un resultado discriminado, no una etiqueta de entrada.
  output transfer_nature content Isd_transfer_and_taxable_event.IsdTransferNature
  # Art. 3.1.b) y art. 5.b) ISD: la puerta de la donación y de las demás transmisiones lucrativas
  # «inter vivos» equiparables. `true` en las tres naturalezas gratuitas del precepto cuando los
  # hechos del perceptor son coherentes; `false` en el pago de una deuda exigible, en la entrega
  # onerosa y en el título sucesorio o seguro sobre la vida. Es la puerta de las salidas del
  # `W5-ISD-02`: sin ella no se publica contribuyente, ni obligación, ni base.
  output isd_donation_scope_applies content boolean
  # CC arts. 618 y 619: la puerta del scope de donaciones. `true` en la donación del art. 618 y en
  # la remuneratoria del art. 619 con servicios que no constituyen deuda exigible; `false` en el
  # negocio gratuito residual, en el pago de una deuda exigible, en la entrega onerosa y en el
  # título sucesorio o seguro sobre la vida.
  output civil_code_donation_scope_applies content boolean
  # CC art. 619 in fine: la retribución encubierta, que no es donación y que no puede obtener
  # contribuyente del art. 5.b) ISD ni base del art. 4.2 ISD.
  output hidden_remuneration_outside_donation_scope content boolean
  # Arts. 33.1 y 36 LIRPF: la clasificación auditada decide si el donante tiene ganancia o pérdida,
  # con la excepción del art. 33.3.c) para los bienes del art. 20.6 ISD.
  output donor_capital_gain_subject_to_personal_income_tax content boolean
  # Arts. 34.1.a) y 36 LIRPF: el importe de la ganancia o pérdida del donante, con su signo.
  # `Present` solo cuando la sujeción está afirmada; `Absent` en los desenlaces que no la tienen.
  output donor_capital_gain_or_loss content optional of money
  # Art. 5.b) ISD: el contribuyente del precepto —el donatario o el «favorecido»— dentro de la
  # puerta del art. 3.1.b), que no exige que la entrega sea donación del Código Civil: el negocio
  # gratuito residual publica al favorecido aunque `civil_code_donation_scope_applies` sea `false`.
  # La salida reproduce la categoría del scope congelado, de modo que dentro de la puerta puede ser
  # también la marca de no sujeción del art. 3.2 (`LegalEntityNotSubjectArticle3Two`) o la del menor
  # del art. 4.2; es `optional` para que el vértice fuera del hecho imponible no devuelva ninguna.
  output donee_taxpayer content optional of Isd_donation_taxpayer.IsdDonationTaxpayerKind
  # Art. 5.b) ISD: la obligación de pago dentro de la misma puerta del art. 3.1.b), y `false` fuera
  # de ella; dentro conserva la no sujeción del art. 3.2 cuando el adquirente es persona jurídica.
  output donee_obligation_to_pay_tax content boolean
  # Art. 4.2 ISD: la base presumida dentro de la puerta del art. 3.1.b), con los hechos del art. 4.2
  # tal como los aporta el llamador. El adaptador no resuelve la tensión entre una adquisición
  # onerosa del ascendiente —que la calificación lee como `OnerousTransmission` y cierra la puerta—
  # y la presunción del precepto: queda como `unknown` en ADR 055 §5.4.
  output donee_presumed_taxable_base content optional of money
```

## 6. Implementación

```catala
scope GaliciaIsdDonationAndDonorIrpf:
  # CC arts. 618, 619 y 623 y art. 3.1.b) ISD: los ocho hechos de la calificación, que resuelve el
  # scope auditado con el orden del ADR 024 §6.
  definition classification_scope.liberality_proven equals liberality_proven
  definition classification_scope.donee_acceptance_proven equals donee_acceptance_proven
  definition classification_scope.merit_or_service_rendered_to_donor equals
    merit_or_service_rendered_to_donor
  definition classification_scope.service_constitutes_payable_debt equals
    service_constitutes_payable_debt
  definition classification_scope.donee_bears_charge_below_value equals
    donee_bears_charge_below_value
  definition classification_scope.onerous_consideration_paid equals onerous_consideration_paid
  definition classification_scope.title_is_succession_or_life_insurance equals
    title_is_succession_or_life_insurance
  definition classification_scope.assets_covered_by_article_20_6 equals
    assets_covered_by_article_20_6

  # Art. 3.1.b) ISD y CC arts. 618, 619 y 623: el resultado discriminado de la calificación.
  definition transfer_nature equals classification_scope.transfer_nature

  # Art. 3.1.b) ISD: «la adquisición de bienes y derechos por donación o cualquier otro negocio
  # jurídico a título gratuito, «intervivos»». Las tres naturalezas gratuitas del precepto son las
  # que el impuesto grava; el pago de una deuda exigible y la entrega onerosa no están «a título
  # gratuito» y el título sucesorio o el seguro sobre la vida lo están por las letras a) y c) del
  # mismo número, fuera de la donación «inter vivos» que este adaptador modela.
  definition isd_gratuitous_transfer equals
    match transfer_nature with pattern
    -- LucrativeInterVivos: true
    -- RemuneratoryInterVivos: true
    -- OtherGratuitousInterVivos: true
    -- PayableServicePayment: false
    -- OnerousTransmission: false
    -- SuccessionOrLifeInsurance: false

  # Arts. 3.2 y 5.b) ISD: las dos condiciones del perceptor son excluyentes. Un ente sin
  # personalidad jurídica no cumple ninguna y el adaptador no lo convierte en sociedad: no publica
  # sujeto pasivo. La contradicción tampoco se resuelve por precedencia.
  definition recipient_facts_coherent equals
    (recipient_is_physical_person or recipient_is_legal_person)
    and not (recipient_is_physical_person and recipient_is_legal_person)

  # Arts. 3.1.b) y 5.b) ISD: la puerta de las salidas del sujeto pasivo. La retribución encubierta y
  # la entrega onerosa quedan fuera; el negocio gratuito residual del art. 3.1.b) entra, porque el
  # art. 5.b) obliga al «favorecido» en las «demás transmisiones lucrativas «inter vivos»
  # equiparables» aunque no sea donación del Código Civil (ADR 055 §2).
  definition isd_donation_scope_applies equals
    isd_gratuitous_transfer and recipient_facts_coherent

  # CC arts. 618 y 619: la donación del Código Civil. Las dos ramas de la donación son la del
  # art. 618 —con liberalidad y aceptación— y la remuneratoria del art. 619, que el texto llama
  # «también donación» cuando los servicios no constituyen deuda exigible. El negocio gratuito
  # residual del art. 3.1.b) ISD no acredita liberalidad ni aceptación y no es donación civil; el
  # pago de una deuda exigible, la entrega onerosa y el título sucesorio tampoco.
  definition civil_code_donation_scope_applies equals
    match transfer_nature with pattern
    -- LucrativeInterVivos: true
    -- RemuneratoryInterVivos: true
    -- OtherGratuitousInterVivos: false
    -- PayableServicePayment: false
    -- OnerousTransmission: false
    -- SuccessionOrLifeInsurance: false

  # CC art. 619 in fine: «siempre que no constituyan deudas exigibles». Con deuda exigible la
  # entrega es su pago y no una donación; es la retribución que no puede pasar por el scope de
  # donaciones.
  definition hidden_remuneration_outside_donation_scope equals
    transfer_nature = PayableServicePayment

  # Art. 5.b) ISD y arts. 4.1, 4.2 y 4.3 ISD: los hechos del sujeto pasivo y de las presunciones
  # entran al scope congelado tal cual. El adaptador no los reinterpreta: solo decide si sus
  # salidas se publican.
  definition taxpayer_scope.recipient_is_physical_person equals recipient_is_physical_person
  definition taxpayer_scope.wealth_decrease_recorded_by_administration equals
    wealth_decrease_recorded_by_administration
  definition taxpayer_scope.related_party_wealth_increase_within_prescription equals
    related_party_wealth_increase_within_prescription
  definition taxpayer_scope.onerous_acquisition_by_ascendant_as_minor_representative equals
    onerous_acquisition_by_ascendant_as_minor_representative
  definition taxpayer_scope.minor_had_sufficient_prior_means_and_applied_them equals
    minor_had_sufficient_prior_means_and_applied_them
  definition taxpayer_scope.presumption_communicated_before_liquidation equals
    presumption_communicated_before_liquidation
  definition taxpayer_scope.transferred_assets_and_rights_value equals
    transferred_assets_and_rights_value

  # Art. 5.b) ISD: el contribuyente de la donación y de las demás transmisiones lucrativas «inter
  # vivos» equiparables, solo dentro de la puerta del art. 3.1.b). Sobre una retribución encubierta
  # el scope congelado devolvería `DoneeOrFavouredParty`, y por eso esa salida no se publica: no hay
  # favorecido donde no hay liberalidad ni entrega gratuita.
  definition donee_taxpayer equals
    if isd_donation_scope_applies then
      Present content taxpayer_scope.taxpayer_kind
    else Absent

  # Art. 5.b) ISD: la obligación de pago sigue la misma puerta. Dentro de ella conserva el contrato
  # del scope congelado —incluida la no sujeción del art. 3.2 cuando el adquirente es persona
  # jurídica—, y fuera es `false`.
  definition donee_obligation_to_pay_tax equals
    isd_donation_scope_applies and taxpayer_scope.obligation_to_pay_tax

  # Art. 4.2 ISD: la base presumida solo se publica dentro de la puerta del art. 3.1.b). El scope
  # congelado ya devuelve `Absent` cuando no hay presunción del art. 4.2 o cuando el adquirente no
  # está sujeto (ADR 031 §1.1 y ADR 042 §1.3); el adaptador no la completa.
  definition donee_presumed_taxable_base equals
    if isd_donation_scope_applies then
      taxpayer_scope.presumed_taxable_base
    else Absent

  # Arts. 33.1, 33.3.b), 33.3.c) y 36 LIRPF: la clasificación auditada publica si el donante tiene
  # ganancia o pérdida. El adaptador la consume y no la deduce de nuevo.
  definition donor_capital_gain_subject_to_personal_income_tax equals
    classification_scope.donor_capital_gain_subject_to_personal_income_tax

  # Arts. 34.1.a), 35, 36 y 37 LIRPF: la donación es una transmisión lucrativa, así que el título
  # de transmisión y la existencia de transmisión no son entradas: son hechos del supuesto que el
  # adaptador modela. Los importes y el título de adquisición los aporta el llamador.
  definition donor_gain_scope.asset_kind equals asset_kind
  definition donor_gain_scope.is_transmission equals true
  definition donor_gain_scope.acquisition_title equals acquisition_title
  definition donor_gain_scope.transmission_title equals Lucrative
  definition donor_gain_scope.acquisition_amount equals acquisition_amount
  definition donor_gain_scope.isd_acquisition_value equals isd_acquisition_value
  definition donor_gain_scope.acquisition_market_value equals acquisition_market_value
  definition donor_gain_scope.investment_and_improvement_costs equals
    investment_and_improvement_costs
  definition donor_gain_scope.acquisition_expenses_and_taxes equals acquisition_expenses_and_taxes
  definition donor_gain_scope.amortizations equals amortizations
  definition donor_gain_scope.transmission_amount equals transmission_amount
  definition donor_gain_scope.isd_transmission_value equals isd_transmission_value
  definition donor_gain_scope.normal_market_value equals normal_market_value
  definition donor_gain_scope.transmission_expenses_and_taxes equals
    transmission_expenses_and_taxes
  definition donor_gain_scope.quotation_value equals quotation_value
  definition donor_gain_scope.net_equity_value equals net_equity_value
  definition donor_gain_scope.three_year_average_results equals three_year_average_results
  definition donor_gain_scope.independent_parties_price_evidence equals
    independent_parties_price_evidence

  # Arts. 34.1.a) y 36 LIRPF: el importe de la ganancia o pérdida del donante, con su signo y sin
  # acotarlo en `$0` (ADR 003 §4.1 y §4.4). Se publica solo cuando la sujeción está afirmada: el
  # pago de una deuda exigible, la entrega onerosa, el título sucesorio y la donación de bienes del
  # art. 20.6 ISD no generan ganancia lucrativa en el donante.
  definition donor_capital_gain_or_loss equals
    if donor_capital_gain_subject_to_personal_income_tax then
      Present content donor_gain_scope.capital_gain_or_loss
    else Absent
```

## 7. Qué se prueba

`src/ccaa/tests/test_galicia_isd_donation_and_donor_irpf.catala_en.md` cubre: la donación del art.
618 con ganancia y con pérdida; la donación remuneratoria del art. 619; la retribución encubierta,
que no obtiene ningún actor; la venta onerosa; **el título sucesorio o el seguro sobre la vida de
los arts. 3.1.a) y 3.1.c) ISD**, que no abre esta puerta y no publica actor alguno; el negocio
gratuito residual, con favorecido obligado al pago del art. 5.b) ISD, fuera de la donación civil y
con ganancia del donante; la donación de bienes del art. 20.6 ISD, sin ganancia; el adquirente
persona jurídica del art. 3.2; el ente sin personalidad jurídica y los hechos contradictorios del
perceptor; las presunciones del art. 4.1 y 4.2; y las fronteras del valor transmitido en `$0`,
`$0.01` y un importe negativo. Las seis naturalezas de `IsdTransferNature` quedan ejercidas.

`src/ccaa/tests/test_galicia_isd_donation_and_donor_irpf_oracle.catala_en.md` es el test del Oracle
del ticket: los esperados de sus casos 1 a 13 se derivan del texto fijado y del contrato declarado
aquí, no de las definiciones de la implementación. Ese fichero **no** acredita una redacción ciega
anterior a este
módulo —ambos entraron en el mismo commit— y su aceptación independiente sigue pendiente
(`AGENTS.md` §2 y §5.2). Su caso 14 (título sucesorio) lo añadió el integrador en la corrección de
la auditoría con el mismo vector que el caso 15 de este test, así que **no** cuenta como segunda
derivación independiente y espera una pasada ciega del rol Oracle.
