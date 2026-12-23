> Using LaRioja_patronage_and_heritage_deductions

# Tests (Oracle) — W2-LR-11 Deducciones por mecenazgo y por el patrimonio histórico, con su límite conjunto y el del 30 % (art. 32.14, 32.15 y 32.16)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada no reproducen el BOE, y se escala con el cierre
JSON del ticket.

Texto fijado: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (`BOE-A-2017-13750`, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`), **artículo 32.14** (líneas 675-730), **artículo 32.15**
(líneas 731-736) y **artículo 32.16** (líneas 737-742). La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/la_rioja.json`, con huella
`43958b51ac61c02680493ef9c7cedb425bbbba1159acdc3db55c3a8415fe86e7`.

## 0. Texto fijado (cita literal de `sources/`)

**Artículo 32.14 y 32.15 — mecenazgo y patrimonio histórico** (`:675-736`):

```text
14\. Deducción por donaciones irrevocables, puras y simples en materia de mecenazgo.

a) Los contribuyentes podrán aplicar una deducción del 15 % de las cantidades donadas durante el ejercicio para la promoción y estímulo de las actividades previstas en el artículo 1 de la Ley 3/2021, de 28 de abril, de Mecenazgo de la Comunidad Autónoma de La Rioja, y recogidas en la Estrategia Regional de Mecenazgo.

b) Los contribuyentes podrán aplicar una deducción del 15 % de las cantidades donadas durante el ejercicio para la investigación, conservación, restauración, rehabilitación, consolidación, difusión, exposición y adquisición de bienes ubicados en el territorio de la Comunidad Autónoma de La Rioja cuya titularidad sea de la Administración pública de la Comunidad Autónoma de La Rioja, y/o que hayan sido declarados expresa e individualizadamente bienes de interés cultural e inscritos como tales en el Inventario de Patrimonio Histórico de La Rioja.

c) Las deducciones previstas en las letras a) y b) de este apartado 14 tendrán un límite conjunto de 500 euros anuales.

A los efectos de aplicar la deducción prevista en dichas letras a) y b), se equiparan a las donaciones dinerarias las donaciones o aportaciones de medios materiales. El valor de las donaciones o aportaciones de medios materiales se calculará de conformidad con los criterios de valoración contenidos en el artículo 18 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo.

d) Los contribuyentes podrán aplicar una deducción del 20 % de las cantidades donadas durante el ejercicio a empresas culturales con fondos propios inferiores a 300.000 euros con domicilio fiscal en el territorio de la Comunidad Autónoma de La Rioja, para ser empleados en el desarrollo de las siguientes actividades:

1.º La cinematografía, las artes audiovisuales y las artes multimedia.

2.º Las artes escénicas, la música, la danza, el teatro y el circo.

3.º Las artes plásticas o bellas artes, la fotografía y el diseño.

4.º El libro, la lectura y las ediciones literarias, fonográficas y cinematográficas, en cualquier soporte o formato, incluyendo el libro y la lectura.

5.º Las relacionadas con la investigación, documentación, conservación, restauración, recuperación, difusión y promoción del patrimonio cultural material e inmaterial de La Rioja.

6.º El folclore y las tradiciones populares de La Rioja, especialmente la música popular y las danzas tradicionales.

7.º Las artes aplicadas como la joyería y cerámica artesanal.

El límite de la deducción aplicable por contribuyente será de 500 euros anuales.

e) Los autores y creadores de bienes culturales y sus herederos podrán deducirse el 20 % del importe a que ascienda la valoración de los bienes culturales de calidad garantizada que sean donados, o sobre los que se constituya un derecho real de usufructo o depósito temporal sin contraprestación en favor de las instituciones culturales de la Comunidad Autónoma de La Rioja.

El límite de la deducción aplicable por contribuyente será de 500 euros anuales.

Corresponde a la consejería competente en materia de Cultura aceptar las citadas donaciones, usufructos y depósitos, según lo dispuesto en el artículo 50.2 de la Ley 11/2005, de 19 de octubre, de Patrimonio de la Comunidad Autónoma de La Rioja. Dicha valoración se llevará a cabo de conformidad con las reglas contenidas en el artículo 18 de la Ley 49/2002, de 23 de diciembre.

f) Las deducciones establecidas en las letras a) y b) anteriores serán incompatibles con las deducciones reguladas en las letras d) y e).

g) La suma de las deducciones de este apartado 14 no podrá exceder, en ningún caso, el límite del 30 % de la cuota íntegra autonómica del sujeto pasivo.

15\. Deducción de las cantidades destinadas a investigación, conservación, restauración, rehabilitación o consolidación de bienes que formen parte del patrimonio histórico de La Rioja.

Los contribuyentes podrán aplicar una deducción del 15 % de las cantidades destinadas a investigación, conservación, restauración, rehabilitación o consolidación de bienes que sean de su titularidad en propiedad o en usufructo, que formen parte del patrimonio histórico de La Rioja y que estén inscritos en el Registro General del Patrimonio Cultural, Histórico y Artístico de La Rioja. No podrá aplicarse esta deducción a las cantidades destinadas a inversiones empresariales.

El límite de la deducción aplicable por contribuyente será de 500 euros anuales.
```

**Artículo 32.16 — límite e incompatibilidad** (`:737-742`):

```text
16\. Límite a las deducciones de los apartados 14 y 15 anteriores e incompatibilidad.

La cuota líquida autonómica no podrá arrojar un resultado negativo como consecuencia del resultado de las operaciones derivadas de la aplicación de las deducciones recogidas en los apartados 14 y 15 de este artículo.

Las deducciones establecidas en este artículo resultarán incompatibles con el crédito fiscal a que se refiere la Ley de Mecenazgo de la Comunidad Autónoma de La Rioja, en tanto el referido crédito fiscal permanezca vigente.
```

Las letras h) del apartado 14 (obligación de suministro de información de las entidades
beneficiarias) y el segundo párrafo del art. 32.16 (crédito fiscal de la Ley de Mecenazgo) no son
magnitudes de este contrato: no hay `input` que los reciba ni salida que los publique, así que no se
prueban aquí y se anotan como duda (D-4).

