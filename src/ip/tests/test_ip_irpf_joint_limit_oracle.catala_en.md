> Using Ip_irpf_joint_limit

# Tests (Oracle) — W5-IP-19

Oracle ciego: casos calculados desde las fuentes fijadas y la spec congelada; no se han consultado módulos ni tests del Coder.

## Casos frontera — art. 31 LIP y ADR 055 §§2–3

El límite usa la suma de las bases liquidables general y del ahorro. El cálculo resta las cuotas excluidas y limita la reducción al 80 % de la cuota del IP; no se invierte el orden decidido en ADR 055.

```catala
#[test]
declaration scope Test_W5IP19_Sin_Exceso_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_W5IP19_Sin_Exceso_Oracle:
  definition result.ip_gross_tax equals $100.00
  definition result.irpf_gross_tax equals $100.00
  definition result.irpf_general_taxable_base equals $1,000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $600.00
  assertion result.excess_amount = $0.00
  assertion result.reduction_amount = $0.00
  assertion result.net_gross_tax = $100.00
```

```catala
#[test]
declaration scope Test_W5IP19_Tope_80_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_W5IP19_Tope_80_Oracle:
  definition result.ip_gross_tax equals $100.00
  definition result.irpf_gross_tax equals $1,000.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $0.00
  assertion result.reduction_amount = $80.00
  assertion result.net_gross_tax = $20.00
```

```catala
#[test]
declaration scope Test_W5IP19_Frontera_60_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_W5IP19_Frontera_60_Oracle:
  definition result.ip_gross_tax equals $60.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $100.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $60.00
  assertion result.excess_amount = $0.00
  assertion result.net_gross_tax = $60.00
```

```catala
#[test]
declaration scope Test_W5IP19_Cero_Above_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit
scope Test_W5IP19_Cero_Above_Oracle:
  definition result.ip_gross_tax equals $0.01
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $0.00
  assertion result.excess_amount = $0.01
  assertion result.reduction_amount = $0.01
  assertion result.net_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W5IP19_Negativo_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit
scope Test_W5IP19_Negativo_Oracle:
  definition result.ip_gross_tax equals -$1.00
  definition result.irpf_gross_tax equals -$1.00
  definition result.irpf_general_taxable_base equals -$0.01
  definition result.irpf_savings_taxable_base equals -$0.01
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $0.00
  assertion result.excess_amount = $0.00
  assertion result.reduction_amount = $0.00
  assertion result.net_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W5IP19_Limite_60_Below_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit
scope Test_W5IP19_Limite_60_Below_Oracle:
  definition result.ip_gross_tax equals $60.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $99.99
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $59.99
  assertion result.excess_amount = $0.01
  assertion result.reduction_amount = $0.01
  assertion result.net_gross_tax = $59.99
```

```catala
#[test]
declaration scope Test_W5IP19_Limite_60_Above_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit
scope Test_W5IP19_Limite_60_Above_Oracle:
  definition result.ip_gross_tax equals $60.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $100.01
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $60.01
  assertion result.excess_amount = $0.00
  assertion result.reduction_amount = $0.00
  assertion result.net_gross_tax = $60.00
```

```catala
#[test]
declaration scope Test_W5IP19_Tope_80_Below_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit
scope Test_W5IP19_Tope_80_Below_Oracle:
  definition result.ip_gross_tax equals $99.99
  definition result.irpf_gross_tax equals $1,000.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $79.99
  assertion result.net_gross_tax = $20.00
```

```catala
#[test]
declaration scope Test_W5IP19_Tope_80_At_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit
scope Test_W5IP19_Tope_80_At_Oracle:
  definition result.ip_gross_tax equals $100.00
  definition result.irpf_gross_tax equals $1,000.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $80.00
  assertion result.net_gross_tax = $20.00
```

