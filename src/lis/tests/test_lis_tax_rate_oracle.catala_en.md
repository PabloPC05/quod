> Using Lis_tax_rate
> Using Fiscal_math

# Tests (Oracle) — W4-IS-06 Tipo de gravamen: tipo general, escala de micropymes y tipos reducidos, con las especialidades de 2026

Oracle ciego del ticket `W4-IS-06` (art. 29 de la LIS, con las especialidades de la disposición
transitoria 44.ª.2 y la remisión al art. 101). Los valores esperados de este fichero están
deducidos **a mano** del texto fijado, con la aritmética escrita junto a cada caso, y **no**
proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2).

Texto fijado: `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (BOE-A-2014-12328, commit
`c6bcc005446b5bcac10ac4994040d0e6d7af09c1`), líneas 1544-1588 (art. 29.1), 3244-3256 (art. 101),
4916-4928 (DT 44.ª.2) y 4902-4914 (DT 44.ª.1). La interfaz que se prueba es la `catala-metadata`
congelada por el Planner, con huella
`55a07a7da1cb8336ac5e6734f3342374b84d9f9d138a35728866d3f01f096061`.

## 1. Las cifras de 2026 y el motivo de que este fichero no pruebe 2025, 2027 ni 2028

El cuerpo del art. 29.1 fija el 25 por ciento general, la escala del 17 y el 20 por ciento para las
entidades con cifra de negocios inferior a 1 millón de euros y el 20 por ciento de las entidades del
art. 101. La DT 44.ª.2 desplaza esas tres cifras para los períodos impositivos que se inicien dentro
de 2026, y es la redacción que el módulo transcribe (ADR 011 §1):

| Períodos que se inicien en | Cifra de negocios < 1 M € | Entidades del art. 101 | General | Nueva creación |
| :--- | :--- | :--- | :--- | :--- |
| 2025 — DT 44.ª.1 | 21 % y 22 % | 24 % | 25 % | 15 % |
| **2026 — DT 44.ª.2** | **19 % y 21 %** | **23 %** | **25 %** | **15 %** |
| 2027 — DT 44.ª.3 | cuerpo del art. 29.1 | 22 % | 25 % | 15 % |
| 2028 — DT 44.ª.4 | cuerpo del art. 29.1 | 21 % | 25 % | 15 % |

Los períodos de 2025, 2027 y 2028 se citan y se excluyen: son apartados transitorios con efectos
escalonados, no una redacción anterior del cuerpo del artículo, y el módulo no recibe el año del
período como entrada. Por eso todos los casos de este fichero se leen como un período que se inicia
dentro de 2026.

Texto de la escala de 2026, copiado literalmente de la DT 44.ª.2.a)
(`sources/lis_27_2014/2026/BOE-A-2014-12328.md:4916-4928`): «i) Por la parte de base imponible
comprendida entre 0 y 50.000 euros, al tipo del 19 por ciento.» y «ii) Por la parte de base
imponible restante, al tipo del 21 por ciento.». El prorrateo del primer tramo es el del párrafo
siguiente: «Cuando el período impositivo tenga una duración inferior al año, la parte de la base
imponible que tributará al tipo del 19 por ciento será la resultante de aplicar a 50.000 euros la
proporción en la que se hallen el número de días del período impositivo entre 365 días, o la base
imponible del período impositivo cuando esta fuera inferior.» —con la condición de la primera
oración, que es la que §5 aplica—.

Dos consecuencias que fijan los valores esperados:

- **El límite de 50.000 euros pertenece al tramo inferior** (ADR 003 §1.2): el tramo alto arranca en
  `$50,000.00` con el 21 por ciento sobre lo que exceda, y por eso `bracket_floor + bracket_width =
  bracket_floor` del tramo siguiente en la lista que devuelve el módulo.
- **La escala de 2026 no tiene columna «Cuota íntegra»**: el cuadro del BOE de este precepto solo
  publica los dos tramos y sus tipos. La coherencia se comprueba aquí con la aritmética de la
  escala, que es `19 % × 50.000 = 9.500,00` en el límite y `9.500,00 + 21 % × exceso` por encima
  (§2), aplicando esa misma lista al *scope* genérico `Fiscal_math.ProgressiveScale` (ADR 003 §1.2,
  la cuota acumulada es la prueba de que el límite no se grava dos veces).
- **El prorrateo se calcula en `decimal` y se redondea una sola vez**, al construir el tramo, que es
  `money` (ADR 003 §3.d y §3.e): el primer límite es el redondeo al céntimo de
  `50.000 × días ÷ 365`, y ese mismo importe es la amplitud del primer tramo y el suelo del segundo.
  La proporción sólo rige «cuando el período impositivo tenga una duración inferior al año»: si el
  período dura el año entero, el primer tramo se queda en `$50,000.00` (§5).

## 2. Contraste de la escala de 2026 con la aritmética de tramos

La lista de tramos que se pasa a `Fiscal_math.ProgressiveScale` en estos cuatro casos es la de la
DT 44.ª.2 (la que el módulo debe devolver en `applicable_scale`, probada en §3 y §4). El cálculo a
mano, redondeando cada producto al céntimo (redondeo nativo de `money`, ADR 003 §3.d):

| Base | Tramo 1 (19 %, hasta 50.000,00) | Tramo 2 (21 %, resto) | Cuota |
| :--- | :--- | :--- | :--- |
| $49,999.99 | 49.999,99 × 19 % = 9.499,9981 → 9.500,00 | exceso 0 | $9,500.00 |
| $50,000.00 | 50.000,00 × 19 % = 9.500,00 | exceso 0 | $9,500.00 |
| $50,000.01 | 9.500,00 | 0,01 × 21 % = 0,0021 → 0,00 | $9,500.00 |
| $100,000.00 | 9.500,00 | 50.000,00 × 21 % = 10.500,00 | $20,000.00 |

La cuota no se mueve entre `$49,999.99`, `$50,000.00` y `$50,000.01`: es exactamente lo que exige
ADR 003 §1.2 (en el límite, la cuota es la del tramo inferior y el tramo alto aporta cero) y es la
prueba de que el límite no se grava dos veces.

```catala
#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Scale_Cuota_49_999_99:
  output result scope Fiscal_math.ProgressiveScale

