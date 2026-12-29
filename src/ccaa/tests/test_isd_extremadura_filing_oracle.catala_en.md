> Using Isd_extremadura_filing

# W8-EX-03 · ISD 2026 · Extremadura · Plazos, tasación y certificados · Oracle

Arts. 34, 35 y 70. Se contrasta el vencimiento administrativo de uno o seis meses. Cada certificado válido cubre una cuenta durante el año natural anterior, período ya comprobado por el llamador.

```catala
#[test]
declaration scope Test_W8EX03_DeathSameDay_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_DeathSameDay_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals |2026-03-31|
  definition result.on_death equals true
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 2
  definition result.valid_certificates equals 1
  assertion result.timely_filing = true
  assertion result.collection_suspended = false
  assertion result.missing_certificates = 1
```

```catala
#[test]
declaration scope Test_W8EX03_DeathBefore_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_DeathBefore_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals |2026-09-29|
  definition result.on_death equals true
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 2
  definition result.valid_certificates equals 1
  assertion result.timely_filing = true
  assertion result.collection_suspended = false
  assertion result.missing_certificates = 1
```

```catala
#[test]
declaration scope Test_W8EX03_DeathDue_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_DeathDue_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals |2026-09-30|
  definition result.on_death equals true
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 2
  definition result.valid_certificates equals 1
  assertion result.timely_filing = true
  assertion result.collection_suspended = false
  assertion result.missing_certificates = 1
```

```catala
#[test]
declaration scope Test_W8EX03_DeathLate_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_DeathLate_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals |2026-10-01|
  definition result.on_death equals true
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 2
  definition result.valid_certificates equals 1
  assertion result.timely_filing = false
  assertion result.collection_suspended = false
  assertion result.missing_certificates = 1
```

```catala
#[test]
declaration scope Test_W8EX03_GiftSameDay_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_GiftSameDay_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals |2026-03-31|
  definition result.on_death equals false
  definition result.adjusted_deadline equals |2026-04-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 2
  definition result.valid_certificates equals 1
  assertion result.timely_filing = true
  assertion result.collection_suspended = false
  assertion result.missing_certificates = 0
```

```catala
#[test]
declaration scope Test_W8EX03_GiftBefore_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_GiftBefore_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals |2026-04-29|
  definition result.on_death equals false
  definition result.adjusted_deadline equals |2026-04-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 2
  definition result.valid_certificates equals 1
  assertion result.timely_filing = true
  assertion result.collection_suspended = false
  assertion result.missing_certificates = 0
```

```catala
#[test]
declaration scope Test_W8EX03_GiftDue_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_GiftDue_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals |2026-04-30|
  definition result.on_death equals false
  definition result.adjusted_deadline equals |2026-04-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 2
  definition result.valid_certificates equals 1
  assertion result.timely_filing = true
  assertion result.collection_suspended = false
  assertion result.missing_certificates = 0
```

```catala
#[test]
declaration scope Test_W8EX03_GiftLate_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_GiftLate_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals |2026-05-01|
  definition result.on_death equals false
  definition result.adjusted_deadline equals |2026-04-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 2
  definition result.valid_certificates equals 1
  assertion result.timely_filing = false
  assertion result.collection_suspended = false
  assertion result.missing_certificates = 0
```

```catala
#[test]
declaration scope Test_W8EX03_AdjustedMonday_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_AdjustedMonday_Oracle:
  # El 28 de febrero de 2026 cae en sábado.
  definition result.accrual_date equals |2026-01-31|
  definition result.filing_date equals |2026-03-02|
  definition result.on_death equals false
  definition result.adjusted_deadline equals |2026-03-02|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 0
  definition result.valid_certificates equals 0
  assertion result.timely_filing = true
  assertion result.collection_suspended = false
  assertion result.missing_certificates = 0
```

```catala
#[test]
declaration scope Test_W8EX03_RequestWithoutJointNotice_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_RequestWithoutJointNotice_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals |2026-09-30|
  definition result.on_death equals true
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals true
  definition result.joint_notice equals false
  definition result.right_reserved equals false
  definition result.bank_accounts equals 2
  definition result.valid_certificates equals 1
  assertion result.timely_filing = true
  assertion result.collection_suspended = true
  assertion result.missing_certificates = 1
```

```catala
#[test]
declaration scope Test_W8EX03_Request_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_Request_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals |2026-09-30|
  definition result.on_death equals true
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals true
  definition result.joint_notice equals true
  definition result.right_reserved equals false
  definition result.bank_accounts equals 2
  definition result.valid_certificates equals 2
  assertion result.timely_filing = true
  assertion result.collection_suspended = true
  assertion result.missing_certificates = 0
```

```catala
#[test]
declaration scope Test_W8EX03_Reservation_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_Reservation_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals |2026-09-30|
  definition result.on_death equals true
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals true
  definition result.right_reserved equals true
  definition result.bank_accounts equals 2
  definition result.valid_certificates equals 0
  assertion result.timely_filing = true
  assertion result.collection_suspended = true
  assertion result.missing_certificates = 2
```

```catala
#[test]
declaration scope Test_W8EX03_SeparateNotices_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_SeparateNotices_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals |2026-09-30|
  definition result.on_death equals true
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals false
  definition result.right_reserved equals true
  definition result.bank_accounts equals 0
  definition result.valid_certificates equals 0
  assertion result.timely_filing = true
  assertion result.collection_suspended = false
  assertion result.missing_certificates = 0
```

```catala
#[test]
declaration scope Test_W8EX03_JointNoticeAlone_Oracle:
  output result scope Isd_extremadura_filing.ExtremaduraIsdFiling

scope Test_W8EX03_JointNoticeAlone_Oracle:
  definition result.accrual_date equals |2026-03-31|
  definition result.filing_date equals |2026-09-30|
  definition result.on_death equals true
  definition result.adjusted_deadline equals |2026-09-30|
  definition result.challenge_timely equals false
  definition result.joint_notice equals true
  definition result.right_reserved equals false
  definition result.bank_accounts equals 2
  definition result.valid_certificates equals 3
  assertion result.timely_filing = true
  assertion result.collection_suspended = false
  assertion result.missing_certificates = 0
```
