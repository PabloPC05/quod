> Using Itsgf_joint_limit

# Tests (Oracle) — W5-IP-24

Oracle ciego: casos calculados desde las fuentes fijadas y la spec congelada; no se han consultado módulos ni tests del Coder.

## Casos frontera — art. 3.Doce a Catorce L38/2022 y ADR 055

La cuota del IP de entrada ya está reducida por su límite propio (ADR 055 §3). El límite ITSGF se basa en bases liquidables (ADR 055 §2), con reducción máxima del 80 %. El tipo medio extranjero se calcula con divisor cero protegido; la bonificación de Ceuta/Melilla conserva proporción decimal hasta money.

```catala
#[test]
declaration scope Test_W5IP24_Limite_80_Oracle:
  output result scope Itsgf_joint_limit.ItsgfJointLimit

scope Test_W5IP24_Limite_80_Oracle:
  definition result.itsgf_gross_tax equals $100.00
  definition result.ip_gross_tax equals $0.00
  definition result.irpf_gross_tax equals $1,000.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $80.00
  assertion result.net_gross_tax = $20.00
```

```catala
#[test]
declaration scope Test_W5IP24_Impuesto_Extranjero_Divisor_Cero_Oracle:
  output result scope Itsgf_joint_limit.ItsgfForeignTaxDeduction

scope Test_W5IP24_Impuesto_Extranjero_Divisor_Cero_Oracle:
  definition result.foreign_tax_paid equals $10.00
  definition result.gross_tax equals $0.00
  definition result.liquidable_base equals $0.00
  definition result.foreign_taxed_liquidable_base equals $0.00
  assertion result.effective_average_rate = 0%
  assertion result.deduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_W5IP24_Ceuta_Oracle:
  output result scope Itsgf_joint_limit.ItsgfCeutaMelillaBonus

scope Test_W5IP24_Ceuta_Oracle:
  definition result.ceuta_melilla_assets_value equals $25.00
  definition result.total_computable_assets_value equals $100.00
  definition result.gross_tax equals $100.00
  assertion result.asset_share = 25%
  assertion result.bonus_amount = $18.75
```

```catala
#[test]
declaration scope Test_W5IP24_Ceuta_Divisor_Cero_Oracle:
  output result scope Itsgf_joint_limit.ItsgfCeutaMelillaBonus

scope Test_W5IP24_Ceuta_Divisor_Cero_Oracle:
  definition result.ceuta_melilla_assets_value equals $0.00
  definition result.total_computable_assets_value equals $0.00
  definition result.gross_tax equals $100.00
  assertion result.asset_share = 0%
  assertion result.bonus_amount = $0.00
```

```catala
#[test]
declaration scope Test_W5IP24_Limite_60_Oracle:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_W5IP24_Limite_60_Oracle:
  definition result.itsgf_gross_tax equals $60.00
  definition result.ip_gross_tax equals $0.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $100.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $60.00
  assertion result.excess_amount = $0.00
  assertion result.reduction_amount = $0.00
  assertion result.net_gross_tax = $60.00
```

```catala
#[test]
declaration scope Test_W5IP24_Negativo_Oracle:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_W5IP24_Negativo_Oracle:
  definition result.itsgf_gross_tax equals -$1.00
  definition result.ip_gross_tax equals -$1.00
  definition result.irpf_gross_tax equals -$1.00
  definition result.irpf_general_taxable_base equals -$0.01
  definition result.irpf_savings_taxable_base equals -$0.01
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $0.00
  assertion result.excess_amount = $0.00
  assertion result.reduction_amount = $0.00
  assertion result.net_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W5IP24_Limite_60_Below_Oracle:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_W5IP24_Limite_60_Below_Oracle:
  definition result.itsgf_gross_tax equals $60.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $99.99
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.ip_gross_tax equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $59.99
  assertion result.excess_amount = $0.01
  assertion result.reduction_amount = $0.01
  assertion result.net_gross_tax = $59.99
```

```catala
#[test]
declaration scope Test_W5IP24_Limite_60_Above_Oracle:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_W5IP24_Limite_60_Above_Oracle:
  definition result.itsgf_gross_tax equals $60.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $100.01
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.ip_gross_tax equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $60.01
  assertion result.excess_amount = $0.00
  assertion result.reduction_amount = $0.00
  assertion result.net_gross_tax = $60.00
```

