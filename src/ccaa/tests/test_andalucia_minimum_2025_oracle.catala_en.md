> Using Andalucia_minimum_2025

Blind Oracle: resultados calculados desde el importe y las condiciones de edad publicados para el ejercicio 2025.

```catala
#[test]
# Umbral de edad u = 65 años; punto u - $0.01 (un día antes), u (fecha de devengo) y u + $0.01 (un día después).
declaration scope Andalucia_minimum_2025_taxpayer_age_64_Oracle_1:
  output computation content Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025
scope Andalucia_minimum_2025_taxpayer_age_64_Oracle_1:
  definition computation equals
    output of Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025 with {
      -- taxpayer_birth_date: |1961-12-31|
      -- accrual_date: |2025-12-31|
    }
  assertion (computation.regional_taxpayer_personal_allowance = $5790.00)
```

```catala
#[test]
# Umbral de edad u = 65 años; punto u - $0.01 (un día antes), u (fecha de devengo) y u + $0.01 (un día después).
declaration scope Andalucia_minimum_2025_taxpayer_age_65_Oracle_2:
  output computation content Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025
scope Andalucia_minimum_2025_taxpayer_age_65_Oracle_2:
  definition computation equals
    output of Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025 with {
      -- taxpayer_birth_date: |1960-12-31|
      -- accrual_date: |2025-12-31|
    }
  # ADR 002: «superior a 65 años» se modela como completed_age >= 65 (Manual Práctico AEAT 2025).
  assertion (computation.regional_taxpayer_personal_allowance = $6990.00)
```

```catala
#[test]
# Umbral de edad u = 65 años; punto u - $0.01 (un día antes), u (fecha de devengo) y u + $0.01 (un día después).
declaration scope Andalucia_minimum_2025_taxpayer_age_66_Oracle_3:
  output computation content Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025
scope Andalucia_minimum_2025_taxpayer_age_66_Oracle_3:
  definition computation equals
    output of Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025 with {
      -- taxpayer_birth_date: |1959-12-31|
      -- accrual_date: |2025-12-31|
    }
  assertion (computation.regional_taxpayer_personal_allowance = $6990.00)
```

```catala
#[test]
# Umbral de edad u = 75 años; punto u - $0.01 (un día antes), u (fecha de devengo) y u + $0.01 (un día después).
declaration scope Andalucia_minimum_2025_taxpayer_age_74_Oracle_4:
  output computation content Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025
scope Andalucia_minimum_2025_taxpayer_age_74_Oracle_4:
  definition computation equals
    output of Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025 with {
      -- taxpayer_birth_date: |1951-12-31|
      -- accrual_date: |2025-12-31|
    }
  assertion (computation.regional_taxpayer_personal_allowance = $6990.00)
```

```catala
#[test]
# Umbral de edad u = 75 años; punto u - $0.01 (un día antes), u (fecha de devengo) y u + $0.01 (un día después).
declaration scope Andalucia_minimum_2025_taxpayer_age_75_Oracle_5:
  output computation content Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025
scope Andalucia_minimum_2025_taxpayer_age_75_Oracle_5:
  definition computation equals
    output of Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025 with {
      -- taxpayer_birth_date: |1950-12-31|
      -- accrual_date: |2025-12-31|
    }
  # ADR 002: «superior a 75 años» se modela como completed_age >= 75 (Manual Práctico AEAT 2025).
  assertion (computation.regional_taxpayer_personal_allowance = $8450.00)
```

```catala
#[test]
# Umbral de edad u = 75 años; punto u - $0.01 (un día antes), u (fecha de devengo) y u + $0.01 (un día después).
declaration scope Andalucia_minimum_2025_taxpayer_age_76_Oracle_6:
  output computation content Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025
scope Andalucia_minimum_2025_taxpayer_age_76_Oracle_6:
  definition computation equals
    output of Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025 with {
      -- taxpayer_birth_date: |1949-12-31|
      -- accrual_date: |2025-12-31|
    }
  assertion (computation.regional_taxpayer_personal_allowance = $8450.00)
```
