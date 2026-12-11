> Using Catalonia_thalidomide_deduction

# Tests (Oracle) — W2-CT-12 Deducción por las ayudas a las personas afectadas por la talidomida en España durante el periodo 1950-1985 (art. 612-13)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: el fichero se ha escrito solo
con el texto del BOE, la `catala-metadata` congelada y los ADR. Si un caso falla, el hallazgo es que
el módulo o la especificación están mal, y se escala con el cierre JSON del ticket
(`docs/ticket_reports/W2-CT-12__oracle.json`).

Texto fijado: `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (BOE-A-2024-6951, commit
`af00db0c3136bc6b6758ca2cd20807994b70f6c2`), artículo 612-13, líneas 422-432. La interfaz que se
prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/cataluna.json`, con
huella `efe16486aa76ffd74b593e865235426498d840753f91f541cbfb509a25d0f258`.

## 0. El texto que fija la deducción (cita literal)

```text
###### Artículo 612-13. Deducción por las ayudas recibidas por las personas afectadas por la talidomida en España durante el periodo 1950-1985.

1\. Pueden aplicarse una deducción en la cuota íntegra autonómica los contribuyentes que integren en la base imponible general el importe correspondiente a la ayuda pública destinada a las personas afectadas por la talidomida en España en el periodo 1950-1985.

2\. El importe de la deducción es el resultado de aplicar los tipos medios de gravamen al importe de la ayuda pública que se integre en la base liquidable.

3\. La deducción es aplicable a las ayudas públicas percibidas e integradas por el contribuyente en las bases imponibles generales de los ejercicios 2023 y sucesivos.

4\. Para aplicar la deducción en las autoliquidaciones de los ejercicios 2023, 2024 y 2025 es necesario que el contribuyente inste a su rectificación de acuerdo con lo establecido por la normativa tributaria.

> <small>Se añade por el art. 37.1 de la Ley 11/2026, de 9 de julio. [Ref. BOE-A-2026-24007](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-24007)</small>
```

## 1. Lo que se deduce del texto, y con qué convención

1. **Una sola operación, un solo redondeo.** El apartado 2 dice exactamente una cosa: «El importe de
   la deducción es el resultado de aplicar los tipos medios de gravamen al importe de la ayuda
   pública que se integre en la base liquidable». No hay porcentaje propio, ni prorrateo, ni tope,
   ni escala: `deducción = redondeo_al_céntimo(importe_de_la_ayuda × tipo_medio)`. La spec congelada
   lo confirma con un `internal deduction_amount content decimal` y un `output
   thalidomide_deduction content money`: la cadena se arrastra en `decimal` y se convierte a `money`
   una sola vez (ADR 003 §3.d.1, ADR 005 §9). Cada valor esperado de este fichero es, por tanto, un
   único producto y una única decisión de redondeo.
2. **El redondeo es al céntimo más próximo, mitad al alza** (ADR 003 §3.d.1 y §3.e.1): `money`
   redondea alejándose de cero en la conversión final. El §5 separa «redondear» de «truncar» con un
   producto cuya fracción de céntimo es exactamente medio céntimo, y el §4 fija el primer céntimo
   de deducción.
3. **El tipo llega como fracción en `[0, 1]` con cuatro decimales de fracción y se aplica tal
   cual.** «Dos decimales» de un tipo (art. 74.2 LIRPF, ADR 003 §3.e.2) son dos decimales del
   *porcentaje*, es decir cuatro de la fracción: `0.1485` es el 14,85 %, no el 148,5 %. El tipo lo
   produce `CataloniaGeneralScale` (`W2-CT-01`), que lo redondea una sola vez a cuatro decimales de
   fracción; el módulo de este ticket **no** lo vuelve a redondear, no lo divide por 100 y no rehace
   el cociente desde la base. El §6 fija las tres cosas con casos que cambiarían de resultado.
4. **Suelo en `$0` de toda deducción** (ADR 003 §4.1): una deducción en cuota es una minoración y
   nunca es negativa. El contrato del llamador excluye una ayuda negativa, pero el §9 prueba igual
   la clase `negative_money` declarada por el ticket y fija la salida en `$0.00`, que es lo que exige
   el suelo y lo único compatible con una ayuda negativa.
