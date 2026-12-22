> Using Corporate_advance_settlement

# Pruebas de LIS_27_2014:2026:art-41

```catala
#[test]
declaration scope Test_CorporateAdvanceSettlement_1:
  output result scope Corporate_advance_settlement.CorporateAdvanceSettlement

scope Test_CorporateAdvanceSettlement_1:
  definition result.net_charge equals $100.00
  definition result.minimum_charge_applies equals false
  definition result.minimum_charge equals $200.00
  definition result.withholding equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.instalments equals $0.00
  assertion result.payable = $100.00
  assertion result.refund = $0.00

#[test]
declaration scope Test_CorporateAdvanceSettlement_2:
  output result scope Corporate_advance_settlement.CorporateAdvanceSettlement

scope Test_CorporateAdvanceSettlement_2:
  definition result.net_charge equals $100.00
  definition result.minimum_charge_applies equals false
  definition result.minimum_charge equals $200.00
  definition result.withholding equals $20.00
  definition result.payments_on_account equals $30.00
  definition result.instalments equals $49.99
  assertion result.payable = $0.01
  assertion result.refund = $0.00

#[test]
declaration scope Test_CorporateAdvanceSettlement_3:
  output result scope Corporate_advance_settlement.CorporateAdvanceSettlement

scope Test_CorporateAdvanceSettlement_3:
  definition result.net_charge equals $100.00
  definition result.minimum_charge_applies equals false
  definition result.minimum_charge equals $200.00
  definition result.withholding equals $20.00
  definition result.payments_on_account equals $30.00
  definition result.instalments equals $50.00
  assertion result.payable = $0.00
  assertion result.refund = $0.00

#[test]
declaration scope Test_CorporateAdvanceSettlement_4:
  output result scope Corporate_advance_settlement.CorporateAdvanceSettlement

scope Test_CorporateAdvanceSettlement_4:
  definition result.net_charge equals $100.00
  definition result.minimum_charge_applies equals false
  definition result.minimum_charge equals $200.00
  definition result.withholding equals $20.00
  definition result.payments_on_account equals $30.00
  definition result.instalments equals $50.01
  assertion result.payable = $0.00
  assertion result.refund = $0.01

#[test]
declaration scope Test_CorporateAdvanceSettlement_5:
  output result scope Corporate_advance_settlement.CorporateAdvanceSettlement

scope Test_CorporateAdvanceSettlement_5:
  definition result.net_charge equals $100.00
  definition result.minimum_charge_applies equals true
  definition result.minimum_charge equals $160.00
  definition result.withholding equals $20.00
  definition result.payments_on_account equals $30.00
  definition result.instalments equals $60.00
  assertion result.payable = $50.00
  assertion result.refund = $0.00

#[test]
declaration scope Test_CorporateAdvanceSettlement_6:
  output result scope Corporate_advance_settlement.CorporateAdvanceSettlement

scope Test_CorporateAdvanceSettlement_6:
  definition result.net_charge equals $20.00
  definition result.minimum_charge_applies equals true
  definition result.minimum_charge equals $80.00
  definition result.withholding equals $40.00
  definition result.payments_on_account equals $40.00
  definition result.instalments equals $40.00
  assertion result.payable = $0.00
  assertion result.refund = $40.00

#[test]
declaration scope Test_CorporateAdvanceSettlement_7:
  output result scope Corporate_advance_settlement.CorporateAdvanceSettlement

scope Test_CorporateAdvanceSettlement_7:
  definition result.net_charge equals $0.00
  definition result.minimum_charge_applies equals false
  definition result.minimum_charge equals $0.00
  definition result.withholding equals $0.00
  definition result.payments_on_account equals $10.00
  definition result.instalments equals $0.00
  assertion result.payable = $0.00
  assertion result.refund = $10.00

#[test]
declaration scope Test_CorporateAdvanceSettlement_8:
  output result scope Corporate_advance_settlement.CorporateAdvanceSettlement

scope Test_CorporateAdvanceSettlement_8:
  definition result.net_charge equals $0.00
  definition result.minimum_charge_applies equals false
  definition result.minimum_charge equals $0.00
  definition result.withholding equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.instalments equals $0.00
  assertion result.payable = $0.00
  assertion result.refund = $0.00
```
