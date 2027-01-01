> Using State_deductions_2025

# Tests de frontera — `State_deductions_2025` (W1-16, arts. 67, 68, 69 y 70, DT 18.ª LIRPF)

Cubre los siete *scopes* del módulo y cada umbral que fija el texto legal, en los cuatro puntos `0`, `u - 0.01`, `u` y `u + 0.01`:

| Umbral | Importe | Precepto |
| :--- | :--- | :--- |
| Base máxima de la deducción por inversión en empresas de nueva o reciente creación | `$100,000.00` | Art. 68.1.1.º, párrafo segundo |
| Base máxima de la deducción por cuotas de afiliación y aportaciones a partidos políticos | `$600.00` | Art. 68.3.c), párrafo final |
| Límite del 10 por ciento de la base liquidable | 10 % de la base liquidable | Art. 69.1 |
| Base máxima anual de la deducción por inversión en vivienda habitual | `$9,040.00` | DT 18.ª.2, por remisión al art. 68.1 de 2012 |
| Suelo no negativo de la cuota líquida estatal | `$0.00` | Art. 67.2 |
| Incremento del patrimonio igual a la inversión realizada | Cuantía de la inversión | Art. 70.1 |
| Importe reinvertido superior al obtenido en la transmisión exenta | Importe obtenido en la transmisión | Art. 68.1.4.º |
| Bases máximas de mejora energética | `$5,000.00`, `$7,500.00`, `$5,000.00` por ejercicio y `$15,000.00` acumulados | DA 50.ª.1, 2 y 3 |
| Bases máximas de adquisición de vehículo y punto de recarga | `$20,000.00` y `$4,000.00` | DA 58.ª.1 y 3 |

La base máxima de $9,040.00 de la DT 18.ª.2 se recibe como entrada histórica, que debe obtenerse de la redacción del artículo 68.1 vigente a 31-12-2012; los tests prueban sus cuatro fronteras como valor de `maximum_annual_deduction_base`. La escala de la Ley 49/2002 no está fijada en `sources/`, por lo que su letra a) entra mediante su base y tipo efectivo, sin inventar sus tramos.

## 1. `StartupInvestmentDeduction` (art. 68.1.1.º y art. 70)

```catala
#[test]
declaration scope Test_Startup_Deduction_Half_Of_Amounts_Paid_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025

#[test]
declaration scope Test_Startup_Deduction_Excludes_Amounts_With_Regional_Deduction_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025

#[test]
declaration scope Test_Startup_Deduction_Base_Boundary_Zero_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025

#[test]
declaration scope Test_Startup_Deduction_Base_Boundary_Below_Maximum_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025

#[test]
declaration scope Test_Startup_Deduction_Base_Boundary_At_Maximum_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025

#[test]
declaration scope Test_Startup_Deduction_Base_Boundary_Above_Maximum_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025

#[test]
declaration scope Test_Startup_Deduction_Patrimony_Increase_Boundary_Zero_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025

#[test]
declaration scope Test_Startup_Deduction_Patrimony_Increase_Boundary_Below_Investment_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025

#[test]
declaration scope Test_Startup_Deduction_Patrimony_Increase_Boundary_At_Investment_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025

#[test]
declaration scope Test_Startup_Deduction_Patrimony_Increase_Boundary_Above_Investment_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025

#[test]
declaration scope Test_Startup_Deduction_Denied_Without_Entity_Requirements_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025
```

```catala
scope Test_Startup_Deduction_Half_Of_Amounts_Paid_2025:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $50,000.00
  assertion unit.startup_investment_deduction_base = $10,000.00
  assertion unit.startup_investment_deduction = $5,000.00

scope Test_Startup_Deduction_Excludes_Amounts_With_Regional_Deduction_2025:
  definition unit.subscription_amounts_paid equals $20,000.00
  definition unit.amounts_with_regional_deduction equals $5,000.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $100,000.00
  assertion unit.startup_investment_deduction_base = $15,000.00
  assertion unit.startup_investment_deduction = $7,500.00

scope Test_Startup_Deduction_Base_Boundary_Zero_2025:
  definition unit.subscription_amounts_paid equals $0.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $0.00
  assertion unit.startup_investment_deduction_base = $0.00
  assertion unit.startup_investment_deduction = $0.00

scope Test_Startup_Deduction_Base_Boundary_Below_Maximum_2025:
  definition unit.subscription_amounts_paid equals $99,999.99
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $200,000.00
  assertion unit.startup_investment_deduction_base = $99,999.99
  assertion unit.startup_investment_deduction = $50,000.00

scope Test_Startup_Deduction_Base_Boundary_At_Maximum_2025:
  definition unit.subscription_amounts_paid equals $100,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $200,000.00
  assertion unit.startup_investment_deduction_base = $100,000.00
  assertion unit.startup_investment_deduction = $50,000.00

scope Test_Startup_Deduction_Base_Boundary_Above_Maximum_2025:
  definition unit.subscription_amounts_paid equals $100,000.01
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $200,000.00
  assertion unit.startup_investment_deduction_base = $100,000.00
  assertion unit.startup_investment_deduction = $50,000.00

scope Test_Startup_Deduction_Patrimony_Increase_Boundary_Zero_2025:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $100,000.00
  definition unit.patrimony_at_period_end equals $100,000.00
  assertion unit.startup_investment_deduction = $0.00

scope Test_Startup_Deduction_Patrimony_Increase_Boundary_Below_Investment_2025:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $100,000.00
  definition unit.patrimony_at_period_end equals $109,999.99
  assertion unit.startup_investment_deduction = $0.00

scope Test_Startup_Deduction_Patrimony_Increase_Boundary_At_Investment_2025:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $100,000.00
  definition unit.patrimony_at_period_end equals $110,000.00
  assertion unit.startup_investment_deduction = $5,000.00

scope Test_Startup_Deduction_Patrimony_Increase_Boundary_Above_Investment_2025:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $100,000.00
  definition unit.patrimony_at_period_end equals $110,000.01
  assertion unit.startup_investment_deduction = $5,000.00

scope Test_Startup_Deduction_Denied_Without_Entity_Requirements_2025:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals true
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $50,000.00
  assertion unit.startup_investment_deduction_base = $10,000.00
  assertion unit.startup_investment_deduction = $0.00
```

