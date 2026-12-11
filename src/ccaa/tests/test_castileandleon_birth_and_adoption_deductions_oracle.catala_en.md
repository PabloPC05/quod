> Using CastileAndLeon_birth_and_adoption_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CL-04 Deducción por nacimiento o adopción de hijos: importe general, medio rural y discapacidad

Oracle ciego del ticket `W2-CL-04` (arts. 4.1, 4.2 y 4.3 del Decreto Legislativo 1/2013, de 12 de
septiembre, con los arts. 10.2.b) y 10.3.a) y c) del mismo texto refundido). Los valores esperados de
este fichero están deducidos **a mano** del texto fijado, con la aritmética escrita junto a cada caso,
y no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Texto fijado:
`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (BOCL-h-2013-90254, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), líneas 220-228, 230-238, 240-242, 480 y 504. La interfaz
que se prueba es la `catala-metadata` congelada en `docs/wave2_backlog/castilla_y_leon.json`, con
huella `7c27a027a778b5699dcbd7e92211eaab74d7e1069fb94f7942df0a011f996410`.

## 1. El texto que fija las cuantías

### Artículo 4.1. Nacimiento o adopción.

```text
1\. Nacimiento o adopción:

Los contribuyentes podrán deducirse por cada hijo nacido o adoptado durante el periodo impositivo que genere el derecho a la aplicación del mínimo por descendiente las siguientes cantidades, con carácter general:

– 1.010 euros si se trata del primer hijo.

– 1.475 euros si se trata del segundo hijo.

– 2.351 euros si se trata del tercer hijo o sucesivos.
```

### Artículo 4.2. Nacimiento o adopción en el medio rural.

```text
2\. Nacimiento o adopción en el medio rural:

Los contribuyentes residentes en municipios o entidades locales menores cuya población no exceda de 5.000 habitantes podrán deducirse por cada hijo nacido o adoptado durante el periodo impositivo que genere el derecho a la aplicación del mínimo por descendiente las siguientes cantidades:

– 1.420 euros si se trata del primer hijo.

– 2.070 euros si se trata del segundo hijo.

– 3.300 euros si se trata del tercer hijo o sucesivos.
```

### Artículo 4.3. Nacimiento o adopción con discapacidad.

```text
3\. Nacimiento o adopción con discapacidad:

