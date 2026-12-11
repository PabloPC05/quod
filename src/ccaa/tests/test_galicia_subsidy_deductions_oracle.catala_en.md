> Using Galicia_subsidy_deductions

# Tests (Oracle) — W2-GA-13 Deducción de subvenciones por incendios forestales, ELA y talidomida mediante los tipos medios de gravamen

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), artículo 5, apartados **Dieciséis** (líneas 555-559),
**Veinticuatro** (líneas 679-681) y **Veintiséis** (líneas 701-703). La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/galicia.json`, con huella
`1cf13a01026435fb611f5774bd70a98e5090efdb8b40fc8b87c89131c91c4225`.

## 0. Texto de los tres apartados (cita literal)

**Dieciséis. Deducción por las subvenciones y/o ayudas obtenidas como consecuencia de los daños
causados por los incendios forestales que provocaron la activación del Peifoga en situación 2
acaecidos en Galicia en 2025.**

Cuando el contribuyente integre en la base imponible general el importe correspondiente a una
subvención o cualquier otra ayuda pública obtenida de la Administración general de la Comunidad
Autónoma de Galicia de las incluidas en el Decreto 76/2025, de 29 de agosto, de medidas urgentes de
ayuda para la reparación de los daños causados por los incendios forestales producidos en Galicia
durante el verano y el otoño de 2025, podrá aplicarse una deducción en la cuota íntegra autonómica
del impuesto sobre la renta de las personas físicas.

El importe de dicha deducción será el resultado de aplicar los tipos medios de gravamen al importe
de la subvención en la base liquidable.

**Veinticuatro. Deducción por las ayudas y subvenciones recibidas por personas con diagnóstico de
esclerosis lateral amiotrófica o con sus fenotipos.**

Cuando el contribuyente integre en la base imponible general el importe correspondiente a una
subvención o cualquier otra ayuda pública destinadas a personas con diagnóstico de esclerosis
lateral amiotrófica o con sus fenotipos, podrá aplicar una deducción en la cuota íntegra autonómica
del impuesto sobre la renta de las personas físicas, que consistirá en el importe resultante de
aplicar los tipos medios de gravamen al importe de la subvención o ayuda pública en la base
liquidable.

**Veintiséis. Deducción por las ayudas recibidas por las personas afectadas por la talidomida en
España durante el periodo 1950-1985.**

Cuando el contribuyente integre en la base imponible general el importe correspondiente a la ayuda
pública destinada a las personas afectadas por la talidomida en España durante el periodo
1950-1985, podrá aplicar una deducción en la cuota íntegra autonómica del impuesto sobre la renta
de las personas físicas, que consistirá en el importe resultante de aplicar los tipos medios de
gravamen al importe de la ayuda pública en la base liquidable.

## 1. Convenciones con las que se fijan los valores esperados

1. **Una sola operación, un solo redondeo.** Los tres apartados dicen lo mismo: la deducción es «el
   resultado de aplicar los tipos medios de gravamen al importe de la subvención o ayuda pública».
   No hay porcentaje propio, ni prorrateo, ni tope: `deducción = redondeo_al_céntimo(importe ×
   tipo)`. El tipo **no** se reconstruye dentro del módulo (el `rounding_notes` del ticket lo
   prohíbe): llega ya redondeado a cuatro decimales de fracción y se aplica tal cual. Por eso cada
   valor esperado de este fichero es un único producto, y la única decisión de redondeo es la de
   ese producto (ADR 003 §3.c.1, §3.c.3 y §3.d.1; ADR 004 §7).
2. **El redondeo del producto es al céntimo más próximo, mitad al alza** (ADR 003 §3.d.1 y §3.e.1).
   `money` redondea alejándose de cero en cada operación, y aquí solo hay una. Los casos §5 y §6
   separan «redondear» de «truncar» con productos de fracción de céntimo exacta y con fracción
   no exacta.
3. **El tipo es una fracción en `[0, 1]`**, cuatro decimales de fracción = dos decimales del
   porcentaje (ADR 003 §3.e.2 y divergencia D-4): `0.1050` es el 10,50 %, no el 105 %. Los casos
   §6 fijan que el módulo **no** vuelve a dividir por 100 ni redondea el tipo a un decimal de
   porcentaje: `$1,000.00 × 0.1050` son `$105.00`, no `$110.00` (0,11) ni `$10.50` (0,0105).
4. **Suelo en `$0` de toda deducción en cuota** (ADR 003 §4.1, «regla de las deducciones» de la
   Oleada 2): el importe de una deducción es una minoración y nunca es negativo. Con una base de la
   deducción negativa —dato fuera de dominio del llamador, ADR 003 §4.4— el producto sale negativo
   y la salida se acota en `$0.00`. Ningún apartado de los tres tiene cláusula expresa de no
   negatividad (a diferencia de los apartados 22.1 y 23.5 del mismo artículo): el suelo es la
   convención del proyecto, no una lectura del texto, y por eso se prueba en §9 con la aritmética a
   la vista.
5. **Tipo `Absent` → `$0.00`.** El tipo medio general autonómico del art. 74.2 LIRPF no existe
   cuando no hay base liquidable general y `Galicia_scale` devuelve `Absent` en lugar de inventar un
   cero (ADR 003 §3.e.4, divergencia D-5). El texto no dice qué deducción procede entonces; el
   `rounding_notes` del ticket lo congela en `$0.00` («no hay cuota que devolver») y es la única
   rama compatible con el suelo de §4.1. Los casos §8 lo fijan, y el cierre del ticket lo deja
   anotado como convención de la spec, no del BOE.
6. **No hay umbrales, ni topes, ni porcentajes adicionales que probar.** El `boundary_thresholds`
   del ticket está vacío y `boundary_thresholds` es literalmente el conjunto de importes y edades
   del texto: ninguno de los tres apartados fija un importe máximo, un porcentaje ni una edad. La
   comprobación con el Manual práctico de Renta 2025 (ADR 004 §6) lo confirma: la página de la AEAT
   de la deducción por ELA
   (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-galicia/ayudas-subvenciones-recibidas-personas-diagnostico-ela.html>)
   y la de la talidomida
   (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-galicia/ayudas-recibidas-personas-afectadas-talidomida-1985.html>)
   reproducen la fórmula sin límite alguno («El importe de esta deducción será el resultado de
   aplicar los tipos medios de gravamen al importe de la subvención o ayuda pública que se integre
   en la base liquidable»). Un tope inventado por el módulo es, por tanto, un error detectable: los
   casos §7 usan importes en los que cualquier tope recortaría.
7. **Las fronteras que este ticket sí tiene son internas al redondeo**, porque no hay umbral legal.
   Se prueban las dos únicas discontinuidades de la fórmula en `money`: (i) el **primer céntimo**, el
   importe a partir del cual el producto deja de redondearse a cero, y (ii) el **medio céntimo
   exacto**, donde «mitad al alza» decide. Las dos con sus tres puntos `u − 0,01`, `u` y `u + 0,01`
   (§4 y §5). Un caso `0` y un caso de un céntimo de base abren §4, como pide `AGENTS.md` §2 para
   la frontera inferior.
8. **Cadena de excepciones: no hay ninguna.** Ninguno de los tres apartados hace prevalecer un
   supuesto sobre otro ni los declara incompatibles entre sí ni con el resto del artículo 5; el
   único requisito general es la justificación documental del art. 5.Uno, párrafo segundo («quedará
   en todo caso condicionada a la justificación documental adecuada y suficiente del supuesto de
   hecho»), que es un hecho acreditado del llamador y no una entrada del *scope* (ADR 003 §4.2). No
   hay, por tanto, ningún `label`/`exception` que probar en la `catala-metadata` congelada, y el
   caso §12.2 fija la consecuencia: ELA y talidomida a la vez dan las **dos** deducciones íntegras,
   porque el texto no las declara incompatibles.
9. **Las `edge_classes` declaradas se cubren con la evidencia que pide `scripts/check_boundaries.py`.**
   El ticket declara solo `zero_divisor`, con `zero_divisor_fields` vacío: el único «divisor» de la
   cadena es el denominador del tipo medio (la base liquidable general del art. 74.2), cuyo cero se
   manifiesta aquí como el tipo `Absent` (§8.3 y §8.4) y como el tipo `0.0000` (§8.1 y §8.2). No hay
   listas en la interfaz (nada que probar de `empty_and_singleton_list`) ni fechas (nada de
   `boundary_dates`); `negative_money` no está declarada, pero se prueban igualmente las bases
   negativas porque el suelo en `$0` de §4.1 se juega justo ahí (§9).
10. **Ningún caso depende de la escala autonómica como *scope*.** Este módulo no tiene tramos, así
    que no hay columna «Cuota íntegra» del BOE que contrastar en él; la coherencia de la tabla del
    art. 4 y de su columna de cuota es de `W2-GA-01` (`test_galicia_scale_oracle.catala_en.md`). Lo
    que sí se documenta aquí es de dónde sale cada tipo que usan los casos (§2) y que el módulo lo
    aplica **tal como llega**, sin recalcularlo (§6.5).

## 2. Los tipos medios que el art. 4 puede producir

El tipo que el módulo recibe es `regional_general_average_tax_rate` de `Galicia_scale`: el cociente
`(cuota íntegra autonómica) ÷ (base liquidable general)`, redondeado a cuatro decimales de fracción
(art. 74.2 LIRPF, ADR 003 §3.e.2), con la cuota ya minorada en la parte del mínimo autonómico.
Todos los tipos de este fichero son valores que esa cadena produce, y se justifican con el mínimo
autonómico de un contribuyente sin descendientes en Galicia, **`$5,789.00`** (el mismo importe que
usa el Oracle de `W2-GA-01`), cuya cuota en la escala es `5.789,00 × 9 % = 521,01`:

| Base liquidable general | Cuota del art. 4 | Mínimo (5.789,00) | Cuota menos mínimo | Cociente | Tipo |
| ---: | ---: | ---: | ---: | ---: | ---: |
| `12,985.35` | `1,168.68` | `521.01` | `647.67` | 0,0498770… | **`0.0499`** |
| `21,068.60` | `2,110.38` | `521.01` | `1,589.37` | 0,0754378… | **`0.0754`** |
| `35,200.00` | `4,215.96` | `521.01` | `3,694.95` | 0,1049701… | **`0.1050`** |
| `60,000.00` | `8,779.16` | `521.01` | `8,258.15` | 0,1376358… | **`0.1376`** |
| `100,000.00` | `17,779.16` | `521.01` | `17,258.15` | 0,1725814… | **`0.1726`** |
| `200,000.00` | `40,279.16` | `521.01` | `39,758.15` | 0,1987907… | **`0.1988`** |

La columna «Cuota íntegra» del cuadro del BOE cierra en sus cuatro límites con un solo redondeo
final, que es la prueba de que el límite del tramo pertenece al tramo inferior (ADR 003 §1.2) y de
que la tabla del art. 4 es aritmética y no una lista de cifras sueltas:

- `12.985,35 × 9 % = 1.168,6815` → **`1.168,68`** (la fila lo publica así).
- `1.168,6815 + 8.083,25 × 11,65 % = 2.110,380125` → **`2.110,38`** (y `8.083,25 × 11,65 % = 941,6986`,
  que sumado a la cuota anterior redondeada da lo mismo).
- `2.110,380125 + 14.131,40 × 14,90 % = 4.215,958725` → **`4.215,96`**.
- `4.215,958725 + 24.800,00 × 18,40 % = 8.779,158725` → **`8.779,16`**.
- Por encima de `60.000,00`: `8.779,158725 + resto × 22,50 %` (tramo «En adelante»); con
  `200.000,00` da `8.779,158725 + 140.000 × 22,50 % = 40.279,158725` → **`40.279,16`**.

El tipo **`0.0000`** también es alcanzable: si la base liquidable general es enteramente mínimo
autonómico (por ejemplo `5.789,00`), la cuota es `$0.00` y el cociente da cero (§8.1 y §8.2). Y el
tipo **`Absent`** lo es cuando la base liquidable general es `$0.00` (§8.3 y §8.4).

## 3. Aritmética a mano de los tres apartados

| Apartado | Fórmula | Tope |
| :--- | :--- | :--- |
| 5.Dieciséis | `redondeo(importe_subvención × tipo medio general autonómico)` | no hay |
| 5.Veinticuatro | `redondeo(importe_subvención_o_ayuda × tipo medio general autonómico)` | no hay |
| 5.Veintiséis | `redondeo(importe_ayuda × tipo medio general autonómico)` | no hay |

Los tres *scope* son la misma fórmula sobre la misma interfaz, así que los casos se reparten así: §4
a §9 usan `GaliciaForestFireSubsidyDeduction` para agotar la fórmula (fronteras, redondeo, tipo
cero, tipo ausente, suelo); §10 y §11 repiten las comprobaciones imprescindibles en
`GaliciaAlsSubsidyDeduction` y `GaliciaThalidomideAidDeduction` para que ninguna de las tres ramas
pueda quedarse sin cobertura si el módulo se escribe de una vez; §12 fija el contraste cruzado.

## 4. 5.Dieciséis — frontera del importe: `$0`, un céntimo y el primer céntimo de deducción

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Cero:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Cero:
  # Frontera inferior: importe de la subvención cero. Cualquier tipo por cero es
  # cero. 0,00 x 0,0499 = 0,000000 -> $0.00.
  definition result.subsidy_deduction_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.0499
  assertion result.forest_fire_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Un_Centimo:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Un_Centimo:
  # Importe positivo mínimo en `money`: 0,01 x 0,0499 = 0,000499 -> $0.00.
  # Una base positiva no basta para que haya deducción: el producto no llega al
  # medio céntimo.
  definition result.subsidy_deduction_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 0.0499
  assertion result.forest_fire_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Primer_Centimo_Bajo:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Primer_Centimo_Bajo:
  # u - 0,01 de la primera deducción de un céntimo, con tipo 0,0499: u = 0,10
  # porque 0,005 / 0,0499 = 0,10020... y el importe menor en céntimos que lo
  # supera es 0,10. 0,10 x 0,0499 = 0,004990 -> $0.00 (no llega al medio céntimo).
  definition result.subsidy_deduction_base equals $0.10
  definition result.regional_general_average_tax_rate equals Present content 0.0499
  assertion result.forest_fire_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Primer_Centimo_Exacto:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Primer_Centimo_Exacto:
  # u de la primera deducción de un céntimo: 0,11 x 0,0499 = 0,005489, que está
  # por encima del medio céntimo y redondea a $0.01. Un módulo que truncara daría
  # $0.00 y dejaría al contribuyente sin la deducción mínima.
  definition result.subsidy_deduction_base equals $0.11
  definition result.regional_general_average_tax_rate equals Present content 0.0499
  assertion result.forest_fire_subsidy_deduction = $0.01
```

