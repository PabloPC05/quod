> Using Navarre_taxable_base_reductions

# Tests de frontera de W2-NA-25

```catala
#[test]
declaration scope Test_W2NA25_Coder_Base_Reductions:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Base_Reductions:
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $1,500.01
  definition result.employer_collective_dependency_premiums equals $5,000.01
  definition result.net_employment_and_business_income equals $60,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $60,000.00
  definition result.sectoral_plan_contributions equals $4,250.00
  definition result.spouse_contributions equals $1,000.00
  definition result.spouse_net_income equals $8,499.99
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $11,750.00
  assertion result.total_prevision_social_reduction > $11,749.99
  assertion result.total_prevision_social_reduction < $11,750.01
  assertion result.alimony_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Negative_Money:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Negative_Money:
  definition result.pension_plan_contributions equals -$1.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals -$1.00
  definition result.employer_collective_dependency_premiums equals -$1.00
  definition result.net_employment_and_business_income equals -$1.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals -$1.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals -$1.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals -$1.00
  definition result.alimony_annuities_not_for_children equals -$1.00
  assertion result.total_prevision_social_reduction > -$0.01
  assertion result.alimony_reduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Dependency_1500_Under:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Dependency_1500_Under:
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $1499.99
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $1499.99
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Dependency_1500_At:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Dependency_1500_At:
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $1500.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $1500.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Dependency_1500_Over:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Dependency_1500_Over:
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $1500.01
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $1500.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Employer_5000_Under:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Employer_5000_Under:
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $4999.99
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $4999.99
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Employer_5000_At:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Employer_5000_At:
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $5000.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $5000.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Employer_5000_Over:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Employer_5000_Over:
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $5000.01
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $5000.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Spouse_1000_Under:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Spouse_1000_Under:
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $999.99
  definition result.spouse_net_income equals $8,499.99
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $999.99
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Spouse_1000_At:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Spouse_1000_At:
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $1000.00
  definition result.spouse_net_income equals $8,499.99
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $1000.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Spouse_1000_Over:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Spouse_1000_Over:
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $1000.01
  definition result.spouse_net_income equals $8,499.99
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $1000.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Sectoral_4250_Under:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Sectoral_4250_Under:
  definition result.pension_plan_contributions equals $20,000.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $4249.99
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $5749.99
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Sectoral_4250_At:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Sectoral_4250_At:
  definition result.pension_plan_contributions equals $20,000.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $4250.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $5750.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Sectoral_4250_Over:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Sectoral_4250_Over:
  definition result.pension_plan_contributions equals $20,000.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $4250.01
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $5750.01
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Increment_8500_Under:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Increment_8500_Under:
  definition result.pension_plan_contributions equals $10,000.00
  definition result.employer_contributions equals $4249.99
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $60,000.01
  definition result.sectoral_plan_contributions equals $0.01
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $9999.99
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Increment_8500_At:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Increment_8500_At:
  definition result.pension_plan_contributions equals $10,000.00
  definition result.employer_contributions equals $4250.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $60,000.01
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $10000.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Increment_8500_Over:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Increment_8500_Over:
  definition result.pension_plan_contributions equals $10,000.00
  definition result.employer_contributions equals $4250.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $60,000.01
  definition result.sectoral_plan_contributions equals $0.01
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $10000.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Company_60000_Under:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Company_60000_Under:
  definition result.pension_plan_contributions equals $10,000.00
  definition result.employer_contributions equals $500.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $59999.99
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $3250.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Company_60000_At:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Company_60000_At:
  definition result.pension_plan_contributions equals $10,000.00
  definition result.employer_contributions equals $500.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $60000.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $3250.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Company_60000_Over:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Company_60000_Over:
  definition result.pension_plan_contributions equals $10,000.00
  definition result.employer_contributions equals $500.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $60000.01
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $2500.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Age_50_Under:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Age_50_Under:
  definition result.pension_plan_contributions equals $10,000.00
  definition result.employer_contributions equals $10,000.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $10,000.00
  definition result.participant_completed_age equals 49
  definition result.company_employment_income equals $60,000.01
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Age_50_At:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Age_50_At:
  definition result.pension_plan_contributions equals $10,000.00
  definition result.employer_contributions equals $10,000.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $10,000.00
  definition result.participant_completed_age equals 50
  definition result.company_employment_income equals $60,000.01
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_Age_50_Over:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions

scope Test_W2NA25_Coder_Age_50_Over:
  definition result.pension_plan_contributions equals $10,000.00
  definition result.employer_contributions equals $10,000.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $10,000.00
  definition result.participant_completed_age equals 51
  definition result.company_employment_income equals $60,000.01
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $9,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $5,000.00
```

