> Using Lis_loss_offset

# Tests (Oracle) — W4-IS-05 Compensación de bases imponibles negativas: el dominio estrecho del art. 26

Oracle ciego del ticket `W4-IS-05` (art. 26 LIS). Este fichero se ha reescrito entero sobre el
contrato **recongelado** por el Planner (ADR 059, dominio estrecho) y sustituye a todas las
revisiones anteriores, que estaban escritas contra una interfaz más ancha: la salida `outcome` es
ahora `optional of LisLossOffsetAmounts` y **no existe bloque de cuantías fuera del dominio**, de
modo que un llamador no puede leer ninguna cifra cuando la entrada no está acreditada. Por eso cada
caso de este fichero asevera la salida completa (`outcome`) y no campos sueltos: es la única
superficie que el contrato publica. Son **28 casos**: 26 aseveran `Present content
(Lis_loss_offset.LisLossOffsetAmounts { … })` y 2 aseveran `Absent`.

**Ceguera.** Los valores esperados se han calculado a mano desde el texto fijado y desde la
`catala-metadata` recongelada por el Planner, que se resume en §1. No se ha leído el módulo
`src/lis/2026/lis_loss_offset.catala_en.md` ni los tests del Coder
(`src/lis/tests/test_lis_loss_offset.catala_en.md`). **Ninguna cifra de este fichero procede de una
ejecución** del módulo, ni del intérprete ni de ninguno de los backends compilados (`AGENTS.md`
§5.2). Si un caso discrepa del módulo, el hallazgo es del módulo o de la spec y se escala con el
cierre JSON; **no se ajusta el caso para obtener verde**.

