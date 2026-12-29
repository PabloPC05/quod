> Using Isd_illes_balears_property_deed

# W8-IB-14 · ISD 2026 · Illes Balears · Valor en escritura por inmueble

ADR 084 · CCAA_ILLES_BALEARS 36 · CCAA_ILLES_BALEARS 36 bis · CCAA_ILLES_BALEARS 54

Con valor en escritura se admite hasta el 120 % de la referencia certificable. En su defecto
se contrasta con el mercado sin incremento y se comprueba la ausencia de constancia en
escritura.

La comparación se hace por inmueble. Una referencia de 100,03 € da un máximo exacto de 120,036
€, inferior a 120,04 €.

```catala
#[test]
declaration scope Test_W8IB14_MissingValue_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_MissingValue_Oracle:
  definition result.deed_records_value equals false
  definition result.declared_value equals $100.00
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100.00
  definition result.market_value equals $200.00
  assertion (result.property_compliant = false)

#[test]
declaration scope Test_W8IB14_MissingNegative_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_MissingNegative_Oracle:
  definition result.deed_records_value equals false
  definition result.declared_value equals -$0.01
  definition result.certifiable_reference equals true
  definition result.reference_value equals $0.00
  definition result.market_value equals $0.00
  assertion (result.property_compliant = false)

#[test]
declaration scope Test_W8IB14_ZeroDeclared_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_ZeroDeclared_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $0.00
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100.00
  definition result.market_value equals $0.00
  assertion (result.property_compliant = true)

#[test]
declaration scope Test_W8IB14_OneCent_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_OneCent_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $0.01
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100.00
  definition result.market_value equals $0.00
  assertion (result.property_compliant = true)

#[test]
declaration scope Test_W8IB14_NoIncrease_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_NoIncrease_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $100.00
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100.00
  definition result.market_value equals $80.00
  assertion (result.property_compliant = true)

#[test]
declaration scope Test_W8IB14_IncreaseBelow_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_IncreaseBelow_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $119.99
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100.00
  definition result.market_value equals $80.00
  assertion (result.property_compliant = true)

#[test]
declaration scope Test_W8IB14_IncreaseAt_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_IncreaseAt_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $120.00
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100.00
  definition result.market_value equals $80.00
  assertion (result.property_compliant = true)

#[test]
declaration scope Test_W8IB14_IncreaseAbove_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_IncreaseAbove_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $120.01
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100.00
  definition result.market_value equals $200.00
  assertion (result.property_compliant = false)

#[test]
declaration scope Test_W8IB14_ReferenceBelow_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_ReferenceBelow_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $119,999.99
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $90,000.00
  assertion (result.property_compliant = true)

#[test]
declaration scope Test_W8IB14_ReferenceAt_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_ReferenceAt_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $120,000.00
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $90,000.00
  assertion (result.property_compliant = true)

#[test]
declaration scope Test_W8IB14_ReferenceAbove_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_ReferenceAbove_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $120,000.01
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100,000.00
  definition result.market_value equals $130,000.00
  assertion (result.property_compliant = false)

#[test]
declaration scope Test_W8IB14_MarketBelow_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_MarketBelow_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $99,999.99
  definition result.certifiable_reference equals false
  definition result.reference_value equals $0.00
  definition result.market_value equals $100,000.00
  assertion (result.property_compliant = true)

#[test]
declaration scope Test_W8IB14_MarketAt_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_MarketAt_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $100,000.00
  definition result.certifiable_reference equals false
  definition result.reference_value equals $0.00
  definition result.market_value equals $100,000.00
  assertion (result.property_compliant = true)

#[test]
declaration scope Test_W8IB14_MarketAbove_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_MarketAbove_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $100,000.01
  definition result.certifiable_reference equals false
  definition result.reference_value equals $150,000.00
  definition result.market_value equals $100,000.00
  assertion (result.property_compliant = false)

#[test]
declaration scope Test_W8IB14_ExactBelow_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_ExactBelow_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $120.03
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100.03
  definition result.market_value equals $100.00
  assertion (result.property_compliant = true)

#[test]
declaration scope Test_W8IB14_ExactAbove_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_ExactAbove_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $120.04
  definition result.certifiable_reference equals true
  definition result.reference_value equals $100.03
  definition result.market_value equals $200.00
  assertion (result.property_compliant = false)

#[test]
declaration scope Test_W8IB14_NegativeReferenceIgnored_Oracle:
  result scope Isd_illes_balears_property_deed.BalearicIslandsIsdPropertyDeed

scope Test_W8IB14_NegativeReferenceIgnored_Oracle:
  definition result.deed_records_value equals true
  definition result.declared_value equals $60,000.00
  definition result.certifiable_reference equals false
  definition result.reference_value equals -$0.01
  definition result.market_value equals $60,000.00
  assertion (result.property_compliant = true)
```