```catala
#[test]
declaration scope Test_W5IP19_Tope_80_Above_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit
scope Test_W5IP19_Tope_80_Above_Oracle:
  definition result.ip_gross_tax equals $100.01
  definition result.irpf_gross_tax equals $1,000.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $80.01
  assertion result.net_gross_tax = $20.00
```

```catala
#[test]
declaration scope Test_Joint_Filing_Excludes_Family_Nonproducing_Assets_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Joint_Filing_Excludes_Family_Nonproducing_Assets_Oracle:
  definition result.ip_gross_tax equals $1000.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $1000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_ip_gross_tax equals [$1000.00; $1000.00]
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $600.00
  assertion result.quotas_considered = $1400.00
  assertion result.excess_amount = $800.00
  assertion result.reduction_amount = $800.00
  assertion result.net_gross_tax = $600.00
```

```catala
#[test]
declaration scope Test_W5IP19_Reparto_Centimos_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_W5IP19_Reparto_Centimos_Oracle:
  definition result.ip_gross_tax equals $0.02
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_ip_gross_tax equals [$0.02; $0.01]
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $0.02
  assertion result.reduction_share = (2.0 / 3.0)
  assertion result.net_gross_tax = $0.00
```

```catala
# ADR 086: casos recalculados desde el art. 31.uno.c) y dos y el ejemplo Toledo del Manual AEAT.
#[test]
declaration scope Test_W5IP19_Tope_80_Improductivos_Menos_Cent_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit
scope Test_W5IP19_Tope_80_Improductivos_Menos_Cent_Oracle:
  definition result.ip_gross_tax equals $1,000.00
  definition result.irpf_gross_tax equals $699.99
  definition result.irpf_general_taxable_base equals $1,000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $100.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $300.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $600.00
  assertion result.quotas_considered = $1,399.99
  assertion result.excess_amount = $799.99
  assertion result.reduction_amount = $799.99
  assertion result.reduction_share = 0.79999
  assertion result.net_gross_tax = $200.01

#[test]
declaration scope Test_W5IP19_Tope_80_Improductivos_Exacto_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit
scope Test_W5IP19_Tope_80_Improductivos_Exacto_Oracle:
  definition result.ip_gross_tax equals $1,000.00
  definition result.irpf_gross_tax equals $700.00
  definition result.irpf_general_taxable_base equals $1,000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $100.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $300.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $600.00
  assertion result.quotas_considered = $1,400.00
  assertion result.excess_amount = $800.00
  assertion result.reduction_amount = $800.00
  assertion result.reduction_share = 0.8
  assertion result.net_gross_tax = $200.00

#[test]
declaration scope Test_W5IP19_Tope_80_Improductivos_Mas_Cent_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit
scope Test_W5IP19_Tope_80_Improductivos_Mas_Cent_Oracle:
  definition result.ip_gross_tax equals $1,000.00
  definition result.irpf_gross_tax equals $700.01
  definition result.irpf_general_taxable_base equals $1,000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $100.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $300.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $600.00
  assertion result.quotas_considered = $1,400.01
  assertion result.excess_amount = $800.01
  assertion result.reduction_amount = $800.00
  assertion result.reduction_share = 0.8
  assertion result.net_gross_tax = $200.00

#[test]
declaration scope Test_W5IP19_Conjunta_Improductivos_Cuota_Integra_Oracle:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit
scope Test_W5IP19_Conjunta_Improductivos_Cuota_Integra_Oracle:
  definition result.ip_gross_tax equals $1,000.00
  definition result.irpf_gross_tax equals $800.00
  definition result.irpf_general_taxable_base equals $1,000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_ip_gross_tax equals [$1,000.00; $500.00]
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $300.00
  assertion result.limit_amount = $600.00
  assertion result.quotas_considered = $2,000.00
  assertion result.excess_amount = $1,400.00
  assertion result.reduction_amount = $1,200.00
  assertion result.reduction_share = (2.0 / 3.0)
  assertion result.net_gross_tax = $200.00
```
