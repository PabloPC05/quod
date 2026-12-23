> Using BalearicIslands_care_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-IB-11 Deducción por conciliación de descendientes o acogidos menores
# de seis años y por gastos de personas mayores de 65 años o con discapacidad (Illes Balears)

**Oracle ciego.** Ningún valor esperado de este fichero sale de una ejecución del módulo: todos
están deducidos a mano del texto legal fijado, con la aritmética escrita al lado de cada caso
(`AGENTS.md` §2, fila 4, y §5.2). La puerta de este fichero es `clerk typecheck` contra la
`catala-metadata` congelada; el `clerk test` del módulo se corre después, en el cruce ciego de
`scripts/cross_check_wave2.py`, y se anota en el cierre JSON del ticket. Si un caso falla, el
hallazgo es que la implementación o la especificación congelada no reproducen el BOE, y se escala
sin tocar la cifra del caso.

## 0. Texto fijado y contrato

Norma fijada: `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (BOE-A-2014-6925, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), artículo 6 bis en las líneas 622-659 y artículo
6 quinquies en las líneas 760-791. La interfaz que se prueba es la `catala-metadata` congelada por
el Planner en `docs/wave2_backlog/illes_balears.json`, huella
`83fc2a86343cbba7899f518c23f081059ae51a8e19161b32645437d8edb913c0`.

Los dos preceptos se citan aquí por sus apartados; el texto literal está en `sources/` y no se
reproduce en este fichero para no duplicar la fuente (el módulo es quien lo copia byte a byte).

| Precepto | Magnitud del texto | Entrada del `scope` |
| :--- | :--- | :--- |
| 6 bis.1 | «una deducción del 40 %, con un límite de 660 euros» | `childcare_expenses`, 40 % y tope 660,00 |
| 6 bis.5 | «el límite máximo de la deducción se tiene que prorratear por la suma del número de días» | `days_under_six` / `period_days` sobre el tope |
| 6 bis.4 | «se tiene que prorratear entre ellos por partes iguales» | divide la deducción: `taxpayers_sharing_deduction` |
| 6 bis.6 | «menor de 36 años», «grado de discapacidad igual o superior al 33 %», «mínimo por discapacidad», familia del art. 6 de la Ley 8/2018 o monoparental del 7.7, «un mínimo de 183 días» | `taxpayer_birth_date`, `accrual_date`, `disability_level`, `entitled_to_disability_allowance`, `large_family_*`, `self_employment_days_in_period` |
| 6 bis.6, párrafo 1.º | «se puede deducir el 50 % …, con un máximo de 900 euros anuales» | tramo del 50 % y tope 900,00 |
| 6 bis.2.b) y 6 bis.6, párrafo 2.º | 33.000 / 52.800 euros, «se incrementarán un 20 %», «un 30 %» en categoría especial | `general_tax_base` + `savings_tax_base` contra el límite de la modalidad |
| 6 bis.2.a), 2.c) y 3 | rentas del trabajo o de actividades económicas, medio de pago, alta del empleado del hogar | tres booleanos |
| 6 quinquies.1 | «el 40 %, con un límite de 660 euros» por persona («a cada uno de los ascendientes») | `care_recipients` |
| 6 quinquies.5 | «se prorrateará entre los contribuyentes por partes iguales» | divide la deducción de cada persona |
| 6 quinquies.2.a) | 33.000 / 52.800 euros, sin incremento por familia | `general_tax_base` + `savings_tax_base` |

Dos lecturas del ADR 006 §18 gobiernan la aritmética y se aplican en todos los casos:

1. **El prorrateo reparte la deducción, no el límite.** Cada persona da
   `min(40 % x gasto; 660)` entre los contribuyentes que la comparten; y en el art. 6 bis la
   deducción es `min(porcentaje x gasto; limite x dias / dias del año) / contribuyentes`.
2. **Un solo redondeo por resultado legal** (`AGENTS.md` §5.4 y ADR 003 §3.d.1): la cadena se
   arrastra en `decimal` y se convierte a `money` una vez, al céntimo más próximo y mitad al alza
   (ADR 003 §3.d.2: no se trunca salvo el art. 80.2 LIRPF). Por eso `X / 3` vale lo que el cociente
   exacto, no lo que su truncamiento.

## 1. Artículo 6 bis: regla general del 40 % y tope de 660,00 por año

El apartado 1 fija el 40 % del importe anual satisfecho con un límite de 660 euros. El suelo
de 0,00 y el tope se aplican sobre la cadena en `decimal` antes de dividir por contribuyentes.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Regla_General_40_Por_Ciento:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Regla_General_40_Por_Ciento:
  # 40 % x 1.000,00 = 400,00, por debajo del tope de 660,00; un contribuyente.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tope_660_Exacto:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tope_660_Exacto:
  # 40 % x 1.650,00 = 660,00, exactamente el tope (no lo excede).
  definition result.childcare_expenses equals $1,650.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $660.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tope_660_Atado:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tope_660_Atado:
  # 40 % x 2.000,00 = 800,00, topado en 660,00.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $660.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tope_660_No_Alcanzado:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tope_660_No_Alcanzado:
  # 40 % x 1.649,00 = 659,60, un céntimo de gasto por debajo del tope.
  definition result.childcare_expenses equals $1,649.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $659.60
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Producto_40_Por_Ciento_Sobre_900_01:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Producto_40_Por_Ciento_Sobre_900_01:
  # 40 % x 900,01 = 360,004 -> 360,00 (un solo redondeo al céntimo).
  definition result.childcare_expenses equals $900.01
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $360.00
```

Valores de este bloque:

| Caso | Cálculo a mano desde el BOE | Esperado |
| :--- | :--- | :--- |
| `Bis_Regla_General_40_Por_Ciento` | 40 % x 1.000,00 = 400,00, por debajo del tope de 660,00; un contribuyente. | $400.00 |
| `Bis_Tope_660_Exacto` | 40 % x 1.650,00 = 660,00, exactamente el tope (no lo excede). | $660.00 |
| `Bis_Tope_660_Atado` | 40 % x 2.000,00 = 800,00, topado en 660,00. | $660.00 |
| `Bis_Tope_660_No_Alcanzado` | 40 % x 1.649,00 = 659,60, un céntimo de gasto por debajo del tope. | $659.60 |
| `Bis_Producto_40_Por_Ciento_Sobre_900_01` | 40 % x 900,01 = 360,004 -> 360,00 (un solo redondeo al céntimo). | $360.00 |

