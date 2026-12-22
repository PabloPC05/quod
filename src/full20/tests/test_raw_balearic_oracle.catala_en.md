> Using Raw_balearic

```catala

#[test]
declaration scope Oracle_RawBalearic_1:
  output result scope Raw_balearic.RawBalearic

scope Oracle_RawBalearic_1:
  definition result.habitual_residence equals 1
  definition result.taxable_base equals $0.00
  assertion result.applicable = true
  assertion result.exempt_minimum = $3,000,000.00
  assertion result.reduced_base = $0.00

#[test]
declaration scope Oracle_RawBalearic_2:
  output result scope Raw_balearic.RawBalearic

scope Oracle_RawBalearic_2:
  definition result.habitual_residence equals 1
  definition result.taxable_base equals $2,999,999.99
  assertion result.applicable = true
  assertion result.exempt_minimum = $3,000,000.00
  assertion result.reduced_base = $0.00

#[test]
declaration scope Oracle_RawBalearic_3:
  output result scope Raw_balearic.RawBalearic

scope Oracle_RawBalearic_3:
  definition result.habitual_residence equals 1
  definition result.taxable_base equals $3,000,000.00
  assertion result.applicable = true
  assertion result.exempt_minimum = $3,000,000.00
  assertion result.reduced_base = $0.00

#[test]
declaration scope Oracle_RawBalearic_4:
  output result scope Raw_balearic.RawBalearic

scope Oracle_RawBalearic_4:
  definition result.habitual_residence equals 1
  definition result.taxable_base equals $3,000,000.01
  assertion result.applicable = true
  assertion result.exempt_minimum = $3,000,000.00
  assertion result.reduced_base = $0.01

#[test]
declaration scope Oracle_RawBalearic_5:
  output result scope Raw_balearic.RawBalearic

scope Oracle_RawBalearic_5:
  definition result.habitual_residence equals 2
  definition result.taxable_base equals $66.00
  assertion result.applicable = false
  assertion result.exempt_minimum = $0.00
  assertion result.reduced_base = $66.00

#[test]
declaration scope Oracle_RawBalearic_6:
  output result scope Raw_balearic.RawBalearic

scope Oracle_RawBalearic_6:
  definition result.habitual_residence equals 3
  definition result.taxable_base equals $77.00
  assertion result.applicable = false
  assertion result.exempt_minimum = $0.00
  assertion result.reduced_base = $77.00
```