**Texto legal de referencia.** `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, norma `LIS_27_2014`
(`BOE-A-2014-12328`, commit `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`), **líneas 1478-1490** y
**1492-1510**:

| Línea | Contenido que cada caso usa |
| :--- | :--- |
| `:1478` | rúbrica del art. 26, «Compensación de bases imponibles negativas» |
| `:1480` | ap. 1, párrafo primero: compensación «con las rentas positivas de los períodos impositivos siguientes con el límite del 70 por ciento de la base imponible previa» |
| `:1482` | ap. 1, párrafo segundo: «en todo caso … hasta el importe de 1 millón de euros» |
| `:1484` | ap. 1, párrafo tercero: quitas y esperas fuera de la limitación, y «no se tendrán en consideración respecto del importe de 1 millón de euros» |
| `:1486` | ap. 1, párrafo cuarto: el límite no se aplica en el período de extinción (salvo reestructuración del Cap. VII del Tít. VII) |
| `:1488` | ap. 2: prorrateo del millón por la proporción entre la duración del período y el año |
| `:1490` | ap. 3: el límite del **primer párrafo** no se aplica en los 3 primeros períodos con base positiva de la entidad de nueva creación (art. 29.1) |
| `:1492`-`:1506` | ap. 4: letras a), b) y c) 1.º a 4.º, las circunstancias concurrentes que impiden compensar |
| `:1508`-`:1510` | ap. 5: acreditación de las bases «cuya compensación pretenda», que es la razón de que el saldo se publique por ejercicio |

## 1. El contrato congelado (ADR 059, dominio estrecho)

La `catala-metadata` recongelada del ticket **no se transcribe aquí**: el barrido de
`scripts/check_repo.py` busca declaraciones en todo el texto de un fichero de pruebas —sin mirar el
lenguaje del bloque cercado— y una copia literal del contrato se lee como una declaración duplicada
de las dos estructuras y del `scope` del módulo. Se resume en las dos tablas siguientes, que dicen
la misma interfaz; la huella congelada es la
`349faf62c47426d5026f35f2a5ff878776faceb93320b439ca2259740026b7e5`, tomada de
`docs/wave4_backlog/sociedades.json` (ticket `W4-IS-05`, `catala_metadata_sha256`) y coincidente con
la que cita el ADR 059 §2.

**Estructuras.** `LisNegativeBaseCarryforward` es la base imponible negativa de un período anterior
pendiente de compensación (art. 26.1) y tiene dos campos: `generation_tax_year` (`integer`) y
`pending_amount` (`money`). `LisLossOffsetAmounts` es el bloque de cuantías, que solo existe con el
dominio acreditado —una entrada por ejercicio de generación y ningún importe negativo— y tiene tres
campos: `offset_limit_applies` (`boolean`), `applied_loss_offset` (`money`) y
`remaining_negative_bases` (lista de la estructura anterior).

**El `scope` `LisLossOffset`** (art. 26.1 a 26.4) recibe once entradas y publica una sola salida:

| Papel | Nombre | Tipo |
| :--- | :--- | :--- |
| entrada | `prior_taxable_base` | money |
| entrada | `pending_negative_bases` | lista de `LisNegativeBaseCarryforward` |
| entrada | `tax_period_days` | integer |
| entrada | `entity_is_newly_created` | boolean |
| entrada | `positive_base_periods_as_new_entity` | integer |
| entrada | `period_is_entity_extinction` | boolean |
| entrada | `debt_waiver_income` | money |
| entrada | `ownership_acquired_after_period_end` | boolean |
| entrada | `acquirer_prior_participation_below_25_percent` | boolean |
| entrada | `entity_inactive_three_months_before_acquisition` | boolean |
| entrada | `entity_is_asset_holding` | boolean |
| interno | `total_pending_negative_bases` · `seventy_percent_limit` · `million_euro_limit` · `applicable_offset_limit` | money |
| interno | `offset_limit_applies` · `domain_is_accredited` | boolean |
| interno | `applied_loss_offset` | money |
| interno | `remaining_negative_bases` | lista de `LisNegativeBaseCarryforward` |
| **salida** | **`outcome`** | **`optional` de `LisLossOffsetAmounts`** |

Los ocho internos son la aritmética intermedia del contrato y este fichero no los asevera: la única
superficie que se prueba es `outcome`, y las reglas que la llenan están en el bloque siguiente.

Las reglas que este fichero aplica, tal como las fija el contrato, con `P = max($0,
prior_taxable_base)` y `days = tax_period_days`:

```
quita       = min(P, max($0, debt_waiver_income))                     # :1484, primera frase
resto       = P − quita
setenta     = resto × 70 %, redondeado UNA vez a céntimos             # :1480 + ADR 003 §3.c.1
millon      = $1,000,000.00 × clamp(days ÷ 365, 0, 1), redondeado
              a céntimos, mitad al alza                               # :1482, :1488
límite      = $0                                   si concurre el art. 26.4 (a)+b)+alguna c)
              P                                    en el período de extinción (:1486)
              quita + max(setenta, millon)          si procede la limitación del 1.er párrafo
              quita + millon                        si solo la levanta el art. 26.3 (:1490)
