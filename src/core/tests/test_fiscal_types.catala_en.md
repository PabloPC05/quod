> Using Fiscal_types

# Tests de frontera — `Fiscal_types` (Oleada 0, congelado)

Cubre las fronteras de devengo (arts. 12 y 13 LIRPF), la frontera del contrato de `deceased_on`
(ADR 001 §6) en los cuatro días que rodean el ejercicio, la edad cumplida el día del devengo y los
días contiguos (umbrales 65 y 75 del art. 57.2), el 29 de febrero y el comportamiento documentado
del redondeo de `money`.

## 1. Período impositivo y devengo (arts. 12 y 13 LIRPF)

```catala
#[test]
declaration scope Test_TaxPeriod_No_Death_2026:
  output period scope Fiscal_types.TaxPeriod

#[test]
declaration scope Test_TaxPeriod_Death_December_30:
  output period scope Fiscal_types.TaxPeriod

#[test]
declaration scope Test_TaxPeriod_Death_December_31:
  output period scope Fiscal_types.TaxPeriod

#[test]
declaration scope Test_TaxPeriod_Death_January_1:
  output period scope Fiscal_types.TaxPeriod
```

```catala
scope Test_TaxPeriod_No_Death_2026:
  definition period.tax_year equals 2026
  definition period.deceased_on equals Absent
  assertion period.period_start = |2026-01-01|
  assertion period.accrual_date = |2026-12-31|
  assertion period.period_end = |2026-12-31|

scope Test_TaxPeriod_Death_December_30:
  definition period.tax_year equals 2026
  definition period.deceased_on equals Present content |2026-12-30|
  assertion period.period_start = |2026-01-01|
  assertion period.accrual_date = |2026-12-30|
  assertion period.period_end = |2026-12-30|

scope Test_TaxPeriod_Death_December_31:
  # Art. 13.1: solo hay período inferior al año natural si el fallecimiento
  # ocurre en un día distinto al 31 de diciembre.
  definition period.tax_year equals 2026
  definition period.deceased_on equals Present content |2026-12-31|
  assertion period.accrual_date = |2026-12-31|
  assertion period.period_end = |2026-12-31|

scope Test_TaxPeriod_Death_January_1:
  definition period.tax_year equals 2026
  definition period.deceased_on equals Present content |2026-01-01|
  assertion period.period_start = |2026-01-01|
  assertion period.accrual_date = |2026-01-01|
  assertion period.period_end = |2026-01-01|
```

## 1 bis. Frontera del contrato de `deceased_on` (ADR 001 §6)

La precondición se prueba en los cuatro puntos de la frontera del ejercicio, dos aceptados y dos
rechazados, más el ejercicio sin fallecimiento:

| Caso | `tax_year` | `deceased_on` | `deceased_on_within_tax_year` |
| :--- | :--- | :--- | :--- |
| Víspera del ejercicio | 2026 | `2025-12-31` | `false` (rechazado) |
| Primer día | 2026 | `2026-01-01` | `true` (aceptado) |
| Último día | 2026 | `2026-12-31` | `true` (aceptado) |
| Día siguiente al ejercicio | 2026 | `2027-01-01` | `false` (rechazado) |
| Sin fallecimiento | 2026 | `Absent` | `true` (aceptado) |

`TaxPeriod` exige esa misma precondición con un `assertion`, así que los dos casos rechazados
abortan la evaluación (`AssertionFailed`, código de salida 123) en lugar de devolver un período
impositivo: por eso su frontera se fija consultando `TaxPeriodPrecondition`, que es la única
salida legible cuando el contrato no se cumple. Esa es también la razón de que un caso negativo no
pueda escribirse contra `TaxPeriod`: un `assertion` que falla no publica ninguna salida.

