> Using Madrid_deduction_limits
> Using Fiscal_types

# Tests (Oracle) — W2-M-17 Límites y requisitos formales aplicables a determinadas deducciones (art. 18)

Casos del **Oracle ciego**. Cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, norma
`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), artículo 18, y desde la
`catala-metadata` congelada por el Planner (huella
`4c9f83ff3f8acb5496190ddf75bceb9b376f99b080411256b3d92816914fe1d7`). No se ha leído ni ejecutado
el módulo del Coder ni sus tests: si algún caso falla, el hallazgo es que la implementación (o la
spec congelada) no reproduce el BOE, y se escala con el cierre JSON sin ajustar el caso.

## Texto de partida (cita literal)

- Art. 18.1, párrafo primero: «Solo tendrán derecho a la aplicación de las deducciones establecidas
  en los artículos 6, 7 y 8 aquellos contribuyentes cuya base imponible, entendiendo como tal la
  suma de la base imponible general y la del ahorro, no sea superior a 26.414,22 euros en
  tributación individual o a 37.322,20 euros en tributación conjunta.»
- Art. 18.1, párrafo segundo: «Solo tendrán derecho a la aplicación de la deducción establecida en
  el artículo 4 los contribuyentes cuya base imponible, considerada en los mismos términos
  anteriores, no sea superior a 30.930 euros en tributación individual o a 37.322,20 euros en
  tributación conjunta.»
- Art. 18.1, párrafo tercero: «Sin perjuicio de los límites generales establecidos en los párrafos
  anteriores, no se tendrá derecho a la aplicación de las deducciones contenidas en los artículos 4
  y 8 cuando la suma de las bases imponibles de todos los miembros de la unidad familiar de la que
  el contribuyente pueda formar parte sea superior a 61.860 euros. A tales efectos, se computarán
  las bases imponibles en los mismos términos previstos en el primer párrafo de este apartado.»
- Art. 18.2: «Solo tendrán derecho a la aplicación de las deducciones establecidas en los artículos
  10, 10 bis, 10 ter, 11, 11 bis, 13, y 13 bis aquellos contribuyentes cuya base imponible,
  entendiendo como tal la suma de la base imponible general y la del ahorro, junto con la
  correspondiente al resto de miembros de su unidad familiar, no supere la cantidad en euros
  resultante de multiplicar por 30.930 el número de miembros de dicha unidad familiar.»
- Art. 18.3: «A efectos de la aplicación de la deducción contenida en el artículo 9, la base de la
  misma no podrá exceder del 10 por cien de la base liquidable, entendiendo como tal la suma de la
  base liquidable general y la del ahorro del contribuyente.»
- Art. 18.4: los requisitos formales (certificado de acogimiento, ausencia de ayudas, fianza del
  arrendador, justificantes de gastos y de matrícula) **no son calculables** y la spec congelada no
  les da entrada: son atestación del llamador (ADR 003 §4.4) y este fichero no los prueba.

## Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud comparada | Entrada del `scope` | Operador (ADR 003 §1.1) |
| :--- | :--- | :--- | :--- |
| 18.1 párr. 1.º | base imponible del contribuyente (general + ahorro) frente a 26.414,22 (individual) o 37.322,20 (conjunta) | `general_tax_base` + `savings_tax_base`, `filing_mode` | «no sea superior a» → `<=` |
| 18.1 párr. 2.º | la misma base frente a 30.930 (individual) o 37.322,20 (conjunta) | ídem | «no sea superior a» → `<=` |
| 18.1 párr. 3.º | suma de bases de **todos** los miembros de la unidad familiar frente a 61.860 | `family_unit_tax_bases_sum` | «sea superior a» (exclusión) → el límite se cumple con `<=` |
| 18.2 | la misma suma de todos los miembros frente a 30.930 × miembros | `family_unit_tax_bases_sum`, `family_unit_members` | «no supere» → `<=` |
| 18.3 | 10 % de la base liquidable (general + ahorro) | `general_taxable_base` + `savings_taxable_base` | producto en `decimal`, un solo redondeo |

`family_unit_tax_bases_sum` es, en la definición congelada del art. 18.1, «la suma de las bases
imponibles de todos los miembros de la unidad familiar», es decir **incluye la del propio
contribuyente**; por eso el párrafo tercero y el apartado 2 se calculan con ese único campo y no
sumándole `general_tax_base` y `savings_tax_base`, que contarían dos veces la base del contribuyente.
La lectura contraria —tomar el campo como «el resto de miembros»— cambiaría casi todos los
escenarios con bases no nulas y la delata el primero de ellos: en `Members_Two_Below_By_One_Cent`
la suma total es 61.859,99 con dos miembros, y sumarle otra vez la base del contribuyente daría
123.719,98, muy por encima de 61.860. Queda como duda en el cierre JSON.

## Cuentas a mano

Toda la aritmética del ticket es **exacta salvo el 10 % del art. 18.3**, que es la única magnitud
con fracción de céntimo. Las sumas de `money` (base general + base del ahorro, base general
liquidable + base del ahorro liquidable) son exactas porque `money` tiene dos decimales y la suma de
dos importes de dos decimales no redondea (ADR 003 §3.b), y los umbrales son múltiplos de un céntimo
(30.930,00 × miembros tampoco produce fracción). Por tanto el único punto donde se ejerce el
redondeo único de ADR 003 §3.d.1 y ADR 004 §7 es el tope de donativos.

### Umbrales y su frontera de un céntimo

| Umbral | `u - 0,01` | `u` | `u + 0,01` | Casos |
| :--- | ---: | ---: | ---: | :--- |
| 26.414,22 (arts. 6, 7 y 8, individual) | $26,414.21 cumple | $26,414.22 cumple | $26,414.23 no cumple | `Arts_6_7_8_Individual_*` |
| 37.322,20 (arts. 6, 7, 8 y 4, conjunta) | $37,322.19 cumple | $37,322.20 cumple | $37,322.21 no cumple | `Arts_6_7_8_Joint_*` |
| 30.930,00 (art. 4, individual) | $30,929.99 cumple | $30,930.00 cumple | $30,930.01 no cumple | `Art_4_Individual_*` |
| 61.860,00 (unidad familiar, art. 18.1 párr. 3.º) | $61,859.99 cumple | $61,860.00 cumple | $61,860.01 no cumple | `Family_Unit_*` |
| 30.930,00 × 1 (art. 18.2) | $30,929.99 cumple | $30,930.00 cumple | $30,930.01 no cumple | `Art_4_Individual_*` y `Members_*` |
| 30.930,00 × 2 = 61.860,00 | $61,859.99 cumple | $61,860.00 cumple | $61,860.01 no cumple | `Members_Two_*` |
| 30.930,00 × 3 = 92.790,00 | — | $92,790.00 cumple | $92,790.01 no cumple | `Members_Three_*` |
| 30.930,00 × 4 = 123.720,00 | — | $123,720.00 cumple | — | `Members_Four_Exact` |
| 30.930,00 × 8 = 247.440,00 | — | — | $247,440.01 no cumple | `Members_Eight_Above_By_One_Cent` |

El umbral de dos miembros coincide numéricamente con el tope de la unidad familiar (30.930 × 2 =
61.860), así que el caso `Members_Two_Exact` cumple los dos apartados a la vez y
`Family_Unit_Exact` (un solo miembro) cumple solo el del párrafo tercero: es el par que separa los
dos umbrales.

### Punto `0` de cada umbral

`$0` cumple los cuatro límites (`0 <= u` para cualquier umbral positivo), y el tope del 10 % de una
base liquidable nula es `$0`. Se prueba en `Zero_Individual` y `Zero_Joint` (las dos modalidades), y
en el céntimo siguiente, `$0.01` de base liquidable, en `Donations_One_Cent` (0,001 → `$0.00`).

### Art. 18.3 — el 10 % a mano (mitad al alza, ADR 003 §3.d.1)

| Base liquidable | 10 % exacto en `decimal` | `money` esperado | Caso |
| ---: | ---: | ---: | :--- |
| $0.00 | 0 | $0.00 | `Zero_Individual` |
| $0.01 | 0,001 | $0.00 | `Donations_One_Cent` |
| $0.04 | 0,004 | $0.00 | `Donations_Four_Cents_Below_Half` |
| $0.05 | 0,005 (mitad exacta) | $0.01 | `Donations_Five_Cents_Half_Up` |
| $0.25 | 0,025 (mitad exacta) | $0.03 | `Donations_Twenty_Five_Cents_Half_Up` |
| $10,000.05 = 5.000,03 + 5.000,02 | 1.000,005 (mitad exacta) | $1,000.01 | `Donations_Single_Rounding_Of_The_Two_Bases` |
| $12,345.63 | 1.234,563 | $1,234.56 | `Donations_Below_Half_Cent` |
| $12,345.65 | 1.234,565 (mitad exacta) | $1,234.57 | `Donations_Half_Cent_Up` |
| $12,345.67 | 1.234,567 | $1,234.57 | `Donations_Above_Half_Cent` |
| $20,000.00 | 2.000,00 | $2,000.00 | `Donations_Two_Bases_Composed`, `Arts_6_7_8_Individual_Above_By_One_Cent` |
| $25,000.00 = 20.000,00 + 5.000,00 | 2.500,00 | $2,500.00 | `Donations_Two_Bases_Composed` |
| $26,414.22 | 2.641,422 | $2,641.42 | `Arts_6_7_8_Individual_Exact` |
| $30,929.99 | 3.092,999 | $3,093.00 | `Art_4_Individual_Below_By_One_Cent` |
| $30,930.00 | 3.093,00 | $3,093.00 | `Art_4_Individual_Exact` |
| $30,930.01 | 3.093,001 | $3,093.00 | `Art_4_Individual_Above_By_One_Cent` |
| $37,322.19 | 3.732,219 | $3,732.22 | `Arts_6_7_8_Joint_Below_By_One_Cent` |
| $37,322.20 | 3.732,22 | $3,732.22 | `Arts_6_7_8_Joint_Exact` |
| $50,000.00 | 5.000,00 | $5,000.00 | `Donations_Uses_The_Taxable_Base_Not_The_Tax_Base` |
| $61,859.99 | 6.185,999 | $6,186.00 | `Family_Unit_Below_By_One_Cent` |
| $61,860.00 | 6.186,00 | $6,186.00 | `Family_Unit_Exact` |
| $61,860.01 | 6.186,001 | $6,186.00 | `Family_Unit_Above_By_One_Cent` |
| $92,790.01 | 9.279,001 | $9,279.00 | `Members_Three_Above_By_One_Cent` |
| $123,720.00 | 12.372,00 | $12,372.00 | `Members_Four_Exact` |

Los tres casos de mitad exacta de céntimo (0,005; 1.234,565; 1.000,005) discriminan el criterio
adoptado: con redondeo al par darían `$0.00`, `$1,234.56` y `$1,000.00`, y el truncamiento da esos
mismos tres importes, porque en los tres la fracción es exactamente media. El caso `Donations_Single_Rounding_Of_The_Two_Bases` es el que
separa **un** redondeo de **dos**: redondear cada base por su lado da 500,003 → 500,00 y 500,002
→ 500,00, es decir `$1,000.00`, y el redondeo único de la suma da `$1,000.01` (ADR 003 §3.c.1 y
§3.d.1, ADR 004 §7).

## Por qué el 10 % no tiene `u - 0,01` / `u` sobre el porcentaje

El 10 % del art. 18.3 es un **porcentaje**, no una cota de una magnitud de entrada: no existe una
entrada con la que jugar a restar un céntimo antes y después del 10 %. Lo que sí tiene frontera de
céntimo es la magnitud resultante, y por eso el porcentaje se prueba en dos planos:

- **Identidad del porcentaje:** con base liquidable de $10,000.00 el tope es $1,000.00; un 15 %
  daría $1,500.00 y un 9 %, $900.00.
- **Frontera del céntimo del producto:** los casos de 0,004 → $0.00 / 0,005 → $0.01 / 0,025 →
  $0.03 rodean el céntimo de salida por abajo, en la mitad exacta y por arriba, más los tres casos
  de tres decimales (1.234,563 / 1.234,565 / 1.234,567).

Los umbrales `$26,414.22`, `$37,322.20`, `$30,930.00` y `$61,860.00` sí son cotas de una magnitud
de entrada y llevan sus cuatro puntos completos (`0`, `u - 0,01`, `u`, `u + 0,01`) en las tablas de
arriba.

## Clase de entrada `zero_divisor`

El único divisor de la spec congelada es `family_unit_members` («el número de miembros de dicha
unidad familiar», art. 18.2). La nota del Planner lo declara precondición entera `>= 1` protegida
con `Integer.max of 1, …`, así que un `0` **no puede cambiar el umbral**: se comporta como un
miembro y el umbral queda en 30.930,00. Un reparto por cero miembros no existe en la ley y el
contrato lo resuelve como precondición, no como supuesto regulado (ADR 003 §4.4). Los tres
escenarios `Zero_Members_*` fijan esa protección y descartan las otras dos lecturas posibles:
`Zero_Members_At_One_Member_Threshold` cumple (protección a 1, no a 0 ni a 2),
`Zero_Members_Above_One_Member_Threshold` no cumple y `Zero_Members_Below_Two_Member_Threshold`
tampoco (con protección a 2 habría cumplido, porque 61.860,00 es exactamente 30.930 × 2).

## Clase de entrada `negative_money`

Los arts. 48.a) y 50.3 de la LIRPF permiten bases imponibles y liquidables negativas (ADR 003 §4.1),
y una base negativa hace que los cuatro límites se cumplan (`negativo <= umbral positivo`). El art.
18.3 sí puede producir un importe negativo —el 10 % de una base liquidable negativa—, y ahí la salida
se acota en `$0` porque el tope de una base de deducción no puede ser negativo (misma regla del
suelo en `$0` de ADR 003 §4.1 aplicada al tope). `Negative_Income_All_Limits_Met` usa importes
negativos literales en las tres entradas de base imponible, y `Negative_Taxable_Base_Cent_Floor`,
`Negative_Taxable_Base_Mixed_Sign` y `Negative_Taxable_Base_Flood` bajan a la base liquidable. El
caso del céntimo es el que discrimina: el 10 % de −$0.10 son −0,01, que sin el suelo daría
`-$0.01`; el esperado es `$0`.

## Clases `empty_and_singleton_list` y `boundary_dates`: no aplican

La `catala-metadata` congelada de este ticket **no tiene ninguna entrada de tipo lista ni de tipo
fecha o duración**: sus siete entradas son seis importes, un entero y un `FilingMode`. Por eso no
existe lista vacía ni de un solo elemento, ni fecha de fin de mes ni 29 de febrero bisiesto que
probar, y el ticket no declara esas dos clases. En su lugar se prueba el extremo del único entero,
`family_unit_members`, en `0` (por debajo del dominio), `1` (singleton) y `8` (unidad familiar
grande, que descarta un tope fijo).

## Escala autonómica y cadena de excepciones

- **Escala autonómica:** el art. 18 no contiene escala ni cuota íntegra. La escala de la Comunidad
  de Madrid es el art. 1 de la misma norma y su ticket es W2-M-01 (`Madrid_regional_gross_tax`), con
  su propio fichero `test_madrid_regional_gross_tax_oracle.catala_en.md`, donde se comprueba límite
  a límite la columna «Cuota íntegra» del cuadro del BOE. Duplicar aquí esos tramos mezclaría dos
  tickets y no probaría nada del art. 18; los umbrales del art. 18 son independientes de la escala
  (se comparan con bases imponibles, no con cuotas), que es lo que este fichero fija.
- **Cadena de excepciones:** en la spec congelada el art. 18 **no publica ningún `label` ni
  `exception`**: expone cinco condiciones independientes y deja al consumidor (los módulos de los
  arts. 4, 6, 7, 8, 9, 10, 11 y 13) encadenar la consecuencia. La prelación del texto es la del
  párrafo tercero: «Sin perjuicio de los límites generales establecidos en los párrafos anteriores»
  significa que el tope de 61.860 euros **no sustituye** los límites del párrafo primero y segundo,
  sino que se acumula. Este fichero lo prueba con los booleanos, que deben poder discrepar en los dos
  sentidos: `Family_Unit_Met_While_Income_Limits_Fail` (unidad familiar cumplida con los dos límites
  personales incumplidos) y `Arts_6_7_8_Individual_Above_By_One_Cent` (límite personal incumplido
  con la unidad familiar cumplida). Un módulo que anulara un booleano al anularse el otro haría
  saltar esos dos casos.

## Contraste con el Manual práctico de Renta 2025 (ADR 004 §6)

Los cuatro límites del art. 18 no llevan topes ni porcentajes adicionales en la lectura de la AEAT,
que los reproduce sin añadidos:

- Manual práctico de Renta 2025, Parte 2, «Comunidad de Madrid — Por nacimiento o adopción de
  hijos»: «b. Unidad familiar: la suma de las bases imponibles general y del ahorro de todos los
  miembros de la unidad familiar de la que el contribuyente pueda formar parte no podrá ser superior
  a 61.860 euros.»
- Manual práctico de Renta 2025, Parte 2, «Comunidad de Madrid — Por gastos educativos» (art. 18.2):
  «Que la suma de la base imponible general y del ahorro del contribuyente, junto con la
  correspondiente al resto de miembros de su unidad familiar, suma de las casillas [0435] y [0460]
  de la declaración, no supere la cantidad en euros resultante de multiplicar por 30.930 el número
  de miembros de dicha unidad familiar.»
- Manual práctico de Renta 2025, Parte 2, «Comunidad de Madrid — Por donativos a fundaciones y
  clubes deportivos» (art. 18.3): «La base de la deducción por todas las donaciones indicadas no
  podrá exceder del 10 por 100 de la base liquidable, entendiendo como tal la suma de la base
  liquidable general y la de ahorro del contribuyente.»

La segunda cita es la que sostiene la lectura del campo `family_unit_tax_bases_sum`: la AEAT compara
**la suma de todos los miembros** con 30.930 × miembros, igual que el párrafo tercero del art. 18.1
compara esa misma suma con 61.860. El Manual tampoco añade ningún otro tope de renta (ni 1.000.000
de euros ni el 10 % como límite de renta), y precisa que la composición de la unidad familiar se
resuelve por el art. 82.1.2.ª de la LIRPF —unidad familiar conyugal, monoparental o no conyugal—,
que es un dato del llamador: por eso `family_unit_members` y `family_unit_tax_bases_sum` llegan ya
resueltos y este fichero no prueba la composición.

## Punto 0 y frontera de los cuatro límites

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Zero_Individual:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Zero_Individual:
  # Punto 0 de las cuatro magnitudes de renta: 0 <= 26.414,22, 0 <= 30.930, 0 <= 61.860 y
  # 0 <= 30.930 × 1. El 10 % de una base liquidable nula es $0 (art. 18.3).
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $0
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Zero_Joint:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Zero_Joint:
  # El punto 0 también cumple los umbrales de la tributación conjunta (37.322,20 y 30.930 × 2).
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $0
  definition result.filing_mode equals Joint
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $0
```