compensado  = min(total pendiente, min(P, límite))
```

y, con el dominio acreditado (una entrada por ejercicio de generación y ningún importe negativo):

- `offset_limit_applies` es `false` **solo** en la extinción y en los tres primeros períodos con
  base positiva de la entidad de nueva creación; es `true` en el resto, también cuando el pendiente
  ya cabe y el límite no recorta nada (ADR 025 §2.5).
- `applied_loss_offset` nunca excede `P`: el párrafo segundo del `:1482` dice cuántas bases entran,
  no contra qué, y la compensación se hace «con las rentas positivas» (`:1480`, ADR 025 §2.1).
- El tramo de quita es ilimitado para el 70 por ciento **y** para el millón: la segunda frase del
  `:1484` impide restar la quita del millón, que queda entero para el tramo ordinario (ADR 025 §2.2).
- `remaining_negative_bases` es una entrada por elemento, en el orden de la entrada, con el saldo
  acotado en `$0.00`; la compensación se imputa por año de generación, del más antiguo al más
  reciente, y se descuenta una sola vez (ADR 025 §2.4).
- Fuera de dominio, `outcome` es `Absent` y **no se asevera ninguna cuantía** (ADR 059 §2).

Dos precondiciones del llamador que este fichero no puede ni debe probar (ADR 003 §4.4): los
umbrales cualitativos y cuantitativos del art. 26.4 —«más» del 25 por ciento de la letra b),
`:1496`; los 3 meses del ordinal 1.º y los 2 años del ordinal 2.º con su cifra de negocios,
`:1500`-`:1502`— llegan ya calificados como hechos; y `period_is_entity_extinction` afirma una
extinción **no** exceptuada por el régimen especial del Capítulo VII del Título VII (`:1486`).

## 2. Por qué las cifras son de mano y qué umbral cubre cada caso

Todos los importes van en `$` (el literal `€` no parsea en `catala_en`) y ningún `money` lleva más
de dos decimales: los dos intermedios legales —el 70 por ciento del resto de la base y el millón
prorrateado— se escriben ya redondeados a céntimos, que es como el contrato los publica, y el mayor
de los dos no añade redondeo (ADR 003 §3.b y §3.c.2). Cada bloque de caso lleva encima su aritmética
completa, para que el auditor pueda rehacerla sin ejecutar nada.

| Umbral o regla | Casos |
| :--- | :--- |
| Frontera del 70 % con base previa `$2,000,000.00` (70 % = `$1,400,000.00`) | `Threshold_Seventy_Percent_Below` (1.399.999,99) · `..._At` (1.400.000,00) · `..._Above` (1.400.000,01) |
| Frontera del millón con base previa `$2,000,000.00` | `Threshold_Million_Below` (999.999,99) · `..._At` (1.000.000,00) · `..._Above` (1.000.000,01) |
| El millón como suelo cuando el 70 % queda por debajo | `Million_Binds_Over_Seventy` |
| Base previa nula y negativa (tope por la renta positiva) | `Zero_Prior_Base` · `Negative_Prior_Base` |
| Prorrateo del art. 26.2 (`:1488`) | `Apportionment_182_Days` · `Apportionment_100_Days` · `Apportionment_Zero_Days` (millón `$0.00`) |
| Quitas y esperas (`:1484`), los dos tramos | `Debt_Waiver_All_Base` · `Debt_Waiver_Bases_Do_Not_Consume_Million` · `Debt_Waiver_Exceeds_Base` · `Debt_Waiver_Seventy_Binds_Ordinary` |
| Art. 26.3 (`:1490`), ordinal 3 y ordinal 4 | `New_Entity_Third_Positive_Period` · `New_Entity_Fourth_Positive_Period` |
| Período de extinción (`:1486`) | `Extinction_Period` · `Extinction_Pending_Fits` |
| Art. 26.4 (`:1492`-`:1506`) | `Article_26_4_Inactivity` · `Article_26_4_Asset_Holding` · `Article_26_4_Without_Letter_C` |
| Antigüedad y una entrada por elemento | `Two_Years_Oldest_First` |
| Lista vacía | `Empty_Pending_List` |
| Rechazo de dominio (ADR 059 §2) | `Rejected_Duplicate_Generation_Year` · `Rejected_Negative_Pending_Amount` (+ control `Accepted_Two_Distinct_Years`) |

## 3. Frontera del 70 por ciento

Base previa `$2,000,000.00`, sin quita, sin extinción, sin art. 26.4, período de 365 días:
`setenta = 2.000.000,00 × 70 % = 1.400.000,00`; `millon = 1.000.000,00`;
`límite = max(1.400.000,00; 1.000.000,00) = 1.400.000,00`; `compensado = min(pendiente; 2.000.000,00;
1.400.000,00)`. El único pendiente es el de 2024, así que el saldo es el propio pendiente menos lo
compensado.

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Threshold_Seventy_Percent_Below:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Threshold_Seventy_Percent_Below:
  # 1.399.999,99 < 1.400.000,00: compensa todo el pendiente y el ejercicio queda a $0.00,
  # pero la entrada se conserva (una por elemento, ADR 025 §2.4.2).
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,399,999.99 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $1,399,999.99
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $0.00 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Threshold_Seventy_Percent_At:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Threshold_Seventy_Percent_At:
  # 1.400.000,00 = 70 % de 2.000.000,00 exacto: el límite no recorta nada.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,400,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $1,400,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $0.00 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Threshold_Seventy_Percent_Above:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Threshold_Seventy_Percent_Above:
  # 1.400.000,01 > 1.400.000,00: el céntimo que excede el límite queda pendiente en 2024.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,400,000.01 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $1,400,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $0.01 }] })
```