```catala
#[test]
declaration scope Test_TaxPeriod_Precondition_Day_Before_Year:
  output precondition scope Fiscal_types.TaxPeriodPrecondition

#[test]
declaration scope Test_TaxPeriod_Precondition_First_Day:
  output precondition scope Fiscal_types.TaxPeriodPrecondition

#[test]
declaration scope Test_TaxPeriod_Precondition_Last_Day:
  output precondition scope Fiscal_types.TaxPeriodPrecondition

#[test]
declaration scope Test_TaxPeriod_Precondition_Day_After_Year:
  output precondition scope Fiscal_types.TaxPeriodPrecondition

#[test]
declaration scope Test_TaxPeriod_Precondition_No_Death:
  output precondition scope Fiscal_types.TaxPeriodPrecondition
```

```catala
scope Test_TaxPeriod_Precondition_Day_Before_Year:
  # Frontera negativa: el 31 de diciembre del año anterior al ejercicio.
  definition precondition.tax_year equals 2026
  definition precondition.deceased_on equals Present content |2025-12-31|
  assertion precondition.deceased_on_within_tax_year = false

scope Test_TaxPeriod_Precondition_First_Day:
  # Frontera positiva: el 1 de enero pertenece al ejercicio (art. 13.1).
  definition precondition.tax_year equals 2026
  definition precondition.deceased_on equals Present content |2026-01-01|
  assertion precondition.deceased_on_within_tax_year = true

scope Test_TaxPeriod_Precondition_Last_Day:
  # Frontera positiva: el 31 de diciembre pertenece al ejercicio, y además es
  # el día en que el art. 13.1 no acorta el período.
  definition precondition.tax_year equals 2026
  definition precondition.deceased_on equals Present content |2026-12-31|
  assertion precondition.deceased_on_within_tax_year = true

scope Test_TaxPeriod_Precondition_Day_After_Year:
  # Frontera negativa: el 1 de enero del año siguiente al ejercicio.
  definition precondition.tax_year equals 2026
  definition precondition.deceased_on equals Present content |2027-01-01|
  assertion precondition.deceased_on_within_tax_year = false

scope Test_TaxPeriod_Precondition_No_Death:
  # Sin fallecimiento el contrato se cumple: `Absent` no es una fecha inválida.
  definition precondition.tax_year equals 2026
  definition precondition.deceased_on equals Absent
  assertion precondition.deceased_on_within_tax_year = true
```

## 2. Edad cumplida (umbrales 65 y 75)

```catala
#[test]
declaration scope Test_Age_65_On_Accrual_Date:
  output age scope Fiscal_types.CompletedAge

#[test]
declaration scope Test_Age_65_Day_Before:
  output age scope Fiscal_types.CompletedAge

#[test]
declaration scope Test_Age_65_Day_After_Accrual:
  output age scope Fiscal_types.CompletedAge

#[test]
declaration scope Test_Age_65_Next_Anniversary:
  output age scope Fiscal_types.CompletedAge

#[test]
declaration scope Test_Age_75_On_Accrual_Date:
  output age scope Fiscal_types.CompletedAge

#[test]
declaration scope Test_Age_75_Day_Before:
  output age scope Fiscal_types.CompletedAge

#[test]
declaration scope Test_Age_75_Day_After_Accrual:
  output age scope Fiscal_types.CompletedAge

#[test]
declaration scope Test_Age_75_Next_Anniversary:
  output age scope Fiscal_types.CompletedAge

#[test]
declaration scope Test_Age_Leap_Day_28_February:
  output age scope Fiscal_types.CompletedAge

#[test]
declaration scope Test_Age_Leap_Day_27_February:
  output age scope Fiscal_types.CompletedAge

#[test]
declaration scope Test_Age_Leap_Day_Next_Year:
  output age scope Fiscal_types.CompletedAge
```

