> Module Raw_nursing

# R20-06

###### Artículo 185. Prestación económica.

1\. La prestación económica por ejercicio corresponsable del cuidado de lactante consistirá en un subsidio equivalente al 100 por ciento de la base reguladora establecida para la prestación de incapacidad temporal derivada de contingencias comunes, y en proporción a la reducción que experimente la jornada de trabajo.

2\. Esta prestación se extinguirá cuando el o la menor cumpla doce meses de edad.

    > <small>Se modifica por el art. 4.9 Real Decreto-ley 6/2019, de 1 de marzo. [Ref. BOE-A-2019-3244#a4](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-3244)</small>

    > <small>Se modifica por la disposición final 38.4 Ley 6/2018, de 3 de julio. [Ref. BOE-A-2018-9268#df-39](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-9268)</small>

### CAPÍTULO VIII. Riesgo durante el embarazo

```catala-metadata
declaration scope RawNursing:
  input birth_date content date
  input reference_date content date
  input regular_minutes content integer
  input current_minutes content integer
  input daily_base content money
  output expired content boolean
  output daily_subsidy content money
  output needs_review content boolean

```

```catala
scope RawNursing:
  input birth_date content date
  input reference_date content date
  input regular_minutes content integer
  input current_minutes content integer
  input daily_base content money
  output expired content boolean
  output daily_subsidy content money
  output needs_review content boolean

  definition expired equals reference_date >= birth_date + 12 months

  definition needs_review equals
    regular_minutes <= 0
    or current_minutes < 0
    or current_minutes > regular_minutes
    or reference_date < birth_date + 9 months

  definition daily_subsidy equals
    if expired or needs_review then 0 EUR
    else money of (decimal of daily_base * decimal of (regular_minutes - current_minutes) / decimal of regular_minutes)
# Inputs do not establish the jointly certified half-hour reduction, both parents' employment, entitlement requirements, or which one of two eligible caregivers is the beneficiary; those matters require adjudication.
```
