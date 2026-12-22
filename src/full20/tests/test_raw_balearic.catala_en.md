> Using Raw_balearic

```catala
#[test]
declaration scope Check_RawBalearic_0:
  output result scope Raw_balearic.RawBalearic
scope Check_RawBalearic_0:
  definition result.habitual_residence equals 1
  definition result.taxable_base equals $0.00
  assertion result.reduced_base = $0.00

#[test]
declaration scope Check_RawBalearic_1:
  output result scope Raw_balearic.RawBalearic
scope Check_RawBalearic_1:
  definition result.habitual_residence equals 1
  definition result.taxable_base equals $2,999,999.99
  assertion result.reduced_base = $0.00

#[test]
declaration scope Check_RawBalearic_2:
  output result scope Raw_balearic.RawBalearic
scope Check_RawBalearic_2:
  definition result.habitual_residence equals 1
  definition result.taxable_base equals $3,000,000.00
  assertion result.reduced_base = $0.00

#[test]
declaration scope Check_RawBalearic_3:
  output result scope Raw_balearic.RawBalearic
scope Check_RawBalearic_3:
  definition result.habitual_residence equals 1
  definition result.taxable_base equals $3,000,000.01
  assertion result.reduced_base = $0.01

```
