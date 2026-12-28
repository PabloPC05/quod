> Using Itpajd_notarial_and_corporate_duties

# W7-ITP-02 · Operaciones societarias y documentos notariales

Oracle ciego. ADR 079 y ADR 003 §3.d. Contrato congelado
`bff05667740ab0c695074f0eb94bd14fd996113c7d2415de264d1f528d9c43ba`.

- `sources/itpajd_1_1993/2026/BOE-A-1993-25359.md:76-86`
- `sources/itpajd_1_1993/2026/BOE-A-1993-25359.md:100-102`
- `sources/itpajd_1_1993/2026/BOE-A-1993-25359.md:420-486`
- `sources/itpajd_1_1993/2026/BOE-A-1993-25359.md:490-508`
- `sources/itpajd_1_1993/2026/BOE-A-1993-25359.md:532-544`
- `sources/itpajd_1_1993/2026/BOE-A-1993-25359.md:548-574`
- `sources/itpajd_1_1993/2026/BOE-A-1993-25359.md:826-840`
- `sources/itpajd_1_1993/2026/BOE-A-1993-25359.md:856-856`
- `sources/itpajd_1_1993/2026/BOE-A-1993-25359.md:968-970`
- `sources/aux/2026/BOE-A-1994-7556.md:73-77`
- `sources/aux/2026/BOE-A-1994-7556.md:179-181`
- `sources/aux/2026/BOE-A-2009-20375.md:1298-1312`

## OS por socio

La primera prueba corresponde a una ampliación con cargo exclusivo a la reserva por prima de emisión. La reducción sin restitución se prueba aparte.

```catala
#[test]
declaration scope Test_W7ITP02_IssuePremiumReserve_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_W7ITP02_IssuePremiumReserve_Oracle:
  definition result.corporate_transaction equals OutsideCorporateDuty
  definition result.delivered_assets_value equals $0.00
  definition result.contribution_base equals $0.00
  assertion result.subject_to_corporate_duty = false
  assertion result.corporate_exemption_applies = false
  assertion result.corporate_taxable_base = $0.00
  assertion result.corporate_duty = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP02_Incorporation_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_W7ITP02_Incorporation_Oracle:
  definition result.corporate_transaction equals Incorporation
  definition result.delivered_assets_value equals $0.00
  definition result.contribution_base equals $50,000.00
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = true
  assertion result.corporate_taxable_base = $50,000.00
  assertion result.corporate_duty = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP02_Increase_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_W7ITP02_Increase_Oracle:
  definition result.corporate_transaction equals CapitalIncrease
  definition result.delivered_assets_value equals $0.00
  definition result.contribution_base equals $63,000.00
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = true
  assertion result.corporate_taxable_base = $63,000.00
  assertion result.corporate_duty = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP02_NoRestitution_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_W7ITP02_NoRestitution_Oracle:
  definition result.corporate_transaction equals CapitalReduction
  definition result.delivered_assets_value equals $0.00
  definition result.contribution_base equals $0.00
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = false
  assertion result.corporate_taxable_base = $0.00
  assertion result.corporate_duty = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP02_OneCent_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_W7ITP02_OneCent_Oracle:
  definition result.corporate_transaction equals CapitalReduction
  definition result.delivered_assets_value equals $0.01
  definition result.contribution_base equals $0.00
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = false
  assertion result.corporate_taxable_base = $0.01
  assertion result.corporate_duty = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP02_Reduction_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_W7ITP02_Reduction_Oracle:
  definition result.corporate_transaction equals CapitalReduction
  definition result.delivered_assets_value equals $12,345.50
  definition result.contribution_base equals $0.00
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = false
  assertion result.corporate_taxable_base = $12,345.50
  assertion result.corporate_duty = $123.46
```

```catala
#[test]
declaration scope Test_W7ITP02_Dissolution_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdCorporateDuty

scope Test_W7ITP02_Dissolution_Oracle:
  definition result.corporate_transaction equals Dissolution
  definition result.delivered_assets_value equals $8,765.49
  definition result.contribution_base equals $0.00
  assertion result.subject_to_corporate_duty = true
  assertion result.corporate_exemption_applies = false
  assertion result.corporate_taxable_base = $8,765.49
  assertion result.corporate_duty = $87.65
```

## Papel y primera copia

Se usan tres unidades de papel en cada modalidad, salvo en la ausencia de documento.

```catala
#[test]
declaration scope Test_W7ITP02_NoDocument_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_NoDocument_Oracle:
  definition result.notarial_document equals NoNotarialDocument
  definition result.stamped_units equals 0
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.00
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP02_OriginalInstrumentSheets_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_OriginalInstrumentSheets_Oracle:
  definition result.notarial_document equals OriginalInstrument
  definition result.stamped_units equals 3
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.90
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.90
```

