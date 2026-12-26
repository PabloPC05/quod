> Using Bizkaia_descendants_deduction

# Tests (Oracle) — W2-BI-18 Deducciones por descendientes y alimentos en Bizkaia

Cálculos manuales de los artículos 79, 80 y 84 de la Norma Foral 13/2013 fijada en `sources/ccaa/2026/bizkaia/NF-13-2013.md`. El artículo 79 asigna $682.00, $844.00, $1,421.00, $1,680.00 y $2,195.00 según orden; suma $394.00 por cada descendiente menor de seis años. El artículo 80 permite el 15% de lo abonado, limitado al 30% de la cuantía ordinal aplicable.

Los importes $682.00–$2,195.00 son resultados por orden y se verifican con listas de uno a cinco descendientes. No son entradas monetarias del scope; por ello no existe un `u - $0.01 / u / u + $0.01` de entrada para esos importes. Se dejan registrados como duda de frontera de la spec en el cierre. Los umbrales de edad se comprueban en 0, u−1, u y u+1 años.

```catala
#[test]
declaration scope Test_W2BI18_Bizkaia_Ordinal_1:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Ordinal_1:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $682.00
  assertion result.descendants_deduction = $682.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Ordinal_2:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Ordinal_2:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $844.00
  assertion result.descendants_deduction = $1,526.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Ordinal_3:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Ordinal_3:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $1,421.00
  assertion result.descendants_deduction = $2,947.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Ordinal_4:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Ordinal_4:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $1,680.00
  assertion result.descendants_deduction = $4,627.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Ordinal_5:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Ordinal_5:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $2,195.00
  assertion result.descendants_deduction = $6,822.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Age30_zero:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Age30_zero:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 30 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $682.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Age30_below:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Age30_below:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 29 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $682.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Age30_at:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Age30_at:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 30 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $682.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Age30_above:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Age30_above:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 31 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $0.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Age6_zero:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Age6_zero:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 0 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $1,076.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Age6_below:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Age6_below:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 5 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $1,076.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Age6_at:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Age6_at:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 6 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $682.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Age6_above:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Age6_above:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 7 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $682.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Non_CoResident:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Non_CoResident:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: false -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $0.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Income_Above_Minimum_Wage:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Income_Above_Minimum_Wage:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: true -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $0.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Own_Return:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Own_Return:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: true -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $0.00


#[test]
declaration scope Test_W2BI18_Bizkaia_High_Income_Family:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_High_Income_Family:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: true -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $0.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Disability_Over_30:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Disability_Over_30:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 31 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: true -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $682.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Empty_List:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Empty_List:
  definition result.descendants equals []
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendant_ordinal_amount = $0.00
  assertion result.descendants_deduction = $0.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Singleton_Zero_Divisor:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Singleton_Zero_Divisor:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 0
  assertion result.descendant_ordinal_amount = $682.00
  assertion result.descendants_deduction = $682.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Negative_Money:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsDeduction

scope Test_W2BI18_Bizkaia_Negative_Money:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: -$1.00 -- alimony_ordinal_amount: $682.00 }]
  definition result.minimum_wage equals $16,576.00
  definition result.ascendants_sharing_the_deduction equals 1
  assertion result.descendants_deduction = $682.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Percentage:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Percentage:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $1,000.00 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $150.00


#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Cap:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Cap:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $2,000.00 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $204.60


#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_1_zero:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_1_zero:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $0.00

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_1_minus:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_1_minus:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $681.99 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $102.30

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_1_at:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_1_at:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $682.00 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $102.30

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_1_plus:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_1_plus:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $682.01 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $102.30

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_2_zero:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_2_zero:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $844.00 }]
  assertion result.alimony_deduction = $0.00

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_2_minus:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_2_minus:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $843.99 -- alimony_ordinal_amount: $844.00 }]
  assertion result.alimony_deduction = $126.60

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_2_at:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_2_at:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $844.00 -- alimony_ordinal_amount: $844.00 }]
  assertion result.alimony_deduction = $126.60

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_2_plus:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_2_plus:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $844.01 -- alimony_ordinal_amount: $844.00 }]
  assertion result.alimony_deduction = $126.60

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_3_zero:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_3_zero:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $1,421.00 }]
  assertion result.alimony_deduction = $0.00

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_3_minus:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_3_minus:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $1,420.99 -- alimony_ordinal_amount: $1,421.00 }]
  assertion result.alimony_deduction = $213.15

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_3_at:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_3_at:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $1,421.00 -- alimony_ordinal_amount: $1,421.00 }]
  assertion result.alimony_deduction = $213.15

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_3_plus:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_3_plus:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $1,421.01 -- alimony_ordinal_amount: $1,421.00 }]
  assertion result.alimony_deduction = $213.15

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_4_zero:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_4_zero:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $1,680.00 }]
  assertion result.alimony_deduction = $0.00

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_4_minus:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_4_minus:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $1,679.99 -- alimony_ordinal_amount: $1,680.00 }]
  assertion result.alimony_deduction = $252.00

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_4_at:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_4_at:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $1,680.00 -- alimony_ordinal_amount: $1,680.00 }]
  assertion result.alimony_deduction = $252.00

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_4_plus:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_4_plus:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $1,680.01 -- alimony_ordinal_amount: $1,680.00 }]
  assertion result.alimony_deduction = $252.00

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_5_zero:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_5_zero:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $2,195.00 }]
  assertion result.alimony_deduction = $0.00

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_5_minus:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_5_minus:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $2,194.99 -- alimony_ordinal_amount: $2,195.00 }]
  assertion result.alimony_deduction = $329.25

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_5_at:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_5_at:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $2,195.00 -- alimony_ordinal_amount: $2,195.00 }]
  assertion result.alimony_deduction = $329.25

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_5_plus:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_5_plus:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $2,195.01 -- alimony_ordinal_amount: $2,195.00 }]
  assertion result.alimony_deduction = $329.25

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_6_zero:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_6_zero:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $0.00 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $0.00

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_6_minus:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_6_minus:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $393.99 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $59.10

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_6_at:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_6_at:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $394.00 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $59.10

#[test]
declaration scope Test_W2BI18_Bizkaia_Alimony_Amount_6_plus:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction

scope Test_W2BI18_Bizkaia_Alimony_Amount_6_plus:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $394.01 -- alimony_ordinal_amount: $682.00 }]
  assertion result.alimony_deduction = $59.10

```

```catala

#[test]
declaration scope Test_BI18_Alimony_Per_Descendant_Ordinal_Caps_Oracle:
  output result scope Bizkaia_descendants_deduction.BizkaiaDescendantsAlimonyDeduction
scope Test_BI18_Alimony_Per_Descendant_Ordinal_Caps_Oracle:
  definition result.descendants equals [Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 10 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $2,000.00 -- alimony_ordinal_amount: $682.00 }; Bizkaia_descendants_deduction.BizkaiaDescendant { -- age: 12 -- coexists_with_taxpayer: true -- income_above_minimum_wage: false -- files_own_tax_return: false -- generates_disability_deduction: false -- shares_family_unit_with_high_income: false -- alimony_paid: $2,000.00 -- alimony_ordinal_amount: $844.00 }]
  assertion result.alimony_deduction = $457.80
```