Las cantidades que resulten de los apartados anteriores se duplicarán en caso de que el nacido o adoptado tenga reconocido un grado de discapacidad igual o superior al 33 %. Si el reconocimiento de la discapacidad fuera realizado con posterioridad al período impositivo correspondiente al nacimiento o adopción y antes de que el menor cumpla cinco años, la deducción se practicará por los mismos importes establecidos en los apartados anteriores en el período impositivo en que se realice dicho reconocimiento.
```

### Artículo 10.2.b). Número de orden del hijo.

```text
b) A los efectos de determinar el número de orden del hijo nacido o adoptado se tendrá en cuenta al hijo nacido o adoptado y a los restantes hijos, de cualquiera de los progenitores, que convivan con el contribuyente en la fecha de devengo del impuesto, computándose a estos efectos tanto los que lo sean por naturaleza como por adopción.
```

### Artículo 10.3.c). Incompatibilidad con las ayudas de la Junta de Castilla y León.

```text
c) Las deducciones autonómicas reguladas en los artículos 4 y 5 son incompatibles con la percepción de ayudas y prestaciones públicas otorgadas por la Junta de Castilla y León de análoga naturaleza por causa de nacimiento o adopción, por cuidado de hijos menores o por conciliación. En el supuesto de que se hubiera optado por solicitar las mencionadas ayudas y prestaciones públicas otorgadas por la Junta de Castilla y León y se hubieran concedido, no se tendrá derecho a la aplicación de estas deducciones.
```

## 2. Reglas de traducción aplicadas (ADR 003 y ADR 006 §9)

| Fórmula del BOE | Operador | Fuente |
| :--- | :--- | :--- |
| «1.010 euros si se trata del primer hijo» (art. 4.1) | cuantía fija por hijo según `birth_order` | lectura literal |
| «1.475 euros si se trata del segundo hijo» (art. 4.1) | idem para `birth_order = 2` | lectura literal |
| «2.351 euros si se trata del tercer hijo o sucesivos» (art. 4.1) | idem para `birth_order >= 3`, sin cuantía nueva para el cuarto y siguientes | lectura literal |
| «población no exceda de 5.000 habitantes» (art. 4.2) | `municipality_population <= 5000` | ADR 003 §1.1, fila «no exceda de U»: **el valor exacto queda dentro** |
| «se duplicarán … grado de discapacidad igual o superior al 33 %» (art. 4.3) | `× 2` si `disability_level` es `Between33And65` o `AtLeast65`; `× 1` si `None` | ADR 003 §1.1, fila «igual o superior a U»; el enumerado de `Fiscal_types` empieza en 33 % |
| «las cantidades que resulten de los apartados anteriores se duplicarán» (art. 4.3) | la duplicación alcanza a la cuantía del art. 4.2 (medio rural) | lectura literal |
| «no se tendrá derecho a la aplicación de estas deducciones» (art. 10.3.c) | el hijo con ayuda concedida aporta 0 al sumatorio | lectura literal con el Manual de Renta 2025: la incompatibilidad se determina «por cada hijo por quien se perciba» |
| «el importe se prorratea por partes iguales» (art. 10.3.a) | división por `taxpayers_sharing_deduction` | lectura literal |
| `taxpayers_sharing_deduction` = 0 (fuera de dominio) | divisor blindado a 1 (`Integer.max of …, 1`) | ADR 003 §3.e.2 y regla dura del contrato (`zero_divisor_fields: []`) |
| toda deducción en cuota | suelo en `$0`, sumando a sumando | ADR 003 §4.1 |
| prorrateo | una sola conversión a `money`, al final de la cadena en `decimal` | ADR 003 §3.d.1 y `rounding_notes` del fragmento |

Convenciones que fijan los esperados de este fichero:

- **El umbral de 5.000 habitantes pertenece al régimen rural.** «No exceda de 5.000» incluye el valor
  exacto: con 5.000 habitantes se cobra la cuantía del art. 4.2 y con 5.001 la del art. 4.1. La
  población es un `integer`, así que la frontera `u - 0,01` no tiene representación literal: los dos
  valores que la separan son 5.000 y 5.001 (`Rural_Population_Exactly_Five_Thousand` frente a
  `Rural_Population_One_Above_Five_Thousand`).
- **El 33 % es la frontera inferior de `Between33And65`.** El tipo `Fiscal_types.DisabilityLevel` no
  tiene un valor «32 %»: la frontera se prueba en los valores del enumerado, y `Between33And65` y
  `AtLeast65` duplican por igual porque el art. 4.3 no distingue grados por encima del 33 %
  (`Disability_Between33And65_Doubles_General` y `Disability_AtLeast65_Doubles_General`).
- **La duplicación es por hijo, no del total** (`Disability_None_Does_Not_Double`): 1.010,00 sin grado
  y 2.950,00 con grado entre 33 % y 65 % suman 3.960,00, no 2 × 2.485,00 = 4.970,00.
- **La cuantía por hijo es la de `birth_or_adoption_deduction_per_child`, antes del prorrateo.** El
  comentario de la `catala-metadata` congelada dice que esa salida es «la que consume el ticket de los
  partos múltiples» y que va «por hijo y antes del prorrateo del art. 10.3.a)»; por eso los casos
  compartidos asertan la lista **sin** repartir y el total **repartido**.
- **El reparto se redondea una sola vez.** 2.485,00 / 3 = 828,3333… → 828,33 (redondeo al céntimo
  alejándose de cero, §4 de `src/core/fiscal_types.catala_en.md`), no 336,67 + 491,67 = 828,34.
- **Los `internal` no son asertables.** `clerk typecheck` rechaza `result.rural_municipality`,
  `result.child_amounts`, `result.total_amount` y `result.sharing_share` por no ser salidas declaradas;
  el régimen rural se comprueba por el importe (1.420,00 frente a 1.010,00) y el prorrateo por el total.
- **El hijo fallecido antes del devengo cobra la cuantía del primer hijo (1.010,00)** y no la de su
  orden: es la regla que el contrato de `died_before_accrual_date` toma del Manual de Renta 2025
  (duda D-6 del fragmento). El caso se plantea en régimen general y sin discapacidad, que es el único
  supuesto en el que las dos lecturas posibles (importe fijo de 1.010 euros / cuantía del primer hijo
  del régimen aplicable) coinciden; las demás combinaciones quedan abiertas en el cierre JSON.

## 3. Cuentas a mano — cuantía por hijo antes de prorratear

| `birth_order` | Art. 4.1 (general) | Art. 4.2 (rural) | Discapacidad ≥ 33 %, general (art. 4.3) | Discapacidad ≥ 33 %, rural |
| ---: | ---: | ---: | ---: | ---: |
| 1 | $1,010.00 | $1,420.00 | 1.010,00 × 2 = $2,020.00 | 1.420,00 × 2 = $2,840.00 |
| 2 | $1,475.00 | $2,070.00 | 1.475,00 × 2 = $2,950.00 | 2.070,00 × 2 = $4,140.00 |
| 3 y sucesivos | $2,351.00 | $3,300.00 | 2.351,00 × 2 = $4,702.00 | 3.300,00 × 2 = $6,600.00 |

Coincide con las `fixed_amounts` del fragmento congelado (`$1,010.00`, `$1,475.00`, `$2,351.00`,
`$1,420.00`, `$2,070.00`, `$3,300.00`) y con el caso de control del ADR 006 §9: gemelos en régimen
general, un solo contribuyente, art. 4.1 = 1.010,00 + 1.475,00 = 2.485,00, que es el total de
`Shared_By_Two_Halves` antes de repartir.

Totales a mano de los casos de este fichero:

| Caso | Cadena | Total |
| :--- | :--- | ---: |
| `Order_Scale_Four_Children_General` | 1.010,00 + 1.475,00 + 2.351,00 + 2.351,00 | $7,187.00 |
| `Order_Scale_Five_Children_Rural` | 1.420,00 + 2.070,00 + 3.300,00 + 3.300,00 + 3.300,00 | $13,390.00 |
| `Rural_Population_Exactly_Five_Thousand` | 1.420,00 + 2.070,00 + 3.300,00 | $6,790.00 |
| `Rural_Population_One_Above_Five_Thousand` | 1.010,00 + 1.475,00 + 2.351,00 | $4,836.00 |
| `Disability_Rural_Doubles` | 2.840,00 + 2.070,00 + 6.600,00 | $11,510.00 |
| `Disability_None_Does_Not_Double` | 1.010,00 + 2.950,00 | $3,960.00 |
| `Aid_Excluded_Child_Leaves_Other_Children` | 0,00 + 1.475,00 + 2.351,00 | $3,826.00 |
| `Died_And_Living_Children` | 1.010,00 + 1.010,00 | $2,020.00 |
| `Shared_By_Two_Halves` | 2.485,00 / 2 | $1,242.50 |
| `Shared_By_Three_Rounds_Once` | 2.485,00 / 3 = 828,3333… | $828.33 |
| `Shared_By_Three_Rural` | 6.790,00 / 3 = 2.263,3333… | $2,263.33 |
| `Shared_By_Four_General` | 7.187,00 / 4 | $1,796.75 |
| `Combined_Rural_Disability_Aid_Shared` | (2.840,00 + 2.070,00 + 0,00) / 2 | $2,455.00 |

## 4. Fronteras y clases de entrada del ticket

| Frontera del backlog | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| 5.000 habitantes (art. 4.2) | 4.999 habitantes → rural ($2,070.00 por el segundo hijo) | 5.000 habitantes → rural ($6,790.00 por tres hijos) | 5.001 habitantes → general ($4,836.00 por los mismos tres hijos) |
| 33 % (art. 4.3) | no hay valor por debajo del 33 % en `DisabilityLevel`: `None` no duplica | `Between33And65` es el primer valor que cumple y duplica ($2,020.00) | `AtLeast65` también duplica ($2,950.00): el art. 4.3 no añade escalón |
| cinco años (art. 4.3, párrafo segundo) | no hay entrada de edad ni de fecha en la interfaz congelada | — | — |

La frontera de los cinco años **no es ejercitable** por esta interfaz: la `catala-metadata` congelada
no recibe la fecha de reconocimiento ni la del nacimiento, y la nota del fragmento la declara «hecho
acreditado del llamador». Lo que sí fija el alcance es el efecto: el hijo de un período anterior cuyo
grado se reconoce en este se incorpora a `born_or_adopted_children` con su `birth_order` y su
`disability_level`, y cobra «los mismos importes establecidos en los apartados anteriores» (art. 4.3,
párrafo segundo), que son exactamente los de la tabla de §3 (`Disability_Between33And65_Doubles_General`
y siguientes). El fichero no inventa un campo de fecha que la spec no declara.

Tampoco hay **escala** en los arts. 4.1 a 4.3: ni tramos, ni tipos, ni columna «cuota íntegra» que
contrastar (ADR 003 §1.2). Las cuantías son importes fijos por hijo con un umbral de población y un
umbral de grado de discapacidad, de modo que la comprobación de la coherencia de la columna «cuota
íntegra» del cuadro del BOE no se aplica a este ticket y en su lugar se prueban los tres puntos de la
población, los dos valores del enumerado de discapacidad y el cierre exacto de cada importe.

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `empty_and_singleton_list` | lista vacía `[]` en `Empty_List_General` y `Empty_List_Rural` (con y sin municipio rural, y con uno y dos contribuyentes); lista de un solo elemento en `Singleton_First_General`, `Singleton_Second_General`, `Singleton_Third_General`, `Singleton_Fourth_General_Tercero_O_Sucesivos`, `Rural_Population_Just_Below_Five_Thousand`, `Rural_Population_Zero`, `Disability_Between33And65_Doubles_General`, `Disability_AtLeast65_Doubles_General`, `Disability_Third_General_Doubles`, `Aid_Single_Child_Only`, `Aid_Prevails_Over_Disability_Doubling`, `Died_Child_Takes_First_Child_Amount`, `Died_Child_Disability_Does_Not_Double`, `Zero_Sharing_Taxpayers_Single_Child` |
| `zero_divisor` | `definition result.taxpayers_sharing_deduction equals 0` en `Zero_Sharing_Taxpayers_Single_Child` (1.010,00 íntegro) y `Zero_Sharing_Taxpayers_Two_Children` (2.485,00 íntegro) y en `Aid_All_Children_Excluded`: el divisor se blinda a 1 y la cuantía legal no se reduce |

El ticket no declara `negative_money` (no hay ningún importe de entrada: todas las cuantías son
salidas legales) ni `boundary_dates` (la interfaz congelada no recibe fechas).

## 5. Lista vacía y singleton — los dos extremos del recorrido

La deducción es «por cada hijo nacido o adoptado», así que con cero hijos no existe y con uno solo se
cobra una cuantía. La lista vacía se prueba en régimen general y en rural, y con uno y con dos
contribuyentes, para que el cero no dependa de ninguna de las dos condiciones.

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Empty_List_General:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Empty_List_General:
  # `empty_and_singleton_list`: sin hijos que generen el derecho no hay cuantía que sumar.
  # El municipio es de régimen general (5.001 habitantes, art. 4.2) y hay un solo
  # contribuyente con derecho (art. 10.3.a), pero la lista vacía devuelve la lista vacía
  # de importes y 0,00 de deducción: la regla base de importe cero no necesita condición.
  definition result.born_or_adopted_children equals []
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = []
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Empty_List_Rural:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Empty_List_Rural:
  # `empty_and_singleton_list`: la lista vacía en el medio rural (1.000 habitantes) y con dos
  # contribuyentes con derecho tampoco inventa una cuantía: [] y 0,00.
  definition result.born_or_adopted_children equals []
  definition result.municipality_population equals 1000
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction_per_child = []
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Singleton_First_General:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Singleton_First_General:
  # Art. 4.1, primer guion: «1.010 euros si se trata del primer hijo». Un solo hijo de orden 1,
  # régimen general, sin discapacidad, vivo y sin ayuda pública: 1.010,00 / 1 = 1.010,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00]
  assertion result.birth_or_adoption_deduction = $1,010.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Singleton_Second_General:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Singleton_Second_General:
  # Art. 4.1, segundo guion: «1.475 euros si se trata del segundo hijo». Mismo régimen y un solo
  # contribuyente: 1.475,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,475.00]
  assertion result.birth_or_adoption_deduction = $1,475.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Singleton_Third_General:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Singleton_Third_General:
  # Art. 4.1, tercer guion: «2.351 euros si se trata del tercer hijo o sucesivos». Tercer hijo:
  # 2.351,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$2,351.00]
  assertion result.birth_or_adoption_deduction = $2,351.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Singleton_Fourth_General_Tercero_O_Sucesivos:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Singleton_Fourth_General_Tercero_O_Sucesivos:
  # Art. 4.1: el guion de 2.351 euros cubre al «tercer hijo o sucesivos», así que el cuarto hijo
  # cobra 2.351,00 y no una cuantía nueva que el precepto no publica.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 4 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$2,351.00]
  assertion result.birth_or_adoption_deduction = $2,351.00
```

