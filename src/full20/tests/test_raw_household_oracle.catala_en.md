> Using Raw_household

```catala

#[test]
declaration scope Oracle_RawHousehold_1:
  output result scope Raw_household.RawHousehold

scope Oracle_RawHousehold_1:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $0.00
  definition result.absence_proof equals false
  definition result.valuation_proof equals false
  definition result.appraisal equals $0.00
  assertion result.presumed_value = $3.00
  assertion result.household_value = $3.00
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHousehold_2:
  output result scope Raw_household.RawHousehold

scope Oracle_RawHousehold_2:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $2.99
  definition result.absence_proof equals false
  definition result.valuation_proof equals false
  definition result.appraisal equals $0.00
  assertion result.presumed_value = $3.00
  assertion result.household_value = $3.00
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHousehold_3:
  output result scope Raw_household.RawHousehold

scope Oracle_RawHousehold_3:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $3.00
  definition result.absence_proof equals false
  definition result.valuation_proof equals false
  definition result.appraisal equals $0.00
  assertion result.presumed_value = $3.00
  assertion result.household_value = $3.00
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHousehold_4:
  output result scope Raw_household.RawHousehold

scope Oracle_RawHousehold_4:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $3.01
  definition result.absence_proof equals false
  definition result.valuation_proof equals false
  definition result.appraisal equals $0.00
  assertion result.presumed_value = $3.00
  assertion result.household_value = $3.01
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHousehold_5:
  output result scope Raw_household.RawHousehold

scope Oracle_RawHousehold_5:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $0.00
  definition result.absence_proof equals false
  definition result.valuation_proof equals true
  definition result.appraisal equals $0.00
  assertion result.presumed_value = $3.00
  assertion result.household_value = $0.00
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHousehold_6:
  output result scope Raw_household.RawHousehold

scope Oracle_RawHousehold_6:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $0.00
  definition result.absence_proof equals false
  definition result.valuation_proof equals true
  definition result.appraisal equals $2.99
  assertion result.presumed_value = $3.00
  assertion result.household_value = $2.99
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHousehold_7:
  output result scope Raw_household.RawHousehold

scope Oracle_RawHousehold_7:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $0.00
  definition result.absence_proof equals false
  definition result.valuation_proof equals true
  definition result.appraisal equals $3.00
  assertion result.presumed_value = $3.00
  assertion result.household_value = $3.00
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHousehold_8:
  output result scope Raw_household.RawHousehold

scope Oracle_RawHousehold_8:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $0.00
  definition result.absence_proof equals false
  definition result.valuation_proof equals true
  definition result.appraisal equals $3.01
  assertion result.presumed_value = $3.00
  assertion result.household_value = $3.00
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHousehold_9:
  output result scope Raw_household.RawHousehold

scope Oracle_RawHousehold_9:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $0.00
  definition result.absence_proof equals true
  definition result.valuation_proof equals false
  definition result.appraisal equals $0.00
  assertion result.presumed_value = $3.00
  assertion result.household_value = $0.00
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawHousehold_10:
  output result scope Raw_household.RawHousehold

scope Oracle_RawHousehold_10:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $0.00
  definition result.absence_proof equals true
  definition result.valuation_proof equals true
  definition result.appraisal equals $1.00
  assertion result.presumed_value = $3.00
  assertion result.household_value = $0.00
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawHousehold_11:
  output result scope Raw_household.RawHousehold

scope Oracle_RawHousehold_11:
  definition result.estate_value equals $100.00
  definition result.assigned_value equals $4.00
  definition result.absence_proof equals false
  definition result.valuation_proof equals true
  definition result.appraisal equals $1.00
  assertion result.presumed_value = $3.00
  assertion result.household_value = $0.00
  assertion result.needs_review = true
```