## 5. 5.Dieciséis — frontera del medio céntimo: mitad al alza

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Medio_Centimo_Bajo:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Medio_Centimo_Bajo:
  # u - 0,01 del punto en que el producto cae exactamente en el medio céntimo,
  # con tipo 0,1050: 124,99 x 0,105 = 13,123950 -> $13.12.
  definition result.subsidy_deduction_base equals $124.99
  definition result.regional_general_average_tax_rate equals Present content 0.1050
  assertion result.forest_fire_subsidy_deduction = $13.12
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Medio_Centimo_Exacto:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Medio_Centimo_Exacto:
  # u del medio céntimo: 125,00 x 0,105 = 13,125000, fracción de céntimo exacta.
  # «Mitad al alza» (ADR 003 §3.d.1) da $13.13; truncar daría $13.12, que es el
  # caso anterior: los dos casos juntos fijan el criterio con un céntimo.
  definition result.subsidy_deduction_base equals $125.00
  definition result.regional_general_average_tax_rate equals Present content 0.1050
  assertion result.forest_fire_subsidy_deduction = $13.13
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Medio_Centimo_Alto:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Medio_Centimo_Alto:
  # u + 0,01: 125,01 x 0,105 = 13,126050 -> $13.13.
  definition result.subsidy_deduction_base equals $125.01
  definition result.regional_general_average_tax_rate equals Present content 0.1050
  assertion result.forest_fire_subsidy_deduction = $13.13