## 2. `DonationsDeduction` (art. 68.3 y art. 69.1)

```catala
#[test]
declaration scope Test_Donations_Ten_Percent_Of_Donations_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

#[test]
declaration scope Test_Donations_Party_Contribution_Base_Boundary_Zero_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

#[test]
declaration scope Test_Donations_Party_Contribution_Base_Boundary_Below_Maximum_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

#[test]
declaration scope Test_Donations_Party_Contribution_Base_Boundary_At_Maximum_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

#[test]
declaration scope Test_Donations_Party_Contribution_Base_Boundary_Above_Maximum_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

#[test]
declaration scope Test_Donations_Limit_Boundary_Zero_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

#[test]
declaration scope Test_Donations_Limit_Boundary_Below_Ten_Percent_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

#[test]
declaration scope Test_Donations_Limit_Boundary_At_Ten_Percent_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

#[test]
declaration scope Test_Donations_Limit_Boundary_Above_Ten_Percent_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

#[test]
declaration scope Test_Donations_Limit_Binds_Proportionally_Across_Letters_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

#[test]
declaration scope Test_Donations_Ley_49_2002_Base_Counts_Toward_The_Limit_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

#[test]
declaration scope Test_Donations_Ley_49_2002_Letter_Uses_Base_And_Effective_Rate_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

#[test]
declaration scope Test_Donations_Single_Rounding_On_Cents_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025
```

```catala
scope Test_Donations_Ten_Percent_Of_Donations_2025:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $1,000.00
  definition unit.political_party_dues_and_contributions equals $0.00
  definition unit.general_taxable_base equals $10,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $1,000.00
  assertion unit.donations_deduction = $100.00

scope Test_Donations_Party_Contribution_Base_Boundary_Zero_2025:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $0.00
  definition unit.political_party_dues_and_contributions equals $0.00
  definition unit.general_taxable_base equals $100,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $0.00
  assertion unit.donations_deduction = $0.00

scope Test_Donations_Party_Contribution_Base_Boundary_Below_Maximum_2025:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $0.00
  definition unit.political_party_dues_and_contributions equals $599.99
  definition unit.general_taxable_base equals $100,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $599.99
  assertion unit.donations_deduction = $120.00

scope Test_Donations_Party_Contribution_Base_Boundary_At_Maximum_2025:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $0.00
  definition unit.political_party_dues_and_contributions equals $600.00
  definition unit.general_taxable_base equals $100,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $600.00
  assertion unit.donations_deduction = $120.00

scope Test_Donations_Party_Contribution_Base_Boundary_Above_Maximum_2025:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $0.00
  definition unit.political_party_dues_and_contributions equals $600.01
  definition unit.general_taxable_base equals $100,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $600.00
  assertion unit.donations_deduction = $120.00

scope Test_Donations_Limit_Boundary_Zero_2025:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $0.00
  definition unit.political_party_dues_and_contributions equals $0.00
  definition unit.general_taxable_base equals $0.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $0.00
  assertion unit.donations_deduction = $0.00

scope Test_Donations_Limit_Boundary_Below_Ten_Percent_2025:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $999.99
  definition unit.political_party_dues_and_contributions equals $0.00
  definition unit.general_taxable_base equals $10,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $999.99
  assertion unit.donations_deduction = $100.00

scope Test_Donations_Limit_Boundary_At_Ten_Percent_2025:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $1,000.00
  definition unit.political_party_dues_and_contributions equals $0.00
  definition unit.general_taxable_base equals $10,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $1,000.00
  assertion unit.donations_deduction = $100.00

scope Test_Donations_Limit_Boundary_Above_Ten_Percent_2025:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $1,000.01
  definition unit.political_party_dues_and_contributions equals $0.00
  definition unit.general_taxable_base equals $10,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $1,000.00
  assertion unit.donations_deduction = $100.00

scope Test_Donations_Limit_Binds_Proportionally_Across_Letters_2025:
  # Base del art. 68.3: 500 al 20 % (Ley 49/2002) + 1.400 al 10 % + 600 al 20 %
  # = 2.500; el 10 por ciento de la base liquidable son 1.000, así que el exceso
  # recorta las tres letras al 40 %: 40,00 + 56,00 + 48,00 = 144,00.
  definition unit.ley_49_2002_deduction_base equals $500.00
  definition unit.ley_49_2002_effective_rate equals 20%
  definition unit.donations_to_foundations_and_public_utility_associations equals $1,400.00
  definition unit.political_party_dues_and_contributions equals $600.00
  definition unit.general_taxable_base equals $10,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $1,000.00
  assertion unit.ley_49_2002_deduction = $40.00
  assertion unit.donations_deduction = $144.00

scope Test_Donations_Ley_49_2002_Base_Counts_Toward_The_Limit_2025:
  # Art. 69.1: hay un solo techo del 10 por ciento para el conjunto a) + b) + c).
  # La base de la letra a) (3.000) agota ella sola el límite de 3.000, así que
  # las letras b) y c) —1.200 al 10 % y 600 al 20 %— no pueden deducirse además
  # hasta otro 10 por ciento: las tres se recortan al 62,5 % (3.000 / 4.800) y
  # suman 525,00. Con la letra a) entrando como cuota ya calculada, b) y c)
  # habrían quedado sin recorte y el total habría sido 600 + 120 + 120 = 840,00,
  # por encima de los 600 euros que permite el 20 % de la base de la letra a).
  definition unit.ley_49_2002_deduction_base equals $3,000.00
  definition unit.ley_49_2002_effective_rate equals 20%
  definition unit.donations_to_foundations_and_public_utility_associations equals $1,200.00
  definition unit.political_party_dues_and_contributions equals $600.00
  definition unit.general_taxable_base equals $30,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $3,000.00
  assertion unit.ley_49_2002_deduction = $375.00
  assertion unit.donations_deduction = $525.00

scope Test_Donations_Ley_49_2002_Letter_Uses_Base_And_Effective_Rate_2025:
  # La letra a) no entra por su cuota, sino por la base de deducción y el tipo
  # efectivo de la Ley 49/2002 que aporta el llamador: 3.000 al 10 % = 300, sin
  # que el límite del art. 69.1 la recorte (10.000 de base liquidable).
  definition unit.ley_49_2002_deduction_base equals $3,000.00
  definition unit.ley_49_2002_effective_rate equals 10%
  definition unit.donations_to_foundations_and_public_utility_associations equals $0.00
  definition unit.political_party_dues_and_contributions equals $0.00
  definition unit.general_taxable_base equals $100,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $3,000.00
  assertion unit.ley_49_2002_deduction = $300.00
  assertion unit.donations_deduction = $300.00

scope Test_Donations_Single_Rounding_On_Cents_2025:
  # Un solo redondeo por letra (ADR 003 §3.c.3). Mismo reparto que el test
  # anterior —base 2.500, límite 1.000, prorrateo 0,4— con céntimos que hacen
  # fracción de céntimo en el producto:
  #   letra b): 1.399,87 × 10 % × 0,4 = 55,9948 → 55,99.
  # La expresión anterior, (base × 10 %) × base_scale_factor, redondeaba dos
  # veces: 139,987 → 139,99 y 139,99 × 0,4 = 55,996 → 56,00, un céntimo más.
  #   letra a): 500,13 × 20 % × 0,4 = 40,0104 → 40,01.
  #   letra c): 600,00 × 20 % × 0,4 = 48,00.
  # Total 144,00; con el doble redondeo antiguo habría sido 144,01.
  definition unit.ley_49_2002_deduction_base equals $500.13
  definition unit.ley_49_2002_effective_rate equals 20%
  definition unit.donations_to_foundations_and_public_utility_associations equals $1,399.87
  definition unit.political_party_dues_and_contributions equals $600.00
  definition unit.general_taxable_base equals $10,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $1,000.00
  assertion unit.ley_49_2002_deduction = $40.01
  assertion unit.donations_deduction = $144.00
```

