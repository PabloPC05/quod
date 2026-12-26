> Using Navarre_movable_capital_net

# Tests (Oracle) — W2-NA-12 Navarra: rendimiento neto del capital mobiliario (arts. 30, 31 y 32)

**Oracle ciego.** Los valores esperados se calculan a mano desde el texto fijado y la
`catala-metadata` congelada en `docs/wave2_backlog/navarra.json` (huella
`3f79ea6541413ecaf77b37a7128c225183bd797a25d8ee1769c1ac4f73d2bcc5`). No se ha leído el módulo
del Coder ni sus tests.

Texto fijado: `sources/ccaa/2026/navarra/BON-n-2008-90013.md`, artículos **30** (línea 945),
**31** (línea 1023) y **32** (línea 1029).

## 1. Lectura literal y aritmética

1. **Art. 30.1.a) — capital diferido.** El rendimiento es
   `capital_received - premiums_paid`; conserva su signo si es negativo. La interfaz no tiene un
   selector de modalidad: los casos de renta dejan `capital_received` y `premiums_paid` a cero y los
   de capital diferido dejan la anualidad a cero.
2. **Art. 30.1.b) — rentas vitalicias inmediatas no adquiridas mortis causa.** Se aplica a cada
   anualidad el porcentaje por edad del rentista: menos de 40 años, 40 %; de 40 a 49, 35 %; de 50 a
   59, 28 %; de 60 a 65, 24 %; de 66 a 69, 20 %; 70 o más, 8 %. Los límites superiores son
   inclusive.
3. **Art. 30.1.c) — rentas temporales inmediatas no adquiridas mortis causa.** El porcentaje por
   duración es: inferior o igual a 5 años, 12 %; superior a 5 e inferior o igual a 10, 16 %;
   superior a 10 e inferior o igual a 15, 20 %; superior a 15, 25 %. Se expresa en años decimales.
4. **Art. 30 y 31 — exclusión de rentas adquiridas mortis causa.** El art. 30.1.b) y c) excluyen
   las rentas «adquiridas mortis causa»; el booleano `acquired_mortis_causa` hace que la anualidad
   no tribute como capital mobiliario (aportación 0,00).
5. **Art. 30.3 — otros rendimientos.** `other_mobiliary_income` se integra en el rendimiento; el
   30.3 comprende propiedad intelectual, asistencia técnica, arrendamiento de muebles y cesión de
   imagen.
6. **Art. 31.1 — exclusión del aplazamiento empresarial.** La contraprestación por fraccionamiento
   o aplazamiento del precio de operaciones en desarrollo de actividad empresarial o profesional
   habitual no es rendimiento del capital mobiliario; `business_deferred_payment_interest` no suma
   a los rendimientos ni a la base de gastos.
7. **Art. 32.1.a) — gastos de administración y depósito.** Son deducibles con el límite del 3 % de
   los ingresos íntegros no exentos procedentes de valores:
   `expense_cap = 0,03 x (gross_income_from_securities - exempt_gross_income_from_securities)` y
   `deductible_expenses = min(administration_and_deposit_expenses, expense_cap)`. Primero se
   calcula el 3 % en `decimal` y luego se acota el gasto; se evitan importes de frontera con
   fracciones de céntimo para que la única conversión a `money` de la salida sea exacta.
8. **Art. 32.2 — reducción del 30 %.** Se aplica a los rendimientos netos irregulares del art.
   30.3 (letras a a d y f) con tope de `$300,000.00` de rendimientos íntegros:
   `reducción = 0,30 x min(irregular_mobiliary_income, 300.000,00)`. `irregular_mobiliary_income`
   es la parte de `other_mobiliary_income` que reúne el requisito (no un ingreso adicional); por
   eso los casos de frontera igualan ambos campos. No hay entrada para el cobro fraccionado, que
   queda como hecho del llamador.
9. **Redondeo único.** El rendimiento neto se compone en `decimal` y se convierte una sola vez a
   `money` (ADR 003 §3.d); el redondeo es al céntimo más próximo, mitad alejándose de cero. El
   resultado conserva su signo: no hay cláusula de no negatividad.

## 2. Frontera del art. 32.2: `$300,000.00`

