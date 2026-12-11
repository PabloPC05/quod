> Using Catalonia_widowhood_and_celiac_deductions

# Tests (Oracle) — W2-CT-04 Deducción por viudedad y deducción por enfermedad celiaca (arts. 612-2 y 612-15)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado, no
desde la implementación. Fuentes:

1. Cataluña: `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (BOE-A-2024-6951, commit
   `af00db0c3136bc6b6758ca2cd20807994b70f6c2`), artículos 612-2 y 612-15 completos, con la nota
   «Téngase en cuenta» de la disposición final 8.2 de la Ley 11/2026 sobre la vigencia del 612-15.
2. Normativa estatal solo por referencia a conceptos que el texto catalán nombra (el mínimo por
   descendientes y el mínimo por ascendientes y descendientes del art. 612-15.2): este ticket no
   recalcula ningún importe estatal.

Spec congelada por el Planner (huella
`4bb8f5a6ecccecb24acd164a151f04327c89a1532485f94670061a96e104db1c`).

## 1. Texto fijado y cálculo a mano de cada importe

**Art. 612-2.1** — «Los contribuyentes que queden viudos durante el ejercicio se pueden aplicar una
deducción de **150 euros**. Esta deducción es aplicable en la declaración correspondiente al
ejercicio en que los contribuyentes queden viudos y a **los dos ejercicios inmediatamente
posteriores**.»

**Art. 612-2.2** — «Si la persona contribuyente que queda viuda tiene a su cargo uno o más
descendientes que, de conformidad con la normativa reguladora del impuesto sobre la renta de las
personas físicas, computen al efecto de aplicar el mínimo por descendientes, puede aplicarse una
deducción de **300 euros** en la declaración correspondiente al ejercicio en que queda viuda y en los
dos ejercicios inmediatamente posteriores, siempre que los descendientes mantengan los requisitos
para computar al efecto de aplicar el mínimo citado.»

**Art. 612-15.1** — «Los contribuyentes pueden aplicar una deducción de **250 euros por cada persona
integrante de su unidad familiar que tenga enfermedad celiaca diagnosticada.» **612-15.3** — «Cuando
dos o más contribuyentes tengan derecho a la aplicación de la deducción por enfermedad celiaca
diagnosticada por razón de una misma persona, su importe se distribuirá por partes iguales.»

De ahí salen todas las cuantías del ticket. No hay ninguna otra fuente de importes: el módulo no
aplica porcentajes ni escalas.

| Magnitud | Cálculo a mano desde el BOE | Importe |
| :--- | :--- | ---: |
| Deducción por viudedad, cuantía general | art. 612-2.1: literal | **150,00** |
| Deducción por viudedad, con descendientes que computan | art. 612-2.2: literal (sustituye, no suma) | **300,00** |
| Deducción por celiaquía, por persona | art. 612-15.1: literal | **250,00** |
| Deducción por celiaquía, total familiar | art. 612-15.1: 250,00 × nº de personas con diagnóstico | 250,00 × *m* |
| Deducción por celiaquía, por declarante | art. 612-15.3: (250,00 × *m*) ÷ nº de declarantes con derecho | (250,00 × *m*) ÷ *t* |

Convenciones aplicadas, todas de ADR aceptados o del texto legal:

- **El importe de 300 euros sustituye al de 150, no se acumula.** Los dos apartados del art. 612-2
  describen la misma deducción («se pueden aplicar una deducción de 150 euros» / «puede aplicarse una
  deducción de 300 euros») y el segundo está redactado como supuesto del primero; la spec congelada lo
  refleja con dos internos alternativos (`general_amount` y `with_dependent_descendants_amount`) y no
  con una suma. El caso `..._With_Descendants_Year_0` fija la lectura: 300,00 y no 450,00.
- **La ventana de dos ejercicios manda sobre el importe.** El apartado 2 también se limita «al
  ejercicio en que queda viuda y a los dos ejercicios inmediatamente posteriores», así que quien
  queda viudo con descendientes a cargo en el cuarto ejercicio cobra 0,00 aunque siga teniendo los
  descendientes: `..._With_Descendants_Year_3`.
- **`years_since_widowhood` se cuenta con 0 en el ejercicio de la viudedad**, que es la lectura
  literal de «el ejercicio en que los contribuyentes queden viudos» (cero ejercicios transcurridos) y
  la única coherente con el nombre del campo. La ventana del texto es, por tanto, `0 <= t <= 2`:
  `u = 2` es el segundo ejercicio posterior y sigue dentro; `u + 1 = 3` queda fuera. Es una
  convención de contrato, no una cita del BOE (ver la duda abierta en el cierre JSON): si el llamador
  entregara 1 en el año de la viudedad, la ventana sería `1 <= t <= 3` y los casos de `t = 0` y
  `t = 3` cambiarían de resultado.
- **Un `years_since_widowhood` negativo está fuera del dominio del *scope***: no existe un ejercicio
  anterior a aquel en que se queda viudo. Es una precondición del llamador (ADR 003 §4.4) y no se
  escribe ninguna aserción sobre ella, igual que con el divisor cero de §2.
- **El reparto del art. 612-15.3 se arrastra en `decimal` y se redondea una sola vez** (ADR 003
  §3.c.1 y §3.d.1, `rounding_notes` del ticket). Por eso 250,00 ÷ 3 se calcula como 83,333… y se
  redondea a 83,33 una única vez, y no como 250 ÷ 3 en `money` seguido de otra operación.
- **El redondeo es al céntimo más próximo con la mitad al alza** (§3.d del ADR 003), de modo que un
  cociente con tercera cifra decimal ≥ 5 sube: 500 ÷ 3 = 166,666… → 166,67.
- **La celiaquía del propio contribuyente cuenta.** El art. 612-15.2 incluye al contribuyente en la
  unidad familiar a estos efectos, así que `celiac_family_members = 1` es el caso «lo tiene el propio
  declarante» y `= 0` es el caso «no lo tiene nadie de la unidad familiar».
- **La vigencia prevalece sobre la cuantía** (ADR 005 §10): con `celiac_deduction_in_force = false`
  la deducción es 0,00 aunque haya personas celiacas, y esa nulidad se distingue en la entrada de la
  del caso sin personas celiacas. Los tres casos de vigencia de §4 cubren las dos nulidades.

## 2. Fronteras y clases de entrada del ticket

El ticket declara **un solo umbral**, «dos ejercicios» (`boundary_thresholds`), y **una sola clase de
entrada**, `zero_divisor`. Los tres importes (150, 300 y 250) son cuantías fijas (`fixed_amounts`) y no
umbrales: el BOE no condiciona ninguna de ellas a una base, una renta o una cuantía, así que los tres
puntos `u − 0,01`, `u` y `u + 0,01` **no existen** en este ticket y no se inventan. La frontera del
único umbral se recorre en los dos sentidos del eje de años:

| Punto del umbral «dos ejercicios» | `years_since_widowhood` | ¿Dentro de la ventana? |
| :--- | ---: | :--- |
| Ejercicio de la viudedad (extremo inferior cerrado) | 0 | sí |
| `u − 1` | 1 | sí |
| `u` (segundo ejercicio posterior) | 2 | sí |
| `u + 1` | 3 | no |
| Holgado por arriba | 9 | no |

Cada punto se prueba con las **dos** ramas del art. 612-2 (con y sin descendientes que computan),
porque el apartado 2 tiene su propia ventana y su propio importe.

`zero_divisor`: el único divisor del ticket es `taxpayers_sharing_deduction` (art. 612-15.3) y la
`catala-metadata` congelada declara la precondición «>= 1». El literal del cero se fija una sola vez,
en §2, para que se vea exactamente qué valor recibe el módulo, y **no se escribe ningún `#[test]`
sobre él**: con cero declarantes con derecho por la misma persona no hay reparto que practicar, el
supuesto está fuera del dominio del *scope* (ADR 003 §4.4) y el texto no lo regula. El eje que sí se
recorre es el del divisor válido (1, 2, 3, 4 y 7 en §4).