## 2. Artículo 6 bis.6: el tramo del 50 % con máximo de 900,00

El apartado 6 declara cinco circunstancias alternativas que elevan la deducción al 50 % con un
máximo de 900 euros anuales. Cada caso de este bloque activa **una sola** circunstancia, para
que el fallo señale cuál falla. La edad se computa en años cumplidos a la fecha de devengo
(ADR 002 y ADR 003 §1.3: `completed_age < 36`).

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Menor_De_36_Anios_35_Cumplidos:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Menor_De_36_Anios_35_Cumplidos:
  # Nacido el 01-01-1991, devengo 31-12-2026: 35 años cumplidos < 36 -> tramo del 50 %.
  # 50 % x 1.000,00 = 500,00, por debajo del tope de 900,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Cumple_36_Anios_El_Dia_Del_Devengo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Cumple_36_Anios_El_Dia_Del_Devengo:
  # Nacido el 31-12-1990, devengo 31-12-2026: cumple 36 ese mismo día (ADR 003 §1.3),
  # luego no es «menor de 36 años» -> 40 % x 1.000,00 = 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Edad_37_Anios_Fin_De_Mes:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Edad_37_Anios_Fin_De_Mes:
  # Nacido el 30-06-1989, devengo 30-06-2026: 37 años -> 40 % x 1.000,00 = 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1989-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Discapacidad_Entre_33_Y_65:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Discapacidad_Entre_33_Y_65:
  # Grado reconocido entre el 33 % y el 65 % -> tramo del 50 %: 50 % x 1.000,00 = 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals Between33And65
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Discapacidad_Al_Menos_65:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Discapacidad_Al_Menos_65:
  # Grado reconocido del 65 % o superior -> 50 % x 1.000,00 = 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals AtLeast65
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Minimo_Por_Discapacidad_Reconocido:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Minimo_Por_Discapacidad_Reconocido:
  # Derecho al mínimo por discapacidad de ascendientes o descendientes -> 50 % x 1.000,00 = 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Autonomo_182_Dias:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Autonomo_182_Dias:
  # Alta como autónomo 182 días < 183 -> no habilita el tramo: 40 % x 1.000,00 = 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 182
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Autonomo_183_Dias:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Autonomo_183_Dias:
  # «un mínimo de 183 días»: 183 días sí habilita -> 50 % x 1.000,00 = 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 183
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Autonomo_184_Dias:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Autonomo_184_Dias:
  # 184 días > 183 -> 50 % x 1.000,00 = 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 184
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tope_900_Justo_Por_Debajo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tope_900_Justo_Por_Debajo:
  # 50 % x 1.799,98 = 899,99, un céntimo por debajo del tope del tramo.
  definition result.childcare_expenses equals $1,799.98
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $899.99
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tope_900_Exacto:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tope_900_Exacto:
  # 50 % x 1.800,00 = 900,00, exactamente el máximo del apartado 6.
  definition result.childcare_expenses equals $1,800.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tope_900_Justo_Por_Encima:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tope_900_Justo_Por_Encima:
  # 50 % x 1.800,02 = 900,01 -> topado en 900,00.
  definition result.childcare_expenses equals $1,800.02
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Sin_Tope_En_660_Justo_Por_Debajo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Sin_Tope_En_660_Justo_Por_Debajo:
  # En el tramo del 50 % el tope es 900,00, no 660,00: 50 % x 1.319,98 = 659,99.
  definition result.childcare_expenses equals $1,319.98
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $659.99
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Sin_Tope_En_660_Exacto:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Sin_Tope_En_660_Exacto:
  # 50 % x 1.320,00 = 660,00: el importe del tope general no ata en el tramo del 50 %.
  definition result.childcare_expenses equals $1,320.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $660.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Sin_Tope_En_660_Justo_Por_Encima:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Sin_Tope_En_660_Justo_Por_Encima:
  # 50 % x 1.320,02 = 660,01: por encima del tope general y por debajo del del tramo.
  definition result.childcare_expenses equals $1,320.02
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $660.01
```

Valores de este bloque:

| Caso | Cálculo a mano desde el BOE | Esperado |
| :--- | :--- | :--- |
| `Bis_Menor_De_36_Anios_35_Cumplidos` | Nacido el 01-01-1991, devengo 31-12-2026: 35 años cumplidos < 36 -> tramo del 50 %. 50 % x 1.000,00 = 500,00, por debajo del tope de 900,00. | $500.00 |
| `Bis_Cumple_36_Anios_El_Dia_Del_Devengo` | Nacido el 31-12-1990, devengo 31-12-2026: cumple 36 ese mismo día (ADR 003 §1.3), luego no es «menor de 36 años» -> 40 % x 1.000,00 = 400,00. | $400.00 |
| `Bis_Edad_37_Anios_Fin_De_Mes` | Nacido el 30-06-1989, devengo 30-06-2026: 37 años -> 40 % x 1.000,00 = 400,00. | $400.00 |
| `Bis_Discapacidad_Entre_33_Y_65` | Grado reconocido entre el 33 % y el 65 % -> tramo del 50 %: 50 % x 1.000,00 = 500,00. | $500.00 |
| `Bis_Discapacidad_Al_Menos_65` | Grado reconocido del 65 % o superior -> 50 % x 1.000,00 = 500,00. | $500.00 |
| `Bis_Minimo_Por_Discapacidad_Reconocido` | Derecho al mínimo por discapacidad de ascendientes o descendientes -> 50 % x 1.000,00 = 500,00. | $500.00 |
| `Bis_Autonomo_182_Dias` | Alta como autónomo 182 días < 183 -> no habilita el tramo: 40 % x 1.000,00 = 400,00. | $400.00 |
| `Bis_Autonomo_183_Dias` | «un mínimo de 183 días»: 183 días sí habilita -> 50 % x 1.000,00 = 500,00. | $500.00 |
| `Bis_Autonomo_184_Dias` | 184 días > 183 -> 50 % x 1.000,00 = 500,00. | $500.00 |
| `Bis_Tope_900_Justo_Por_Debajo` | 50 % x 1.799,98 = 899,99, un céntimo por debajo del tope del tramo. | $899.99 |
| `Bis_Tope_900_Exacto` | 50 % x 1.800,00 = 900,00, exactamente el máximo del apartado 6. | $900.00 |
| `Bis_Tope_900_Justo_Por_Encima` | 50 % x 1.800,02 = 900,01 -> topado en 900,00. | $900.00 |
| `Bis_Sin_Tope_En_660_Justo_Por_Debajo` | En el tramo del 50 % el tope es 900,00, no 660,00: 50 % x 1.319,98 = 659,99. | $659.99 |
| `Bis_Sin_Tope_En_660_Exacto` | 50 % x 1.320,00 = 660,00: el importe del tope general no ata en el tramo del 50 %. | $660.00 |
| `Bis_Sin_Tope_En_660_Justo_Por_Encima` | 50 % x 1.320,02 = 660,01: por encima del tope general y por debajo del del tramo. | $660.01 |

## 3. Artículo 6 bis.2.b) y párrafo segundo del 6: el límite de renta

«no supere» es `<=` (ADR 003 §1.1), de modo que el importe exacto del umbral conserva el
derecho y un céntimo más lo pierde. La base imponible total es la suma de la parte general y la
del ahorro (casillas [0435] y [0460] del modelo 100).

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_Justo_Por_Debajo_33k:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_Justo_Por_Debajo_33k:
  # Base imponible total 32.999,99 <= 33.000,00 -> cumple: 40 % x 1.000,00 = 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_En_33k:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_En_33k:
  # «no supere» es <= (ADR 003 §1.1): 33.000,00 cumple -> 40 % x 1.000,00 = 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_Justo_Por_Encima_33k:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_Justo_Por_Encima_33k:
  # 33.000,01 supera el límite individual -> sin derecho: 0,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_Suma_En_33k:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_Suma_En_33k:
  # General 20.000,00 + ahorro 13.000,00 = 33.000,00, la base imponible total del art. 6 bis.2.b).
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_Suma_Justo_Por_Encima_33k:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_Suma_Justo_Por_Encima_33k:
  # General 20.000,00 + ahorro 13.000,01 = 33.000,01 -> sin derecho: 0,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Conjunta_Justo_Por_Debajo_52800:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Conjunta_Justo_Por_Debajo_52800:
  # Conjunta 52.799,99 <= 52.800,00 -> cumple: 40 % x 1.000,00 = 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Conjunta_En_52800:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Conjunta_En_52800:
  # 52.800,00 no supera el límite conjunto -> 40 % x 1.000,00 = 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Conjunta_Justo_Por_Encima_52800:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Conjunta_Justo_Por_Encima_52800:
  # 52.800,01 supera el límite conjunto -> 0,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_40k_Sin_Familia:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_40k_Sin_Familia:
  # 40.000,00 en individual y sin familia numerosa ni monoparental: no hay incremento del 20 %.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_39600_Sin_Familia:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Renta_Individual_39600_Sin_Familia:
  # 39.600,00 solo es límite con familia: sin la marca, el límite sigue siendo 33.000,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $39,600.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

Valores de este bloque:

| Caso | Cálculo a mano desde el BOE | Esperado |
| :--- | :--- | :--- |
| `Bis_Renta_Individual_Justo_Por_Debajo_33k` | Base imponible total 32.999,99 <= 33.000,00 -> cumple: 40 % x 1.000,00 = 400,00. | $400.00 |
| `Bis_Renta_Individual_En_33k` | «no supere» es <= (ADR 003 §1.1): 33.000,00 cumple -> 40 % x 1.000,00 = 400,00. | $400.00 |
| `Bis_Renta_Individual_Justo_Por_Encima_33k` | 33.000,01 supera el límite individual -> sin derecho: 0,00. | $0.00 |
| `Bis_Renta_Individual_Suma_En_33k` | General 20.000,00 + ahorro 13.000,00 = 33.000,00, la base imponible total del art. 6 bis.2.b). | $400.00 |
| `Bis_Renta_Individual_Suma_Justo_Por_Encima_33k` | General 20.000,00 + ahorro 13.000,01 = 33.000,01 -> sin derecho: 0,00. | $0.00 |
| `Bis_Renta_Conjunta_Justo_Por_Debajo_52800` | Conjunta 52.799,99 <= 52.800,00 -> cumple: 40 % x 1.000,00 = 400,00. | $400.00 |
| `Bis_Renta_Conjunta_En_52800` | 52.800,00 no supera el límite conjunto -> 40 % x 1.000,00 = 400,00. | $400.00 |
| `Bis_Renta_Conjunta_Justo_Por_Encima_52800` | 52.800,01 supera el límite conjunto -> 0,00. | $0.00 |
| `Bis_Renta_Individual_40k_Sin_Familia` | 40.000,00 en individual y sin familia numerosa ni monoparental: no hay incremento del 20 %. | $0.00 |
| `Bis_Renta_Individual_39600_Sin_Familia` | 39.600,00 solo es límite con familia: sin la marca, el límite sigue siendo 33.000,00. | $0.00 |

## 4. Artículo 6 bis.6, párrafo segundo: los incrementos por familia numerosa o monoparental

El 20 % se aplica sobre los dos límites de la letra b) del apartado 2 y el 30 % solo a la
categoría especial: 33.000 x 1,2 = 39.600, 33.000 x 1,3 = 42.900, 52.800 x 1,2 = 63.360 y
52.800 x 1,3 = 68.640. La misma marca que eleva el límite es una de las circunstancias del
apartado 6, así que estos casos van por el tramo del 50 %.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_General_Individual_Justo_Por_Debajo_39600:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_General_Individual_Justo_Por_Debajo_39600:
  # 33.000,00 x 1,2 = 39.600,00; 39.599,99 cumple. Familia numerosa -> tramo del 50 %:
  # 50 % x 1.000,00 = 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $39,599.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_General_Individual_En_39600:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_General_Individual_En_39600:
  # 39.600,00 no supera el límite incrementado un 20 % -> 50 % x 1.000,00 = 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $39,600.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_General_Individual_Justo_Por_Encima_39600:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_General_Individual_Justo_Por_Encima_39600:
  # 39.600,01 supera el límite del 20 % -> 0,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $39,600.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_Especial_Individual_Justo_Por_Debajo_42900:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_Especial_Individual_Justo_Por_Debajo_42900:
  # 33.000,00 x 1,3 = 42.900,00; 42.899,99 cumple -> 50 % x 1.000,00 = 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $42,899.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_Especial_Individual_En_42900:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_Especial_Individual_En_42900:
  # 42.900,00 no supera el límite del 30 % -> 50 % x 1.000,00 = 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $42,900.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_Especial_Individual_Justo_Por_Encima_42900:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_Especial_Individual_Justo_Por_Encima_42900:
  # 42.900,01 supera el límite del 30 % -> 0,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $42,900.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_General_Conjunta_Justo_Por_Debajo_63360:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_General_Conjunta_Justo_Por_Debajo_63360:
  # 52.800,00 x 1,2 = 63.360,00; 63.359,99 cumple en conjunta -> 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $63,359.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_General_Conjunta_En_63360:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_General_Conjunta_En_63360:
  # 63.360,00 no supera el límite conjunto incrementado un 20 % -> 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $63,360.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_General_Conjunta_Justo_Por_Encima_63360:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_General_Conjunta_Justo_Por_Encima_63360:
  # 63.360,01 supera el límite -> 0,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $63,360.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_Especial_Conjunta_Justo_Por_Debajo_68640:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_Especial_Conjunta_Justo_Por_Debajo_68640:
  # 52.800,00 x 1,3 = 68.640,00; 68.639,99 cumple -> 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $68,639.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_Especial_Conjunta_En_68640:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_Especial_Conjunta_En_68640:
  # 68.640,00 no supera el límite conjunto incrementado un 30 % -> 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $68,640.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_Especial_Conjunta_Justo_Por_Encima_68640:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Familia_Especial_Conjunta_Justo_Por_Encima_68640:
  # 68.640,01 supera el límite -> 0,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $68,640.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $0.00
```

