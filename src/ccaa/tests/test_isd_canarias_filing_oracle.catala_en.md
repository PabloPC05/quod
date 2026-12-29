> Using Isd_canarias_filing

# W8-CA-16 · Oracle · Plazos, complementaria y tasación

BOC-j-2009-90008, arts. 27, 27 bis. ADR 083, §§ 1, 2 y 7.

El vencimiento ordinario se ajusta al último día del mes de destino. En la complementaria y la notificación separada se suma un mes al día siguiente del hecho. La reserva motivada con notificación conjunta suspende el ingreso y los plazos incluso antes de la solicitud.

## Devengo, consolidación y complementaria

```catala
#[test]
declaration scope Test_W8_CA_16_Death_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_Death_Oracle:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2027-02-28|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_W8_CA_16_PendingUsufruct_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_PendingUsufruct_Oracle:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-07-31|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_W8_CA_16_SixMonths_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_SixMonths_Oracle:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-06-15|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-12-15|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_W8_CA_16_Gift_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_Gift_Oracle:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-01-31|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-02-28|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_W8_CA_16_YearChange_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_YearChange_Oracle:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2027-01-31|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_W8_CA_16_BeforeMonthEnd_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_BeforeMonthEnd_Oracle:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-02-27|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_W8_CA_16_MonthEnd_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_MonthEnd_Oracle:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-02-28|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_W8_CA_16_AfterMonthEnd_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_AfterMonthEnd_Oracle:
  definition result.death_or_pending_usufruct equals false
  definition result.accrual_date equals |2026-01-29|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2026-02-28|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_W8_CA_16_BeforeSixMonthEnd_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_BeforeSixMonthEnd_Oracle:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-08-27|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2027-02-27|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_W8_CA_16_SixMonthEnd_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_SixMonthEnd_Oracle:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-08-28|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2027-02-28|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_W8_CA_16_AfterSixMonthEnd_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_AfterSixMonthEnd_Oracle:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-08-29|
  definition result.breach_date equals Absent
  assertion result.filing_deadline = |2027-02-28|
  assertion result.supplementary_deadline = Absent

#[test]
declaration scope Test_W8_CA_16_Breach_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_Breach_Oracle:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.breach_date equals Present content |2026-12-31|
  assertion result.filing_deadline = |2027-02-28|
  assertion result.supplementary_deadline = Present content |2027-02-01|

#[test]
declaration scope Test_W8_CA_16_BreachLeap_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_BreachLeap_Oracle:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.breach_date equals Present content |2028-01-30|
  assertion result.filing_deadline = |2027-02-28|
  assertion result.supplementary_deadline = Present content |2028-02-29|

#[test]
declaration scope Test_W8_CA_16_BreachOrdinary_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasFiling
scope Test_W8_CA_16_BreachOrdinary_Oracle:
  definition result.death_or_pending_usufruct equals true
  definition result.accrual_date equals |2026-08-31|
  definition result.breach_date equals Present content |2027-04-15|
  assertion result.filing_deadline = |2027-02-28|
  assertion result.supplementary_deadline = Present content |2027-05-16|
```

## Primera reclamación, reserva y firmeza