```catala
#[test]
declaration scope Test_W7ITP02_OriginalInstrumentPages_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_OriginalInstrumentPages_Oracle:
  definition result.notarial_document equals OriginalInstrument
  definition result.stamped_units equals 3
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.45
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.45
```

```catala
#[test]
declaration scope Test_W7ITP02_FirstCertifiedCopySheets_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_FirstCertifiedCopySheets_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 3
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.90
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $50.00
  assertion result.notarial_duty = $50.90
```

```catala
#[test]
declaration scope Test_W7ITP02_FirstCertifiedCopyPages_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_FirstCertifiedCopyPages_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 3
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.45
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $50.00
  assertion result.notarial_duty = $50.45
```

```catala
#[test]
declaration scope Test_W7ITP02_LaterCertifiedCopySheets_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_LaterCertifiedCopySheets_Oracle:
  definition result.notarial_document equals LaterCertifiedCopy
  definition result.stamped_units equals 3
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.90
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.90
```

```catala
#[test]
declaration scope Test_W7ITP02_LaterCertifiedCopyPages_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_LaterCertifiedCopyPages_Oracle:
  definition result.notarial_document equals LaterCertifiedCopy
  definition result.stamped_units equals 3
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.45
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.45
```

```catala
#[test]
declaration scope Test_W7ITP02_SimpleCopySheets_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_SimpleCopySheets_Oracle:
  definition result.notarial_document equals SimpleCopy
  definition result.stamped_units equals 3
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.00
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP02_SimpleCopyPages_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_SimpleCopyPages_Oracle:
  definition result.notarial_document equals SimpleCopy
  definition result.stamped_units equals 3
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.00
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP02_NotarialTestimonySheets_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_NotarialTestimonySheets_Oracle:
  definition result.notarial_document equals NotarialTestimony
  definition result.stamped_units equals 3
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.90
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.90
```

```catala
#[test]
declaration scope Test_W7ITP02_NotarialTestimonyPages_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_NotarialTestimonyPages_Oracle:
  definition result.notarial_document equals NotarialTestimony
  definition result.stamped_units equals 3
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.45
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.45
```

## Incompatibilidades y tipos

La reducción sin restitución y la constitución exenta llegan con idéntico indicador de sujeción. Las bases de 28, 30, 32, 58, 60 y 62 producen las dos ternas de cuotas contiguas al timbre. Se comprueba el signo de la diferencia entre cuotas con bases no negativas.

```catala
#[test]
declaration scope Test_W7ITP02_NoValue_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_NoValue_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals false
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_Unregistrable_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_Unregistrable_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals false
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_Tpo_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_Tpo_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals true
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_Inheritance_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_Inheritance_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals true
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_Corporate_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_Corporate_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals true
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = false
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_PageBelow_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_PageBelow_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $28.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $28.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.14
  assertion result.notarial_duty = $0.29
  assertion result.variable_duty - result.fixed_duty = -$0.01
```

```catala
#[test]
declaration scope Test_W7ITP02_PageAt_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_PageAt_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $30.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $30.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.15
  assertion result.notarial_duty = $0.30
  assertion result.variable_duty - result.fixed_duty = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP02_PageAbove_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_PageAbove_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $32.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $32.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.16
  assertion result.notarial_duty = $0.31
  assertion result.variable_duty - result.fixed_duty = $0.01
```

```catala
#[test]
declaration scope Test_W7ITP02_SheetBelow_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_SheetBelow_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $58.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.30
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $58.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.29
  assertion result.notarial_duty = $0.59
  assertion result.variable_duty - result.fixed_duty = -$0.01
```

```catala
#[test]
declaration scope Test_W7ITP02_SheetAt_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_SheetAt_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $60.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.30
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $60.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.30
  assertion result.notarial_duty = $0.60
  assertion result.variable_duty - result.fixed_duty = $0.00
```

```catala
#[test]
declaration scope Test_W7ITP02_SheetAbove_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_SheetAbove_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals true
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $62.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.30
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $62.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.31
  assertion result.notarial_duty = $0.61
  assertion result.variable_duty - result.fixed_duty = $0.01
```

```catala
#[test]
declaration scope Test_W7ITP02_SmallValue14_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_SmallValue14_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.14
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.14
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_SmallValue15_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_SmallValue15_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.15
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.15
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_SmallValue16_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_SmallValue16_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.16
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.16
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_SmallValue29_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_SmallValue29_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.29
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.29
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_SmallValue30_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_SmallValue30_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.30
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.30
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_SmallValue31_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_SmallValue31_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.31
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.31
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_RegionalZero_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_RegionalZero_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content 0.0
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.0
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_RegionalRate49_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_RegionalRate49_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content 0.0049
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.0049
  assertion result.variable_duty = $49.00
  assertion result.notarial_duty = $49.15
```

