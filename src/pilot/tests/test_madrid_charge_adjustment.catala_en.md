> Using Madrid_charge_adjustment

# Pruebas de CCAA_MADRID:2026:art-37

```catala
#[test]
declaration scope Test_MadridChargeAdjustment_1:
  output result scope Madrid_charge_adjustment.MadridChargeAdjustment

scope Test_MadridChargeAdjustment_1:
  definition result.article_32_or_33 equals true
  definition result.base_increase equals $0.00
  definition result.charge_increase equals $0.00
  definition result.resulting_charge equals $200.00
  assertion result.adjusted_charge = $200.00

#[test]
declaration scope Test_MadridChargeAdjustment_2:
  output result scope Madrid_charge_adjustment.MadridChargeAdjustment

scope Test_MadridChargeAdjustment_2:
  definition result.article_32_or_33 equals true
  definition result.base_increase equals $100.00
  definition result.charge_increase equals $99.99
  definition result.resulting_charge equals $200.00
  assertion result.adjusted_charge = $200.00

#[test]
declaration scope Test_MadridChargeAdjustment_3:
  output result scope Madrid_charge_adjustment.MadridChargeAdjustment

scope Test_MadridChargeAdjustment_3:
  definition result.article_32_or_33 equals true
  definition result.base_increase equals $100.00
  definition result.charge_increase equals $100.00
  definition result.resulting_charge equals $200.00
  assertion result.adjusted_charge = $200.00

#[test]
declaration scope Test_MadridChargeAdjustment_4:
  output result scope Madrid_charge_adjustment.MadridChargeAdjustment

scope Test_MadridChargeAdjustment_4:
  definition result.article_32_or_33 equals true
  definition result.base_increase equals $100.00
  definition result.charge_increase equals $100.01
  definition result.resulting_charge equals $200.00
  assertion result.adjusted_charge = $199.99

#[test]
declaration scope Test_MadridChargeAdjustment_5:
  output result scope Madrid_charge_adjustment.MadridChargeAdjustment

scope Test_MadridChargeAdjustment_5:
  definition result.article_32_or_33 equals true
  definition result.base_increase equals $100.00
  definition result.charge_increase equals $125.00
  definition result.resulting_charge equals $200.00
  assertion result.adjusted_charge = $175.00

#[test]
declaration scope Test_MadridChargeAdjustment_6:
  output result scope Madrid_charge_adjustment.MadridChargeAdjustment

scope Test_MadridChargeAdjustment_6:
  definition result.article_32_or_33 equals false
  definition result.base_increase equals $100.00
  definition result.charge_increase equals $125.00
  definition result.resulting_charge equals $200.00
  assertion result.adjusted_charge = $200.00

#[test]
declaration scope Test_MadridChargeAdjustment_7:
  output result scope Madrid_charge_adjustment.MadridChargeAdjustment

scope Test_MadridChargeAdjustment_7:
  definition result.article_32_or_33 equals true
  definition result.base_increase equals $0.01
  definition result.charge_increase equals $0.03
  definition result.resulting_charge equals $0.03
  assertion result.adjusted_charge = $0.01
```
