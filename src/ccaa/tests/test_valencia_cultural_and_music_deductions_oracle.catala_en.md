> Using Valencia_cultural_and_music_deductions

# Tests (Oracle) — W2-CV-18 Deducción por abonos culturales y por gastos de fomento y formación musical (art. 4.Uno.x, 4.Uno.ae)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md` §5.2).
No se ha leído ni ejecutado el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que la
implementación (o la especificación congelada) no reproduce el BOE, y se escala con el cierre JSON del
ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letra x)** (líneas 628-630) y
**letra ae)** (líneas 746-762). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/comunitat_valenciana.json`, con huella
`2d15251179111a9473bf4ffe31a6b602d449ade54e4e7c6fba10096382503f0b`.

## 0. Texto de partida (cita literal)

**4.Uno.x):** «Deducción por cantidades destinadas a abonos culturales.

Los contribuyentes con rentas inferiores a 50.000 € podrán deducirse el 21 % de las cantidades
satisfechas por la adquisición de abonos culturales de empresas o instituciones adheridas al convenio
específico suscrito con Culturarts Generalitat sobre el Abono Cultural Valenciano. A estos efectos, se
entenderá por renta del contribuyente que adquiera los abonos culturales la suma de su base liquidable
general y de su base liquidable del ahorro. La base máxima de la deducción a estos efectos será de 165 €
por periodo impositivo.»

**4.Uno.ae):** «Por las cantidades satisfechas en el período impositivo para sufragar los siguientes
gastos vinculados con el fomento y formación musicales, con el límite de 150 euros.

1.º Darán derecho a la práctica de la deducción:

a) Las tasas y cuotas satisfechas por enseñanzas de música a conservatorios y escuelas de Música, o de
Música y Danza inscritos en el Registro de centros docentes de la Comunitat Valenciana, tanto públicos
como privados.

b) Las cuotas satisfechas por las personas socias de sociedades musicales integradas en la Federación de
Sociedades Musicales de la Comunitat Valenciana.

c) Los gastos vinculados a la formación y perfeccionamiento musicales, incluyendo másteres, cursos y
seminarios, impartidos por centros oficiales de enseñanza.

d) La compra de instrumentos y partituras en el marco de las actividades de formación o divulgación de
la música desarrolladas por los centros a los que se refieren las letras anteriores. No será deducible
la parte de los gastos financiados con subvenciones públicas.

e) La compra de entradas para la asistencia a conciertos de música organizados por las entidades a que se
refieren las letras a) y b) anteriores.

2.º La suma de la base liquidable general y de la base liquidable del ahorro no debe superar 60.000 euros
en tributación individual o 78.000 euros en caso de tributación conjunta. El límite de deducción se
aplicará a los contribuyentes cuya suma de la base liquidable general y de la base liquidable del ahorro
sea inferior a 54.000 euros en tributación individual, o inferior a 72.000 euros en tributación conjunta.

Cuando la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente esté
comprendida entre 54.000 y 60.000 euros en tributación individual, o entre 72.000 y 78.000 euros en
tributación conjunta, el importe del límite de deducción será el siguiente:

En tributación individual, el resultado de multiplicar el límite de deducción por un porcentaje obtenido
de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 6.000 la
diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 54.000).

En tributación conjunta, el resultado de multiplicar el límite de deducción por un porcentaje obtenido de
la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 6.000 la
diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 72.000).

3.º El límite de deducción se establecerá por contribuyente, y los desembolsos podrán ir destinados a
gastos realizados por el contribuyente, su cónyuge y aquellas personas que den derecho a la aplicación de
los mínimos familiares por descendientes. Cuando dos contribuyentes declarantes tengan derecho a la
aplicación de esta deducción por el hecho de desembolsar los gastos relacionados con la adquisición de
bienes o servicios destinados a otras personas, la base de la deducción se prorrateará entre ellos por
partes iguales.

4.º Las cantidades deberán haber sido abonadas por alguno de los medios previstos en la disposición
adicional decimosexta de la presente ley.»

## 1. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud del texto | Entrada del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| x), párrafo 2.º | «rentas inferiores a 50.000 €» | `combined_taxable_base` | renta = base liquidable general + base liquidable del ahorro; umbral estricto `<` (ADR 003 §1.1) |
| x), párrafo 2.º | «el 21 % de las cantidades satisfechas» | `culture_voucher_amount` | tipo fijo `0.21` sobre la base deducible |
| x), párrafo 2.º | «La base máxima de la deducción … será de 165 €» | — (importe fijo) | tope **sobre la base**, no sobre la cuota: el 21 % se aplica después del tope (mismo criterio que W2-CV-09, decisión del fragmento) |
| ae), párrafo 1.º | «las cantidades satisfechas … con el límite de 150 euros» | `musical_expenses_amount` | importe de las cinco clases de gasto, sumadas en una sola base con un límite único |
| ae), 2.º, párrafo 1.º | «no debe superar 60.000 … o 78.000» | `high_income_limit_met` | booleano ya resuelto por W2-CV-03 (`consumes` del backlog) |
| ae), 2.º, párrafo 2.º | «100 × (1 – diferencia / 6.000)» | `high_income_deduction_coefficient` | fracción en `[0, 1]` ya publicada por W2-CV-03, que minora el **límite** de 150 (ADR 005 §12) |
| ae), 3.º | «la base de la deducción se prorrateará entre ellos por partes iguales» | `taxpayers_sharing_deduction` | divide el importe; precondición `>= 1` |

## 2. Fórmulas que se contrastan, con el cálculo a la vista

Escritas como las describe el texto, sin mirar la implementación:

```
# ValenciaCulturalVoucherDeduction (4.Uno.x)