Las otras tres clases de entrada **no las declara el ticket** y aquí queda dicho por qué: no hay
`negative_money` porque ninguno de los dos *scopes* recibe un importe (solo dos enteros y dos
booleanos, y los dos importes de salida son positivos o nulos por construcción); no hay
`empty_and_singleton_list` porque la spec congelada no tiene listas; y no hay `boundary_dates` porque
ningún *scope* recibe una fecha: la ventana de la viudedad llega ya resuelta como un entero de años
transcurridos, que es justo lo que evita modelar el devengo y sus fines de mes en este módulo.

```catala
declaration scope Catalonia_Oracle_Divisor_Celiacos_Cero:
  output taxpayers_sharing_deduction content integer
```
```catala
scope Catalonia_Oracle_Divisor_Celiacos_Cero:
  # Art. 612-15.3: el divisor es el número de contribuyentes con derecho «por razón de una misma
  # persona». Cero está fuera de la precondición del scope (>= 1): sin declarantes con derecho no
  # hay reparto que practicar y el texto no regula el caso. Se deja el literal, sin #[test].
  definition taxpayers_sharing_deduction equals 0
```

## 3. Art. 612-2 — deducción por viudedad

### 3.1 Cuantía general de 150 euros en los tres ejercicios con derecho

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_2_Widow_Year_0_General:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_Oracle_Catalonia_Art612_2_Widow_Year_0_General:
  # Extremo inferior cerrado de la ventana: el propio ejercicio de la viudedad (t = 0).
  # Art. 612-2.1: 150 euros, sin descendientes que computen → 150,00.
  definition result.years_since_widowhood equals 0
  definition result.dependent_descendants_computing_for_allowance equals false
  assertion result.widowhood_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_2_Widow_Year_1_General:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_Oracle_Catalonia_Art612_2_Widow_Year_1_General:
  # u − 1 del umbral «dos ejercicios»: primer ejercicio inmediatamente posterior.
  # Art. 612-2.1 sigue aplicando la cuantía general → 150,00.
  definition result.years_since_widowhood equals 1
  definition result.dependent_descendants_computing_for_allowance equals false
  assertion result.widowhood_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_2_Widow_Year_2_General:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_Oracle_Catalonia_Art612_2_Widow_Year_2_General:
  # u del umbral: segundo ejercicio inmediatamente posterior, el último que el texto incluye
  # («a los dos ejercicios inmediatamente posteriores») → 150,00.
  definition result.years_since_widowhood equals 2
  definition result.dependent_descendants_computing_for_allowance equals false
  assertion result.widowhood_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_2_Widow_Year_3_General:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_Oracle_Catalonia_Art612_2_Widow_Year_3_General:
  # u + 1 del umbral: tercer ejercicio posterior, ya fuera de la ventana del art. 612-2.1.
  # El texto no concede deducción en ese ejercicio → 0,00.
  definition result.years_since_widowhood equals 3
  definition result.dependent_descendants_computing_for_allowance equals false
  assertion result.widowhood_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_2_Widow_Year_9_General:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_Oracle_Catalonia_Art612_2_Widow_Year_9_General:
  # Valor holgado por arriba del umbral: nueve ejercicios después de la viudedad. Nada que
  # aplicar → 0,00.
  definition result.years_since_widowhood equals 9
  definition result.dependent_descendants_computing_for_allowance equals false
  assertion result.widowhood_deduction = $0.00