## 3. `PrimaryResidenceTransitionalDeduction` (DT 18.ª)

```catala
#[test]
declaration scope Test_Transitional_Housing_Acquisition_Route_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Rehabilitation_Route_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Disability_Adaptation_Route_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_No_Route_Denies_Deduction_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Requirement_Not_Met_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Requirement_Saved_By_2012_Wording_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Base_Boundary_Zero_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Base_Boundary_Below_Maximum_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Base_Boundary_At_Maximum_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Base_Boundary_Above_Maximum_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Check_Aeat_Example_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Increase_Not_Limiting_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Limit_Minus_Cent_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Limit_Exact_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Limit_Plus_Cent_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Increase_Zero_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Decrease_Covered_By_Interest_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Decrease_Beyond_Interest_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Limit_Below_Annual_Maximum_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Annual_Maximum_Below_Patrimonial_Limit_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Partial_Data_No_Limit_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025
```

```catala
scope Test_Transitional_Housing_Acquisition_Route_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Absent
  definition unit.patrimony_at_period_end equals Absent
  definition unit.interest_and_financing_expenses equals Absent
  assertion unit.primary_residence_transitional_deduction_base = $5,000.00
  assertion unit.primary_residence_transitional_deduction = $750.00

scope Test_Transitional_Housing_Rehabilitation_Route_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals false
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals true
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Absent
  definition unit.patrimony_at_period_end equals Absent
  definition unit.interest_and_financing_expenses equals Absent
  assertion unit.primary_residence_transitional_deduction = $750.00

scope Test_Transitional_Housing_Disability_Adaptation_Route_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals false
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals true
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Absent
  definition unit.patrimony_at_period_end equals Absent
  definition unit.interest_and_financing_expenses equals Absent
  assertion unit.primary_residence_transitional_deduction = $750.00

scope Test_Transitional_Housing_No_Route_Denies_Deduction_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals false
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Absent
  definition unit.patrimony_at_period_end equals Absent
  definition unit.interest_and_financing_expenses equals Absent
  assertion unit.primary_residence_transitional_deduction = $0.00

scope Test_Transitional_Housing_Requirement_Not_Met_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals false
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Absent
  definition unit.patrimony_at_period_end equals Absent
  definition unit.interest_and_financing_expenses equals Absent
  assertion unit.primary_residence_transitional_deduction_base = $5,000.00
  assertion unit.primary_residence_transitional_deduction = $0.00

scope Test_Transitional_Housing_Requirement_Saved_By_2012_Wording_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals false
  definition unit.article_68_1_2_2012_wording_applied equals true
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Absent
  definition unit.patrimony_at_period_end equals Absent
  definition unit.interest_and_financing_expenses equals Absent
  assertion unit.primary_residence_transitional_deduction = $750.00

scope Test_Transitional_Housing_Base_Boundary_Zero_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $0.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Absent
  definition unit.patrimony_at_period_end equals Absent
  definition unit.interest_and_financing_expenses equals Absent
  assertion unit.primary_residence_transitional_deduction_base = $0.00
  assertion unit.primary_residence_transitional_deduction = $0.00

scope Test_Transitional_Housing_Base_Boundary_Below_Maximum_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $9,039.99
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Absent
  definition unit.patrimony_at_period_end equals Absent
  definition unit.interest_and_financing_expenses equals Absent
  assertion unit.primary_residence_transitional_deduction_base = $9,039.99
  assertion unit.primary_residence_transitional_deduction = $1,356.00

scope Test_Transitional_Housing_Base_Boundary_At_Maximum_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $9,040.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Absent
  definition unit.patrimony_at_period_end equals Absent
  definition unit.interest_and_financing_expenses equals Absent
  assertion unit.primary_residence_transitional_deduction_base = $9,040.00
  assertion unit.primary_residence_transitional_deduction = $1,356.00

scope Test_Transitional_Housing_Base_Boundary_Above_Maximum_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $9,040.01
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Absent
  definition unit.patrimony_at_period_end equals Absent
  definition unit.interest_and_financing_expenses equals Absent
  assertion unit.primary_residence_transitional_deduction_base = $9,040.00
  assertion unit.primary_residence_transitional_deduction = $1,356.00

# DT 18.ª.2 y art. 70.1 en su redacción a 31-12-2012 (ADR 085): ejemplo de A.G.E.
# del Manual Práctico de Renta 2025, cap. 16. Patrimonio 01-01-2025 = 60.700 €,
# patrimonio 31-12-2025 = 66.000 € (aumento de 5.300 €), 9.000 € satisfechos de
# los que 1.000 € son intereses: base = 5.300 + 1.000 = 6.300 €.
scope Test_Transitional_Housing_Patrimonial_Check_Aeat_Example_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $9,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Present content $60,700.00
  definition unit.patrimony_at_period_end equals Present content $66,000.00
  definition unit.interest_and_financing_expenses equals Present content $1,000.00
  assertion unit.primary_residence_transitional_deduction_base = $6,300.00
  assertion unit.primary_residence_transitional_deduction = $945.00

# El aumento del patrimonio (10.000 €) cubre la inversión (5.000 €): el límite
# patrimonial no recorta la base.
scope Test_Transitional_Housing_Patrimonial_Increase_Not_Limiting_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Present content $10,000.00
  definition unit.patrimony_at_period_end equals Present content $20,000.00
  definition unit.interest_and_financing_expenses equals Present content $0.00
  assertion unit.primary_residence_transitional_deduction_base = $5,000.00
  assertion unit.primary_residence_transitional_deduction = $750.00

# Frontera del límite patrimonial: aumento + intereses = base − 0,01 €. El límite
# recorta la base a 4.999,99 €.
scope Test_Transitional_Housing_Patrimonial_Limit_Minus_Cent_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Present content $0.00
  definition unit.patrimony_at_period_end equals Present content $4,999.99
  definition unit.interest_and_financing_expenses equals Present content $0.00
  assertion unit.primary_residence_transitional_deduction_base = $4,999.99
  assertion unit.primary_residence_transitional_deduction = $750.00

# Frontera del límite patrimonial: aumento + intereses = base exacta. El límite
# es estrictamente inferior para recortar, así que la base no cambia.
scope Test_Transitional_Housing_Patrimonial_Limit_Exact_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Present content $0.00
  definition unit.patrimony_at_period_end equals Present content $5,000.00
  definition unit.interest_and_financing_expenses equals Present content $0.00
  assertion unit.primary_residence_transitional_deduction_base = $5,000.00
  assertion unit.primary_residence_transitional_deduction = $750.00

# Frontera del límite patrimonial: aumento + intereses = base + 0,01 €. El límite
# no recorta.
scope Test_Transitional_Housing_Patrimonial_Limit_Plus_Cent_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Present content $0.00
  definition unit.patrimony_at_period_end equals Present content $5,000.01
  definition unit.interest_and_financing_expenses equals Present content $0.00
  assertion unit.primary_residence_transitional_deduction_base = $5,000.00
  assertion unit.primary_residence_transitional_deduction = $750.00

# Aumento del patrimonio cero y sin intereses: la base limitada es 0 €.
scope Test_Transitional_Housing_Patrimonial_Increase_Zero_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Present content $10,000.00
  definition unit.patrimony_at_period_end equals Present content $10,000.00
  definition unit.interest_and_financing_expenses equals Present content $0.00
  assertion unit.primary_residence_transitional_deduction_base = $0.00
  assertion unit.primary_residence_transitional_deduction = $0.00

# El patrimonio disminuye 500 € pero los intereses (1.000 €) cubren la caída: la
# base limitada es max(0; −500 + 1.000) = 500 € (ADR 085, decisión 5).
scope Test_Transitional_Housing_Patrimonial_Decrease_Covered_By_Interest_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Present content $10,000.00
  definition unit.patrimony_at_period_end equals Present content $9,500.00
  definition unit.interest_and_financing_expenses equals Present content $1,000.00
  assertion unit.primary_residence_transitional_deduction_base = $500.00
  assertion unit.primary_residence_transitional_deduction = $75.00

# El patrimonio disminuye 2.000 €, más que los intereses (1.000 €): la base
# limitada se acota en 0 € (ADR 003 §4.1 y ADR 085, decisión 5).
scope Test_Transitional_Housing_Patrimonial_Decrease_Beyond_Interest_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Present content $10,000.00
  definition unit.patrimony_at_period_end equals Present content $8,000.00
  definition unit.interest_and_financing_expenses equals Present content $1,000.00
  assertion unit.primary_residence_transitional_deduction_base = $0.00
  assertion unit.primary_residence_transitional_deduction = $0.00

# Interacción de los dos topes: las cantidades (12.000 €) superan la base máxima
# anual (9.040 €), pero el límite patrimonial (5.000 €) es inferior a ambos y
# recorta la base (ADR 085, decisión 3).
scope Test_Transitional_Housing_Patrimonial_Limit_Below_Annual_Maximum_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $12,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Present content $0.00
  definition unit.patrimony_at_period_end equals Present content $5,000.00
  definition unit.interest_and_financing_expenses equals Present content $0.00
  assertion unit.primary_residence_transitional_deduction_base = $5,000.00
  assertion unit.primary_residence_transitional_deduction = $750.00

# Interacción de los dos topes en el otro sentido: el límite patrimonial
# (20.000 €) supera la base máxima anual, que es la que recorta (9.040 €).
scope Test_Transitional_Housing_Annual_Maximum_Below_Patrimonial_Limit_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $12,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Present content $0.00
  definition unit.patrimony_at_period_end equals Present content $20,000.00
  definition unit.interest_and_financing_expenses equals Present content $0.00
  assertion unit.primary_residence_transitional_deduction_base = $9,040.00
  assertion unit.primary_residence_transitional_deduction = $1,356.00

# Dato patrimonial incompleto (faltan los intereses): la comprobación no se
# aplica y la base no cambia; el llamador debe avisarlo (ADR 085, decisión 1).
scope Test_Transitional_Housing_Patrimonial_Partial_Data_No_Limit_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals $5,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Present content $0.00
  definition unit.patrimony_at_period_end equals Present content $100.00
  definition unit.interest_and_financing_expenses equals Absent
  assertion unit.primary_residence_transitional_deduction_base = $5,000.00
  assertion unit.primary_residence_transitional_deduction = $750.00
```

