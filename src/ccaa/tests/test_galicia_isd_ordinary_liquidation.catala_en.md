> Using Galicia_isd_ordinary_liquidation
> Using Isd_donation_taxpayer
> Using Isd_state_tariff_and_tax

# Tests — adaptador de la liquidación ordinaria de la donación (cadena calificación → base → cuota)

Casos **sintéticos**, inventados y sin datos personales: no son liquidaciones reales ni se presentan
ante la AEAT. Cada valor esperado está calculado a mano desde el articulado que invocan los *scope*
encadenados —ISD arts. 3.2, 4, 5.b), 9.1.b), 20, 21 y 22; Decreto Legislativo 1/2011 de Galicia,
arts. 8, 9 y 10— y desde las tablas transcritas en `Isd_state_tariff_and_tax`,
`Galicia_isd_tariff` y `Galicia_isd_multiplier_coefficient`. El adaptador no crea preceptos: se
prueba que elige **una sola** tarifa y **un solo** coeficiente y que no publica importes si el
adquirente no está sujeto (`ADR 042` §1.3 y §2).

Umbral del adaptador: `$0` sobre la base imponible, que es la frontera de la escala y de la magnitud
(`$0`, `$0.01` y un importe negativo fuera de dominio, `ADR 003` §4.4).

## 1. Donación sujeta con la tarifa gallega (art. 9.b) y art. 10)

```catala
#[test]
declaration scope Test_Adapter_Donacion_Sujeta_Tarifa_Gallega:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Donacion_Sujeta_Tarifa_Gallega:
  # Hechos: donatario persona física, sin presunciones del art. 4, donación en escritura pública,
  # grupo II, patrimonio preexistente $0, base imponible $100,000.00 y ninguna reducción.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.subject_to_tax = true
  # Art. 9.1.b): $100,000.00 − $0.00 − $0.00. Sin reducciones, la liquidable coincide (art. 20.5).
  assertion result.taxable_base = Present content $100,000.00
  assertion result.taxable_base_after_reductions = Present content $100,000.00
  # Art. 21.1 y art. 9.b) gallego: $100,000.00 × 5 % = $5,000.00.
  assertion result.tariff_origin = Present content GaliciaRegionalTariff
  assertion result.gross_tax = Present content $5,000.00
  # Art. 10 gallego: grupo II con patrimonio preexistente de $0 → coeficiente 1.
  assertion result.multiplier_coefficient = Present content 1.0
  assertion result.tax_liability = Present content $5,000.00
```

## 2. Donación sujeta con la tarifa estatal (art. 21.2): una sola tarifa

```catala
#[test]
declaration scope Test_Adapter_Donacion_Sujeta_Tarifa_Estatal:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Donacion_Sujeta_Tarifa_Estatal:
  # Los mismos hechos que el caso 1 con una sola variable distinta: la Comunidad no ha aprobado la
  # escala, de modo que rige la del art. 21.2 ISD y no la gallega.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals false
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.subject_to_tax = true
  assertion result.tariff_origin = Present content StateTariff
  # Art. 21.2: 9,166.06 del tramo hasta 79.880,52 más 20.119,48 × 16,15 % = 3.249,30 → 12.415,36.
  # No se suma la cuota gallega del caso 1: la suma de las dos escalas gravaría dos veces la misma
  # base liquidable.
  assertion result.gross_tax = Present content $12,415.36
  # Art. 22.2: grupo II con patrimonio preexistente $0 → coeficiente 1.
  assertion result.multiplier_coefficient = Present content 1.0
  assertion result.tax_liability = Present content $12,415.36
```

## 3. Tarifa gallega con el coeficiente estatal (art. 22.2): un solo coeficiente

```catala
#[test]
declaration scope Test_Adapter_Tarifa_Gallega_Coeficiente_Estatal:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Tarifa_Gallega_Coeficiente_Estatal:
  # Art. 21.1 y art. 9.b) gallego: la escala autonómica rige. Art. 22.2 ISD: la Comunidad no ha
  # aprobado el coeficiente, así que se aplica el estatal sobre la cuota íntegra gallega.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  # Art. 22.2: «De más de 402.678,11 a 2.007.380,43» → coeficiente 1,0500 en los grupos I y II.
  definition result.preexisting_wealth equals $500,000.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.subject_to_tax = true
  assertion result.tariff_origin = Present content GaliciaRegionalTariff
  assertion result.gross_tax = Present content $5,000.00
  assertion result.multiplier_coefficient = Present content 1.05
  # Art. 22.1: $5,000.00 × 1,0500 = $5,250.00, una sola vez.
  assertion result.tax_liability = Present content $5,250.00
```

