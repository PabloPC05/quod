> Using BalearicIslands_subsidy_average_rate_deductions

# Tests (Oracle) — W2-IB-06 Deducciones por subvenciones y ayudas integradas en la base imponible general que se neutralizan con el tipo medio de gravamen autonómico

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (BOE-A-2014-6925, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), artículo 3 ter (líneas 310-317), artículo 3 quinquies
(líneas 338-349) y artículo 3 sexties (líneas 350-355). La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/illes_balears.json`, con huella
`f983817baa1f108040ca2992ba0598942fd5742b13dc3198678d7341eb06d43f`.

## 0. Texto de los tres artículos (cita literal)

### Artículo 3 ter. Deducción por determinadas subvenciones y ayudas otorgadas por razón de una declaración de zona afectada gravemente por una emergencia de protección civil.

Se establece una deducción en la cuota íntegra del impuesto a favor de los contribuyentes que
integren en la base imponible general rendimientos correspondientes a subvenciones o ayudas
públicas otorgadas por la comunidad autónoma de las Illes Balears por razón de daños que lleven
causa de emergencias que, de acuerdo con el artículo 23 de la Ley 17/2015, de 9 de julio, del
Sistema Nacional de Protección Civil, hayan sido declaradas por el Consejo de Ministros como zonas
afectadas gravemente por una emergencia de protección civil.

El importe de esta deducción será el resultado de aplicar el tipo mediano de gravamen al importe
de la subvención en la base liquidable.

### Artículo 3 quinquies. Deducción por obtención de subvenciones o ayudas para paliar el impacto provocado por la guerra en Oriente Medio durante el año 2026.

1\. Los contribuyentes que integren en la base imponible general del impuesto sobre la renta de
las personas físicas el importe correspondiente a subvenciones o ayudas otorgadas por la Comunidad
Autónoma de las Illes Balears que tengan por objeto paliar el impacto provocado por la guerra en
Oriente Medio durante el año 2026 pueden aplicar una deducción en la cuota íntegra autonómica del
impuesto.

El importe de la deducción a que se refiere el párrafo anterior será el resultado de aplicar el
tipo medio de gravamen autonómico sobre el importe de la subvención o ayuda integrado en la base
liquidable autonómica.

2\. Las subvenciones o ayudas a que se refiere este artículo pueden formar parte de los
rendimientos de actividades económicas del contribuyente. En este caso, el importe de la deducción
será el resultado de aplicar el tipo medio de gravamen autonómico sobre la parte proporcional del
rendimiento neto reducido que corresponda a la ayuda o subvención respecto del total de ingresos
íntegros.

### Artículo 3 sexties. Deducción por las ayudas recibidas por las personas afectadas por la talidomida en España durante el periodo 1950-1985.

A partir del ejercicio fiscal de 2023, cuando el contribuyente integre en la base imponible
general del impuesto el importe correspondiente a la ayuda pública destinada a las personas
afectadas por la talidomida en España durante el periodo 1950-1985, podrá aplicar una deducción en
la cuota íntegra autonómica, consistente en el importe resultante de aplicar el tipo medio de
gravamen al importe de la ayuda pública a la base liquidable.

## 1. Convenciones con las que se fijan los valores esperados

1. **Una sola operación, un solo redondeo.** Los tres artículos dicen lo mismo: la deducción es «el
   resultado de aplicar el tipo medio de gravamen» a un importe que ya llega determinado en la base
   liquidable. No hay porcentaje propio, ni tope en euros, ni límite de renta (el propio fragmento del
   backlog lo anota: «Ninguno de los tres artículos fija límite de renta ni tope en euros»). Por
   tanto `deducción = redondeo_al_céntimo(importe × tipo)`, y en 3 quinquies.2
   `deducción = redondeo_al_céntimo(rendimiento neto reducido × parte proporcional × tipo)` con la
   multiplicación arrastrada en `decimal` y una sola conversión a `money` (ADR 003 §3.d.1). Por eso
   ningún caso de este fichero encadena dos redondeos: §10.7 separa las dos cadenas con un céntimo.
2. **El tipo llega hecho y no se recalcula.** El tipo medio es una entrada
   (`regional_general_average_tax_rate`, `optional of decimal`) que produce
   `BalearicIslandsGeneralScale` (W2-IB-01) ya redondeada a cuatro decimales de fracción / dos
   decimales de porcentaje (ADR 003 §3.e.2, `rounding_notes` del ticket). Los casos §5 y §9 fijan
   que el módulo lo aplica **tal cual**: `0.1549` es el 15,49 %, no el 154,9 % ni el 1,549 %.
3. **El tipo es una fracción en `[0, 1]`** y se acota en ese intervalo (ADR 003 §3.e.2): §7.3 fija el
   extremo inferior con un tipo negativo del llamador y §8.3 el superior con un tipo por encima del
   100 %. Ninguno de los tres artículos permite deducir más de lo que se integró en la base, y el
   propio backlog marca «100 %» como umbral: la ayuda se deduce «sin coeficiente reductor distinto
   del propio tipo».
4. **Tipo `Absent` → `$0.00`.** El tipo medio no existe cuando la base liquidable general es cero y
   `BalearicIslandsGeneralScale` devuelve `Absent` en lugar de inventar un cero (ADR 003 §3.e.4). El
   `rounding_notes` del ticket lo congela: «Si el tipo medio es `Absent` (base liquidable general
   cero) la deducción es `$0`». §6.1, §9.4, §10.6 y §11.7 lo fijan en los tres *scope*.
5. **Suelo en `$0` de toda deducción y de cada sumando** (ADR 003 §4.1): el importe de una deducción
   en cuota es una minoración y nunca negativa. Con un importe negativo —dato fuera de dominio del
   llamador, ADR 003 §4.4— el producto sale negativo y la salida se acota en `$0.00`. Ningún artículo
   de los tres tiene cláusula expresa de no negatividad, así que el suelo es convención del proyecto
   y se prueba con la aritmética a la vista (§7, §9.5, §10.5, §11.8).
6. **El techo del 100 % también se prueba.** Con el tipo `1.0000` la deducción iguala el importe
   integrado en la base y no lo supera (§8.2, §9.6, §11.9); con `1.0001` el tipo se acota en `1` y la
   deducción es la misma, no un céntimo más (§8.3).
7. **Fronteras que este ticket sí tiene.** El `boundary_thresholds` del ticket es `["$0", "100 %"]`.
   `$0` se prueba en `$0` y en `$0.01` (§3.1 y §3.2). No hay umbral legal en euros ni edades, así que
   las demás fronteras son internas a la fórmula en `money`: el **primer céntimo** (§3.3-§3.5, con
   sus `u − 0,01`, `u` y `u + 0,01`) y el **medio céntimo exacto** (§4.1-§4.3), donde «mitad al alza»
   decide. El `100 %` se prueba en `0.9999`, `1.0000` y `1.0001` (§8).
8. **Cadena de excepciones: no hay ninguna.** Ninguno de los tres artículos hace prevalecer un
   supuesto sobre otro, ni los declara incompatibles entre sí o con el resto del título, ni usa
   `label`/`exception` en la `catala-metadata` congelada. El art. 3 quinquies.2 no excluye al
   apartado 1: lo precisa («En este caso, el importe de la deducción será…»). El caso §12.1 fija la
   consecuencia: quien integre en la misma base una ayuda de emergencia, una de Oriente Medio y una de
   talidomida deduce **las tres**, porque el texto no las declara incompatibles.
9. **`edge_classes` declaradas: `negative_money` y `zero_divisor`, y solo esas.** `negative_money`
   se evidencia con importes negativos literales en los cuatro *scope* (§7.1, §7.2, §9.5, §10.5,
   §11.8). `zero_divisor` se evidencia sobre `total_gross_income`, el único divisor del ticket
   (`zero_divisor_fields`): §10.4 lleva el divisor a `$0.00` con la parte proporcional también a
   `0.0`, y §10.2 lo lleva al otro extremo con la parte proporcional al `100 %`. La interfaz no tiene
   listas (nada que probar de `empty_and_singleton_list`) ni fechas (nada de `boundary_dates`): la
   fecha del art. 3 quinquies («durante el año 2026») y el periodo 1950-1985 del art. 3 sexties son
   hechos acreditados del llamador, no entradas del *scope* (ADR 003 §4.2).
10. **La escala no se prueba aquí.** Este módulo no tiene tramos: la coherencia de la tabla del art. 1
    y el límite que pertenece al tramo inferior (ADR 003 §1.2) son de `W2-IB-01`
    (`test_balearicislands_scale_oracle.catala_en.md`). Lo que sí se documenta en §2 es de dónde sale
    cada tipo que usan los casos, y que las ocho cifras de la columna «Cuota íntegra» del BOE cierran
    con los tipos de la propia tabla: si esa columna estuviera mal copiada, los tipos de este fichero
    dejarían de ser los que la escala produce.

## 2. Los tipos medios que el art. 1 puede producir

El tipo medio de gravamen autonómico es, por lectura del art. 74.2 LIRPF, el cociente entre la cuota
íntegra de la escala autonómica y la base liquidable general, redondeado a cuatro decimales de
fracción. Los tipos de este fichero son exactamente ese cociente en cada límite de la tabla del art. 1,
calculado desde la columna «Cuota íntegra – Euros» del propio BOE
(`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:206-216`):

| Base liquidable general | Cuota íntegra del art. 1 | Cierre de la columna (límite en el tramo inferior) | Cociente | Tipo medio |
| ---: | ---: | :--- | ---: | ---: |
| `10,000.00` | `900.00` | `10.000,00 × 9 % = 900,00` | 0,0900000 | **`0.0900`** |
| `18,000.00` | `1,800.00` | `900,00 + 8.000,00 × 11,25 % = 1.800,00` | 0,1000000 | **`0.1000`** |
| `30,000.00` | `3,510.00` | `1.800,00 + 12.000,00 × 14,25 % = 3.510,00` | 0,1170000 | **`0.1170`** |
| `48,000.00` | `6,660.00` | `3.510,00 + 18.000,00 × 17,50 % = 6.660,00` | 0,1387500 | `0.1388` |
| `70,000.00` | `10,840.00` | `6.660,00 + 22.000,00 × 19 % = 10.840,00` | 0,1548571… | **`0.1549`** |
| `90,000.00` | `15,190.00` | `10.840,00 + 20.000,00 × 21,75 % = 15.190,00` | 0,1687777… | **`0.1688`** |
| `120,000.00` | `22,015.00` | `15.190,00 + 30.000,00 × 22,75 % = 22.015,00` | 0,1834583… | **`0.1835`** |
| `175,000.00` | `35,077.50` | `22.015,00 + 55.000,00 × 23,75 % = 35.077,50` | 0,2004428… | **`0.2004`** |

Las ocho filas cierran al céntimo con los tipos de la propia tabla y con el límite en el tramo
inferior (ADR 003 §1.2): la cuota de `10.000,00` es la de la primera fila y **no** la de la segunda, y
así hasta `175.000,00`, cuyo tramo inferior es el del `23,75 %`. Los casos de este fichero usan
`0.0900` (primer tramo), `0.1000`, `0.1170`, `0.1549`, `0.1688`, `0.1835` y `0.2004` (último tramo);
`0.1388` no se usa porque su cociente cae exactamente en el medio de un diezmilésimo (0,13875) y el
redondeo del tipo es materia de `W2-IB-01`, no de este ticket.

## 3. 3 ter — frontera inferior: `$0`, un céntimo y el primer céntimo de deducción

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Frontera_Cero:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Frontera_Cero:
  # Umbral $0 del backlog en su punto inferior: una subvención de 0,00 integrada
  # en la base no genera deducción. 0,00 x 0,0900 = 0,000000 -> $0.00. Fija además
  # que el tipo no inventa un importe mínimo por el hecho de existir.
  definition result.subsidy_included_in_regional_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.0900
  assertion result.civil_protection_emergency_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Frontera_Un_Centimo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Frontera_Un_Centimo:
  # Umbral $0 en su punto superior: $0.01 es la base positiva más pequeña que
  # existe en `money` y su deducción sigue siendo cero, porque 0,01 x 0,2004 =
  # 0,002004 está por debajo del medio céntimo. Un módulo que redondeara hacia
  # arriba sin mirar la fracción daría $0.01 y devolvería más de lo integrado.
  definition result.subsidy_included_in_regional_general_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 0.2004
  assertion result.civil_protection_emergency_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Primer_Centimo_Bajo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Primer_Centimo_Bajo:
  # u - 0,01 del primer céntimo de deducción con el tipo del primer tramo de la
  # escala, 0,0900: 0,05 x 0,09 = 0,004500, por debajo de 0,005 -> $0.00.
  definition result.subsidy_included_in_regional_general_base equals $0.05
  definition result.regional_general_average_tax_rate equals Present content 0.0900
  assertion result.civil_protection_emergency_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Primer_Centimo_Exacto:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Primer_Centimo_Exacto:
  # u del primer céntimo: 0,06 x 0,09 = 0,005400, ya por encima del medio
  # céntimo -> $0.01. Es el importe más pequeño que produce una deducción
  # distinta de cero al 9 %: truncar en lugar de redondear daría $0.00.
  definition result.subsidy_included_in_regional_general_base equals $0.06
  definition result.regional_general_average_tax_rate equals Present content 0.0900
  assertion result.civil_protection_emergency_aid_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Primer_Centimo_Alto:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Primer_Centimo_Alto:
  # u + 0,01: 0,07 x 0,09 = 0,006300 -> $0.01. Confirma que a partir de 0,06 la
  # deducción es un céntimo y no medio, y que no hay otro escalón intermedio.
  definition result.subsidy_included_in_regional_general_base equals $0.07
  definition result.regional_general_average_tax_rate equals Present content 0.0900
  assertion result.civil_protection_emergency_aid_deduction = $0.01
```