## 4. `StateNetTaxLiability` (art. 67)

```catala
#[test]
declaration scope Test_State_Net_Tax_Liability_Hundred_And_Half_Share_2025:
  output unit scope State_deductions_2025.StateNetTaxLiability2025

#[test]
declaration scope Test_State_Net_Tax_Liability_Non_Negative_Boundary_At_Zero_2025:
  output unit scope State_deductions_2025.StateNetTaxLiability2025

#[test]
declaration scope Test_State_Net_Tax_Liability_Non_Negative_Boundary_Below_Zero_2025:
  output unit scope State_deductions_2025.StateNetTaxLiability2025

#[test]
declaration scope Test_State_Net_Tax_Liability_Non_Negative_Boundary_Above_Zero_2025:
  output unit scope State_deductions_2025.StateNetTaxLiability2025

#[test]
declaration scope Test_State_Net_Tax_Liability_Halves_Deductions_Of_68_2_To_68_5_2025:
  output unit scope State_deductions_2025.StateNetTaxLiability2025
```

```catala
scope Test_State_Net_Tax_Liability_Hundred_And_Half_Share_2025:
  definition unit.state_gross_tax equals $10,000.00
  definition unit.article_68_1_deduction equals $1,000.00
  definition unit.article_68_2_to_68_5_deductions equals $2,000.00
  assertion unit.state_net_tax_liability = $8,000.00

scope Test_State_Net_Tax_Liability_Non_Negative_Boundary_At_Zero_2025:
  definition unit.state_gross_tax equals $1,000.00
  definition unit.article_68_1_deduction equals $1,000.00
  definition unit.article_68_2_to_68_5_deductions equals $0.00
  assertion unit.state_net_tax_liability = $0.00

scope Test_State_Net_Tax_Liability_Non_Negative_Boundary_Below_Zero_2025:
  definition unit.state_gross_tax equals $999.99
  definition unit.article_68_1_deduction equals $1,000.00
  definition unit.article_68_2_to_68_5_deductions equals $0.00
  assertion unit.state_net_tax_liability = $0.00

scope Test_State_Net_Tax_Liability_Non_Negative_Boundary_Above_Zero_2025:
  definition unit.state_gross_tax equals $1,000.01
  definition unit.article_68_1_deduction equals $1,000.00
  definition unit.article_68_2_to_68_5_deductions equals $0.00
  assertion unit.state_net_tax_liability = $0.01

scope Test_State_Net_Tax_Liability_Halves_Deductions_Of_68_2_To_68_5_2025:
  definition unit.state_gross_tax equals $1,000.00
  definition unit.article_68_1_deduction equals $0.00
  definition unit.article_68_2_to_68_5_deductions equals $400.00
  assertion unit.state_net_tax_liability = $800.00
```