```

## 6. 5.Dieciséis — el tipo llega redondeado y se aplica tal cual, con un solo redondeo final

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Tipo_Diez_Por_Ciento_Y_Medio_Tal_Cual:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Tipo_Diez_Por_Ciento_Y_Medio_Tal_Cual:
  # 0,1050 es el 10,50 %: 1.000,00 x 0,1050 = 105,000000 -> $105.00. Si el
  # módulo redondeara el tipo a un decimal de porcentaje (0,11) saldrían $110.00,
  # y si lo dividiera otra vez por 100 saldrían $10.50.
  definition result.subsidy_deduction_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1050
  assertion result.forest_fire_subsidy_deduction = $105.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Tipo_Trece_Por_Ciento_Y_Medio_Tal_Cual:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Tipo_Trece_Por_Ciento_Y_Medio_Tal_Cual:
  # El tipo que produce la escala para 60.000,00 es 0,1376 (13,76 %), con cuatro
  # decimales de fracción: 1.000,00 x 0,1376 = 137,600000 -> $137.60. Redondear el
  # tipo a dos decimales de fracción (0,14) daría $140.00 y truncarlo a tres
  # (0,137) daría $137.00.
  definition result.subsidy_deduction_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1376
  assertion result.forest_fire_subsidy_deduction = $137.60
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Producto_Con_Fraccion:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Producto_Con_Fraccion:
  # Producto con cuatro decimales: 3.999,99 x 0,1376 = 550,398624 -> $550.40.
  # Truncar daría $550.39; encadenar redondeos sobre `money` no tiene aquí dónde
  # producirse porque el texto describe una sola magnitud (ADR 003 §3.c.3).
  definition result.subsidy_deduction_base equals $3,999.99
  definition result.regional_general_average_tax_rate equals Present content 0.1376
  assertion result.forest_fire_subsidy_deduction = $550.40
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Producto_Exacto:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Producto_Exacto:
  # Sin fracción de céntimo: 10.000,00 x 0,1376 = 1.376,000000 -> $1,376.00. Aísla
  # la fórmula del redondeo: si este caso falla, el defecto no es de céntimos.
  definition result.subsidy_deduction_base equals $10,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1376
  assertion result.forest_fire_subsidy_deduction = $1,376.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Tipo_No_Se_Recalcula:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Tipo_No_Se_Recalcula:
  # La subvención se integra en una base liquidable general de 35.200,00, cuyo
  # cociente exacto es 3.694,95 / 35.200,00 = 0,1049701... y cuyo tipo redondeado
  # es 0,1050. Si el importe de la subvención coincide con la base liquidable, la
  # deducción es 35.200,00 x 0,1050 = 3.696,00, es decir 1,05 euros MÁS que la
  # cuota íntegra (3.694,95): el módulo aplica el tipo redondeado que recibe y no
  # rehace el cociente. Un módulo que recalculara el tipo desde la base daría
  # $3,694.95.
  definition result.subsidy_deduction_base equals $35,200.00
  definition result.regional_general_average_tax_rate equals Present content 0.1050
  assertion result.forest_fire_subsidy_deduction = $3,696.00
```