| Caso | `other = irregular` | 30 % con tope | Neto |
| :--- | ---: | ---: | ---: |
| u − 0,01 | `$299,999.99` | 89.999,997 | 209.999,993 → `$209,999.99` |
| u | `$300,000.00` | 90.000,00 | `$210,000.00` |
| u + 0,01 | `$300,000.01` | 90.000,00 (tope) | `$210,000.01` |
| exceso claro | `$310,000.00` | 90.000,00 (tope) | `$220,000.00` (sin tope sería 217.000,00) |

## 3. Casos

### 3.1 Art. 30.1.a) — capital diferido

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Capital_Received_Minus_Premiums:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Capital_Received_Minus_Premiums:
  # 10.000,00 - 8.000,00 = 2.000,00 de rendimiento; sin gastos deducibles.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $8,000.00
  definition result.capital_received equals $10,000.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $2,000.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Capital_Difference_Negative:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Capital_Difference_Negative:
  # 5.000,00 - 8.000,00 = -3.000,00. Evidencia de negative_money: el rendimiento
  # negativo conserva su signo y no se acota en $0.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $8,000.00
  definition result.capital_received equals $5,000.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = -$3,000.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Capital_And_Other_Income:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Capital_And_Other_Income:
  # (10.000,00 - 7.000,00) + 2.000,00 de otros rendimientos = 5.000,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $7,000.00
  definition result.capital_received equals $10,000.00
  definition result.other_mobiliary_income equals $2,000.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $5,000.00
  assertion result.deductible_expenses = $0.00
```

### 3.2 Art. 30.1.b) — rentas vitalicias por edad (anualidad de `$10,000.00`)

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Life_Age_39_40_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Life_Age_39_40_Percent:
  # 39 años: menos de 40 -> 40 % x 10.000,00 = 4.000,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $4,000.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Life_Age_40_35_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Life_Age_40_35_Percent:
  # 40 años inclusive: tramo de 40 a 49 -> 35 % x 10.000,00 = 3.500,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 40
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $3,500.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Life_Age_49_35_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Life_Age_49_35_Percent:
  # 49 años inclusive: último año del tramo 35 % -> 3.500,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 49
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $3,500.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Life_Age_50_28_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Life_Age_50_28_Percent:
  # 50 años: tramo de 50 a 59 -> 28 % x 10.000,00 = 2.800,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 50
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $2,800.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Life_Age_59_28_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Life_Age_59_28_Percent:
  # 59 años inclusive: último del tramo 28 % -> 2.800,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 59
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $2,800.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Life_Age_60_24_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Life_Age_60_24_Percent:
  # 60 años: tramo de 60 a 65 -> 24 % x 10.000,00 = 2.400,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 60
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $2,400.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Life_Age_65_24_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Life_Age_65_24_Percent:
  # 65 años inclusive: último del tramo 24 % -> 2.400,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 65
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $2,400.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Life_Age_66_20_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Life_Age_66_20_Percent:
  # 66 años: tramo de 66 a 69 -> 20 % x 10.000,00 = 2.000,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 66
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $2,000.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Life_Age_69_20_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Life_Age_69_20_Percent:
  # 69 años inclusive: último del tramo 20 % -> 2.000,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 69
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $2,000.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Life_Age_70_8_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Life_Age_70_8_Percent:
  # 70 años o más: 8 % x 10.000,00 = 800,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 70
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $800.00
  assertion result.deductible_expenses = $0.00
```

### 3.3 Art. 30.1.c) — rentas temporales por duración (anualidad de `$10,000.00`)

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Temporary_5_Years_12_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Temporary_5_Years_12_Percent:
  # Duración 5,0 (inferior o igual a 5): 12 % x 10.000,00 = 1.200,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals true
  definition result.annuity_duration_years equals 5.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $1,200.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Temporary_5_01_Years_16_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Temporary_5_01_Years_16_Percent:
  # Duración 5,01 (superior a 5 e inferior o igual a 10): 16 % -> 1.600,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals true
  definition result.annuity_duration_years equals 5.01
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $1,600.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Temporary_10_Years_16_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Temporary_10_Years_16_Percent:
  # Duración 10,0 inclusive: 16 % -> 1.600,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals true
  definition result.annuity_duration_years equals 10.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $1,600.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Temporary_10_01_Years_20_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Temporary_10_01_Years_20_Percent:
  # Duración 10,01 (superior a 10 e inferior o igual a 15): 20 % -> 2.000,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals true
  definition result.annuity_duration_years equals 10.01
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $2,000.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Temporary_15_Years_20_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Temporary_15_Years_20_Percent:
  # Duración 15,0 inclusive: 20 % -> 2.000,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals true
  definition result.annuity_duration_years equals 15.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $2,000.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Temporary_15_01_Years_25_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Temporary_15_01_Years_25_Percent:
  # Duración 15,01 (superior a 15): 25 % -> 2.500,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals true
  definition result.annuity_duration_years equals 15.01
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $2,500.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Mortis_Causa_Annuity_Excluded:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Mortis_Causa_Annuity_Excluded:
  # Renta vitalicia adquirida mortis causa: excluida del capital mobiliario
  # (art. 30.1.b y art. 30.2); aportación 0,00 aunque la anualidad sea 10.000,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $10,000.00
  definition result.annuitant_age equals 39
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals true
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $0.00
  assertion result.deductible_expenses = $0.00
