> Using Fiscal_types
> Using State_gross_tax_2025

```catala
#[test]
declaration scope Test_StateGrossTax_GeneralZero_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_GeneralZero_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $0.00
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $0.00)

#[test]
declaration scope Test_StateGrossTax_General12450MinusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_General12450MinusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $12,449.99
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $1,182.75)

#[test]
declaration scope Test_StateGrossTax_General12450_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_General12450_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $12,450.00
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $1,182.75)

#[test]
declaration scope Test_StateGrossTax_General12450PlusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_General12450PlusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $12,450.01
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $1,182.75)

#[test]
declaration scope Test_StateGrossTax_General20200MinusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_General20200MinusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $20,199.99
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $2,112.75)

#[test]
declaration scope Test_StateGrossTax_General20200_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_General20200_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $20,200.00
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $2,112.75)

#[test]
declaration scope Test_StateGrossTax_General20200PlusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_General20200PlusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $20,200.01
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $2,112.75)

#[test]
declaration scope Test_StateGrossTax_General35200MinusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_General35200MinusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $35,199.99
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $4,362.75)

#[test]
declaration scope Test_StateGrossTax_General35200_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_General35200_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $35,200.00
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $4,362.75)

#[test]
declaration scope Test_StateGrossTax_General35200PlusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_General35200PlusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $35,200.01
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $4,362.75)

#[test]
declaration scope Test_StateGrossTax_General60000MinusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_General60000MinusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $59,999.99
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $8,950.75)

#[test]
declaration scope Test_StateGrossTax_General60000_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_General60000_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $60,000.00
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $8,950.75)

#[test]
declaration scope Test_StateGrossTax_General60000PlusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_General60000PlusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $60,000.01
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $8,950.75)

#[test]
declaration scope Test_StateGrossTax_GeneralAt300000_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_GeneralAt300000_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $300,000.00
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $62,950.75)

#[test]
declaration scope Test_StateGrossTax_GeneralBelow300000_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_GeneralBelow300000_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $299,999.99
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $62,950.75)

#[test]
declaration scope Test_StateGrossTax_GeneralAbove300000_Oracle_2025:
  output res content State_gross_tax_2025.StateGeneralScale2025

scope Test_StateGrossTax_GeneralAbove300000_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateGeneralScale2025 with {
      -- general_taxable_base: $300,000.01
      -- state_personal_and_family_allowance: $0.00
      -- minimum_in_general_base: $0.00
      -- food_annuities_to_children: $0.00
      -- children_entitled_to_descendants_allowance: false
    }
  assertion (res.general_base_gross_tax = $62,950.75)

#[test]
declaration scope Test_StateGrossTax_SavingsZero_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_SavingsZero_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $0.00
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $0.00)

#[test]
declaration scope Test_StateGrossTax_Savings6000MinusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_Savings6000MinusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $5,999.99
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $570.00)

#[test]
declaration scope Test_StateGrossTax_Savings6000_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_Savings6000_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $6,000.00
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $570.00)

#[test]
declaration scope Test_StateGrossTax_Savings6000PlusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_Savings6000PlusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $6,000.01
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $570.00)

#[test]
declaration scope Test_StateGrossTax_Savings50000MinusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_Savings50000MinusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $49,999.99
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $5,190.00)

#[test]
declaration scope Test_StateGrossTax_Savings50000_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_Savings50000_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $50,000.00
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $5,190.00)

#[test]
declaration scope Test_StateGrossTax_Savings50000PlusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_Savings50000PlusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $50,000.01
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $5,190.00)

#[test]
declaration scope Test_StateGrossTax_Savings200000MinusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_Savings200000MinusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $199,999.99
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $22,440.00)

#[test]
declaration scope Test_StateGrossTax_Savings200000_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_Savings200000_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $200,000.00
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $22,440.00)

#[test]
declaration scope Test_StateGrossTax_Savings200000PlusCent_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_Savings200000PlusCent_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $200,000.01
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $22,440.00)

#[test]
declaration scope Test_StateGrossTax_SavingsBelow300000_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_SavingsBelow300000_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $299,999.99
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $35,940.00)

#[test]
declaration scope Test_StateGrossTax_SavingsAt300000_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_SavingsAt300000_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $300,000.00
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $35,940.00)

#[test]
declaration scope Test_StateGrossTax_SavingsAbove300000_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_SavingsAbove300000_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $300,000.01
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $35,940.00)

#[test]
declaration scope Test_StateGrossTax_Savings300000Plus1_Oracle_2025:
  output res content State_gross_tax_2025.StateSavingsScale2025

scope Test_StateGrossTax_Savings300000Plus1_Oracle_2025:
  definition res equals
    output of State_gross_tax_2025.StateSavingsScale2025 with {
      -- savings_taxable_base: $300,000.01
      -- minimum_in_savings_base: $0.00
    }
  assertion (res.savings_base_gross_tax = $35,940.00)
```