## 7. 5.Dieciséis — no hay tope: cualquier límite recortaría estos dos importes

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Sin_Tope_Cien_Mil:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Sin_Tope_Cien_Mil:
  # 100.000,00 x 0,1726 = 17.260,000000 -> $17,260.00. El texto no fija ningún
  # límite y el Manual práctico de Renta 2025 reproduce la fórmula sin tope
  # (ADR 004 §6): un tope de 600, 300 o 4.000 euros dejaría la salida muy por
  # debajo de este importe.
  definition result.subsidy_deduction_base equals $100,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1726
  assertion result.forest_fire_subsidy_deduction = $17,260.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Sin_Tope_Ciento_Ochenta_Y_Cinco_Mil:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Sin_Tope_Ciento_Ochenta_Y_Cinco_Mil:
  # 185.000,00 x 0,1988 = 36.778,000000 -> $36,778.00. Con el tipo del tramo
  # «En adelante» aplicado a una base liquidable de 200.000,00, el importe supera
  # cualquier tope del artículo 5 y también el de la propia deducción por ELA del
  # Manual: no hay recorte que aplicar.
  definition result.subsidy_deduction_base equals $185,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1988
  assertion result.forest_fire_subsidy_deduction = $36,778.00
```

## 8. 5.Dieciséis — tipo cero y tipo ausente (la clase `zero_divisor` del ticket)

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Tipo_Cero:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Tipo_Cero:
  # zero_divisor, primera evidencia: tipo medio Present con valor cero, que es lo
  # que devuelve `Galicia_scale` cuando la base liquidable general es toda mínimo
  # autonómico (5.789,00 de base -> cuota 0,00 -> cociente 0,0000). Es un tipo
  # legal, no `Absent`: 75.000,00 x 0,0 = 0,000 -> $0.00.
  definition result.subsidy_deduction_base equals $75,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.0
  assertion result.forest_fire_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Y_Tipo_Cero:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Y_Tipo_Cero:
  # Los dos extremos del dominio a la vez: base 0,00 y tipo 0,0. 0,00 x 0,0 = 0.
  definition result.subsidy_deduction_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.0
  assertion result.forest_fire_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Tipo_Ausente:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Tipo_Ausente:
  # zero_divisor, segunda evidencia: el denominador del tipo medio (la base
  # liquidable general del art. 74.2) es cero, así que el tipo no existe y
  # `Galicia_scale` devuelve Absent (ADR 003 §3.e.4). La subvención sí está
  # integrada, pero no hay cuota que devolver: la deducción es $0.00, nunca un
  # error ni un importe negativo.
  definition result.subsidy_deduction_base equals $50,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.forest_fire_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Cero_Y_Tipo_Ausente:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Cero_Y_Tipo_Ausente:
  # Las dos ausencias a la vez: sin importe y sin tipo. Las dos ramas del
  # `match` del tipo tienen que dar $0.00, también la de Absent.
  definition result.subsidy_deduction_base equals $0.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.forest_fire_subsidy_deduction = $0.00
```