## 4. 3 ter — frontera del medio céntimo: mitad al alza

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Medio_Centimo_Bajo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Medio_Centimo_Bajo:
  # u - 0,01 del punto donde el producto cae exactamente en el medio céntimo,
  # con el tipo 0,1000 del límite de 18.000,00: 0,04 x 0,10 = 0,004000 -> $0.00.
  definition result.subsidy_included_in_regional_general_base equals $0.04
  definition result.regional_general_average_tax_rate equals Present content 0.1000
  assertion result.civil_protection_emergency_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Medio_Centimo_Exacto:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Medio_Centimo_Exacto:
  # u del medio céntimo: 0,05 x 0,10 = 0,005000, fracción de céntimo exacta.
  # «Mitad al alza» (ADR 003 §3.d.1) da $0.01; truncar daría $0.00, que es el
  # caso anterior: los dos juntos fijan el criterio con un céntimo de diferencia.
  definition result.subsidy_included_in_regional_general_base equals $0.05
  definition result.regional_general_average_tax_rate equals Present content 0.1000
  assertion result.civil_protection_emergency_aid_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Medio_Centimo_Alto:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Medio_Centimo_Alto:
  # u + 0,01: 0,06 x 0,10 = 0,006000 -> $0.01.
  definition result.subsidy_included_in_regional_general_base equals $0.06
  definition result.regional_general_average_tax_rate equals Present content 0.1000
  assertion result.civil_protection_emergency_aid_deduction = $0.01
