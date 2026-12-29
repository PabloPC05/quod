> Using Isd_aragon_filing

# W8-AR-02 · ISD 2026 · Aragón · Presentación y prórroga · Oracle

El art. 133-1 lleva el vencimiento inhábil al primer hábil. Se comprueban por separado la solicitud dentro de seis meses del devengo y la concesión del art. 133-5.

## Donación del 30 de abril y traslado al lunes 1 de junio

```catala
#[test]
declaration scope Test_AragonIsdFilingGiftImmediate_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingGiftImmediate_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-04-30|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-06-01|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-06-01|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingGiftEve_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingGiftEve_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-05-31|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-06-01|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-06-01|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingGiftDeadline_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingGiftDeadline_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-06-01|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-06-01|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-06-01|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingGiftLate_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingGiftLate_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-06-02|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-06-01|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-06-01|
  assertion result.timely_filing = false
```

## Vencimiento de un mes sin traslado al lunes

```catala
#[test]
declaration scope Test_AragonIsdFilingAprilSameDay_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingAprilSameDay_Oracle:
  definition result.accrual_date equals |2026-03-29|
  definition result.filing_date equals |2026-03-29|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-04-30|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-04-30|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingAprilEve_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingAprilEve_Oracle:
  definition result.accrual_date equals |2026-03-29|
  definition result.filing_date equals |2026-04-29|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-04-30|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-04-30|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingAprilDeadline_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingAprilDeadline_Oracle:
  definition result.accrual_date equals |2026-03-29|
  definition result.filing_date equals |2026-04-30|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-04-30|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-04-30|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingAprilLate_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingAprilLate_Oracle:
  definition result.accrual_date equals |2026-03-29|
  definition result.filing_date equals |2026-05-01|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-04-30|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-04-30|
  assertion result.timely_filing = false
```

## Canal y solicitud en donaciones

```catala
#[test]
declaration scope Test_AragonIsdFilingChannel_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingChannel_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-06-01|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-06-01|
  definition result.authorized_channel equals false
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-06-01|
  assertion result.timely_filing = false
```

```catala
#[test]
declaration scope Test_AragonIsdFilingGiftRequest_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingGiftRequest_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-06-02|
  definition result.on_death equals false
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content |2026-05-15|
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-06-01|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-06-01|
  assertion result.timely_filing = false
```

## Fallecimiento, usufructo diferido y prórroga

```catala
#[test]
declaration scope Test_AragonIsdFilingDeathImmediate_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingDeathImmediate_Oracle:
  definition result.accrual_date equals |2026-08-30|
  definition result.filing_date equals |2026-08-30|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2027-03-01|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2027-03-01|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingDeathEve_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingDeathEve_Oracle:
  definition result.accrual_date equals |2026-08-30|
  definition result.filing_date equals |2027-02-28|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2027-03-01|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2027-03-01|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingDeathDeadline_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingDeathDeadline_Oracle:
  definition result.accrual_date equals |2026-08-30|
  definition result.filing_date equals |2027-03-01|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2027-03-01|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2027-03-01|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingDeathLate_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingDeathLate_Oracle:
  definition result.accrual_date equals |2026-08-30|
  definition result.filing_date equals |2027-03-02|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2027-03-01|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2027-03-01|
  assertion result.timely_filing = false
```

```catala
#[test]
declaration scope Test_AragonIsdFilingUsufruct_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingUsufruct_Oracle:
  definition result.accrual_date equals |2026-08-30|
  definition result.filing_date equals |2027-03-01|
  definition result.on_death equals false
  definition result.deferred_usufruct equals true
  definition result.extension_request equals Absent
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2027-03-01|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2027-03-01|
  assertion result.timely_filing = true
```

## Solicitud y presentación sin concesión de prórroga

Para el devengo del 30 de abril, el plazo de solicitud termina el 30 de octubre
(art. 133-5). El de presentación parte del 1 de mayo y alcanza el domingo 1 de
noviembre (art. 133-1.3 y ADR 084 §2). El calendario aportado marca el lunes 2
como inhábil y el martes 3 como primer hábil. Se comprueban los cuatro momentos
de solicitud con presentación tardía y los días contiguos al vencimiento.

