> Using Isd_extremadura_common_rules

# W8-EX-01 · ISD 2026 · Extremadura · Equiparación, pago y opción · Oracle

Arts. 31, 52 y 69. Se comprueban por separado la prueba del vínculo, el pago de las arras y la opción en plazo. El mes de regularización se cuenta desde el incumplimiento.

```catala
#[test]
declaration scope Test_W8EX01_Spouse_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Spouse_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_Separated_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Separated_Oracle:
  definition result.spouse equals true
  definition result.separated equals true
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = false
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_Unproven_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Unproven_Oracle:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = false
  assertion result.payment_valid = false
  assertion result.option_valid = true
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_Certificate_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Certificate_Oracle:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals true
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals true
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_ConstitutionDeed_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_ConstitutionDeed_Oracle:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals true
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_DepositNegative_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_DepositNegative_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals (-$0.01)
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = false
  assertion result.option_valid = true
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_DepositCent_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_DepositCent_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.01
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_DepositBelow_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_DepositBelow_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $2,999.99
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_DepositLimit_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_DepositLimit_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $3,000.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_DepositAbove_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_DepositAbove_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $3,000.01
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = false
  assertion result.option_valid = true
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_Missing_explicit_option_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Missing_explicit_option_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = false
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_Missing_applied_in_return_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Missing_applied_in_return_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = false
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_Missing_election_in_ordinary_period_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Missing_election_in_ordinary_period_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = false
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_Extended_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Extended_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals true
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_Unconditional_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Unconditional_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope Test_W8EX01_Breach20260131_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Breach20260131_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Present content |2026-01-31|
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Present content |2026-02-28|
```

```catala
#[test]
declaration scope Test_W8EX01_Breach20260829_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Breach20260829_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Present content |2026-08-29|
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Present content |2026-09-29|
```

```catala
#[test]
declaration scope Test_W8EX01_Breach20260830_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Breach20260830_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Present content |2026-08-30|
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Present content |2026-09-30|
```

```catala
#[test]
declaration scope Test_W8EX01_Breach20260831_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Breach20260831_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Present content |2026-08-31|
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Present content |2026-09-30|
```

```catala
#[test]
declaration scope Test_W8EX01_Breach20260901_Oracle:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope Test_W8EX01_Breach20260901_Oracle:
  definition result.spouse equals true
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Present content |2026-09-01|
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.amendment_deadline = Present content |2026-10-01|
```
