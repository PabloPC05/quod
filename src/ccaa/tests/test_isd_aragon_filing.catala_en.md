> Using Isd_aragon_filing

# W8-AR-02 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdFiling_GiftSameDay:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_GiftSameDay:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-01-30|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-02-28|
  assertion result.timely_filing = true

#[test]
declaration scope Test_AragonIsdFiling_GiftBefore:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_GiftBefore:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-02-27|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-02-28|
  assertion result.timely_filing = true

#[test]
declaration scope Test_AragonIsdFiling_GiftDue:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_GiftDue:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-02-28|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-02-28|
  assertion result.timely_filing = true

#[test]
declaration scope Test_AragonIsdFiling_GiftAfter:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_GiftAfter:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-03-01|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-02-28|
  assertion result.timely_filing = false

#[test]
declaration scope Test_AragonIsdFiling_DeathSameDay:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_DeathSameDay:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-01-30|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-07-31|
  assertion result.timely_filing = true

#[test]
declaration scope Test_AragonIsdFiling_DeathBefore:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_DeathBefore:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-07-30|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-07-31|
  assertion result.timely_filing = true

#[test]
declaration scope Test_AragonIsdFiling_DeathDue:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_DeathDue:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-07-31|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-07-31|
  assertion result.timely_filing = true

#[test]
declaration scope Test_AragonIsdFiling_DeathAfter:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_DeathAfter:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-08-01|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-07-31|
  assertion result.timely_filing = false

#[test]
declaration scope Test_AragonIsdFiling_Request20260130:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_Request20260130:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-09-10|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content (|2026-01-30|)
  definition result.extended_deadline equals Present content (|2027-01-31|)
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = true
  assertion result.filing_deadline = |2027-01-31|
  assertion result.timely_filing = true

#[test]
declaration scope Test_AragonIsdFiling_Request20260729:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_Request20260729:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-09-10|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content (|2026-07-29|)
  definition result.extended_deadline equals Present content (|2027-01-31|)
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = true
  assertion result.filing_deadline = |2027-01-31|
  assertion result.timely_filing = true

#[test]
declaration scope Test_AragonIsdFiling_Request20260730:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_Request20260730:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-09-10|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content (|2026-07-30|)
  definition result.extended_deadline equals Present content (|2027-01-31|)
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = true
  assertion result.filing_deadline = |2027-01-31|
  assertion result.timely_filing = true

#[test]
declaration scope Test_AragonIsdFiling_Request20260731:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_Request20260731:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-09-10|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content (|2026-07-31|)
  definition result.extended_deadline equals Present content (|2027-01-31|)
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-07-31|
  assertion result.timely_filing = false

#[test]
declaration scope Test_AragonIsdFiling_Request20260129:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_Request20260129:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-09-10|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content (|2026-01-29|)
  definition result.extended_deadline equals Present content (|2027-01-31|)
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-07-31|
  assertion result.timely_filing = false

#[test]
declaration scope Test_AragonIsdFiling_NoGrant:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_NoGrant:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-08-01|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content (|2026-02-01|)
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = true
  assertion result.filing_deadline = |2026-07-31|
  assertion result.timely_filing = false

#[test]
declaration scope Test_AragonIsdFiling_Usufruct:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_Usufruct:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-07-31|
  definition result.on_death equals false
  definition result.deferred_usufruct equals true
  definition result.extension_request equals Present content (|2026-02-02|)
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-07-31|
  assertion result.timely_filing = true

#[test]
declaration scope Test_AragonIsdFiling_WorkingDay:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_WorkingDay:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-03-02|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content (|2026-01-31|)
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-03-02|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-03-02|
  assertion result.timely_filing = true

#[test]
declaration scope Test_AragonIsdFiling_Unauthorized:
  output result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFiling_Unauthorized:
  definition result.accrual_date equals |2026-01-30|
  definition result.filing_date equals |2026-01-31|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-01-31|
  definition result.authorized_channel equals false
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-02-28|
  assertion result.timely_filing = false
```
