> Using Isd_aragon_fiduciary

# W8-AR-04 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdFiduciary_CreditZero:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_CreditZero:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals true
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $0.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00

#[test]
declaration scope Test_AragonIsdFiduciary_CreditBelow:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_CreditBelow:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals true
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals -$0.01
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00

#[test]
declaration scope Test_AragonIsdFiduciary_CreditAt:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_CreditAt:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals true
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $0.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00

#[test]
declaration scope Test_AragonIsdFiduciary_CreditAbove:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_CreditAbove:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals true
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $0.01
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.01

#[test]
declaration scope Test_AragonIsdFiduciary_Election0:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_Election0:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Present content (|2026-01-30|)
  definition result.unassigned_assets equals true
  definition result.execution_made equals true
  definition result.previous_executions equals [$50.00]
  definition result.prior_family_relief equals $15.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $40.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $50.00
  assertion result.family_limit_used = $15.00
  assertion result.fiduciary_credit = $60.00

#[test]
declaration scope Test_AragonIsdFiduciary_Election1:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_Election1:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Present content (|2026-01-31|)
  definition result.unassigned_assets equals true
  definition result.execution_made equals true
  definition result.previous_executions equals [$50.00]
  definition result.prior_family_relief equals $15.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $40.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = false
  assertion result.estate_election = true
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $50.00
  assertion result.family_limit_used = $15.00
  assertion result.fiduciary_credit = $60.00

#[test]
declaration scope Test_AragonIsdFiduciary_Election2:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_Election2:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Present content (|2026-07-30|)
  definition result.unassigned_assets equals true
  definition result.execution_made equals true
  definition result.previous_executions equals [$50.00]
  definition result.prior_family_relief equals $15.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $40.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = false
  assertion result.estate_election = true
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $50.00
  assertion result.family_limit_used = $15.00
  assertion result.fiduciary_credit = $60.00

#[test]
declaration scope Test_AragonIsdFiduciary_Election3:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_Election3:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Present content (|2026-07-31|)
  definition result.unassigned_assets equals true
  definition result.execution_made equals true
  definition result.previous_executions equals [$50.00]
  definition result.prior_family_relief equals $15.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $40.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = false
  assertion result.estate_election = true
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $50.00
  assertion result.family_limit_used = $15.00
  assertion result.fiduciary_credit = $60.00

#[test]
declaration scope Test_AragonIsdFiduciary_Election4:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_Election4:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Present content (|2026-08-01|)
  definition result.unassigned_assets equals true
  definition result.execution_made equals true
  definition result.previous_executions equals [$50.00]
  definition result.prior_family_relief equals $15.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $40.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $50.00
  assertion result.family_limit_used = $15.00
  assertion result.fiduciary_credit = $60.00

#[test]
declaration scope Test_AragonIsdFiduciary_Final:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_Final:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Present content (|2026-02-01|)
  definition result.unassigned_assets equals false
  definition result.execution_made equals true
  definition result.previous_executions equals [$50.00; $70.00]
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals true
  assertion result.annual_information_due = false
  assertion result.estate_election = true
  assertion result.supplementary_assessment = true
  assertion result.prior_fiduciary_base = $120.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $80.00

#[test]
declaration scope Test_AragonIsdFiduciary_Refund:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_Refund:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals true
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals true
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00

#[test]
declaration scope Test_AragonIsdFiduciary_OtherCredit:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_OtherCredit:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals true
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals true
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00

#[test]
declaration scope Test_AragonIsdFiduciary_NoExecution:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_NoExecution:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals true
  definition result.execution_made equals false
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $0.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00

#[test]
declaration scope Test_AragonIsdFiduciary_Exhausted:
  output result scope Isd_aragon_fiduciary.AragonIsdFiduciary

scope Test_AragonIsdFiduciary_Exhausted:
  definition result.deceased_on equals |2026-01-31|
  definition result.estate_election_date equals Absent
  definition result.unassigned_assets equals true
  definition result.execution_made equals true
  definition result.previous_executions equals []
  definition result.prior_family_relief equals $0.00
  definition result.provisional_payment equals $100.00
  definition result.already_credited equals $100.00
  definition result.eligible_execution_tax equals $80.00
  definition result.refund_requested equals false
  definition result.other_credit_available equals false
  definition result.execution_complete equals false
  assertion result.annual_information_due = true
  assertion result.estate_election = false
  assertion result.supplementary_assessment = false
  assertion result.prior_fiduciary_base = $0.00
  assertion result.family_limit_used = $0.00
  assertion result.fiduciary_credit = $0.00
```