## 1. Reglas de traducción aplicadas (ADR 003, ADR 004)

| Fórmula del BOE | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «una deducción del 15 % de las cantidades donadas» (art. 32.14.a y b) y «del 15 % de las cantidades destinadas a …» (art. 32.15) | `0.15 × base`, un solo producto, redondeado al céntimo una vez | ADR 003 §3.c.1 y §3.d.1 |
| «una deducción del 20 % de las cantidades donadas» (art. 32.14.d) y «el 20 % del importe a que ascienda la valoración» (art. 32.14.e) | `0.20 × base`, un solo producto | ADR 003 §3.c.1 |
| «tendrán un límite conjunto de 500 euros anuales» (art. 32.14.c) | la suma de las dos deducciones del 15 % se acota en `$500.00`; si excede, el exceso lo absorbe la segunda, en el orden de las letras | literal + nota de redondeo de la spec congelada |
| «El límite de la deducción aplicable por contribuyente será de 500 euros anuales» (art. 32.14.d, 32.14.e y 32.15) | `Money.min of $500.00, (importe)` | ADR 003 §3.b |
| «no podrá exceder, en ningún caso, el límite del 30 % de la cuota íntegra autonómica» (art. 32.14.g) | `0.30 × cuota íntegra autonómica`, comparado en `decimal` y publicado en `money` | ADR 003 §3.a y §3.d.1 |
| «La cuota líquida autonómica no podrá arrojar un resultado negativo» (art. 32.16) | tope efectivo = `max($0, cuota íntegra − 50 % del art. 68.2 a 68.5 − demás deducciones autonómicas)`; la deducción aplicada nunca supera ese resto | literal |
| «La suma de las deducciones de este apartado 14» (art. 32.14.g) | solo se suman deducciones: un importe negativo de la lista no es una deducción y no reduce a las demás; el total se acota en `$0` (duda D-6) | literal + ADR 003 §4.1 |
| «El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68» (art. 77.1.a) LIRPF) | la mitad se lleva en `decimal` (la spec la declara `decimal`) y el medio céntimo entra en el único redondeo del total | ADR 004 §9 |

Dos precisiones de la spec congelada que **no** llegan al *scope* (ADR 003 §4.4: son precondiciones
del llamador, ya documentadas en el cierre JSON):

- **Art. 32.14.a) y b)**: qué actividades entran en la Estrategia Regional de Mecenazgo, si el bien
  está en La Rioja, quién es su titular y si está declarado bien de interés cultural. El llamador
  entrega en `promotion_donations` y `heritage_donations` el importe que ya da derecho.
- **Art. 32.14.d) y e)**: «fondos propios inferiores a 300.000 euros», «domicilio fiscal en La Rioja»
  y «bienes culturales de calidad garantizada» son condiciones del **receptor** o del bien, no del
  contribuyente: no hay `input` que las reciba y se prueban de forma indirecta en §3.2 (los tres
  casos `Own_Funds_*`, que fijan que el *scope* es ajeno a esa cifra y que su resultado no cambia).
- **Art. 32.15**: qué cantidades son «inversiones empresariales» (art. 32.15, segundo inciso) y la
  inscripción en el Registro General del Patrimonio Cultural, Histórico y Artístico de La Rioja. El
  llamador entrega en `conservation_amounts` solo las cantidades que no son inversión empresarial.

### 1.1 La cadena de excepciones

Estos tres artículos **no contienen ningún `label`**: ni el art. 32.14 ni el 32.15 ni el 32.16
declaran dos supuestos que puedan concurrir sobre la misma magnitud. Los repartos que sí existen son
de otra naturaleza y el contrato los deja fuera del *scope*:

- el art. 32.14.c) es un **tope conjunto**, no una excepción que compita con el importe;
- el art. 32.14.f) es una **incompatibilidad** entre las deducciones de a)/b) y las de d)/e): cada
  *scope* calcula la suya y la elección la hace el contribuyente, que entrega `$0` en la que no
  aplica (ADR 004 §2). Por eso no se prueba con `exception` ni con ninguna condición negativa
  artificial (`AGENTS.md` §1.2), y la imposibilidad de verificarla dentro del módulo queda como duda
  D-3;
- el art. 32.16 no es una excepción sino un **suelo** de la cuota líquida, que se prueba como tope de
  la deducción en §3.5.

### 1.2 La escala autonómica y la columna «cuota íntegra»

Ninguno de los tres artículos trae escala de gravamen ni cuadro de cuota íntegra: el art. 32.14.g)
toma la cuota íntegra autonómica ya calculada (`regional_gross_tax`, de `W2-LR-01`) y los artículos
14 y 15 de este bloque son deducciones que se restan de ella. No hay, por tanto, tramos de escala ni
columna «cuota íntegra» del BOE que contrastar en este ticket; los únicos «tramos» que se prueban
son las fronteras de importe de §4.