## Arts. 6, 7 y 8 — 26.414,22 individual / 37.322,20 conjunta (art. 18.1, párrafo primero)

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Individual_Below_By_One_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Individual_Below_By_One_Cent:
  # 20.000,00 + 6.414,21 = 26.414,21 = u - 0,01: cumple el párrafo primero (y el resto).
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,414.21
  definition result.family_unit_tax_bases_sum equals $26,414.21
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Individual_Exact:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Individual_Exact:
  # 20.000,00 + 6.414,22 = 26.414,22 = u exacto: «no sea superior a» lo incluye (ADR 003 §1.1).
  # El 10 % de la base liquidable es 2.641,422 → $2,641.42.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,414.22
  definition result.family_unit_tax_bases_sum equals $26,414.22
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $26,414.22
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $2,641.42
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Individual_Above_By_One_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Individual_Above_By_One_Cent:
  # 20.000,00 + 6.414,23 = 26.414,23 = u + 0,01: pierde el párrafo primero y conserva el segundo
  # (26.414,23 <= 30.930): los dos booleanos son independientes.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,414.23
  definition result.family_unit_tax_bases_sum equals $26,414.23
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Joint_Below_By_One_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Joint_Below_By_One_Cent:
  # 30.000,00 + 7.322,19 = 37.322,19 = u - 0,01 en conjunta: cumple los dos párrafos.
  # El 10 % de 37.322,19 es 3.732,219 → $3,732.22.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,322.19
  definition result.family_unit_tax_bases_sum equals $37,322.19
  definition result.filing_mode equals Joint
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $7,322.19
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $3,732.22
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Joint_Exact:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Joint_Exact:
  # 30.000,00 + 7.322,20 = 37.322,20 = u exacto en conjunta: cumple los dos párrafos (el segundo
  # párrafo comparte el mismo umbral de 37.322,20 en tributación conjunta).
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,322.20
  definition result.family_unit_tax_bases_sum equals $37,322.20
  definition result.filing_mode equals Joint
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $37,322.20
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $3,732.22
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Joint_Above_By_One_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Joint_Above_By_One_Cent:
  # 30.000,00 + 7.322,21 = 37.322,21 = u + 0,01 en conjunta: pierde el primero y el segundo,
  # porque el 18.1 párrafo segundo fija el mismo 37.322,20 en conjunta. La unidad familiar sigue
  # cumplida (37.322,21 <= 61.860).
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,322.21
  definition result.family_unit_tax_bases_sum equals $37,322.21
  definition result.filing_mode equals Joint
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Individual_At_Joint_Threshold:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Arts_6_7_8_Individual_At_Joint_Threshold:
  # Misma base de 37.322,20 en tributación individual: el umbral aplicable es 26.414,22 y
  # 30.930,00, así que pierde los dos párrafos. Es el caso que separa las dos modalidades de
  # tributación: un módulo que ignorara filing_mode diría true.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,322.20
  definition result.family_unit_tax_bases_sum equals $37,322.20
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $37,322.20
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = false
  assertion result.donations_base_limit = $3,732.22