## 9. 5.Dieciséis — suelo en `$0.00`: el importe de una deducción nunca es negativo (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Negativa:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Negativa:
  # Importe negativo literal (dato fuera de dominio del llamador, ADR 003 §4.4):
  # -1.000,00 x 0,1376 = -137,600000 -> el producto es negativo y la salida se
  # acota en $0.00, porque una deducción en cuota es una minoración y no puede
  # sumar a la cuota. Sin suelo, el módulo devolvería -$137.60.
  definition result.subsidy_deduction_base equals -$1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1376
  assertion result.forest_fire_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Negativa_Un_Centimo:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Negativa_Un_Centimo:
  # El negativo más pequeño en `money`: -0,01 x 0,1050 = -0,001050, que redondea
  # a cero (y aun así el suelo lo deja en $0.00, nunca en -$0.00).
  definition result.subsidy_deduction_base equals -$0.01
  definition result.regional_general_average_tax_rate equals Present content 0.1050
  assertion result.forest_fire_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Negativa_Medio_Centimo:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Base_Negativa_Medio_Centimo:
  # El negativo del caso del medio céntimo: -125,00 x 0,105 = -13,125, que
  # `money` redondea alejándose de cero a -13,13. El suelo lo lleva a $0.00: el
  # criterio no es «redondear a cero» sino «nunca negativo».
  definition result.subsidy_deduction_base equals -$125.00
  definition result.regional_general_average_tax_rate equals Present content 0.1050
  assertion result.forest_fire_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Fuego_Tipo_Negativo:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Fuego_Tipo_Negativo:
  # Un tipo no es un importe: el contrato del art. 74.2 lo fija como fracción en
  # [0, 1] (ADR 003 §3.e.2), así que un tipo negativo es un dato fuera de dominio.
  # Aun así el resultado no puede restar de la cuota: 1.000,00 x -0,05 = -50,00 ->
  # $0.00.
  definition result.subsidy_deduction_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content -0.05
  assertion result.forest_fire_subsidy_deduction = $0.00
