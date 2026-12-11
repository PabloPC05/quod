> Using Extremadura_tax_liability

# Tests (Oracle) — W2-EX-16 Cierre de la comunidad: cuota líquida autonómica (art. 77 LIRPF y art. 12.2)

Oracle ciego del ticket `W2-EX-16` (arts. 73 y 77 LIRPF y art. 12 del texto refundido de Extremadura).
Los valores esperados de este fichero están deducidos a mano del texto fijado, con la aritmética escrita
junto a cada caso, y **no** proceden de ninguna ejecución del módulo ni de su test (`AGENTS.md` §5.2). Si
un caso falla, el hallazgo es que el módulo o la spec están mal y se escala con el cierre JSON: el caso
no se ajusta.

Texto fijado: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 73, 76 y
77 LIRPF y `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`) para la escala del art. 1 y el art. 12 del Decreto
Legislativo 1/2018. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/extremadura.json`, con huella
`bf971514540dee9bdfba4cc3b1b8d4de61c7014a23934af9958d067d23fdf2b7`: un `scope` `ExtremaduraTaxLiability`
con **una sola salida**, `regional_net_tax_liability`, y las cuatro `internal` que el precepto nombra
(`regional_gross_tax`, `regional_half_of_article_68_deductions`, `regional_deductions_total` y
`regional_net_tax_liability_before_floor`).

Este cierre no lleva subscope. A diferencia de las comunidades con mínimo propio (Andalucía, Galicia,
Madrid), Extremadura no modula el art. 56.3, así que la cuota íntegra de cada base **entra ya calculada**
por `W2-EX-01` (`Extremadura_scale.ExtremaduraGrossTax`) y aquí solo se suma el art. 73, se restan las dos
letras del art. 77.1 y se aplica el suelo del art. 77.2. Los casos definen las cuatro entradas del
`scope` y no repiten el cálculo de la escala: recalcularlo aquí no probaría nada sobre el enlace y
duplicaría los casos de `W2-EX-01`.

Contrato de las entradas, con su cita, tal como las entrega el llamador:

- `-- regional_general_gross_tax`: cuota íntegra autonómica de la base liquidable general, arts. 73 y
  74.1 LIRPF con la escala del art. 1 del Decreto Legislativo 1/2018, publicada por `W2-EX-01`.
- `-- regional_savings_gross_tax`: cuota íntegra autonómica de la base del ahorro, art. 76.1.º LIRPF,
  publicada por `W2-EX-01`.
- `-- article_68_2_to_68_5_deductions`: importe total de las deducciones de los apartados 2, 3, 4 y 5 del
  art. 68 LIRPF, ya con los límites y los requisitos de situación patrimonial de sus arts. 69 y 70
  resueltos por quien llama (art. 77.1.a).
- `-- regional_deductions`: una lista con el importe de cada deducción autonómica del capítulo I del
  título I del texto refundido que el contribuyente aplica, cada una con sus límites y con las
  incompatibilidades del art. 12.1 resueltas por quien llama (art. 77.1.b).

## 1. Texto fijado

Art. 73 LIRPF, la cuota íntegra autonómica, copiado literalmente de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2630–2632:

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

Art. 77 LIRPF, la cuota líquida autonómica, copiado literalmente de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2704–2716:

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

Art. 12 del Decreto Legislativo 1/2018, copiado literalmente de
`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` líneas 693–700:

1\. La aplicación de las deducciones previstas en los artículos 8 y 11 quater anteriores no podrá simultanearse con la regulada en el artículo 11 bis de esta Ley.

2\. Una vez aplicadas las deducciones recogidas en los artículos anteriores y las establecidas por la normativa del Estado que procedan, la parte autonómica de la cuota líquida no podrá ser negativa.

Si la suma de las deducciones arrojara una cantidad superior a la parte autonómica de la cuota líquida, ésa última será igual a cero.

Nota del BOE sobre el art. 12, sin el `>` inicial porque el fichero de tests no admite líneas que empiecen
por `>` fuera de las directivas: <small>Se modifica por el art. 45.4 de la Ley 5/2022, de 25 de noviembre.
[Ref. BOE-A-2022-21019#a4-7](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-21019)</small> y
<small>Este artículo será de aplicación a los hechos imponibles que se devenguen a partir del 1 de enero de
2022, según establece la disposición final 4.2 de la citada Ley.</small> (líneas 701–703).

## 2. Las dos tablas que alimentan el art. 73

Escala autonómica del art. 1 del Decreto Legislativo 1/2018, en la redacción de la disposición final 2.1
de la Ley 2/2026, de 3 de agosto, con efectos desde el 1 de enero de 2026
(`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` líneas 139–149):

| Base liquidable Hasta – Euros | Cuota íntegra – Euros | Resto base liquidable – Euros | Tipo de gravamen – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.450,00 | 7,75 |
| 12.450,00 | 964,88 | 7.750,00 | 9,75 |
| 20.200,00 | 1.720,50 | 4.000,00 | 16,00 |
| 24.200,00 | 2.360,50 | 11.000,00 | 17,50 |
| 35.200,00 | 4.285,50 | 24.800,00 | 21,00 |
| 60.000,00 | 9.493,50 | 20.200,00 | 23,50 |
| 80.200,00 | 14.240,50 | 19.000,00 | 24,00 |
| 99.200,00 | 18.800,50 | 21.000,00 | 24,50 |
| 120.200,00 | 23.945,50 | en adelante | 25,00 |

Escala del ahorro del art. 76.1.º LIRPF (`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas
2674–2680):

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