## 6. Medio rural — frontera de los 5.000 habitantes (art. 4.2)

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Rural_Population_Exactly_Five_Thousand:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Rural_Population_Exactly_Five_Thousand:
  # Art. 4.2: la frontera es «población no exceda de 5.000 habitantes», de modo que 5.000
  # habitantes exactos SÍ son medio rural (ADR 003 §1.1, fila «no exceda de U»: el valor del
  # umbral queda dentro). Tres hijos de órdenes 1, 2 y 3: 1.420,00 + 2.070,00 + 3.300,00 = 6.790,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,420.00; $2,070.00; $3,300.00]
  assertion result.birth_or_adoption_deduction = $6,790.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Rural_Population_One_Above_Five_Thousand:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Rural_Population_One_Above_Five_Thousand:
  # Art. 4.2: 5.001 habitantes exceden de 5.000 y el contribuyente cae en el régimen general del
  # art. 4.1. Los mismos tres hijos: 1.010,00 + 1.475,00 + 2.351,00 = 4.836,00. Un modelo que
  # comparase con `< 5.000` cobraría 6.790,00 en el caso anterior y este lo separa.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00; $1,475.00; $2,351.00]
  assertion result.birth_or_adoption_deduction = $4,836.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Rural_Population_Just_Below_Five_Thousand:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Rural_Population_Just_Below_Five_Thousand:
  # Art. 4.2: 4.999 habitantes no exceden de 5.000. Segundo hijo: 2.070,00 (frente a 1.475,00 del
  # régimen general).
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 4999
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$2,070.00]
  assertion result.birth_or_adoption_deduction = $2,070.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Rural_Population_Zero:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Rural_Population_Zero:
  # Art. 4.2: el precepto solo pone un techo («no exceda de 5.000 habitantes»); una población de 0
  # habitantes no excede de 5.000 y la lectura literal del tope da el régimen rural: 1.420,00. No se
  # añade ninguna condición de población mínima que el texto no escriba.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,420.00]
  assertion result.birth_or_adoption_deduction = $1,420.00