5. **Tipo cero → `$0.00`, sin ramas opcionales.** ADR 005 §9 deja el tipo como dato `decimal` no
   opcional: con base liquidable general cero el llamador entrega `0` y la ayuda integrada en esa
   base también es cero. El §7 fija que un tipo `0.0000` produce `$0.00` con cualquier importe de
   ayuda, y que **no** hay ninguna rama de tipo ausente que probar en esta interfaz.
6. **No hay umbrales, ni topes, ni porcentajes adicionales.** El `boundary_thresholds` del ticket
   está vacío y es literal: el artículo 612-13 no fija ni un importe máximo, ni un porcentaje, ni una
   edad. Las únicas discontinuidades de la fórmula son internas a `money` —el primer céntimo y el
   medio céntimo exacto— y se prueban en §4 y §5; el §8 fija con dos importes altos que ningún tope
   inventado puede recortar la salida.
7. **No hay cadena de excepciones.** La `catala-metadata` congelada no declara `label` ni
   `exception`, y el texto no hace prevalecer un supuesto sobre otro ni los declara incompatibles: el
   único requisito es el hecho del contribuyente (estar afectado por la talidomida en el periodo
   1950-1985, integrar la ayuda en la base imponible general del ejercicio 2023 o posterior y, en
   2023-2025, instar la rectificación del apartado 4), que es un hecho acreditado del llamador y no
   una entrada del *scope* (ADR 003 §4.2). No hay, por tanto, ningún `label`/`exception` que probar;
   el §7.3 lo deja escrito para que la ausencia sea explícita y no un olvido.
8. **Las `edge_classes` declaradas se cubren con su evidencia.** El ticket declara solo
   `negative_money` (`edge_classes_strict: true`), y su evidencia es el §9, con importes negativos
   literales. No hay listas en la interfaz (nada de `empty_and_singleton_list`), no hay fechas (nada
   de `boundary_dates`) y el único «divisor» de la cadena —la base liquidable general del art. 74.2
   LIRPF, denominador del tipo medio— se manifiesta aquí como el tipo `0.0000` del §7, porque el
   cociente lo hace `CataloniaGeneralScale` y no este módulo (`zero_divisor_fields` vacío en el
   backlog).
9. **La escala autonómica no forma parte de este alcance.** El *scope* no tiene tramos ni tabla, así
   que no hay columna «Cuota íntegra» que contrastar **en él**: la coherencia de la tabla del art.
   611-1 es de `W2-CT-01` (`src/ccaa/tests/test_catalonia_scale_oracle.catala_en.md`). Lo que sí se
   documenta en el §2 es la aritmética de esa tabla —cierra al céntimo en sus siete límites, prueba
   de que el límite pertenece al tramo inferior (ADR 003 §1.2)— y de dónde sale cada tipo que usan
   los casos, para que ningún valor esperado dependa de una cifra inventada.

## 2. Los tipos medios que la escala catalana puede producir

Con base liquidable general `B`, `CataloniaGeneralScale` publica
`tipo = (cuota íntegra autonómica de la base general) ÷ B`, redondeado una sola vez a cuatro
decimales de fracción (art. 74.2 LIRPF, ADR 003 §3.e.2). La cuota íntegra es
`escala(B) − escala(parte del mínimo autonómico que cae en la base general)` (art. 74.1.1.º y 2.º
LIRPF), y el mínimo del contribuyente sin descendientes es `$5,550.00` (art. 611-2 del Decreto
Legislativo 1/2024), cuya cuota en el primer tramo es `5.550,00 × 9,50 % = 527,25`.

La tabla del art. 611-1, copiada del texto fijado, cierra al céntimo en sus siete límites y con un
solo redondeo final por tramo —es la prueba aritmética de que el límite pertenece al tramo inferior
(ADR 003 §1.2): `12.500,00 × 9,50 % = 1.187,50`; `9.500,00 × 12,50 % = 1.187,50` y
`1.187,50 + 1.187,50 = 2.375,00`; `11.000,00 × 16,00 % = 1.760,00` y `2.375,00 + 1.760,00 = 4.135,00`;
`20.000,00 × 19,00 % = 3.800,00` y `4.135,00 + 3.800,00 = 7.935,00`; `37.000,00 × 21,50 % = 7.955,00`
y `7.935,00 + 7.955,00 = 15.890,00`; `30.000,00 × 23,50 % = 7.050,00` y `15.890,00 + 7.050,00 =
22.940,00`; `55.000,00 × 24,50 % = 13.475,00` y `22.940,00 + 13.475,00 = 36.415,00`.