```

## Art. 4 — 30.930 individual / 37.322,20 conjunta (art. 18.1, párrafo segundo)

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Art_4_Individual_Below_By_One_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Art_4_Individual_Below_By_One_Cent:
  # 25.000,00 + 5.929,99 = 30.929,99 = u - 0,01 del párrafo segundo: cumple el art. 4 y no el
  # párrafo primero (30.929,99 > 26.414,22). El 10 % de 30.929,99 es 3.092,999 → $3,093.00.
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,929.99
  definition result.family_unit_tax_bases_sum equals $30,929.99
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $30,929.99
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $3,093.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Art_4_Individual_Exact:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Art_4_Individual_Exact:
  # 25.000,00 + 5.930,00 = 30.930,00 = u exacto: «no sea superior a» lo incluye (ADR 003 §1.1).
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,930.00
  definition result.family_unit_tax_bases_sum equals $30,930.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $30,930.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $3,093.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Art_4_Individual_Above_By_One_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Art_4_Individual_Above_By_One_Cent:
  # 25.000,00 + 5.930,01 = 30.930,01 = u + 0,01: pierde el art. 4. Como la misma magnitud es la
  # del art. 18.2 con un miembro (30.930 × 1 = 30.930,00), el booleano del apartado 2 también cae.
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,930.01
  definition result.family_unit_tax_bases_sum equals $30,930.01
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $30,930.01
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = false
  assertion result.donations_base_limit = $3,093.00
```