```

## 7. Discapacidad igual o superior al 33 % (art. 4.3)

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Disability_Between33And65_Doubles_General:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Disability_Between33And65_Doubles_General:
  # Art. 4.3: «las cantidades … se duplicarán en caso de que el nacido o adoptado tenga reconocido
  # un grado de discapacidad igual o superior al 33 %». `Between33And65` ya es «igual o superior al
  # 33 %» (el enumerado `Fiscal_types.DisabilityLevel` empieza en 33 %), así que 1.010,00 × 2 = 2.020,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: Between33And65 -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$2,020.00]
  assertion result.birth_or_adoption_deduction = $2,020.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Disability_AtLeast65_Doubles_General:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Disability_AtLeast65_Doubles_General:
  # Art. 4.3: el precepto no distingue grados por encima del 33 %, solo «igual o superior»; un grado
  # de 65 % o más (`AtLeast65`) duplica igual: 1.475,00 × 2 = 2.950,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: AtLeast65 -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$2,950.00]
  assertion result.birth_or_adoption_deduction = $2,950.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Disability_Third_General_Doubles:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Disability_Third_General_Doubles:
  # Art. 4.3 sobre el artículo 4.1: tercer hijo con grado entre 33 % y 65 %: 2.351,00 × 2 = 4.702,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: Between33And65 -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$4,702.00]
  assertion result.birth_or_adoption_deduction = $4,702.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Disability_Rural_Doubles:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Disability_Rural_Doubles:
  # Art. 4.3: «las cantidades que resulten de los apartados anteriores» incluye las del art. 4.2, de
  # modo que la duplicación también alcanza al medio rural. Municipio de 4.000 habitantes:
  # primer hijo 1.420,00 × 2 = 2.840,00; segundo hijo sin discapacidad 2.070,00; tercer hijo con
  # grado ≥ 65 % 3.300,00 × 2 = 6.600,00; total 2.840,00 + 2.070,00 + 6.600,00 = 11.510,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: AtLeast65 -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: AtLeast65 -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 4000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$2,840.00; $2,070.00; $6,600.00]
  assertion result.birth_or_adoption_deduction = $11,510.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Disability_None_Does_Not_Double:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Disability_None_Does_Not_Double:
  # Art. 4.3: sin grado reconocido (`None`) no hay duplicación. Dos hijos, el primero con
  # discapacidad nula (1.010,00) y el segundo con grado entre 33 % y 65 % (1.475,00 × 2 = 2.950,00):
  # total 1.010,00 + 2.950,00 = 3.960,00. La duplicación es por hijo, no del total.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: Between33And65 -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00; $2,950.00]
  assertion result.birth_or_adoption_deduction = $3,960.00
```