Coherencia de la columna «Cuota íntegra» de la tabla del art. 1, que es la prueba aritmética de que el
límite de cada tramo pertenece al tramo inferior (ADR 003 §1.2): 12.450,00 × 7,75 % = 964,875;
964,875 + 7.750,00 × 9,75 % = 964,875 + 755,625 = 1.720,50; + 4.000,00 × 16,00 % = 640,00 → 2.360,50;
+ 11.000,00 × 17,50 % = 1.925,00 → 4.285,50; + 24.800,00 × 21,00 % = 5.208,00 → 9.493,50;
+ 20.200,00 × 23,50 % = 4.747,00 → 14.240,50; + 19.000,00 × 24,00 % = 4.560,00 → 18.800,50;
+ 21.000,00 × 24,50 % = 5.145,00 → 23.945,50.

**Hallazgo de la columna.** La acumulación exacta de la columna solo tiene fracción de céntimo en los dos
primeros tramos (964,875 y 755,625) y su suma, 1.720,50, es un céntimo entero; a partir de ahí todos los
productos son exactos. Si la escala se construyera redondeando **cada producto** en lugar de leer la
columna (ADR 003 §1.2.2: la «cuota íntegra» del BOE cierra la comprobación), el primer tramo daría
964,88 y el segundo 964,88 + 755,63 = **1.720,51** frente a los 1.720,50 de la tabla, y desde ahí todos
los límites saldrían un céntimo por encima (2.360,51; 4.285,51; 9.493,51; 14.240,51; 18.800,51;
23.945,51). Este cierre no puede discriminar las dos lecturas porque recibe la cuota ya calculada, y por
eso los casos B2 y B3 fijan el valor de la tabla, que es el que manda; la lectura de la escala se cierra
en los casos de `W2-EX-01`.

Coherencia de la escala del ahorro con su columna: 6.000,00 × 9,5 % = 570,00 y 570 + 44.000,00 × 10,5 % =
570,00 + 4.620,00 = 5.190,00. Los dos tramos usados en este fichero (base del ahorro 6.000,00 → 570,00 y
20.000,00 → 570,00 + 14.000,00 × 10,5 % = 570,00 + 1.470,00 = 2.040,00) son exactos al céntimo.

## 3. Convenciones que fijan los valores esperados