```

### 3.2 Cuantía de 300 euros con descendientes que computan

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_2_Widow_Year_0_With_Descendants:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_Oracle_Catalonia_Art612_2_Widow_Year_0_With_Descendants:
  # Art. 612-2.2 en el ejercicio de la viudedad (t = 0). El apartado 2 sustituye la cuantía
  # del apartado 1: 300,00, no 150,00 + 300,00 = 450,00.
  definition result.years_since_widowhood equals 0
  definition result.dependent_descendants_computing_for_allowance equals true
  assertion result.widowhood_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_2_Widow_Year_1_With_Descendants:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_Oracle_Catalonia_Art612_2_Widow_Year_1_With_Descendants:
  # u − 1 de la ventana con descendientes: primer ejercicio posterior (t = 1). Mismos 300,00.
  definition result.years_since_widowhood equals 1
  definition result.dependent_descendants_computing_for_allowance equals true
  assertion result.widowhood_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_2_Widow_Year_2_With_Descendants:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_Oracle_Catalonia_Art612_2_Widow_Year_2_With_Descendants:
  # u de la ventana con descendientes: el apartado 2 concede los 300 euros también en el
  # segundo ejercicio posterior → 300,00.
  definition result.years_since_widowhood equals 2
  definition result.dependent_descendants_computing_for_allowance equals true
  assertion result.widowhood_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_2_Widow_Year_3_With_Descendants:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_Oracle_Catalonia_Art612_2_Widow_Year_3_With_Descendants:
  # u + 1 con descendientes: el apartado 2 limita los 300 euros «al ejercicio en que queda
  # viuda y a los dos ejercicios inmediatamente posteriores», así que en t = 3 no hay
  # deducción aunque los descendientes sigan computando → 0,00.
  definition result.years_since_widowhood equals 3
  definition result.dependent_descendants_computing_for_allowance equals true
  assertion result.widowhood_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_2_Widow_Year_9_With_Descendants:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaWidowhoodDeduction
scope Test_Oracle_Catalonia_Art612_2_Widow_Year_9_With_Descendants:
  # Holgado por arriba con descendientes a cargo: la ventana manda sobre el importe → 0,00.
  definition result.years_since_widowhood equals 9
  definition result.dependent_descendants_computing_for_allowance equals true
  assertion result.widowhood_deduction = $0.00
```