| Base liquidable general | Cuota del art. 611-1 | Menos mínimo (527,25) | Cociente | Tipo |
| ---: | ---: | ---: | ---: | ---: |
| `$20,000.00` | `$2,125.00` | `$1,597.75` | 0,0798875 | **`0.0799`** |
| `$25,000.00` | `$2,855.00` | `$2,327.75` | 0,0931100 | **`0.0931`** |
| `$40,000.00` | `$5,465.00` | `$4,937.75` | 0,12344375 | **`0.1234`** |
| `$60,000.00` | `$9,440.00` | `$8,912.75` | 0,14854583 | **`0.1485`** |
| `$100,000.00` | `$18,240.00` | `$17,712.75` | 0,1771275 | **`0.1771`** |

Los cocientes, uno a uno: `20.000,00` es `1.187,50 + 7.500,00 × 12,50 % = 1.187,50 + 937,50 =
2.125,00`; `25.000,00` es `2.375,00 + 3.000,00 × 16,00 % = 2.375,00 + 480,00 = 2.855,00`;
`40.000,00` es `4.135,00 + 7.000,00 × 19,00 % = 4.135,00 + 1.330,00 = 5.465,00`; `60.000,00` es
`7.935,00 + 7.000,00 × 21,50 % = 7.935,00 + 1.505,00 = 9.440,00`; `100.000,00` es
`15.890,00 + 10.000,00 × 23,50 % = 15.890,00 + 2.350,00 = 18.240,00`. Todos los tipos de este
fichero salen de ahí, salvo los dos extremos del dominio (`0.0000` y `1.0000`), que se prueban en §7
porque son los bordes de la fracción en `[0, 1]` que fija la `catala-metadata`.

El tipo `0.0000` también es alcanzable desde la escala: con base liquidable general igual al mínimo
autonómico (`$5,550.00`), la cuota es `527,25 − 527,25 = 0` y el cociente es cero. Es el caso del
§7.1.

## 3. Aritmética a mano de la deducción

`D = redondeo_al_céntimo_más_proximo( max(0; A) × r )`, con `A` = `public_aid_in_general_base`
(importe de la ayuda integrada en la base liquidable general, art. 612-13.2 y ADR 005 §9) y `r` =
`regional_general_average_tax_rate` (tipo medio autonómico de la base liquidable general, art. 74.2
LIRPF).

| Caso | Aritmética | Deducción |
| :--- | :--- | ---: |
| §4.1 | `0,00 × 0,1485 = 0` | `$0.00` |
| §4.2 | `0,01 × 0,1485 = 0,001485` | `$0.00` |
| §4.3 | `0,03 × 0,1485 = 0,004455` | `$0.00` |
| §4.4 | `0,04 × 0,1485 = 0,005940` | `$0.01` |
| §4.5 | `0,05 × 0,1485 = 0,007425` | `$0.01` |
| §5.1 | `9,99 × 0,1485 = 1,483515` | `$1.48` |
| §5.2 | `10,00 × 0,1485 = 1,485000` | `$1.49` |
| §5.3 | `10,01 × 0,1485 = 1,486485` | `$1.49` |
| §6.1 | `1.000,00 × 0,0799 = 79,900000` | `$79.90` |
| §6.2 | `1.000,00 × 0,1234 = 123,400000` | `$123.40` |
| §6.3 | `1.000,00 × 0,1771 = 177,100000` | `$177.10` |
| §6.4 | `1.000,00 × 0,1485 = 148,500000` | `$148.50` |
| §6.5 | `3.999,99 × 0,0931 = 372,399069` | `$372.40` |
| §6.6 | `10.000,00 × 0,1234 = 1.234,000000` | `$1,234.00` |
| §6.7 | `25.000,00 × 0,0931 = 2.327,500000` | `$2,327.50` |
| §6.8 | `60.000,00 × 0,1485 = 8.910,000000` | `$8,910.00` |
| §7.1 | `10.000,00 × 0,0000 = 0` | `$0.00` |
| §7.2 | `2.345,67 × 0,0000 = 0` | `$0.00` |
| §7.3 | `1.000,00 × 1,0000 = 1.000,000000` | `$1,000.00` |
| §7.4 | `1.000,00 × 0,0001 = 0,100000` | `$0.10` |
| §8.1 | `100.000,00 × 0,1771 = 17.710,000000` | `$17,710.00` |
| §8.2 | `250.000,00 × 0,1485 = 37.125,000000` | `$37,125.00` |
| §9.1 | `−1.234,56 × 0,1485 = −183,332160` → suelo | `$0.00` |
| §9.2 | `−0,01 × 0,1485 = −0,001485` → suelo | `$0.00` |
| §9.3 | `−1.234,56 × 0,0000 = 0` → suelo | `$0.00` |