## 2. Las cuentas a mano

### 2.1 Los cuatro *scopes* de deducción

```
                                                                ⎧ si la suma de las dos del 15 %
                    ⎧ min(0.15 · base, $500.00)                 ⎪ no excede de $500.00
  deducción =       ⎨                                            ⎨
                    ⎩ max($0, …)                                ⎪ recortadas en el orden a) → b)
                                                                ⎩ hasta $500.00 en total
```

- **Art. 32.14.a) y b)** (`LaRiojaPatronageDonationsDeduction`): dos deducciones del 15 %, una por
  cada base, sujetas al límite **conjunto** de $500.00 del art. 32.14.c).
- **Art. 32.14.d)** (`LaRiojaCulturalCompaniesDonationsDeduction`): 20 % con tope de $500.00.
- **Art. 32.14.e)** (`LaRiojaAuthorsCulturalGoodsDonationDeduction`): 20 % con tope de $500.00.
- **Art. 32.15** (`LaRiojaHeritageConservationDeduction`): 15 % con tope de $500.00.

El punto en que cada tope empieza a recortar se alcanza en estas bases:

| *Scope* | Tipo | Tope | Base en que el tope empieza a recortar |
| :--- | ---: | ---: | ---: |
| a) y b) conjuntas | 15 % | 500,00 (conjunto) | suma de las dos deducciones = 500,00 (§2.2) |
| art. 32.14.d | 20 % | 500,00 | 500,00 ÷ 0,20 = **2.500,00** |
| art. 32.14.e | 20 % | 500,00 | 500,00 ÷ 0,20 = **2.500,00** |
| art. 32.15 | 15 % | 500,00 | 500,00 ÷ 0,15 = 3.333,33… (no es un céntimo exacto) |

### 2.2 Frontera del límite conjunto de 500,00 (art. 32.14.c)

El 15 % de una donación con céntimos exactos no siempre da un número exacto de céntimos
(0,15 × 1.333,33 = 199,9995), así que la frontera del **límite conjunto** se construye con dos
donaciones cuya suma de deducciones sí es exacta:

| Caso | `promotion_donations` | a) = 15 % | `heritage_donations` | b) = 15 % | Suma | Resultado |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `Joint_Below_499_99` | 2.000,00 | 300,00 | 1.333,27 | 199,9905 → 199,99 | 499,99 | 300,00 / 199,99 |
| `Joint_At_500_00` | 2.000,00 | 300,00 | 1.333,33 | 199,9995 → 200,00 | 500,00 | 300,00 / 200,00 |
| `Joint_Above_500_01` | 2.000,00 | 300,00 | 1.333,40 | 200,01 | 500,01 | 300,00 / 200,00 |

En el tercer caso el exceso de un céntimo lo absorbe la letra b), que es la última en el orden del
texto: la nota de redondeo de la spec congelada dice que «si la suma excede, se reducen en el orden
en que las aplica el llamador y el total queda en 500 euros», de modo que a) conserva 300,00 y b)
baja a 200,00. La duda D-1 registra que el BOE no fija ese reparto.

### 2.3 Frontera del tope de 500,00 en cada deducción suelta

| *Scope* | Base | Cálculo | Resultado |
| :--- | ---: | :--- | ---: |
| art. 32.14.d y 32.14.e | 2.499,95 | 0,20 × 2.499,95 = 499,990 → 499,99 (< 500) | 499,99 |
| art. 32.14.d y 32.14.e | 2.500,00 | 0,20 × 2.500,00 = 500,00 (= tope) | 500,00 |
| art. 32.14.d y 32.14.e | 2.500,05 | 0,20 × 2.500,05 = 500,01 → recortado | 500,00 |
| art. 32.15 | 3.333,27 | 0,15 × 3.333,27 = 499,9905 → 499,99 | 499,99 |
| art. 32.15 | 3.333,33 | 0,15 × 3.333,33 = 499,9995 → 500,00 (= tope) | 500,00 |
| art. 32.15 | 3.333,34 | 0,15 × 3.333,34 = 500,001 → recortado | 500,00 |

El «u» del art. 32.15 no es un céntimo exacto de base: en 3.333,33 la deducción sin tope ya vale
499,9995, que redondeada una sola vez es 500,00, y en 3.333,34 el recorte del tope deja el mismo
importe. Los dos casos se escriben porque una implementación que redondease antes de aplicar el tope
se separaría en el primero y una que no aplicase tope se separaría en el segundo.

### 2.4 Los dos topes del `LaRiojaPatronageDeductionsLimit` (art. 32.14.g y 32.16)

Con `T` = cuota íntegra autonómica, `H` = mitad del art. 68.2 a 68.5, `O` = resto de deducciones
autonómicas ya resueltas y `L` = lista de deducciones de los apartados 14 y 15:

```
  treinta   = max($0, 0.30 · T)
  disponible = max($0, T − H − Σ O)          (art. 32.16: la cuota líquida no puede ser negativa)
  total      = min( Σ max($0, Lᵢ) , treinta , disponible )            acotado en $0
  limite     = el tope que liga, es decir treinta acotado por disponible cuando este es menor
```

## 3. Casos