## 4. Art. 612-15 — deducción por enfermedad celiaca

### 4.1 Cuantía por persona, sin reparto

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_One_Person_Single_Taxpayer:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_One_Person_Single_Taxpayer:
  # Art. 612-15.1 con un único declarante: una persona celiaca (el propio contribuyente,
  # art. 612-15.2). 250,00 × 1 = 250,00; 250,00 ÷ 1 = 250,00 → 250,00.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_Two_Persons_Single_Taxpayer:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_Two_Persons_Single_Taxpayer:
  # «250 euros por cada persona»: dos personas celiacas → 250,00 × 2 = 500,00; ÷ 1 = 500,00.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_Three_Persons_Single_Taxpayer:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_Three_Persons_Single_Taxpayer:
  # Tres personas celiacas: 250,00 × 3 = 750,00; ÷ 1 = 750,00.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 3
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_Five_Persons_Single_Taxpayer:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_Five_Persons_Single_Taxpayer:
  # Cinco personas celiacas: 250,00 × 5 = 1.250,00; ÷ 1 = 1.250,00.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $1,250.00
```

### 4.2 Reparto por partes iguales del art. 612-15.3

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_One_Person_Two_Taxpayers:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_One_Person_Two_Taxpayers:
  # Una persona celiaca con dos declarantes con derecho por ella: 250,00 × 1 ÷ 2 = 125,00
  # exactos (caso de control de las rounding_notes del ticket).
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.celiac_deduction = $125.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_Two_Persons_Two_Taxpayers:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_Two_Persons_Two_Taxpayers:
  # Dos personas celiacas con dos declarantes con derecho por cada una:
  # 250,00 × 2 = 500,00; 500,00 ÷ 2 = 250,00.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.celiac_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_One_Person_Three_Taxpayers:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_One_Person_Three_Taxpayers:
  # 250,00 × 1 ÷ 3 = 83,333… → un solo redondeo al céntimo más próximo → 83,33
  # (caso de control de las rounding_notes del ticket).
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_deduction = $83.33
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_Two_Persons_Three_Taxpayers:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_Two_Persons_Three_Taxpayers:
  # 250,00 × 2 = 500,00; 500,00 ÷ 3 = 166,666… → 166,67 (la tercera cifra decimal es 6, sube).
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_deduction = $166.67
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_Three_Persons_Four_Taxpayers:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_Three_Persons_Four_Taxpayers:
  # 250,00 × 3 = 750,00; 750,00 ÷ 4 = 187,50 exactos → 187,50.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 3
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.celiac_deduction = $187.50
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_One_Person_Four_Taxpayers:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_One_Person_Four_Taxpayers:
  # 250,00 × 1 ÷ 4 = 62,50 exactos → 62,50.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.celiac_deduction = $62.50
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_One_Person_Seven_Taxpayers:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_One_Person_Seven_Taxpayers:
  # 250,00 × 1 ÷ 7 = 35,714285… → 35,71 (tercera cifra decimal 4, no sube).
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.celiac_deduction = $35.71
```