## 4. Frontera inferior del importe: `$0`, un céntimo y el primer céntimo de deducción

El primer céntimo de deducción con el tipo `0.1485` está en `0,005 ÷ 0,1485 = 0,033670…`, así que el
importe menor en céntimos que lo supera es `$0.04`: la frontera se escribe `$0.03`, `$0.04` y
`$0.05`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Ayuda_Cero:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Ayuda_Cero:
  # Frontera inferior: ayuda integrada en la base liquidable general igual a cero.
  # 0,00 × 0,1485 = 0 → $0.00. Con una ayuda positiva el mismo tipo sí da deducción
  # (§6.4), así que este $0.00 procede del importe y no de una rama que anule todo.
  definition result.public_aid_in_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals 0.1485
  assertion result.thalidomide_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Ayuda_Un_Centimo:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Ayuda_Un_Centimo:
  # Importe positivo mínimo en `money`: 0,01 × 0,1485 = 0,001485 → $0.00. Una ayuda
  # positiva no basta para que haya deducción: el producto no llega al medio céntimo.
  definition result.public_aid_in_general_base equals $0.01
  definition result.regional_general_average_tax_rate equals 0.1485
  assertion result.thalidomide_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Primer_Centimo_Bajo:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Primer_Centimo_Bajo:
  # u − 0,01 del primer céntimo de deducción: 0,03 × 0,1485 = 0,004455, que no llega
  # al medio céntimo → $0.00.
  definition result.public_aid_in_general_base equals $0.03
  definition result.regional_general_average_tax_rate equals 0.1485
  assertion result.thalidomide_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Primer_Centimo_Exacto:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Primer_Centimo_Exacto:
  # u del primer céntimo de deducción: 0,04 × 0,1485 = 0,00594, por encima del medio
  # céntimo → $0.01. Un módulo que truncara daría $0.00 y dejaría al contribuyente sin
  # la deducción mínima.
  definition result.public_aid_in_general_base equals $0.04
  definition result.regional_general_average_tax_rate equals 0.1485
  assertion result.thalidomide_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Primer_Centimo_Alto:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Primer_Centimo_Alto:
  # u + 0,01: 0,05 × 0,1485 = 0,007425 → $0.01. Un céntimo más de ayuda no añade un
  # segundo céntimo de deducción: el producto no llega a 0,015.
  definition result.public_aid_in_general_base equals $0.05
  definition result.regional_general_average_tax_rate equals 0.1485
  assertion result.thalidomide_deduction = $0.01