base_deducible   = mínimo( cantidad_abonos ; 165,00 )        ← «la base máxima de la deducción»
resultado        = 0 si renta >= 50.000,00 (umbral estricto: «inferiores a»)
                   máximo( 21 % × base_deducible ; 0 )        ← un solo redondeo a céntimos
renta            = base liquidable general + base liquidable del ahorro

# ValenciaMusicalEducationDeduction (4.Uno.ae)

límite           = 150,00 × coeficiente                       ← ADR 005 §12: el coeficiente minora el límite
base_partida     = gasto_musical ÷ declarantes                ← «la base de la deducción se prorrateará» (3.º)
base_deducible   = mínimo( base_partida ; límite )            ← el límite es «por contribuyente»: acota la parte de cada uno
resultado        = 0 si no se cumple el límite de renta (high_income_limit_met = false)
                   máximo( base_deducible ; 0 )               ← un solo redondeo a céntimos
```

Las seis decisiones que este fichero discrimina y que no son obvias del texto:

1. **En x) el tope de 165 € es un tope sobre la BASE, no sobre la cuota.** El precepto dice «la base
   máxima de la deducción»: se recorta la cantidad satisfecha a 165,00 y después se aplica el 21 %. Por
   eso 1.000,00 de abonos deducen 0,21 × 165,00 = **34,65**, no 165,00 ni 210,00. Es el mismo criterio
   que el fragmento fija para W2-CV-09 («la base máxima … es un tope sobre la BASE … el porcentaje se
   aplica después del tope»). Por eso el tipo se prueba con un importe por debajo del tope
   (120,00 → 25,20): con 300,00 la base ya está topada y el caso mediría el tope, no el tipo.
2. **El umbral de renta de x) es estricto.** «Rentas inferiores a 50.000 €» deja fuera el valor exacto:
   50.000,00 no deduce y 49.999,99 sí (ADR 003 §1.1; la nota del fragmento lo distingue de las letras
   ac, ad y ae, que usan «no sea superior a»).
3. **En ae) el coeficiente del 4.Cinco.2.º minora el límite de 150, no el resultado.** La fórmula del
   BOE es «multiplicar el límite de deducción por un porcentaje»; ADR 005 §12 lo confirma. Caso de
   control: coeficiente 0,5 y 200,00 de gasto dan un límite de 75,00 y deducen **75,00**, no 37,50.
4. **Un solo redondeo por resultado legal** (ADR 003 §3.d.1). La cadena (reparto, tope y comparación)
   se arrastra en `decimal` y se convierte una sola vez: 200,00 ÷ 3 = 66,6667 → **66,67** (redondear
   el reparto a 0,33 daría 66,00) y 149,99 ÷ 2 = 74,995 → **75,00** (mitad al alza); el límite también
   se arrastra con sus milésimas (150,00 × 0,9999 = 149,985 → 149,99).
5. **Ninguna deducción en cuota es negativa** (ADR 003 §4.1): si una cantidad negativa o un coeficiente
   negativo produjeran un importe negativo, la salida se acota en `$0.00`, que además es «> -$0.01».
6. **En ae) el prorrateo alcanza a la BASE y se hace antes del tope de 150.** El número 3.º manda
   prorratear «la base de la deducción» —las cantidades satisfechas— y establece el límite «por
   contribuyente», de modo que cada declarante acota **su propia parte**:
   `min(gasto ÷ declarantes; 150 × coeficiente)`. No es el caso del art. 14.4 de Asturias, donde el
   ADR 007 §6 acota primero porque allí lo que se prorratea es «la deducción» ya topada; aquí lo que
   se reparte es la base, que aún no ha pasado por el límite. Caso discriminante: coeficiente 0,5,
   gasto 200,00 y tres declarantes → 200,00 ÷ 3 = 66,6667, por debajo del límite de 75,00, luego
   **66,67**; acotar la base conjunta antes de repartir daría 25,00.

## 3. Fronteras de los umbrales del ticket

Umbrales declarados en el backlog: **21 %**, **$50,000.00**, **$165.00**, **$60,000.00**, **$72,000.00**,
**$78,000.00** y **$150.00**. Los tres puntos `u − 0,01`, `u` y `u + 0,01` se dan sobre el eje en que vive
cada umbral:

| Umbral | `u − 0,01` | `u` | `u + 0,01` | Casos |
| :--- | :--- | :--- | :--- | :--- |
| $50.000,00 (renta, estricto) | 49.999,99 → deducción 21,00 | 50.000,00 → 0,00 | 50.000,01 → 0,00 | `Rent_Below_Threshold`, `Rent_At_Threshold`, `Rent_Above_Threshold` |
| $165,00 (base máxima) | 164,99 → 0,21 × 164,99 = 34,6479 → 34,65 | 165,00 → 34,65 | 165,01 → tope 165,00 → 34,65 | `Voucher_Base_Below_Cap`, `Voucher_Base_At_Cap`, `Voucher_Base_Above_Cap` |
| 21 % (tipo) | 120,00 → 25,20 exacto | 100,00 → 21,00 | 0,05 → 0,0105 → 0,01 | `Voucher_Rate_Exact`, `Voucher_Rate_Hundred`, `Voucher_Rate_Fraction_Of_Cent` |
| $150,00 (límite ae) | 149,99 → 149,99 | 150,00 → 150,00 | 150,01 → 150,00 | `Music_Below_Limit`, `Music_At_Limit`, `Music_Above_Limit` |
| $54.000,00 / $60.000,00 (individual) | 59.999,99 → coeficiente 0,0000016667 → 0,00 | 60.000,00 → coeficiente 0,0 → 0,00 | 60.000,01 → `high_income_limit_met = false` → 0,00 | `Music_Ceiling_Coefficient_Zero`, `Music_Limit_Not_Met` |
| $72.000,00 / $78.000,00 (conjunta) | 77.999,99 → coeficiente 0,0000016667 → 0,00 | 78.000,00 → coeficiente 0,0 → 0,00 | 78.000,01 → `high_income_limit_met = false` → 0,00 | `Music_Ceiling_Coefficient_Zero`, `Music_Limit_Not_Met` |

Nota: las fronteras de 54.000/60.000 y 72.000/78.000 **no son entradas de este `scope`**: el contrato
congelado recibe `high_income_limit_met` y `high_income_deduction_coefficient` ya calculados por
W2-CV-03 (`consumes` del backlog). Por eso se prueban como el booleano y los valores extremos del
coeficiente que producen esas bases (1,0 en el suelo, 0,0 en el techo, casi 0 un céntimo antes), y la
frontera exacta del intervalo es responsabilidad del Oracle de W2-CV-03.

## 4. Clases de entrada declaradas

### 4.1 `negative_money`

Los dos `scope` tienen entradas `money`, así que la clase se prueba con literales negativos y no por
analogía: una cantidad de abonos de `-$500.00` daría 21 % × (−500,00) = −105,00 y un gasto musical de
`-$500.00` daría un mínimo de −500,00. Son minoraciones negativas de la cuota íntegra autonómica, que el
art. 3 de la Ley 13/1997 no permite: la salida se acota en `$0.00` (ADR 003 §4.1). Un coeficiente
negativo (`-0.5`) produce el mismo efecto por el otro camino: 150 × (−0,5) = −75,00.

### 4.2 `zero_divisor`

El divisor declarado por el ticket es `taxpayers_sharing_deduction` (el backlog lo añade a los divisores
por defecto en `zero_divisor_fields`). Lleva precondición en la spec congelada («>= 1»). Se aplica la
convención ya usada en W2-CV-04, W2-CV-05, W2-CV-08, W2-GA-05 y W2-M-17: **un divisor nulo no reparte,
no anula**, y el importe legal queda íntegro. Queda como duda de severidad baja en el cierre JSON,
porque el texto no regula el supuesto y ADR 003 §4.4 lo deja como error del llamador.

### 4.3 `empty_and_singleton_list` y `boundary_dates`

Este ticket **no declara** esas clases: los dos `scope` no reciben listas ni fechas (las cinco clases de
gasto de ae) se suman en el llamador y llegan como un único importe; las rentas llegan como base y
booleano). No se inventan listas ni fechas artificiales para simularlas.

## 5. Escenarios — `ValenciaCulturalVoucherDeduction` (art. 4.Uno.x)

### 5.1 El límite de renta: «inferiores a 50.000 €» es estricto

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Rent_Below_Threshold:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Rent_Below_Threshold:
  # Renta 49.999,99 < 50.000,00: hay derecho. 21 % × 100,00 = 21,00.
  definition result.combined_taxable_base equals $49,999.99
  definition result.culture_voucher_amount equals $100.00
  assertion result.cultural_voucher_deduction = $21.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Rent_At_Threshold:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Rent_At_Threshold:
  # Renta 50.000,00: «inferiores a 50.000 €» exige <, así que el valor exacto no deduce. 0,00.
  definition result.combined_taxable_base equals $50,000.00
  definition result.culture_voucher_amount equals $100.00
  assertion result.cultural_voucher_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Rent_Above_Threshold:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Rent_Above_Threshold:
  # Renta 50.000,01 > 50.000,00: tampoco hay derecho. 0,00.
  definition result.combined_taxable_base equals $50,000.01
  definition result.culture_voucher_amount equals $100.00
  assertion result.cultural_voucher_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Rent_Zero_One_Step:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Rent_Zero_One_Step:
  # Rentas nulas (0,00) también son «inferiores a 50.000 €»: 21 % × 100,00 = 21,00.
  definition result.combined_taxable_base equals $0.00
  definition result.culture_voucher_amount equals $100.00
  assertion result.cultural_voucher_deduction = $21.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Negative_Rent:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Negative_Rent:
  # Una renta negativa (−1.000,00) es inferior a 50.000,00: hay derecho.
  # 21 % × 100,00 = 21,00.
  definition result.combined_taxable_base equals -$1,000.00
  definition result.culture_voucher_amount equals $100.00
  assertion result.cultural_voucher_deduction = $21.00
```