## 4. Frontera del millón

Base previa `$2,000,000.00`: el 70 % vale `$1,400,000.00`, que es mayor que el millón, así que el
techo es `$1,400,000.00` y el millón **no recorta**: los tres pendientes de la frontera se compensan
íntegros. Estos tres casos fijan que el millón del `:1482` es suelo del techo y no techo absoluto
(ADR 011 §4).

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Threshold_Million_Below:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Threshold_Million_Below:
  # 999.999,99 < 1.000.000,00 < 1.400.000,00: compensa todo; saldo $0.00.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $999,999.99 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $999,999.99
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $0.00 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Threshold_Million_At:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Threshold_Million_At:
  # 1.000.000,00 = el importe literal del párrafo segundo (:1482), sin prorrateo (365 días).
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,000,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $1,000,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $0.00 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Threshold_Million_Above:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Threshold_Million_Above:
  # 1.000.000,01 se compensa entero: el techo es 1.400.000,00, no el millón.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,000,000.01 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $1,000,000.01
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $0.00 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Million_Binds_Over_Seventy:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Million_Binds_Over_Seventy:
  # Base previa 1.000.000,00: setenta = 700.000,00 < millon = 1.000.000,00 → límite = 1.000.000,00
  # (suelo del millón). Pendiente 1.200.000,00 → compensado 1.000.000,00; saldo 200.000,00.
  definition result.prior_taxable_base equals $1,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,200,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $1,000,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $200,000.00 }] })
```

## 5. Base previa nula y base previa negativa

No hay renta positiva con la que compensar (`:1480`, ADR 025 §2.1): el techo teórico es el millón,
pero `min(P, límite) = min(0, 1.000.000,00) = 0`. El pendiente queda intacto y la limitación sigue
publicándose como procedente, porque el límite del primer párrafo rige (no hay extinción ni art.
26.3).

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Zero_Prior_Base:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Zero_Prior_Base:
  # Base previa 0,00: compensado 0,00; el pendiente de 2024 se conserva íntegro.
  definition result.prior_taxable_base equals $0.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,000,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $0.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,000,000.00 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Negative_Prior_Base:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Negative_Prior_Base:
  # Base previa −1.000.000,00: max(0; −1.000.000,00) = 0,00 → compensado 0,00 (D-1, ADR 025 §2.1).
  definition result.prior_taxable_base equals -$1,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,000,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $0.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,000,000.00 }] })
```

## 6. Prorrateo del art. 26.2 (`:1488`)

`millon = 1.000.000,00 × clamp(días ÷ 365; 0; 1)`, redondeado a céntimos una sola vez, mitad al
alza. La base previa se elige en cada caso para que **el millón prorrateado sea el techo** y no la
base: hace falta `70 % × P < millon < P`.