## Base liquidable negativa y techo del art. 69.1 (cierre de la Oleada 1)

```catala
#[test]
declaration scope Test_Donations_Negative_Taxable_Base_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

scope Test_Donations_Negative_Taxable_Base_2025:
  definition unit.general_taxable_base equals -$5,000.00
  definition unit.savings_taxable_base equals $0.00
  definition unit.ley_49_2002_deduction_base equals $1,000.00
  definition unit.ley_49_2002_effective_rate equals 0.8
  definition unit.donations_to_foundations_and_public_utility_associations equals $500.00
  definition unit.political_party_dues_and_contributions equals $700.00
  assertion unit.applied_deduction_base = $0.00
  assertion unit.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W1_16_Audit_Negative_Deductions_Do_Not_Raise_The_Net_Liability_2025:
  output unit scope State_deductions_2025.StateNetTaxLiability2025

scope Test_W1_16_Audit_Negative_Deductions_Do_Not_Raise_The_Net_Liability_2025:
  # ADR 003 §4.1: una deducción en cuota negativa no puede elevar la cuota líquida.
  definition unit.state_gross_tax equals $20,200.00
  definition unit.article_68_1_deduction equals -$10,000.00
  definition unit.article_68_2_to_68_5_deductions equals -$20,000.00
  assertion unit.state_net_tax_liability = $20,200.00
```

```catala
#[test]
declaration scope Test_Negative_Startup_Investment_Amounts_Produce_No_Deduction_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025

scope Test_Negative_Startup_Investment_Amounts_Produce_No_Deduction_2025:
  definition unit.subscription_amounts_paid equals -$1,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $0.00
  assertion unit.startup_investment_deduction_base = $0.00
  assertion unit.startup_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Negative_Primary_Residence_Amounts_Produce_No_Deduction_2025:
  output unit scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

scope Test_Negative_Primary_Residence_Amounts_Produce_No_Deduction_2025:
  definition unit.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition unit.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition unit.deduction_practiced_before_2013 equals true
  definition unit.article_68_1_2_2012_wording_applied equals false
  definition unit.amounts_paid_in_the_period equals -$1,000.00
  definition unit.transitional_housing_deduction_rate equals 15%
  definition unit.maximum_annual_deduction_base equals $9,040.00
  definition unit.patrimony_at_period_start equals Absent
  definition unit.patrimony_at_period_end equals Absent
  definition unit.interest_and_financing_expenses equals Absent
  assertion unit.primary_residence_transitional_deduction_base = $0.00
  assertion unit.primary_residence_transitional_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Negative_Donations_Produce_No_Base_Factor_Or_Deduction_2025:
  output unit scope State_deductions_2025.DonationsDeduction2025

scope Test_Negative_Donations_Produce_No_Base_Factor_Or_Deduction_2025:
  definition unit.ley_49_2002_deduction_base equals -$500.00
  definition unit.ley_49_2002_effective_rate equals -0.5
  definition unit.donations_to_foundations_and_public_utility_associations equals -$500.00
  definition unit.political_party_dues_and_contributions equals -$700.00
  definition unit.general_taxable_base equals $10,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $0.00
  assertion unit.donations_deduction = $0.00
```