## 8. Número de orden del hijo (art. 10.2.b)

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Order_Scale_Four_Children_General:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Order_Scale_Four_Children_General:
  # Art. 4.1 y art. 10.2.b: cada hijo lleva su número de orden. Cuatro hijos de órdenes 1 a 4 en
  # régimen general: 1.010,00 + 1.475,00 + 2.351,00 + 2.351,00 = 7.187,00 (el cuarto se queda en el
  # guion de «tercero o sucesivos»).
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 4 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00; $1,475.00; $2,351.00; $2,351.00]
  assertion result.birth_or_adoption_deduction = $7,187.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Order_Scale_Five_Children_Rural:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Order_Scale_Five_Children_Rural:
  # Arts. 4.2 y 10.2.b: cinco hijos de órdenes 1 a 5 en un municipio de 4.999 habitantes:
  # 1.420,00 + 2.070,00 + 3.300,00 + 3.300,00 + 3.300,00 = 13.390,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 4 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 5 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 4999
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,420.00; $2,070.00; $3,300.00; $3,300.00; $3,300.00]
  assertion result.birth_or_adoption_deduction = $13,390.00
```

## 9. Prorrateo del art. 10.3.a) y divisor cero

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Zero_Sharing_Taxpayers_Single_Child:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Zero_Sharing_Taxpayers_Single_Child:
  # `zero_divisor`: art. 10.3.a) y regla dura del contrato (ADR 003 §3.e.2). Un divisor de 0
  # cotitulares se blinda a 1 con `Integer.max of (n, 1)` y la cuantía legal no se reduce:
  # 1.010,00 / max(0, 1) = 1.010,00. Un modelo que dividiera sin blindar daría un error o 0,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00]
  assertion result.birth_or_adoption_deduction = $1,010.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Zero_Sharing_Taxpayers_Two_Children:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Zero_Sharing_Taxpayers_Two_Children:
  # `zero_divisor`: dos hijos y 0 cotitulares: (1.010,00 + 1.475,00) / max(0, 1) = 2.485,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00; $1,475.00]
  assertion result.birth_or_adoption_deduction = $2,485.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Shared_By_Two_Halves:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Shared_By_Two_Halves:
  # Art. 10.3.a), párrafo primero: «cuando ambos progenitores o adoptantes tengan derecho, el
  # importe se prorratea por partes iguales». (1.010,00 + 1.475,00) / 2 = 2.485,00 / 2 = 1.242,50.
  # La salida por hijo NO se prorratea: el art. 4.4.a) consume la cantidad por hijo antes del reparto
  # (comentario de la spec congelada), así que sigue siendo [1.010,00; 1.475,00].
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00; $1,475.00]
  assertion result.birth_or_adoption_deduction = $1,242.50
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Shared_By_Three_Rounds_Once:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Shared_By_Three_Rounds_Once:
  # ADR 003 §3.d.1 (redondeo único, `rounding_notes` del ticket): la suma se compone en `decimal` y
  # se convierte a `money` una sola vez. (1.010,00 + 1.475,00) / 3 = 2.485,00 / 3 = 828,3333… →
  # 828,33. Prorratear hijo a hijo redondearía dos veces (336,67 + 491,67) y daría 828,34: este caso
  # distingue las dos cadenas.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00; $1,475.00]
  assertion result.birth_or_adoption_deduction = $828.33
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Shared_By_Three_Rural:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Shared_By_Three_Rural:
  # Art. 10.3.a) sobre el art. 4.2: tres hijos en un municipio de 5.000 habitantes.
  # (1.420,00 + 2.070,00 + 3.300,00) / 3 = 6.790,00 / 3 = 2.263,3333… → 2.263,33.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.birth_or_adoption_deduction_per_child = [$1,420.00; $2,070.00; $3,300.00]
  assertion result.birth_or_adoption_deduction = $2,263.33
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Shared_By_Four_General:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Shared_By_Four_General:
  # Art. 10.3.a): cuatro hijos de órdenes 1 a 4 en régimen general, 4 cotitulares.
  # (1.010,00 + 1.475,00 + 2.351,00 + 2.351,00) / 4 = 7.187,00 / 4 = 1.796,75, exacto en céntimos.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 4 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00; $1,475.00; $2,351.00; $2,351.00]
  assertion result.birth_or_adoption_deduction = $1,796.75
```