Valores de este bloque:

| Caso | Cálculo a mano desde el BOE | Esperado |
| :--- | :--- | :--- |
| `Bis_Familia_General_Individual_Justo_Por_Debajo_39600` | 33.000,00 x 1,2 = 39.600,00; 39.599,99 cumple. Familia numerosa -> tramo del 50 %: 50 % x 1.000,00 = 500,00. | $500.00 |
| `Bis_Familia_General_Individual_En_39600` | 39.600,00 no supera el límite incrementado un 20 % -> 50 % x 1.000,00 = 500,00. | $500.00 |
| `Bis_Familia_General_Individual_Justo_Por_Encima_39600` | 39.600,01 supera el límite del 20 % -> 0,00. | $0.00 |
| `Bis_Familia_Especial_Individual_Justo_Por_Debajo_42900` | 33.000,00 x 1,3 = 42.900,00; 42.899,99 cumple -> 50 % x 1.000,00 = 500,00. | $500.00 |
| `Bis_Familia_Especial_Individual_En_42900` | 42.900,00 no supera el límite del 30 % -> 50 % x 1.000,00 = 500,00. | $500.00 |
| `Bis_Familia_Especial_Individual_Justo_Por_Encima_42900` | 42.900,01 supera el límite del 30 % -> 0,00. | $0.00 |
| `Bis_Familia_General_Conjunta_Justo_Por_Debajo_63360` | 52.800,00 x 1,2 = 63.360,00; 63.359,99 cumple en conjunta -> 500,00. | $500.00 |
| `Bis_Familia_General_Conjunta_En_63360` | 63.360,00 no supera el límite conjunto incrementado un 20 % -> 500,00. | $500.00 |
| `Bis_Familia_General_Conjunta_Justo_Por_Encima_63360` | 63.360,01 supera el límite -> 0,00. | $0.00 |
| `Bis_Familia_Especial_Conjunta_Justo_Por_Debajo_68640` | 52.800,00 x 1,3 = 68.640,00; 68.639,99 cumple -> 500,00. | $500.00 |
| `Bis_Familia_Especial_Conjunta_En_68640` | 68.640,00 no supera el límite conjunto incrementado un 30 % -> 500,00. | $500.00 |
| `Bis_Familia_Especial_Conjunta_Justo_Por_Encima_68640` | 68.640,01 supera el límite -> 0,00. | $0.00 |