## 5. Supuestos añadidos en 2025

Cada test tiene nombre propio terminado en `_2025` y verifica el umbral de base (`0`, `u - $0.01`, `u`, `u + $0.01`) o la entrada negativa de su precepto.

```catala
#[test]
declaration scope Test_Startup_Reinvestment_Boundary_Zero_2025:
  output unit scope State_deductions_2025.StartupReinvestmentAdjustment2025


scope Test_Startup_Reinvestment_Boundary_Zero_2025:
  definition unit.new_shares_reinvestment equals $0.00
  definition unit.exempt_transfer_proceeds equals $0.00
  assertion unit.eligible_reinvestment_deduction_base = $0.00

#[test]
declaration scope Test_Startup_Reinvestment_Boundary_Below_Proceeds_2025:
  output unit scope State_deductions_2025.StartupReinvestmentAdjustment2025


scope Test_Startup_Reinvestment_Boundary_Below_Proceeds_2025:
  definition unit.new_shares_reinvestment equals $999.99
  definition unit.exempt_transfer_proceeds equals $1,000.00
  assertion unit.eligible_reinvestment_deduction_base = $0.00

#[test]
declaration scope Test_Startup_Reinvestment_Boundary_At_Proceeds_2025:
  output unit scope State_deductions_2025.StartupReinvestmentAdjustment2025


scope Test_Startup_Reinvestment_Boundary_At_Proceeds_2025:
  definition unit.new_shares_reinvestment equals $1,000.00
  definition unit.exempt_transfer_proceeds equals $1,000.00
  assertion unit.eligible_reinvestment_deduction_base = $0.00

#[test]
declaration scope Test_Startup_Reinvestment_Boundary_Above_Proceeds_2025:
  output unit scope State_deductions_2025.StartupReinvestmentAdjustment2025


scope Test_Startup_Reinvestment_Boundary_Above_Proceeds_2025:
  definition unit.new_shares_reinvestment equals $1,000.01
  definition unit.exempt_transfer_proceeds equals $1,000.00
  assertion unit.eligible_reinvestment_deduction_base = $0.01

#[test]
declaration scope Test_Startup_Reinvestment_Negative_Inputs_2025:
  output unit scope State_deductions_2025.StartupReinvestmentAdjustment2025


scope Test_Startup_Reinvestment_Negative_Inputs_2025:
  definition unit.new_shares_reinvestment equals -$1.00
  definition unit.exempt_transfer_proceeds equals -$2.00
  assertion unit.eligible_reinvestment_deduction_base = $0.00

#[test]
declaration scope Test_Startup_Investment_With_Reinvestment_No_Article_38_2_Exemption_2025:
  output unit scope State_deductions_2025.StartupInvestmentWithReinvestmentDeduction2025

scope Test_Startup_Investment_With_Reinvestment_No_Article_38_2_Exemption_2025:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.applies_article_38_2_reinvestment_exemption equals false
  definition unit.new_shares_reinvestment equals $12,000.00
  definition unit.exempt_transfer_proceeds equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $20,000.00
  assertion unit.eligible_reinvestment_deduction_base = $2,000.00
  assertion unit.startup_investment_deduction_base = $10,000.00
  assertion unit.startup_investment_deduction = $5,000.00

#[test]
declaration scope Test_Startup_Investment_With_Reinvestment_Partial_Not_Above_Proceeds_2025:
  output unit scope State_deductions_2025.StartupInvestmentWithReinvestmentDeduction2025

scope Test_Startup_Investment_With_Reinvestment_Partial_Not_Above_Proceeds_2025:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.applies_article_38_2_reinvestment_exemption equals true
  definition unit.new_shares_reinvestment equals $8,000.00
  definition unit.exempt_transfer_proceeds equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $10,000.00
  assertion unit.eligible_reinvestment_deduction_base = $0.00
  assertion unit.startup_investment_deduction_base = $0.00
  assertion unit.startup_investment_deduction = $0.00

#[test]
declaration scope Test_Startup_Investment_With_Reinvestment_Excess_Above_Proceeds_2025:
  output unit scope State_deductions_2025.StartupInvestmentWithReinvestmentDeduction2025

scope Test_Startup_Investment_With_Reinvestment_Excess_Above_Proceeds_2025:
  definition unit.subscription_amounts_paid equals $12,000.00
  definition unit.applies_article_38_2_reinvestment_exemption equals true
  definition unit.new_shares_reinvestment equals $12,000.00
  definition unit.exempt_transfer_proceeds equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $2,000.00
  assertion unit.eligible_reinvestment_deduction_base = $2,000.00
  assertion unit.startup_investment_deduction_base = $2,000.00
  assertion unit.startup_investment_deduction = $1,000.00

#[test]
declaration scope Test_Startup_Investment_With_Reinvestment_Cap_And_Patrimony_Check_2025:
  output unit scope State_deductions_2025.StartupInvestmentWithReinvestmentDeduction2025

scope Test_Startup_Investment_With_Reinvestment_Cap_And_Patrimony_Check_2025:
  definition unit.subscription_amounts_paid equals $150,000.00
  definition unit.applies_article_38_2_reinvestment_exemption equals true
  definition unit.new_shares_reinvestment equals $200,000.00
  definition unit.exempt_transfer_proceeds equals $0.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $149,999.99
  assertion unit.eligible_reinvestment_deduction_base = $200,000.00
  assertion unit.startup_investment_deduction_base = $100,000.00
  assertion unit.startup_investment_deduction = $0.00

#[test]
declaration scope Test_Energy_20_Percent_Annual_Basis_Zero_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_20_Percent_Annual_Basis_Zero_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $0.00
  definition unit.amounts_paid_for_40_percent_improvement equals $0.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $0.00
  definition unit.unused_60_percent_basis_from_previous_years equals $0.00
  assertion unit.limited_20_percent_basis = $0.00

#[test]
declaration scope Test_Energy_20_Percent_Annual_Basis_Below_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_20_Percent_Annual_Basis_Below_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $4,999.99
  definition unit.amounts_paid_for_40_percent_improvement equals $0.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $0.00
  definition unit.unused_60_percent_basis_from_previous_years equals $0.00
  assertion unit.limited_20_percent_basis = $4,999.99

#[test]
declaration scope Test_Energy_20_Percent_Annual_Basis_At_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_20_Percent_Annual_Basis_At_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $5,000.00
  definition unit.amounts_paid_for_40_percent_improvement equals $0.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $0.00
  definition unit.unused_60_percent_basis_from_previous_years equals $0.00
  assertion unit.limited_20_percent_basis = $5,000.00

#[test]
declaration scope Test_Energy_20_Percent_Annual_Basis_Above_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_20_Percent_Annual_Basis_Above_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $5,000.01
  definition unit.amounts_paid_for_40_percent_improvement equals $0.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $0.00
  definition unit.unused_60_percent_basis_from_previous_years equals $0.00
  assertion unit.limited_20_percent_basis = $5,000.00

#[test]
declaration scope Test_Energy_40_Percent_Annual_Basis_Zero_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_40_Percent_Annual_Basis_Zero_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $0.00
  definition unit.amounts_paid_for_40_percent_improvement equals $0.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $0.00
  definition unit.unused_60_percent_basis_from_previous_years equals $0.00
  assertion unit.limited_40_percent_basis = $0.00

#[test]
declaration scope Test_Energy_40_Percent_Annual_Basis_Below_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_40_Percent_Annual_Basis_Below_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $0.00
  definition unit.amounts_paid_for_40_percent_improvement equals $7,499.99
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $0.00
  definition unit.unused_60_percent_basis_from_previous_years equals $0.00
  assertion unit.limited_40_percent_basis = $7,499.99

#[test]
declaration scope Test_Energy_40_Percent_Annual_Basis_At_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_40_Percent_Annual_Basis_At_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $0.00
  definition unit.amounts_paid_for_40_percent_improvement equals $7,500.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $0.00
  definition unit.unused_60_percent_basis_from_previous_years equals $0.00
  assertion unit.limited_40_percent_basis = $7,500.00

#[test]
declaration scope Test_Energy_40_Percent_Annual_Basis_Above_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_40_Percent_Annual_Basis_Above_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $0.00
  definition unit.amounts_paid_for_40_percent_improvement equals $7,500.01
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $0.00
  definition unit.unused_60_percent_basis_from_previous_years equals $0.00
  assertion unit.limited_40_percent_basis = $7,500.00

#[test]
declaration scope Test_Energy_60_Percent_Annual_Basis_Zero_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_60_Percent_Annual_Basis_Zero_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $0.00
  definition unit.amounts_paid_for_40_percent_improvement equals $0.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $0.00
  definition unit.unused_60_percent_basis_from_previous_years equals $0.00
  assertion unit.limited_60_percent_basis = $0.00

#[test]
declaration scope Test_Energy_60_Percent_Annual_Basis_Below_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_60_Percent_Annual_Basis_Below_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $0.00
  definition unit.amounts_paid_for_40_percent_improvement equals $0.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $4,999.99
  definition unit.unused_60_percent_basis_from_previous_years equals $0.00
  assertion unit.limited_60_percent_basis = $4,999.99

#[test]
declaration scope Test_Energy_60_Percent_Annual_Basis_At_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_60_Percent_Annual_Basis_At_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $0.00
  definition unit.amounts_paid_for_40_percent_improvement equals $0.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $5,000.00
  definition unit.unused_60_percent_basis_from_previous_years equals $0.00
  assertion unit.limited_60_percent_basis = $5,000.00

#[test]
declaration scope Test_Energy_60_Percent_Annual_Basis_Above_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_60_Percent_Annual_Basis_Above_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $0.00
  definition unit.amounts_paid_for_40_percent_improvement equals $0.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $5,000.01
  definition unit.unused_60_percent_basis_from_previous_years equals $0.00
  assertion unit.limited_60_percent_basis = $5,000.00

#[test]
declaration scope Test_Energy_60_Percent_Accumulated_Basis_Zero_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_60_Percent_Accumulated_Basis_Zero_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $0.00
  definition unit.amounts_paid_for_40_percent_improvement equals $0.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $5,000.00
  definition unit.unused_60_percent_basis_from_previous_years equals $0.00
  assertion unit.limited_60_percent_basis = $5,000.00

#[test]
declaration scope Test_Energy_60_Percent_Accumulated_Basis_Below_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_60_Percent_Accumulated_Basis_Below_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $0.00
  definition unit.amounts_paid_for_40_percent_improvement equals $0.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $5,000.00
  definition unit.unused_60_percent_basis_from_previous_years equals $14,999.99
  assertion unit.limited_60_percent_basis = $0.01

#[test]
declaration scope Test_Energy_60_Percent_Accumulated_Basis_At_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_60_Percent_Accumulated_Basis_At_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $0.00
  definition unit.amounts_paid_for_40_percent_improvement equals $0.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $5,000.00
  definition unit.unused_60_percent_basis_from_previous_years equals $15,000.00
  assertion unit.limited_60_percent_basis = $0.00

#[test]
declaration scope Test_Energy_60_Percent_Accumulated_Basis_Above_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_60_Percent_Accumulated_Basis_Above_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals $0.00
  definition unit.amounts_paid_for_40_percent_improvement equals $0.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals $5,000.00
  definition unit.unused_60_percent_basis_from_previous_years equals $15,000.01
  assertion unit.limited_60_percent_basis = $0.00

#[test]
declaration scope Test_Energy_Negative_Inputs_2025:
  output unit scope State_deductions_2025.EnergyEfficiencyDeduction2025


scope Test_Energy_Negative_Inputs_2025:
  definition unit.amounts_paid_for_20_percent_improvement equals -$1.00
  definition unit.amounts_paid_for_40_percent_improvement equals -$2.00
  definition unit.amounts_paid_for_60_percent_rehabilitation equals -$3.00
  definition unit.unused_60_percent_basis_from_previous_years equals -$4.00
  assertion unit.limited_20_percent_basis = $0.00
  assertion unit.limited_40_percent_basis = $0.00
  assertion unit.limited_60_percent_basis = $0.00
  assertion unit.energy_efficiency_20_percent_deduction = $0.00
  assertion unit.energy_efficiency_40_percent_deduction = $0.00
  assertion unit.energy_efficiency_60_percent_deduction = $0.00

#[test]
declaration scope Test_Electric_Vehicle_Acquisition_Basis_Zero_2025:
  output unit scope State_deductions_2025.ElectricVehicleDeduction2025


scope Test_Electric_Vehicle_Acquisition_Basis_Zero_2025:
  definition unit.eligible_electric_vehicle_acquisition_basis equals $0.00
  definition unit.eligible_charging_point_installation_basis equals $0.00
  assertion unit.limited_electric_vehicle_acquisition_basis = $0.00

#[test]
declaration scope Test_Electric_Vehicle_Acquisition_Basis_Below_2025:
  output unit scope State_deductions_2025.ElectricVehicleDeduction2025


scope Test_Electric_Vehicle_Acquisition_Basis_Below_2025:
  definition unit.eligible_electric_vehicle_acquisition_basis equals $19,999.99
  definition unit.eligible_charging_point_installation_basis equals $0.00
  assertion unit.limited_electric_vehicle_acquisition_basis = $19,999.99

#[test]
declaration scope Test_Electric_Vehicle_Acquisition_Basis_At_2025:
  output unit scope State_deductions_2025.ElectricVehicleDeduction2025


scope Test_Electric_Vehicle_Acquisition_Basis_At_2025:
  definition unit.eligible_electric_vehicle_acquisition_basis equals $20,000.00
  definition unit.eligible_charging_point_installation_basis equals $0.00
  assertion unit.limited_electric_vehicle_acquisition_basis = $20,000.00

#[test]
declaration scope Test_Electric_Vehicle_Acquisition_Basis_Above_2025:
  output unit scope State_deductions_2025.ElectricVehicleDeduction2025


scope Test_Electric_Vehicle_Acquisition_Basis_Above_2025:
  definition unit.eligible_electric_vehicle_acquisition_basis equals $20,000.01
  definition unit.eligible_charging_point_installation_basis equals $0.00
  assertion unit.limited_electric_vehicle_acquisition_basis = $20,000.00

#[test]
declaration scope Test_Charging_Point_Basis_Zero_2025:
  output unit scope State_deductions_2025.ElectricVehicleDeduction2025


scope Test_Charging_Point_Basis_Zero_2025:
  definition unit.eligible_electric_vehicle_acquisition_basis equals $0.00
  definition unit.eligible_charging_point_installation_basis equals $0.00
  assertion unit.limited_charging_point_installation_basis = $0.00

#[test]
declaration scope Test_Charging_Point_Basis_Below_2025:
  output unit scope State_deductions_2025.ElectricVehicleDeduction2025


scope Test_Charging_Point_Basis_Below_2025:
  definition unit.eligible_electric_vehicle_acquisition_basis equals $0.00
  definition unit.eligible_charging_point_installation_basis equals $3,999.99
  assertion unit.limited_charging_point_installation_basis = $3,999.99

#[test]
declaration scope Test_Charging_Point_Basis_At_2025:
  output unit scope State_deductions_2025.ElectricVehicleDeduction2025


scope Test_Charging_Point_Basis_At_2025:
  definition unit.eligible_electric_vehicle_acquisition_basis equals $0.00
  definition unit.eligible_charging_point_installation_basis equals $4,000.00
  assertion unit.limited_charging_point_installation_basis = $4,000.00

#[test]
declaration scope Test_Charging_Point_Basis_Above_2025:
  output unit scope State_deductions_2025.ElectricVehicleDeduction2025


scope Test_Charging_Point_Basis_Above_2025:
  definition unit.eligible_electric_vehicle_acquisition_basis equals $0.00
  definition unit.eligible_charging_point_installation_basis equals $4,000.01
  assertion unit.limited_charging_point_installation_basis = $4,000.00

#[test]
declaration scope Test_Electric_Vehicle_Negative_Inputs_2025:
  output unit scope State_deductions_2025.ElectricVehicleDeduction2025


scope Test_Electric_Vehicle_Negative_Inputs_2025:
  definition unit.eligible_electric_vehicle_acquisition_basis equals -$1.00
  definition unit.eligible_charging_point_installation_basis equals -$2.00
  assertion unit.limited_electric_vehicle_acquisition_basis = $0.00
  assertion unit.limited_charging_point_installation_basis = $0.00
  assertion unit.electric_vehicle_acquisition_deduction = $0.00
  assertion unit.charging_point_installation_deduction = $0.00

#[test]
declaration scope Test_Startup_Negative_Patrimony_Sufficient_Increase_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025


scope Test_Startup_Negative_Patrimony_Sufficient_Increase_2025:
  definition unit.subscription_amounts_paid equals $5,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals -$10,000.00
  definition unit.patrimony_at_period_end equals -$5,000.00
  assertion unit.startup_investment_deduction_base = $5,000.00
  assertion unit.startup_investment_deduction = $2,500.00

#[test]
declaration scope Test_Startup_Negative_Patrimony_Insufficient_Increase_2025:
  output unit scope State_deductions_2025.StartupInvestmentDeduction2025


scope Test_Startup_Negative_Patrimony_Insufficient_Increase_2025:
  definition unit.subscription_amounts_paid equals $5,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_failed equals false
  definition unit.patrimony_at_period_start equals -$10,000.00
  definition unit.patrimony_at_period_end equals -$5,000.01
  assertion unit.startup_investment_deduction = $0.00

```
