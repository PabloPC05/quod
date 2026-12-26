> Using Andalucia_sport_veterinary_and_celiac_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AN-11 (texto fijado y ADR 073)

Valores derivados del BOE-A-2021-17915, arts. 22 bis, 22 ter y 22 quater, y del ADR 073.
La metadata usada es la congelada en `docs/wave2_backlog/andalucia.json`, SHA-256
`1b5be52d3ea20e7e7298368621f49dbe06dfd9f47e6d9b4c5aac14e7820b1d1d`.
Los pagos veterinarios de entrada ya son la suma de pagos hechos en el período impositivo y
que caen dentro de ventana; la fecha de devengo no filtra pagos.

```catala
#[test]
declaration scope Oracle_AN11_Sport_Zero:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Oracle_AN11_Sport_Zero:
  definition result.sport_activity_fees equals $0.00
  assertion result.sport_and_physical_activity_deduction = $0.00
```
```catala
#[test]
declaration scope Oracle_AN11_Sport_Negative:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Oracle_AN11_Sport_Negative:
  definition result.sport_activity_fees equals -$1.00
  assertion result.sport_and_physical_activity_deduction = $0.00
```
```catala
#[test]
declaration scope Oracle_AN11_Sport_Cap_Below:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Oracle_AN11_Sport_Cap_Below:
  definition result.sport_activity_fees equals $666.63
  assertion result.sport_and_physical_activity_deduction = $99.99
```
```catala
#[test]
declaration scope Oracle_AN11_Sport_Cap_At:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Oracle_AN11_Sport_Cap_At:
  definition result.sport_activity_fees equals $666.66
  assertion result.sport_and_physical_activity_deduction = $100.00
```
```catala
#[test]
declaration scope Oracle_AN11_Sport_Cap_Above:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Oracle_AN11_Sport_Cap_Above:
  definition result.sport_activity_fees equals $666.67
  assertion result.sport_and_physical_activity_deduction = $100.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Payment_In_Year_Window:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Payment_In_Year_Window:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2027-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $30.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Cap_Below:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Cap_Below:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $333.30
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $99.99
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Cap_At:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Cap_At:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $333.33
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Cap_Above:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Cap_Above:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $333.34
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Adoption_Anniversary_Inclusive:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Adoption_Anniversary_Inclusive:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2025-03-10|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2030-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Ordinary_Anniversary_Inclusive:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Ordinary_Anniversary_Inclusive:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2030-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Pre2025_Ordinary_Excluded:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Pre2025_Ordinary_Excluded:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2024-12-31|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Pre2025_Assistance_Exempt:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Pre2025_Assistance_Exempt:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2024-12-31|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals true
  definition result.accrual_date equals |2030-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Income_Individual_Below:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Income_Individual_Below:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $79,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $30.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Income_Individual_At:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Income_Individual_At:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $30.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Income_Individual_Above:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Income_Individual_Above:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Income_Joint_At:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Income_Joint_At:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $30.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Negative_Payment_Total:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Negative_Payment_Total:
  definition result.veterinary_expenses_paid_in_qualifying_period equals -$10.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Oracle_AN11_Celiac_Zero_Divisor:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Oracle_AN11_Celiac_Zero_Divisor:
  definition result.celiac_family_members_count equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.celiac_disease_family_deduction = $100.00
```
```catala
#[test]
declaration scope Oracle_AN11_Celiac_Third_Share:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Oracle_AN11_Celiac_Third_Share:
  definition result.celiac_family_members_count equals 1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_disease_family_deduction = $33.33
```
```catala
#[test]
declaration scope Oracle_AN11_Celiac_Negative_Count:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Oracle_AN11_Celiac_Negative_Count:
  definition result.celiac_family_members_count equals -2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_disease_family_deduction = $0.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Zero_Eligible_Payments:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Zero_Eligible_Payments:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $0.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Joint_Income_Below:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Joint_Income_Below:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $99,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $30.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Joint_Income_Above:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Joint_Income_Above:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $100,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Acquisition_PreThreshold:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Acquisition_PreThreshold:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2024-12-30|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-30|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Acquisition_Threshold_Plus_One:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Acquisition_Threshold_Plus_One:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-02|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-02|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $30.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Adoption_Anniversary_Day_After:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Adoption_Anniversary_Day_After:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2025-03-10|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2030-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $30.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Ordinary_Anniversary_Day_After:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Ordinary_Anniversary_Day_After:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2030-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $30.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Individual_Income_Zero:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Individual_Income_Zero:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $30.00
```
```catala
#[test]
declaration scope Oracle_AN11_Vet_Joint_Income_Zero:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Oracle_AN11_Vet_Joint_Income_Zero:
  definition result.veterinary_expenses_paid_in_qualifying_period equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $30.00
```