scope Test_Lis_Tax_Rate_Oracle_Scale_Cuota_49_999_99:
  definition result.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Absent -- applicable_rate: 21% }
  ]
  definition result.base_amount equals $49,999.99
  assertion result.scale_gross_tax = $9,500.00

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Scale_Cuota_50_000_00:
  output result scope Fiscal_math.ProgressiveScale

scope Test_Lis_Tax_Rate_Oracle_Scale_Cuota_50_000_00:
  definition result.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Absent -- applicable_rate: 21% }
  ]
  definition result.base_amount equals $50,000.00
  assertion result.scale_gross_tax = $9,500.00

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Scale_Cuota_50_000_01:
  output result scope Fiscal_math.ProgressiveScale

scope Test_Lis_Tax_Rate_Oracle_Scale_Cuota_50_000_01:
  definition result.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Absent -- applicable_rate: 21% }
  ]
  definition result.base_amount equals $50,000.01
  assertion result.scale_gross_tax = $9,500.00

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Scale_Cuota_100_000_00:
  output result scope Fiscal_math.ProgressiveScale

scope Test_Lis_Tax_Rate_Oracle_Scale_Cuota_100_000_00:
  definition result.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Absent -- applicable_rate: 21% }
  ]
  definition result.base_amount equals $100,000.00
  assertion result.scale_gross_tax = $20,000.00