## Unidad familiar — 61.860 (art. 18.1, párrafo tercero)

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Family_Unit_Below_By_One_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Family_Unit_Below_By_One_Cent:
  # 61.859,99 = u - 0,01 del párrafo tercero: la unidad familiar cumple. Con un solo miembro el
  # apartado 2 exige 30.930,00 y no se cumple (61.859,99 > 30.930).
  definition result.general_tax_base equals $61,859.99
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $61,859.99
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $61,859.99
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = false
  assertion result.donations_base_limit = $6,186.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Family_Unit_Exact:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Family_Unit_Exact:
  # 61.860,00 = u exacto: el párrafo tercero excluye solo si la suma «sea superior a» 61.860, así
  # que el valor exacto cumple (ADR 003 §1.1).
  definition result.general_tax_base equals $61,860.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $61,860.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $61,860.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = false
  assertion result.donations_base_limit = $6,186.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Family_Unit_Above_By_One_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Family_Unit_Above_By_One_Cent:
  # 61.860,01 = u + 0,01: la unidad familiar no cumple; es la única magnitud que cambia respecto
  # del caso anterior.
  definition result.general_tax_base equals $61,860.01
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $61,860.01
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $61,860.01
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = false
  assertion result.articles_10_to_13_bis_income_limit_met = false
  assertion result.donations_base_limit = $6,186.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Family_Unit_Met_While_Income_Limits_Fail:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Family_Unit_Met_While_Income_Limits_Fail:
  # «Sin perjuicio de los límites generales»: el tope de 61.860 se acumula, no sustituye. Con
  # base imponible del contribuyente de 40.000,00 fallan los dos párrafos personales (40.000,00 >
  # 30.930,00 y > 26.414,22) y la unidad familiar de dos miembros cumple su tope (61.860,00 <=
  # 61.860) y el del apartado 2 (61.860,00 = 30.930 × 2). Los dos miembros aportan base: el
  # contribuyente 40.000,00 y el otro 21.860,00, de modo que la suma de todos es 61.860,00.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $61,860.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $4,000.00
