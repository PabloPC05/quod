> Using Lis_tax_rate
> Using Fiscal_math

# Tests de frontera — `Lis_tax_rate` (W4-IS-06, art. 29.1 LIS, art. 101 LIS y DT 44.ª.2)

Cubre el tipo general del 25 por ciento, la escala de micropymes del 19 y el 21 por ciento con el
prorrateo por días del período impositivo, el 23 por ciento de las entidades del artículo 101 y el
15 por ciento de las entidades de nueva creación, en la redacción de los períodos impositivos que
se inicien dentro de 2026.

Umbrales del backlog y cómo se prueban:

| Umbral | Precepto | Puntos probados |
| :--- | :--- | :--- |
| `$0` | art. 29.1.a) y DT 44.ª.2.a) i) | `$0.00` y `$0.01` |
| `$1,000,000.00` | art. 29.1 | `$999,999.99`, `$1,000,000.00`, `$1,000,000.01` |
| `$10,000,000.00` | art. 101.1 | `$9,999,999.99`, `$10,000,000.00`, `$10,000,000.01` |
| `$50,000.00` | art. 29.1.a) y DT 44.ª.2.a) i) | `$49,999.99`, `$50,000.00`, `$50,000.01` |
| 365 días | art. 29.1, párrafo segundo | 364, 365 y 366 días |
| 25 %, 23 %, 21 %, 19 %, 15 % | art. 29.1 y DT 44.ª.2 | un caso por tipo, más el 19 y el 21 por tramo |

Los dos umbrales de la cifra de negocios se comprueban sobre la entrada del llamador: el artículo
101.1 no es un cálculo del `scope` sino el hecho `entity_meets_article_101`, así que los casos del
millón y de los diez millones fijan qué régimen de tipos rige a cada lado de la frontera, con el
booleano en el valor que la ley impone. Los importes de cuota se obtienen aplicando la escala
publicada con `Fiscal_math.ProgressiveScale`, que es como la consume el resto del proyecto.

## 1. El tipo general y las fronteras de la cifra de negocios

```catala
# Art. 29.1, párrafo primero: el millón exacto ya no es «inferior a 1 millón de euros», así que la
# entidad no entra en la escala y tributa al tipo general del 25 por ciento.
#[test]
declaration scope Test_W4IS06_General_Rate_1M_Turnover:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_General_Rate_1M_Turnover:
  definition result.net_turnover_previous_period equals $1,000,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.25
  assertion result.single_tax_rate_applies = true
  assertion result.scale_applies = false

# Art. 29.1, párrafo primero, y DT 44.ª.2: con una cifra de negocios de `$999,999.99` la entidad
# sí es micropyme y rige la escala de la disposición transitoria; la entidad cumple además el art.
# 101, y la escala gana al 23 por ciento porque el texto excluye ese tipo «si … deban tributar a un
# tipo diferente del general». El tipo único conserva el 25 por ciento con el booleano en falso.
#[test]
declaration scope Test_W4IS06_Scala_Micropyme_Justo_Por_Debajo_De_1M:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_Scala_Micropyme_Justo_Por_Debajo_De_1M:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.25
  assertion result.single_tax_rate_applies = false
  assertion result.scale_applies = true

# Art. 29.1, párrafo primero, y DT 44.ª.2.b): con `$1,000,000.01` la escala ya no alcanza a la
# entidad y, si cumple el art. 101, tributa al 23 por ciento.
#[test]
declaration scope Test_W4IS06_Art101_Turnover_Justo_Por_Encima_De_1M:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_Art101_Turnover_Justo_Por_Encima_De_1M:
  definition result.net_turnover_previous_period equals $1,000,000.01
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.23
  assertion result.single_tax_rate_applies = true
  assertion result.scale_applies = false

# Art. 101.1: una cifra de negocios de `$9,999,999.99` es inferior a 10 millones de euros y la
# entidad del art. 101 tributa al 23 por ciento.
#[test]
declaration scope Test_W4IS06_Art101_Turnover_10M_Menos_001:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_Art101_Turnover_10M_Menos_001:
  definition result.net_turnover_previous_period equals $9,999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.23
  assertion result.single_tax_rate_applies = true
  assertion result.scale_applies = false

# Art. 101.1: los 10 millones de euros exactos dejan de ser «inferiores a 10 millones», la entidad
# no cumple el artículo y vuelve al tipo general del 25 por ciento.
#[test]
declaration scope Test_W4IS06_Art101_Turnover_10M:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_Art101_Turnover_10M:
  definition result.net_turnover_previous_period equals $10,000,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.25
  assertion result.single_tax_rate_applies = true
  assertion result.scale_applies = false

# Art. 101.1: por encima de los 10 millones de euros la entidad tampoco cumple el artículo y
# tributa al tipo general.
#[test]
declaration scope Test_W4IS06_General_Rate_Turnover_10M_Mas_001:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_General_Rate_Turnover_10M_Mas_001:
  definition result.net_turnover_previous_period equals $10,000,000.01
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.25
  assertion result.single_tax_rate_applies = true
  assertion result.scale_applies = false

# Una cifra de negocios negativa de `-$1,234.56` es, literalmente, inferior a 1 millón de euros, así
# que la escala de micropymes le alcanza; el `scope` no inventa un suelo para una magnitud que el
# texto legal no acota y el llamador no debería entregar negativa.
#[test]
declaration scope Test_W4IS06_Turnover_Negativo:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_Turnover_Negativo:
  definition result.net_turnover_previous_period equals -$1,234.56
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.25
  assertion result.single_tax_rate_applies = false
  assertion result.scale_applies = true
```