```catala
#[test]
declaration scope Test_AragonIsdFilingRequestSameDay_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingRequestSameDay_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-11-04|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content |2026-04-30|
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-11-03|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = true
  assertion result.filing_deadline = |2026-11-03|
  assertion result.timely_filing = false
```

```catala
#[test]
declaration scope Test_AragonIsdFilingRequestEve_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingRequestEve_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-11-04|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content |2026-10-29|
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-11-03|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = true
  assertion result.filing_deadline = |2026-11-03|
  assertion result.timely_filing = false
```

```catala
#[test]
declaration scope Test_AragonIsdFilingRequestLimit_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingRequestLimit_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-11-04|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content |2026-10-30|
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-11-03|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = true
  assertion result.filing_deadline = |2026-11-03|
  assertion result.timely_filing = false
```

```catala
#[test]
declaration scope Test_AragonIsdFilingRequestLate_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingRequestLate_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-11-04|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content |2026-10-31|
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-11-03|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-11-03|
  assertion result.timely_filing = false
```

```catala
#[test]
declaration scope Test_AragonIsdFilingOnEveRequestSameDay_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingOnEveRequestSameDay_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-11-02|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content |2026-04-30|
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-11-03|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = true
  assertion result.filing_deadline = |2026-11-03|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingOnEveRequestEve_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingOnEveRequestEve_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-11-02|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content |2026-10-29|
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-11-03|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = true
  assertion result.filing_deadline = |2026-11-03|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingOnEveRequestLimit_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingOnEveRequestLimit_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-11-02|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content |2026-10-30|
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-11-03|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = true
  assertion result.filing_deadline = |2026-11-03|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingOnEveRequestLate_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingOnEveRequestLate_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-11-02|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content |2026-10-31|
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-11-03|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-11-03|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingWithoutGrantDeadline_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingWithoutGrantDeadline_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2026-11-03|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content |2026-10-30|
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-11-03|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = true
  assertion result.filing_deadline = |2026-11-03|
  assertion result.timely_filing = true
```

## Vencimiento ordinario el 30 de octubre y solicitud fuera de plazo

Con devengo el 29 de abril, el plazo de solicitud termina el 29 de octubre
y el de presentación el día 30. La presentación del 2 de noviembre es tardía.

```catala
#[test]
declaration scope Test_AragonIsdFilingOctoberDeadline_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingOctoberDeadline_Oracle:
  definition result.accrual_date equals |2026-04-29|
  definition result.filing_date equals |2026-11-02|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content |2026-10-30|
  definition result.extended_deadline equals Absent
  definition result.next_working_day equals |2026-10-30|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = false
  assertion result.filing_deadline = |2026-10-30|
  assertion result.timely_filing = false
```

## Prórroga concedida

```catala
#[test]
declaration scope Test_AragonIsdFilingGranted_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingGranted_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2027-04-30|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content |2026-10-30|
  definition result.extended_deadline equals Present content |2027-04-30|
  definition result.next_working_day equals |2026-11-03|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = true
  assertion result.filing_deadline = |2027-04-30|
  assertion result.timely_filing = true
```

```catala
#[test]
declaration scope Test_AragonIsdFilingExpired_Oracle:
  result scope Isd_aragon_filing.AragonIsdFiling

scope Test_AragonIsdFilingExpired_Oracle:
  definition result.accrual_date equals |2026-04-30|
  definition result.filing_date equals |2027-05-01|
  definition result.on_death equals true
  definition result.deferred_usufruct equals false
  definition result.extension_request equals Present content |2026-10-29|
  definition result.extended_deadline equals Present content |2027-04-30|
  definition result.next_working_day equals |2026-11-03|
  definition result.authorized_channel equals true
  assertion result.extension_requested_in_time = true
  assertion result.filing_deadline = |2027-04-30|
  assertion result.timely_filing = false
```