## 5. Artículo 6 bis.5: el prorrateo del límite máximo por días

El tope se multiplica por los días en que los descendientes fueron menores de seis años y se
divide por los días del año natural del prorrateo (365, o 366 en bisiesto). La columna de días
es la única medida del umbral de «6 años» en esta interfaz: el llamador la cuenta con
`completed_age < 6` a cada fecha (ADR 003 §1.3), de modo que 0 días es el extremo inferior y
366 de 366 el superior.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Prorrateo_200_De_365:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Prorrateo_200_De_365:
  # Tope prorrateado 660,00 x 200 / 365 = 361,6438356... -> 361,64; el gasto (800,00
  # del 40 %) lo supera, luego ata el tope prorrateado.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 200
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $361.64
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Prorrateo_364_De_365:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Prorrateo_364_De_365:
  # 660,00 x 364 / 365 = 658,1917808... -> 658,19.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 364
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $658.19
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Prorrateo_183_De_366_Bisiesto:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Prorrateo_183_De_366_Bisiesto:
  # Año bisiesto: 660,00 x 183 / 366 = 330,00 exactos. Nacido el 29-02-1988 y devengo
  # el 29-02-2024: cumple 36 años, luego 40 %.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 183
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2024-02-29|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Ejercicio_Completo_366_Bisiesto:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Ejercicio_Completo_366_Bisiesto:
  # 366 de 366 días: 660,00 x 366 / 366 = 660,00 completo. Nacido el 29-02-1988.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 366
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2024-02-29|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $660.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Ningun_Dia_Menor_De_Seis:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Ningun_Dia_Menor_De_Seis:
  # Ningún descendiente menor de seis años ningún día: tope 660,00 x 0 / 365 = 0,00.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 0
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Un_Solo_Dia_Menor_De_Seis:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Un_Solo_Dia_Menor_De_Seis:
  # Un día: 660,00 x 1 / 365 = 1,8082191... -> 1,81.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 1
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $1.81
```

Valores de este bloque:

| Caso | Cálculo a mano desde el BOE | Esperado |
| :--- | :--- | :--- |
| `Bis_Prorrateo_200_De_365` | Tope prorrateado 660,00 x 200 / 365 = 361,6438356... -> 361,64; el gasto (800,00 del 40 %) lo supera, luego ata el tope prorrateado. | $361.64 |
| `Bis_Prorrateo_364_De_365` | 660,00 x 364 / 365 = 658,1917808... -> 658,19. | $658.19 |
| `Bis_Prorrateo_183_De_366_Bisiesto` | Año bisiesto: 660,00 x 183 / 366 = 330,00 exactos. Nacido el 29-02-1988 y devengo el 29-02-2024: cumple 36 años, luego 40 %. | $330.00 |
| `Bis_Ejercicio_Completo_366_Bisiesto` | 366 de 366 días: 660,00 x 366 / 366 = 660,00 completo. Nacido el 29-02-1988. | $660.00 |
| `Bis_Ningun_Dia_Menor_De_Seis` | Ningún descendiente menor de seis años ningún día: tope 660,00 x 0 / 365 = 0,00. | $0.00 |
| `Bis_Un_Solo_Dia_Menor_De_Seis` | Un día: 660,00 x 1 / 365 = 1,8082191... -> 1,81. | $1.81 |

## 6. Artículo 6 bis.4: el prorrateo entre contribuyentes

«se tiene que prorratear entre ellos por partes iguales» reparte la deducción ya topada, no el
tope: `min(porcentaje x gasto; tope) / contribuyentes` (ADR 006 §18). Los tres casos de control
del ADR están aquí.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Dos_Contribuyentes_Sin_Tope:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Dos_Contribuyentes_Sin_Tope:
  # Caso de control del ADR 006 §18: 40 años (nacido el 30-06-1986, devengo 30-06-2026),
  # min(40 % x 1.000,00; 660,00) / 2 = 400,00 / 2 = 200,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.taxpayer_birth_date equals |1986-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Dos_Contribuyentes_Tope_Atado:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Dos_Contribuyentes_Tope_Atado:
  # Caso de control del ADR 006 §18: 660,00 / 2 = 330,00 (no 660,00).
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tres_Contribuyentes_Sin_Tope:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tres_Contribuyentes_Sin_Tope:
  # 400,00 / 3 = 133,3333... -> 133,33.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $133.33
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tres_Contribuyentes_Tope_Atado:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tres_Contribuyentes_Tope_Atado:
  # 660,00 / 3 = 220,00.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Siete_Contribuyentes_Sin_Tope:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Siete_Contribuyentes_Sin_Tope:
  # 400,00 / 7 = 57,1428571... -> 57,14.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 7
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $57.14
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Siete_Contribuyentes_Tope_Atado:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Siete_Contribuyentes_Tope_Atado:
  # 660,00 / 7 = 94,2857142... -> 94,29.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 7
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $94.29
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tres_Contribuyentes_Tope_Prorrateado_Por_Dias:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Tres_Contribuyentes_Tope_Prorrateado_Por_Dias:
  # Tope por días 660,00 x 200 / 365 = 361,6438...; / 3 = 120,5479... -> 120,55.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 200
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $120.55
```