1. **Art. 73: la cuota íntegra es la suma de las dos cuotas y aquí no se recalcula ninguna.** El precepto
   dice «la suma de las cuantías resultantes de aplicar los tipos de gravamen … a la base liquidable
   general y del ahorro»; las dos cuantías llegan como entradas y la suma es exacta, sin redondeo nuevo
   (§3 de ADR 003: la suma de dos `money` no redondea). Los casos del §4 la fijan con los valores de la
   columna «Cuota íntegra» en los límites de la tabla.
2. **El art. 73 no acota en `$0`.** Una cuota íntegra negativa solo puede venir de un llamador fuera de
   dominio (ADR 003 §4.1: «fuera de esos casos el signo se conserva y se ve») y el recorte que la ley
   manda es el del resultado final, art. 77.2 LIRPF y art. 12.2 del texto refundido (§7). El caso A4 fija
   que la cuota líquida no puede ser negativa en ningún caso, sea cual sea el recorte que se aplique antes.
3. **El 50 % del art. 77.1.a) se lleva en `money`.** La spec congelada declara `internal
   regional_half_of_article_68_deductions content money`, igual que `State_deductions.StateNetTaxLiability`
   del art. 67.1.b) (W1-16) y que `GaliciaTaxLiability` (W2-GA-15), así que la mitad se redondea una sola
   vez al céntimo alejándose de cero y el medio céntimo sube: `$0.01 × 50 % = 0,005 → $0.01` y
   `$1,929.75 × 50 % = 964,875 → $964.88` (ADR 004 §9).
4. **El 50 % no se duplica con el estatal.** El art. 67.1.b) resta el otro 50 % del mismo importe total a
   la cuota íntegra estatal; aquí solo se resta la mitad. Con `$1,000.00` de deducciones del art. 68 la
   cuota baja `$500.00` y no `$1,000.00` (caso C1, que lo discrimina).
5. **Datos fuera de dominio: acotado en `$0`** (ADR 003 §4.1, regla de las deducciones de la Oleada 2:
   «toda deducción en cuota (estatal o autonómica) es una minoración y su importe nunca es negativo»). El
   acotado se aplica **a cada sumando** de `regional_deductions`, que son deducciones una a una, y al 50 %
   de `article_68_2_to_68_5_deductions`. Los casos C4, D4 y D5 lo fijan, y D5 distingue el acotado por
   sumando del acotado del total.
6. **Suelo del art. 77.2 LIRPF y art. 12.2 del texto refundido.** «no podrá ser negativo» y «si la suma de
   las deducciones arrojara una cantidad superior a la parte autonómica de la cuota líquida, ésa última
   será igual a cero» recaen sobre el resultado de las dos restas del apartado 1 —el `internal
   regional_net_tax_liability_before_floor` de la spec—, no sobre cada una por separado (§7, casos E1 a
   E4). Es el único umbral en dinero de este `scope`, y por eso es el que se prueba en sus tres puntos
   `u − 0,01`, `u` y `u + 0,01`.
7. **No hay `label` ni `exception` en este `scope`.** El art. 77.2 y el art. 12.2 no son una excepción
   frente a un supuesto alternativo del art. 77.1: son un límite cuantitativo sobre su resultado, y la
   spec los resuelve nombrando el interno que se acota. El único encadenamiento de excepciones que el
   texto de este ticket contiene, el de las incompatibilidades del art. 12.1 (arts. 8 y 11 quater frente al
   art. 11 bis), no llega a este `scope`: lo resuelve el llamador entregando `$0` en las deducciones que no
   aplican, como fija la spec congelada. Un caso que definiera dos deducciones incompatibles a la vez no
   probaría nada, porque la lista se suma sin mirar dentro.
8. **Sin divisores y sin fechas.** Este `scope` no divide por ningún campo ni fechas, así que no hay
   `zero_divisor` ni `boundary_dates` que probar: las clases de entrada declaradas en el backlog son
   `negative_money` y `empty_and_singleton_list`, y las dos tienen su evidencia literal abajo.