## 2. Las entidades de nueva creación y las entidades patrimoniales

```catala
# Art. 29.1, párrafo séptimo: en «el primer período impositivo en que la base imponible resulte
# positiva» (ordinal 1) la entidad de nueva creación tributa al 15 por ciento, que es inferior al 23
# por ciento del art. 101 y al 19 y el 21 de la escala.
#[test]
declaration scope Test_W4IS06_New_Creation_Ordinal_1:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_New_Creation_Ordinal_1:
  definition result.net_turnover_previous_period equals $5,000,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 1
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.15
  assertion result.single_tax_rate_applies = true
  assertion result.scale_applies = false

# Art. 29.1, párrafo séptimo: el 15 por ciento alcanza también al período «siguiente» (ordinal 2).
#[test]
declaration scope Test_W4IS06_New_Creation_Ordinal_2:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_New_Creation_Ordinal_2:
  definition result.net_turnover_previous_period equals $5,000,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 2
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.15
  assertion result.single_tax_rate_applies = true
  assertion result.scale_applies = false

# Art. 29.1, párrafo séptimo: agotados los dos períodos, la entidad de nueva creación vuelve al
# régimen común y, como cumple el art. 101, tributa al 23 por ciento.
#[test]
declaration scope Test_W4IS06_New_Creation_Ordinal_3:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_New_Creation_Ordinal_3:
  definition result.net_turnover_previous_period equals $5,000,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 3
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.23
  assertion result.single_tax_rate_applies = true
  assertion result.scale_applies = false

# Art. 29.1, párrafo séptimo: con el ordinal 0 la base imponible todavía no ha resultado positiva
# en ningún período y el 15 por ciento no ha empezado a contar.
#[test]
declaration scope Test_W4IS06_New_Creation_Sin_Base_Positiva:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_New_Creation_Sin_Base_Positiva:
  definition result.net_turnover_previous_period equals $5,000,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.23
  assertion result.single_tax_rate_applies = true
  assertion result.scale_applies = false

# Art. 29.1, párrafo séptimo: el 15 por ciento exige ser entidad de nueva creación; sin ese hecho el
# ordinal no cambia el régimen.
#[test]
declaration scope Test_W4IS06_No_Nueva_Creacion_Ordinal_1:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_No_Nueva_Creacion_Ordinal_1:
  definition result.net_turnover_previous_period equals $5,000,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 1
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.23
  assertion result.single_tax_rate_applies = true
  assertion result.scale_applies = false

# Art. 29.1, párrafos primero y séptimo, y DT 44.ª.2.a): la entidad de nueva creación que es además
# micropyme tributa al 15 por ciento y no a la escala del 19 y el 21 por ciento, porque el 15 es un
# tipo inferior al de la escala (ADR 011 §1).
#[test]
declaration scope Test_W4IS06_Nueva_Creacion_Y_Micropyme:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_Nueva_Creacion_Y_Micropyme:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 1
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.15
  assertion result.single_tax_rate_applies = true
  assertion result.scale_applies = false

# Art. 29.1, párrafo último: el 15 por ciento «no resultará de aplicación» a la entidad patrimonial
# del art. 5.2, que vuelve al tipo general del 25 por ciento.
#[test]
declaration scope Test_W4IS06_Nueva_Creacion_Patrimonial:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_Nueva_Creacion_Patrimonial:
  definition result.net_turnover_previous_period equals $5,000,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 1
  definition result.entity_is_asset_holding_entity equals true
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.25
  assertion result.single_tax_rate_applies = true
  assertion result.scale_applies = false

# Art. 29.1, párrafo último, y DT 44.ª.2: la entidad patrimonial queda fuera de la escala de
# micropymes aunque su cifra de negocios sea inferior a 1 millón de euros.
#[test]
declaration scope Test_W4IS06_Micropyme_Patrimonial:
  output result scope Lis_tax_rate.LisTaxRate

scope Test_W4IS06_Micropyme_Patrimonial:
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals true
  definition result.tax_period_days equals 365
  assertion result.single_tax_rate = 0.25
  assertion result.single_tax_rate_applies = true
  assertion result.scale_applies = false
```