| Días | `millon` (mano) | Base | `setenta` | Límite | Compensado |
| ---: | :--- | :--- | :--- | :--- | :--- |
| 182 | 1.000.000,00 × 182 ÷ 365 = 498.630,136986… → **498.630,14** | 600.000,00 | 420.000,00 | 498.630,14 | 498.630,14 |
| 100 | 1.000.000,00 × 100 ÷ 365 = 273.972,602739… → **273.972,60** | 300.000,00 | 210.000,00 | 273.972,60 | 273.972,60 |
| 0 | 1.000.000,00 × 0 = **0,00** | 600.000,00 | 420.000,00 | 420.000,00 | 420.000,00 |

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Apportionment_182_Days:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Apportionment_182_Days:
  # Periodo de 182 días: límite 498.630,14; compensado 498.630,14; saldo 1.000.000,00 − 498.630,14
  # = 501.369,86.
  definition result.prior_taxable_base equals $600,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,000,000.00 }]
  definition result.tax_period_days equals 182
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $498,630.14
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $501,369.86 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Apportionment_100_Days:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Apportionment_100_Days:
  # Periodo de 100 días: 273.972,602739… → 273.972,60 (redondeo a la baja de la fracción de céntimo,
  # complementario del caso de 182 días); saldo 1.000.000,00 − 273.972,60 = 726.027,40.
  definition result.prior_taxable_base equals $300,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,000,000.00 }]
  definition result.tax_period_days equals 100
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $273,972.60
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $726,027.40 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Apportionment_Zero_Days:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Apportionment_Zero_Days:
  # Cero días: el millón prorrateado es 0,00 (cero seguro) y el techo queda en el 70 % = 420.000,00.
  # Si el millón no se prorrateara, el techo sería 1.000.000,00 y el compensado 600.000,00 (la base).
  definition result.prior_taxable_base equals $600,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,000,000.00 }]
  definition result.tax_period_days equals 0
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $420,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $580,000.00 }] })
```

## 7. Quitas y esperas (`:1484`)

Techo = `quita + max(setenta, millon)`, con `quita = min(P, max(0, debt_waiver_income))` y el millón
**entero** para el tramo ordinario (segunda frase del `:1484`, ADR 025 §2.2).

| Caso | P | Quita | Resto | `setenta` | `millon` | Límite | Compensado | Saldo |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Quita íntegra | 2.000.000,00 | 2.000.000,00 | 0,00 | 0,00 | 1.000.000,00 | 3.000.000,00 | 2.000.000,00 (tope P) | 1.000.000,00 |
| No consume el millón | 1.200.000,00 | 1.000.000,00 | 200.000,00 | 140.000,00 | 1.000.000,00 | 2.000.000,00 | 1.200.000,00 (tope P) | 800.000,00 |
| Quita > base | 500.000,00 | 500.000,00 | 0,00 | 0,00 | 1.000.000,00 | 1.500.000,00 | 500.000,00 (tope P) | 500.000,00 |
| 70 % muerde en el tramo ordinario | 2.000.000,00 | 1.000.000,00 | 1.000.000,00 | 700.000,00 | 1.000.000,00 | 2.000.000,00 | 2.000.000,00 | 1.000.000,00 |

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Debt_Waiver_All_Base:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Debt_Waiver_All_Base:
  # La base entera es renta de quita: no le alcanza ni el 70 % ni el millón; compensa los
  # 2.000.000,00 de renta positiva y no 1.000.000,00.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $3,000,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $2,000,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $2,000,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,000,000.00 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Debt_Waiver_Bases_Do_Not_Consume_Million:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Debt_Waiver_Bases_Do_Not_Consume_Million:
  # 1.000.000,00 de quita + max(140.000,00; 1.000.000,00) = 2.000.000,00 de techo, acotado en la
  # base previa de 1.200.000,00. Si la quita se restara del millón, el techo sería 1.140.000,00.
  definition result.prior_taxable_base equals $1,200,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $2,000,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $1,000,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $1,200,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $800,000.00 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Debt_Waiver_Exceeds_Base:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Debt_Waiver_Exceeds_Base:
  # Quita de 800.000,00 sobre una base de 500.000,00: el tramo de quita se acota en la base
  # (min(P, quita) = 500.000,00) y no puede compensar más renta de la que hay.
  definition result.prior_taxable_base equals $500,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,000,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $800,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $500,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $500,000.00 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Debt_Waiver_Seventy_Binds_Ordinary_Tranche:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Debt_Waiver_Seventy_Binds_Ordinary_Tranche:
  # Quita 1.000.000,00 + tramo ordinario de 1.000.000,00 (setenta = 700.000,00 < millon =
  # 1.000.000,00) = techo 2.000.000,00, que iguala la base previa: compensa la base entera.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $3,000,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $1,000,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $2,000,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,000,000.00 }] })
```