## 4. Art. 73 — la suma de las dos cuotas

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Gross_Tax_General_Only:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Gross_Tax_General_Only:
  # A1. Sin base del ahorro, la cuota íntegra es la de la base general: la columna
  # del art. 1 en el primer límite, 12.450,00 x 7,75 % = 964,875 -> $964.88.
  # 964,88 + 0,00 = $964.88.
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $964.88

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Gross_Tax_Both_Bases:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Gross_Tax_Both_Bases:
  # A2. Las dos bases con cuota: general en el límite de 35.200,00 (4.285,50) y
  # ahorro de 20.000,00 (art. 76.1.º: 6.000,00 x 9,5 % = 570,00 más
  # 14.000,00 x 10,5 % = 1.470,00, total 2.040,00). Art. 73: la suma de las dos
  # cuantías, sin redondeo nuevo: 4.285,50 + 2.040,00 = $6,325.50.
  definition result.regional_general_gross_tax equals $4,285.50
  definition result.regional_savings_gross_tax equals $2,040.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $6,325.50

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Gross_Tax_Zero_Both_Bases:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Gross_Tax_Zero_Both_Bases:
  # A3. Frontera inferior del importe: sin base liquidable no hay cuota. La escala
  # arranca en 0,00 con cuota 0,00 y la suma del art. 73 es 0,00 + 0,00 = $0.00,
  # sin deducciones que restar.
  definition result.regional_general_gross_tax equals $0.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Negative_Gross_Tax_Floored:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Negative_Gross_Tax_Floored:
  # A4. Cuota íntegra fuera de dominio (negativa, -100,00): el art. 73 no la acota
  # (ADR 003 §4.1 conserva el signo de lo que no es deducción), pero la cuota
  # líquida no puede ser negativa por el art. 77.2 LIRPF y el art. 12.2 del texto
  # refundido, así que la salida es $0.00 tanto si el llamador acota la entrada
  # como si el recorte lo hace el suelo final.
  definition result.regional_general_gross_tax equals -$100.00
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00
```

## 5. Art. 73 en los límites de la escala del art. 1

La cuota íntegra entra ya calculada, así que estos casos fijan el valor de la columna «Cuota íntegra» en
los límites que importan y comprueban que el cierre la traslada sin re-redondear. El límite pertenece al
tramo inferior (ADR 003 §1.2.2), de modo que en `u` la cuota es exactamente la de la tabla; en `u + 0,01`
la cuota no se mueve, porque `0,01 × 7,75 % = 0,000775 → $0.00` (y lo mismo con el 16 % y con el 25 %:
`0,01 × 25 % = 0,0025 → $0.00`), así que el mismo valor esperado vale para los dos puntos del umbral.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Scale_Limit_12450:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Scale_Limit_12450:
  # B1. Primer límite, 12.450,00: 12.450,00 x 7,75 % = 964,875 -> $964.88 (columna
  # del BOE). Es el único tramo con fracción de céntimo propia, y el medio céntimo
  # sube. En 12.450,01 la cuota sigue en 964,88 (0,01 x 9,75 % = 0,000975 -> $0.00).
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $964.88

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Scale_Limit_20200:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Scale_Limit_20200:
  # B2. Segundo límite, 20.200,00: 964,875 + 7.750,00 x 9,75 % = 964,875 + 755,625
  # = 1.720,50 exacto, que es la columna del BOE. Redondear cada producto daría
  # 964,88 + 755,63 = $1,720.51: el caso fija la lectura de la tabla (ADR 003
  # §1.2.2), que es la que este cierre recibe ya calculada.
  definition result.regional_general_gross_tax equals $1,720.50
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,720.50

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Scale_Last_Limit_120200:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Scale_Last_Limit_120200:
  # B3. Último límite, 120.200,00: 18.800,50 + 21.000,00 x 24,50 % = 18.800,50 +
  # 5.145,00 = $23,945.50 (columna del BOE). Por encima, el resto tributa al 25 %,
  # que no cambia el techo de este caso.
  definition result.regional_general_gross_tax equals $23,945.50
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $23,945.50

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Savings_Limit_6000:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Savings_Limit_6000:
  # B4. Primer límite de la escala del ahorro, 6.000,00: 6.000,00 x 9,5 % = 570,00
  # exacto. Con la base general en el límite de 35.200,00 (4.285,50):
  # 4.285,50 + 570,00 = $4,855.50.
  definition result.regional_general_gross_tax equals $4,285.50
  definition result.regional_savings_gross_tax equals $570.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $4,855.50
```