```

## 5. 3 ter — el tipo llega redondeado y se aplica tal cual

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Producto_Exacto_Quince_Cuatro_Nueve:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Producto_Exacto_Quince_Cuatro_Nueve:
  # Tipo del límite de 70.000,00: 0,1549 = 15,49 %. 12.000,00 x 0,1549 =
  # 1.858,800000 -> $1,858.80. Si el módulo dividiera otra vez por 100 saldrían
  # $18.59, y si redondeara el tipo a dos decimales de fracción (0,15) $1,800.00.
  definition result.subsidy_included_in_regional_general_base equals $12,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1549
  assertion result.civil_protection_emergency_aid_deduction = $1,858.80
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Producto_Con_Fraccion:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Producto_Con_Fraccion:
  # Tipo del límite de 90.000,00: 0,1688 = 16,88 %. 3.999,99 x 0,1688 =
  # 675,198312 -> $675.20. Truncar daría $675.19; es el único redondeo de la
  # cadena, porque el importe llega en `money` y el tipo en `decimal`.
  definition result.subsidy_included_in_regional_general_base equals $3,999.99
  definition result.regional_general_average_tax_rate equals Present content 0.1688
  assertion result.civil_protection_emergency_aid_deduction = $675.20
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Producto_Exacto_Dieciocho:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Producto_Exacto_Dieciocho:
  # Tipo del límite de 120.000,00: 0,1835 = 18,35 %. 10.000,00 x 0,1835 =
  # 1.835,000000 -> $1,835.00. Sin fracción de céntimo: si este caso falla, el
  # defecto no es de redondeo sino de la propia fórmula.
  definition result.subsidy_included_in_regional_general_base equals $10,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1835
  assertion result.civil_protection_emergency_aid_deduction = $1,835.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Producto_Exacto_Ultimo_Tramo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Producto_Exacto_Ultimo_Tramo:
  # Tipo del último tramo («En adelante», 24,75 % sobre la escala): 0,2004, el
  # cociente medio del tramo (35.077,50 / 175.000,00). 5.000,00 x 0,2004 =
  # 1.002,000000 -> $1,002.00, que son 552,00 euros más que la cuota íntegra de
  # la escala en 5.000,00 (450,00 al 9 %) y 235,50 menos que el marginal del
  # 24,75 % aplicado a la misma base (1.237,50): el tipo es una media y el módulo
  # aplica el que recibe, sin sustituirlo por el marginal.
  definition result.subsidy_included_in_regional_general_base equals $5,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.2004
  assertion result.civil_protection_emergency_aid_deduction = $1,002.00
```