```

## 10. 5.Veinticuatro — ELA: la misma fórmula en su propio *scope*

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Ela_Producto:
  output result scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Ela_Producto:
  # 2.345,67 x 0,0754 = 176,863518 -> $176.86. Importe con fracción de céntimo y
  # tipo que la escala produce para 21.068,60 de base liquidable general.
  definition result.subsidy_deduction_base equals $2,345.67
  definition result.regional_general_average_tax_rate equals Present content 0.0754
  assertion result.als_subsidy_deduction = $176.86
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Ela_Medio_Centimo:
  output result scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Ela_Medio_Centimo:
  # Medio céntimo exacto en el segundo scope: 125,00 x 0,105 = 13,125000 ->
  # $13.13. Si el suelo o el redondeo se hubieran escrito solo en el primer scope,
  # este caso lo detecta.
  definition result.subsidy_deduction_base equals $125.00
  definition result.regional_general_average_tax_rate equals Present content 0.1050
  assertion result.als_subsidy_deduction = $13.13
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Ela_Base_Cero:
  output result scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Ela_Base_Cero:
  # Frontera inferior del segundo scope: 0,00 x 0,1376 = 0 -> $0.00.
  definition result.subsidy_deduction_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1376
  assertion result.als_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Ela_Tipo_Ausente:
  output result scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Ela_Tipo_Ausente:
  # zero_divisor en el segundo scope: sin base liquidable general no hay tipo
  # medio y la ayuda no genera deducción. $0.00.
  definition result.subsidy_deduction_base equals $50,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.als_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Ela_Base_Negativa:
  output result scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction
scope Test_Oracle_Galicia_W2GA13_Ela_Base_Negativa:
  # Suelo en el segundo scope: -1.000,00 x 0,1376 = -137,60 -> $0.00.
  definition result.subsidy_deduction_base equals -$1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1376
  assertion result.als_subsidy_deduction = $0.00
```

