> Module Test_Navarre_movable_capital_net
> Using Navarre_movable_capital_net

# Tests de frontera — W2-NA-12

```catala
#[test]
declaration scope Test_NA12_Irregular_Cap_Zero:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Irregular_Cap_Zero:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $0
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $400,000.00
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $400,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.net_movable_capital_income = $400,000.00

#[test]
declaration scope Test_NA12_Irregular_Cap_Below:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Irregular_Cap_Below:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $0
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $400,000.00
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $299,999.99
  assertion result.net_movable_capital_income = $310,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.net_movable_capital_income = $310,000.00

#[test]
declaration scope Test_NA12_Irregular_Cap_At:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Irregular_Cap_At:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $0
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $400,000.00
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $300,000.00
  assertion result.net_movable_capital_income = $310,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.net_movable_capital_income = $310,000.00

#[test]
declaration scope Test_NA12_Irregular_Cap_Above:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Irregular_Cap_Above:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $0
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $400,000.00
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $300,000.01
  assertion result.net_movable_capital_income = $310,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.net_movable_capital_income = $310,000.00

#[test]
declaration scope Test_NA12_Life_Annuity_Age_65:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Life_Annuity_Age_65:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000.00
  definition result.annuitant_age equals 65
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $240.00

#[test]
declaration scope Test_NA12_Negative_Money_Inputs:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Negative_Money_Inputs:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals -$100.00
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals -$50.00
  definition result.gross_income_from_securities equals $1,000.00
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.deductible_expenses = $0.00
  assertion result.net_movable_capital_income = -$40.00

#[test]
declaration scope Test_NA12_Life_Annuity_Age_66:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Life_Annuity_Age_66:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000
  definition result.annuitant_age equals 66
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $200.00


#[test]
declaration scope Test_NA12_Temporary_Annuity_Years_5_0:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Temporary_Annuity_Years_5_0:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000
  definition result.annuitant_age equals 40
  definition result.temporary_annuity equals true
  definition result.annuity_duration_years equals 5.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $120.00


#[test]
declaration scope Test_NA12_Temporary_Annuity_Years_10_0:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Temporary_Annuity_Years_10_0:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000
  definition result.annuitant_age equals 40
  definition result.temporary_annuity equals true
  definition result.annuity_duration_years equals 10.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $160.00


#[test]
declaration scope Test_NA12_Temporary_Annuity_Years_15_0:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Temporary_Annuity_Years_15_0:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000
  definition result.annuitant_age equals 40
  definition result.temporary_annuity equals true
  definition result.annuity_duration_years equals 15.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $200.00


#[test]
declaration scope Test_NA12_Temporary_Annuity_Years_15_01:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Temporary_Annuity_Years_15_01:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000
  definition result.annuitant_age equals 40
  definition result.temporary_annuity equals true
  definition result.annuity_duration_years equals 15.01
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $250.00


#[test]
declaration scope Test_NA12_Life_Annuity_Age_39:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Life_Annuity_Age_39:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000.00
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $400.00



#[test]
declaration scope Test_NA12_Life_Annuity_Age_40:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Life_Annuity_Age_40:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000.00
  definition result.annuitant_age equals 40
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $350.00



#[test]
declaration scope Test_NA12_Life_Annuity_Age_49:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Life_Annuity_Age_49:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000.00
  definition result.annuitant_age equals 49
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $350.00



#[test]
declaration scope Test_NA12_Life_Annuity_Age_50:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Life_Annuity_Age_50:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000.00
  definition result.annuitant_age equals 50
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $280.00



#[test]
declaration scope Test_NA12_Life_Annuity_Age_59:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Life_Annuity_Age_59:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000.00
  definition result.annuitant_age equals 59
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $280.00



#[test]
declaration scope Test_NA12_Life_Annuity_Age_60:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Life_Annuity_Age_60:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000.00
  definition result.annuitant_age equals 60
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $240.00



#[test]
declaration scope Test_NA12_Life_Annuity_Age_69:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Life_Annuity_Age_69:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000.00
  definition result.annuitant_age equals 69
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $200.00



#[test]
declaration scope Test_NA12_Life_Annuity_Age_70:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Life_Annuity_Age_70:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000.00
  definition result.annuitant_age equals 70
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $80.00



#[test]
declaration scope Test_NA12_Temporary_Annuity_Years_4_99:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Temporary_Annuity_Years_4_99:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000.00
  definition result.annuitant_age equals 40
  definition result.temporary_annuity equals true
  definition result.annuity_duration_years equals 4.99
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $120.00



#[test]
declaration scope Test_NA12_Temporary_Annuity_Years_5_01:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Temporary_Annuity_Years_5_01:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000.00
  definition result.annuitant_age equals 40
  definition result.temporary_annuity equals true
  definition result.annuity_duration_years equals 5.01
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $160.00



#[test]
declaration scope Test_NA12_Temporary_Annuity_Years_10_01:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome

scope Test_NA12_Temporary_Annuity_Years_10_01:
  definition result.movable_capital_income_gross equals $0
  definition result.annuity_amount equals $1,000.00
  definition result.annuitant_age equals 40
  definition result.temporary_annuity equals true
  definition result.annuity_duration_years equals 10.01
  definition result.premiums_paid equals $0
  definition result.capital_received equals $0
  definition result.other_mobiliary_income equals $0
  definition result.business_deferred_payment_interest equals $0
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0
  definition result.gross_income_from_securities equals $0
  definition result.exempt_gross_income_from_securities equals $0
  definition result.irregular_mobiliary_income equals $0
  assertion result.net_movable_capital_income = $200.00

```