## 6. Art. 77.1.a) — el 50 % de las deducciones del art. 68.2 a 68.5

Los casos de esta sección aíslan el 50 % sobre la cuota íntegra del primer límite, `$964.88` (B1), sin
base del ahorro y sin deducciones autonómicas.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Half_Of_Article_68_Deductions:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Half_Of_Article_68_Deductions:
  # C1. «El 50 por ciento del importe total»: 1.000,00 x 50 % = 500,00.
  #   964,88 - 500,00 = $464.88. Restar el 100 % (duplicar el 50 % del art. 67.1.b
  # estatal) daría -35,12 -> $0.00; no restar nada daría $964.88: el caso
  # discrimina las tres lecturas.
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $464.88

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Half_Cent_Of_One_Cent:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Half_Cent_Of_One_Cent:
  # C2. Medio céntimo obligatorio: 0,01 x 50 % = 0,005. El 50 % se lleva en
  # `money` (spec congelada: internal regional_half_of_article_68_deductions
  # content money) y `money` redondea alejándose de cero, de modo que 0,005 -> 0,01.
  #   964,88 - 0,01 = $964.87. Arrastrar el medio céntimo en `decimal` (la lectura
  # de MadridRegionalSettlement, W2-M-18) daría 964,875 -> $964.88.
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $964.87

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Half_Cent_Of_Three_Cents:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Half_Cent_Of_Three_Cents:
  # C3. Otro medio céntimo, con el empate al alza: 0,03 x 50 % = 0,015 -> 0,02.
  #   964,88 - 0,02 = $964.86. Truncar el 50 % a 0,01 daría $964.87.
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $964.86

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Half_Cent_Of_Odd_High_Amount:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Half_Cent_Of_Odd_High_Amount:
  # C4. Medio céntimo que anula la cuota solo si sube: 1.929,75 x 50 % = 964,875
  # -> 964,88, y 964,88 - 964,88 = $0.00. Truncar la mitad a 964,87 dejaría
  # $0.01 de cuota líquida: el caso fija el redondeo alejándose de cero sobre un
  # importe del art. 68 de un número impar de céntimos.
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,929.75
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Half_Reaches_Zero_Exactly:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Half_Reaches_Zero_Exactly:
  # C5. El 50 % que anula la cuota con céntimo exacto: 1.929,76 x 50 % = 964,88 y
  #   964,88 - 964,88 = $0.00. La cuota antes del suelo es exactamente cero, así
  # que manda la regla general del art. 77.1 y no el suelo del art. 77.2.
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,929.76
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Negative_Article_68_Clamped:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Negative_Article_68_Clamped:
  # C6. Importe del art. 68 fuera de dominio: -1.000,00. El 50 % sería -500,00 y
  # la deducción en cuota no puede ser negativa (ADR 003 §4.1, regla de las
  # deducciones de la Oleada 2), así que se acota a 0,00 y la cuota no sube:
  # queda en $964.88. Sin el acotado subiría a 1.464,88.
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $964.88
```

## 7. Art. 77.1.b) — las deducciones autonómicas como lista

El art. 77.1.b) resta «el importe de las deducciones establecidas por la Comunidad Autónoma». La lista
llega con cada deducción ya cuantificada y con las incompatibilidades del art. 12.1 resueltas por el
llamador, así que aquí solo se suma y se resta. Se usan tres importes reales del texto refundido:
`$500.00` (art. 3 bis.1.a, primer hijo), `$300.00` (art. 3.1, parto o adopción múltiple: 300 euros por hijo)
y `$1,200.00` (art. 3 bis.1.c, tercer hijo y siguientes).

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Empty_Deductions_List:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Empty_Deductions_List:
  # D1. Lista vacía: el contribuyente no aplica ninguna deducción autonómica. La
  # suma es 0,00 y la cuota líquida queda en la íntegra, $964.88. Extremo
  # inferior del recorrido de la lista (clase empty_and_singleton_list).
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $964.88

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Singleton_Deductions_List:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Singleton_Deductions_List:
  # D2. Lista de un solo elemento: la deducción por el primer hijo del art.
  # 3 bis.1.a (500,00). 964,88 - 500,00 = $464.88. Extremo del recorrido de un
  # solo elemento (clase empty_and_singleton_list).
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$500.00]
  assertion result.regional_net_tax_liability = $464.88

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Several_Deductions:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Several_Deductions:
  # D3. Tres deducciones autonómicas sobre la cuota del límite de 60.000,00
  # (9.493,50): 500,00 del art. 3 bis.1.a + 300,00 del art. 3.1 + 1.200,00 del
  # art. 3 bis.1.c = 2.000,00. 9.493,50 - 2.000,00 = $7,493.50. La suma de la
  # lista es exacta y el orden de los sumandos no altera el resultado.
  definition result.regional_general_gross_tax equals $9,493.50
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$500.00; $300.00; $1,200.00]
  assertion result.regional_net_tax_liability = $7,493.50

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Negative_Deduction_Clamped:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Negative_Deduction_Clamped:
  # D4. Deducción autonómica fuera de dominio: -500,00. El importe se acota a 0,00
  # (ADR 003 §4.1) y la cuota queda en $964.88; sin el acotado la resta de -500,00
  # la subiría a 1.464,88.
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$500.00]
  assertion result.regional_net_tax_liability = $964.88

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Mixed_Deductions_Clamped_Per_Item:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Mixed_Deductions_Clamped_Per_Item:
  # D5. Lista mixta, con el acotado por sumando y no por el total: -500,00 aporta
  # 0,00 y 300,00 aporta 300,00, así que se restan 300,00 y la cuota es
  # 964,88 - 300,00 = $664.88. Acotar la suma en lugar de cada sumando daría
  # 300,00 - 500,00 = -200,00 -> 0,00 y la cuota quedaría en $964.88: el caso fija
  # la lectura por sumando, que es la que corresponde a «el importe de las
  # deducciones» una a una.
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$500.00; $300.00]
  assertion result.regional_net_tax_liability = $664.88
```

