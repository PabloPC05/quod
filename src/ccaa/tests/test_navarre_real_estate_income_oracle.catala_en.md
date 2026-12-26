> Using Navarre_real_estate_income

# Tests (Oracle) — W2-NA-10 Navarra: rendimiento del capital inmobiliario (arts. 24, 25 y 26)

**Oracle ciego.** Los valores esperados se calculan a mano desde el texto fijado y la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/navarra.json` (huella
`a81f87257ec405b3c829b1f7a68d4d7a24c4debb7885b9f8ed31aa1536287c72`). No se ha leído el módulo del
Coder ni sus tests; si un caso falla, se escala en el cierre JSON del ticket y no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/navarra/BON-n-2008-90013.md` (BON-n-2008-90013, commit
`5e54720246ed751d514d34ea7335c2b88a78725c`), artículos **24** (línea 813), **25** (línea 819) y
**26** (línea 863). La interfaz es la de `declaration scope NavarreRealEstateIncome`.

## 1. Lectura literal y aritmética

1. **Art. 24 — rendimiento íntegro.** «el importe que por todos los conceptos deba satisfacer el
   arrendatario ..., incluido ... el correspondiente a todos aquellos bienes cuyo uso resulte cedido
   junto al inmueble, excluido el Impuesto sobre el Valor Añadido». Por eso
   `gross_amount = rent_amount + amounts_paid_by_tenant - vat_amount`, todo en `decimal`; la salida
   `gross_rental_income` eleva una sola vez a `money`.
2. **Art. 25.1 — gastos necesarios, deterioro y exceso.** El total a deducir
   (`necessary_expenses + depreciation + excess_expenses_from_prior_years`) no puede exceder el
   rendimiento íntegro de cada bien. El exceso se arrastra a los cuatro años siguientes;
   `excess_expenses_to_carry_forward = max(0, gastos - íntegro)` y el rendimiento tras 25.1 es
   `max(0, íntegro - gastos)`. El texto manda aplicar primero los gastos del período, pero como el
   exceso arrastrado y el del período comparten el mismo tope del íntegro, el importe total que
   queda por deducir es el mismo.
3. **Art. 25.2 — reducción por vivienda.** El 90 % es la elevación del 70 % del párrafo primero
   cuando además la vivienda está en zona de mercado residencial tensionado; el 50 % de la letra b)
   exige zona tensionada y vivienda permanente. Se evitan en este fichero las combinaciones en que
   concurren a la vez los supuestos de las letras a) y b), cuya prelación es la duda D-4 del
   Planner. El porcentaje se aplica en `decimal`: `neto * (1 - tipo)`.
4. **Art. 25.3 — reducción por irregularidad.** «Una vez aplicada ... la reducción del apartado
   anterior»: se aplica después de la del 25.2. Es el 30 % de `irregular_rental_income` con el tope
   de `$300,000.00` en los rendimientos íntegros; «en ningún caso» se aplica si el cobro es
   fraccionado (`income_collected_in_installments = true`). Los casos combinan la reducción solo
   cuando el importe irregular es menor que el neto tras 25.2, para que la base del 30 % no dependa
   de la lectura neta/íntegra de la duda de interfaz. El resultado se acota en `$0` (lectura
   congelada de D-4).
5. **Art. 26 — usufructo a favor de cónyuge, pareja o parientes hasta el tercer grado.** Si el
   grado es 1, 2 o 3, el rendimiento neto no puede ser inferior al valor a efectos del ISD. Se prueba
   con las reducciones de los apartados 2 y 3 a cero para no depender de la frase «con aplicación,
   en su caso, ... del apartado 3». La comparación se hace en `decimal` y se eleva al final.
6. **Redondeo único.** Todos los intermedios van en `decimal`; cada salida se convierte a `money`
   una sola vez (ADR 003 §3.d). El redondeo de `money` es al céntimo más próximo, mitad alejándose
   de cero (`src/core/fiscal_types.catala_en.md` §4).

## 2. Frontera del art. 25.3: `$300,000.00`