## 6. 3 ter — tipo `Absent` y tipo cero

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Tipo_Absent:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Tipo_Absent:
  # Base liquidable general cero: `BalearicIslandsGeneralScale` devuelve `Absent`
  # (ADR 003 §3.e.4) y la deducción es $0.00 aunque haya 8.000,00 de subvención.
  # La subvención sin base liquidable no puede aplicarse tipo medio alguno; el
  # `rounding_notes` del ticket lo congela y es la única rama compatible con el
  # suelo de ADR 003 §4.1. Un módulo que tratara `Absent` como 0,3000 daría
  # $2,400.00 inventados.
  definition result.subsidy_included_in_regional_general_base equals $8,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.civil_protection_emergency_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Tipo_Cero:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Tipo_Cero:
  # Tipo medio existente y nulo, el otro modo de que el cociente del art. 74.2
  # LIRPF sea cero (base liquidable general íntegramente cubierta por el mínimo
  # autonómico). 8.000,00 x 0,0000 = 0,000000 -> $0.00: el producto por cero no
  # puede dejar un importe mínimo ni un céntimo de cortesía.
  definition result.subsidy_included_in_regional_general_base equals $8,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.0000
  assertion result.civil_protection_emergency_aid_deduction = $0.00
```

## 7. 3 ter — importes negativos (suelo `$0`) y tipo fuera de `[0, 1]`

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Subvencion_Negativa:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Subvencion_Negativa:
  # `negative_money`: un importe negativo en la base liquidable es dato fuera de
  # dominio del llamador (ADR 003 §4.4). -2.500,00 x 0,1549 = -387,250000 y el
  # suelo de ADR 003 §4.1 lo acota en $0.00: una deducción en cuota no puede
  # aumentar la cuota.
  definition result.subsidy_included_in_regional_general_base equals -$2,500.00
  definition result.regional_general_average_tax_rate equals Present content 0.1549
  assertion result.civil_protection_emergency_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Subvencion_Negativa_Un_Centimo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Subvencion_Negativa_Un_Centimo:
  # `negative_money` en el punto más pequeño posible: -0,01 x 0,1549 =
  # -0,001549, que redondeado a céntimos es -0,00. La salida tiene que ser $0.00
  # y no -$0.00: el suelo se aplica después del redondeo, no antes.
  definition result.subsidy_included_in_regional_general_base equals -$0.01
  definition result.regional_general_average_tax_rate equals Present content 0.1549
  assertion result.civil_protection_emergency_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Tipo_Negativo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Tipo_Negativo:
  # Un tipo negativo es imposible en la escala del art. 1 (todos sus tipos son
  # positivos), pero ADR 003 §3.e.2 acota los porcentajes en [0, 1]: se acota en
  # 0 y la deducción es 1.000,00 x 0 = $0.00, nunca -$50.00. Sin la cota saldrían
  # -$50.00 y el suelo los convertiría en $0.00 por una vía distinta: este caso
  # separa las dos lecturas.
  definition result.subsidy_included_in_regional_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content -0.0500
  assertion result.civil_protection_emergency_aid_deduction = $0.00
```

## 8. 3 ter — frontera del 100 %: la deducción no supera lo integrado en la base

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Cien_Por_Ciento_Bajo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Cien_Por_Ciento_Bajo:
  # u - 0,0001 del umbral «100 %» del backlog, con el tope en 1: 2.000,00 x
  # 0,9999 = 1.999,800000 -> $1,999.80, un veinte por debajo del importe
  # integrado en la base. Fija que el tipo se aplica como fracción y no como
  # porcentaje entero (2.000,00 x 99,99 = 199.980,00).
  definition result.subsidy_included_in_regional_general_base equals $2,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.9999
  assertion result.civil_protection_emergency_aid_deduction = $1,999.80
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Cien_Por_Ciento_Exacto:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Cien_Por_Ciento_Exacto:
  # u del umbral «100 %»: 2.000,00 x 1,0000 = 2.000,000000 -> $2,000.00, que es
  # exactamente el importe de la subvención integrado en la base. Es el techo que
  # el backlog marca como umbral: la ayuda se deduce sin coeficiente reductor
  # distinto del propio tipo.
  definition result.subsidy_included_in_regional_general_base equals $2,000.00
  definition result.regional_general_average_tax_rate equals Present content 1.0000
  assertion result.civil_protection_emergency_aid_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Ter_Cien_Por_Ciento_Alto:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Ter_Cien_Por_Ciento_Alto:
  # u + 0,0001: un tipo de 1,0001 (100,01 %) es imposible en la escala del art. 1
  # y ADR 003 §3.e.2 lo acota en 1: 2.000,00 x 1 = $2,000.00. Sin cota saldrían
  # 2.000,20 y el contribuyente deduciría más de lo que integró en la base.
  definition result.subsidy_included_in_regional_general_base equals $2,000.00
  definition result.regional_general_average_tax_rate equals Present content 1.0001
  assertion result.civil_protection_emergency_aid_deduction = $2,000.00