## 8. Art. 77.2 LIRPF y art. 12.2 — la cuota líquida no puede ser negativa

La frontera del único umbral en dinero de este `scope` se prueba en los tres puntos: `u − 0,01` (cuota
antes del suelo `-0,01`), `u` (`0,00`) y `u + 0,01` (`0,01`). La cuota antes del suelo es `$964.88` menos
las deducciones, así que los tres puntos se alcanzan con una lista de un solo elemento de `$964.89`,
`$964.88` y `$964.87`.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Floor_Minus_One_Cent:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Floor_Minus_One_Cent:
  # E1. Punto u - 0,01: 964,88 - 964,89 = -0,01, que el art. 77.2 LIRPF y el art.
  # 12.2 del texto refundido recortan a $0.00 («si la suma de las deducciones
  # arrojara una cantidad superior a la parte autonómica de la cuota líquida, ésa
  # última será igual a cero»).
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$964.89]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Floor_Exactly_Zero:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Floor_Exactly_Zero:
  # E2. Punto u: 964,88 - 964,88 = 0,00. «no podrá ser negativo» no se activa
  # porque no hay resultado negativo que corregir; el valor es el mismo por las dos
  # ramas, que es lo que comprueba el caso.
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$964.88]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Floor_Plus_One_Cent:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Floor_Plus_One_Cent:
  # E3. Punto u + 0,01: 964,88 - 964,87 = 0,01, que el suelo no toca. Es la prueba
  # de que el art. 77.2 no recorta a cero una cuota positiva.
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$964.87]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Floor_Far_Below_Zero:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Floor_Far_Below_Zero:
  # E4. Las dos letras del art. 77.1 juntas exceden la cuota con holgura:
  #   964,88 - 500,00 (50 % de 1.000,00) - 5.000,00 = -4.535,12 -> $0.00. El suelo
  #   se aplica al resultado de las dos restas del apartado 1, no a cada una.
  definition result.regional_general_gross_tax equals $964.88
  definition result.regional_savings_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$5,000.00]
  assertion result.regional_net_tax_liability = $0.00