```

## 3. La escala de 2026 en un período de duración igual al año

`net_turnover_previous_period = $0.00` es una cifra de negocios «inferior a 1 millón de euros»
(art. 29.1 y DT 44.ª.2.a)) y `tax_period_days = 365` es un período que ya dura el año entero, así que
el párrafo del prorrateo no llega a aplicarse (§5) y el primer límite se queda en los 50.000 euros,
que es el mismo importe que daría la proporción `50.000 × 365 ÷ 365`. La entidad no es patrimonial
(no le alcanza el último párrafo del art. 29.1), no es de nueva creación y cumple
el art. 101 (0 < 10 millones, art. 101.1). El resultado son dos tramos: `$0.00` con amplitud
`$50,000.00` al 19 por ciento y `$50,000.00` sin techo al 21 por ciento. `single_tax_rate_applies` es
`false` porque el tipo que se aplica es la escala y no un tipo único.

```catala
#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Scale_Full_Year_2026:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Scale_Full_Year_2026:
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Absent -- applicable_rate: 21% }
  ]
```

## 4. El umbral de la cifra de negocios: `$1,000,000.00` y `$10,000,000.00`

El primer umbral es el del art. 29.1 («cuyo importe neto de la cifra de negocios del período
impositivo inmediato anterior sea inferior a 1 millón de euros»), que la DT 44.ª.2.a) reproduce. El
texto dice **inferior**, así que `$1,000,000.00` queda fuera: ADR 003 §1.1 («inferior a N» es
`< N`). El segundo umbral es el del art. 101.1 («sea inferior a 10 millones de euros»), y aquí entra
como dato del llamador en `entity_meets_article_101`: por eso los casos lo aportan coherente con la
cifra de negocios (verdadero hasta `$9,999,999.99` y falso desde `$10,000,000.00`).

| Caso | Cifra de negocios | art. 101 | Escala | Tipo único | Cálculo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 4.1 | `$0.01` | true | sí (19/21) | — | 0,01 < 1 M: la escala no depende de la base |
| 4.2 | `$999,999.99` | true | sí (19/21) | — | 999.999,99 < 1 M |
| 4.3 | `$1,000,000.00` | true | no | 23 % | no es «inferior a 1 M»; sí «inferior a 10 M» → DT 44.ª.2.b) |
| 4.4 | `$1,000,000.01` | true | no | 23 % | idem |
| 4.5 | `$9,999,999.99` | true | no | 23 % | 9.999.999,99 < 10 M → DT 44.ª.2.b) |
| 4.6 | `$10,000,000.00` | false | no | 25 % | no es «inferior a 10 M» → ni art. 101 ni escala → tipo general |
| 4.7 | `$10,000,000.01` | false | no | 25 % | idem |

```catala
#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Turnover_0_01:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Turnover_0_01:
  definition result.net_turnover_previous_period equals $0.01
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Absent -- applicable_rate: 21% }
  ]

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Turnover_999_999_99:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Turnover_999_999_99:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Absent -- applicable_rate: 21% }
  ]

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Turnover_1_000_000_00:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Turnover_1_000_000_00:
  definition result.net_turnover_previous_period equals $1,000,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
  assertion result.single_tax_rate = 23%

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Turnover_1_000_000_01:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Turnover_1_000_000_01:
  definition result.net_turnover_previous_period equals $1,000,000.01
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
  assertion result.single_tax_rate = 23%

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Turnover_9_999_999_99:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Turnover_9_999_999_99:
  definition result.net_turnover_previous_period equals $9,999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
  assertion result.single_tax_rate = 23%

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Turnover_10_000_000_00:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Turnover_10_000_000_00:
  definition result.net_turnover_previous_period equals $10,000,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
  assertion result.single_tax_rate = 25%

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Turnover_10_000_000_01:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Turnover_10_000_000_01:
  definition result.net_turnover_previous_period equals $10,000,000.01
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
  assertion result.single_tax_rate = 25%