### 3.1 Art. 32.14.a) y b) — dos deducciones del 15 % con límite conjunto de 500,00

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Prom_Both_Zero:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Prom_Both_Zero:
  # Frontera inferior: sin donaciones no hay deducción (0,15 × 0,00 = 0,00).
  definition result.promotion_donations equals $0.00
  definition result.heritage_donations equals $0.00
  assertion result.promotion_donations_deduction = $0.00
  assertion result.heritage_patronage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Prom_One_Cent_Each:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Prom_One_Cent_Each:
  # $0,01 en cada letra: 0,15 × 0,01 = 0,0015 → 0,00 en las dos.
  definition result.promotion_donations equals $0.01
  definition result.heritage_donations equals $0.01
  assertion result.promotion_donations_deduction = $0.00
  assertion result.heritage_patronage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Prom_Only_100:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Prom_Only_100:
  # Solo donaciones de la letra a): 0,15 × 100,00 = 15,00 y b) = 0,15 × 0,00 = 0,00.
  definition result.promotion_donations equals $100.00
  definition result.heritage_donations equals $0.00
  assertion result.promotion_donations_deduction = $15.00
  assertion result.heritage_patronage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Prom_Heritage_Only_100:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Prom_Heritage_Only_100:
  # Solo donaciones de la letra b): 0,15 × 100,00 = 15,00 y a) = 0,00. Las dos letras tienen el
  # mismo tipo y no se contaminan.
  definition result.promotion_donations equals $0.00
  definition result.heritage_donations equals $100.00
  assertion result.promotion_donations_deduction = $0.00
  assertion result.heritage_patronage_donations_deduction = $15.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Prom_Joint_Below_499_99:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Prom_Joint_Below_499_99:
  # u − 0,01 del límite conjunto del art. 32.14.c). a) = 0,15 × 2.000,00 = 300,00;
  # b) = 0,15 × 1.333,27 = 199,9905 → 199,99. Suma 499,99 < 500,00 → no hay recorte.
  definition result.promotion_donations equals $2,000.00
  definition result.heritage_donations equals $1,333.27
  assertion result.promotion_donations_deduction = $300.00
  assertion result.heritage_patronage_donations_deduction = $199.99
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Prom_Joint_At_500_00:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Prom_Joint_At_500_00:
  # u del límite conjunto: a) = 300,00; b) = 0,15 × 1.333,33 = 199,9995 → 200,00.
  # Suma exactamente 500,00: el límite «conjunto de 500 euros anuales» no recorta todavía.
  definition result.promotion_donations equals $2,000.00
  definition result.heritage_donations equals $1,333.33
  assertion result.promotion_donations_deduction = $300.00
  assertion result.heritage_patronage_donations_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Prom_Joint_Above_500_01:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Prom_Joint_Above_500_01:
  # u + 0,01 del límite conjunto: a) = 300,00; b) = 0,15 × 1.333,40 = 200,01. La suma 500,01
  # excede el límite conjunto y el céntimo del exceso lo absorbe la última letra: 300,00 y 200,00,
  # con total exacto de 500,00 (duda D-1: el BOE no fija ese reparto).
  definition result.promotion_donations equals $2,000.00
  definition result.heritage_donations equals $1,333.40
  assertion result.promotion_donations_deduction = $300.00
  assertion result.heritage_patronage_donations_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Prom_Cap_On_Promotion_Only:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Prom_Cap_On_Promotion_Only:
  # Solo la letra a) y muy por encima del límite: 0,15 × 4.000,00 = 600,00 → límite conjunto
  # 500,00 para a) y 0,00 para b). El recorte del art. 32.14.c) es lo único que actúa.
  definition result.promotion_donations equals $4,000.00
  definition result.heritage_donations equals $0.00
  assertion result.promotion_donations_deduction = $500.00
  assertion result.heritage_patronage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Prom_Cap_On_Heritage_Only:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Prom_Cap_On_Heritage_Only:
  # El límite es conjunto y no por letra: con a) = 0,00, la letra b) puede consumir los 500,00
  # enteros (0,15 × 4.000,00 = 600,00 → 500,00).
  definition result.promotion_donations equals $0.00
  definition result.heritage_donations equals $4,000.00
  assertion result.promotion_donations_deduction = $0.00
  assertion result.heritage_patronage_donations_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Prom_Negative_Both:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Prom_Negative_Both:
  # Importes negativos literales (fuera de dominio: una donación no es negativa). 0,15 × −1.000,00
  # = −150,00 y 0,15 × −500,00 = −75,00; ADR 003 §4.1: toda deducción en cuota se acota en $0.
  definition result.promotion_donations equals -$1,000.00
  definition result.heritage_donations equals -$500.00
  assertion result.promotion_donations_deduction = $0.00
  assertion result.heritage_patronage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Prom_Negative_Promotion_Positive_Heritage:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Prom_Negative_Promotion_Positive_Heritage:
  # El suelo es de cada sumando por separado: a) = 0,15 × −1.000,00 = −150,00 → 0,00 y
  # b) = 0,15 × 1.000,00 = 150,00, que no se ve arrastrado por el negativo de la otra letra.
  definition result.promotion_donations equals -$1,000.00
  definition result.heritage_donations equals $1,000.00
  assertion result.promotion_donations_deduction = $0.00
  assertion result.heritage_patronage_donations_deduction = $150.00