Valores de este bloque:

| Caso | Cálculo a mano desde el BOE | Esperado |
| :--- | :--- | :--- |
| `Bis_Dos_Contribuyentes_Sin_Tope` | Caso de control del ADR 006 §18: 40 años (nacido el 30-06-1986, devengo 30-06-2026), min(40 % x 1.000,00; 660,00) / 2 = 400,00 / 2 = 200,00. | $200.00 |
| `Bis_Dos_Contribuyentes_Tope_Atado` | Caso de control del ADR 006 §18: 660,00 / 2 = 330,00 (no 660,00). | $330.00 |
| `Bis_Tres_Contribuyentes_Sin_Tope` | 400,00 / 3 = 133,3333... -> 133,33. | $133.33 |
| `Bis_Tres_Contribuyentes_Tope_Atado` | 660,00 / 3 = 220,00. | $220.00 |
| `Bis_Siete_Contribuyentes_Sin_Tope` | 400,00 / 7 = 57,1428571... -> 57,14. | $57.14 |
| `Bis_Siete_Contribuyentes_Tope_Atado` | 660,00 / 7 = 94,2857142... -> 94,29. | $94.29 |
| `Bis_Tres_Contribuyentes_Tope_Prorrateado_Por_Dias` | Tope por días 660,00 x 200 / 365 = 361,6438...; / 3 = 120,5479... -> 120,55. | $120.55 |

## 7. Artículo 6 bis: divisores a cero, importes negativos y requisitos

Los tres divisores del ticket (`period_days`, `taxpayers_sharing_deduction` y el recuento de
días) y el suelo de 0,00 se prueban con un valor literal a cero o negativo. Los requisitos de
los apartados 2 y 3 son puertas independientes: si cualquiera falla no hay deducción.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Divisor_Cero_Contribuyentes:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Divisor_Cero_Contribuyentes:
  # Divisor 0: la spec lo declara imposible (precondición entero >= 1) y el módulo lo
  # blinda con 1: min(400,00; 660,00) / max(0, 1) = 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 0
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Divisor_Cero_Dias_Del_Periodo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Divisor_Cero_Dias_Del_Periodo:
  # Días del período 0: el tope prorrateado 660,00 x 0 / max(0, 1) = 0,00, sin dividir por cero.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 0
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Gasto_Negativo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Gasto_Negativo:
  # Gasto -100,00: 40 % x (-100,00) = -40,00 -> suelo 0,00 (ADR 003 §4.1).
  definition result.childcare_expenses equals -$100.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Base_Imponible_Negativa:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Base_Imponible_Negativa:
  # Base imponible total -1.000,00 no supera el límite de 33.000,00 -> 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Requisito_Rentas_Del_Trabajo_Incompleto:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Requisito_Rentas_Del_Trabajo_Incompleto:
  # Art. 6 bis.2.a) incumplido (ni cuenta ajena ni propia) -> 0,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals false
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Requisito_Medio_De_Pago_Incompleto:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Requisito_Medio_De_Pago_Incompleto:
  # Art. 6 bis.2.c) incumplido (pago no admitido) -> 0,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals false
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Requisito_Alta_Empleado_Hogar_Incompleto:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Requisito_Alta_Empleado_Hogar_Incompleto:
  # Art. 6 bis.3 incumplido (empleado del hogar sin alta) -> 0,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

Valores de este bloque:

| Caso | Cálculo a mano desde el BOE | Esperado |
| :--- | :--- | :--- |
| `Bis_Divisor_Cero_Contribuyentes` | Divisor 0: la spec lo declara imposible (precondición entero >= 1) y el módulo lo blinda con 1: min(400,00; 660,00) / max(0, 1) = 400,00. | $400.00 |
| `Bis_Divisor_Cero_Dias_Del_Periodo` | Días del período 0: el tope prorrateado 660,00 x 0 / max(0, 1) = 0,00, sin dividir por cero. | $0.00 |
| `Bis_Gasto_Negativo` | Gasto -100,00: 40 % x (-100,00) = -40,00 -> suelo 0,00 (ADR 003 §4.1). | $0.00 |
| `Bis_Base_Imponible_Negativa` | Base imponible total -1.000,00 no supera el límite de 33.000,00 -> 400,00. | $400.00 |
| `Bis_Requisito_Rentas_Del_Trabajo_Incompleto` | Art. 6 bis.2.a) incumplido (ni cuenta ajena ni propia) -> 0,00. | $0.00 |
| `Bis_Requisito_Medio_De_Pago_Incompleto` | Art. 6 bis.2.c) incumplido (pago no admitido) -> 0,00. | $0.00 |
| `Bis_Requisito_Alta_Empleado_Hogar_Incompleto` | Art. 6 bis.3 incumplido (empleado del hogar sin alta) -> 0,00. | $0.00 |

