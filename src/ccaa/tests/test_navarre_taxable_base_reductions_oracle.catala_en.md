> Using Navarre_taxable_base_reductions

# Tests (Oracle) — W2-NA-25 Reducciones de la base liquidable general

Valores esperados calculados desde los arts. 55, 56 y 57 del texto fijado de Navarra y la interfaz congelada por el Planner. Los casos de previsión social usan ingresos netos suficientes para que el límite porcentual no reduzca el tope aplicable. Fuente: `sources/ccaa/2026/navarra/BON-n-2008-90013.md`.


```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_Dependency_Zero:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_Dependency_Zero:
  # Art. 55.1.4.º: prima de dependencia individual, límite anual de 1.500 euros.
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
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_Dependency_Below1500:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_Dependency_Below1500:
  # Art. 55.1.4.º: prima de dependencia individual, límite anual de 1.500 euros.
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $1,499.99
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $1,499.99
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_Dependency_At1500:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_Dependency_At1500:
  # Art. 55.1.4.º: prima de dependencia individual, límite anual de 1.500 euros.
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $1,500.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_Dependency_Above1500:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_Dependency_Above1500:
  # Art. 55.1.4.º: prima de dependencia individual, límite anual de 1.500 euros.
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $1,500.01
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_EmployerDependency_Zero:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_EmployerDependency_Zero:
  # Art. 55.1.4.º y 7.º.b): límite propio e independiente de primas colectivas de dependencia.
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
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_EmployerDependency_Below5000:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_EmployerDependency_Below5000:
  # Art. 55.1.4.º y 7.º.b): límite propio e independiente de primas colectivas de dependencia.
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $4,999.99
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $4,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_EmployerDependency_At5000:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_EmployerDependency_At5000:
  # Art. 55.1.4.º y 7.º.b): límite propio e independiente de primas colectivas de dependencia.
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $5,000.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_EmployerDependency_Above5000:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_EmployerDependency_Above5000:
  # Art. 55.1.4.º y 7.º.b): límite propio e independiente de primas colectivas de dependencia.
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $5,000.01
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_Spouse_Zero:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_Spouse_Zero:
  # Art. 55.1.9.º: cónyuge con rentas netas inferiores a 8.500 euros; máximo 1.000 euros.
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
  definition result.spouse_net_income equals $8,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_Spouse_Below1000:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_Spouse_Below1000:
  # Art. 55.1.9.º: cónyuge con rentas netas inferiores a 8.500 euros; máximo 1.000 euros.
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $999.99
  definition result.spouse_net_income equals $8,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $999.99
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_Spouse_At1000:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_Spouse_At1000:
  # Art. 55.1.9.º: cónyuge con rentas netas inferiores a 8.500 euros; máximo 1.000 euros.
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $1,000.00
  definition result.spouse_net_income equals $8,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_Spouse_Above1000:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_Spouse_Above1000:
  # Art. 55.1.9.º: cónyuge con rentas netas inferiores a 8.500 euros; máximo 1.000 euros.
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $1,000.01
  definition result.spouse_net_income equals $8,000.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_UpliftCap_Zero:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_UpliftCap_Zero:
  # Art. 55.1.7.º.a).b’): las reducciones por aportación empresarial y del trabajador se limitan a 1.500 + 8.500 euros.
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
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $0.00
  assertion result.alimony_reduction = $0.00
  assertion result.reductions_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_UpliftCap_Below8500:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_UpliftCap_Below8500:
  # Art. 55.1.7.º.a).b’): las reducciones por aportación empresarial y del trabajador se limitan a 1.500 + 8.500 euros.
  definition result.pension_plan_contributions equals $8,499.99
  definition result.employer_contributions equals $8,499.99
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $10,000.00
  assertion result.alimony_reduction = $0.00
  assertion result.reductions_amount = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_UpliftCap_At8500:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_UpliftCap_At8500:
  # Art. 55.1.7.º.a).b’): las reducciones por aportación empresarial y del trabajador se limitan a 1.500 + 8.500 euros.
  definition result.pension_plan_contributions equals $8,500.00
  definition result.employer_contributions equals $8,500.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $10,000.00
  assertion result.alimony_reduction = $0.00
  assertion result.reductions_amount = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_UpliftCap_Above8500:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_UpliftCap_Above8500:
  # Art. 55.1.7.º.a).b’): las reducciones por aportación empresarial y del trabajador se limitan a 1.500 + 8.500 euros.
  definition result.pension_plan_contributions equals $8,500.01
  definition result.employer_contributions equals $8,500.01
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $10,000.00
  assertion result.alimony_reduction = $0.00
  assertion result.reductions_amount = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_Sectoral_Zero:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_Sectoral_Zero:
  # Art. 55.1.7.º.a).b’).2.º: aportaciones sectoriales y asimiladas computan dentro del máximo conjunto de 8.500 euros.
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
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_Sectoral_Below4250:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_Sectoral_Below4250:
  # Art. 55.1.7.º.a).b’).2.º: aportaciones sectoriales y asimiladas computan dentro del máximo conjunto de 8.500 euros.
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $4,249.99
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $4,249.99
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_Sectoral_At4250:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_Sectoral_At4250:
  # Art. 55.1.7.º.a).b’).2.º: aportaciones sectoriales y asimiladas computan dentro del máximo conjunto de 8.500 euros.
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $4,250.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $4,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_Sectoral_Above4250:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_Sectoral_Above4250:
  # Art. 55.1.7.º.a).b’).2.º: aportaciones sectoriales y asimiladas computan dentro del máximo conjunto de 8.500 euros.
  definition result.pension_plan_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $4,250.01
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $4,250.01
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_NegativeAndAlimony:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_NegativeAndAlimony:
  # Edge class negative_money; art. 55.2 suma pensiones compensatorias y anualidades no fijadas a favor de hijos.
  definition result.pension_plan_contributions equals -$1.00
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
  assertion result.alimony_reduction = $2,500.00
  assertion result.reductions_amount = $2,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_TaxableBases_ZeroBase:
  output result scope Navarre_taxable_base_reductions.NavarreTaxableBases
scope Test_Oracle_Navarre_W2NA25_TaxableBases_ZeroBase:
  # Arts. 56 y 57: compensación limitada a bases generales positivas posteriores y traslado íntegro de la base especial del ahorro.
  definition result.pension_plan_contributions equals -$1.00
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
  definition result.general_tax_base equals $0.00
  definition result.prior_years_negative_taxable_base equals $0.00
  definition result.savings_tax_base equals $123.45
  assertion result.general_taxable_base = -$2,500.00
  assertion result.savings_taxable_base = $123.45
  assertion result.pending_negative_taxable_base = $2,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_TaxableBases_NegativeBase:
  output result scope Navarre_taxable_base_reductions.NavarreTaxableBases
scope Test_Oracle_Navarre_W2NA25_TaxableBases_NegativeBase:
  # Arts. 56 y 57: compensación limitada a bases generales positivas posteriores y traslado íntegro de la base especial del ahorro.
  definition result.pension_plan_contributions equals -$1.00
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
  definition result.general_tax_base equals -$100.00
  definition result.prior_years_negative_taxable_base equals $0.00
  definition result.savings_tax_base equals $123.45
  assertion result.general_taxable_base = -$2,600.00
  assertion result.savings_taxable_base = $123.45
  assertion result.pending_negative_taxable_base = $2,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_TaxableBases_PositiveAndPriorLoss:
  output result scope Navarre_taxable_base_reductions.NavarreTaxableBases
scope Test_Oracle_Navarre_W2NA25_TaxableBases_PositiveAndPriorLoss:
  # Arts. 56 y 57: compensación limitada a bases generales positivas posteriores y traslado íntegro de la base especial del ahorro.
  definition result.pension_plan_contributions equals -$1.00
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
  definition result.general_tax_base equals $1,000.00
  definition result.prior_years_negative_taxable_base equals -$400.00
  definition result.savings_tax_base equals $123.45
  assertion result.general_taxable_base = -$1,500.00
  assertion result.savings_taxable_base = $123.45
  assertion result.pending_negative_taxable_base = $1,900.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_TaxableBases_SavingsPassThrough:
  output result scope Navarre_taxable_base_reductions.NavarreTaxableBases
scope Test_Oracle_Navarre_W2NA25_TaxableBases_SavingsPassThrough:
  # Arts. 56 y 57: compensación limitada a bases generales positivas posteriores y traslado íntegro de la base especial del ahorro.
  definition result.pension_plan_contributions equals -$1.00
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
  definition result.general_tax_base equals $1,000.00
  definition result.prior_years_negative_taxable_base equals $0.00
  definition result.savings_tax_base equals $123.45
  assertion result.general_taxable_base = -$1,500.00
  assertion result.savings_taxable_base = $123.45
  assertion result.pending_negative_taxable_base = $1,500.00
```