## 10. Incompatibilidad con las ayudas de la Junta (art. 10.3.c)

El art. 10.3.c) hace prevalecer la incompatibilidad sobre el derecho del art. 4.1 a 4.3: en los casos
con ayuda concedida la expectativa es 0,00 y no hay `Conflict`, porque la `catala-metadata` congelada
resuelve la prelación con el campo del hijo (`public_birth_aid_received`) en lugar de con condiciones
negativas (`AGENTS.md` §1.2). En los casos con ayuda **no se aserta la lista** de importes por hijo: la
spec congela el importe del hijo excluido (0,00 por el suelo de ADR 003 §4.1) pero no si la lista
conserva un elemento a cero o lo omite, y esa diferencia no es un hallazgo legal (queda como duda en el
cierre JSON, donde sí importa al ticket de partos múltiples que consume la lista).

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Aid_Single_Child_Only:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Aid_Single_Child_Only:
  # Art. 10.3.c): «En el supuesto de que se hubiera optado por solicitar las mencionadas ayudas … y
  # se hubieran concedido, no se tendrá derecho a la aplicación de estas deducciones». Un solo hijo
  # con Bono Nacimiento concedido: 0,00. Los importes siguen el suelo de $0 de ADR 003 §4.1.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: true }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Aid_Excluded_Child_Leaves_Other_Children:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Aid_Excluded_Child_Leaves_Other_Children:
  # Art. 10.3.c) y Manual de Renta 2025: la incompatibilidad se determina «por cada hijo por quien se
  # perciba», de modo que el hijo con ayuda deja su sumando en 0 y los demás conservan su cuantía:
  # 0,00 (orden 1 con ayuda) + 1.475,00 (orden 2) + 2.351,00 (orden 3) = 3.826,00. Restar en vez de
  # anular daría un total negativo y el suelo por sumando (ADR 003 §4.1) lo impide.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: true }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $3,826.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Aid_Prevails_Over_Disability_Doubling:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Aid_Prevails_Over_Disability_Doubling:
  # Cadena de excepciones del art. 10.3.c) frente al art. 4.3: la incompatibilidad con la ayuda
  # pública prevalece sobre el derecho del art. 4.1 a 4.3, así que un tercer hijo con grado entre
  # 33 % y 65 % y Bono Nacimiento concedido no cobra 4.702,00 sino 0,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: Between33And65 -- died_before_accrual_date: false -- public_birth_aid_received: true }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Aid_All_Children_Excluded:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Aid_All_Children_Excluded:
  # Art. 10.3.c) sobre toda la lista: dos hijos, los dos con ayuda concedida: 0,00 + 0,00 = 0,00, y
  # el prorrateo del art. 10.3.a) no puede hacerlo negativo.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: true }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: true }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $0.00