## 8. Art. 26.3 en el ordinal 3 y en el ordinal 4 (`:1490`)

Mismas entradas en los dos casos —base previa `$2,000,000.00`, pendiente `$1,500,000.00`, 365 días—
y solo cambia `positive_base_periods_as_new_entity`: el ordinal 3 está dentro de «los 3 primeros
períodos» y el ordinal 4 ya no. El art. 26.3 levanta **solo** el primer párrafo, así que en el
ordinal 3 el techo es el millón y el pendiente que no cabe queda pendiente (ADR 025 §2.3).

```catala
#[test]
declaration scope Test_Oracle_W4IS05_New_Entity_Third_Positive_Period:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_New_Entity_Third_Positive_Period:
  # Tercer período con base positiva de la entidad de nueva creación: sin 70 %, techo = millón
  # 1.000.000,00; compensado 1.000.000,00; saldo 500.000,00; la limitación no procede.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,500,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals true
  definition result.positive_base_periods_as_new_entity equals 3
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: false
    -- applied_loss_offset: $1,000,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $500,000.00 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_New_Entity_Fourth_Positive_Period:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_New_Entity_Fourth_Positive_Period:
  # Cuarto período con base positiva, mismas cifras: el art. 26.3 ya no alcanza, el 70 % rige
  # (techo 1.400.000,00) y la limitación procede.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,500,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals true
  definition result.positive_base_periods_as_new_entity equals 4
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $1,400,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $100,000.00 }] })
```

## 9. Período de extinción (`:1486`)

«El límite previsto en **este apartado** no se aplicará» —sin «primer párrafo»—, así que la
extinción levanta el 70 % y el millón: el techo es la base previa positiva. Y la limitación no
procede, porque el límite del primer párrafo es justamente el que no se aplica (ADR 025 §2.5).

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Extinction_Period:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Extinction_Period:
  # Extinción con base 2.000.000,00 y pendiente 3.000.000,00: techo = base previa = 2.000.000,00
  # (no 1.400.000,00); compensado 2.000.000,00; saldo 1.000.000,00.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $3,000,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals true
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: false
    -- applied_loss_offset: $2,000,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,000,000.00 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Extinction_Pending_Fits:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Extinction_Pending_Fits:
  # Extinción con base 5.000.000,00 y pendiente 3.000.000,00: sin límite, se compensa el pendiente
  # entero aunque el 70 % de la base no llegue a cubrirlo. Saldo $0.00.
  definition result.prior_taxable_base equals $5,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $3,000,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals true
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: false
    -- applied_loss_offset: $3,000,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $0.00 }] })
