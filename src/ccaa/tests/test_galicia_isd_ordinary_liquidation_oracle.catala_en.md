> Using Galicia_isd_ordinary_liquidation
> Using Isd_transfer_and_taxable_event
> Using Isd_state_tariff_and_tax

# Oracle ciego — adaptador de liquidación ordinaria de la donación (Galicia, ejercicio 2026)

Casos **sintéticos**, inventados y sin datos personales. Los importes están deducidos a mano desde el
texto fijado —ISD arts. 3.1, 3.2, 9.1.b, 20, 21 y 22; Decreto Legislativo 1/2011 de Galicia, arts. 9
y 10— y desde las tablas de `Isd_state_tariff_and_tax`, `Galicia_isd_tariff` y
`Galicia_isd_multiplier_coefficient`. El rol Oracle los calculó **antes** de leer el adaptador y su
test de Coder; no se copiaron de una ejecución. No son liquidaciones reales ni se presentan ante la
AEAT.

Redondeo: un solo paso a `money` por magnitud legal; el coeficiente es `decimal` de cuatro decimales
y no se redondea (`ADR 003` §3.c.1 y §3.e.3).

## O1. Escala y coeficiente gallegos (art. 9.b y art. 10)

```catala
#[test]
declaration scope Test_Oracle_Galicia_Escala_Y_Coeficiente:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Oracle_Galicia_Escala_Y_Coeficiente:
  # Base liquidable 100.000,00; grupo II; donación en escritura pública; patrimonio preexistente 0.
  # Art. 9.b): 100.000,00 × 5 % = 5.000,00. Art. 10: coeficiente 1,0000 → 5.000,00.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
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
  assertion result.liquidation_status = Determined
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.gross_tax = Present content $5,000.00
  assertion result.multiplier_coefficient = Present content 1.0
  assertion result.tax_liability = Present content $5,000.00
```

## O2. Escala y coeficiente estatales (arts. 21.2 y 22.2)

```catala
#[test]
declaration scope Test_Oracle_Estatal_Escala_Y_Coeficiente:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Oracle_Estatal_Escala_Y_Coeficiente:
  # Hasta 79.880,52 la cuota acumulada es 9.166,06; el resto, 20.119,48 × 16,15 % = 3.249,30.
  # Cuota íntegra 12.415,36; coeficiente estatal 1,0000; cuota 12.415,36.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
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
  definition result.regional_coefficients_approved equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Determined
  assertion result.gross_tax = Present content $12,415.36
  assertion result.multiplier_coefficient = Present content 1.0
  assertion result.tax_liability = Present content $12,415.36
```

## O3. Escala gallega con coeficiente estatal (art. 22.2)

```catala
#[test]
declaration scope Test_Oracle_Galicia_Con_Coeficiente_Estatal:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Oracle_Galicia_Con_Coeficiente_Estatal:
  # Cuota íntegra gallega 5.000,00; coeficiente estatal del grupo II con patrimonio 500.000,00
  # («De más de 402.678,11 a 2.007.380,43») = 1,0500; cuota 5.250,00. La reducción del exceso del
  # art. 22.2 no opera: 5.250,00 − 5.000,00 = 250,00 < 500.000,00 − 402.678,11 = 97.321,89.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $500,000.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Determined
  assertion result.gross_tax = Present content $5,000.00
  assertion result.multiplier_coefficient = Present content 1.05
  assertion result.tax_liability = Present content $5,250.00
```

## O4. Escala estatal con coeficiente gallego (art. 22.1): la combinación cruzada

```catala
#[test]
declaration scope Test_Oracle_Estatal_Con_Coeficiente_Gallego:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Oracle_Estatal_Con_Coeficiente_Gallego:
  # Cuota íntegra estatal 12.415,36; coeficiente gallego del grupo II = 1,0000; cuota 12.415,36.
  # Con el coeficiente estatal (1,0500) habría sido 13.036,13: el caso discrimina la independencia
  # de los arts. 21 y 22.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $500,000.00
  definition result.regional_scale_approved equals false
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Determined
  assertion result.gross_tax = Present content $12,415.36
  assertion result.multiplier_coefficient = Present content 1.0
  assertion result.tax_liability = Present content $12,415.36
```

## O5. Donación sin escritura pública: letra a) del art. 9 gallego

```catala
#[test]
declaration scope Test_Oracle_Sin_Escritura_Letra_A:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Oracle_Sin_Escritura_Letra_A:
  # Art. 9.a): 50.000,00 × 5 % = 2.500,00; (100.000,00 − 50.000,00) × 7 % = 3.500,00.
  # Cuota íntegra 6.000,00.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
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
  definition result.donation_formalized_in_public_deed equals false
  assertion result.liquidation_status = Determined
  assertion result.gross_tax = Present content $6,000.00
  assertion result.tax_liability = Present content $6,000.00
```

