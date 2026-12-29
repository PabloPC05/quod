> Using Isd_illes_balears_property_deed

# W8-IB-14 · Pruebas del Coder · Valor en escritura por inmueble

```catala
#[test]
declaration scope Test_W8IB14_Coder_ZeroBelow:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_ZeroBelow:
  definition result.deed_records_value equals true
  definition result.declared_value equals -$0.01
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $100,000.00
  assertion result.property_compliant = false
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_ZeroAt:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_ZeroAt:
  definition result.deed_records_value equals true
  definition result.declared_value equals $0.00
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $100,000.00
  assertion result.property_compliant = true
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_ZeroAbove:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_ZeroAbove:
  definition result.deed_records_value equals true
  definition result.declared_value equals $0.01
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $100,000.00
  assertion result.property_compliant = true
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_ReferenceBelow:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_ReferenceBelow:
  definition result.deed_records_value equals true
  definition result.declared_value equals $119,999.99
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $100,000.00
  assertion result.property_compliant = true
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_ReferenceAt:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_ReferenceAt:
  definition result.deed_records_value equals true
  definition result.declared_value equals $120,000.00
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $100,000.00
  assertion result.property_compliant = true
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_ReferenceAbove:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_ReferenceAbove:
  definition result.deed_records_value equals true
  definition result.declared_value equals $120,000.01
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $100,000.00
  assertion result.property_compliant = false
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_MarketBelow:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_MarketBelow:
  definition result.deed_records_value equals true
  definition result.declared_value equals $99,999.99
  definition result.certifiable_reference equals false
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $100,000.00
  assertion result.property_compliant = true
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_MarketAt:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_MarketAt:
  definition result.deed_records_value equals true
  definition result.declared_value equals $100,000.00
  definition result.certifiable_reference equals false
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $100,000.00
  assertion result.property_compliant = true
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_MarketAbove:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_MarketAbove:
  definition result.deed_records_value equals true
  definition result.declared_value equals $100,000.01
  definition result.certifiable_reference equals false
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $100,000.00
  assertion result.property_compliant = false
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_NoDeed:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_NoDeed:
  definition result.deed_records_value equals false
  definition result.declared_value equals $120,000.00
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $100,000.00
  assertion result.property_compliant = false
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_NoCertification:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_NoCertification:
  definition result.deed_records_value equals true
  definition result.declared_value equals $120,000.00
  definition result.certifiable_reference equals false
  definition result.reference_value equals $150,000.00
  definition result.market_value equals $100,000.00
  assertion result.property_compliant = false
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_ExactLimit:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_ExactLimit:
  definition result.deed_records_value equals true
  definition result.declared_value equals $120.05
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100.04
  definition result.market_value equals $100,000.00
  assertion result.property_compliant = false
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_LowMarket:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_LowMarket:
  definition result.deed_records_value equals true
  definition result.declared_value equals $120,000.00
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $90,000.00
  assertion result.property_compliant = true
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_ZeroMarket:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_ZeroMarket:
  definition result.deed_records_value equals true
  definition result.declared_value equals $0.00
  definition result.certifiable_reference equals false
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $0.00
  assertion result.property_compliant = true
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_ZeroReference:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_ZeroReference:
  definition result.deed_records_value equals true
  definition result.declared_value equals $0.01
  definition result.certifiable_reference equals true
  definition result.reference_value equals $0.00
  definition result.market_value equals $100,000.00
  assertion result.property_compliant = false
```

```catala
#[test]
declaration scope Test_W8IB14_Coder_NegativeMarket:
  output result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_Coder_NegativeMarket:
  definition result.deed_records_value equals true
  definition result.declared_value equals $0.00
  definition result.certifiable_reference equals false
  definition result.reference_value equals $100,000.00
  definition result.market_value equals -$0.01
  assertion result.property_compliant = false
```
