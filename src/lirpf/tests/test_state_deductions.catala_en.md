> Using State_deductions

# Tests de frontera — `State_deductions` (W1-16, arts. 67, 68, 69 y 70, DT 18.ª y DA 50.ª y 58.ª LIRPF)

Cubre los cuatro *scopes* del módulo y cada umbral que fija el texto legal, en los cuatro puntos `0`, `u - 0.01`, `u` y `u + 0.01`:

| Umbral | Importe | Precepto |
| :--- | :--- | :--- |
| Base máxima de la deducción por inversión en empresas de nueva o reciente creación | `$100,000.00` | Art. 68.1.1.º, párrafo segundo |
| Base máxima de la deducción por cuotas de afiliación y aportaciones a partidos políticos | `$600.00` | Art. 68.3.c), párrafo final |
| Límite del 10 por ciento de la base liquidable | 10 % de la base liquidable | Art. 69.1 |
| Base máxima anual de la deducción por inversión en vivienda habitual | `$9,040.00` | DT 18.ª.2, por remisión al art. 68.1 de 2012 |
| Suelo no negativo de la cuota líquida estatal | `$0.00` | Art. 67.2 |
| Incremento del patrimonio igual a la inversión realizada | Cuantía de la inversión | Art. 70.1 |

El backlog anotaba dos umbrales más que no son fronteras de este módulo y que se han retirado de `docs/WAVE1_BACKLOG.json` por no estar en `sources/`: los `$250.00` son el primer tramo de la escala de donativos de la Ley 49/2002, que no está fijada, y por eso la letra a) del art. 68.3 entra por su base de deducción y por su tipo efectivo (nota de modelado 4 y duda abierta 1); los `$9,040.00`, en cambio, proceden de la redacción del art. 68.1 a 31-12-2012, a la que remite la DT 18.ª.2, sin que esa redacción esté fijada (nota de modelado 3), y se prueban como valor de la entrada `maximum_annual_deduction_base`, no como umbral del *scope*.

## 1. `StartupInvestmentDeduction` (art. 68.1.1.º y art. 70)

```catala
#[test]
declaration scope Test_Startup_Deduction_Half_Of_Amounts_Paid:
  output unit scope State_deductions.StartupInvestmentDeduction

#[test]
declaration scope Test_Startup_Deduction_Excludes_Amounts_With_Regional_Deduction:
  output unit scope State_deductions.StartupInvestmentDeduction

#[test]
declaration scope Test_Startup_Deduction_Base_Boundary_Zero:
  output unit scope State_deductions.StartupInvestmentDeduction

#[test]
declaration scope Test_Startup_Deduction_Base_Boundary_Below_Maximum:
  output unit scope State_deductions.StartupInvestmentDeduction

#[test]
declaration scope Test_Startup_Deduction_Base_Boundary_At_Maximum:
  output unit scope State_deductions.StartupInvestmentDeduction

#[test]
declaration scope Test_Startup_Deduction_Base_Boundary_Above_Maximum:
  output unit scope State_deductions.StartupInvestmentDeduction

#[test]
declaration scope Test_Startup_Deduction_Patrimony_Increase_Boundary_Zero:
  output unit scope State_deductions.StartupInvestmentDeduction

#[test]
declaration scope Test_Startup_Deduction_Patrimony_Increase_Boundary_Below_Investment:
  output unit scope State_deductions.StartupInvestmentDeduction

#[test]
declaration scope Test_Startup_Deduction_Patrimony_Increase_Boundary_At_Investment:
  output unit scope State_deductions.StartupInvestmentDeduction

#[test]
declaration scope Test_Startup_Deduction_Patrimony_Increase_Boundary_Above_Investment:
  output unit scope State_deductions.StartupInvestmentDeduction

#[test]
declaration scope Test_Startup_Deduction_Denied_Without_Entity_Requirements:
  output unit scope State_deductions.StartupInvestmentDeduction
```