```

## 9. 3 quinquies.1 — rama general (la ayuda fuera de actividades económicas)

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_General_Producto_Exacto:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_General_Producto_Exacto:
  # Art. 3 quinquies.1, párrafo segundo: el tipo medio autonómico (0,1835, el del
  # límite de 120.000,00) sobre el importe integrado en la base liquidable
  # autonómica. 4.500,00 x 0,1835 = 825,750000 -> $825.75. La ayuda no forma parte
  # de actividades económicas, así que el apartado 2 no se aplica y
  # `business_net_income`, `subsidy_share_of_gross_income` y `total_gross_income`
  # no pueden alterar la salida: se declaran con los valores de un contribuyente
  # coherente (subvención de 4.500,00 sobre 120.000,00 de ingresos = 3,75 %).
  definition result.subsidy_included_in_regional_general_base equals $4,500.00
  definition result.regional_general_average_tax_rate equals Present content 0.1835
  definition result.includes_business_income equals false
  definition result.business_net_income equals $0.00
  definition result.subsidy_share_of_gross_income equals 0.0375
  definition result.total_gross_income equals $120,000.00
  assertion result.middle_east_war_aid_deduction = $825.75
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_General_Frontera_Cero:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_General_Frontera_Cero:
  # Umbral $0: sin ayuda integrada en la base no hay deducción. 0,00 x 0,1170 =
  # 0,000000 -> $0.00. Fija además que la rama de actividades económicas no
  # rescata un importe cuando `includes_business_income` es falso.
  definition result.subsidy_included_in_regional_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1170
  definition result.includes_business_income equals false
  definition result.business_net_income equals $45,000.00
  definition result.subsidy_share_of_gross_income equals 0.0000
  definition result.total_gross_income equals $90,000.00
  assertion result.middle_east_war_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_General_Primer_Centimo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_General_Primer_Centimo:
  # Primer céntimo de esta rama con el tipo del primer tramo: 0,06 x 0,09 =
  # 0,005400 -> $0.01 (el caso 0,05 daría 0,004500 -> $0.00, y es el mismo par
  # que §3.4-§3.5, aquí sobre el scope del art. 3 quinquies).
  definition result.subsidy_included_in_regional_general_base equals $0.06
  definition result.regional_general_average_tax_rate equals Present content 0.0900
  definition result.includes_business_income equals false
  definition result.business_net_income equals $10,000.00
  definition result.subsidy_share_of_gross_income equals 0.0005
  definition result.total_gross_income equals $120,000.00
  assertion result.middle_east_war_aid_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_General_Tipo_Absent:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_General_Tipo_Absent:
  # Base liquidable general cero -> tipo `Absent` (ADR 003 §3.e.4) -> $0.00. La
  # ayuda de 3.000,00 no se deduce sin tipo medio, y la rama de actividades
  # económicas tampoco la recupera.
  definition result.subsidy_included_in_regional_general_base equals $3,000.00
  definition result.regional_general_average_tax_rate equals Absent
  definition result.includes_business_income equals false
  definition result.business_net_income equals $0.00
  definition result.subsidy_share_of_gross_income equals 0.0250
  definition result.total_gross_income equals $120,000.00
  assertion result.middle_east_war_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_General_Subvencion_Negativa:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_General_Subvencion_Negativa:
  # `negative_money` en este scope: -1.000,00 x 0,1688 = -168,800000, acotado en
  # $0.00 por el suelo de ADR 003 §4.1.
  definition result.subsidy_included_in_regional_general_base equals -$1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1688
  definition result.includes_business_income equals false
  definition result.business_net_income equals $0.00
  definition result.subsidy_share_of_gross_income equals 0.0000
  definition result.total_gross_income equals $100,000.00
  assertion result.middle_east_war_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_General_Cien_Por_Ciento:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_General_Cien_Por_Ciento:
  # Umbral «100 %» en esta rama: 3.000,00 x 1,0000 = $3,000.00, el importe
  # íntegro de la ayuda integrada en la base, sin coeficiente reductor.
  definition result.subsidy_included_in_regional_general_base equals $3,000.00
  definition result.regional_general_average_tax_rate equals Present content 1.0000
  definition result.includes_business_income equals false
  definition result.business_net_income equals $0.00
  definition result.subsidy_share_of_gross_income equals 0.0300
  definition result.total_gross_income equals $100,000.00
  assertion result.middle_east_war_aid_deduction = $3,000.00
```

## 10. 3 quinquies.2 — la ayuda dentro de rendimientos de actividades económicas