```

## 5. Frontera del medio céntimo: mitad al alza

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Medio_Centimo_Bajo:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Medio_Centimo_Bajo:
  # u − 0,01 del punto en que el producto cae exactamente en el medio céntimo, con tipo
  # 0,1485: 9,99 × 0,1485 = 1,483515 → $1.48.
  definition result.public_aid_in_general_base equals $9.99
  definition result.regional_general_average_tax_rate equals 0.1485
  assertion result.thalidomide_deduction = $1.48
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Medio_Centimo_Exacto:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Medio_Centimo_Exacto:
  # u del medio céntimo: 10,00 × 0,1485 = 1,485000, fracción de céntimo exactamente
  # medio céntimo. «Mitad al alza» (ADR 003 §3.d.1) da $1.49; truncar daría $1.48, que
  # es el caso anterior: los dos juntos fijan el criterio con un céntimo de diferencia.
  definition result.public_aid_in_general_base equals $10.00
  definition result.regional_general_average_tax_rate equals 0.1485
  assertion result.thalidomide_deduction = $1.49
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Medio_Centimo_Alto:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Medio_Centimo_Alto:
  # u + 0,01: 10,01 × 0,1485 = 1,486485 → $1.49.
  definition result.public_aid_in_general_base equals $10.01
  definition result.regional_general_average_tax_rate equals 0.1485
  assertion result.thalidomide_deduction = $1.49
```

## 6. El tipo llega con cuatro decimales de fracción y se aplica tal cual

Cada caso de esta sección falla con una implementación distinta y plausible: redondear el tipo a dos
decimales de fracción (`0.0799` → `0.08`), redondearlo a dos decimales del porcentaje pero
dividiéndolo otra vez por 100 (`0.1485` → `0,0015`), o rehacer el cociente desde la base.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Tipo_Cuatro_Decimales_0799:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Tipo_Cuatro_Decimales_0799:
  # 0,0799 es el 7,99 % (tipo de una base de 20.000,00, §2): 1.000,00 × 0,0799 =
  # 79,900000 → $79.90. Redondear el tipo a dos decimales de fracción (0,08) daría
  # $80.00.
  definition result.public_aid_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals 0.0799
  assertion result.thalidomide_deduction = $79.90
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Tipo_Cuatro_Decimales_1234:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Tipo_Cuatro_Decimales_1234:
  # 0,1234 es el 12,34 % (base de 40.000,00): 1.000,00 × 0,1234 = 123,400000 →
  # $123.40. Redondear el tipo a dos decimales de fracción (0,12) daría $120.00.
  definition result.public_aid_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals 0.1234
  assertion result.thalidomide_deduction = $123.40
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Tipo_Cuatro_Decimales_1771:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Tipo_Cuatro_Decimales_1771:
  # 0,1771 es el 17,71 % (base de 100.000,00): 1.000,00 × 0,1771 = 177,100000 →
  # $177.10. Redondear el tipo a dos decimales de fracción (0,18) daría $180.00;
  # truncarlo a tres (0,177) daría $177.00.
  definition result.public_aid_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals 0.1771
  assertion result.thalidomide_deduction = $177.10
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Tipo_No_Se_Divide_Por_Cien:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Tipo_No_Se_Divide_Por_Cien:
  # El tipo es una fracción en [0, 1], no un porcentaje: 1.000,00 × 0,1485 =
  # 148,500000 → $148.50. Dividirlo otra vez por 100 daría $1.48.
  definition result.public_aid_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals 0.1485
  assertion result.thalidomide_deduction = $148.50
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Producto_Con_Fraccion:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Producto_Con_Fraccion:
  # Producto con seis decimales: 3.999,99 × 0,0931 = 372,399069 → $372.40. Truncar
  # daría $372.39. La cadena se compone en `decimal` y se convierte a `money` una sola
  # vez (ADR 003 §3.d.1), así que no hay segundo redondeo que arrastrar.
  definition result.public_aid_in_general_base equals $3,999.99
  definition result.regional_general_average_tax_rate equals 0.0931
  assertion result.thalidomide_deduction = $372.40
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Producto_Exacto:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Producto_Exacto:
  # Sin fracción de céntimo: 10.000,00 × 0,1234 = 1.234,000000 → $1,234.00. Aísla la
  # fórmula del redondeo: si este caso falla, el defecto no está en los céntimos.
  definition result.public_aid_in_general_base equals $10,000.00
  definition result.regional_general_average_tax_rate equals 0.1234
  assertion result.thalidomide_deduction = $1,234.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Tipo_No_Se_Recalcula_Veinticinco_Mil:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Tipo_No_Se_Recalcula_Veinticinco_Mil:
  # La ayuda coincidiendo con la base liquidable general de 25.000,00, cuyo cociente
  # exacto es 2.327,75 ÷ 25.000,00 = 0,093110 y cuyo tipo redondeado es 0,0931:
  # 25.000,00 × 0,0931 = 2.327,500000 → $2,327.50, cincuenta céntimos MENOS que la
  # cuota íntegra (2.327,75). Un módulo que rehiciera el cociente desde la base daría
  # $2,327.75: el tipo se aplica como llega, redondeado.
  definition result.public_aid_in_general_base equals $25,000.00
  definition result.regional_general_average_tax_rate equals 0.0931
  assertion result.thalidomide_deduction = $2,327.50
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Tipo_No_Se_Recalcula_Sesenta_Mil:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Tipo_No_Se_Recalcula_Sesenta_Mil:
  # El mismo control con la base de 60.000,00: cociente exacto 8.912,75 ÷ 60.000,00 =
  # 0,14854583 y tipo 0,1485. 60.000,00 × 0,1485 = 8.910,000000 → $8,910.00, es decir
  # 2,75 euros por debajo de la cuota íntegra. Rehacer el cociente daría $8,912.75.
  definition result.public_aid_in_general_base equals $60,000.00
  definition result.regional_general_average_tax_rate equals 0.1485
  assertion result.thalidomide_deduction = $8,910.00