### 5.2 La base máxima de 165 €: se recorta la base y después se aplica el 21 %

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Base_Below_Cap:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Base_Below_Cap:
  # Base 164,99 < 165,00: no ata el tope. 21 % × 164,99 = 34,6479 → 34,65.
  definition result.combined_taxable_base equals $40,000.00
  definition result.culture_voucher_amount equals $164.99
  assertion result.cultural_voucher_deduction = $34.65
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Base_At_Cap:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Base_At_Cap:
  # Base 165,00 = tope: 21 % × 165,00 = 34,65 exactos.
  definition result.combined_taxable_base equals $40,000.00
  definition result.culture_voucher_amount equals $165.00
  assertion result.cultural_voucher_deduction = $34.65
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Base_Above_Cap:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Base_Above_Cap:
  # Base 165,01: se recorta en la base máxima 165,00 y el 21 % da 34,65 (no 34,6521).
  definition result.combined_taxable_base equals $40,000.00
  definition result.culture_voucher_amount equals $165.01
  assertion result.cultural_voucher_deduction = $34.65
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Base_Cap_Binding:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Base_Cap_Binding:
  # 1.000,00 de abonos: si el tope fuera sobre la cuota serían 165,00, y sin tope 210,00.
  # El texto topa la BASE en 165,00: 21 % × 165,00 = 34,65.
  definition result.combined_taxable_base equals $40,000.00
  definition result.culture_voucher_amount equals $1,000.00
  assertion result.cultural_voucher_deduction = $34.65
