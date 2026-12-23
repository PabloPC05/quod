> Using Valencia_tax_liability

# Tests de frontera — W2-CV-24

La letra t) aplica el 10 % cuando hay dos o más descendientes con derecho al mínimo y la suma de
bases imponibles familiares no supera $30,000.00. La base del porcentaje es la cuota íntegra
autonómica menos la mitad del art. 68.2 a 68.5, las deducciones autonómicas y la parte autonómica de
la DA 48.ª, con suelo en cero antes del porcentaje. El resultado líquido del art. 77 descuenta la
mitad del art. 68, las deducciones autonómicas y la letra t), y tiene suelo en cero.

Se prueban los puntos de la frontera del 10 % con bases de `$9.99`, `$10.00` y `$10.01`, y el umbral
familiar en `$29,999.99`, `$30,000.00` y `$30,000.01`. Las clases exigidas son `negative_money` y
`empty_and_singleton_list`; no se declara divisor ni fecha en la interfaz.

```catala
#[test]
declaration scope Test_W2CV24_Coder_Base_10_Por_Ciento_999:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_W2CV24_Coder_Base_10_Por_Ciento_999:
  definition result.general_base_regional_gross_tax equals $9.99
  definition result.savings_base_regional_gross_tax equals $0
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.state_personal_and_family_allowance equals $5,200.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.regional_deductions equals []
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $1,000.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0
  assertion result.regional_multi_descendant_deduction = $1.00
  assertion result.regional_allowance_adjustment = -$200.00
  assertion result.regional_gross_tax = $9.99
```

```catala
#[test]
declaration scope Test_W2CV24_Coder_Base_10_Por_Ciento_1000:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_W2CV24_Coder_Base_10_Por_Ciento_1000:
  definition result.general_base_regional_gross_tax equals $10.00
  definition result.savings_base_regional_gross_tax equals $0
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.state_personal_and_family_allowance equals $5,200.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.regional_deductions equals []
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $29,999.99
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0
  assertion result.regional_multi_descendant_deduction = $1.00
  assertion result.regional_net_tax_liability = $9.00
```

```catala
#[test]
declaration scope Test_W2CV24_Coder_Base_10_Por_Ciento_1001:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_W2CV24_Coder_Base_10_Por_Ciento_1001:
  definition result.general_base_regional_gross_tax equals $10.01
  definition result.savings_base_regional_gross_tax equals $0
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.state_personal_and_family_allowance equals $5,200.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.regional_deductions equals []
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0
  assertion result.regional_multi_descendant_deduction = $1.00
  assertion result.regional_net_tax_liability = $9.01
```

```catala
#[test]
declaration scope Test_W2CV24_Coder_Familia_30000_Exactos:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_W2CV24_Coder_Familia_30000_Exactos:
  definition result.general_base_regional_gross_tax equals $1,500.00
  definition result.savings_base_regional_gross_tax equals $0
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.state_personal_and_family_allowance equals $5,200.00
  definition result.article_68_2_to_68_5_deductions equals $100.00
  definition result.regional_deductions equals [$20.00]
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $50.00
  assertion result.regional_multi_descendant_deduction = $138.00
  assertion result.regional_net_tax_liability = $1,292.00
```

```catala
#[test]
declaration scope Test_W2CV24_Coder_Familia_30000_01:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_W2CV24_Coder_Familia_30000_01:
  definition result.general_base_regional_gross_tax equals $1,500.00
  definition result.savings_base_regional_gross_tax equals $0
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.state_personal_and_family_allowance equals $5,200.00
  definition result.article_68_2_to_68_5_deductions equals $100.00
  definition result.regional_deductions equals [$20.00]
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $30,000.01
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $50.00
  assertion result.regional_multi_descendant_deduction = $0
  assertion result.regional_net_tax_liability = $1,430.00
```

