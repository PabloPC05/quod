> Using Navarre_transparency

## `NavarreTransparencyImputation` — artículo 51

Los casos derivan de los requisitos de participación del 50 %, tributación extranjera inferior al
75 %, imputación total si faltan medios, y el umbral del 15 % para rentas del apartado 3. La salida
del límite de deducción se fija en cero en estos casos porque no se introduce impuesto extranjero
efectivamente satisfecho.

```catala
#[test]
declaration scope Test_W2NA22_Navarre_Transparency_At_Fifteen_Percent:
  output result scope Navarre_transparency.NavarreTransparencyImputation

scope Test_W2NA22_Navarre_Transparency_At_Fifteen_Percent:
  definition result.article_51_3_i_income equals $0.00
  definition result.foreign_tax_on_distributed_dividends equals $0.00
  definition result.spanish_gross_tax_on_previously_imputed_income equals $0.00
  definition result.tax_paid_in_non_cooperative_jurisdiction equals false
  definition result.ownership_percentage_at_closing equals 50%
  definition result.foreign_tax_paid equals $0.00
  definition result.foreign_tax_under_spanish_rules equals $100.00
  definition result.full_income_imputation_under_article_51_2 equals false
  definition result.article_51_3_income_sum equals $150.00
  definition result.total_entity_taxable_income equals $1,000.00
  assertion result.imputed_income = $150.00
  assertion result.foreign_tax_deduction_limit = $0.00

#[test]
declaration scope Test_W2NA22_Navarre_Transparency_Below_Fifteen_Percent:
  output result scope Navarre_transparency.NavarreTransparencyImputation

scope Test_W2NA22_Navarre_Transparency_Below_Fifteen_Percent:
  definition result.article_51_3_i_income equals $0.00
  definition result.foreign_tax_on_distributed_dividends equals $0.00
  definition result.spanish_gross_tax_on_previously_imputed_income equals $0.00
  definition result.tax_paid_in_non_cooperative_jurisdiction equals false
  definition result.ownership_percentage_at_closing equals 50%
  definition result.foreign_tax_paid equals $0.00
  definition result.foreign_tax_under_spanish_rules equals $100.00
  definition result.full_income_imputation_under_article_51_2 equals false
  definition result.article_51_3_income_sum equals $149.99
  definition result.total_entity_taxable_income equals $1,000.00
  assertion result.imputed_income = $0.00
  assertion result.foreign_tax_deduction_limit = $0.00

#[test]
declaration scope Test_W2NA22_Navarre_Transparency_Foreign_Tax_At_Seventy_Five_Percent:
  output result scope Navarre_transparency.NavarreTransparencyImputation

scope Test_W2NA22_Navarre_Transparency_Foreign_Tax_At_Seventy_Five_Percent:
  definition result.article_51_3_i_income equals $0.00
  definition result.foreign_tax_on_distributed_dividends equals $0.00
  definition result.spanish_gross_tax_on_previously_imputed_income equals $0.00
  definition result.tax_paid_in_non_cooperative_jurisdiction equals false
  definition result.ownership_percentage_at_closing equals 50%
  definition result.foreign_tax_paid equals $75.00
  definition result.foreign_tax_under_spanish_rules equals $100.00
  definition result.full_income_imputation_under_article_51_2 equals true
  definition result.article_51_3_income_sum equals $1,000.00
  definition result.total_entity_taxable_income equals $1,000.00
  assertion result.imputed_income = $0.00
  assertion result.foreign_tax_deduction_limit = $0.00

#[test]
declaration scope Test_W2NA22_Navarre_Transparency_No_Means_Imputes_Total:
  output result scope Navarre_transparency.NavarreTransparencyImputation

scope Test_W2NA22_Navarre_Transparency_No_Means_Imputes_Total:
  definition result.article_51_3_i_income equals $0.00
  definition result.foreign_tax_on_distributed_dividends equals $0.00
  definition result.spanish_gross_tax_on_previously_imputed_income equals $0.00
  definition result.tax_paid_in_non_cooperative_jurisdiction equals false
  definition result.ownership_percentage_at_closing equals 50%
  definition result.foreign_tax_paid equals $0.00
  definition result.foreign_tax_under_spanish_rules equals $100.00
  definition result.full_income_imputation_under_article_51_2 equals true
  definition result.article_51_3_income_sum equals $100.00
  definition result.total_entity_taxable_income equals $1,000.00
  assertion result.imputed_income = $1,000.00
  assertion result.foreign_tax_deduction_limit = $0.00

#[test]
declaration scope Test_W2NA22_Navarre_Transparency_Zero_Denominators:
  output result scope Navarre_transparency.NavarreTransparencyImputation

scope Test_W2NA22_Navarre_Transparency_Zero_Denominators:
  definition result.article_51_3_i_income equals $0.00
  definition result.foreign_tax_on_distributed_dividends equals $0.00
  definition result.spanish_gross_tax_on_previously_imputed_income equals $0.00
  definition result.tax_paid_in_non_cooperative_jurisdiction equals false
  definition result.ownership_percentage_at_closing equals 50%
  definition result.foreign_tax_paid equals $0.00
  definition result.foreign_tax_under_spanish_rules equals $0.00
  definition result.full_income_imputation_under_article_51_2 equals false
  definition result.article_51_3_income_sum equals $0.00
  definition result.total_entity_taxable_income equals $0.00
  assertion result.imputed_income = $0.00
  assertion result.foreign_tax_deduction_limit = $0.00

#[test]
declaration scope Test_W2NA22_Navarre_Transparency_Negative_Income:
  output result scope Navarre_transparency.NavarreTransparencyImputation

scope Test_W2NA22_Navarre_Transparency_Negative_Income:
  definition result.article_51_3_i_income equals $0.00
  definition result.foreign_tax_on_distributed_dividends equals $0.00
  definition result.spanish_gross_tax_on_previously_imputed_income equals $0.00
  definition result.tax_paid_in_non_cooperative_jurisdiction equals false
  definition result.ownership_percentage_at_closing equals 50%
  definition result.foreign_tax_paid equals -$10.00
  definition result.foreign_tax_under_spanish_rules equals $100.00
  definition result.full_income_imputation_under_article_51_2 equals false
  definition result.article_51_3_income_sum equals -$10.00
  definition result.total_entity_taxable_income equals $1,000.00
  assertion result.imputed_income = $0.00
  assertion result.foreign_tax_deduction_limit = $0.00
```