```

### 5.3 El 21 % y el céntimo

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Rate_Exact:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Rate_Exact:
  # 120,00 está por debajo del tope de la BASE (165,00), así que el caso aísla el tipo:
  # 21 % × 120,00 = 25,20 exactos. Con 300,00 no se puede probar el tipo, porque el tope de
  # 165,00 manda antes (0,21 × 165,00 = 34,65).
  definition result.combined_taxable_base equals $40,000.00
  definition result.culture_voucher_amount equals $120.00
  assertion result.cultural_voucher_deduction = $25.20
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Rate_Hundred:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Rate_Hundred:
  # 21 % × 100,00 = 21,00.
  definition result.combined_taxable_base equals $40,000.00
  definition result.culture_voucher_amount equals $100.00
  assertion result.cultural_voucher_deduction = $21.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Rate_Fraction_Of_Cent:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Rate_Fraction_Of_Cent:
  # 21 % × 0,05 = 0,0105 → 0,01 (el tercer decimal es 0, se conserva 0,01).
  definition result.combined_taxable_base equals $40,000.00
  definition result.culture_voucher_amount equals $0.05
  assertion result.cultural_voucher_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Zero_Amount:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Zero_Amount:
  # $0,00 de base: 21 % × 0,00 = 0,00.
  definition result.combined_taxable_base equals $40,000.00
  definition result.culture_voucher_amount equals $0.00
  assertion result.cultural_voucher_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_One_Cent_Amount:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_One_Cent_Amount:
  # $0,01 de base: 21 % × 0,01 = 0,0021 → 0,00.
  definition result.combined_taxable_base equals $40,000.00
  definition result.culture_voucher_amount equals $0.01
  assertion result.cultural_voucher_deduction = $0.00
```