## 4. Adquirente persona jurídica (art. 3.2): ni cuota ni base consumible

```catala
#[test]
declaration scope Test_Adapter_Adquirente_Persona_Juridica:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Adquirente_Persona_Juridica:
  # Art. 3.2 ISD: «Los incrementos de patrimonio [...] obtenidos por personas jurídicas, no están
  # sujetos a este impuesto». El llamador afirma además los hechos del art. 4.2: la no sujeción se
  # publica y no se convierte en una donación gratuita ni en una cuota cero (ADR 042 §1.3).
  definition result.recipient_is_physical_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.asset_value equals $250,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.taxpayer_kind = LegalEntityNotSubjectArticle3Two
  assertion result.subject_to_tax = false
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.gross_tax = Absent
  assertion result.multiplier_coefficient = Absent
  assertion result.tax_liability = Absent
```

## 5. Fronteras de `$0` en la base imponible

```catala
#[test]
declaration scope Test_Adapter_Base_Cero:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Base_Cero:
  # Frontera inferior de la escala: base imponible exactamente $0. La cuota es $0 y la liquidación
  # existe, porque hay sujeto.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.asset_value equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.subject_to_tax = true
  assertion result.taxable_base = Present content $0.00
  assertion result.taxable_base_after_reductions = Present content $0.00
  assertion result.gross_tax = Present content $0.00
  assertion result.multiplier_coefficient = Present content 1.0
  assertion result.tax_liability = Present content $0.00
```

```catala
#[test]
declaration scope Test_Adapter_Base_Un_Centimo:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Base_Un_Centimo:
  # Punto superior de la frontera: $0.01 × 5 % = $0.0005, que redondea a $0.00. La base se publica
  # con su céntimo y la cuota es cero: el adaptador no inventa un importe para la escala.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.asset_value equals $0.01
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.taxable_base = Present content $0.01
  assertion result.taxable_base_after_reductions = Present content $0.01
  assertion result.gross_tax = Present content $0.00
  assertion result.tax_liability = Present content $0.00
```

```catala
#[test]
declaration scope Test_Adapter_Base_Negativa_Fuera_De_Dominio:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Base_Negativa_Fuera_De_Dominio:
  # Un valor transmitido negativo es un dato fuera de dominio del llamador (ADR 003 §4.4). El
  # adaptador no lo recorta: la base imponible se publica con su signo y la base liquidable aplica
  # el suelo del art. 20 ISD, de modo que la cuota es cero y el dato no se esconde.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.asset_value equals -$1,234.56
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.subject_to_tax = true
  assertion result.taxable_base = Present content -$1,234.56
  assertion result.taxable_base_after_reductions = Present content $0.00
  assertion result.gross_tax = Present content $0.00
  assertion result.tax_liability = Present content $0.00
```

## Cobertura y límites de este fichero

- **Cadena completa.** Los seis casos recorren calificación (arts. 3.2, 4 y 5.b), base imponible
  (art. 9.1.b), base liquidable (art. 20) y cuota (arts. 21 y 22, con las escalas estatal y gallega
  y los dos coeficientes).
- **Una sola tarifa.** El caso 2 fija la cuota estatal donde el caso 1 fija la gallega para la misma
  base: si el adaptador sumara las dos escalas, el esperado del caso 2 sería la suma y el test
  fallaría.
- **Un solo coeficiente.** El caso 3 aplica el coeficiente estatal sobre la cuota gallega y fija
  `$5,250.00`, no `$5,000.00`; con los coeficientes autonómicos aprobados el caso 1 fija `$5,000.00`.
- **No sujeción.** El caso 4 fija las seis magnitudes en `Absent`: el adaptador no publica una base
  ni una cuota de un incremento no sujeto (ADR 042 §1.3).
- **Fuera de alcance.** El adaptador no recalcula el valor del bien (arts. 9.2 y 9.3), las cargas y
  deudas (arts. 16 y 17) ni el importe de cada reducción (art. 20): entran ya determinados por el
  llamador. Tampoco modela las adquisiciones `mortis causa`, los pactos sucesorios ni la capa de
  Madrid o de Illes Balears, que quedan fuera de esta entrega.
- **Sin contraste AEAT.** Ninguna cifra está contrastada con el Manual Práctico ni con Renta WEB
  Open: el cierre es técnico y sintético, no una declaración ante la AEAT.