```

## Art. 18.2 — 30.930 × número de miembros

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Members_Two_Below_By_One_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Members_Two_Below_By_One_Cent:
  # Dos miembros: umbral 30.930 × 2 = 61.860,00; la suma 61.859,99 = u - 0,01 cumple. Con un solo
  # miembro el mismo importe no cumpliría el apartado 2 (61.859,99 > 30.930,00).
  definition result.general_tax_base equals $61,859.99
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $61,859.99
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Members_Two_Exact:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Members_Two_Exact:
  # 61.860,00 = 30.930 × 2 exacto: cumple el apartado 2 y, a la vez, el tope de la unidad
  # familiar del párrafo tercero, porque ambos umbrales coinciden en dos miembros.
  definition result.general_tax_base equals $61,860.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $61,860.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Members_Two_Above_By_One_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Members_Two_Above_By_One_Cent:
  # 61.860,01 = u + 0,01 de 30.930 × 2: pierde el apartado 2 y también el párrafo tercero.
  definition result.general_tax_base equals $61,860.01
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $61,860.01
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = false
  assertion result.articles_10_to_13_bis_income_limit_met = false
  assertion result.donations_base_limit = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Members_Three_Exact:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Members_Three_Exact:
  # Tres miembros: 30.930 × 3 = 92.790,00 exacto, cumple el apartado 2 y no el párrafo tercero
  # (92.790,00 > 61.860). El umbral crece con los miembros: un tope fijo de 61.860 diría false.
  definition result.general_tax_base equals $92,790.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $92,790.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 3
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = false
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Members_Three_Above_By_One_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Members_Three_Above_By_One_Cent:
  # 92.790,01 = 30.930 × 3 + 0,01: pierde el apartado 2. El 10 % de 92.790,01 es 9.279,001 →
  # $9,279.00.
  definition result.general_tax_base equals $92,790.01
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $92,790.01
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 3
  definition result.general_taxable_base equals $92,790.01
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = false
  assertion result.articles_10_to_13_bis_income_limit_met = false
  assertion result.donations_base_limit = $9,279.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Members_Four_Exact:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Members_Four_Exact:
  # Cuatro miembros: 30.930 × 4 = 123.720,00 exacto, cumple. El 10 % de 123.720,00 es $12,372.00.
  definition result.general_tax_base equals $123,720.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $123,720.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 4
  definition result.general_taxable_base equals $123,720.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = false
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $12,372.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Members_Eight_Above_By_One_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Members_Eight_Above_By_One_Cent:
  # Ocho miembros: 30.930 × 8 = 247.440,00; 247.440,01 lo supera por un céntimo y no cumple.
  # Es el extremo del único entero del contrato (una unidad familiar grande).
  definition result.general_tax_base equals $247,440.01
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $247,440.01
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 8
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = false
  assertion result.articles_10_to_13_bis_income_limit_met = false
  assertion result.donations_base_limit = $1,000.00
```

