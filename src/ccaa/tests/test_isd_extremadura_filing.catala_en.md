> Using Isd_extremadura_filing

# W8-EX-03 — Pruebas del Coder

```catala
#[test]
declaration scope TestExtremaduraIsdFilingContractBelow:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope TestExtremaduraIsdFilingContractBelow:
  definition result.accrual_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-29|
  definition result.on_death equals false
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 3
  definition result.valid_certificates equals 2
  assertion result.timely_filing = true
  assertion result.missing_certificates = 0
```

```catala
#[test]
declaration scope TestExtremaduraIsdFilingContractAt:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope TestExtremaduraIsdFilingContractAt:
  definition result.accrual_date equals |2026-08-31|
  definition result.filing_date equals |2026-09-30|
  definition result.on_death equals false
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 3
  definition result.valid_certificates equals 2
  assertion result.timely_filing = true
  assertion result.missing_certificates = 0
```

```catala
#[test]
declaration scope TestExtremaduraIsdFilingContractAbove:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope TestExtremaduraIsdFilingContractAbove:
  definition result.accrual_date equals |2026-08-31|
  definition result.filing_date equals |2026-10-01|
  definition result.on_death equals false
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 3
  definition result.valid_certificates equals 2
  assertion result.timely_filing = false
  assertion result.missing_certificates = 0
```

```catala
#[test]
declaration scope TestExtremaduraIsdFilingSuccessionBelow:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope TestExtremaduraIsdFilingSuccessionBelow:
  definition result.accrual_date equals |2026-08-31|
  definition result.filing_date equals |2027-02-27|
  definition result.on_death equals true
  definition result.adjusted_deadline equals |2027-02-28|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 3
  definition result.valid_certificates equals 2
  assertion result.timely_filing = true
  assertion result.missing_certificates = 1
```

```catala
#[test]
declaration scope TestExtremaduraIsdFilingSuccessionAt:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope TestExtremaduraIsdFilingSuccessionAt:
  definition result.accrual_date equals |2026-08-31|
  definition result.filing_date equals |2027-02-28|
  definition result.on_death equals true
  definition result.adjusted_deadline equals |2027-02-28|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 3
  definition result.valid_certificates equals 2
  assertion result.timely_filing = true
  assertion result.missing_certificates = 1
```

```catala
#[test]
declaration scope TestExtremaduraIsdFilingSuccessionAbove:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope TestExtremaduraIsdFilingSuccessionAbove:
  definition result.accrual_date equals |2026-08-31|
  definition result.filing_date equals |2027-03-01|
  definition result.on_death equals true
  definition result.adjusted_deadline equals |2027-02-28|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 3
  definition result.valid_certificates equals 2
  assertion result.timely_filing = false
  assertion result.missing_certificates = 1
```

```catala
#[test]
declaration scope TestExtremaduraIsdFilingWorkingDay:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope TestExtremaduraIsdFilingWorkingDay:
  definition result.accrual_date equals |2026-08-31|
  definition result.filing_date equals |2027-03-01|
  definition result.on_death equals true
  definition result.adjusted_deadline equals |2027-03-01|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 1
  definition result.valid_certificates equals 1
  assertion result.timely_filing = true
  assertion result.missing_certificates = 0
```

```catala
#[test]
declaration scope TestExtremaduraIsdFilingPremature:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope TestExtremaduraIsdFilingPremature:
  definition result.accrual_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-30|
  definition result.on_death equals false
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 0
  definition result.valid_certificates equals 0
  assertion result.timely_filing = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdFilingChallenge:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope TestExtremaduraIsdFilingChallenge:
  definition result.accrual_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.on_death equals false
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals true
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 0
  definition result.valid_certificates equals 0
  assertion result.collection_suspended = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdFilingReservation:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope TestExtremaduraIsdFilingReservation:
  definition result.accrual_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.on_death equals false
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals true
  definition result.right_reserved equals true
  definition result.bank_accounts equals 0
  definition result.valid_certificates equals 0
  assertion result.collection_suspended = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdFilingSeparate:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope TestExtremaduraIsdFilingSeparate:
  definition result.accrual_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.on_death equals false
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals true
  definition result.bank_accounts equals 0
  definition result.valid_certificates equals 0
  assertion result.collection_suspended = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdFilingNoticeOnly:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope TestExtremaduraIsdFilingNoticeOnly:
  definition result.accrual_date equals |2026-08-31|
  definition result.filing_date equals |2026-08-31|
  definition result.on_death equals false
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals true
  definition result.right_reserved equals false
  definition result.bank_accounts equals 0
  definition result.valid_certificates equals 0
  assertion result.collection_suspended = false
```
