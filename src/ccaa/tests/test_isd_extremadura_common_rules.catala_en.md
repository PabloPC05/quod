> Using Isd_extremadura_common_rules

# W8-EX-01 — Pruebas del Coder

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesDeposit0Below:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesDeposit0Below:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals -$0.01
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.payment_valid = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesDeposit0At:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesDeposit0At:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.payment_valid = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesDeposit0Above:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesDeposit0Above:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.01
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.payment_valid = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesDeposit3000Below:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesDeposit3000Below:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $2,999.99
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.payment_valid = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesDeposit3000At:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesDeposit3000At:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $3,000.00
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.payment_valid = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesDeposit3000Above:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesDeposit3000Above:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $3,000.01
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.payment_valid = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesTransfer:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesTransfer:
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
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.payment_valid = true
  assertion result.option_valid = true
  assertion result.equivalent_spouse = true
  assertion result.amendment_deadline = Absent
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesOverLimitDespiteBank:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesOverLimitDespiteBank:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals true
  definition result.private_cash_deposit equals $3,000.01
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.payment_valid = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesSeparated:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesSeparated:
  definition result.spouse equals true
  definition result.separated equals true
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesRegistered:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesRegistered:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals true
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals true
  assertion result.equivalent_spouse = true
  assertion result.payment_valid = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesPublicDocument:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesPublicDocument:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals true
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.equivalent_spouse = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesOrdinary:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesOrdinary:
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
  assertion result.option_valid = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesExtension:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesExtension:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals true
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.option_valid = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesLate:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesLate:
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
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.option_valid = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesOmitted:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesOmitted:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals true
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.option_valid = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesImplicit:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesImplicit:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals true
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals true
  definition result.breach_date equals Absent
  definition result.election_in_ordinary_period equals true
  definition result.no_payment_required equals false
  assertion result.option_valid = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesJanuary:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesJanuary:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Present content |2026-01-31|
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.amendment_deadline = Present content |2026-02-28|
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesLeap:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesLeap:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Present content |2024-01-31|
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.amendment_deadline = Present content |2024-02-29|
```

```catala
#[test]
declaration scope TestExtremaduraIsdCommonRulesMarch:
  output result scope Isd_extremadura_common_rules.ExtremaduraIsdCommonRules

scope TestExtremaduraIsdCommonRulesMarch:
  definition result.spouse equals false
  definition result.separated equals false
  definition result.certified_registration equals false
  definition result.public_partnership_document equals false
  definition result.traceable_payment equals false
  definition result.private_cash_deposit equals $0.00
  definition result.future_requirement equals false
  definition result.explicit_option equals false
  definition result.granted_extension equals false
  definition result.applied_in_return equals false
  definition result.breach_date equals Present content |2026-03-01|
  definition result.election_in_ordinary_period equals false
  definition result.no_payment_required equals false
  assertion result.amendment_deadline = Present content |2026-04-01|
```