```catala
#[test]
declaration scope Test_W2CV24_Coder_Familia_29999_99:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_W2CV24_Coder_Familia_29999_99:
  definition result.general_base_regional_gross_tax equals $1,500.00
  definition result.savings_base_regional_gross_tax equals $0
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.state_personal_and_family_allowance equals $5,200.00
  definition result.article_68_2_to_68_5_deductions equals $100.00
  definition result.regional_deductions equals [$20.00]
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $29,999.99
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $50.00
  assertion result.regional_multi_descendant_deduction = $138.00
  assertion result.regional_net_tax_liability = $1,292.00
```

```catala
#[test]
declaration scope Test_W2CV24_Coder_Sin_Dos_Descendientes:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_W2CV24_Coder_Sin_Dos_Descendientes:
  definition result.general_base_regional_gross_tax equals $1,500.00
  definition result.savings_base_regional_gross_tax equals $0
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.state_personal_and_family_allowance equals $5,200.00
  definition result.article_68_2_to_68_5_deductions equals $100.00
  definition result.regional_deductions equals [$20.00]
  definition result.two_or_more_allowance_generating_descendants equals false
  definition result.family_unit_tax_bases_sum equals $1,000.00
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $50.00
  assertion result.regional_multi_descendant_deduction = $0
  assertion result.regional_net_tax_liability = $1,430.00
```

```catala
#[test]
declaration scope Test_W2CV24_Coder_Deducciones_Negativas:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_W2CV24_Coder_Deducciones_Negativas:
  # ADR 003 §4.1: las deducciones negativas fuera de dominio se acotan a $0
  # individualmente y no elevan la base de t) ni la cuota líquida.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0
  definition result.regional_personal_and_family_allowance equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.article_68_2_to_68_5_deductions equals -$100.00
  definition result.regional_deductions equals [-$20.00]
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $0
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals -$30.00
  assertion result.regional_multi_descendant_deduction = $10.00
  assertion result.regional_net_tax_liability = $90.00
```

```catala
#[test]
declaration scope Test_W2CV24_Coder_Lista_Vacia:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_W2CV24_Coder_Lista_Vacia:
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0
  definition result.regional_personal_and_family_allowance equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.regional_deductions equals []
  definition result.two_or_more_allowance_generating_descendants equals false
  definition result.family_unit_tax_bases_sum equals $0
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0
  assertion result.regional_net_tax_liability = $100.00
```

```catala
#[test]
declaration scope Test_W2CV24_Coder_Lista_Un_Elemento:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_W2CV24_Coder_Lista_Un_Elemento:
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0
  definition result.regional_personal_and_family_allowance equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.regional_deductions equals [$20.00]
  definition result.two_or_more_allowance_generating_descendants equals false
  definition result.family_unit_tax_bases_sum equals $0
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0
  assertion result.regional_net_tax_liability = $80.00
```

```catala
#[test]
declaration scope Test_W2CV24_Coder_Suelo_Cero:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_W2CV24_Coder_Suelo_Cero:
  definition result.general_base_regional_gross_tax equals $0
  definition result.savings_base_regional_gross_tax equals $0
  definition result.regional_personal_and_family_allowance equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.regional_deductions equals [$1.00]
  definition result.two_or_more_allowance_generating_descendants equals true
  definition result.family_unit_tax_bases_sum equals $0
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0
  assertion result.regional_multi_descendant_deduction = $0
  assertion result.regional_net_tax_liability = $0
```

```catala
#[test]
declaration scope Test_W2CV24_Coder_Base_Un_Centimo:
  output result scope Valencia_tax_liability.ValenciaTaxLiability

scope Test_W2CV24_Coder_Base_Un_Centimo:
  definition result.general_base_regional_gross_tax equals $0.01
  definition result.savings_base_regional_gross_tax equals $0
  definition result.regional_personal_and_family_allowance equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.regional_deductions equals []
  definition result.two_or_more_allowance_generating_descendants equals false
  definition result.family_unit_tax_bases_sum equals $0
  definition result.additional_provision_48_deduction_imputed_to_regional_quota equals $0
  assertion result.regional_net_tax_liability = $0.01
```