En esta rama la base de la deducción no es la ayuda integrada en la base general sino «la parte
proporcional del rendimiento neto reducido que corresponda a la ayuda o subvención respecto del total
de ingresos íntegros». En todos los casos de esta sección la parte proporcional declarada coincide
exactamente con el cociente entre la ayuda y el total de ingresos íntegros (`$20,000.00 / $100,000.00
= 0.2000`), de modo que la deducción esperada es la misma se calcule el cociente dentro del módulo o se
tome la fracción del llamador: la discrepancia de lectura queda aislada en el cierre (§13.2), no en
los valores de los casos.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Parte_Proporcional:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Parte_Proporcional:
  # Art. 3 quinquies.2: parte proporcional = 60.000,00 x (20.000,00 / 100.000,00)
  # = 60.000,00 x 0,2000 = 12.000,00; deducción = 12.000,00 x 0,1549 =
  # 1.858,800000 -> $1,858.80. Es el mismo resultado que el caso §5.1 con el
  # mismo tipo y la misma base, pero llegando por el prorrateo del apartado 2:
  # si el módulo aplicara el tipo sobre la ayuda íntegra (20.000,00) daría
  # $3,098.00, y si lo aplicara sobre el rendimiento neto entero (60.000,00),
  # $9,294.00.
  definition result.subsidy_included_in_regional_general_base equals $20,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1549
  definition result.includes_business_income equals true
  definition result.business_net_income equals $60,000.00
  definition result.subsidy_share_of_gross_income equals 0.2000
  definition result.total_gross_income equals $100,000.00
  assertion result.middle_east_war_aid_deduction = $1,858.80
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Cien_Por_Ciento:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Cien_Por_Ciento:
  # Umbral «100 %» del backlog en el extremo alto de la parte proporcional: toda
  # la actividad es la subvención (50.000,00 de 50.000,00), luego la parte
  # proporcional del rendimiento neto reducido es el rendimiento entero,
  # 40.000,00 x 1,0000 = 40.000,00; deducción = 40.000,00 x 0,1170 = 4.680,000000
  # -> $4,680.00. Un módulo que añadiera además la ayuda integrada en la base
  # (40.000,00 + 50.000,00) se saldría de la base liquidable: el apartado 2
  # sustituye el importe, no lo suma.
  definition result.subsidy_included_in_regional_general_base equals $50,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1170
  definition result.includes_business_income equals true
  definition result.business_net_income equals $40,000.00
  definition result.subsidy_share_of_gross_income equals 1.0000
  definition result.total_gross_income equals $50,000.00
  assertion result.middle_east_war_aid_deduction = $4,680.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Parte_Cero:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Parte_Cero:
  # Extremo bajo de la parte proporcional: ninguna parte del rendimiento neto
  # reducido corresponde a la ayuda (0,0000), luego la base de la deducción es
  # 30.000,00 x 0 = 0,00 y la deducción es $0.00 por mucha actividad que haya.
  # Aquí el divisor está sano (90.000,00): lo que se lleva a cero es el
  # numerador, no el denominador.
  definition result.subsidy_included_in_regional_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1549
  definition result.includes_business_income equals true
  definition result.business_net_income equals $30,000.00
  definition result.subsidy_share_of_gross_income equals 0.0000
  definition result.total_gross_income equals $90,000.00
  assertion result.middle_east_war_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Divisor_Cero:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Divisor_Cero:
  # `zero_divisor` sobre el único divisor del ticket (`total_gross_income`,
  # `zero_divisor_fields`): sin ingresos íntegros no hay cociente posible y la
  # parte proporcional es 0.0000; 30.000,00 x 0 = 0,00 y la deducción es $0.00.
  # El divisor se blinda antes de dividir (ADR 003 §3.e.2: `Integer.max of
  # (n, 1)`), de modo que el cociente nunca puede ser 20.000,00 / 0.
  definition result.subsidy_included_in_regional_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1549
  definition result.includes_business_income equals true
  definition result.business_net_income equals $30,000.00
  definition result.subsidy_share_of_gross_income equals 0.0000
  definition result.total_gross_income equals $0.00
  assertion result.middle_east_war_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Rendimiento_Negativo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Rendimiento_Negativo:
  # `negative_money` en el rendimiento neto reducido: la actividad económica
  # cierra el ejercicio con pérdidas (-5.000,00) y la ayuda es el 10 % de los
  # ingresos íntegros. Parte proporcional = -5.000,00 x 0,1000 = -500,00;
  # deducción = -500,00 x 0,1549 = -77,450000, acotada en $0.00 por el suelo de
  # ADR 003 §4.1: con rendimiento negativo no se deduce, no se "devuelve".
  definition result.subsidy_included_in_regional_general_base equals $8,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1549
  definition result.includes_business_income equals true
  definition result.business_net_income equals -$5,000.00
  definition result.subsidy_share_of_gross_income equals 0.1000
  definition result.total_gross_income equals $80,000.00
  assertion result.middle_east_war_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Tipo_Absent:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Tipo_Absent:
  # La rama del apartado 2 también se apaga con el tipo `Absent`: la parte
  # proporcional existe (12.000,00) pero no hay tipo medio que aplicarle
  # (ADR 003 §3.e.4) -> $0.00.
  definition result.subsidy_included_in_regional_general_base equals $20,000.00
  definition result.regional_general_average_tax_rate equals Absent
  definition result.includes_business_income equals true
  definition result.business_net_income equals $60,000.00
  definition result.subsidy_share_of_gross_income equals 0.2000
  definition result.total_gross_income equals $100,000.00
  assertion result.middle_east_war_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Un_Solo_Redondeo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Economica_Un_Solo_Redondeo:
  # Caso que separa «un solo redondeo» (ADR 003 §3.d.1) de dos encadenados. Parte
  # proporcional = 1.063,02 x 0,1375 = 146,165250 (la ayuda es el 13,75 % de
  # 100.000,00 = 13.750,00). La cadena correcta multiplica en `decimal`:
  # 146,165250 x 0,0900 = 13,1548725000 -> $13.15. Un módulo que convirtiera la
  # parte proporcional a `money` antes de aplicar el tipo multiplicaría
  # 146,17 x 0,09 = 13,1553 -> $13.16 y se llevaría un céntimo de más.
  definition result.subsidy_included_in_regional_general_base equals $13,750.00
  definition result.regional_general_average_tax_rate equals Present content 0.0900
  definition result.includes_business_income equals true
  definition result.business_net_income equals $1,063.02
  definition result.subsidy_share_of_gross_income equals 0.1375
  definition result.total_gross_income equals $100,000.00
  assertion result.middle_east_war_aid_deduction = $13.15