```catala
scope Test_Age_65_On_Accrual_Date:
  definition age.birth_date equals |1961-12-31|
  definition age.reference_date equals |2026-12-31|
  assertion age.completed_age = 65

scope Test_Age_65_Day_Before:
  definition age.birth_date equals |1961-12-31|
  definition age.reference_date equals |2026-12-30|
  assertion age.completed_age = 64

scope Test_Age_65_Day_After_Accrual:
  # El día siguiente al devengo (1 de enero de 2027) no cambia la edad: los 66
  # se cumplen el 31 de diciembre de 2027.
  definition age.birth_date equals |1961-12-31|
  definition age.reference_date equals |2027-01-01|
  assertion age.completed_age = 65

scope Test_Age_65_Next_Anniversary:
  definition age.birth_date equals |1961-12-31|
  definition age.reference_date equals |2027-12-31|
  assertion age.completed_age = 66

scope Test_Age_75_On_Accrual_Date:
  definition age.birth_date equals |1951-12-31|
  definition age.reference_date equals |2026-12-31|
  assertion age.completed_age = 75

scope Test_Age_75_Day_Before:
  definition age.birth_date equals |1951-12-31|
  definition age.reference_date equals |2026-12-30|
  assertion age.completed_age = 74

scope Test_Age_75_Day_After_Accrual:
  definition age.birth_date equals |1951-12-31|
  definition age.reference_date equals |2027-01-01|
  assertion age.completed_age = 75

scope Test_Age_75_Next_Anniversary:
  definition age.birth_date equals |1951-12-31|
  definition age.reference_date equals |2027-12-31|
  assertion age.completed_age = 76

scope Test_Age_Leap_Day_28_February:
  # Nacido el 29 de febrero de 1960: en 2025 (no bisiesto) el aniversario se
  # recorta al 28 de febrero.
  definition age.birth_date equals |1960-02-29|
  definition age.reference_date equals |2025-02-28|
  assertion age.completed_age = 65

scope Test_Age_Leap_Day_27_February:
  definition age.birth_date equals |1960-02-29|
  definition age.reference_date equals |2025-02-27|
  assertion age.completed_age = 64

scope Test_Age_Leap_Day_Next_Year:
  definition age.birth_date equals |1960-02-29|
  definition age.reference_date equals |2026-02-28|
  assertion age.completed_age = 66
```

## 3. Encadenado devengo -> edad (art. 61.3.ª LIRPF)

El fallecimiento el 30 de diciembre de 2026 devenga el impuesto un día antes del 65.º cumpleaños: la edad a la fecha de devengo es 64, no 65.

```catala
#[test]
declaration scope Test_Accrual_Age_With_Death_Day_Before_Birthday:
  output period scope Fiscal_types.TaxPeriod
  output age scope Fiscal_types.CompletedAge

#[test]
declaration scope Test_Accrual_Age_Without_Death_On_Birthday:
  output period scope Fiscal_types.TaxPeriod
  output age scope Fiscal_types.CompletedAge
```

```catala
scope Test_Accrual_Age_With_Death_Day_Before_Birthday:
  definition period.tax_year equals 2026
  definition period.deceased_on equals Present content |2026-12-30|
  definition age.birth_date equals |1961-12-31|
  definition age.reference_date equals period.accrual_date
  assertion age.completed_age = 64

scope Test_Accrual_Age_Without_Death_On_Birthday:
  definition period.tax_year equals 2026
  definition period.deceased_on equals Absent
  definition age.birth_date equals |1961-12-31|
  definition age.reference_date equals period.accrual_date
  assertion age.completed_age = 65
```

## 4. Redondeo de `money` (comportamiento documentado en el módulo)

```catala
#[test]
declaration scope Test_Money_Rounding_Half_Away_From_Zero:
  output positive_third content money
  output negative_third content money
  output half_cent content money

#[test]
declaration scope Test_Money_Rounding_Per_Operation:
  output chained content money

#[test]
declaration scope Test_Money_Round_To_Decimal:
  output one_decimal_even content money
  output one_decimal_odd content money
  output one_decimal_large content money

#[test]
declaration scope Test_Money_Round_To_Integer:
  output half content money
  output half_negative content money
  output even content money

#[test]
declaration scope Test_Money_Integer_Conversion:
  output from_money content integer
  output from_decimal content integer
  output from_decimal_negative content integer

#[test]
declaration scope Test_Money_Standard_Helpers:
  output by_excess content money
  output by_default content money
  output truncated content money
```