## 11. 5.Veintiséis — talidomida: la misma fórmula en su propio *scope*

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Talidomida_Producto:
  output result scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction
scope Test_Oracle_Galicia_W2GA13_Talidomida_Producto:
  # 2.345,67 x 0,1376 = 322,764192 -> $322.76. Misma base que el caso de ELA y
  # tipo distinto: los dos importes no pueden ser iguales por accidente.
  definition result.subsidy_deduction_base equals $2,345.67
  definition result.regional_general_average_tax_rate equals Present content 0.1376
  assertion result.thalidomide_aid_deduction = $322.76
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Talidomida_Base_Cero:
  output result scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction
scope Test_Oracle_Galicia_W2GA13_Talidomida_Base_Cero:
  # Frontera inferior del tercer scope: 0,00 x 0,1726 = 0 -> $0.00.
  definition result.subsidy_deduction_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1726
  assertion result.thalidomide_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Talidomida_Tipo_Ausente:
  output result scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction
scope Test_Oracle_Galicia_W2GA13_Talidomida_Tipo_Ausente:
  # zero_divisor en el tercer scope: tipo Absent -> $0.00.
  definition result.subsidy_deduction_base equals $50,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.thalidomide_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Talidomida_Base_Negativa:
  output result scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction
scope Test_Oracle_Galicia_W2GA13_Talidomida_Base_Negativa:
  # Suelo en el tercer scope: -1.000,00 x 0,1726 = -172,60 -> $0.00.
  definition result.subsidy_deduction_base equals -$1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1726
  assertion result.thalidomide_aid_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Talidomida_Sin_Tope:
  output result scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction
scope Test_Oracle_Galicia_W2GA13_Talidomida_Sin_Tope:
  # Sin tope también en el tercer scope: 185.000,00 x 0,1988 = 36.778,000000 ->
  # $36,778.00. Un tope copiado del apartado 22 o 23 recortaría este importe.
  definition result.subsidy_deduction_base equals $185,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1988
  assertion result.thalidomide_aid_deduction = $36,778.00
