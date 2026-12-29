> Using Isd_castilla_y_leon_donation_protection

# W8-CL-06 · ISD 2026 · Castilla y León · Donaciones · patrimonio protegido y terrorismo

La aportación al patrimonio protegido se limita a su parte sujeta y a 60.000 €. La donación a víctima del terrorismo tiene un título independiente al 99 %.

```catala
#[test]
declaration scope Test_W8CL06_Zero_Oracle:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonProtectedGift
scope Test_W8CL06_Zero_Oracle:
  definition result.protected_taxable_value equals $0.00
  definition result.valid_protected_estate equals true
  assertion result.protected_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL06_Cent_Oracle:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonProtectedGift
scope Test_W8CL06_Cent_Oracle:
  definition result.protected_taxable_value equals $0.01
  definition result.valid_protected_estate equals true
  assertion result.protected_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8CL06_Below_Oracle:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonProtectedGift
scope Test_W8CL06_Below_Oracle:
  definition result.protected_taxable_value equals $59,999.99
  definition result.valid_protected_estate equals true
  assertion result.protected_reduction = $59,999.99
```

```catala
#[test]
declaration scope Test_W8CL06_Limit_Oracle:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonProtectedGift
scope Test_W8CL06_Limit_Oracle:
  definition result.protected_taxable_value equals $60,000.00
  definition result.valid_protected_estate equals true
  assertion result.protected_reduction = $60,000.00
```

```catala
#[test]
declaration scope Test_W8CL06_Above_Oracle:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonProtectedGift
scope Test_W8CL06_Above_Oracle:
  definition result.protected_taxable_value equals $60,000.01
  definition result.valid_protected_estate equals true
  assertion result.protected_reduction = $60,000.00
  assertion result.protected_reduction - $60,000.01 = -$0.01
```

```catala
#[test]
declaration scope Test_W8CL06_InvalidEstate_Oracle:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonProtectedGift
scope Test_W8CL06_InvalidEstate_Oracle:
  definition result.protected_taxable_value equals $100.00
  definition result.valid_protected_estate equals false
  assertion result.protected_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL06_VictimZero_Oracle:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonVictimGift
scope Test_W8CL06_VictimZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.terrorism_victim equals true
  assertion result.victim_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL06_VictimCent_Oracle:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonVictimGift
scope Test_W8CL06_VictimCent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.terrorism_victim equals true
  assertion result.victim_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8CL06_VictimEuro_Oracle:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonVictimGift
scope Test_W8CL06_VictimEuro_Oracle:
  definition result.taxable_base equals $1.00
  definition result.terrorism_victim equals true
  assertion result.victim_reduction = $0.99
```

```catala
#[test]
declaration scope Test_W8CL06_VictimOverEstateLimit_Oracle:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonVictimGift
scope Test_W8CL06_VictimOverEstateLimit_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.terrorism_victim equals true
  assertion result.victim_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_W8CL06_NegativeNetWithoutVictim_Oracle:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonVictimGift
scope Test_W8CL06_NegativeNetWithoutVictim_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.terrorism_victim equals false
  assertion result.victim_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL06_NonVictim_Oracle:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonVictimGift
scope Test_W8CL06_NonVictim_Oracle:
  definition result.taxable_base equals $100.00
  definition result.terrorism_victim equals false
  assertion result.victim_reduction = $0.00
```