```

## 11. 3 sexties — talidomida

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Frontera_Cero:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Frontera_Cero:
  # Umbral $0: sin ayuda integrada en la base general no hay deducción.
  # 0,00 x 0,0900 = 0,000000 -> $0.00.
  definition result.aid_included_in_regional_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.0900
  assertion result.thalidomide_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Un_Centimo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Un_Centimo:
  # Umbral $0 en su punto superior: 0,01 x 0,2004 = 0,002004 -> $0.00, por debajo
  # del medio céntimo.
  definition result.aid_included_in_regional_general_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 0.2004
  assertion result.thalidomide_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Primer_Centimo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Primer_Centimo:
  # Primer céntimo al 9 %: 0,06 x 0,09 = 0,005400 -> $0.01 (0,05 daría $0.00,
  # como en §3.4).
  definition result.aid_included_in_regional_general_base equals $0.06
  definition result.regional_general_average_tax_rate equals Present content 0.0900
  assertion result.thalidomide_aid_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Medio_Centimo_Exacto:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Medio_Centimo_Exacto:
  # Medio céntimo exacto con el tipo 0,1000: 0,05 x 0,10 = 0,005000 -> $0.01 por
  # «mitad al alza» (ADR 003 §3.d.1).
  definition result.aid_included_in_regional_general_base equals $0.05
  definition result.regional_general_average_tax_rate equals Present content 0.1000
  assertion result.thalidomide_aid_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Producto_Con_Fraccion:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Producto_Con_Fraccion:
  # La ayuda del art. 3 sexties se integra íntegra en la base general, sin
  # prorrateo alguno (a diferencia del art. 3 quinquies.2): 4.999,99 x 0,1835 =
  # 917,498165 -> $917.50. Truncar daría $917.49.
  definition result.aid_included_in_regional_general_base equals $4,999.99
  definition result.regional_general_average_tax_rate equals Present content 0.1835
  assertion result.thalidomide_aid_deduction = $917.50
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Producto_Exacto:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Producto_Exacto:
  # Sin fracción de céntimo: 2.500,00 x 0,2004 = 501,000000 -> $501.00, con el
  # tipo del último tramo de la escala.
  definition result.aid_included_in_regional_general_base equals $2,500.00
  definition result.regional_general_average_tax_rate equals Present content 0.2004
  assertion result.thalidomide_aid_deduction = $501.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Tipo_Absent:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Tipo_Absent:
  # Tipo `Absent` (base liquidable general cero, ADR 003 §3.e.4) -> $0.00 con
  # 12.000,00 de ayuda dentro de la base: la ayuda existe, el tipo no.
  definition result.aid_included_in_regional_general_base equals $12,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.thalidomide_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Ayuda_Negativa:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Ayuda_Negativa:
  # `negative_money`: -125,00 x 0,1688 = -21,100000, acotado en $0.00 por el
  # suelo de ADR 003 §4.1.
  definition result.aid_included_in_regional_general_base equals -$125.00
  definition result.regional_general_average_tax_rate equals Present content 0.1688
  assertion result.thalidomide_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Cien_Por_Ciento:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Talidomida_Cien_Por_Ciento:
  # Umbral «100 %»: 1.500,00 x 1,0000 = $1,500.00, el importe íntegro de la
  # ayuda, sin coeficiente reductor distinto del propio tipo.
  definition result.aid_included_in_regional_general_base equals $1,500.00
  definition result.regional_general_average_tax_rate equals Present content 1.0000
  assertion result.thalidomide_aid_deduction = $1,500.00
```

## 12. Los tres artículos a la vez

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Tres_Deducciones_A_La_Vez:
  output emergencia scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction
  output oriente scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
  output talidomida scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Tres_Deducciones_A_La_Vez:
  # Ninguno de los tres artículos declara incompatibilidad con los otros dos (el
  # 3 ter y el 3 sexties dicen «podrá aplicar una deducción» y el 3 quinquies
  # «pueden aplicar»), así que quien integre en la base las tres ayudas deduce
  # las tres: 7.500,00 x 0,1688 = 1.266,000000 -> $1,266.00 cada una. Un módulo
  # que las tratara como alternativas daría $0.00 en dos de ellas, y la
  # `catala-metadata` congelada no tiene ninguna `exception` que lo justifique.
  definition emergencia.subsidy_included_in_regional_general_base equals $7,500.00
  definition emergencia.regional_general_average_tax_rate equals Present content 0.1688
  definition oriente.subsidy_included_in_regional_general_base equals $7,500.00
  definition oriente.regional_general_average_tax_rate equals Present content 0.1688
  definition oriente.includes_business_income equals false
  definition oriente.business_net_income equals $0.00
  definition oriente.subsidy_share_of_gross_income equals 0.0625
  definition oriente.total_gross_income equals $120,000.00
  definition talidomida.aid_included_in_regional_general_base equals $7,500.00
  definition talidomida.regional_general_average_tax_rate equals Present content 0.1688
  assertion emergencia.civil_protection_emergency_aid_deduction = $1,266.00
  assertion oriente.middle_east_war_aid_deduction = $1,266.00
  assertion talidomida.thalidomide_aid_deduction = $1,266.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Dos_Ramas_Mismo_Importe:
  output general scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
  output economica scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction
scope Test_Oracle_BalearicIslands_W2IB06_Oriente_Dos_Ramas_Mismo_Importe:
  # Las dos ramas del art. 3 quinquies aplican el mismo tipo medio, de modo que
  # cuando la parte proporcional del apartado 2 coincide con la ayuda integrada
  # en la base (aquí 12.000,00 por las dos vías), las dos salidas tienen que ser
  # idénticas: 12.000,00 x 0,1549 = 1.858,800000 -> $1,858.80. Fija que el
  # apartado 2 no es una deducción adicional ni tiene un tipo propio.
  definition general.subsidy_included_in_regional_general_base equals $12,000.00
  definition general.regional_general_average_tax_rate equals Present content 0.1549
  definition general.includes_business_income equals false
  definition general.business_net_income equals $0.00
  definition general.subsidy_share_of_gross_income equals 0.0000
  definition general.total_gross_income equals $100,000.00
  definition economica.subsidy_included_in_regional_general_base equals $12,000.00
  definition economica.regional_general_average_tax_rate equals Present content 0.1549
  definition economica.includes_business_income equals true
  definition economica.business_net_income equals $24,000.00
  definition economica.subsidy_share_of_gross_income equals 0.5000
  definition economica.total_gross_income equals $24,000.00
  assertion general.middle_east_war_aid_deduction = $1,858.80
  assertion economica.middle_east_war_aid_deduction = $1,858.80
```

## 13. Cobertura y lo que este fichero no prueba

- **44 casos** y **47 aserciones** sobre los tres *scope* de la `catala-metadata` congelada.
  `BalearicIslandsCivilProtectionEmergencyAidDeduction` concentra la fórmula completa (20 casos,
  §3-§8), `BalearicIslandsMiddleEastWarAidDeduction` añade las dos ramas del art. 3 quinquies (13
  casos, §9-§10, más uno en §12) y `BalearicIslandsThalidomideAidDeduction` repite las
  comprobaciones imprescindibles de su rama (9 casos, §11, más uno en §12); §12 cruza los tres
  artículos a la vez.
- **Umbrales del ticket.** `$0` en `$0` y `$0.01` en los tres *scope* (§3.1-§3.2, §9.2, §11.1-§11.2)
  más el primer céntimo con sus tres puntos `u − 0,01`, `u`, `u + 0,01` (§3.3-§3.5, §4.1-§4.3,
  §9.3, §11.3-§11.4). `100 %` en `0.9999`, `1.0000` y `1.0001` (§8.1-§8.3, §9.6, §10.2, §11.9).
- **`edge_classes`.** `negative_money` en los cuatro *scope* con importe negativo literal (§7.1,
  §7.2, §9.5, §10.5, §11.8). `zero_divisor` sobre `total_gross_income`: divisor a `$0.00` con la
  parte proporcional a `0.0` (§10.4) y, en el extremo contrario, parte proporcional al `100 %`
  con el divisor sano (§10.2). `empty_and_singleton_list` y `boundary_dates` no aplican: la
  interfaz no tiene listas ni fechas.
- **Redondeo único.** §10.7 es el caso que distingue una sola conversión a `money` de dos
  encadenadas: prorratear en `decimal` da `$13.15` y convertir la parte proporcional antes de
  aplicar el tipo da `$13.16`. §5.2 y §11.5 separan «redondear» de «truncar».
- **Escala autonómica.** No hay tramos que probar en este módulo; §2 deja documentado que los siete
  tipos usados son los cocientes de la tabla del art. 1 en sus límites, con la columna «Cuota
  íntegra» del BOE cerrando al céntimo y el límite en el tramo inferior (ADR 003 §1.2). La tabla y su
  redondeo son de `W2-IB-01`.
- **Dudas que este fichero deja abiertas y se escalan en el cierre JSON del ticket** (no se ajustan
  aquí, `AGENTS.md` §5.2):
  1. **Art. 3 ter: «tipo mediano» frente a «tipo medio».** El texto fijado dice «el tipo mediano de
     gravamen» y la spec congelada modela «tipo medio». La mediana no es calculable con los datos del
     modelo y el Manual de la AEAT lee «tipo medio»; la spec resuelve con la lectura del Manual
     (D-IB-12) y este fichero la acepta, pero es una discrepancia literal que debe constar como
     decisión del Planner, no como silencio del Coder.
  2. **`subsidy_share_of_gross_income` frente a `total_gross_income`.** La interfaz declara a la vez
     la fracción que ya es el cociente del apartado 2 y el divisor declarado en
     `zero_divisor_fields`. Ningún caso de §10 distingue las dos lecturas porque todos mantienen
     `share = ayuda / total` exactamente; queda por decidir si el módulo recalcula el cociente desde
     los importes o toma la fracción del llamador, y qué resultado procede cuando divergen.
  3. **Requisitos de hecho sin entrada en la interfaz.** El art. 3 quinquies se refiere a las ayudas
     «durante el año 2026» y el art. 3 sexties al periodo 1950-1985: son requisitos acreditados del
     llamador y no entradas del *scope* (ADR 003 §4.2), de modo que ningún caso puede probar que el
     módulo los exija.
- **Puerta de entrega:** `clerk typecheck` en verde. `clerk test` no se usa como criterio: el ticket
  corre en paralelo al Coder sobre un esqueleto sin lógica y el cruce de estas aserciones con la
  implementación lo hace la auditoría *streaming* al juntar las dos ramas.
