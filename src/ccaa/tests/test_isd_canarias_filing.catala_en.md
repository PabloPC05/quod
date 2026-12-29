> Using Isd_canarias_filing

# W8-CA-16 · Coder · ADR 083 · ISD 2026 · Canarias · Plazos, complementaria y tasación

```catala
#[test]
declaration scope Test_CA16_Ordinary:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_Ordinary:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-01-31|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-02-28|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_CA16_Death:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_Death:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-07-31|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_CA16_PendingUsufruct:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_PendingUsufruct:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2027-02-28|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_CA16_Month20260128:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_Month20260128:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-02-28|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_CA16_SixMonths20260128:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_SixMonths20260128:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-01-28|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-07-28|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_CA16_Month20260129:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_Month20260129:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-01-29|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-02-28|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_CA16_SixMonths20260129:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_SixMonths20260129:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-01-29|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-07-29|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_CA16_Month20260130:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_Month20260130:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-01-30|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-02-28|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_CA16_SixMonths20260130:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_SixMonths20260130:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-01-30|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-07-30|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_CA16_Month20260830:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_Month20260830:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-08-30|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-09-30|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_CA16_SixMonths20260830:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_SixMonths20260830:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-08-30|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2027-02-28|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_CA16_Month20260901:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_Month20260901:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-09-01|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-10-01|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_CA16_SixMonths20260901:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_SixMonths20260901:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-09-01|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2027-03-01|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_CA16_Breach20261230:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_Breach20261230:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-01-31|
  definition result.breach_date equals Present content |2026-12-30|
  assertion result.filing_deadline = |2026-02-28|
  assertion result.supplementary_deadline = Present content |2027-01-31|

#[test]
declaration scope Test_CA16_Breach20261231:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_Breach20261231:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-01-31|
  definition result.breach_date equals Present content |2026-12-31|
  assertion result.filing_deadline = |2026-02-28|
  assertion result.supplementary_deadline = Present content |2027-02-01|

#[test]
declaration scope Test_CA16_Breach20270101:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_Breach20270101:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-01-31|
  definition result.breach_date equals Present content |2027-01-01|
  assertion result.filing_deadline = |2026-02-28|
  assertion result.supplementary_deadline = Present content |2027-02-02|

#[test]
declaration scope Test_CA16_Breach20280130:
  output result scope Isd_canarias_filing.IsdCanariasFiling

scope Test_CA16_Breach20280130:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-01-31|
  definition result.breach_date equals Present content |2028-01-30|
  assertion result.filing_deadline = |2026-02-28|
  assertion result.supplementary_deadline = Present content |2028-02-29|

#[test]
declaration scope Test_CA16_Ordinary20260330:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_Ordinary20260330:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2026-03-30|
  assertion result.request_deadline = |2026-03-31|
  assertion result.timely_request = true
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_CA16_Ordinary20260331:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_Ordinary20260331:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2026-03-31|
  assertion result.request_deadline = |2026-03-31|
  assertion result.timely_request = true
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_CA16_Ordinary20260401:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_Ordinary20260401:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2026-04-01|
  assertion result.request_deadline = |2026-03-31|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = false

#[test]
declaration scope Test_CA16_Transferor20260130:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_Transferor20260130:
  definition result.transferor_request equals true
  definition result.separate_notice_date equals Present content |2026-01-30|
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2026-01-30|
  assertion result.request_deadline = |2026-02-28|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = false

#[test]
declaration scope Test_CA16_Transferor20260131:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_Transferor20260131:
  definition result.transferor_request equals true
  definition result.separate_notice_date equals Present content |2026-01-30|
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2026-01-31|
  assertion result.request_deadline = |2026-02-28|
  assertion result.timely_request = true
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_CA16_Transferor20260227:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_Transferor20260227:
  definition result.transferor_request equals true
  definition result.separate_notice_date equals Present content |2026-01-30|
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2026-02-27|
  assertion result.request_deadline = |2026-02-28|
  assertion result.timely_request = true
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_CA16_Transferor20260228:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_Transferor20260228:
  definition result.transferor_request equals true
  definition result.separate_notice_date equals Present content |2026-01-30|
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2026-02-28|
  assertion result.request_deadline = |2026-02-28|
  assertion result.timely_request = true
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_CA16_Transferor20260301:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_Transferor20260301:
  definition result.transferor_request equals true
  definition result.separate_notice_date equals Present content |2026-01-30|
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2026-03-01|
  assertion result.request_deadline = |2026-02-28|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = false

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA16_NoNotice.
declaration scope Reject_CA16_NoNotice:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Reject_CA16_NoNotice:
  definition result.transferor_request equals true
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals false
  definition result.request_date equals Absent

#[test]
declaration scope Test_CA16_NoReservation:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_NoReservation:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals true
  definition result.request_date equals Absent
  assertion result.request_deadline = |2026-03-31|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = false

#[test]
declaration scope Test_CA16_SeparateReservation:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_SeparateReservation:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals true
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals false
  definition result.request_date equals Absent
  assertion result.request_deadline = |2026-03-31|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = false

#[test]
declaration scope Test_CA16_JointReservation:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_JointReservation:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals true
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals true
  definition result.request_date equals Absent
  assertion result.request_deadline = |2026-03-31|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_CA16_Reservation20260429:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_Reservation20260429:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals true
  definition result.final_resolution_date equals Present content |2026-04-30|
  definition result.deadline_after_finality equals Present content |2026-05-30|
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2026-04-29|
  assertion result.request_deadline = |2026-05-30|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = false

#[test]
declaration scope Test_CA16_Reservation20260430:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_Reservation20260430:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals true
  definition result.final_resolution_date equals Present content |2026-04-30|
  definition result.deadline_after_finality equals Present content |2026-05-30|
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2026-04-30|
  assertion result.request_deadline = |2026-05-30|
  assertion result.timely_request = true
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_CA16_Reservation20260529:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_Reservation20260529:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals true
  definition result.final_resolution_date equals Present content |2026-04-30|
  definition result.deadline_after_finality equals Present content |2026-05-30|
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2026-05-29|
  assertion result.request_deadline = |2026-05-30|
  assertion result.timely_request = true
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_CA16_Reservation20260530:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_Reservation20260530:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals true
  definition result.final_resolution_date equals Present content |2026-04-30|
  definition result.deadline_after_finality equals Present content |2026-05-30|
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2026-05-30|
  assertion result.request_deadline = |2026-05-30|
  assertion result.timely_request = true
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_CA16_Reservation20260531:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Test_CA16_Reservation20260531:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals true
  definition result.final_resolution_date equals Present content |2026-04-30|
  definition result.deadline_after_finality equals Present content |2026-05-30|
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2026-05-31|
  assertion result.request_deadline = |2026-05-30|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = false

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA16_MissingDeadline.
declaration scope Reject_CA16_MissingDeadline:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal

scope Reject_CA16_MissingDeadline:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals true
  definition result.final_resolution_date equals Present content |2026-04-30|
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals false
  definition result.request_date equals Absent
```