```

## 12. Los tres apartados describen la misma mecánica y no son incompatibles entre sí

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Tres_Apartados_Mismo_Resultado:
  output fuego scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
  output ela scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction
  output talidomida scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction
scope Test_Oracle_Galicia_W2GA13_Tres_Apartados_Mismo_Resultado:
  # «El importe de dicha deducción será el resultado de aplicar los tipos medios de
  # gravamen al importe de la subvención» (5.Dieciséis), «que consistirá en el
  # importe resultante de aplicar los tipos medios de gravamen» (5.Veinticuatro y
  # 5.Veintiséis): los tres apartados son la misma operación. Con el mismo importe
  # y el mismo tipo, los tres tienen que dar 10.000,00 x 0,1376 = 1.376,00.
  definition fuego.subsidy_deduction_base equals $10,000.00
  definition fuego.regional_general_average_tax_rate equals Present content 0.1376
  definition ela.subsidy_deduction_base equals $10,000.00
  definition ela.regional_general_average_tax_rate equals Present content 0.1376
  definition talidomida.subsidy_deduction_base equals $10,000.00
  definition talidomida.regional_general_average_tax_rate equals Present content 0.1376
  assertion fuego.forest_fire_subsidy_deduction = $1,376.00
  assertion ela.als_subsidy_deduction = $1,376.00
  assertion talidomida.thalidomide_aid_deduction = $1,376.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA13_Ela_Y_Talidomida_A_La_Vez:
  output ela scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction
  output talidomida scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction
scope Test_Oracle_Galicia_W2GA13_Ela_Y_Talidomida_A_La_Vez:
  # El texto no declara incompatibles los apartados veinticuatro y veintiséis
  # (cada uno dice «podrá aplicar una deducción» sin cláusula de incompatibilidad),
  # así que quien integre las dos ayudas deduce las dos: 2.345,67 x 0,105 =
  # 246,29535 -> $246.30 cada una, $492.60 en total. Un módulo que las tratara
  # como alternativas daría $0.00 en una de las dos, y la cadena de excepciones no
  # existe en la `catala-metadata` congelada.
  definition ela.subsidy_deduction_base equals $2,345.67
  definition ela.regional_general_average_tax_rate equals Present content 0.1050
  definition talidomida.subsidy_deduction_base equals $2,345.67
  definition talidomida.regional_general_average_tax_rate equals Present content 0.1050
  assertion ela.als_subsidy_deduction = $246.30
  assertion talidomida.thalidomide_aid_deduction = $246.30
```

## 13. Cobertura y lo que este fichero no prueba

- **34 casos** y **37 aserciones** sobre los tres *scope*. `GaliciaForestFireSubsidyDeduction`
  concentra la fórmula completa (22 casos propios); `GaliciaAlsSubsidyDeduction` y
  `GaliciaThalidomideAidDeduction` repiten las cinco comprobaciones imprescindibles de su rama (5
  cada uno) y §12 cruza los tres apartados.
- **Fronteras:** `boundary_thresholds` está vacío porque los tres apartados no fijan umbrales,
  edades ni porcentajes. Las dos fronteras internas del redondeo (`u − 0,01`, `u`, `u + 0,01`) se
  prueban en §4 (primer céntimo con tipo `0,0499`) y §5 (medio céntimo exacto con tipo `0,1050`), y
  la frontera inferior `$0` / `$0.01` abre §4 — y se repite en los tres *scope*.
- **`edge_classes`:** `zero_divisor` cubierta con las cuatro evidencias que admite esta interfaz:
  tipo `Present 0.0` (§8.1, §8.2) y tipo `Absent` (§8.3, §8.4), repetidas en ELA (§10.4) y
  talidomida (§11.3). `empty_and_singleton_list` y `boundary_dates` no aplican: la interfaz no tiene
  listas ni fechas. `negative_money` no está declarada en el ticket, pero las bases negativas se
  prueban igualmente en los tres *scope* (§9.1-§9.3, §10.5, §11.4) porque el suelo en `$0` de
  ADR 003 §4.1 se juega exactamente ahí.
- **Lo que no se prueba aquí, y por qué:** la coherencia de la columna «Cuota íntegra» del art. 4 es
  de `W2-GA-01` (se documenta en §2 solo para justificar los tipos); la incompatibilidad con otras
  deducciones del artículo 5 es del cierre (`W2-GA-15`, ADR 004 §2); y el requisito de justificación
  documental del art. 5.Uno es un hecho acreditado del llamador, no una entrada del *scope*
  (ADR 003 §4.2).
- **Puerta de entrega:** `clerk typecheck` en verde. `clerk test` no se usa como criterio: el ticket
  corre en paralelo al Coder y el cruce de estas aserciones con la implementación lo hace la
  auditoría *streaming* al juntar las dos ramas.