```

## 5. El prorrateo del primer tramo: los 365 días

El párrafo segundo del art. 29.1 y el de la DT 44.ª.2.a) fijan el primer límite como
`50.000 × días ÷ 365`, «o la base imponible del período impositivo cuando esta fuera inferior», pero
**sólo cuando el período impositivo tenga una duración inferior al año**: «Cuando el período
impositivo tenga una duración inferior al año, la parte de la base imponible que tributará al tipo
del 19 por ciento será la resultante de aplicar a 50.000 euros la proporción en la que se hallen el
número de días del período impositivo entre 365 días, o la base imponible del período impositivo
cuando esta fuera inferior.» (`sources/lis_27_2014/2026/BOE-A-2014-12328.md:4924`). La condición es
del precepto, no del intérprete, y el art. 27 la hace operativa: el período «coincidirá con el
ejercicio económico de la entidad» (`:1518`) y «no excederá de 12 meses» (`:1534`). Un ejercicio
económico que empieza el 1 de enero de un año bisiesto y acaba el 31 de diciembre tiene 366 días y
sigue siendo un año entero: no es un período «de duración inferior al año», no hay proporción que
aplicar y el tramo del 19 por ciento se queda en los 50.000 euros. Prorratearlo daría 50.136,99
euros, un límite por encima de los 50.000 que el precepto no autoriza.

Ese «o la base imponible del período impositivo cuando esta fuera inferior» no añade ninguna entrada
al módulo: si la base es inferior al límite prorrateado, todo el exceso cae dentro del primer tramo y
el segundo aporta cero, que es exactamente lo que hace `Fiscal_math.ProgressiveScale` con la lista
que devuelve el módulo. El divisor 365 es constante (no hay división por una entrada del llamador).

Cálculo a mano del primer límite `50.000 × días ÷ 365`, redondeado una sola vez al céntimo
(ADR 003 §3.d):

| Caso | Días | ¿Período inferior al año? | Producto y cociente exacto | Primer límite |
| :--- | :--- | :--- | :--- | :--- |
| 5.1 | 364 | sí | 18.200.000 ÷ 365 = 49.863,0136986… | $49,863.01 |
| 5.2 | 366 | **no**: año bisiesto completo, de 12 meses | la proporción no se aplica | $50,000.00 |
| 5.3 | 180 | sí | 9.000.000 ÷ 365 = 24.657,5342465… | $24,657.53 |
| 5.4 | 181 | sí | 9.050.000 ÷ 365 = 24.794,5205479… | $24,794.52 |
| 5.5 | 1 | sí | 50.000 ÷ 365 = 136,9863013… | $136.99 |
| 5.6 | 0 | sí (0 < 365) | 0 ÷ 365 = 0 | $0.00 |

Notas de los casos extremos. **366 días** es el borde superior del umbral de los 365 días: el período
dura el año entero (art. 27.1 y 27.3) y por eso el primer tramo vale los 50.000 euros, no los
50.136,99 que daría la proporción. Es justo el valor que separa el prorrateo que el párrafo autoriza
(364 días) del que no autoriza. **0 días** no es un período impositivo posible (el art. 27 exige un
período) y el caso sólo comprueba que el módulo no divide por cero ni devuelve un tramo negativo: la
proporción es cero y el límite es `$0.00`.

```catala
#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Prorate_364_Days:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Prorate_364_Days:
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 364
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $49,863.01 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $49,863.01 -- bracket_width: Absent -- applicable_rate: 21% }
  ]

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Prorate_366_Days:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Prorate_366_Days:
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 366
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Absent -- applicable_rate: 21% }
  ]

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Prorate_180_Days:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Prorate_180_Days:
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 180
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $24,657.53 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $24,657.53 -- bracket_width: Absent -- applicable_rate: 21% }
  ]

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Prorate_181_Days:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Prorate_181_Days:
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 181
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $24,794.52 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $24,794.52 -- bracket_width: Absent -- applicable_rate: 21% }
  ]

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Prorate_1_Day:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Prorate_1_Day:
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 1
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $136.99 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $136.99 -- bracket_width: Absent -- applicable_rate: 21% }
  ]

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Prorate_0_Days:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Prorate_0_Days:
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 0
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $0.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 21% }
  ]