```catala
scope Test_Startup_Deduction_Half_Of_Amounts_Paid:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_met equals true
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $50,000.00
  assertion unit.startup_investment_deduction_base = $10,000.00
  assertion unit.startup_investment_deduction = $5,000.00

scope Test_Startup_Deduction_Excludes_Amounts_With_Regional_Deduction:
  definition unit.subscription_amounts_paid equals $20,000.00
  definition unit.amounts_with_regional_deduction equals $5,000.00
  definition unit.entity_and_holding_requirements_met equals true
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $100,000.00
  assertion unit.startup_investment_deduction_base = $15,000.00
  assertion unit.startup_investment_deduction = $7,500.00

scope Test_Startup_Deduction_Base_Boundary_Zero:
  definition unit.subscription_amounts_paid equals $0.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_met equals true
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $0.00
  assertion unit.startup_investment_deduction_base = $0.00
  assertion unit.startup_investment_deduction = $0.00

scope Test_Startup_Deduction_Base_Boundary_Below_Maximum:
  definition unit.subscription_amounts_paid equals $99,999.99
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_met equals true
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $200,000.00
  assertion unit.startup_investment_deduction_base = $99,999.99
  assertion unit.startup_investment_deduction = $50,000.00

scope Test_Startup_Deduction_Base_Boundary_At_Maximum:
  definition unit.subscription_amounts_paid equals $100,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_met equals true
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $200,000.00
  assertion unit.startup_investment_deduction_base = $100,000.00
  assertion unit.startup_investment_deduction = $50,000.00

scope Test_Startup_Deduction_Base_Boundary_Above_Maximum:
  definition unit.subscription_amounts_paid equals $100,000.01
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_met equals true
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $200,000.00
  assertion unit.startup_investment_deduction_base = $100,000.00
  assertion unit.startup_investment_deduction = $50,000.00

scope Test_Startup_Deduction_Patrimony_Increase_Boundary_Zero:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_met equals true
  definition unit.patrimony_at_period_start equals $100,000.00
  definition unit.patrimony_at_period_end equals $100,000.00
  assertion unit.startup_investment_deduction = $0.00

scope Test_Startup_Deduction_Patrimony_Increase_Boundary_Below_Investment:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_met equals true
  definition unit.patrimony_at_period_start equals $100,000.00
  definition unit.patrimony_at_period_end equals $109,999.99
  assertion unit.startup_investment_deduction = $0.00

scope Test_Startup_Deduction_Patrimony_Increase_Boundary_At_Investment:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_met equals true
  definition unit.patrimony_at_period_start equals $100,000.00
  definition unit.patrimony_at_period_end equals $110,000.00
  assertion unit.startup_investment_deduction = $5,000.00

scope Test_Startup_Deduction_Patrimony_Increase_Boundary_Above_Investment:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_met equals true
  definition unit.patrimony_at_period_start equals $100,000.00
  definition unit.patrimony_at_period_end equals $110,000.01
  assertion unit.startup_investment_deduction = $5,000.00

scope Test_Startup_Deduction_Denied_Without_Entity_Requirements:
  definition unit.subscription_amounts_paid equals $10,000.00
  definition unit.amounts_with_regional_deduction equals $0.00
  definition unit.entity_and_holding_requirements_met equals false
  definition unit.patrimony_at_period_start equals $0.00
  definition unit.patrimony_at_period_end equals $50,000.00
  assertion unit.startup_investment_deduction_base = $10,000.00
  assertion unit.startup_investment_deduction = $0.00
```

## 2. `DonationsDeduction` (art. 68.3 y art. 69.1)

```catala
#[test]
declaration scope Test_Donations_Ten_Percent_Of_Donations:
  output unit scope State_deductions.DonationsDeduction

#[test]
declaration scope Test_Donations_Party_Contribution_Base_Boundary_Zero:
  output unit scope State_deductions.DonationsDeduction

#[test]
declaration scope Test_Donations_Party_Contribution_Base_Boundary_Below_Maximum:
  output unit scope State_deductions.DonationsDeduction

#[test]
declaration scope Test_Donations_Party_Contribution_Base_Boundary_At_Maximum:
  output unit scope State_deductions.DonationsDeduction

#[test]
declaration scope Test_Donations_Party_Contribution_Base_Boundary_Above_Maximum:
  output unit scope State_deductions.DonationsDeduction

#[test]
declaration scope Test_Donations_Limit_Boundary_Zero:
  output unit scope State_deductions.DonationsDeduction

#[test]
declaration scope Test_Donations_Limit_Boundary_Below_Ten_Percent:
  output unit scope State_deductions.DonationsDeduction

#[test]
declaration scope Test_Donations_Limit_Boundary_At_Ten_Percent:
  output unit scope State_deductions.DonationsDeduction

#[test]
declaration scope Test_Donations_Limit_Boundary_Above_Ten_Percent:
  output unit scope State_deductions.DonationsDeduction

#[test]
declaration scope Test_Donations_Limit_Binds_Proportionally_Across_Letters:
  output unit scope State_deductions.DonationsDeduction

#[test]
declaration scope Test_Donations_Ley_49_2002_Base_Counts_Toward_The_Limit:
  output unit scope State_deductions.DonationsDeduction

#[test]
declaration scope Test_Donations_Ley_49_2002_Letter_Uses_Base_And_Effective_Rate:
  output unit scope State_deductions.DonationsDeduction

#[test]
declaration scope Test_Donations_Single_Rounding_On_Cents:
  output unit scope State_deductions.DonationsDeduction
```