# Regresión precedencia `of` (art. 56 LF Navarra): el suelo 0 de `pending_negative_taxable_base`
# debe aplicar al total (|base negativa previa| - base general + reducciones), no solo al primer
# término. Con el agrupamiento anterior, `Decimal.max of 0.0, A - B + C` se leía como
# `(Decimal.max of 0.0, A) - B + C` y el pendiente podía ser negativo cuando la base negativa
# previa quedaba absorbida íntegramente por la base positiva del ejercicio.

```catala
#[test]
declaration scope Test_W2NA25_Coder_PendingNegative_FullyAbsorbed:
  output result scope Navarre_taxable_base_reductions.NavarreTaxableBases
scope Test_W2NA25_Coder_PendingNegative_FullyAbsorbed:
  # Art. 56: la base negativa previa (5.000) se compensa con la base positiva del ejercicio
  # (10.000 - 2.500 reducciones = 7.500). Queda absorbida íntegramente: pendiente = 0.
  # Con el agrupamiento anterior: max(0, 5000) - 10000 + 2500 = -2500 (negativo, incorrecto).
  definition result.general_tax_base equals $10,000.00
  definition result.prior_years_negative_taxable_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $2,000.00
  definition result.alimony_annuities_not_for_children equals $500.00
  assertion result.pending_negative_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_PendingNegative_Boundary:
  output result scope Navarre_taxable_base_reductions.NavarreTaxableBases
scope Test_W2NA25_Coder_PendingNegative_Boundary:
  # Frontera exacta: |−7.500| − 10.000 + 2.500 = 0. Ambos agrupamientos dan 0 aquí.
  definition result.general_tax_base equals $10,000.00
  definition result.prior_years_negative_taxable_base equals -$7,500.00
  definition result.savings_tax_base equals $0.00
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $2,000.00
  definition result.alimony_annuities_not_for_children equals $500.00
  assertion result.pending_negative_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_PendingNegative_AboveBoundary:
  output result scope Navarre_taxable_base_reductions.NavarreTaxableBases
scope Test_W2NA25_Coder_PendingNegative_AboveBoundary:
  # Justo por encima de la frontera: |−7.500,01| − 10.000 + 2.500 = 0,01.
  definition result.general_tax_base equals $10,000.00
  definition result.prior_years_negative_taxable_base equals -$7,500.01
  definition result.savings_tax_base equals $0.00
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $2,000.00
  definition result.alimony_annuities_not_for_children equals $500.00
  assertion result.pending_negative_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W2NA25_Coder_SevereDependency_InsideJointLimit:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_W2NA25_Coder_SevereDependency_InsideJointLimit:
  # Art. 55.1.7.º.a).b’): 1.500 euros como límite conjunto de las reducciones de los puntos
  # anteriores, incluidas las primas del ordinal 4.º. Las del 7.º.b) y el 9.º van aparte:
  # 1.500 + 5.000 + 1.000 = 7.500.
  definition result.pension_plan_contributions equals $1,500.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $1,500.00
  definition result.employer_collective_dependency_premiums equals $5,000.00
  definition result.net_employment_and_business_income equals $50,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $1,000.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $7,500.00
```