```

## 10. Art. 26.4 (`:1492`-`:1506`)

El ap. 4 exige que **concurran** las tres circunstancias: la adquisición posterior al cierre del
período (`:1494`, letra a), la participación previa inferior al 25 por ciento (`:1496`, letra b) y
alguna de las cuatro del ordinal de la letra c) (`:1498`-`:1506`). Con las tres, no se compensa nada
—`límite $0`— y, al no haber extinción ni art. 26.3, la limitación se publica como procedente. Con
a) y b) pero sin c), el régimen del 70 % funciona con normalidad.

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Article_26_4_Inactivity:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Article_26_4_Inactivity:
  # a) + b) + c) 1.º (sin actividad económica en los 3 meses anteriores): límite 0,00;
  # compensado 0,00; el pendiente de 1.500.000,00 se conserva íntegro.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,500,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals true
  definition result.acquirer_prior_participation_below_25_percent equals true
  definition result.entity_inactive_three_months_before_acquisition equals true
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $0.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,500,000.00 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Article_26_4_Asset_Holding:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Article_26_4_Asset_Holding:
  # a) + b) + c) 3.º (entidad patrimonial, art. 5.2): mismo resultado, con la letra c) por el
  # ordinal de patrimonio en lugar del de inactividad.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,500,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals true
  definition result.acquirer_prior_participation_below_25_percent equals true
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals true
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $0.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,500,000.00 }] })
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Article_26_4_Without_Letter_C:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Article_26_4_Without_Letter_C:
  # a) + b) sin ninguna circunstancia de la letra c): no concurren las del ap. 4 y rige el 70 %
  # (techo 1.400.000,00); compensado 1.400.000,00; saldo 100.000,00.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $1,500,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals true
  definition result.acquirer_prior_participation_below_25_percent equals true
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $1,400,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2024 -- pending_amount: $100,000.00 }] })
```

## 11. Dos ejercicios y orden de antigüedad

`pending_negative_bases` con dos ejercicios, en orden cronológico en la entrada: se compensa primero
el más antiguo (2019) y el importe se descuenta una sola vez de cada entrada (ADR 025 §2.4.3). El
caso distingue la antigüedad del orden de la lista: con imputación al más reciente el saldo sería el
contrario.

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Two_Years_Oldest_First:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Two_Years_Oldest_First:
  # Base 1.000.000,00 → setenta = 700.000,00, millon = 1.000.000,00, techo 1.000.000,00.
  # Total pendiente 800.000,00 + 600.000,00 = 1.400.000,00; compensado 1.000.000,00.
  # Imputación: 2019 completo (800.000,00) y 200.000,00 a 2021 → saldos [$0.00; $400.000,00].
  definition result.prior_taxable_base equals $1,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2019 -- pending_amount: $800,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $600,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $1,000,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2019 -- pending_amount: $0.00 };
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $400,000.00 }] })
```

## 12. Lista vacía

Sin bases negativas pendientes no hay nada que compensar: el total es `$0.00`, `min($0.00, …) =
$0.00` y la lista de saldos es vacía. El dominio está acreditado (cero entradas, ninguna repetida,
ningún importe negativo), así que el bloque de cuantías existe y publica ceros.

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Empty_Pending_List:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Empty_Pending_List:
  # pending_negative_bases: [] con base previa 2.000.000,00 → compensado 0,00 y saldos [].
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals []
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $0.00
    -- remaining_negative_bases: [] })
```

## 13. Rechazo de dominio (ADR 059 §2)

El dominio acreditado es «una entrada por ejercicio de generación y ningún importe negativo». Fuera
de él no hay bloque de cuantías: `outcome` es `Absent` y el consumidor no puede leer ni el límite, ni
el importe compensado, ni el saldo. Los tres casos siguientes comparten todo menos un elemento de la
lista, de modo que el contraste entre `Absent` y `Present` no admite otra explicación que el defecto
de la entrada.