## Clase `zero_divisor` — `family_unit_members` a 0

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Zero_Members_At_One_Member_Threshold:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Zero_Members_At_One_Member_Threshold:
  # Divisor 0 protegido como 1 (nota de la spec: `Integer.max of 1, …`): el umbral es 30.930,00
  # y 30.930,00 exacto cumple. Con la protección a 0 el umbral sería $0 y no cumpliría.
  definition result.general_tax_base equals $30,930.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $30,930.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 0
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Zero_Members_Above_One_Member_Threshold:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Zero_Members_Above_One_Member_Threshold:
  # 30.930,01 supera el umbral de un miembro: con el divisor 0 protegido como 1 no cumple.
  definition result.general_tax_base equals $30,930.01
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $30,930.01
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 0
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = false
  assertion result.donations_base_limit = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Zero_Members_Below_Two_Member_Threshold:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Zero_Members_Below_Two_Member_Threshold:
  # 61.860,00 es exactamente 30.930 × 2: con el divisor 0 protegido como 1 no cumple. Si el
  # módulo protegiera el divisor como 2 (o lo dejara en 0 sin protección) el resultado cambiaría.
  definition result.general_tax_base equals $61,860.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $61,860.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 0
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = false
  assertion result.donations_base_limit = $1,000.00
```

## Art. 18.3 — tope del 10 % de la base liquidable y su céntimo

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Donations_Two_Bases_Composed:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Donations_Two_Bases_Composed:
  # La base liquidable es la suma de la general y la del ahorro: 20.000,00 + 5.000,00 = 25.000,00
  # y el 10 % es $2,500.00. Un módulo que usara solo una de las dos daría $2,000.00 o $500.00.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $5,000.00
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $2,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Donations_Uses_The_Taxable_Base_Not_The_Tax_Base:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Donations_Uses_The_Taxable_Base_Not_The_Tax_Base:
  # El art. 18.3 topa la base de la deducción con la base **liquidable** (art. 50), no con la
  # imponible (art. 48). Base imponible 26.414,22 (que cumple los límites de renta) y base
  # liquidable 50.000,00: el tope es $5,000.00; usar la imponible daría $2,641.42.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,414.22
  definition result.family_unit_tax_bases_sum equals $26,414.22
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $50,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Donations_Not_Gated_By_Income_Limits:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Donations_Not_Gated_By_Income_Limits:
  # El art. 18.3 no tiene límite de renta: con base imponible de 100.000,00 fallan los cuatro
  # límites de los apartados 1 y 2 (100.000,00 > 26.414,22 y > 30.930,00; > 61.860,00 y >
  # 30.930 × 3 = 92.790,00) y el tope de la base del art. 9 sigue siendo el 10 % de la base
  # liquidable (30.000,00 → $3,000.00).
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $100,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 3
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = false
  assertion result.family_unit_income_limit_met = false
  assertion result.articles_10_to_13_bis_income_limit_met = false
  assertion result.donations_base_limit = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Donations_Single_Rounding_Of_The_Two_Bases:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Donations_Single_Rounding_Of_The_Two_Bases:
  # 5.000,03 + 5.000,02 = 10.000,05; el 10 % exacto en decimal es 1.000,005, mitad de céntimo
  # exacta que sube: $1,000.01. Redondear cada base por su lado daría 500,003 → 500,00 más
  # 500,002 → 500,00, es decir $1,000.00: este caso separa un redondeo de dos (ADR 003 §3.d.1,
  # ADR 004 §7).
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $5,000.03
  definition result.savings_taxable_base equals $5,000.02
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $1,000.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Donations_Below_Half_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Donations_Below_Half_Cent:
  # 10 % de 12.345,63 = 1.234,563: el tercer decimal es 3, redondea hacia abajo → $1,234.56.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $12,345.63
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $1,234.56
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Donations_Half_Cent_Up:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Donations_Half_Cent_Up:
  # 10 % de 12.345,65 = 1.234,565: mitad de céntimo exacta y se redondea alejándose de cero
  # (ADR 003 §3.d.1) → $1,234.57. Con redondeo al par o truncamiento daría $1,234.56.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $12,345.65
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $1,234.57
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Donations_Above_Half_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Donations_Above_Half_Cent:
  # 10 % de 12.345,67 = 1.234,567: el tercer decimal es 7, redondea hacia arriba → $1,234.57.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $12,345.67
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $1,234.57
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Donations_One_Cent:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Donations_One_Cent:
  # 10 % de 0,01 = 0,001: por debajo del medio céntimo → $0.00. Es el céntimo siguiente al 0 de
  # la base liquidable.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Donations_Four_Cents_Below_Half:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Donations_Four_Cents_Below_Half:
  # 10 % de 0,04 = 0,004 → $0.00 (por debajo de la mitad del céntimo).
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.04
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Donations_Five_Cents_Half_Up:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Donations_Five_Cents_Half_Up:
  # 10 % de 0,05 = 0,005: mitad de céntimo exacta, redondeo alejándose de cero → $0.01. Al par
  # daría $0.00.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.05
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Donations_Twenty_Five_Cents_Half_Up:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Donations_Twenty_Five_Cents_Half_Up:
  # 10 % de 0,25 = 0,025: mitad de céntimo exacta → $0.03. Al par daría $0.02.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.25
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $0.03
```