```catala
#[test]
declaration scope Test_W8_CA_16_NoRequest_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_NoRequest_Oracle:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-06-30|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals true
  definition result.request_date equals Absent
  assertion result.request_deadline = |2026-06-30|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = false

#[test]
declaration scope Test_W8_CA_16_ClaimBefore_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_ClaimBefore_Oracle:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-06-30|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals true
  definition result.request_date equals Present content |2026-06-29|
  assertion result.request_deadline = |2026-06-30|
  assertion result.timely_request = true
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_W8_CA_16_ClaimAt_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_ClaimAt_Oracle:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-06-30|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals true
  definition result.request_date equals Present content |2026-06-30|
  assertion result.request_deadline = |2026-06-30|
  assertion result.timely_request = true
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_W8_CA_16_ClaimAfter_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_ClaimAfter_Oracle:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-06-30|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals true
  definition result.request_date equals Present content |2026-07-01|
  assertion result.request_deadline = |2026-06-30|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = false

#[test]
declaration scope Test_W8_CA_16_Reserved_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_Reserved_Oracle:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-06-30|
  definition result.reasoned_reservation equals true
  definition result.final_resolution_date equals Present content |2026-09-30|
  definition result.deadline_after_finality equals Present content |2026-10-30|
  definition result.joint_notice equals true
  definition result.request_date equals Absent
  assertion result.request_deadline = |2026-10-30|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_W8_CA_16_SeparateReservation_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_SeparateReservation_Oracle:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-06-30|
  definition result.reasoned_reservation equals true
  definition result.final_resolution_date equals Present content |2026-09-30|
  definition result.deadline_after_finality equals Present content |2026-10-30|
  definition result.joint_notice equals false
  definition result.request_date equals Absent
  assertion result.request_deadline = |2026-10-30|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = false

#[test]
declaration scope Test_W8_CA_16_FinalityBefore_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_FinalityBefore_Oracle:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-06-30|
  definition result.reasoned_reservation equals true
  definition result.final_resolution_date equals Present content |2026-09-30|
  definition result.deadline_after_finality equals Present content |2026-10-30|
  definition result.joint_notice equals true
  definition result.request_date equals Present content |2026-10-29|
  assertion result.request_deadline = |2026-10-30|
  assertion result.timely_request = true
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_W8_CA_16_FinalityAt_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_FinalityAt_Oracle:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-06-30|
  definition result.reasoned_reservation equals true
  definition result.final_resolution_date equals Present content |2026-09-30|
  definition result.deadline_after_finality equals Present content |2026-10-30|
  definition result.joint_notice equals true
  definition result.request_date equals Present content |2026-10-30|
  assertion result.request_deadline = |2026-10-30|
  assertion result.timely_request = true
  assertion result.payment_and_claims_suspended = true

#[test]
declaration scope Test_W8_CA_16_FinalityAfter_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_FinalityAfter_Oracle:
  definition result.transferor_request equals false
  definition result.separate_notice_date equals Absent
  definition result.first_claim_deadline equals |2026-06-30|
  definition result.reasoned_reservation equals true
  definition result.final_resolution_date equals Present content |2026-09-30|
  definition result.deadline_after_finality equals Present content |2026-10-30|
  definition result.joint_notice equals true
  definition result.request_date equals Present content |2026-10-31|
  assertion result.request_deadline = |2026-10-30|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = true
```

## Transmitente con notificación separada

```catala
#[test]
declaration scope Test_W8_CA_16_NoTransferorRequest_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_NoTransferorRequest_Oracle:
  definition result.transferor_request equals true
  definition result.separate_notice_date equals Present content |2026-01-30|
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals false
  definition result.request_date equals Absent
  assertion result.request_deadline = |2026-02-28|
  assertion result.timely_request = false
  assertion result.payment_and_claims_suspended = false

#[test]
declaration scope Test_W8_CA_16_NoticeBefore_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_NoticeBefore_Oracle:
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
declaration scope Test_W8_CA_16_NoticeAt_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_NoticeAt_Oracle:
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
declaration scope Test_W8_CA_16_NoticeAfter_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_NoticeAfter_Oracle:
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

#[test]
declaration scope Test_W8_CA_16_NoticeYearChange_Oracle:
  output result scope Isd_canarias_filing.IsdCanariasAppraisal
scope Test_W8_CA_16_NoticeYearChange_Oracle:
  definition result.transferor_request equals true
  definition result.separate_notice_date equals Present content |2026-12-31|
  definition result.first_claim_deadline equals |2026-03-31|
  definition result.reasoned_reservation equals false
  definition result.final_resolution_date equals Absent
  definition result.deadline_after_finality equals Absent
  definition result.joint_notice equals false
  definition result.request_date equals Present content |2027-02-01|
  assertion result.request_deadline = |2027-02-01|
  assertion result.timely_request = true
  assertion result.payment_and_claims_suspended = true
```
