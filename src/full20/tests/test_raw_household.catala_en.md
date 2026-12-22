> Using Raw_household

```catala
#[test]
declaration scope Check_RawHousehold_0:
  output result scope Raw_household.RawHousehold
scope Check_RawHousehold_0:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $0.00
  definition result.absence_proof equals false
  definition result.valuation_proof equals false
  definition result.appraisal equals $0.00
  assertion result.household_value = $3.00

#[test]
declaration scope Check_RawHousehold_1:
  output result scope Raw_household.RawHousehold
scope Check_RawHousehold_1:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $2.99
  definition result.absence_proof equals false
  definition result.valuation_proof equals false
  definition result.appraisal equals $0.00
  assertion result.household_value = $3.00

#[test]
declaration scope Check_RawHousehold_2:
  output result scope Raw_household.RawHousehold
scope Check_RawHousehold_2:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $3.00
  definition result.absence_proof equals false
  definition result.valuation_proof equals false
  definition result.appraisal equals $0.00
  assertion result.household_value = $3.00

#[test]
declaration scope Check_RawHousehold_3:
  output result scope Raw_household.RawHousehold
scope Check_RawHousehold_3:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $3.01
  definition result.absence_proof equals false
  definition result.valuation_proof equals false
  definition result.appraisal equals $0.00
  assertion result.household_value = $3.01

#[test]
declaration scope Check_RawHousehold_4:
  output result scope Raw_household.RawHousehold
scope Check_RawHousehold_4:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $0.00
  definition result.absence_proof equals true
  definition result.valuation_proof equals false
  definition result.appraisal equals $0.00
  assertion result.household_value = $0.00

```