| Caso | `irregular_rental_income` | 30 % con tope | Neto sobre íntegro `$1,000,000.00` |
| :--- | ---: | ---: | ---: |
| u − 0,01 | `$299,999.99` | 89.999,997 | 910.000,003 → `$910,000.00` |
| u | `$300,000.00` | 90.000,00 | `$910,000.00` |
| u + 0,01 | `$300,000.01` | 90.000,00 (tope) | `$910,000.00` |
| exceso claro | `$310,000.00` | 90.000,00 (tope) | `$910,000.00` (sin tope sería 907.000) |

## 3. Casos

### 3.1 Art. 24 y 25.1 — íntegro, gastos y exceso

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Gross_And_Expenses_Basic:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Gross_And_Expenses_Basic:
  # 1.000,00 + 100,00 - 210,00 (IVA) = 890,00 de rendimiento íntegro.
  # Gastos: 100,00 + 50,00 = 150,00; neto 890,00 - 150,00 = 740,00.
  definition result.rent_amount equals $1,000.00
  definition result.amounts_paid_by_tenant equals $100.00
  definition result.vat_amount equals $210.00
  definition result.necessary_expenses equals $100.00
  definition result.depreciation equals $50.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $890.00
  assertion result.net_real_estate_income = $740.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Expenses_Exceed_Gross:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Expenses_Exceed_Gross:
  # Íntegro 500,00; gastos 400,00 + 200,00 = 600,00. Exceso no deducible 100,00; neto 0,00.
  definition result.rent_amount equals $500.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $400.00
  definition result.depreciation equals $200.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $500.00
  assertion result.net_real_estate_income = $0.00
  assertion result.excess_expenses_to_carry_forward = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Expenses_Equal_Gross:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Expenses_Equal_Gross:
  # Gastos = íntegro = 500,00: no hay exceso ni rendimiento neto.
  definition result.rent_amount equals $500.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $300.00
  definition result.depreciation equals $200.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $500.00
  assertion result.net_real_estate_income = $0.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Prior_Excess_Combined_With_Current:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Prior_Excess_Combined_With_Current:
  # Íntegro 500,00; gastos del período 300,00 + 100,00 = 400,00 (primero) y
  # exceso de años anteriores 250,00. Deducción total 400,00 + 100,00 = 500,00;
  # quedan por arrastrar 150,00 del exceso anterior. Neto 0,00.
  definition result.rent_amount equals $500.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $300.00
  definition result.depreciation equals $100.00
  definition result.excess_expenses_from_prior_years equals $250.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $500.00
  assertion result.net_real_estate_income = $0.00
  assertion result.excess_expenses_to_carry_forward = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Prior_Excess_Within_Gross:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Prior_Excess_Within_Gross:
  # Íntegro 1.000,00; gastos del período 400,00 + 100,00 = 500,00 y exceso
  # anterior 200,00: total 700,00 <= 1.000,00. Neto 300,00 y nada que arrastrar.
  definition result.rent_amount equals $1,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $400.00
  definition result.depreciation equals $100.00
  definition result.excess_expenses_from_prior_years equals $200.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $1,000.00
  assertion result.net_real_estate_income = $300.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