```

## 9. Caso integrado

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX16_Integrated_Settlement:
  output result scope Extremadura_tax_liability.ExtremaduraTaxLiability

scope Test_Oracle_Extremadura_W2EX16_Integrated_Settlement:
  # F1. Liquidación completa con las cuatro entradas: base general en el límite de
  # 35.200,00 (cuota 4.285,50), base del ahorro de 20.000,00 (570,00 + 14.000,00 x
  # 10,5 % = 2.040,00), 1.000,00 de deducciones de los apartados 2 a 5 del art. 68
  # y dos deducciones autonómicas (500,00 del art. 3 bis.1.a y 300,00 del art. 3.1).
  #   art. 73: 4.285,50 + 2.040,00 = 6.325,50
  #   art. 77.1.a): 1.000,00 x 50 % = 500,00
  #   art. 77.1.b): 500,00 + 300,00 = 800,00
  #   art. 77.1: 6.325,50 - 500,00 - 800,00 = 5.025,50, que no es negativo (77.2).
  definition result.regional_general_gross_tax equals $4,285.50
  definition result.regional_savings_gross_tax equals $2,040.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$500.00; $300.00]
  assertion result.regional_net_tax_liability = $5,025.50
```

## 10. Índice de casos

| Caso | Precepto | Qué fija |
| :--- | :--- | :--- |
| A1 | 73 | Suma con la cuota de la base general sola: 964,88 + 0,00 |
| A2 | 73 | Suma de las dos cuotas: 4.285,50 + 2.040,00 = 6.325,50 |
| A3 | 73 | Frontera `$0`: sin base no hay cuota |
| A4 | 73 / 77.2 | Cuota íntegra negativa fuera de dominio: el suelo la deja en `$0.00` |
| B1 | 73 / art. 1 | Límite 12.450,00 = 964,88 (columna del BOE) |
| B2 | 73 / art. 1 | Límite 20.200,00 = 1.720,50 (acumulación exacta, no 1.720,51) |
| B3 | 73 / art. 1 | Último límite 120.200,00 = 23.945,50 |
| B4 | 73 / 76 | Límite del ahorro 6.000,00 = 570,00 |
| C1 | 77.1.a) | El 50 % no es el 100 %: 1.000,00 → 500,00 |
| C2 | 77.1.a) | Medio céntimo: 0,01 → 0,005 → 0,01 |
| C3 | 77.1.a) | Medio céntimo al alza: 0,03 → 0,015 → 0,02 |
| C4 | 77.1.a) | Medio céntimo sobre un importe impar: 964,875 → 964,88 |
| C5 | 77.1.a) | El 50 % anula la cuota exactamente: 1.929,76 |
| C6 | 77.1.a) | Importe del art. 68 negativo acotado: la cuota no sube |
| D1 | 77.1.b) | Lista vacía |
| D2 | 77.1.b) | Lista de un elemento (500,00) |
| D3 | 77.1.b) | Tres deducciones (2.000,00) |
| D4 | 77.1.b) | Deducción negativa acotada |
| D5 | 77.1.b) | Acotado por sumando en una lista mixta |
| E1 | 77.2 / 12.2 | Cuota antes del suelo −0,01 → 0,00 |
| E2 | 77.2 / 12.2 | Cuota antes del suelo 0,00 → 0,00 |
| E3 | 77.2 / 12.2 | Cuota antes del suelo 0,01 → 0,01 |
| E4 | 77.2 / 12.2 | Las dos deducciones exceden la cuota con holgura |
| F1 | 73, 77 y 12.2 | Liquidación integrada: 6.325,50 − 500,00 − 800,00 |