## 8. Artículo 6 quinquies: regla general del 40 % con tope de 660,00 por persona

El apartado 1 da la deducción por los servicios prestados «al contribuyente o a cada uno de los
ascendientes», de modo que el tope de 660 euros se aplica persona a persona y el total es la
suma. La entrada `care_expenses` de ámbito de `scope` se deja a 0,00 en todos los casos: la
spec congelada no dice si son los gastos del propio contribuyente ni con qué tope, y esa duda
se abre en el cierre JSON en lugar de resolverla por mi cuenta.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Regla_General_Una_Persona:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Regla_General_Una_Persona:
  # 40 % x 1.000,00 = 400,00, por debajo del tope de 660,00 por persona.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Tope_660_Exacto:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Tope_660_Exacto:
  # 40 % x 1.650,00 = 660,00, exactamente el tope de una persona.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,650.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $660.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Tope_660_Atado:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Tope_660_Atado:
  # 40 % x 2.000,00 = 800,00, topado en 660,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $2,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $660.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Redondeo_Al_Tope_Desde_659_996:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Redondeo_Al_Tope_Desde_659_996:
  # 40 % x 1.649,99 = 659,996: un solo redondeo mitad al alza (ADR 003 §3.d) lleva a
  # 660,00, que no excede el tope.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,649.99 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $660.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Gasto_Superior_Al_Tope:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Gasto_Superior_Al_Tope:
  # 40 % x 660,01 = 264,004 -> 264,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $660.01 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $264.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Tres_Contribuyentes_Sin_Tope:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Tres_Contribuyentes_Sin_Tope:
  # 400,00 / 3 = 133,3333... -> 133,33.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 3 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $133.33
```

Valores de este bloque:

| Caso | Cálculo a mano desde el BOE | Esperado |
| :--- | :--- | :--- |
| `Quinquies_Regla_General_Una_Persona` | 40 % x 1.000,00 = 400,00, por debajo del tope de 660,00 por persona. | $400.00 |
| `Quinquies_Tope_660_Exacto` | 40 % x 1.650,00 = 660,00, exactamente el tope de una persona. | $660.00 |
| `Quinquies_Tope_660_Atado` | 40 % x 2.000,00 = 800,00, topado en 660,00. | $660.00 |
| `Quinquies_Redondeo_Al_Tope_Desde_659_996` | 40 % x 1.649,99 = 659,996: un solo redondeo mitad al alza (ADR 003 §3.d) lleva a 660,00, que no excede el tope. | $660.00 |
| `Quinquies_Gasto_Superior_Al_Tope` | 40 % x 660,01 = 264,004 -> 264,00. | $264.00 |
| `Quinquies_Tres_Contribuyentes_Sin_Tope` | 400,00 / 3 = 133,3333... -> 133,33. | $133.33 |

## 9. Artículo 6 quinquies.5: el prorrateo entre contribuyentes y la suma de personas

«se prorrateará entre los contribuyentes por partes iguales» divide la deducción de cada
persona (ADR 006 §18). Con varias personas, la suma se arrastra en `decimal` y se redondea una
sola vez: el caso `Redondeo_Unico_Entre_Dos_Personas` separa 306,67 de los 306,66 que daría el
redondeo persona a persona.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Dos_Contribuyentes_Sin_Tope:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Dos_Contribuyentes_Sin_Tope:
  # Caso de control del ADR 006 §18: min(40 % x 1.000,00; 660,00) / 2 = 200,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Dos_Contribuyentes_Tope_Atado:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Dos_Contribuyentes_Tope_Atado:
  # Caso de control del ADR 006 §18: 660,00 / 2 = 330,00 (no 660,00).
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $2,000.00 -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Dos_Personas_Suma_De_Topes:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Dos_Personas_Suma_De_Topes:
  # Dos ascendientes, cada uno con su tope: min(400,00; 660,00) + min(800,00; 660,00)
  # = 400,00 + 660,00 = 1.060,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }; BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $2,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $1,060.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Dos_Personas_Distinto_Numero_De_Contribuyentes:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Dos_Personas_Distinto_Numero_De_Contribuyentes:
  # 1.000,00 entre 2 -> 200,00; 2.000,00 topado y entero -> 660,00; total 860,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 2 }; BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $2,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $860.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Redondeo_Unico_Entre_Dos_Personas:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Redondeo_Unico_Entre_Dos_Personas:
  # 400,00 / 3 = 133,3333... y 520,00 / 3 = 173,3333...; suma exacta 306,6666... -> 306,67
  # con un solo redondeo (ADR 003 §3.d). Redondear persona a persona daría 306,66.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 3 }; BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,300.00 -- taxpayers_sharing_deduction: 3 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $306.67
```

Valores de este bloque:

| Caso | Cálculo a mano desde el BOE | Esperado |
| :--- | :--- | :--- |
| `Quinquies_Dos_Contribuyentes_Sin_Tope` | Caso de control del ADR 006 §18: min(40 % x 1.000,00; 660,00) / 2 = 200,00. | $200.00 |
| `Quinquies_Dos_Contribuyentes_Tope_Atado` | Caso de control del ADR 006 §18: 660,00 / 2 = 330,00 (no 660,00). | $330.00 |
| `Quinquies_Dos_Personas_Suma_De_Topes` | Dos ascendientes, cada uno con su tope: min(400,00; 660,00) + min(800,00; 660,00) = 400,00 + 660,00 = 1.060,00. | $1,060.00 |
| `Quinquies_Dos_Personas_Distinto_Numero_De_Contribuyentes` | 1.000,00 entre 2 -> 200,00; 2.000,00 topado y entero -> 660,00; total 860,00. | $860.00 |
| `Quinquies_Redondeo_Unico_Entre_Dos_Personas` | 400,00 / 3 = 133,3333... y 520,00 / 3 = 173,3333...; suma exacta 306,6666... -> 306,67 con un solo redondeo (ADR 003 §3.d). Redondear persona a persona daría 306,66. | $306.67 |