### 4.3 Nulidad por falta de personas celiacas

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_No_Person_Single_Taxpayer:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_No_Person_Single_Taxpayer:
  # Ninguna persona de la unidad familiar con diagnóstico: 250,00 × 0 = 0,00; ÷ 1 = 0,00.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_No_Person_Three_Taxpayers:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_No_Person_Three_Taxpayers:
  # Ninguna persona celiaca con el máximo reparto del ticket: 250,00 × 0 = 0,00;
  # 0,00 ÷ 3 = 0,00. El cero del total no cambia nada del reparto.
  definition result.celiac_deduction_in_force equals true
  definition result.celiac_family_members equals 0
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_deduction = $0.00
```

### 4.4 Nulidad por vigencia (ADR 005 §10)

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_Not_In_Force_Two_Persons:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_Not_In_Force_Two_Persons:
  # Disposición final 8.2 de la Ley 11/2026: si el Gobierno aprueba el sistema de ayudas
  # antes del 31-12-2026, el art. 612-15 no entra en vigor. Con dos personas celiacas el
  # importe que la vigencia anula es el de 500,00 → 0,00, no 500,00.
  definition result.celiac_deduction_in_force equals false
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_Not_In_Force_No_Person:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_Not_In_Force_No_Person:
  # Las dos nulidades a la vez (sin vigencia y sin personas celiacas) dan el mismo 0,00 que
  # las dos ramas de §4.3 y §4.4 por separado: por eso el hecho de vigencia viaja en la
  # entrada y la nulidad se distingue ahí, no en el importe.
  definition result.celiac_deduction_in_force equals false
  definition result.celiac_family_members equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_15_Not_In_Force_Four_Persons_Two_Taxpayers:
  output result scope Catalonia_widowhood_and_celiac_deductions.CataloniaCeliacDeduction
scope Test_Oracle_Catalonia_Art612_15_Not_In_Force_Four_Persons_Two_Taxpayers:
  # Sin vigencia con la cuantía más alta del ticket y con reparto: 250,00 × 4 = 1.000,00;
  # 1.000,00 ÷ 2 = 500,00, que la condición de vigencia deja en 0,00.
  definition result.celiac_deduction_in_force equals false
  definition result.celiac_family_members equals 4
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.celiac_deduction = $0.00
```

## 5. Escala autonómica del art. 611-1: coherencia de la columna «Cuota íntegra»

Este ticket no modela la escala —es `Catalonia_scale` (W2-CT-01) y ninguno de los dos *scopes*
anteriores la consume: las dos deducciones son importes fijos de la cuota íntegra autonómica—, así
que no se escribe ninguna aserción sobre un módulo ajeno. La columna «Cuota íntegra» del cuadro del
BOE sí queda comprobada a mano, fila a fila, contra el «Resto base liquidable» y el tipo de la misma
fila:

| Base liquidable hasta | Cuota íntegra del BOE | Cálculo de la cuota acumulada | Resto hasta | Tipo |
| ---: | ---: | :--- | ---: | ---: |
| 0,00 | 0,00 | arranque de la tabla | 12.500,00 | 9,50 % |
| 12.500,00 | 1.187,50 | 12.500,00 × 9,50 % = 1.187,50 | 9.500,00 | 12,50 % |
| 22.000,00 | 2.375,00 | 1.187,50 + 9.500,00 × 12,50 % = 1.187,50 + 1.187,50 | 11.000,00 | 16,00 % |
| 33.000,00 | 4.135,00 | 2.375,00 + 11.000,00 × 16,00 % = 2.375,00 + 1.760,00 | 20.000,00 | 19,00 % |
| 53.000,00 | 7.935,00 | 4.135,00 + 20.000,00 × 19,00 % = 4.135,00 + 3.800,00 | 37.000,00 | 21,50 % |
| 90.000,00 | 15.890,00 | 7.935,00 + 37.000,00 × 21,50 % = 7.935,00 + 7.955,00 | 30.000,00 | 23,50 % |
| 120.000,00 | 22.940,00 | 15.890,00 + 30.000,00 × 23,50 % = 15.890,00 + 7.050,00 | 55.000,00 | 24,50 % |
| 175.000,00 | 36.415,00 | 22.940,00 + 55.000,00 × 24,50 % = 22.940,00 + 13.475,00 | «En adelante» | 25,50 % |

Las siete filas cuadran al céntimo y cada «Base liquidable Hasta» es la anterior más su «Resto base
liquidable» (12.500 + 9.500 = 22.000; 22.000 + 11.000 = 33.000; 33.000 + 20.000 = 53.000;
53.000 + 37.000 = 90.000; 90.000 + 30.000 = 120.000; 120.000 + 55.000 = 175.000). De ahí que el límite
de cada tramo pertenezca al tramo inferior (ADR 003 §1.2): si se gravara a la vez en los dos, la
columna «Cuota íntegra» no cerraría. Ninguna magnitud de este ticket depende de esa escala.