## 3. La escala del 19 y el 21 por ciento y el prorrateo por días

El tramo del 19 por ciento mide `$50,000.00` en un período impositivo de 365 días y se prorratea
cuando el período dura menos, con la proporción de días del art. 29.1, párrafo segundo. La cuota se
obtiene aplicando la escala publicada con `Fiscal_math.ProgressiveScale`, que redondea cada tramo al
céntimo: es el importe legal de la escala (`src/core/fiscal_math.catala_en.md` §4).

```catala
# La base imponible de `$0.00` no devenga cuota en ningún tramo.
#[test]
declaration scope Test_W4IS06_Escala_Base_0_00:
  output result scope Lis_tax_rate.LisTaxRate
  output scale scope Fiscal_math.ProgressiveScale

scope Test_W4IS06_Escala_Base_0_00:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition scale.scale_brackets equals result.applicable_scale
  definition scale.base_amount equals $0.00
  assertion result.scale_applies = true
  assertion scale.scale_gross_tax = $0.00

# El céntimo del tramo del 19 por ciento produce `$0.0019`, que el redondeo del tramo deja en
# `$0.00`: el umbral del `$0` probado en su segundo punto.
#[test]
declaration scope Test_W4IS06_Escala_Base_0_01:
  output result scope Lis_tax_rate.LisTaxRate
  output scale scope Fiscal_math.ProgressiveScale

scope Test_W4IS06_Escala_Base_0_01:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition scale.scale_brackets equals result.applicable_scale
  definition scale.base_amount equals $0.01
  assertion result.scale_applies = true
  assertion scale.scale_gross_tax = $0.00

# Todo el primer tramo al 19 por ciento: `$49,999.99` produce `$9,499.9981`, que redondea a
# `$9,500.00`.
#[test]
declaration scope Test_W4IS06_Escala_Base_50000_Menos_001:
  output result scope Lis_tax_rate.LisTaxRate
  output scale scope Fiscal_math.ProgressiveScale

scope Test_W4IS06_Escala_Base_50000_Menos_001:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition scale.scale_brackets equals result.applicable_scale
  definition scale.base_amount equals $49,999.99
  assertion result.scale_applies = true
  assertion scale.scale_gross_tax = $9,500.00

# Límite del tramo: los 50.000 euros del art. 29.1.a) y de la DT 44.ª.2.a) i) son del tramo
# inferior, de modo que se gravan enteros al 19 por ciento.
#[test]
declaration scope Test_W4IS06_Escala_Base_50000_00:
  output result scope Lis_tax_rate.LisTaxRate
  output scale scope Fiscal_math.ProgressiveScale

scope Test_W4IS06_Escala_Base_50000_00:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition scale.scale_brackets equals result.applicable_scale
  definition scale.base_amount equals $50,000.00
  assertion result.scale_applies = true
  assertion scale.scale_gross_tax = $9,500.00

# El céntimo que excede del límite va al 21 por ciento y produce `$0.0021`, que desaparece por el
# redondeo del tramo: la cuota no se mueve todavía.
#[test]
declaration scope Test_W4IS06_Escala_Base_50000_Mas_001:
  output result scope Lis_tax_rate.LisTaxRate
  output scale scope Fiscal_math.ProgressiveScale

scope Test_W4IS06_Escala_Base_50000_Mas_001:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition scale.scale_brackets equals result.applicable_scale
  definition scale.base_amount equals $50,000.01
  assertion result.scale_applies = true
  assertion scale.scale_gross_tax = $9,500.00

# Primer tramo al 19 por ciento (`$9,500.00`) y los `$10,000.00` restantes al 21 por ciento
# (`$2,100.00`).
#[test]
declaration scope Test_W4IS06_Escala_Base_60000_00:
  output result scope Lis_tax_rate.LisTaxRate
  output scale scope Fiscal_math.ProgressiveScale

scope Test_W4IS06_Escala_Base_60000_00:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition scale.scale_brackets equals result.applicable_scale
  definition scale.base_amount equals $60,000.00
  assertion result.scale_applies = true
  assertion scale.scale_gross_tax = $11,600.00

# Segundo tramo completo: `$9,500.00` más `$50,000.00` al 21 por ciento.
#[test]
declaration scope Test_W4IS06_Escala_Base_100000_00:
  output result scope Lis_tax_rate.LisTaxRate
  output scale scope Fiscal_math.ProgressiveScale

scope Test_W4IS06_Escala_Base_100000_00:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition scale.scale_brackets equals result.applicable_scale
  definition scale.base_amount equals $100,000.00
  assertion result.scale_applies = true
  assertion scale.scale_gross_tax = $20,000.00

# Período impositivo de 364 días: el tramo del 19 por ciento es `$50,000.00` × 364 / 365 =
# `$49,863.01` y los `$136.99` restantes van al 21 por ciento (`$28.77`).
#[test]
declaration scope Test_W4IS06_Escala_Dias_364_Base_50000_00:
  output result scope Lis_tax_rate.LisTaxRate
  output scale scope Fiscal_math.ProgressiveScale

scope Test_W4IS06_Escala_Dias_364_Base_50000_00:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 364
  definition scale.scale_brackets equals result.applicable_scale
  definition scale.base_amount equals $50,000.00
  assertion result.scale_applies = true
  assertion scale.scale_gross_tax = $9,502.74

# Período de 364 días con base de `$60,000.00`: `$49,863.01` al 19 por ciento (`$9,473.97`) y
# `$10,136.99` al 21 por ciento (`$2,128.77`).
#[test]
declaration scope Test_W4IS06_Escala_Dias_364_Base_60000_00:
  output result scope Lis_tax_rate.LisTaxRate
  output scale scope Fiscal_math.ProgressiveScale

scope Test_W4IS06_Escala_Dias_364_Base_60000_00:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 364
  definition scale.scale_brackets equals result.applicable_scale
  definition scale.base_amount equals $60,000.00
  assertion result.scale_applies = true
  assertion scale.scale_gross_tax = $11,602.74

# Período de 365 días: la proporción de días vale la unidad y el tramo es el entero de
# `$50,000.00`.
#[test]
declaration scope Test_W4IS06_Escala_Dias_365_Base_60000_00:
  output result scope Lis_tax_rate.LisTaxRate
  output scale scope Fiscal_math.ProgressiveScale

scope Test_W4IS06_Escala_Dias_365_Base_60000_00:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition scale.scale_brackets equals result.applicable_scale
  definition scale.base_amount equals $60,000.00
  assertion result.scale_applies = true
  assertion scale.scale_gross_tax = $11,600.00

# Período de 366 días: la proporción se acota a la unidad (ADR 003 §3.e.2) y el tramo del 19 por
# ciento no supera los `$50,000.00` del texto.
#[test]
declaration scope Test_W4IS06_Escala_Dias_366_Base_60000_00:
  output result scope Lis_tax_rate.LisTaxRate
  output scale scope Fiscal_math.ProgressiveScale

scope Test_W4IS06_Escala_Dias_366_Base_60000_00:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 366
  definition scale.scale_brackets equals result.applicable_scale
  definition scale.base_amount equals $60,000.00
  assertion result.scale_applies = true
  assertion scale.scale_gross_tax = $11,600.00

# Medio año: el tramo del 19 por ciento es `$24,931.51` y la base entera de `$20,000.00` cae dentro
# de él.
#[test]
declaration scope Test_W4IS06_Escala_Dias_182_Base_20000_00:
  output result scope Lis_tax_rate.LisTaxRate
  output scale scope Fiscal_math.ProgressiveScale

scope Test_W4IS06_Escala_Dias_182_Base_20000_00:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 182
  definition scale.scale_brackets equals result.applicable_scale
  definition scale.base_amount equals $20,000.00
  assertion result.scale_applies = true
  assertion scale.scale_gross_tax = $3,800.00

# Período sin días: el tramo del 19 por ciento queda en `$0.00` y toda la base va al 21 por ciento.
# El `scope` no divide por los días del llamador —el divisor es la constante de 365 días del texto—
# y la proporción se acota por abajo en cero.
#[test]
declaration scope Test_W4IS06_Escala_Dias_0_Base_10000_00:
  output result scope Lis_tax_rate.LisTaxRate
  output scale scope Fiscal_math.ProgressiveScale

scope Test_W4IS06_Escala_Dias_0_Base_10000_00:
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 0
  definition scale.scale_brackets equals result.applicable_scale
  definition scale.base_amount equals $10,000.00
  assertion result.scale_applies = true
  assertion scale.scale_gross_tax = $2,100.00
```