## 10. Artículo 6 quinquies: lista vacía y lista de un solo elemento

Los dos extremos del recorrido de la lista de personas: sin personas no hay deducción, y con
una sola persona el resultado es el de la regla general.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Lista_Vacia:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Lista_Vacia:
  # Sin personas que generen el derecho: suma vacía = 0,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Lista_De_Un_Elemento:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Lista_De_Un_Elemento:
  # Lista de un solo elemento: min(40 % x 800,00; 660,00) = 320,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $800.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $320.00
```

Valores de este bloque:

| Caso | Cálculo a mano desde el BOE | Esperado |
| :--- | :--- | :--- |
| `Quinquies_Lista_Vacia` | Sin personas que generen el derecho: suma vacía = 0,00. | $0.00 |
| `Quinquies_Lista_De_Un_Elemento` | Lista de un solo elemento: min(40 % x 800,00; 660,00) = 320,00. | $320.00 |

## 11. Artículo 6 quinquies.2.a): el límite de renta

«no supere» es `<=` (ADR 003 §1.1) y los límites son 33.000 euros en individual y 52.800 en
conjunta, sin el incremento por familia del art. 6 bis.6, que este artículo no recoge.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Individual_Justo_Por_Debajo_33k:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Individual_Justo_Por_Debajo_33k:
  # Base imponible total 32.999,99 <= 33.000,00 -> 400,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Individual_En_33k:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Individual_En_33k:
  # «no supere» es <= (ADR 003 §1.1): 33.000,00 cumple -> 400,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Individual_Justo_Por_Encima_33k:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Individual_Justo_Por_Encima_33k:
  # 33.000,01 supera el límite individual -> 0,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Individual_Suma_Justo_Por_Encima_33k:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Individual_Suma_Justo_Por_Encima_33k:
  # General 20.000,00 + ahorro 13.000,01 = 33.000,01 -> 0,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Conjunta_Justo_Por_Debajo_52800:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Conjunta_Justo_Por_Debajo_52800:
  # Conjunta 52.799,99 <= 52.800,00 -> 400,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.elderly_or_disabled_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Conjunta_En_52800:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Conjunta_En_52800:
  # 52.800,00 no supera el límite conjunto -> 400,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.elderly_or_disabled_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Conjunta_Justo_Por_Encima_52800:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Conjunta_Justo_Por_Encima_52800:
  # 52.800,01 supera el límite conjunto -> 0,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.elderly_or_disabled_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Conjunta_40k_Pasa:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Conjunta_40k_Pasa:
  # 40.000,00 en conjunta está por debajo de 52.800,00 -> 400,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.elderly_or_disabled_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Individual_40k_No_Pasa:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Individual_40k_No_Pasa:
  # La misma base de 40.000,00 en individual supera 33.000,00 -> 0,00. Aquí no hay
  # incremento del 20 %: el art. 6 quinquies.2.a) no lo prevé.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $0.00
```

Valores de este bloque:

| Caso | Cálculo a mano desde el BOE | Esperado |
| :--- | :--- | :--- |
| `Quinquies_Individual_Justo_Por_Debajo_33k` | Base imponible total 32.999,99 <= 33.000,00 -> 400,00. | $400.00 |
| `Quinquies_Individual_En_33k` | «no supere» es <= (ADR 003 §1.1): 33.000,00 cumple -> 400,00. | $400.00 |
| `Quinquies_Individual_Justo_Por_Encima_33k` | 33.000,01 supera el límite individual -> 0,00. | $0.00 |
| `Quinquies_Individual_Suma_Justo_Por_Encima_33k` | General 20.000,00 + ahorro 13.000,01 = 33.000,01 -> 0,00. | $0.00 |
| `Quinquies_Conjunta_Justo_Por_Debajo_52800` | Conjunta 52.799,99 <= 52.800,00 -> 400,00. | $400.00 |
| `Quinquies_Conjunta_En_52800` | 52.800,00 no supera el límite conjunto -> 400,00. | $400.00 |
| `Quinquies_Conjunta_Justo_Por_Encima_52800` | 52.800,01 supera el límite conjunto -> 0,00. | $0.00 |
| `Quinquies_Conjunta_40k_Pasa` | 40.000,00 en conjunta está por debajo de 52.800,00 -> 400,00. | $400.00 |
| `Quinquies_Individual_40k_No_Pasa` | La misma base de 40.000,00 en individual supera 33.000,00 -> 0,00. Aquí no hay incremento del 20 %: el art. 6 quinquies.2.a) no lo prevé. | $0.00 |

## 12. Artículo 6 quinquies: importes negativos y divisores a cero