## O6. Grupo IV por la letra c) y coeficiente gallego

```catala
#[test]
declaration scope Test_Oracle_Grupo_IV_Letra_C:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Oracle_Grupo_IV_Letra_C:
  # Art. 9.c): la tabla de los grupos III y IV coincide con la estatal del art. 21.2, de modo que
  # 100.000,00 dan 12.415,36. Art. 10: coeficiente 2,0000 en el primer tramo; cuota 24.830,72.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Determined
  assertion result.gross_tax = Present content $12,415.36
  assertion result.multiplier_coefficient = Present content 2.0
  assertion result.tax_liability = Present content $24,830.72
```

## O7. Venta onerosa: fuera del hecho imponible de la donación

```catala
#[test]
declaration scope Test_Oracle_Venta_Onerosa_Indeterminada:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Oracle_Venta_Onerosa_Indeterminada:
  # Art. 3.1.b) ISD: la contraprestación onerosa no es «a título gratuito». La condición de persona
  # física del perceptor no convierte la venta en donación.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals true
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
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
  assertion result.liquidation_status = Indeterminate
  assertion result.transfer_nature = OnerousTransmission
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.gross_tax = Absent
  assertion result.multiplier_coefficient = Absent
  assertion result.tax_liability = Absent
```

## O8. Persona jurídica: no sujeción del art. 3.2

```catala
#[test]
declaration scope Test_Oracle_Persona_Juridica_No_Sujeta:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Oracle_Persona_Juridica_No_Sujeta:
  # Art. 3.2 ISD: el incremento obtenido por una persona jurídica no está sujeto. No se publica
  # base ni cuota, ni una cuota cero.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals true
  definition result.recipient_is_physical_person equals false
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
  assertion result.liquidation_status = NotSubjectArticle3Two
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.gross_tax = Absent
  assertion result.multiplier_coefficient = Absent
  assertion result.tax_liability = Absent
```

## O9. Ente sin personalidad jurídica: indeterminado, no sociedad

```catala
#[test]
declaration scope Test_Oracle_Ente_Sin_Personalidad_Indeterminado:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Oracle_Ente_Sin_Personalidad_Indeterminado:
  # Art. 3.2 ISD solo excluye a las personas jurídicas; el ente sin personalidad no es persona
  # jurídica ni persona física y no se presume contribuyente.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals false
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
  assertion result.liquidation_status = Indeterminate
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.gross_tax = Absent
  assertion result.multiplier_coefficient = Absent
  assertion result.tax_liability = Absent
```

## O10. Fronteras de la base: $0 y $0,01

```catala
#[test]
declaration scope Test_Oracle_Base_Cero_Y_Un_Centimo:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Oracle_Base_Cero_Y_Un_Centimo:
  # Base 0,01: 0,01 × 5 % = 0,0005, que redondea a 0,00. La base se publica con su céntimo.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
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
  assertion result.liquidation_status = Determined
  assertion result.taxable_base = Present content $0.01
  assertion result.gross_tax = Present content $0.00
  assertion result.tax_liability = Present content $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Base_Cero:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Oracle_Base_Cero:
  # Base 0,00: la liquidación existe, porque hay sujeto; la cuota es 0,00.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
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
  assertion result.liquidation_status = Determined
  assertion result.taxable_base = Present content $0.00
  assertion result.gross_tax = Present content $0.00
  assertion result.tax_liability = Present content $0.00
```

## O11. Base negativa: dato fuera de dominio que no se corrige

```catala
#[test]
declaration scope Test_Oracle_Base_Negativa:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Oracle_Base_Negativa:
  # El art. 9.1.b) no acota el valor a cero; el art. 20 aplica el suelo a la base liquidable.
  # La base imponible se publica con su signo y la cuota es 0,00 (ADR 003 §4.1 y §4.4).
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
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
  assertion result.liquidation_status = Determined
  assertion result.taxable_base = Present content -$1,234.56
  assertion result.taxable_base_after_reductions = Present content $0.00
  assertion result.gross_tax = Present content $0.00
  assertion result.tax_liability = Present content $0.00
```

## Límites de este fichero

- **Independencia.** Este Oracle no leyó el adaptador ni su test de Coder para calcular los importes;
  partió del BOE fijado y de las tablas de los módulos auditados.
- **Dudas declaradas.** El negocio gratuito residual del art. 3.1.b) ISD y la presunción del art. 4.2
  no se liquidan aquí: el adaptador devuelve `Indeterminate` y la lectura queda para el auditor de
  contrato (`ADR 042` §2.4).
- **Sin contraste AEAT.** Ninguna cifra está contrastada con el Manual Práctico ni con Renta WEB
  Open.