### 5.4 `negative_money` en x)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Voucher_Negative_Amount_Floor:
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_Oracle_Valencia_W2CV18_Voucher_Negative_Amount_Floor:
  # Cantidad negativa: 21 % × (−500,00) = −105,00; una deducción no puede ser negativa
  # (ADR 003 §4.1) y se acota en 0,00, que además cumple «> -$0.01».
  definition result.combined_taxable_base equals $40,000.00
  definition result.culture_voucher_amount equals -$500.00
  assertion result.cultural_voucher_deduction = $0.00
  assertion result.cultural_voucher_deduction > -$0.01
```

## 6. Escenarios — `ValenciaMusicalEducationDeduction` (art. 4.Uno.ae)

### 6.1 El límite de 150 euros

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Below_Limit:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Below_Limit:
  # Gasto 149,99 < 150,00 con coeficiente 1,0: 149,99.
  definition result.musical_expenses_amount equals $149.99
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $149.99
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_At_Limit:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_At_Limit:
  # Gasto 150,00 = límite: 150,00.
  definition result.musical_expenses_amount equals $150.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Above_Limit:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Above_Limit:
  # Gasto 150,01 > 150,00: el límite deja la deducción en 150,00 (no 150,01).
  definition result.musical_expenses_amount equals $150.01
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Large_Expense_Capped:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Large_Expense_Capped:
  # Gasto 500,00: se queda en el límite de 150,00.
  definition result.musical_expenses_amount equals $500.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $150.00
```