```catala
scope Test_Money_Rounding_Half_Away_From_Zero:
  definition positive_third equals $1 / 8
  definition negative_third equals -$1 / 8
  definition half_cent equals $0.05 / 2
  assertion positive_third = $0.13
  assertion negative_third = -$0.13
  assertion half_cent = $0.03

scope Test_Money_Rounding_Per_Operation:
  # 1,235 € se redondea a 1,24 € antes de multiplicar por 3.
  definition chained equals ($10 * 0.1235) * 3
  assertion chained = $3.72

scope Test_Money_Round_To_Decimal:
  # 1,25 € a un decimal da 1,30 €: mitad alejándose de cero, no al par.
  definition one_decimal_even equals Money.round_to_decimal of $1.25, 1
  definition one_decimal_odd equals Money.round_to_decimal of $1.35, 1
  definition one_decimal_large equals Money.round_to_decimal of $123.45, 1
  assertion one_decimal_even = $1.30
  assertion one_decimal_odd = $1.40
  assertion one_decimal_large = $123.50

scope Test_Money_Round_To_Integer:
  definition half equals round of $2.5
  definition half_negative equals round of -$0.5
  definition even equals round of $1.49
  assertion half = $3.00
  assertion half_negative = -$1.00
  assertion even = $1.00

scope Test_Money_Integer_Conversion:
  definition from_money equals integer of $3.50
  definition from_decimal equals integer of 3.50
  definition from_decimal_negative equals integer of -3.50
  assertion from_money = 4
  assertion from_decimal = 3
  assertion from_decimal_negative = -3

scope Test_Money_Standard_Helpers:
  definition by_excess equals Money.round_by_excess of $4.34
  definition by_default equals Money.round_by_default of $3.78
  definition truncated equals Money.truncate of $7.61
  assertion by_excess = $5.00
  assertion by_default = $3.00
  assertion truncated = $7.00
```

## 5. Territorio: distinción de regímenes sin duplicar valores

```catala
#[test]
declaration scope Test_Territory_Regime_Discrimination:
  output residence_of_madrid content Fiscal_types.ResidenceTerritory
  output residence_of_gipuzkoa content Fiscal_types.ResidenceTerritory
  output residence_of_ceuta content Fiscal_types.ResidenceTerritory
  output residence_abroad content Fiscal_types.ResidenceTerritory
  output abroad_is_abroad_regime content boolean
  output madrid_is_common_regime content boolean
  output gipuzkoa_is_foral_regime content boolean
  output ceuta_is_autonomous_city content boolean
  output foral_territories_distinct content boolean
```

```catala
scope Test_Territory_Regime_Discrimination:
  definition residence_of_madrid equals CommonRegime content Madrid
  definition residence_of_gipuzkoa equals ForalRegime content (Basque content Gipuzkoa)
  definition residence_of_ceuta equals CityRegime content Ceuta
  definition residence_abroad equals AbroadRegime

  definition abroad_is_abroad_regime equals
    match residence_abroad with pattern
    -- CommonRegime content community: false
    -- ForalRegime content foral: false
    -- CityRegime content city: false
    -- AbroadRegime: true

  definition madrid_is_common_regime equals
    match residence_of_madrid with pattern
    -- CommonRegime content community: true
    -- ForalRegime content foral: false
    -- CityRegime content city: false
    -- AbroadRegime: false

  definition gipuzkoa_is_foral_regime equals
    match residence_of_gipuzkoa with pattern
    -- CommonRegime content community: false
    -- ForalRegime content foral: true
    -- CityRegime content city: false
    -- AbroadRegime: false

  definition ceuta_is_autonomous_city equals
    match residence_of_ceuta with pattern
    -- CommonRegime content community: false
    -- ForalRegime content foral: false
    -- CityRegime content city: true
    -- AbroadRegime: false

  definition foral_territories_distinct equals
    Navarre != (Basque content Gipuzkoa)

  assertion madrid_is_common_regime = true
  assertion gipuzkoa_is_foral_regime = true
  assertion ceuta_is_autonomous_city = true
  assertion foral_territories_distinct = true
  assertion residence_of_madrid != residence_of_gipuzkoa
  assertion residence_of_gipuzkoa != residence_of_ceuta
  assertion abroad_is_abroad_regime = true
  assertion residence_abroad != residence_of_ceuta
  assertion (CommonRegime content Galicia) != (CommonRegime content Madrid)
```