```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_CompanyIncome_Zero:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_CompanyIncome_Zero:
  # Art. 55.1.7.º.a).b’).1.º: solo por encima de 60.000 euros se aplica coeficiente 1; con 1.000 euros empresariales, el máximo ordinario del trabajador es 1.375 euros.
  definition result.pension_plan_contributions equals $1,300.00
  definition result.employer_contributions equals $1,000.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $0.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $2,300.00
  assertion result.alimony_reduction = $0.00
  assertion result.reductions_amount = $2,300.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_CompanyIncome_Below60000:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_CompanyIncome_Below60000:
  # Art. 55.1.7.º.a).b’).1.º: solo por encima de 60.000 euros se aplica coeficiente 1; con 1.000 euros empresariales, el máximo ordinario del trabajador es 1.375 euros.
  definition result.pension_plan_contributions equals $1,300.00
  definition result.employer_contributions equals $1,000.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $59,999.99
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $2,300.00
  assertion result.alimony_reduction = $0.00
  assertion result.reductions_amount = $2,300.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_CompanyIncome_At60000:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_CompanyIncome_At60000:
  # Art. 55.1.7.º.a).b’).1.º: solo por encima de 60.000 euros se aplica coeficiente 1; con 1.000 euros empresariales, el máximo ordinario del trabajador es 1.375 euros.
  definition result.pension_plan_contributions equals $1,300.00
  definition result.employer_contributions equals $1,000.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $60,000.00
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $2,300.00
  assertion result.alimony_reduction = $0.00
  assertion result.reductions_amount = $2,300.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA25_CompanyIncome_Above60000:
  output result scope Navarre_taxable_base_reductions.NavarreTaxBaseReductions
scope Test_Oracle_Navarre_W2NA25_CompanyIncome_Above60000:
  # Art. 55.1.7.º.a).b’).1.º: por encima de 60.000 euros se aplica coeficiente 1. El incremento empareja 1.000 euros empresariales con hasta 1.000 euros del trabajador; la aportación personal de 1.300 euros y la empresarial de 1.000 euros suman 2.300 euros computables, dentro del límite conjunto de 3.500 euros.
  definition result.pension_plan_contributions equals $1,300.00
  definition result.employer_contributions equals $1,000.00
  definition result.mutualidad_contributions equals $0.00
  definition result.severe_dependency_insurance_premiums equals $0.00
  definition result.employer_collective_dependency_premiums equals $0.00
  definition result.net_employment_and_business_income equals $100,000.00
  definition result.participant_completed_age equals 40
  definition result.company_employment_income equals $60,000.01
  definition result.sectoral_plan_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_net_income equals $0.00
  definition result.spousal_compensation_payments equals $0.00
  definition result.alimony_annuities_not_for_children equals $0.00
  assertion result.total_prevision_social_reduction = $2,300.00
  assertion result.alimony_reduction = $0.00
  assertion result.reductions_amount = $2,300.00
```