```

### 3.4 Art. 30.3 y 31 — otros rendimientos y exclusiones

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Other_Mobiliary_Income_Included:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Other_Mobiliary_Income_Included:
  # Otros rendimientos del art. 30.3: 3.000,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $3,000.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $3,000.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Business_Deferred_Payment_Interest_Excluded:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Business_Deferred_Payment_Interest_Excluded:
  # Art. 31.1: la contraprestación por aplazamiento del precio en actividad
  # empresarial habitual (1.000,00) no es rendimiento del capital mobiliario; solo
  # suma el otro rendimiento de 3.000,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $3,000.00
  definition result.business_deferred_payment_interest equals $1,000.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $3,000.00
  assertion result.deductible_expenses = $0.00
```

### 3.5 Art. 32.1.a) — gastos de administración y depósito y tope del 3 %

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Expenses_Below_3_Percent_Cap:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Expenses_Below_3_Percent_Cap:
  # Ingresos no exentos 10.000,00; tope 3 % = 300,00. Gastos 200,00 < 300,00:
  # deducibles 200,00; neto 10.000,00 - 200,00 = 9.800,00.
  definition result.movable_capital_income_gross equals $10,000.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $200.00
  definition result.gross_income_from_securities equals $10,000.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $9,800.00
  assertion result.deductible_expenses = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Expenses_Equal_3_Percent_Cap:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Expenses_Equal_3_Percent_Cap:
  # Tope 300,00 y gastos 300,00: deducibles 300,00; neto 9.700,00.
  definition result.movable_capital_income_gross equals $10,000.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $300.00
  definition result.gross_income_from_securities equals $10,000.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $9,700.00
  assertion result.deductible_expenses = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Expenses_Above_3_Percent_Cap:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Expenses_Above_3_Percent_Cap:
  # Gastos 500,00 > tope 300,00: solo 300,00 deducibles; neto 9.700,00.
  definition result.movable_capital_income_gross equals $10,000.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $500.00
  definition result.gross_income_from_securities equals $10,000.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $9,700.00
  assertion result.deductible_expenses = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Expense_Cap_Excludes_Exempt_Income:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Expense_Cap_Excludes_Exempt_Income:
  # Ingresos íntegros de valores 100.000,00 con 20.000,00 exentos: no exentos
  # 80.000,00; tope 3 % = 2.400,00. Gastos 3.000,00 -> deducibles 2.400,00.
  # Neto 80.000,00 - 2.400,00 = 77.600,00.
  definition result.movable_capital_income_gross equals $80,000.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $3,000.00
  definition result.gross_income_from_securities equals $100,000.00
  definition result.exempt_gross_income_from_securities equals $20,000.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $77,600.00
  assertion result.deductible_expenses = $2,400.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Expense_Cap_Zero_If_All_Exempt:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Expense_Cap_Zero_If_All_Exempt:
  # Todos los ingresos de valores son exentos (5.000,00 - 5.000,00 = 0,00):
  # el tope del 3 % es 0,00 y no hay gasto deducible; neto 0,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $100.00
  definition result.gross_income_from_securities equals $5,000.00
  definition result.exempt_gross_income_from_securities equals $5,000.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $0.00
  assertion result.deductible_expenses = $0.00