```

## 7. Los dos extremos del tipo: `0.0000` (base liquidable general cero) y `1.0000`

El art. 74.2 LIRPF y ADR 005 §9 dejan el tipo como un dato no opcional: con base liquidable general
cero el llamador entrega `0` y la ayuda integrada en esa base es también cero. El §7.3 fija además
que la ausencia de cadena de excepciones es real: con un tipo a la unidad —el borde superior de la
fracción en `[0, 1]`— la deducción es la ayuda íntegra y ningún `label` la recorta.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Tipo_Cero_Base_Liquidable_Cero:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Tipo_Cero_Base_Liquidable_Cero:
  # Sin base liquidable general no hay tipo medio (cociente cero, art. 74.2 LIRPF): el
  # llamador entrega 0,0000. 10.000,00 × 0,0000 = 0 → $0.00. El importe de la ayuda es
  # positivo para que el $0.00 no pueda venir de la ayuda.
  definition result.public_aid_in_general_base equals $10,000.00
  definition result.regional_general_average_tax_rate equals 0.0000
  assertion result.thalidomide_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Tipo_Cero_Ayuda_No_Redonda:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Tipo_Cero_Ayuda_No_Redonda:
  # Ayuda con céntimos y tipo cero: 2.345,67 × 0,0000 = 0 → $0.00. Ni un producto
  # aparentemente «casi cero» puede producir céntimos con tipo nulo.
  definition result.public_aid_in_general_base equals $2,345.67
  definition result.regional_general_average_tax_rate equals 0.0000
  assertion result.thalidomide_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Tipo_Unidad:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Tipo_Unidad:
  # Borde superior de la fracción en [0, 1]: 1.000,00 × 1,0000 = 1.000,000000 →
  # $1,000.00. No hay tope, ni límite de cuota, ni excepción que reduzca la deducción:
  # el importe íntegro de la ayuda es la deducción cuando el tipo es la unidad.
  definition result.public_aid_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals 1.0000
  assertion result.thalidomide_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Tipo_Minimo_Positivo:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Tipo_Minimo_Positivo:
  # Tipo positivo mínimo con cuatro decimales de fracción (0,01 %): 1.000,00 × 0,0001
  # = 0,100000 → $0.10. Fija la unidad del tipo por abajo, donde un módulo que lo
  # tratara como porcentaje entero (0,0001 → 0,01 %) o lo truncara a cero daría $0.00.
  definition result.public_aid_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals 0.0001
  assertion result.thalidomide_deduction = $0.10
```

