> Using Isd_donation_reductions

# Tests de frontera — `Isd_donation_reductions` (W5-ISD-04, arts. 20.1, 20.5, 20.6 y 20.7 ISD y art. 48.1 de la Ley 22/2009)

## 0. Cobertura

`IsdFamilyBusinessDonationReduction` (art. 20.6): el parentesco del donatario, que forma parte del
supuesto («en favor del cónyuge, descendientes o adoptados») y se prueba por sus dos lados; las
condiciones de las letras a) a c) más la exención del apartado octavo del art. 4 de la Ley 19/1991;
la disyunción interna de la letra a) —edad o incapacidad permanente absoluta o de gran invalidez—; la
frontera de los 65 años en `64`, `65` y `66`; el 95 por 100 del valor de adquisición; el suelo de `$0`
con un valor de adquisición negativo; y el redondeo único del producto en el céntimo que lo hace
cambiar de lado.

`IsdHistoricalHeritageDonationReduction` (art. 20.7): la remisión a las letras a) y c) del apartado 6
—sin la letra b), que el texto no nombra—, los dos requisitos propios del apartado 7 (parentesco y
integración en el Patrimonio Histórico), el 95 por 100 y el mismo suelo de `$0`.

`IsdDonationTaxableBaseReductions` (arts. 20.1, 20.5 ISD y 48.1.a) de la Ley 22/2009): el orden
Estado → Comunidad, la sustitución de la reducción estatal por la mejora autonómica, la desactivación
de las autonómicas cuando la Comunidad no las regula o su normativa no resulta aplicable, la base que
no puede resultar negativa, los dos extremos del recorrido de una lista (vacía y de un elemento) y las
reducciones que agotan o superan la base.

Cada umbral en dinero se prueba en su frontera: `$0` en `$0.00` y en `$0.01`, y el efecto del 95 por 100
en el céntimo que separa dos redondeos (`$1,000.01` frente a `$1,000.02`). El plazo de diez años del
art. 20.6.c) no se computa en este módulo: la spec congelada recibe su cumplimiento ya valorado en
`donee_keeps_assets_and_wealth_tax_exemption` (ADR 003 §4.2), así que la frontera de los diez años se
prueba por los dos lados de ese booleano y no con fechas.

## 1. Art. 20.6 — reducción del 95 por 100 de la empresa familiar

```catala
#[test]
declaration scope Test_Empresa_Familiar_Todos_Los_Requisitos:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Todos_Los_Requisitos:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $190,000.00
```
```catala
#[test]
declaration scope Test_Empresa_Familiar_Edad_66:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Edad_66:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $190,000.00
```
```catala
#[test]
declaration scope Test_Empresa_Familiar_Edad_64:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Edad_64:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Empresa_Familiar_Incapacidad_Con_Edad_Menor:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Incapacidad_Con_Edad_Menor:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $10,000.00
  definition result.donor_completed_age equals 40
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $9,500.00
```
```catala
#[test]
declaration scope Test_Empresa_Familiar_Sin_Cese_De_Funciones:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Sin_Cese_De_Funciones:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donor_ceased_director_functions_and_remuneration equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Empresa_Familiar_Sin_Mantenimiento_Del_Donatario:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Sin_Mantenimiento_Del_Donatario:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals false
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Empresa_Familiar_Sin_Exencion_Del_Patrimonio:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Sin_Exencion_Del_Patrimonio:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals false
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Empresa_Familiar_Valor_Cero:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Valor_Cero:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $0.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Empresa_Familiar_Valor_Un_Centimo:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Valor_Un_Centimo:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $0.01
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $0.01
```
```catala
#[test]
declaration scope Test_Empresa_Familiar_Redondeo_950_01:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Redondeo_950_01:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $1,000.01
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction = $950.01
```
```catala
#[test]
declaration scope Test_Empresa_Familiar_Redondeo_950_02:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Redondeo_950_02:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $1,000.02
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction = $950.02
```
```catala
#[test]
declaration scope Test_Empresa_Familiar_Valor_Negativo:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Valor_Negativo:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals -$1,234.56
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Empresa_Familiar_Reduccion_Menor_Que_Un_Centimo:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Reduccion_Menor_Que_Un_Centimo:
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donated_business_acquisition_value equals $0.01
  definition result.donor_completed_age equals 100
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $0.01
```
```catala
#[test]
declaration scope Test_Empresa_Familiar_Sin_Parentesco:
  output result scope Isd_donation_reductions.IsdFamilyBusinessDonationReduction

scope Test_Empresa_Familiar_Sin_Parentesco:
  definition result.donee_relationship_within_allowed_degrees equals false
  definition result.donated_business_acquisition_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.assets_covered_by_wealth_tax_business_exemption equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

## 2. Art. 20.7 — reducción del 95 por 100 del Patrimonio Histórico

```catala
#[test]
declaration scope Test_Patrimonio_Historico_Aplica:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Patrimonio_Historico_Aplica:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $190,000.00
```
```catala
#[test]
declaration scope Test_Patrimonio_Historico_Edad_64:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Patrimonio_Historico_Edad_64:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = false
  assertion result.historical_heritage_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Patrimonio_Historico_Edad_66:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Patrimonio_Historico_Edad_66:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $190,000.00