El suelo de 0,00 se aplica a cada sumando por separado (ADR 003 §4.1) y el divisor de
contribuyentes se blinda antes de dividir.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Gasto_Negativo_Uno_De_Dos:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Gasto_Negativo_Uno_De_Dos:
  # Primera persona -1.000,00: 40 % x (-1.000,00) = -400,00 -> suelo 0,00 en su sumando
  # (ADR 003 §4.1); segunda 1.000,00 -> 400,00; total 400,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: -$1,000.00 -- taxpayers_sharing_deduction: 1 }; BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Divisor_Cero_Contribuyentes:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Quinquies_Divisor_Cero_Contribuyentes:
  # Divisor 0 blindado con 1: min(400,00; 660,00) / max(0, 1) = 400,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals
      [BalearicIslands_care_deductions.BalearicIslandsCareRecipient { -- care_expenses: $1,000.00 -- taxpayers_sharing_deduction: 0 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $400.00
```

Valores de este bloque:

| Caso | Cálculo a mano desde el BOE | Esperado |
| :--- | :--- | :--- |
| `Quinquies_Gasto_Negativo_Uno_De_Dos` | Primera persona -1.000,00: 40 % x (-1.000,00) = -400,00 -> suelo 0,00 en su sumando (ADR 003 §4.1); segunda 1.000,00 -> 400,00; total 400,00. | $400.00 |
| `Quinquies_Divisor_Cero_Contribuyentes` | Divisor 0 blindado con 1: min(400,00; 660,00) / max(0, 1) = 400,00. | $400.00 |

## 13. Cobertura de umbrales y de clases de entrada

Cada `scope` de este fichero lleva el prefijo de su artículo (`Bis_` para el art. 6 bis, `Quinquies_`
para el art. 6 quinquies), además de `Test_Oracle_BalearicIslands_W2IB11_`.

Umbrales del ticket y dónde se prueban sus tres puntos (`u-0,01`, `u`, `u+0,01`):

| Umbral | Casos |
| :--- | :--- |
| 660,00 euros (tope del 40 %) | `Bis_Tope_660_No_Alcanzado` (659,60 por gasto), `Bis_Tope_660_Exacto` (660,00) y `Bis_Tope_660_Atado` (topado); en el tramo del 50 %, donde el tope es 900,00, los tres puntos exactos están en `Bis_Sin_Tope_En_660_Justo_Por_Debajo` (659,99), `Bis_Sin_Tope_En_660_Exacto` (660,00) y `Bis_Sin_Tope_En_660_Justo_Por_Encima` (660,01) |
| 900,00 euros (máximo del 50 %) | `Bis_Tope_900_Justo_Por_Debajo` (899,99), `Bis_Tope_900_Exacto` (900,00) y `Bis_Tope_900_Justo_Por_Encima` (900,01, topado a 900,00) |
| 33.000,00 euros | `Bis_Renta_Individual_Justo_Por_Debajo_33k`, `Bis_Renta_Individual_En_33k`, `Bis_Renta_Individual_Justo_Por_Encima_33k`; `Quinquies_Individual_*` |
| 52.800,00 euros | `Bis_Renta_Conjunta_Justo_Por_Debajo_52800`, `Bis_Renta_Conjunta_En_52800`, `Bis_Renta_Conjunta_Justo_Por_Encima_52800`; `Quinquies_Conjunta_*` |
| 39.600,00 euros (20 % en individual) | `Bis_Familia_General_Individual_*` |
| 42.900,00 euros (30 % en individual) | `Bis_Familia_Especial_Individual_*` |
| 63.360,00 euros (20 % en conjunta) | `Bis_Familia_General_Conjunta_*` |
| 68.640,00 euros (30 % en conjunta) | `Bis_Familia_Especial_Conjunta_*` |
| 40 % | `Bis_Regla_General_40_Por_Ciento` y todo el bloque del 40 % de los dos artículos |
| 50 % | `Bis_Menor_De_36_Anios_35_Cumplidos` y el resto del bloque del 50 % |
| 36 años | `Bis_Menor_De_36_Anios_35_Cumplidos` (35 años), `Bis_Cumple_36_Anios_El_Dia_Del_Devengo` (36 exactos) y `Bis_Edad_37_Anios_Fin_De_Mes` (37) |
| 6 años | `Bis_Ningun_Dia_Menor_De_Seis` (0 días), `Bis_Un_Solo_Dia_Menor_De_Seis` (1 día) y `Bis_Ejercicio_Completo_366_Bisiesto` (todos los días del año) |
| 365 días | `Bis_Prorrateo_364_De_365`, `Bis_Regla_General_40_Por_Ciento` (365 de 365) y `Bis_Ejercicio_Completo_366_Bisiesto` (366 de 366) |
| 183 días | `Bis_Autonomo_182_Dias`, `Bis_Autonomo_183_Dias` y `Bis_Autonomo_184_Dias` |

Clases de entrada declaradas por el ticket:

- `negative_money`: `Bis_Gasto_Negativo` (-$100.00) y `Quinquies_Gasto_Negativo_Uno_De_Dos`
  (-$1,000.00).
- `zero_divisor`: `Bis_Divisor_Cero_Contribuyentes`, `Bis_Divisor_Cero_Dias_Del_Periodo`,
  `Quinquies_Divisor_Cero_Contribuyentes` y el caso `Bis_Ningun_Dia_Menor_De_Seis`.
- `empty_and_singleton_list`: `Quinquies_Lista_Vacia` y `Quinquies_Lista_De_Un_Elemento`.
- `boundary_dates`: 31-12-2026 y 30-06-2026 (fin de mes) y 29-02-2024 (bisiesto) en
  `Bis_Cumple_36_Anios_El_Dia_Del_Devengo`, `Bis_Dos_Contribuyentes_Sin_Tope`,
  `Bis_Prorrateo_183_De_366_Bisiesto` y `Bis_Ejercicio_Completo_366_Bisiesto`.

Este ticket no toca la escala autonómica: sus artículos son deducciones de cuota, no tramos de la
base liquidable, así que la comprobación de la columna «cuota íntegra» del cuadro del BOE y la regla
del límite en el tramo inferior (ADR 003 §1.2) corresponden a `BalearicIslands_scale` y no se
duplican aquí. La cadena de excepciones que este fichero fija es la de los requisitos: cada uno de
los apartados 2 y 3 del art. 6 bis y la letra a) del apartado 2 del art. 6 quinquies es una puerta
que devuelve 0,00 sin ocultar el motivo.

## 14. Dudas que este fichero deja abiertas

Se detallan en `docs/ticket_reports/W2-IB-11__oracle.json` (`open_doubts`). En resumen: (i) la
entrada `care_expenses` de ámbito de `scope` del art. 6 quinquies, que la spec no asigna a ninguna
magnitud del texto; (ii) la incompatibilidad del art. 6 quinquies.6 con la deducción del art. 6 bis,
que no tiene entrada que la exprese y por tanto no se puede probar; (iii) el significado de
`taxpayers_sharing_deduction = 0`, que la spec declara imposible con «entero >= 1»; (iv) el efecto
del art. 6 bis.5 cuando solo **alguno** de los descendientes deja de ser menor de seis años, que el
texto regula con matices y la interfaz resuelve con un único recuento de días; y (v) el grado de
discapacidad y los 65 años del art. 6 quinquies, que la interfaz deja en el llamador.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Dos_Menores_730_Dias:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Dos_Menores_730_Dias:
  # Cálculo literal independiente: 660,00 x (365 + 365) / 365 = 1.320,00; gasto al 40 % =
  # 1.600,00, así que el límite acumulado da la deducción de 1.320,00.
  definition result.childcare_expenses equals $4,000.00
  definition result.days_under_six equals 730
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $1,320.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB11_Bis_Dos_Menores_732_Dias_Bisiesto:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_Oracle_BalearicIslands_W2IB11_Bis_Dos_Menores_732_Dias_Bisiesto:
  # Cálculo literal independiente para el año bisiesto: 660,00 x (366 + 366) / 366 =
  # 1.320,00; 40 % x 4.000,00 = 1.600,00, por lo que se aplica el límite acumulado.
  definition result.childcare_expenses equals $4,000.00
  definition result.days_under_six equals 732
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2024-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $1,320.00
```