```

## 11. Hijo fallecido antes de la fecha de devengo (art. 10.2.b y Manual de Renta 2025)

El art. 10.2.b) computa «al hijo nacido o adoptado y a los restantes hijos … que convivan con el
contribuyente en la fecha de devengo»; un hijo fallecido antes de esa fecha no convive y no empuja el
número de orden de los demás, pero el Manual de Renta 2025 y el contrato del campo
`died_before_accrual_date` de la spec congelada le reconocen 1.010 euros. El orden lo entrega el
llamador en `birth_order`, así que el efecto que el módulo puede exhibir es el del importe. La decisión
del fragmento sobre esa duda es literal («deduce siempre 1.010 euros, sin duplicación por
discapacidad»), de modo que el hijo fallecido no cobra ni la cuantía de su orden ni el doble del
art. 4.3.

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Died_Child_Takes_First_Child_Amount:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Died_Child_Takes_First_Child_Amount:
  # Manual de Renta 2025 (contrato del campo `died_before_accrual_date` de la spec congelada y duda
  # D-6 del fragmento): el hijo nacido en el período que fallece antes de la fecha de devengo no se
  # computa para el número de orden pero da derecho a 1.010 euros. Con orden declarado 2 en régimen
  # general y sin discapacidad, la deducción es 1.010,00 y no 1.475,00: la cuantía del primer hijo.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: true -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00]
  assertion result.birth_or_adoption_deduction = $1,010.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Died_And_Living_Children:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Died_And_Living_Children:
  # Art. 4.1 y art. 10.2.b con la regla del Manual: un hijo vivo de orden 1 (1.010,00) y un hijo
  # fallecido antes del devengo (1.010,00) dan 1.010,00 + 1.010,00 = 2.020,00. El fallecido no empuja
  # el orden del vivo hacia 1.475,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: true -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00; $1,010.00]
  assertion result.birth_or_adoption_deduction = $2,020.00
```

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Died_Child_Disability_Does_Not_Double:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Died_Child_Disability_Does_Not_Double:
  # La regla del Manual (duda D-6 del fragmento) es «siempre 1.010 euros, sin duplicación por
  # discapacidad»: un tercer hijo fallecido antes del devengo con grado de discapacidad ≥ 65 %
  # cobra 1.010,00 y no 4.702,00, y tampoco 2.351,00 por su orden.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: AtLeast65 -- died_before_accrual_date: true -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00]
  assertion result.birth_or_adoption_deduction = $1,010.00
```

## 12. Caso combinado

```catala
#[test]
declaration scope Test_CastileAndLeon_W2CL04_Combined_Rural_Disability_Aid_Shared:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction
scope Test_CastileAndLeon_W2CL04_Combined_Rural_Disability_Aid_Shared:
  # Arts. 4.1 a 4.3, 10.2.b) y 10.3: municipio de 5.000 habitantes (rural), tres hijos y dos
  # contribuyentes con derecho. Primer hijo con grado entre 33 % y 65 %: 1.420,00 × 2 = 2.840,00.
  # Segundo hijo sin discapacidad: 2.070,00. Tercer hijo con Bono Nacimiento concedido: 0,00.
  # Suma 2.840,00 + 2.070,00 + 0,00 = 4.910,00; prorrateo 4.910,00 / 2 = 2.455,00.
  definition result.born_or_adopted_children equals [CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: Between33And65 -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }; CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: true }]
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $2,455.00
```