### 6.2 El coeficiente minora el límite, no el resultado

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Half_Limit:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Half_Limit:
  # Coeficiente 0,5: límite 150,00 × 0,5 = 75,00. Gasto 200,00 > límite → 75,00.
  # Si el coeficiente minorara el resultado, el caso de control daría 37,50.
  definition result.musical_expenses_amount equals $200.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Quarter_Limit:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Quarter_Limit:
  # Coeficiente 0,25: límite 37,50. Gasto 200,00 → 37,50 (no 9,375 → 9,38).
  definition result.musical_expenses_amount equals $200.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.25
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Half_Below_Limit:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Half_Below_Limit:
  # Coeficiente 0,5 y gasto 74,99 < límite 75,00: no ata el límite → 74,99.
  definition result.musical_expenses_amount equals $74.99
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $74.99
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Half_At_Limit:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Half_At_Limit:
  # Coeficiente 0,5 y gasto 75,00 = límite → 75,00.
  definition result.musical_expenses_amount equals $75.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Half_Above_Limit:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Half_Above_Limit:
  # Coeficiente 0,5 y gasto 75,01 > límite 75,00 → 75,00.
  definition result.musical_expenses_amount equals $75.01
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $75.00
```

### 6.3 El escalón de renta 60.000/78.000 y su coeficiente

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Ceiling_Coefficient_Zero:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Ceiling_Coefficient_Zero:
  # Techo del tramo: suma $60,000.00 individual o $78,000.00 conjunta, que el texto admite
  # («no debe superar») pero el coeficiente ya vale 0,0. Límite 150,00 × 0,0 = 0,00.
  definition result.musical_expenses_amount equals $150.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Limit_Not_Met:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Limit_Not_Met:
  # Por encima del techo: $60,000.01 individual o $78,000.01 conjunta, high_income_limit_met
  # es false y no hay deducción aunque el gasto sea 150,00 y el coeficiente 1,0. 0,00.
  definition result.musical_expenses_amount equals $150.00
  definition result.high_income_limit_met equals false
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Just_Above_Zero:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Just_Above_Zero:
  # Un céntimo antes del techo: $59,999.99 individual, $71,999.99 y $77,999.99 conjunta dan
  # coeficiente 1 − 5.999,99 / 6.000 = 0,01 / 6.000 = 0,0000016667 (truncado).
  # Límite 150,00 × 0,0000016667 = 0,000250005 → 0,00.
  definition result.musical_expenses_amount equals $150.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.0000016667
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Full_At_Floor:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Full_At_Floor:
  # Suelo del tramo: $54,000.00 individual o $72,000.00 conjunta dan coeficiente 1,0; un céntimo
  # por encima ($54,000.01 / $72,000.01) ya minora ligeramente. Gasto 150,00 → 150,00.
  definition result.musical_expenses_amount equals $150.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Half_Mid_Tramo:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Half_Mid_Tramo:
  # Punto medio del tramo: $57,000.00 individual o $75,000.00 conjunta dan
  # coeficiente 1 − 3.000 / 6.000 = 0,5. Límite 75,00, gasto 200,00 → 75,00.
  definition result.musical_expenses_amount equals $200.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $75.00
```

### 6.4 Prorrateo «por partes iguales»

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Sharing_Two:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Sharing_Two:
  # Dos declarantes: 150,00 ÷ 2 = 75,00.
  definition result.musical_expenses_amount equals $150.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.musical_education_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Sharing_Three:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Sharing_Three:
  # Tres declarantes: 150,00 ÷ 3 = 50,00 exactos.
  definition result.musical_expenses_amount equals $150.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.musical_education_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Sharing_Four:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Sharing_Four:
  # Cuatro declarantes: 150,00 ÷ 4 = 37,50.
  definition result.musical_expenses_amount equals $150.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.musical_education_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Sharing_Seven:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Sharing_Seven:
  # Reparto no exacto entre siete: 150,00 ÷ 7 = 21,428571… → 21,43.
  definition result.musical_expenses_amount equals $150.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.musical_education_deduction = $21.43
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Half_Sharing_Three:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Coefficient_Half_Sharing_Three:
  # Coeficiente 0,5 y tres declarantes: límite 150,00 × 0,5 = 75,00; la base se prorratea
  # (200,00 ÷ 3 = 66,6667) y cada declarante acota su parte: mínimo(66,6667; 75,00) = 66,6667 → 66,67.
  # El reparto se arrastra en `decimal`, no se redondea antes: con 0,33 daría 66,00. Acotar la base
  # conjunta antes de repartir daría 75,00 ÷ 3 = 25,00, que es el error que este caso discrimina.
  definition result.musical_expenses_amount equals $200.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.musical_education_deduction = $66.67