```

### 3.2 Art. 32.14.d) — 20 % de las donaciones a empresas culturales, tope de 500,00

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Cultural_Zero:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Cultural_Zero:
  # Frontera inferior: 0,20 × 0,00 = 0,00.
  definition result.donations_to_cultural_companies equals $0.00
  assertion result.cultural_companies_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Cultural_One_Cent:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Cultural_One_Cent:
  # $0,01: 0,20 × 0,01 = 0,002 → 0,00.
  definition result.donations_to_cultural_companies equals $0.01
  assertion result.cultural_companies_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Cultural_Below_Cap_1000:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Cultural_Below_Cap_1000:
  # Sin llegar al tope: 0,20 × 1.000,00 = 200,00.
  definition result.donations_to_cultural_companies equals $1,000.00
  assertion result.cultural_companies_donations_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Cultural_Cap_Below_2499_95:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Cultural_Cap_Below_2499_95:
  # u − 0,01 del tope de 500,00, medido en la base: 0,20 × 2.499,95 = 499,990 → 499,99.
  definition result.donations_to_cultural_companies equals $2,499.95
  assertion result.cultural_companies_donations_deduction = $499.99
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Cultural_Cap_At_2500_00:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Cultural_Cap_At_2500_00:
  # u del tope de 500,00: 0,20 × 2.500,00 = 500,00, exactamente el límite «de 500 euros anuales».
  definition result.donations_to_cultural_companies equals $2,500.00
  assertion result.cultural_companies_donations_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Cultural_Cap_Above_2500_05:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Cultural_Cap_Above_2500_05:
  # u + 0,01 del tope: 0,20 × 2.500,05 = 500,01 → recortado a 500,00.
  definition result.donations_to_cultural_companies equals $2,500.05
  assertion result.cultural_companies_donations_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Cultural_Negative:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Cultural_Negative:
  # Importe negativo literal: 0,20 × −1.000,00 = −200,00 → 0,00 (ADR 003 §4.1).
  definition result.donations_to_cultural_companies equals -$1,000.00
  assertion result.cultural_companies_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Cultural_Own_Funds_Below_300000_00:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Cultural_Own_Funds_Below_300000_00:
  # u − 0,01 del umbral de «fondos propios inferiores a 300.000 euros» del art. 32.14.d). Esa cifra
  # es una condición del receptor y no viaja en el contrato congelado (duda D-2), así que el único
  # efecto comprobable es el que sí está en la interfaz: el tope de 500,00 se come cualquier
  # donación de ese orden (0,20 × 299.999,99 = 59.999,998 → recortado a 500,00).
  definition result.donations_to_cultural_companies equals $299,999.99
  assertion result.cultural_companies_donations_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Cultural_Own_Funds_At_300000_00:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Cultural_Own_Funds_At_300000_00:
  # u del umbral de fondos propios: 300.000,00 euros. 0,20 × 300.000,00 = 60.000,00 → 500,00.
  definition result.donations_to_cultural_companies equals $300,000.00
  assertion result.cultural_companies_donations_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Cultural_Own_Funds_Above_300000_01:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_Oracle_LaRioja_W2LR11_Cultural_Own_Funds_Above_300000_01:
  # u + 0,01 del umbral de fondos propios: 300.000,01 euros. 0,20 × 300.000,01 = 60.000,002 →
  # 500,00. El *scope* es ajeno a la cifra: en los tres casos devuelve el tope.
  definition result.donations_to_cultural_companies equals $300,000.01
  assertion result.cultural_companies_donations_deduction = $500.00
```

### 3.3 Art. 32.14.e) — 20 % de la valoración de bienes culturales donados, tope de 500,00

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Authors_Zero:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaAuthorsCulturalGoodsDonationDeduction

scope Test_Oracle_LaRioja_W2LR11_Authors_Zero:
  # Sin bienes donados: 0,20 × 0,00 = 0,00.
  definition result.cultural_goods_valuation equals $0.00
  assertion result.authors_cultural_goods_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Authors_One_Cent:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaAuthorsCulturalGoodsDonationDeduction

scope Test_Oracle_LaRioja_W2LR11_Authors_One_Cent:
  # $0,01 de valoración: 0,20 × 0,01 = 0,002 → 0,00.
  definition result.cultural_goods_valuation equals $0.01
  assertion result.authors_cultural_goods_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Authors_Cap_Below_2499_95:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaAuthorsCulturalGoodsDonationDeduction

scope Test_Oracle_LaRioja_W2LR11_Authors_Cap_Below_2499_95:
  # u − 0,01 del tope: 0,20 × 2.499,95 = 499,990 → 499,99.
  definition result.cultural_goods_valuation equals $2,499.95
  assertion result.authors_cultural_goods_donation_deduction = $499.99
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Authors_Cap_At_2500_00:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaAuthorsCulturalGoodsDonationDeduction

scope Test_Oracle_LaRioja_W2LR11_Authors_Cap_At_2500_00:
  # u del tope: 0,20 × 2.500,00 = 500,00, el límite «de 500 euros anuales» del art. 32.14.e).
  definition result.cultural_goods_valuation equals $2,500.00
  assertion result.authors_cultural_goods_donation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Authors_Cap_Above_2500_05:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaAuthorsCulturalGoodsDonationDeduction

scope Test_Oracle_LaRioja_W2LR11_Authors_Cap_Above_2500_05:
  # u + 0,01 del tope: 0,20 × 2.500,05 = 500,01 → recortado a 500,00.
  definition result.cultural_goods_valuation equals $2,500.05
  assertion result.authors_cultural_goods_donation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Authors_Negative:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaAuthorsCulturalGoodsDonationDeduction

scope Test_Oracle_LaRioja_W2LR11_Authors_Negative:
  # Importe negativo literal: 0,20 × −1.000,00 = −200,00 → 0,00 (ADR 003 §4.1).
  definition result.cultural_goods_valuation equals -$1,000.00
  assertion result.authors_cultural_goods_donation_deduction = $0.00
