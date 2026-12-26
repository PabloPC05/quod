> Using Navarre_transparency

# Tests de frontera — W2-NA-22

Las fronteras se contrastan en los propios umbrales porcentuales declarados en la ley. Se incluyen entradas monetarias negativas y los campos divisor declarados en la spec a cero.

```catala
#[test]
declaration scope Test_W2NA22_Coder_01_Condiciones_50_75_y_rentas:
  output result scope Navarre_transparency.NavarreTransparencyImputation
scope Test_W2NA22_Coder_01_Condiciones_50_75_y_rentas:
  definition result.article_51_3_i_income equals $0.00
  definition result.foreign_tax_on_distributed_dividends equals $0.00
  definition result.spanish_gross_tax_on_previously_imputed_income equals $0.00
  definition result.tax_paid_in_non_cooperative_jurisdiction equals false
  definition result.ownership_percentage_at_closing equals 50%
  definition result.foreign_tax_paid equals $74.99
  definition result.foreign_tax_under_spanish_rules equals $100.00
  definition result.full_income_imputation_under_article_51_2 equals false
  definition result.article_51_3_income_sum equals $20.00
  definition result.total_entity_taxable_income equals $100.00
  assertion result.imputed_income = $20.00
```

```catala
#[test]
declaration scope Test_W2NA22_Coder_02_Umbral_15_por_ciento:
  output result scope Navarre_transparency.NavarreTransparencyImputation
scope Test_W2NA22_Coder_02_Umbral_15_por_ciento:
  definition result.article_51_3_i_income equals $0.00
  definition result.foreign_tax_on_distributed_dividends equals $0.00
  definition result.spanish_gross_tax_on_previously_imputed_income equals $0.00
  definition result.tax_paid_in_non_cooperative_jurisdiction equals false
  definition result.ownership_percentage_at_closing equals 50%
  definition result.foreign_tax_paid equals $74.99
  definition result.foreign_tax_under_spanish_rules equals $100.00
  definition result.full_income_imputation_under_article_51_2 equals false
  definition result.article_51_3_income_sum equals $14.99
  definition result.total_entity_taxable_income equals $100.00
  assertion result.imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_W2NA22_Coder_03_Renta_relacionada_obligatoria_y_dinero_negativo:
  output result scope Navarre_transparency.NavarreTransparencyImputation
scope Test_W2NA22_Coder_03_Renta_relacionada_obligatoria_y_dinero_negativo:
  definition result.article_51_3_i_income equals $0.00
  definition result.foreign_tax_on_distributed_dividends equals $0.00
  definition result.spanish_gross_tax_on_previously_imputed_income equals $0.00
  definition result.tax_paid_in_non_cooperative_jurisdiction equals false
  definition result.ownership_percentage_at_closing equals 49%
  definition result.foreign_tax_paid equals -$1.00
  definition result.foreign_tax_under_spanish_rules equals $0.00
  definition result.full_income_imputation_under_article_51_2 equals true
  definition result.article_51_3_income_sum equals -$1.00
  definition result.total_entity_taxable_income equals $0.00
  assertion result.imputed_income = $0.00
  assertion result.foreign_tax_deduction_limit = $0.00
```


```catala
#[test]
declaration scope Test_W2NA22_Coder_04_Imputacion_Total_Sin_Medios:
  output result scope Navarre_transparency.NavarreTransparencyImputation
scope Test_W2NA22_Coder_04_Imputacion_Total_Sin_Medios:
  definition result.article_51_3_i_income equals $0.00
  definition result.foreign_tax_on_distributed_dividends equals $0.00
  definition result.spanish_gross_tax_on_previously_imputed_income equals $0.00
  definition result.tax_paid_in_non_cooperative_jurisdiction equals false
  definition result.ownership_percentage_at_closing equals 50%
  definition result.foreign_tax_paid equals $70.00
  definition result.foreign_tax_under_spanish_rules equals $100.00
  definition result.full_income_imputation_under_article_51_2 equals true
  definition result.article_51_3_income_sum equals $20.00
  definition result.total_entity_taxable_income equals $100.00
  assertion result.imputed_income = $100.00
```