```

### 6.5 Redondeo único (ADR 003 §3.d.1)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Single_Rounding_Nonfinite_Limit:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Single_Rounding_Nonfinite_Limit:
  # Coeficiente 0,9999: el límite es 150,00 × 0,9999 = 149,985, con milésimas. La parte de cada
  # declarante es 400,00 ÷ 2 = 200,00, mayor que el límite, así que manda el tope: 149,985 se
  # arrastra en `decimal` y se redondea una sola vez → 149,99 (truncar daría 149,98 y redondear a
  # euros, 150,00).
  definition result.musical_expenses_amount equals $400.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.9999
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.musical_education_deduction = $149.99
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Single_Rounding_Exact_Half:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Single_Rounding_Exact_Half:
  # La división cae justo en el medio céntimo: 149,99 ÷ 2 = 74,995 → 75,00 (mitad al alza,
  # ADR 003 §3.d). Truncar daría 74,99.
  definition result.musical_expenses_amount equals $149.99
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.musical_education_deduction = $75.00
```

### 6.6 `zero_divisor` y `negative_money` en ae)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Sharing_Zero_No_Prorate:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Sharing_Zero_No_Prorate:
  # zero_divisor: cero declarantes. La precondición congelada es «>= 1»; el reparto «por partes
  # iguales» sin nadie entre quien repartir no reduce la cuantía legal. Convención de la casa
  # (W2-CV-04, W2-CV-05, W2-CV-08): un divisor nulo no reparte. 150,00.
  definition result.musical_expenses_amount equals $150.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.musical_education_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Negative_Expense_Floor:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Negative_Expense_Floor:
  # Gasto negativo: mínimo(−500,00; 150,00) = −500,00; una deducción no puede ser negativa
  # (ADR 003 §4.1) y se acota en 0,00, que además cumple «> -$0.01».
  definition result.musical_expenses_amount equals -$500.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $0.00
  assertion result.musical_education_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Negative_Coefficient_Floor:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Negative_Coefficient_Floor:
  # Coeficiente negativo: límite 150,00 × (−0,5) = −75,00; mínimo(200,00; −75,00) = −75,00.
  # Se acota en 0,00 (ADR 003 §4.1).
  definition result.musical_expenses_amount equals $200.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals -0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $0.00
  assertion result.musical_education_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_Zero_Amount:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_Zero_Amount:
  # $0,00 de gasto: mínimo(0,00; 150,00) = 0,00.
  definition result.musical_expenses_amount equals $0.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV18_Music_One_Cent_Amount:
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_Oracle_Valencia_W2CV18_Music_One_Cent_Amount:
  # $0,01 de gasto: mínimo(0,01; 150,00) = 0,01.
  definition result.musical_expenses_amount equals $0.01
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $0.01
```

## 7. Escala autonómica y cadena de excepciones

- **Escala autonómica:** ni el art. 4.Uno.x) ni el art. 4.Uno.ae) aplican tramo alguno. Las dos
  deducciones se restan de la cuota íntegra autonómica ya calculada, que publica el ticket de la escala
  (W2-CV-01) a partir del cuadro del art. 2 de la Ley 13/1997, y su coherencia límite a límite se
  contrasta en `src/ccaa/tests/test_valencia_scale_oracle.catala_en.md`. Por eso este fichero no tiene
  tramos, ni columna «Cuota íntegra» propia, ni límite de tramo que asignar al inferior (ADR 003 §1.2 no
  tiene objeto aquí). Los umbrales de 50.000, 54.000, 60.000, 72.000 y 78.000 euros son **umbrales de
  base liquidable**, no tramos de escala; los de ae) entran ya resueltos como
  `high_income_limit_met` y `high_income_deduction_coefficient` desde W2-CV-03.
- **Cadena de excepciones de x):** el único requisito que prevalece sobre la cuantía es la renta
  («inferiores a 50.000 €»). Se prueba en sus dos lados (por debajo hay derecho; en el valor exacto y por
  encima no) y con una cantidad grande para que no se confunda con el tope de 165.
- **Cadena de excepciones de ae):** el texto hace prevalecer el límite de renta del número 2.º sobre el
  importe. `Music_Limit_Not_Met` lo pone junto a un gasto de 150,00 y coeficiente 1,0, de modo que la
  única causa del 0,00 es el booleano. El techo del tramo (`coeficiente = 0`, con
  `high_income_limit_met = true`) es una segunda causa independiente de importe nulo, y se prueba
  separada. Si el módulo modelara las dos como hermanas del mismo `label` en vez de encadenarlas, los
  casos levantarían `Conflict` (`AGENTS.md` §1.2 y ADR 003 §4.3) en lugar de devolver 0,00.