```catala
scope Test_Donations_Ten_Percent_Of_Donations:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $1,000.00
  definition unit.political_party_dues_and_contributions equals $0.00
  definition unit.general_taxable_base equals $10,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $1,000.00
  assertion unit.donations_deduction = $100.00

scope Test_Donations_Party_Contribution_Base_Boundary_Zero:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $0.00
  definition unit.political_party_dues_and_contributions equals $0.00
  definition unit.general_taxable_base equals $100,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $0.00
  assertion unit.donations_deduction = $0.00

scope Test_Donations_Party_Contribution_Base_Boundary_Below_Maximum:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $0.00
  definition unit.political_party_dues_and_contributions equals $599.99
  definition unit.general_taxable_base equals $100,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $599.99
  assertion unit.donations_deduction = $120.00

scope Test_Donations_Party_Contribution_Base_Boundary_At_Maximum:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $0.00
  definition unit.political_party_dues_and_contributions equals $600.00
  definition unit.general_taxable_base equals $100,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $600.00
  assertion unit.donations_deduction = $120.00

scope Test_Donations_Party_Contribution_Base_Boundary_Above_Maximum:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $0.00
  definition unit.political_party_dues_and_contributions equals $600.01
  definition unit.general_taxable_base equals $100,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $600.00
  assertion unit.donations_deduction = $120.00

scope Test_Donations_Limit_Boundary_Zero:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $0.00
  definition unit.political_party_dues_and_contributions equals $0.00
  definition unit.general_taxable_base equals $0.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $0.00
  assertion unit.donations_deduction = $0.00

scope Test_Donations_Limit_Boundary_Below_Ten_Percent:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $999.99
  definition unit.political_party_dues_and_contributions equals $0.00
  definition unit.general_taxable_base equals $10,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $999.99
  assertion unit.donations_deduction = $100.00

scope Test_Donations_Limit_Boundary_At_Ten_Percent:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $1,000.00
  definition unit.political_party_dues_and_contributions equals $0.00
  definition unit.general_taxable_base equals $10,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $1,000.00
  assertion unit.donations_deduction = $100.00

scope Test_Donations_Limit_Boundary_Above_Ten_Percent:
  definition unit.ley_49_2002_deduction_base equals $0.00
  definition unit.ley_49_2002_effective_rate equals 0.0
  definition unit.donations_to_foundations_and_public_utility_associations equals $1,000.01
  definition unit.political_party_dues_and_contributions equals $0.00
  definition unit.general_taxable_base equals $10,000.00
  definition unit.savings_taxable_base equals $0.00
  assertion unit.applied_deduction_base = $1,000.00
  assertion unit.donations_deduction = $100.00

scope Test_Donations_Limit_Binds_Proportionally_Across_Letters:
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

scope Test_Donations_Ley_49_2002_Base_Counts_Toward_The_Limit:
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

scope Test_Donations_Ley_49_2002_Letter_Uses_Base_And_Effective_Rate:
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

scope Test_Donations_Single_Rounding_On_Cents:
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
declaration scope Test_Transitional_Housing_Acquisition_Route:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Rehabilitation_Route:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Disability_Adaptation_Route:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_No_Route_Denies_Deduction:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Requirement_Not_Met:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Requirement_Saved_By_2012_Wording:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Base_Boundary_Zero:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Base_Boundary_Below_Maximum:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Base_Boundary_At_Maximum:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Base_Boundary_Above_Maximum:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Check_Aeat_Example:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Increase_Not_Limiting:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Limit_Minus_Cent:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Limit_Exact:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Limit_Plus_Cent:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Increase_Zero:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Decrease_Covered_By_Interest:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Decrease_Beyond_Interest:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Limit_Below_Annual_Maximum:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Annual_Maximum_Below_Patrimonial_Limit:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction

#[test]
declaration scope Test_Transitional_Housing_Patrimonial_Partial_Data_No_Limit:
  output unit scope State_deductions.PrimaryResidenceTransitionalDeduction
```