```

## 6. La cadena de excepciones y el orden en que cada una prevalece

El art. 29.1 encadena sus reglas con «excepto», «salvo» y «no obstante», y la DT 44.ª.2 remite a
ellas («salvo que deban tributar a un tipo diferente del general»). En 2026 el orden que se deduce
del texto es:

1. **Tipo general, 25 por ciento** («El tipo general de gravamen … será el 25 por ciento»). Regla de
   cierre: es el tipo de las entidades que no entran en ninguna de las siguientes.
2. **Escala 19/21 para las entidades con cifra de negocios inferior a 1 millón de euros** (DT 44.ª.2
   a), «salvo que de acuerdo con lo previsto en este artículo deban tributar a un tipo diferente del
   general»).
3. **23 por ciento de las entidades del art. 101** (DT 44.ª.2.b), «salvo que deban tributar a un tipo
   diferente del general»). Alcance: las entidades del art. 101 con cifra de negocios entre 1 y 10
   millones de euros, que son las que **no** entran en la escala. Una entidad de cifra de negocios
   inferior a 1 millón cumple también el art. 101 (es inferior a 10 millones, art. 101.1), de modo
   que leer el 23 por ciento como prevaleciente sobre la escala dejaría la escala del apartado 2 sin
   un solo supuesto de aplicación —y con ella el tramo prorrateado de 50.000 euros y el 19 por
   ciento—, que es justo lo que la DT 44.ª.2.a) regula. La escala es además el tipo más favorable y
   la regla especial (cifra de negocios < 1 M ⊂ < 10 M) prevalece sobre la general.
4. **15 por ciento de las entidades de nueva creación**, «en el primer período impositivo en que la
   base imponible resulte positiva y en el siguiente …, excepto si … deban tributar a un tipo
   inferior». Ningún tipo del artículo es inferior al 15 por ciento, así que el 15 por ciento
   prevalece sobre el 25, el 23 y la escala 19/21. El ordinal de la entrada es el del período con
   base positiva (1 y 2 lo disfrutan; 3 ya no).
5. **Entidad patrimonial**: el último párrafo del art. 29.1 («Los tipos de gravamen del 20 por
   ciento, 17 por ciento y del 15 por ciento previstos en este apartado no resultarán de aplicación a
   aquellas entidades que tengan la consideración de entidad patrimonial»), leído con la remisión de
   la DT 44.ª.2, excluye los tipos del 19, 21, 23 y 15 por ciento y devuelve la entidad al 25 por
   ciento general. Es coherente con el art. 101.1, párrafo segundo, que excluye a las patrimoniales
   del régimen de entidades de reducida dimensión: por eso los casos de patrimonial llevan
   `entity_meets_article_101 = false`.

| Caso | Nueva creación | Ordinal | Patrimonial | Cifra de negocios | art. 101 | Resultado | Cálculo |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 6.1 | sí | 1 | no | `$500,000.00` | true | 15 % | primer período con base positiva |
| 6.2 | sí | 2 | no | `$500,000.00` | true | 15 % | «y en el siguiente» |
| 6.3 | sí | 3 | no | `$500,000.00` | true | escala 19/21 | tercer período: se acaba el 15 % y manda la escala |
| 6.4 | sí | 1 | no | `$5,000,000.00` | true | 15 % | 15 < 23: «excepto si … deban tributar a un tipo inferior» |
| 6.5 | sí | 1 | no | `$50,000,000.00` | false | 15 % | 15 < 25 |
| 6.6 | no | 0 | sí | `$500,000.00` | false | 25 % | art. 29.1 último párrafo: la patrimonial no usa la escala |
| 6.7 | sí | 1 | sí | `$300,000.00` | false | 25 % | el último párrafo excluye también el 15 % |
| 6.8 | no | 0 | sí | `$5,000,000.00` | false | 25 % | patrimonial fuera del art. 101 y de la escala |
| 6.9 | no | 0 | no | `$20,000,000.00` | false | 25 % | tipo general |

```catala
#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_New_Creation_Ordinal_1:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_New_Creation_Ordinal_1:
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 1
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
  assertion result.single_tax_rate = 15%

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_New_Creation_Ordinal_2:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_New_Creation_Ordinal_2:
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 2
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
  assertion result.single_tax_rate = 15%

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_New_Creation_Ordinal_3:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_New_Creation_Ordinal_3:
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 3
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Absent -- applicable_rate: 21% }
  ]

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_New_Creation_Beats_Article_101:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_New_Creation_Beats_Article_101:
  definition result.net_turnover_previous_period equals $5,000,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 1
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
  assertion result.single_tax_rate = 15%

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_New_Creation_Beats_General_Rate:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_New_Creation_Beats_General_Rate:
  definition result.net_turnover_previous_period equals $50,000,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 1
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
  assertion result.single_tax_rate = 15%

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Asset_Holding_Excludes_Scale:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Asset_Holding_Excludes_Scale:
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals true
  definition result.tax_period_days equals 365
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
  assertion result.single_tax_rate = 25%

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Asset_Holding_Excludes_New_Creation:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Asset_Holding_Excludes_New_Creation:
  definition result.net_turnover_previous_period equals $300,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 1
  definition result.entity_is_asset_holding_entity equals true
  definition result.tax_period_days equals 365
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
  assertion result.single_tax_rate = 25%

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Asset_Holding_Above_One_Million:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Asset_Holding_Above_One_Million:
  definition result.net_turnover_previous_period equals $5,000,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals true
  definition result.tax_period_days equals 365
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
  assertion result.single_tax_rate = 25%

