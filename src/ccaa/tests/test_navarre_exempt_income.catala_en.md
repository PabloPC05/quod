> Using Navarre_exempt_income

# Tests de frontera — W2-NA-02 (art. 7)

Se prueban los cuatro límites cuantitativos del contrato en `u-$0.01`, `u` y `u+$0.01`, además de cero y un importe negativo (`negative_money`). Los importes esperados corresponden a los topes de 180.000, 60.000, 30.000 y 20.000 euros.

```catala
#[test]
declaration scope Test_W2NA02_Dismissal_Uminus:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Dismissal_Uminus:
  definition result.dismissal_indemnity equals $179,999.99
  definition result.legally_mandatory_dismissal_indemnity equals $179,999.99
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $179,999.99
```

```catala
#[test]
declaration scope Test_W2NA02_Dismissal_U:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Dismissal_U:
  definition result.dismissal_indemnity equals $180,000.00
  definition result.legally_mandatory_dismissal_indemnity equals $180,000.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $180,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_Dismissal_Uplus:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Dismissal_Uplus:
  definition result.dismissal_indemnity equals $180,000.01
  definition result.legally_mandatory_dismissal_indemnity equals $180,000.01
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $180,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_Foreign_Uminus:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Foreign_Uminus:
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $59,999.99
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_foreign_work_income = $59,999.99
```

```catala
#[test]
declaration scope Test_W2NA02_Foreign_U:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Foreign_U:
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $60,000.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_foreign_work_income = $60,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_Foreign_Uplus:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Foreign_Uplus:
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $60,000.01
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_foreign_work_income = $60,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_Other_Caps_And_Total:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Other_Caps_And_Total:
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $30,000.01
  definition result.share_purchase_income equals $20,000.01
  definition result.feaga_feader_aid equals $12,000.00
  definition result.fleet_conversion_aid equals $8,000.01
  assertion result.exempt_invention_reward_income = $30,000.00
  assertion result.exempt_share_purchase_income = $20,000.00
  assertion result.exempt_agricultural_aids = $20,000.01
```

```catala
#[test]
declaration scope Test_W2NA02_Negative_Inputs:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Negative_Inputs:
  definition result.dismissal_indemnity equals -$1.00
  definition result.legally_mandatory_dismissal_indemnity equals -$1.00
  definition result.foreign_work_income equals -$1.00
  definition result.invention_reward_income equals -$1.00
  definition result.share_purchase_income equals -$1.00
  definition result.feaga_feader_aid equals -$1.00
  definition result.fleet_conversion_aid equals -$1.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00
```

```catala
#[test]
declaration scope Test_W2NA02_Invention_Uminus:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Invention_Uminus:
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $29,999.99
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_invention_reward_income = $29,999.99
```

```catala
#[test]
declaration scope Test_W2NA02_Invention_U:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Invention_U:
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $30,000.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_invention_reward_income = $30,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_Invention_Uplus:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Invention_Uplus:
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $30,000.01
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_invention_reward_income = $30,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_Share_Uminus:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Share_Uminus:
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $19,999.99
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_share_purchase_income = $19,999.99
```

```catala
#[test]
declaration scope Test_W2NA02_Share_U:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Share_U:
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $20,000.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_share_purchase_income = $20,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_Share_Uplus:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Share_Uplus:
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $20,000.01
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_share_purchase_income = $20,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_Aids_Uminus:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Aids_Uminus:
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $12,000.00
  definition result.fleet_conversion_aid equals $7,999.99
  assertion result.exempt_agricultural_aids = $19,999.99
```

```catala
#[test]
declaration scope Test_W2NA02_Aids_U:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Aids_U:
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $12,000.00
  definition result.fleet_conversion_aid equals $8,000.00
  assertion result.exempt_agricultural_aids = $20,000.00
```

```catala
#[test]
declaration scope Test_W2NA02_Aids_Uplus:
  output result scope Navarre_exempt_income.NavarreCappedExemptions
scope Test_W2NA02_Aids_Uplus:
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $12,000.00
  definition result.fleet_conversion_aid equals $8,000.01
  assertion result.exempt_agricultural_aids = $20,000.01
```

```catala
#[test]
declaration scope Test_W2NA02_Exempt_Total:
  output result scope Navarre_exempt_income.NavarreExemptIncome
scope Test_W2NA02_Exempt_Total:
  definition result.uncapped_exempt_income equals $125.00
  definition result.capped_exempt_income equals $375.50
  assertion result.exempt_income_total = $500.50
```