### 3.2 Art. 25.2 — reducciones por vivienda

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Housing_Intermediated_70:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Housing_Intermediated_70:
  # Neto previo 1.000,00 - 200,00 = 800,00; intermediado sin zona tensionada:
  # 70 % de reducción; queda 800,00 x 0,30 = 240,00.
  definition result.rent_amount equals $1,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $200.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals true
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $1,000.00
  assertion result.net_real_estate_income = $240.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Housing_Intermediated_Tensioned_90:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Housing_Intermediated_Tensioned_90:
  # Neto previo 800,00; intermediado y zona tensionada: 90 %; queda 800,00 x 0,10 = 80,00.
  definition result.rent_amount equals $1,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $200.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals true
  definition result.tensioned_residential_market_zone equals true
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $1,000.00
  assertion result.net_real_estate_income = $80.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Housing_Permanent_Tensioned_50:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Housing_Permanent_Tensioned_50:
  # Neto previo 800,00; zona tensionada y vivienda permanente sin intermediación:
  # 50 %; queda 800,00 x 0,50 = 400,00.
  definition result.rent_amount equals $1,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $200.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals true
  definition result.permanent_housing_lease equals true
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $1,000.00
  assertion result.net_real_estate_income = $400.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Housing_Tensioned_Not_Permanent:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Housing_Tensioned_Not_Permanent:
  # Zona tensionada sin intermediación y sin vivienda permanente: no concurre
  # ninguno de los supuestos de las letras a) y b); neto 800,00 sin reducción.
  definition result.rent_amount equals $1,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $200.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals true
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $1,000.00
  assertion result.net_real_estate_income = $800.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Housing_On_Zero_Net:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Housing_On_Zero_Net:
  # Íntegro = gastos = 1.000,00: el neto previo es 0,00 y la reducción de
  # vivienda no genera negativo; neto 0,00 y exceso 0,00.
  definition result.rent_amount equals $1,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $1,000.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals true
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $1,000.00
  assertion result.net_real_estate_income = $0.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

### 3.3 Art. 25.3 — reducción por irregularidad y tope `$300,000.00`

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Irregular_30_Percent:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Irregular_30_Percent:
  # Neto 10.000,00 - 2.000,00 = 8.000,00. Rentas irregulares 3.000,00 <= 8.000,00
  # y sin cobro fraccionado: reducción 30 % x 3.000,00 = 900,00; neto 7.100,00.
  definition result.rent_amount equals $10,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $2,000.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $3,000.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $10,000.00
  assertion result.net_real_estate_income = $7,100.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Irregular_Not_Applicable_If_Installments:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Irregular_Not_Applicable_If_Installments:
  # Mismo neto de 8.000,00 pero cobro fraccionado: «en ningún caso» hay
  # reducción del 30 %; neto 8.000,00.
  definition result.rent_amount equals $10,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $2,000.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $3,000.00
  definition result.income_collected_in_installments equals true
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $10,000.00
  assertion result.net_real_estate_income = $8,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Irregular_Zero:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Irregular_Zero:
  # Sin rentas irregulares (0,00) no hay reducción; neto 8.000,00.
  definition result.rent_amount equals $10,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $2,000.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $10,000.00
  assertion result.net_real_estate_income = $8,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Cascade_Housing_Then_Irregular:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Cascade_Housing_Then_Irregular:
  # Art. 25.2 primero: 100.000,00 x (1 - 0,70) = 30.000,00.
  # Art. 25.3 después: 10.000,00 x 30 % = 3.000,00. Neto 30.000,00 - 3.000,00 = 27.000,00.
  # Si se aplicara el 30 % antes del 70 % saldría 29.100,00; el texto manda el orden
  # de los apartados («Una vez aplicada ... la reducción del apartado anterior»).
  definition result.rent_amount equals $100,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $0.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals true
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $10,000.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $100,000.00
  assertion result.net_real_estate_income = $27,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Irregular_Limit_Under_One_Cent:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Irregular_Limit_Under_One_Cent:
  # u - 0,01 = 299.999,99. Reducción 30 % = 89.999,997; neto decimal
  # 1.000.000,00 - 89.999,997 = 910.000,003 -> $910,000.00.
  definition result.rent_amount equals $1,000,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $0.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $299,999.99
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $1,000,000.00
  assertion result.net_real_estate_income = $910,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Irregular_Limit_At:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Irregular_Limit_At:
  # u = 300.000,00. Reducción 30 % x 300.000,00 = 90.000,00; neto 910.000,00.
  definition result.rent_amount equals $1,000,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $0.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $300,000.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $1,000,000.00
  assertion result.net_real_estate_income = $910,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Irregular_Limit_Over_One_Cent:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Irregular_Limit_Over_One_Cent:
  # u + 0,01 = 300.000,01. Al exceso sobre 300.000,00 «no se le aplicará
  # reducción alguna»: reducción 90.000,00; neto 910.000,00.
  definition result.rent_amount equals $1,000,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $0.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $300,000.01
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $1,000,000.00
  assertion result.net_real_estate_income = $910,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Irregular_Cap_Clearly_Binding:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Irregular_Cap_Clearly_Binding:
  # 310.000,00: solo se reduce el tramo hasta 300.000,00 (90.000,00). Neto
  # 1.000.000,00 - 90.000,00 = 910.000,00. Sin tope sería 907.000,00.
  definition result.rent_amount equals $1,000,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $0.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $310,000.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $1,000,000.00
  assertion result.net_real_estate_income = $910,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Irregular_Below_Cap:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Irregular_Below_Cap:
  # 100.000,00: 30 % = 30.000,00; neto 100.000,00 - 30.000,00 = 70.000,00.
  definition result.rent_amount equals $100,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $0.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $100,000.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $100,000.00
  assertion result.net_real_estate_income = $70,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