## 8. No hay tope: dos importes que cualquier límite inventado recortaría

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Sin_Tope_Cien_Mil:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Sin_Tope_Cien_Mil:
  # 100.000,00 × 0,1771 = 17.710,000000 → $17,710.00. El artículo 612-13 no fija ningún
  # límite y el `boundary_thresholds` del ticket está vacío: un tope de 300, 600 o 4.000
  # euros dejaría la salida muy por debajo de este importe.
  definition result.public_aid_in_general_base equals $100,000.00
  definition result.regional_general_average_tax_rate equals 0.1771
  assertion result.thalidomide_deduction = $17,710.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Sin_Tope_Doscientos_Cincuenta_Mil:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Sin_Tope_Doscientos_Cincuenta_Mil:
  # 250.000,00 × 0,1485 = 37.125,000000 → $37,125.00. El apartado 2 no compara el
  # resultado con la cuota íntegra autonómica ni lo acota a ella: la deducción puede
  # superar la cuota del ejercicio, y este importe lo deja escrito.
  definition result.public_aid_in_general_base equals $250,000.00
  definition result.regional_general_average_tax_rate equals 0.1485
  assertion result.thalidomide_deduction = $37,125.00
```

## 9. Clase `negative_money`: ayuda negativa y suelo en `$0`

El contrato del llamador excluye una ayuda negativa, pero el ticket declara `negative_money` con
`edge_classes_strict: true` y ADR 003 §4.1 fija el suelo de toda deducción: la evidencia es un
importe negativo literal y la salida acotada en `$0.00`, nunca un importe negativo ni un `-$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Ayuda_Negativa_Suelo_Cero:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Ayuda_Negativa_Suelo_Cero:
  # Ayuda negativa literal: −1.234,56 × 0,1485 = −183,332160, que el suelo de
  # ADR 003 §4.1 acota en $0.00. Sin suelo, la salida sería −$183.33 y aumentaría la
  # cuota en lugar de minorarla.
  definition result.public_aid_in_general_base equals -$1,234.56
  definition result.regional_general_average_tax_rate equals 0.1485
  assertion result.thalidomide_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Ayuda_Negativa_Un_Centimo:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Ayuda_Negativa_Un_Centimo:
  # El negativo más pequeño: −0,01 × 0,1485 = −0,001485, que redondeado a `money` sería
  # −$0.00. La salida es $0.00 y no un cero negativo: el suelo se aplica antes de
  # convertir y el resultado es un importe no negativo.
  definition result.public_aid_in_general_base equals -$0.01
  definition result.regional_general_average_tax_rate equals 0.1485
  assertion result.thalidomide_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT12_Ayuda_Negativa_Tipo_Cero:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_Oracle_Catalonia_W2CT12_Ayuda_Negativa_Tipo_Cero:
  # Los dos datos fuera de su dominio a la vez: −1.234,56 × 0,0000 = 0 → $0.00. Deja el
  # suelo de §4.1 independiente del tipo: la rama de tipo cero no necesita comprobar el
  # signo de la ayuda.
  definition result.public_aid_in_general_base equals -$1,234.56
  definition result.regional_general_average_tax_rate equals 0.0000
  assertion result.thalidomide_deduction = $0.00
```

## 10. Lo que este fichero no prueba, y por qué

- **Tramos de la escala autonómica:** no hay ninguno en este *scope*. La frontera de cada tramo del
  art. 611-1 (`12.500`, `22.000`, `33.000`, `53.000`, `90.000`, `120.000`, `175.000`) y la coherencia
  de la columna «Cuota íntegra» son de `W2-CT-01`; el §2 reproduce esa aritmética solo para fijar de
  dónde sale cada tipo de este fichero.
- **Cadena de excepciones:** la `catala-metadata` congelada no declara `label` ni `exception` y el
  artículo 612-13 no hace prevalecer ningún supuesto sobre otro. El §7.3 fija la consecuencia con un
  tipo a la unidad: la deducción es la ayuda íntegra y nada la recorta.
- **Apartado 4 (rectificación de las autoliquidaciones de 2023, 2024 y 2025):** es una regla de
  regularización de ejercicios ya autoliquidados. El llamador decide si la ayuda se integra por
  rectificación; el *scope* solo calcula el importe de la deducción del ejercicio y no recibe el
  ejercicio como entrada, así que no hay nada que asertar sin inventar una entrada que la
  `catala-metadata` congelada no tiene. Queda anotado en el cierre JSON del ticket.
- **Apartado 3 (ayudas de los ejercicios 2023 y sucesivos):** un hecho del llamador (el ejercicio de
  integración), no una entrada del *scope*; la consecuencia es la misma fórmula, un tipo por
  ejercicio (ADR 005 §9).