```catala
scope Test_Transitional_Housing_Acquisition_Route:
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

scope Test_Transitional_Housing_Rehabilitation_Route:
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

scope Test_Transitional_Housing_Disability_Adaptation_Route:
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

scope Test_Transitional_Housing_No_Route_Denies_Deduction:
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

scope Test_Transitional_Housing_Requirement_Not_Met:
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

scope Test_Transitional_Housing_Requirement_Saved_By_2012_Wording:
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

scope Test_Transitional_Housing_Base_Boundary_Zero:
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

scope Test_Transitional_Housing_Base_Boundary_Below_Maximum:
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

scope Test_Transitional_Housing_Base_Boundary_At_Maximum:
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

scope Test_Transitional_Housing_Base_Boundary_Above_Maximum:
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
scope Test_Transitional_Housing_Patrimonial_Check_Aeat_Example:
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
scope Test_Transitional_Housing_Patrimonial_Increase_Not_Limiting:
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
scope Test_Transitional_Housing_Patrimonial_Limit_Minus_Cent:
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
scope Test_Transitional_Housing_Patrimonial_Limit_Exact:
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
scope Test_Transitional_Housing_Patrimonial_Limit_Plus_Cent:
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
scope Test_Transitional_Housing_Patrimonial_Increase_Zero:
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
scope Test_Transitional_Housing_Patrimonial_Decrease_Covered_By_Interest:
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
scope Test_Transitional_Housing_Patrimonial_Decrease_Beyond_Interest:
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
scope Test_Transitional_Housing_Patrimonial_Limit_Below_Annual_Maximum:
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
scope Test_Transitional_Housing_Annual_Maximum_Below_Patrimonial_Limit:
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
scope Test_Transitional_Housing_Patrimonial_Partial_Data_No_Limit:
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

## 4. `StateNetTaxLiability` (art. 67 y DA 50.ª.6 y DA 58.ª.5)

```catala
#[test]
declaration scope Test_State_Net_Tax_Liability_Hundred_And_Half_Share:
  output unit scope State_deductions.StateNetTaxLiability

#[test]
declaration scope Test_State_Net_Tax_Liability_Non_Negative_Boundary_At_Zero:
  output unit scope State_deductions.StateNetTaxLiability

#[test]
declaration scope Test_State_Net_Tax_Liability_Non_Negative_Boundary_Below_Zero:
  output unit scope State_deductions.StateNetTaxLiability

#[test]
declaration scope Test_State_Net_Tax_Liability_Non_Negative_Boundary_Above_Zero:
  output unit scope State_deductions.StateNetTaxLiability

#[test]
declaration scope Test_State_Net_Tax_Liability_Halves_Deductions_Of_68_2_To_68_5:
  output unit scope State_deductions.StateNetTaxLiability

#[test]
declaration scope Test_State_Net_Tax_Liability_Subtracts_Additional_Deductions_After_68:
  output unit scope State_deductions.StateNetTaxLiability

#[test]
declaration scope Test_State_Net_Tax_Liability_Additional_Deductions_Have_No_Floor:
  output unit scope State_deductions.StateNetTaxLiability

#[test]
declaration scope Test_W1_16_Audit_Negative_Deductions_Do_Not_Raise_The_Net_Liability:
  output unit scope State_deductions.StateNetTaxLiability

#[test]
declaration scope Test_State_Net_Tax_Liability_Negative_Additional_Deductions_Do_Not_Raise_The_Liability:
  output unit scope State_deductions.StateNetTaxLiability
```

```catala
scope Test_State_Net_Tax_Liability_Hundred_And_Half_Share:
  definition unit.state_gross_tax equals $10,000.00
  definition unit.article_68_1_and_68_6_deductions equals $1,000.00
  definition unit.article_68_2_to_68_5_deductions equals $2,000.00
  definition unit.energy_efficiency_housing_deduction equals $0.00
  definition unit.electric_vehicle_and_charging_point_deduction equals $0.00
  assertion unit.state_net_tax_liability = $8,000.00
  assertion unit.state_net_tax_liability_after_additional_state_deductions = $8,000.00

scope Test_State_Net_Tax_Liability_Non_Negative_Boundary_At_Zero:
  definition unit.state_gross_tax equals $1,000.00
  definition unit.article_68_1_and_68_6_deductions equals $1,000.00
  definition unit.article_68_2_to_68_5_deductions equals $0.00
  definition unit.energy_efficiency_housing_deduction equals $0.00
  definition unit.electric_vehicle_and_charging_point_deduction equals $0.00
  assertion unit.state_net_tax_liability = $0.00

scope Test_State_Net_Tax_Liability_Non_Negative_Boundary_Below_Zero:
  definition unit.state_gross_tax equals $999.99
  definition unit.article_68_1_and_68_6_deductions equals $1,000.00
  definition unit.article_68_2_to_68_5_deductions equals $0.00
  definition unit.energy_efficiency_housing_deduction equals $0.00
  definition unit.electric_vehicle_and_charging_point_deduction equals $0.00
  assertion unit.state_net_tax_liability = $0.00