### 3.4 Art. 26 — suelo del valor a efectos del ISD

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Usufruct_Degree_One_Floor:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Usufruct_Degree_One_Floor:
  # Neto 10.000,00 - 2.000,00 = 8.000,00; grado 1 (cónyuge o pariente de primer
  # grado) y valor ISD 12.000,00: el neto no puede ser inferior, luego 12.000,00.
  definition result.rent_amount equals $10,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $2,000.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $12,000.00
  definition result.related_party_degree equals 1
  assertion result.gross_rental_income = $10,000.00
  assertion result.net_real_estate_income = $12,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Usufruct_Degree_Three_Floor:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Usufruct_Degree_Three_Floor:
  # Tercer grado inclusive: también alcanzado; neto 8.000,00 elevado a 12.000,00.
  definition result.rent_amount equals $10,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $2,000.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $12,000.00
  definition result.related_party_degree equals 3
  assertion result.gross_rental_income = $10,000.00
  assertion result.net_real_estate_income = $12,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Usufruct_Degree_Four_No_Floor:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Usufruct_Degree_Four_No_Floor:
  # Cuarto grado: fuera del art. 26; el neto se queda en 8.000,00 aunque el valor
  # del usufructo sea 12.000,00.
  definition result.rent_amount equals $10,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $2,000.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $12,000.00
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $10,000.00
  assertion result.net_real_estate_income = $8,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Usufruct_Equal_Net:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Usufruct_Equal_Net:
  # Valor ISD igual al neto (8.000,00): el suelo no altera el resultado.
  definition result.rent_amount equals $10,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $2,000.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $8,000.00
  definition result.related_party_degree equals 1
  assertion result.gross_rental_income = $10,000.00
  assertion result.net_real_estate_income = $8,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Usufruct_Below_Net:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Usufruct_Below_Net:
  # Valor ISD 5.000,00 inferior al neto 8.000,00: prevalece el neto.
  definition result.rent_amount equals $10,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $2,000.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $5,000.00
  definition result.related_party_degree equals 2
  assertion result.gross_rental_income = $10,000.00
  assertion result.net_real_estate_income = $8,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarra_W2NA10_Usufruct_Negative_Value_Out_Of_Domain:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome
scope Test_Oracle_Navarra_W2NA10_Usufruct_Negative_Value_Out_Of_Domain:
  # Evidencia de la clase negative_money: un valor ISD negativo (-$500.00) es un
  # dato fuera de dominio que no rebaja un neto positivo de 8.000,00. El suelo
  # max(8.000,00; -500,00) deja 8.000,00.
  definition result.rent_amount equals $10,000.00
  definition result.amounts_paid_by_tenant equals $0.00
  definition result.vat_amount equals $0.00
  definition result.necessary_expenses equals $2,000.00
  definition result.depreciation equals $0.00
  definition result.excess_expenses_from_prior_years equals $0.00
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals -$500.00
  definition result.related_party_degree equals 1
  assertion result.gross_rental_income = $10,000.00
  assertion result.net_real_estate_income = $8,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00
```