## Clase `negative_money` — bases imponibles y liquidables negativas

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Negative_Income_All_Limits_Met:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Negative_Income_All_Limits_Met:
  # Importes negativos literales en las tres entradas de base imponible. Una base imponible
  # negativa (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1) hace que los cuatro límites se cumplan, y el
  # tope del 10 % de una base liquidable negativa es $0 (no −$100.00).
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Negative_Taxable_Base_Cent_Floor:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Negative_Taxable_Base_Cent_Floor:
  # El 10 % de −0,10 es −0,01: sin el suelo en $0 la salida sería −$0.01. El tope de una base de
  # deducción no puede ser negativo (ADR 003 §4.1 aplicado al tope del art. 18.3).
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals -$0.10
  definition result.savings_taxable_base equals $0
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Negative_Taxable_Base_Mixed_Sign:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Negative_Taxable_Base_Mixed_Sign:
  # Base liquidable general −10.000,00 más base liquidable del ahorro 5.000,00: la suma es
  # −5.000,00 y el 10 % es −500,00, que se acota en $0. La base imponible, en cambio, es
  # positiva y cumple los cuatro límites.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals -$10,000.00
  definition result.savings_taxable_base equals $5,000.00
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Limits_Negative_Taxable_Base_Flood:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits
scope Test_Oracle_Madrid_Limits_Negative_Taxable_Base_Flood:
  # Base liquidable del ahorro negativa con la general a cero: −1.000,00 → el 10 % es −100,00 y
  # el tope queda en $0.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.family_unit_tax_bases_sum equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals -$1,000.00
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $0
```

## Qué prueba cada escenario, en una tabla

| Escenario | Entradas que importan | Salida que fija |
| :--- | :--- | :--- |
| `Zero_Individual` / `Zero_Joint` | bases y miembros a 0 / modalidad | punto `0` de los cuatro límites y del tope |
| `Arts_6_7_8_Individual_*` | base imponible 26.414,21 / ,22 / ,23 | `u - 0,01` / `u` / `u + 0,01` del párr. 1.º |
| `Arts_6_7_8_Joint_*` | base imponible 37.322,19 / ,20 / ,21 en conjunta | `u ± 0,01` del párr. 1.º en conjunta |
| `Arts_6_7_8_Individual_At_Joint_Threshold` | 37.322,20 en individual | `filing_mode` cambia el umbral |
| `Art_4_Individual_*` | base imponible 30.929,99 / 30.930,00 / 30.930,01 | `u ± 0,01` del párr. 2.º y de 30.930 × 1 |
| `Family_Unit_*` | suma de la unidad familiar 61.859,99 / 61.860,00 / 61.860,01 | `u ± 0,01` del párr. 3.º |
| `Family_Unit_Met_While_Income_Limits_Fail` | suma 61.860,00 con base del contribuyente 40.000,00 | el párr. 3.º se acumula; no sustituye |
| `Members_Two_*` | 61.859,99 / 61.860,00 / 61.860,01 con 2 miembros | `u ± 0,01` de 30.930 × 2 |
| `Members_Three_*` | 92.790,00 / 92.790,01 con 3 miembros | el umbral crece; `u + 0,01` |
| `Members_Four_Exact` / `Members_Eight_Above_By_One_Cent` | 123.720,00 / 247.440,01 | el multiplicador no es un tope fijo |
| `Zero_Members_*` | `family_unit_members` a 0 | `zero_divisor`: precondición protegida a 1 |
| `Donations_Two_Bases_Composed` | 20.000,00 + 5.000,00 | el tope suma las dos bases liquidables |
| `Donations_Uses_The_Taxable_Base_Not_The_Tax_Base` | imponible 26.414,22, liquidable 50.000,00 | el art. 18.3 va con la liquidable |
| `Donations_Not_Gated_By_Income_Limits` | imponible 100.000,00 | el 18.3 no tiene límite de renta |
| `Donations_Single_Rounding_Of_The_Two_Bases` | 5.000,03 + 5.000,02 | redondeo único (1.000,005 → $1,000.01) |
| `Donations_Below/Half/Above_Half_Cent` | 12.345,63 / ,65 / ,67 | 1.234,56 / 1.234,57 / 1.234,57 |
| `Donations_One_Cent` / `Four_Cents` / `Five_Cents` / `Twenty_Five_Cents` | 0,01 / 0,04 / 0,05 / 0,25 | 0,001 / 0,004 / 0,005 / 0,025 → $0.00 / $0.00 / $0.01 / $0.03 |
| `Negative_Income_All_Limits_Met` | bases imponibles negativas | `negative_money`: los límites se cumplen |
| `Negative_Taxable_Base_*` | bases liquidables −0,10 / −10.000,00 / −1.000,00 | suelo en `$0` del tope |