scope Test_State_Net_Tax_Liability_Non_Negative_Boundary_Above_Zero:
  definition unit.state_gross_tax equals $1,000.01
  definition unit.article_68_1_and_68_6_deductions equals $1,000.00
  definition unit.article_68_2_to_68_5_deductions equals $0.00
  definition unit.energy_efficiency_housing_deduction equals $0.00
  definition unit.electric_vehicle_and_charging_point_deduction equals $0.00
  assertion unit.state_net_tax_liability = $0.01

scope Test_State_Net_Tax_Liability_Halves_Deductions_Of_68_2_To_68_5:
  definition unit.state_gross_tax equals $1,000.00
  definition unit.article_68_1_and_68_6_deductions equals $0.00
  definition unit.article_68_2_to_68_5_deductions equals $400.00
  definition unit.energy_efficiency_housing_deduction equals $0.00
  definition unit.electric_vehicle_and_charging_point_deduction equals $0.00
  assertion unit.state_net_tax_liability = $800.00

scope Test_State_Net_Tax_Liability_Subtracts_Additional_Deductions_After_68:
  definition unit.state_gross_tax equals $1,000.00
  definition unit.article_68_1_and_68_6_deductions equals $600.00
  definition unit.article_68_2_to_68_5_deductions equals $400.00
  definition unit.energy_efficiency_housing_deduction equals $50.00
  definition unit.electric_vehicle_and_charging_point_deduction equals $30.00
  assertion unit.state_net_tax_liability = $200.00
  assertion unit.state_net_tax_liability_after_additional_state_deductions = $120.00

scope Test_State_Net_Tax_Liability_Additional_Deductions_Have_No_Floor:
  # Las deducciones de la DA 50.ª y la DA 58.ª no son reembolsables: la cuota
  # líquida estatal tras restarlas tampoco puede ser negativa (Wave Gate 2).
  definition unit.state_gross_tax equals $1,000.00
  definition unit.article_68_1_and_68_6_deductions equals $1,000.00
  definition unit.article_68_2_to_68_5_deductions equals $0.00
  definition unit.energy_efficiency_housing_deduction equals $10.00
  definition unit.electric_vehicle_and_charging_point_deduction equals $0.00
  assertion unit.state_net_tax_liability = $0.00
  assertion unit.state_net_tax_liability_after_additional_state_deductions = $0.00
```

## Base liquidable negativa y techo del art. 69.1 (cierre de la Oleada 1)

```catala
#[test]
declaration scope Test_Donations_Negative_Taxable_Base:
  output unit scope State_deductions.DonationsDeduction

scope Test_Donations_Negative_Taxable_Base:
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
scope Test_W1_16_Audit_Negative_Deductions_Do_Not_Raise_The_Net_Liability:
  # Wave Gate 2A: los dos agregados de deducciones se acotan en `$0` antes de restarse, igual que en
  # las capas autonómicas, así que un importe negativo fuera de dominio no puede dejar la cuota
  # líquida estatal por encima de la íntegra (ADR 003 §4.1). Sin el acotado saldría $30,200.00. El
  # fuzzing de la Wave Gate 2A encontró este caso con cuota 20.200,00 y agregado −20.000,00.
  definition unit.state_gross_tax equals $20,200.00
  definition unit.article_68_1_and_68_6_deductions equals -$10,000.00
  definition unit.article_68_2_to_68_5_deductions equals -$20,000.00
  definition unit.energy_efficiency_housing_deduction equals $0.00
  definition unit.electric_vehicle_and_charging_point_deduction equals $0.00
  assertion unit.state_net_tax_liability = $20,200.00

scope Test_State_Net_Tax_Liability_Negative_Additional_Deductions_Do_Not_Raise_The_Liability:
  # Wave Gate 2A: los dos sumandos de la DA 50.ª.6 y de la DA 58.ª.5 se acotan en `$0` por
  # separado, así que un importe negativo fuera de dominio de uno de ellos no minora al otro ni
  # eleva la cuota líquida estatal (ADR 003 §4.1). Sin el acotado, −500,00 + 300,00 = −200,00 y la
  # cuota tras las adicionales saldría $1,200.00 en lugar de $700.00.
  definition unit.state_gross_tax equals $1,000.00
  definition unit.article_68_1_and_68_6_deductions equals $0.00
  definition unit.article_68_2_to_68_5_deductions equals $0.00
  definition unit.energy_efficiency_housing_deduction equals -$500.00
  definition unit.electric_vehicle_and_charging_point_deduction equals $300.00
  assertion unit.state_net_tax_liability = $1,000.00
  assertion unit.state_net_tax_liability_after_additional_state_deductions = $700.00
```