```

### 3.4 Art. 32.15 — 15 % de las cantidades destinadas al patrimonio histórico, tope de 500,00

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Heritage_Zero:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_Oracle_LaRioja_W2LR11_Heritage_Zero:
  # Sin cantidades destinadas: 0,15 × 0,00 = 0,00.
  definition result.conservation_amounts equals $0.00
  assertion result.heritage_conservation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Heritage_One_Cent:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_Oracle_LaRioja_W2LR11_Heritage_One_Cent:
  # $0,01: 0,15 × 0,01 = 0,0015 → 0,00.
  definition result.conservation_amounts equals $0.01
  assertion result.heritage_conservation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Heritage_Below_Cap_1000:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_Oracle_LaRioja_W2LR11_Heritage_Below_Cap_1000:
  # Sin llegar al tope: 0,15 × 1.000,00 = 150,00.
  definition result.conservation_amounts equals $1,000.00
  assertion result.heritage_conservation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Heritage_Cap_Below_3333_27:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_Oracle_LaRioja_W2LR11_Heritage_Cap_Below_3333_27:
  # u − 0,01 del tope: 0,15 × 3.333,27 = 499,9905 → 499,99, un céntimo por debajo del límite.
  definition result.conservation_amounts equals $3,333.27
  assertion result.heritage_conservation_deduction = $499.99
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Heritage_Cap_At_3333_33:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_Oracle_LaRioja_W2LR11_Heritage_Cap_At_3333_33:
  # u del tope: 0,15 × 3.333,33 = 499,9995, que con el redondeo único es exactamente 500,00.
  definition result.conservation_amounts equals $3,333.33
  assertion result.heritage_conservation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Heritage_Cap_Above_3333_34:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_Oracle_LaRioja_W2LR11_Heritage_Cap_Above_3333_34:
  # u + 0,01 del tope: 0,15 × 3.333,34 = 500,001 → recortado a 500,00.
  definition result.conservation_amounts equals $3,333.34
  assertion result.heritage_conservation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Heritage_Far_Above_4000:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_Oracle_LaRioja_W2LR11_Heritage_Far_Above_4000:
  # Muy por encima del tope: 0,15 × 4.000,00 = 600,00 → 500,00.
  definition result.conservation_amounts equals $4,000.00
  assertion result.heritage_conservation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Heritage_Negative:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_Oracle_LaRioja_W2LR11_Heritage_Negative:
  # Importe negativo literal: 0,15 × −1.000,00 = −150,00 → 0,00 (ADR 003 §4.1).
  definition result.conservation_amounts equals -$1,000.00
  assertion result.heritage_conservation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Oracle_Section14_30_Percent_Does_Not_Limit_Section15:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit
scope Test_W2LR11_Oracle_Section14_30_Percent_Does_Not_Limit_Section15:
  # ADR 009 §4: con cuota íntegra de 1.000,00, el apartado 14 se limita a 300,00 por el 30 %,
  # mientras que los 250,00 del apartado 15 se suman después y no reciben ese tope.
  definition result.regional_gross_tax equals $1,000.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$400.00]
  definition result.section_15_deduction equals $250.00
  assertion result.section_14_deductions_total = $300.00
  assertion result.patronage_and_heritage_deductions_total = $550.00
```

### 3.5 Art. 32.14.g) y 32.16 — el 30 % de la cuota íntegra y el suelo de la cuota líquida