```
```catala
#[test]
declaration scope Test_Patrimonio_Historico_Sin_Parentesco:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Patrimonio_Historico_Sin_Parentesco:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals false
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = false
  assertion result.historical_heritage_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Patrimonio_Historico_Sin_Proteccion:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Patrimonio_Historico_Sin_Proteccion:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals false
  assertion result.historical_heritage_reduction_applies = false
  assertion result.historical_heritage_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Patrimonio_Historico_Sin_Mantenimiento:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Patrimonio_Historico_Sin_Mantenimiento:
  definition result.donated_cultural_assets_value equals $200,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals false
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = false
  assertion result.historical_heritage_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Patrimonio_Historico_Incapacidad_Con_Edad_Menor:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Patrimonio_Historico_Incapacidad_Con_Edad_Menor:
  definition result.donated_cultural_assets_value equals $3,000.00
  definition result.donor_completed_age equals 40
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $2,850.00
```
```catala
#[test]
declaration scope Test_Patrimonio_Historico_Valor_Cero:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Patrimonio_Historico_Valor_Cero:
  definition result.donated_cultural_assets_value equals $0.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Patrimonio_Historico_Valor_Un_Centimo:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Patrimonio_Historico_Valor_Un_Centimo:
  definition result.donated_cultural_assets_value equals $0.01
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $0.01
```
```catala
#[test]
declaration scope Test_Patrimonio_Historico_Redondeo_950_01:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Patrimonio_Historico_Redondeo_950_01:
  definition result.donated_cultural_assets_value equals $1,000.01
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction = $950.01
```
```catala
#[test]
declaration scope Test_Patrimonio_Historico_Valor_Negativo:
  output result scope Isd_donation_reductions.IsdHistoricalHeritageDonationReduction

scope Test_Patrimonio_Historico_Valor_Negativo:
  definition result.donated_cultural_assets_value equals -$1,234.56
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donee_keeps_assets_and_wealth_tax_exemption equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.assets_covered_by_historical_heritage_protection equals true
  assertion result.historical_heritage_reduction_applies = true
  assertion result.historical_heritage_reduction = $0.00
```

## 3. Arts. 20.1 y 20.5 ISD y art. 48.1.a) de la Ley 22/2009 — base liquidable de la donación

```catala
#[test]
declaration scope Test_Base_Sin_Reducciones_Listas_Vacias:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Sin_Reducciones_Listas_Vacias:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $100,000.00
  assertion result.taxable_base = $100,000.00
```
```catala
#[test]
declaration scope Test_Base_Solo_Estatal_Lista_Unitaria:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Solo_Estatal_Lista_Unitaria:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $50,000.00
      -- reduction_origin: State
      -- replaced_state_reduction_amount: Absent
    }]
  definition result.regional_reductions equals []
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $50,000.00
  assertion result.taxable_base = $50,000.00
```
```catala
#[test]
declaration scope Test_Base_Estatal_Y_Autonomica:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Estatal_Y_Autonomica:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $50,000.00
      -- reduction_origin: State
      -- replaced_state_reduction_amount: Absent
    }]
  definition result.regional_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $30,000.00
      -- reduction_origin: RegionalOwn
      -- replaced_state_reduction_amount: Absent
    }]
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $50,000.00
  assertion result.taxable_base = $20,000.00
```
```catala
#[test]
declaration scope Test_Base_Sin_Reducciones_Autonomicas_Reguladas:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Sin_Reducciones_Autonomicas_Reguladas:
  definition result.regional_reductions_regulated equals false
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $50,000.00
      -- reduction_origin: State
      -- replaced_state_reduction_amount: Absent
    }]
  definition result.regional_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $30,000.00
      -- reduction_origin: RegionalOwn
      -- replaced_state_reduction_amount: Absent
    }]
  assertion result.regional_reductions_apply = false
  assertion result.taxable_base_after_state_reductions = $50,000.00
  assertion result.taxable_base = $50,000.00
```
```catala
#[test]
declaration scope Test_Base_Normativa_Autonomica_No_Aplicable:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Normativa_Autonomica_No_Aplicable:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals false
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $50,000.00
      -- reduction_origin: State
      -- replaced_state_reduction_amount: Absent
    }]
  definition result.regional_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $30,000.00
      -- reduction_origin: RegionalOwn
      -- replaced_state_reduction_amount: Absent
    }]
  assertion result.regional_reductions_apply = false
  assertion result.taxable_base_after_state_reductions = $50,000.00
  assertion result.taxable_base = $50,000.00