```catala
#[test]
declaration scope Test_W7ITP02_RegionalRate50_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_RegionalRate50_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content 0.005
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $50.00
  assertion result.notarial_duty = $50.15
```

```catala
#[test]
declaration scope Test_W7ITP02_RegionalRate51_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_RegionalRate51_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content 0.0051
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.0051
  assertion result.variable_duty = $51.00
  assertion result.notarial_duty = $51.15
```

```catala
#[test]
declaration scope Test_W7ITP02_RegionalRate99_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_RegionalRate99_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content 0.0099
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.0099
  assertion result.variable_duty = $99.00
  assertion result.notarial_duty = $99.15
```

```catala
#[test]
declaration scope Test_W7ITP02_RegionalRate100_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_RegionalRate100_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content 0.01
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.01
  assertion result.variable_duty = $100.00
  assertion result.notarial_duty = $100.15
```

```catala
#[test]
declaration scope Test_W7ITP02_RegionalRate101_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_RegionalRate101_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Present content 0.0101
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.0101
  assertion result.variable_duty = $101.00
  assertion result.notarial_duty = $101.15
```

```catala
#[test]
declaration scope Test_W7ITP02_HigherFloor_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_HigherFloor_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Present content $12,000.00
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $12,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $60.00
  assertion result.notarial_duty = $60.15
```

```catala
#[test]
declaration scope Test_W7ITP02_LowerFloor_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_LowerFloor_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Present content $9,000.00
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $50.00
  assertion result.notarial_duty = $50.15
```

## Cuota proporcional en la frontera de medio céntimo

Al 0,50 % se alcanza medio céntimo con una base de un euro.

```catala
#[test]
declaration scope Test_W7ITP02_GradualHalfCentBelow_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_GradualHalfCentBelow_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $0.99
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $0.99
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_GradualHalfCentAt_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_GradualHalfCentAt_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $1.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $1.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.01
  assertion result.notarial_duty = $0.16
```

```catala
#[test]
declaration scope Test_W7ITP02_GradualHalfCentAbove_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_GradualHalfCentAbove_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $1.01
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $1.01
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.01
  assertion result.notarial_duty = $0.16
```

## Garantía y vivienda protegida

El préstamo de 100.000 con intereses anuales de 2.000 permite distinguir la garantía supletoria de las expresas de dos, tres y cuatro anualidades. En la exención parcial quedan 130.000 − 118.000 = 12.000 gravados.

```catala
#[test]
declaration scope Test_W7ITP02_ThreeAnnualAmounts_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_ThreeAnnualAmounts_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $100,000.00
  definition result.annual_interest_amount equals $2,000.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $106,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $530.00
  assertion result.notarial_duty = $530.15
```

```catala
#[test]
declaration scope Test_W7ITP02_Secured2_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_Secured2_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content $104,000.00
  definition result.loan_principal equals $100,000.00
  definition result.annual_interest_amount equals $2,000.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $104,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $520.00
  assertion result.notarial_duty = $520.15
```

```catala
#[test]
declaration scope Test_W7ITP02_Secured3_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_Secured3_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content $106,000.00
  definition result.loan_principal equals $100,000.00
  definition result.annual_interest_amount equals $2,000.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $106,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $530.00
  assertion result.notarial_duty = $530.15
```

```catala
#[test]
declaration scope Test_W7ITP02_Secured4_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_Secured4_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content $108,000.00
  definition result.loan_principal equals $100,000.00
  definition result.annual_interest_amount equals $2,000.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $108,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $540.00
  assertion result.notarial_duty = $540.15
```

```catala
#[test]
declaration scope Test_W7ITP02_QualifiedFirstSale_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_QualifiedFirstSale_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Present content $12,000.00
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals true
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $12,000.00
  assertion result.variable_taxable_base = $12,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_OrdinaryFirstSale_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_OrdinaryFirstSale_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals true
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $50.00
  assertion result.notarial_duty = $50.15
```

```catala
#[test]
declaration scope Test_W7ITP02_LaterProtectedSale_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_LaterProtectedSale_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $50.00
  assertion result.notarial_duty = $50.15
```

```catala
#[test]
declaration scope Test_W7ITP02_LoanAtPrice_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_LoanAtPrice_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content $130,000.00
  definition result.loan_principal equals $100,000.00
  definition result.annual_interest_amount equals $2,000.00
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000.00
  definition result.maximum_housing_price equals $100,000.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $130,000.00
  assertion result.variable_taxable_base = $130,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_LoanBelowPrice_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_LoanBelowPrice_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content $130,000.00
  definition result.loan_principal equals $99,999.99
  definition result.annual_interest_amount equals $2,000.00
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000.00
  definition result.maximum_housing_price equals $100,000.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $130,000.00
  assertion result.variable_taxable_base = $130,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_LoanAbovePrice_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_LoanAbovePrice_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content $130,000.00
  definition result.loan_principal equals $110,000.00
  definition result.annual_interest_amount equals $2,000.00
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000.00
  definition result.maximum_housing_price equals $100,000.00
  definition result.certified_exempt_secured_amount equals Present content $118,000.00
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $118,000.00
  assertion result.variable_taxable_base = $130,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $60.00
  assertion result.notarial_duty = $60.15
```