El límite del 30 % se mide siempre sobre `regional_gross_tax`; en los casos de §3.5 con cuota
íntegra de 10.000,00 el tope es `0,30 × 10.000,00 = 3.000,00`. Las listas se escriben con `;` entre
elementos y sin espacios sobrantes.

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_All_Zero:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_All_Zero:
  # Todo a cero con las dos listas vacías: 0,30 × 0,00 = 0,00 y no hay nada que deducir.
  definition result.regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals []
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
  assertion result.patronage_deductions_limit = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Empty_Lists:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Empty_Lists:
  # Lista vacía con cuota íntegra de 10.000,00: el tope del 30 % es 3.000,00 y el total aplicado es
  # 0,00 porque no hay deducciones de los apartados 14 y 15.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals []
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
  assertion result.patronage_deductions_limit = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Thirty_Below_2999_99:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Thirty_Below_2999_99:
  # u − 0,01 del 30 % de 10.000,00: una sola deducción de 2.999,99 cabe entera y el tope queda en
  # 3.000,00.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$2,999.99]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $2,999.99
  assertion result.patronage_deductions_limit = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Thirty_At_3000_00:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Thirty_At_3000_00:
  # u del 30 %: la deducción de 3.000,00 es exactamente el límite del art. 32.14.g) y cabe entera.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$3,000.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $3,000.00
  assertion result.patronage_deductions_limit = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Thirty_Above_3000_01:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Thirty_Above_3000_01:
  # u + 0,01 del 30 %: 3.000,01 supera el límite y se aplican 3.000,00.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$3,000.01]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $3,000.00
  assertion result.patronage_deductions_limit = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Multi_Element_Sum:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Multi_Element_Sum:
  # El tope se aplica a la suma de la lista: 1.000,00 + 1.000,00 + 999,99 = 2.999,99, por debajo de
  # los 3.000,00 del 30 %.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$1,000.00; $1,000.00; $999.99]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $2,999.99
  assertion result.patronage_deductions_limit = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Net_Liability_Zero:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Net_Liability_Zero:
  # Art. 32.16: las demás deducciones autonómicas consumen la cuota íntegra entera
  # (10.000,00 − 10.000,00 = 0,00), así que la cuota líquida no admite ni un céntimo más.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals [$10,000.00]
  definition result.section_14_deductions equals [$500.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Net_Liability_One_Cent:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Net_Liability_One_Cent:
  # Queda un céntimo de cuota líquida (10.000,00 − 9.999,99 = 0,01): eso es todo lo que el art.
  # 32.16 permite aplicar de una deducción de 500,00.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals [$9,999.99]
  definition result.section_14_deductions equals [$500.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Net_Liability_Negative:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Net_Liability_Negative:
  # Las demás deducciones ya superan la cuota íntegra (10.000,00 − 12.000,00 = −2.000,00): el resto
  # disponible se acota en $0 y no se aplica nada (art. 32.16).
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals [$12,000.00]
  definition result.section_14_deductions equals [$500.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Half_Of_Article_68:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Half_Of_Article_68:
  # Art. 77.1.a) LIRPF: de las deducciones del art. 68.2 a 68.5 se resta la MITAD, no el total.
  # 10.000,00 − 50 % × 19.000,00 = 10.000,00 − 9.500,00 = 500,00 de cuota líquida disponible, que
  # es lo que se aplica de una lista de 1.000,00. Restar el importe entero daría $0,00.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $19,000.00
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$1,000.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Half_Cent_Decimal_Chain:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Half_Cent_Decimal_Chain:
  # Medio céntimo en la mitad del art. 68.2 a 68.5 (la spec la declara `decimal`, ADR 004 §9):
  # 50 % × 20.001,01 = 10.000,505; 14.000,00 − 10.000,505 = 3.999,495 de cuota líquida disponible,
  # menor que el 30 % (4.200,00) y que la lista (5.000,00), y el redondeo único del total da
  # 3.999,50. Redondear la mitad a céntimos antes daría 3.999,49.
  definition result.regional_gross_tax equals $14,000.00
  definition result.article_68_2_to_68_5_deductions equals $20,001.01
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$5,000.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $3,999.50
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Negative_Element_Floored:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Negative_Element_Floored:
  # Importe negativo literal dentro de la lista. Las deducciones de los apartados 14 y 15 son
  # porcentajes de cantidades donadas o destinadas, que no pueden ser negativas (ADR 003 §4.1), así
  # que un −500,00 dentro de la lista es un dato fuera de dominio del llamador y el *scope* no lo
  # corrige (ADR 003 §4.4). Duda D-6, resuelta: la spec congelada declara un solo acumulador
  # (`total_before_limit`, la suma de la lista arrastrada en `decimal`) y ni ella ni el BOE autorizan
  # a anular un sumando antes de sumar; el único suelo es el del resultado, que es lo que acotan el
  # art. 32.16 —«La cuota líquida autonómica no podrá arrojar un resultado negativo como
  # consecuencia del resultado de las operaciones derivadas de la aplicación de las deducciones
  # recogidas en los apartados 14 y 15»— y el art. 77.2 LIRPF —«El resultado de las operaciones a
  # que se refiere el apartado anterior no podrá ser negativo»—, no cada importe (ADR 003 §4.1).
  # Cálculo: −500,00 + 400,00 = −100,00; 30 % × 10.000,00 = 3.000,00; cuota líquida disponible
  # 10.000,00 − 0,00 − 0,00 = 10.000,00; techo efectivo min(3.000,00; 10.000,00) = 3.000,00; total
  # min(−100,00; 3.000,00) = −100,00, acotado en $0,00.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [-$500.00; $400.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Other_And_List_Both_Bind:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Other_And_List_Both_Bind:
  # Cuota íntegra 20.000,00 → 30 % = 6.000,00; las demás deducciones dejan 11.000,00 de cuota
  # líquida; la lista pide 7.000,00. Liga el 30 %: se aplican 6.000,00 y el tope publicado es el
  # del art. 32.14.g), no el resto de la cuota líquida.
  definition result.regional_gross_tax equals $20,000.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals [$9,000.00]
  definition result.section_14_deductions equals [$7,000.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $6,000.00
  assertion result.patronage_deductions_limit = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Thirty_Below_One_Cent:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Thirty_Below_One_Cent:
  # Cuota íntegra de $0,01: el 30 % es 0,003 → 0,00, de modo que el tope del art. 32.14.g) no deja
  # aplicar nada aunque la lista pida un céntimo.
  definition result.regional_gross_tax equals $0.01
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$0.01]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
  assertion result.patronage_deductions_limit = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR11_Limit_Negative_Gross_Tax:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_Oracle_LaRioja_W2LR11_Limit_Negative_Gross_Tax:
  # Cuota íntegra negativa (fuera de dominio): el 30 % sería −300,00, la cuota líquida disponible
  # se acota en $0 (art. 32.16) y no hay deducción aplicable.
  definition result.regional_gross_tax equals -$1,000.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$500.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
```

## 4. Fronteras y clases de borde cubiertas

| Umbral | Valor | `u − 0,01` | `u` | `u + 0,01` | Tipo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Límite conjunto del art. 32.14.c) (en la suma de las dos deducciones) | 499,99 / 500,00 / 500,01 | `Joint_Below_499_99` | `Joint_At_500_00` | `Joint_Above_500_01` | importe legal fijo (`$500.00`, `fixed_amounts` del ticket) |
| Tope del art. 32.14.d) (medido en la base) | 2.499,95 / 2.500,00 / 2.500,05 | `Cap_Below_2499_95` | `Cap_At_2500_00` | `Cap_Above_2500_05` | importe legal fijo |
| Tope del art. 32.14.e) (medido en la base) | 2.499,95 / 2.500,00 / 2.500,05 | `Cap_Below_2499_95` | `Cap_At_2500_00` | `Cap_Above_2500_05` | importe legal fijo |
| Tope del art. 32.15 (medido en la base) | 3.333,27 / 3.333,33 / 3.333,34 | `Cap_Below_3333_27` | `Cap_At_3333_33` | `Cap_Above_3333_34` | importe legal fijo |
| Fondos propios del art. 32.14.d) | 299.999,99 / 300.000,00 / 300.000,01 | `Own_Funds_Below_300000_00` | `Own_Funds_At_300000_00` | `Own_Funds_Above_300000_01` | `boundary_thresholds` del ticket |
| 30 % de la cuota íntegra del art. 32.14.g) (con cuota de 10.000,00) | 2.999,99 / 3.000,00 / 3.000,01 | `Thirty_Below_2999_99` | `Thirty_At_3000_00` | `Thirty_Above_3000_01` | porcentaje declarado (`30 %`) |
| Cuota líquida disponible (art. 32.16) | 0,00 / 0,01 y negativo | `Net_Liability_Zero`, `Net_Liability_Negative` | `Net_Liability_One_Cent` | — | suelo del art. 32.16 |

Clases de entrada obligatorias del ticket (`edge_classes`): **`negative_money`** con importes
negativos literales en los cinco *scopes* (`Prom_Negative_Both`,
`Prom_Negative_Promotion_Positive_Heritage`, `Cultural_Negative`, `Authors_Negative`,
`Heritage_Negative`, `Limit_Negative_Element_Floored` y `Limit_Negative_Gross_Tax`) y
**`empty_and_singleton_list`** con las dos listas vacías (`Limit_All_Zero`, `Limit_Empty_Lists`) y
con listas de un solo elemento (`Limit_Thirty_*`, `Limit_Half_Of_Article_68`, …).

No se declaran `zero_divisor` ni `boundary_dates` en este ticket y ninguno de los cinco *scopes*
tiene divisor ni fecha en su contrato: las entradas son cinco importes, una lista de importes, otra
lista de importes y un porcentaje fijo del texto. El único cociente aparente —el paso de la base de
la deducción al tope— no se hace dividiendo: el tope se aplica con `Money.min` sobre el producto.

## 5. Dudas abiertas (se cierran en el JSON del ticket)

- **D-1 — reparto del límite conjunto de 500,00 cuando la suma excede (art. 32.14.c).** El texto fija
  el tope pero no cómo se reparte entre a) y b). Aquí se prueba el orden de las letras (a) conserva
  su importe y b) absorbe el exceso), que es lo que dice la nota de redondeo de la spec congelada.
  Si el módulo reparte en proporción, `Prom_Joint_Above_500_01` daría 299,99 / 200,00 y este caso
  fallaría: es la discrepancia que el cruce debe resolver, no un error del caso.
- **D-2 — el umbral de 300.000 euros de fondos propios (art. 32.14.d) no está en el contrato.** Es
  una condición del receptor y el *scope* solo recibe la donación. Se prueba de forma indirecta
  (`Own_Funds_*`) y la calificación queda del llamador.
- **D-3 — la incompatibilidad del art. 32.14.f) no se puede comprobar dentro de ningún *scope*.**
  a)/b) son incompatibles con d)/e), y el contrato no recibe el hecho de haber aplicado la otra
  deducción. Se resuelve como en ADR 004 §2 (cada *scope* calcula y el llamador pone `$0`).
- **D-4 — el crédito fiscal de la Ley de Mecenazgo (art. 32.16, párrafo segundo) y la obligación de
  información del art. 32.14.h)** no son magnitudes del contrato.
- **D-5 — semántica de `patronage_deductions_limit`.** La spec tiene el tope del 30 % como
  *internal* (`thirty_percent_limit`) y publica además `patronage_deductions_limit`, que puede ser
  ese mismo 30 % o el tope efectivo (el menor entre el 30 % y la cuota líquida disponible). Por eso
  el tope publicado se asevera solo en los casos en que el 30 % es el que liga (el resto disponible
  es mayor que él); en los casos de §3.5 en que liga el art. 32.16 se asevera únicamente el total.
- **D-6 — signo de un importe negativo dentro de `patronage_and_heritage_deductions` (art. 32.14.g y
  32.16). — RESUELTA (auditoría de la escalada).** La lista que recibe el *scope* son las deducciones
  que el contribuyente aplica, y las de los apartados 14 y 15 son porcentajes de cantidades donadas
  o destinadas, que no pueden ser negativas (ADR 003 §4.1): un `−500,00` en la lista es, por tanto,
  un dato fuera de dominio del llamador, y el *scope* no lo corrige (ADR 003 §4.4). `Resuelta por
  ADR 003 §4.1 —el suelo se aplica a la salida, «la salida se acota en `$0`», no a cada sumando—, por
  el art. 32.16 —acota «el resultado de las operaciones derivadas de la aplicación de las
  deducciones», no cada importe— y por el art. 77.2 LIRPF —«El resultado de las operaciones a que se
  refiere el apartado anterior no podrá ser negativo»—, además de la spec congelada, que declara un
  único acumulador `total_before_limit` (`catala_metadata_sha256` `43958b51…`) y ninguna regla de
  signo por sumando.** `Limit_Negative_Element_Floored` asevera por eso `$0,00`: −500,00 + 400,00 =
  −100,00, el techo efectivo es 3.000,00 y el total acotado en `$0,00`.