#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_General_Rate:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_General_Rate:
  definition result.net_turnover_previous_period equals $20,000,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
  assertion result.single_tax_rate = 25%
```

## 7. Cifra de negocios negativa (clase de entrada `negative_money`)

La cifra de negocios no puede ser negativa en la contabilidad, pero el módulo recibe un `money` del
llamador y la clase de borde `negative_money` del ticket exige el literal negativo. La comparación
del art. 29.1 es «inferior a 1 millón de euros» y un importe negativo la cumple: no hay suelo legal
que lo excluya, así que el caso debe dar la escala de 2026 sin `Conflict` (ADR 003 §1.1: «inferior
a N» es `< N`, sin más).

```catala
#[test]
declaration scope Test_Lis_Tax_Rate_Oracle_Negative_Turnover:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_Lis_Tax_Rate_Oracle_Negative_Turnover:
  definition result.net_turnover_previous_period equals -$1,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Absent -- applicable_rate: 21% }
  ]
```

## 8. Lo que este fichero no prueba y por qué

- **Los tipos de los apartados 29.2 a 29.7** (cooperativas fiscalmente protegidas, entidades de la
  Ley 49/2002, sociedades de inversión de capital variable, entidades de crédito y de hidrocarburos,
  Zona Especial Canaria): quedan fuera del alcance del ticket (ADR 011 §1) y el módulo no recibe
  ninguna entrada que los active.
- **La escala del cuerpo del art. 29.1 (17 % y 20 %) y el 20 por ciento del art. 101**: desplazados
  por la DT 44.ª.2 para 2026; se prueban como referencia temporal en la tabla de §1, no como
  resultado del módulo.
- **Las exclusiones subjetivas de las entidades de nueva creación** (actividad previa de una entidad
  vinculada del art. 18, persona física con participación superior al 50 por ciento, pertenencia a un
  grupo del art. 42 del Código de Comercio): son hechos del llamador y entran ya resueltos en
  `entity_is_newly_created`; el art. 29.1 sólo manda qué tipo aplica cuando la entidad sí es de nueva
  creación.
- **La base imponible superior a cero**: el módulo no recibe base imponible —el «o la base imponible
  del período impositivo cuando esta fuera inferior» del prorrateo lo resuelve la propia escala al
  aplicarse (ver §5)—, de modo que la cuota del impuesto se prueba en el *scope* que la calcule.