```catala
#[test]
declaration scope Test_W7ITP02_PriceAboveLimit_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_PriceAboveLimit_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content $130,000.00
  definition result.loan_principal equals $100,000.00
  definition result.annual_interest_amount equals $2,000.00
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000.00
  definition result.maximum_housing_price equals $99,999.99
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $130,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $650.00
  assertion result.notarial_duty = $650.15
```

```catala
#[test]
declaration scope Test_W7ITP02_MixedPurpose_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_MixedPurpose_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content $130,000.00
  definition result.loan_principal equals $100,000.00
  definition result.annual_interest_amount equals $2,000.00
  definition result.protected_housing_qualified equals true
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $100,000.00
  definition result.maximum_housing_price equals $100,000.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $130,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $650.00
  assertion result.notarial_duty = $650.15
```

```catala
#[test]
declaration scope Test_W7ITP02_WithoutQualification_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_WithoutQualification_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $100,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals true
  definition result.secured_amount equals Present content $130,000.00
  definition result.loan_principal equals $100,000.00
  definition result.annual_interest_amount equals $2,000.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals true
  definition result.housing_price equals $100,000.00
  definition result.maximum_housing_price equals $100,000.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $130,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $650.00
  assertion result.notarial_duty = $650.15
```

## Cancelación y novación

Interés, plazo y ambos se califican en el mismo indicador del contrato. Las modificaciones adicionales se valoran por separado.

```catala
#[test]
declaration scope Test_W7ITP02_Cancellation_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_Cancellation_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals false
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals true
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = false
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $10,000.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_NovationInterest_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_NovationInterest_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals true
  definition result.interest_or_term_only equals true
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $10,000.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_NovationTerm_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_NovationTerm_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $12,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals true
  definition result.interest_or_term_only equals true
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $12,000.00
  assertion result.variable_taxable_base = $12,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_NovationInterestAndTerm_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_NovationInterestAndTerm_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $20,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals true
  definition result.interest_or_term_only equals true
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = true
  assertion result.exempt_variable_base = $20,000.00
  assertion result.variable_taxable_base = $20,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $0.00
  assertion result.notarial_duty = $0.15
```

```catala
#[test]
declaration scope Test_W7ITP02_OtherChange_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_OtherChange_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals true
  definition result.interest_or_term_only equals false
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $50.00
  assertion result.notarial_duty = $50.15
```

```catala
#[test]
declaration scope Test_W7ITP02_OtherLender_Oracle:
  output result scope Itpajd_notarial_and_corporate_duties.ItpajdNotarialDuty

scope Test_W7ITP02_OtherLender_Oracle:
  definition result.notarial_document equals FirstCertifiedCopy
  definition result.stamped_units equals 1
  definition result.uses_double_sheets equals false
  definition result.valuable_object equals true
  definition result.registrable_act equals true
  definition result.subject_to_tpo equals false
  definition result.subject_to_inheritance_and_gift_tax equals false
  definition result.subject_to_corporate_duty equals false
  definition result.declared_value equals $10,000.00
  definition result.real_estate_value_floor equals Absent
  definition result.mortgage_loan equals true
  definition result.mortgage_loan_creation equals false
  definition result.secured_amount equals Absent
  definition result.loan_principal equals $0.00
  definition result.annual_interest_amount equals $0.00
  definition result.protected_housing_qualified equals false
  definition result.first_housing_transfer equals false
  definition result.loan_exclusively_for_protected_home equals false
  definition result.housing_price equals $0.00
  definition result.maximum_housing_price equals $0.00
  definition result.certified_exempt_secured_amount equals Absent
  definition result.mortgage_cancellation equals false
  definition result.agreed_novation_with_eligible_lender equals false
  definition result.interest_or_term_only equals true
  definition result.regional_rate equals Absent
  assertion result.lender_is_taxpayer = true
  assertion result.fixed_duty = $0.15
  assertion result.subject_to_variable_duty = true
  assertion result.variable_duty_exempt = false
  assertion result.exempt_variable_base = $0.00
  assertion result.variable_taxable_base = $10,000.00
  assertion result.applicable_rate = 0.005
  assertion result.variable_duty = $50.00
  assertion result.notarial_duty = $50.15
```