```

### 3.6 Art. 32.2 — reducción por irregularidad y tope `$300,000.00`

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Irregular_30_Percent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Irregular_30_Percent:
  # Otros rendimientos 5.000,00 de los que 5.000,00 son irregulares: reducción
  # 30 % x 5.000,00 = 1.500,00; neto 3.500,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $5,000.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $5,000.00
  assertion result.net_movable_capital_income = $3,500.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Irregular_Zero:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Irregular_Zero:
  # Otros rendimientos 5.000,00 sin parte irregular: sin reducción; neto 5.000,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $5,000.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = $5,000.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Irregular_Subset_Of_Other_Income:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Irregular_Subset_Of_Other_Income:
  # Otros rendimientos 100.000,00 de los que 10.000,00 son irregulares:
  # reducción 30 % x 10.000,00 = 3.000,00; neto 97.000,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $100,000.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $10,000.00
  assertion result.net_movable_capital_income = $97,000.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Irregular_Limit_Under_One_Cent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Irregular_Limit_Under_One_Cent:
  # u - 0,01 = 299.999,99. Reducción 30 % = 89.999,997; neto decimal
  # 299.999,99 - 89.999,997 = 209.999,993 -> $209,999.99.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $299,999.99
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $299,999.99
  assertion result.net_movable_capital_income = $209,999.99
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Irregular_Limit_At:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Irregular_Limit_At:
  # u = 300.000,00. Reducción 30 % = 90.000,00; neto 210.000,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $300,000.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $300,000.00
  assertion result.net_movable_capital_income = $210,000.00
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Irregular_Limit_Over_One_Cent:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Irregular_Limit_Over_One_Cent:
  # u + 0,01 = 300.000,01. La reducción se limita a 90.000,00; neto 210.000,01.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $300,000.01
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $300,000.01
  assertion result.net_movable_capital_income = $210,000.01
  assertion result.deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Irregular_Cap_Clearly_Binding:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Irregular_Cap_Clearly_Binding:
  # 310.000,00: solo se reduce hasta 300.000,00 (90.000,00). Neto
  # 310.000,00 - 90.000,00 = 220.000,00. Sin tope sería 217.000,00.
  definition result.movable_capital_income_gross equals $0.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $310,000.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $310,000.00
  assertion result.net_movable_capital_income = $220,000.00
  assertion result.deductible_expenses = $0.00
```

### 3.7 Composición de todos los conceptos

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_All_Components_Combined:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_All_Components_Combined:
  # Íntegro previo 2.000,00 + renta vitalicia a los 30 años (40 % x 1.000,00 =
  # 400,00) + capital diferido (500,00 - 300,00 = 200,00) + otros 300,00
  # (con 300,00 irregulares: 30 % = 90,00) - gastos de administración 100,00
  # (tope 3 % de 10.000,00 = 300,00) = 2.000 + 400 + 200 + 300 - 100 - 90
  # = 2.710,00. El interés por aplazamiento empresarial (999,00) no suma.
  definition result.movable_capital_income_gross equals $2,000.00
  definition result.annuity_amount equals $1,000.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $300.00
  definition result.capital_received equals $500.00
  definition result.other_mobiliary_income equals $300.00
  definition result.business_deferred_payment_interest equals $999.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $100.00
  definition result.gross_income_from_securities equals $10,000.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $300.00
  assertion result.net_movable_capital_income = $2,710.00
  assertion result.deductible_expenses = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA12_Negative_Gross_Keeps_Sign:
  output result scope Navarre_movable_capital_net.NavarreMovableCapitalIncome
scope Test_Oracle_Navarra_W2NA12_Negative_Gross_Keeps_Sign:
  # Un rendimiento íntegro negativo de -1.000,00 recibido del bloque anterior
  # conserva su signo: neto -1.000,00, sin suelo $0.
  definition result.movable_capital_income_gross equals -$1,000.00
  definition result.annuity_amount equals $0.00
  definition result.annuitant_age equals 30
  definition result.temporary_annuity equals false
  definition result.annuity_duration_years equals 0.0
  definition result.premiums_paid equals $0.00
  definition result.capital_received equals $0.00
  definition result.other_mobiliary_income equals $0.00
  definition result.business_deferred_payment_interest equals $0.00
  definition result.acquired_mortis_causa equals false
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.gross_income_from_securities equals $0.00
  definition result.exempt_gross_income_from_securities equals $0.00
  definition result.irregular_mobiliary_income equals $0.00
  assertion result.net_movable_capital_income = -$1,000.00
  assertion result.deductible_expenses = $0.00
```
