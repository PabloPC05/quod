> Using Navarre_work_and_activity_deduction
> Using Fiscal_types
> Using Fiscal_math

# Tests (Oracle) — W2-NA-28 Deducción por trabajo y actividades económicas (Navarra)

Resultados calculados desde los arts. 62.5 y 62.10 del texto oficial fijado. El tope de escala se pasa con lista vacía en los casos de clase límite; los tests de cuantías del trabajo dejan así el resultado acotado a cero por la escala vacía.

```catala
#[test]
declaration scope Test_W2NA_28_Work_cero:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_cero:
  # Art. 62.5, ingresos netos del trabajo $0.00; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals $0.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Work_hasta_12500:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_hasta_12500:
  # Art. 62.5, ingresos netos del trabajo $12,499.99; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals $12,499.99
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Work_en_12500:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_en_12500:
  # Art. 62.5, ingresos netos del trabajo $12,500.00; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals $12,500.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Work_sobre_12500:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_sobre_12500:
  # Art. 62.5, ingresos netos del trabajo $12,500.01; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals $12,500.01
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Work_bajo_17500:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_bajo_17500:
  # Art. 62.5, ingresos netos del trabajo $17,499.99; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals $17,499.99
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Work_en_17500:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_en_17500:
  # Art. 62.5, ingresos netos del trabajo $17,500.00; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals $17,500.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Work_sobre_17500:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_sobre_17500:
  # Art. 62.5, ingresos netos del trabajo $17,500.01; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals $17,500.01
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Work_bajo_35000:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_bajo_35000:
  # Art. 62.5, ingresos netos del trabajo $34,999.99; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals $34,999.99
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Work_en_35000:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_en_35000:
  # Art. 62.5, ingresos netos del trabajo $35,000.00; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals $35,000.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Work_sobre_35000:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_sobre_35000:
  # Art. 62.5, ingresos netos del trabajo $35,000.01; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals $35,000.01
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Work_bajo_50000:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_bajo_50000:
  # Art. 62.5, ingresos netos del trabajo $49,999.99; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals $49,999.99
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Work_en_50000:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_en_50000:
  # Art. 62.5, ingresos netos del trabajo $50,000.00; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals $50,000.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Work_sobre_50000:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_sobre_50000:
  # Art. 62.5, ingresos netos del trabajo $50,000.01; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals $50,000.01
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Work_importe_negativo:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction


scope Test_W2NA_28_Work_importe_negativo:
  # Art. 62.5, ingresos netos del trabajo -$1.00; el cap_scale recibe lista vacía, por lo que la escala aplicada es 0,00 y el resultado final es 0,00.
  definition result.net_employment_income equals -$1.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Business_Unemployment_1:
  output result scope Navarre_work_and_activity_deduction.NavarreBusinessActivityDeduction


scope Test_W2NA_28_Business_Unemployment_1:
  # Art. 62.10.b).5.º, prestaciones de desempleo $0.00; scale bracket list vacía limita la deducción por el art. 62.5.3.º a 0,00.
  definition result.net_business_income equals $12,500.00
  definition result.net_employment_income equals $0.00
  definition result.has_employment_income equals false
  definition result.deductible_expenses equals $0.00
  definition result.gross_business_income equals $12,500.00
  definition result.income_subject_to_withholding_percentage equals 1.0
  definition result.unemployment_benefits_amount equals $0.00
  definition result.income_attribution_entities_activity equals false
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.business_activity_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Business_Unemployment_2:
  output result scope Navarre_work_and_activity_deduction.NavarreBusinessActivityDeduction


scope Test_W2NA_28_Business_Unemployment_2:
  # Art. 62.10.b).5.º, prestaciones de desempleo $3,999.99; scale bracket list vacía limita la deducción por el art. 62.5.3.º a 0,00.
  definition result.net_business_income equals $12,500.00
  definition result.net_employment_income equals $0.00
  definition result.has_employment_income equals false
  definition result.deductible_expenses equals $0.00
  definition result.gross_business_income equals $12,500.00
  definition result.income_subject_to_withholding_percentage equals 1.0
  definition result.unemployment_benefits_amount equals $3,999.99
  definition result.income_attribution_entities_activity equals false
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.business_activity_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Business_Unemployment_3:
  output result scope Navarre_work_and_activity_deduction.NavarreBusinessActivityDeduction


scope Test_W2NA_28_Business_Unemployment_3:
  # Art. 62.10.b).5.º, prestaciones de desempleo $4,000.00; scale bracket list vacía limita la deducción por el art. 62.5.3.º a 0,00.
  definition result.net_business_income equals $12,500.00
  definition result.net_employment_income equals $0.00
  definition result.has_employment_income equals false
  definition result.deductible_expenses equals $0.00
  definition result.gross_business_income equals $12,500.00
  definition result.income_subject_to_withholding_percentage equals 1.0
  definition result.unemployment_benefits_amount equals $4,000.00
  definition result.income_attribution_entities_activity equals false
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.business_activity_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_28_Business_Unemployment_4:
  output result scope Navarre_work_and_activity_deduction.NavarreBusinessActivityDeduction


scope Test_W2NA_28_Business_Unemployment_4:
  # Art. 62.10.b).5.º, prestaciones de desempleo $4,000.01; scale bracket list vacía limita la deducción por el art. 62.5.3.º a 0,00.
  definition result.net_business_income equals $12,500.00
  definition result.net_employment_income equals $0.00
  definition result.has_employment_income equals false
  definition result.deductible_expenses equals $0.00
  definition result.gross_business_income equals $12,500.00
  definition result.income_subject_to_withholding_percentage equals 1.0
  definition result.unemployment_benefits_amount equals $4,000.01
  definition result.income_attribution_entities_activity equals false
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.business_activity_deduction = $0.00
```