**Por qué la entrada duplicada se rechaza y no se suma.** El saldo es una magnitud **por ejercicio**
—el art. 26.5 (`:1508`) obliga a acreditar «las bases imponibles negativas cuya compensación
pretenda», que se documentan año a año—, y el contraejemplo de dos entradas de `$400,000.00` del
mismo ejercicio deja de tener una lectura única en cuanto la compensación es parcial: con
`[2020: $400,000.00; 2020: $400,000.00]` y `$400,000.00` compensados, el saldo del ejercicio sería
`$400,000.00` si el importe se descuenta una sola vez y `$0.00` si se descuenta una vez por entrada.
El contrato no elige entre las dos lecturas: excluye la entrada del dominio y no publica cifras.

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Rejected_Duplicate_Generation_Year:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Rejected_Duplicate_Generation_Year:
  # Dos entradas de 400.000,00 del mismo ejercicio 2020: el ejercicio se repite y el dominio no
  # está acreditado, así que no hay bloque de cuantías. El caso gemelo con ejercicios distintos
  # (Accepted_Two_Distinct_Years) sí publica cifras con los mismos dos importes.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Rejected_Negative_Pending_Amount:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Rejected_Negative_Pending_Amount:
  # Segundo importe negativo (−400.000,00): un pendiente de compensación negativo no es una base
  # imponible negativa pendiente del art. 26.1, y el dominio lo excluye. Absent.
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: -$400,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Absent
```

```catala
#[test]
declaration scope Test_Oracle_W4IS05_Accepted_Two_Distinct_Years:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_W4IS05_Accepted_Two_Distinct_Years:
  # Control de los dos rechazos, con los mismos dos importes de 400.000,00 y ejercicios distintos:
  # dominio acreditado → compensado 800.000,00 (por debajo del techo de 1.400.000,00) y saldos
  # [$0.00; $0.00].
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $400,000.00 };
    Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $400,000.00 }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.outcome = Present content (Lis_loss_offset.LisLossOffsetAmounts {
    -- offset_limit_applies: true
    -- applied_loss_offset: $800,000.00
    -- remaining_negative_bases: [
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.00 };
      Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2021 -- pending_amount: $0.00 }] })
```

## 14. Lo que este fichero no asevera, y por qué

Cinco límites, declarados para que la auditoría *streaming* sepa qué no está probado y no lo lea
como probado:

1. **El orden de la salida cuando la entrada no está en orden cronológico.** El contrato pide «una
   entrada por elemento y en el mismo orden» y no distingue si «el mismo orden» es el de la entrada o
   el de aplicación (del más antiguo al más reciente). Los dos casos con varias entradas
   (`Two_Years_Oldest_First`, `Accepted_Two_Distinct_Years`) llevan la entrada en orden cronológico,
   donde las dos lecturas coinciden —la imputación se prueba por las cifras, no por la forma de la
   lista—. **Se escala como duda de contrato**, no se resuelve aquí eligiendo un orden.
2. **Períodos de más de 365 días.** El `clamp(días ÷ 365; 0; 1)` de la regla del contrato es una cota
   defensiva; el período impositivo coincide con el ejercicio económico y no pasa de doce meses
   (art. 27.1), así que un `tax_period_days` mayor es dato fuera de dominio del llamador y el `scope`
   no lo regula (ADR 003 §4.4). No se asevera ningún período de más de un año. **El caso de 0 días sí
   se asevera** porque el contrato lo pide expresamente: publica el millón prorrateado en `$0.00`.
3. **Los umbrales cualitativos y cuantitativos del art. 26.4.** El 25 por ciento de la letra b), los 3
   meses del ordinal 1.º y los 2 años con su cifra de negocios del ordinal 2.º llegan ya calificados
   como hechos booleanos; la frontera literal de esos umbrales la aplica quien llama al `scope`
   (ADR 025 §2.0 y §2.5). Este fichero solo prueba que los cuatro hechos se combinan como exige el
   ap. 4: a) **y** b) **y** alguna c) —ninguno de los tres casos de §10 agota las combinaciones
   posibles de los cuatro ordinales de la letra c), que comparten consecuencia.
4. **La excepción del párrafo cuarto del art. 26.1** (`:1486`): la reestructuración del Capítulo VII
   del Título VII hace que el límite **sí** se aplique en la extinción, pero no hay entrada que la
   represente; `period_is_entity_extinction` se lee como extinción no exceptuada, que es la
   precondición del llamador (ADR 003 §4.4).
5. **Las cuantías fuera de dominio.** Los dos casos de rechazo aseveran únicamente `Absent`: el
   contrato no publica importes fuera de dominio y este fichero no asevera ninguno —tampoco el valor
   que la aritmética daría si el módulo los calculara igualmente—.