```catala
#[test]
declaration scope Test_W5IP24_Tope_80_Below_Oracle:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_W5IP24_Tope_80_Below_Oracle:
  definition result.itsgf_gross_tax equals $99.99
  definition result.irpf_gross_tax equals $1,000.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.ip_gross_tax equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $79.99
  assertion result.net_gross_tax = $20.00
```

```catala
#[test]
declaration scope Test_W5IP24_Tope_80_At_Oracle:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_W5IP24_Tope_80_At_Oracle:
  definition result.itsgf_gross_tax equals $100.00
  definition result.irpf_gross_tax equals $1,000.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.ip_gross_tax equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $80.00
  assertion result.net_gross_tax = $20.00
```

```catala
#[test]
declaration scope Test_W5IP24_Tope_80_Above_Oracle:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_W5IP24_Tope_80_Above_Oracle:
  definition result.itsgf_gross_tax equals $100.01
  definition result.irpf_gross_tax equals $1,000.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.ip_gross_tax equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $80.01
  assertion result.net_gross_tax = $20.00
```

```catala
#[test]
declaration scope Test_Itsgf_Joint_Filing_Excludes_Family_Nonproducing_Assets_Oracle:
  output result scope Itsgf_joint_limit.ItsgfJointLimit

scope Test_Itsgf_Joint_Filing_Excludes_Family_Nonproducing_Assets_Oracle:
  definition result.itsgf_gross_tax equals $50000.00
  definition result.ip_gross_tax equals $10000.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $100000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_itsgf_gross_tax equals [$50000.00; $50000.00]
  definition result.family_unit_ip_gross_tax equals [$10000.00; $10000.00]
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $40000.00
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $5000.00
  assertion result.excess_amount = $15000.00
  assertion result.reduction_amount = $7500.00
  assertion result.net_gross_tax = $42500.00
```

```catala
#[test]
declaration scope Test_ItsgfJointLimit_FamilyExclusionProRataCents_Oracle:
  output result scope Itsgf_joint_limit.ItsgfJointLimit

scope Test_ItsgfJointLimit_FamilyExclusionProRataCents_Oracle:
  definition result.itsgf_gross_tax equals $0.02
  definition result.ip_gross_tax equals $0.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.01
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_itsgf_gross_tax equals [$0.02; $0.01]
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals [$0.00; $0.00]
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.02
  assertion result.excess_amount = $0.01
  assertion result.reduction_amount = $0.01
  assertion result.net_gross_tax = $0.01
```

```catala
# ADR 086: casos recalculados desde el art. 3.Doce.1 y 2 L38/2022 y su remisión al art. 31 LIP.
#[test]
declaration scope Test_W5IP24_Individual_Improductivos_Cuota_Integra_Oracle:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_W5IP24_Individual_Improductivos_Cuota_Integra_Oracle:
  definition result.itsgf_gross_tax equals $1,000.00
  definition result.ip_gross_tax equals $0.00
  definition result.irpf_gross_tax equals $100.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $300.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_itsgf_gross_tax equals []
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $0.00
  assertion result.excess_amount = $800.00
  assertion result.reduction_amount = $800.00
  assertion result.net_gross_tax = $200.00

#[test]
declaration scope Test_W5IP24_Familiar_Improductivos_Cuota_Integra_Oracle:
  output result scope Itsgf_joint_limit.ItsgfJointLimit
scope Test_W5IP24_Familiar_Improductivos_Cuota_Integra_Oracle:
  definition result.itsgf_gross_tax equals $50,000.00
  definition result.ip_gross_tax equals $10,000.00
  definition result.irpf_gross_tax equals $15,000.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.itsgf_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_itsgf_gross_tax equals [$50,000.00; $50,000.00]
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.family_unit_ip_gross_tax equals [$10,000.00; $10,000.00]
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $5,000.00
  definition result.family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income equals $40,000.00
  assertion result.limit_amount = $0.00
  assertion result.excess_amount = $90,000.00
  assertion result.reduction_amount = $40,000.00
  assertion result.net_gross_tax = $10,000.00
```