```
```catala
#[test]
declaration scope Test_Base_Mejora_Autonomica_Sustituye_La_Estatal:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Mejora_Autonomica_Sustituye_La_Estatal:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $30,000.00
      -- reduction_origin: State
      -- replaced_state_reduction_amount: Absent
    }]
  definition result.regional_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $40,000.00
      -- reduction_origin: RegionalImprovementOfStateReduction
      -- replaced_state_reduction_amount: Present content $30,000.00
    }]
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $100,000.00
  assertion result.taxable_base = $60,000.00
```
```catala
#[test]
declaration scope Test_Base_Mejora_Mayor_Que_La_Reduccion_Estatal:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Mejora_Mayor_Que_La_Reduccion_Estatal:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $30,000.00
      -- reduction_origin: State
      -- replaced_state_reduction_amount: Absent
    }]
  definition result.regional_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $40,000.00
      -- reduction_origin: RegionalImprovementOfStateReduction
      -- replaced_state_reduction_amount: Present content $50,000.00
    }]
  assertion result.regional_reductions_apply = true
  assertion result.taxable_base_after_state_reductions = $100,000.00
  assertion result.taxable_base = $60,000.00
```
```catala
#[test]
declaration scope Test_Base_Mejora_Con_Normativa_No_Aplicable:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Mejora_Con_Normativa_No_Aplicable:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals false
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $30,000.00
      -- reduction_origin: State
      -- replaced_state_reduction_amount: Absent
    }]
  definition result.regional_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $40,000.00
      -- reduction_origin: RegionalImprovementOfStateReduction
      -- replaced_state_reduction_amount: Present content $30,000.00
    }]
  assertion result.regional_reductions_apply = false
  assertion result.taxable_base_after_state_reductions = $70,000.00
  assertion result.taxable_base = $70,000.00
```
```catala
#[test]
declaration scope Test_Base_Cero:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Cero:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $0.00
  definition result.state_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $1,000.00
      -- reduction_origin: State
      -- replaced_state_reduction_amount: Absent
    }]
  definition result.regional_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $500.00
      -- reduction_origin: RegionalOwn
      -- replaced_state_reduction_amount: Absent
    }]
  assertion result.taxable_base_after_state_reductions = $0.00
  assertion result.taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Base_Un_Centimo:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Un_Centimo:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $0.01
  definition result.state_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $1,000.00
      -- reduction_origin: State
      -- replaced_state_reduction_amount: Absent
    }]
  definition result.regional_reductions equals []
  assertion result.taxable_base_after_state_reductions = $0.00
  assertion result.taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Base_Reduccion_Estatal_Agota_La_Base:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Reduccion_Estatal_Agota_La_Base:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $10,000.00
  definition result.state_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $15,000.00
      -- reduction_origin: State
      -- replaced_state_reduction_amount: Absent
    }]
  definition result.regional_reductions equals []
  assertion result.taxable_base_after_state_reductions = $0.00
  assertion result.taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Base_Reduccion_Autonomica_Agota_La_Base:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Reduccion_Autonomica_Agota_La_Base:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $20,000.00
  definition result.state_reductions equals []
  definition result.regional_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $30,000.00
      -- reduction_origin: RegionalOwn
      -- replaced_state_reduction_amount: Absent
    }]
  assertion result.taxable_base_after_state_reductions = $20,000.00
  assertion result.taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Base_Imponible_Negativa:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Imponible_Negativa:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals -$1,234.56
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  assertion result.taxable_base_after_state_reductions = $0.00
  assertion result.taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Base_Reduccion_Negativa:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Reduccion_Negativa:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: -$5,000.00
      -- reduction_origin: State
      -- replaced_state_reduction_amount: Absent
    }]
  definition result.regional_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: -$2,000.00
      -- reduction_origin: RegionalOwn
      -- replaced_state_reduction_amount: Absent
    }]
  assertion result.taxable_base_after_state_reductions = $100,000.00
  assertion result.taxable_base = $100,000.00
```
```catala
#[test]
declaration scope Test_Base_Varias_Reducciones_De_Cada_Origen:
  output result scope Isd_donation_reductions.IsdDonationTaxableBaseReductions

scope Test_Base_Varias_Reducciones_De_Cada_Origen:
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.taxable_base_before_reductions equals $100,000.00
  definition result.state_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $20,000.00
      -- reduction_origin: State
      -- replaced_state_reduction_amount: Absent
    };
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $10,000.00
      -- reduction_origin: State
      -- replaced_state_reduction_amount: Absent
    }]
  definition result.regional_reductions equals [
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $5,000.00
      -- reduction_origin: RegionalImprovementOfStateReduction
      -- replaced_state_reduction_amount: Present content $10,000.00
    };
    Isd_donation_reductions.IsdDonationReduction {
      -- reduction_amount: $4,000.00
      -- reduction_origin: RegionalOwn
      -- replaced_state_reduction_amount: Absent
    }]
  assertion result.taxable_base_after_state_reductions = $80,000.00
  assertion result.taxable_base = $71,000.00
```
