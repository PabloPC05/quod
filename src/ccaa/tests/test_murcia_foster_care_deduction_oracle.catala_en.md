> Using Murcia_foster_care_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-MU-13 Deducción por acogimiento no remunerado de mayores de 65 años y/o personas con discapacidad

Casos del **Oracle ciego** del art. 1.Doce de la Región de Murcia. Cada valor esperado está
calculado a mano desde el texto legal fijado y desde la `catala-metadata` congelada por el Planner
en `docs/wave2_backlog/murcia.json` (huella
`525423d8752bbe5535cc4c94a717d88c2575d769e896b980adf9d085cc10bc49`). No se ha leído el módulo del
Coder ni sus tests: si un caso falla, el hallazgo es que el módulo (o la spec congelada) no
reproduce el BOE, y se escala con el cierre JSON del ticket, sin retocar el caso.

Norma fijada: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (BOE-A-2011-10542, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), artículo **1.Doce**, líneas 421-430.

## 0. Texto del artículo (cita literal)

```text
Doce. Deducción por acogimiento no remunerado de mayores de sesenta y cinco años y/o personas con discapacidad.

1\. Los contribuyentes podrán deducir 600 euros por cada persona mayor de sesenta y cinco años o con discapacidad igual o superior al 33 por 100, que conviva con el contribuyente durante más de ciento ochenta y tres días al año en régimen de acogimiento sin contraprestación, cuando no diera lugar a la obtención de ayudas o subvenciones de la Comunidad de Autónoma de la Región de Murcia.

2\. No se podrá practicar la presente deducción en el supuesto de acogimiento de mayores de sesenta y cinco años, cuando el acogido esté ligado al contribuyente por un vínculo de parentesco de consanguinidad o de afinidad de grado igual o inferior al cuarto.

3\. Cuando la persona acogida genere el derecho a la deducción para más de un contribuyente simultáneamente, el importe de la misma se prorrateará por partes iguales en la declaración de cada uno de ellos si optaran por tributación individual.

El contribuyente que desee gozar de la deducción deberá obtener certificado expedido por el órgano competente de la Administración regional acreditativo de que ni el contribuyente ni la persona acogida, han recibido ayudas de la Comunidad de Murcia vinculadas al acogimiento, y acreditar la convivencia en el domicilio de las personas acogidas mediante el correspondiente certificado de empadronamiento.
```

## 1. Reglas de traducción aplicadas (ADR 003)

| Fórmula del BOE | Operador | Fuente |
| :--- | :--- | :--- |
| «durante más de ciento ochenta y tres días al año» (art. 1.Doce.1) | `cohabitation_days > 183` | ADR 003 §1.1, fila «más de U»: el valor exacto queda fuera |
| «mayor de sesenta y cinco años» (arts. 1.Doce.1 y 1.Doce.2) | `age >= 65` | ADR 003 §1.1 y §1.3, fila «mayor de N años»: `completed_age >= N` (integra el ADR 002) |
| «discapacidad igual o superior al 33 por 100» (art. 1.Doce.1) | `disability_level` distinto de `None` | `Fiscal_types.DisabilityLevel` (`None` / `Between33And65` / `AtLeast65`) |
| «cuando no diera lugar a la obtención de ayudas o subvenciones» (art. 1.Doce.1) | `received_regional_subsidies = false` | hecho acreditado que entrega el llamador |
| «vínculo de parentesco de consanguinidad o de afinidad de grado igual o inferior al cuarto» (art. 1.Doce.2) | `fourth_degree_or_closer_kinship = false` | hecho acreditado que entrega el llamador (el dato de grado llega ya resuelto) |
| prorrateo «por partes iguales» (art. 1.Doce.3) | `$600.00 ÷ Integer.max of (taxpayers_sharing_deduction, 1)`, en `decimal` y una sola conversión a `money` | ADR 003 §3.c.1 y §3.d.1; `rounding_notes` del ticket; divisor blindado por §3.e.2 |
| suelo de la deducción en `$0` (ADR 003 §4.1) | ningún camino devuelve un importe negativo | regla de las deducciones en cuota |

Consecuencias que se usan en las cuentas:

1. **183 días exactos no dan derecho**; **184 sí** («más de»).
2. **65 años exactos sí dan derecho** (ADR 003 §1.3: «mayor de N años» → `age >= 65`). Los 64
   quedan fuera si no hay discapacidad. La misma convención arrastra el umbral al art. 1.Doce.2: la
   exclusión por parentesco alcanza también a quien tiene exactamente 65 años.
3. **«Igual o superior al 33 por 100»** es `>= 33 %`: los dos grados no nulos de
   `Fiscal_types.DisabilityLevel` cumplen y `None` no. No hay frontera de un céntimo que tantear
   porque el grado llega como enumeración, no como porcentaje.
4. **Art. 1.Doce.2 solo alcanza al supuesto «de mayores de sesenta y cinco años»**: una persona con
   discapacidad **menor de 65 años** ligada por parentesco de cuarto grado o inferior **sí** genera
   derecho. Si concurren las dos ramas (mayor de 65 **y** discapacidad), prevalece la exclusión,
   porque el supuesto excluido es el «de mayores de sesenta y cinco años» sin distinguir la rama por
   la que se entró.
5. **Un solo redondeo por resultado**: cada cuantía se divide en `decimal`, los cocientes se suman
   en `decimal` y el total se convierte a `money` una única vez (ADR 003 §3.c.1 y §3.d.1; la
   metadata congelada lo declara en `internal amount_per_person content list of decimal`). Redondear
   cada cuota por separado y sumar céntimos es la alternativa prohibida, y hay tres casos que la
   discriminan: 2 personas entre 7 dan 171,43 frente a 171,42; 3 entre 7 dan 257,14 frente a 257,13;
   4 entre 7 dan 342,86 frente a 342,84.
6. **Divisor a salvo de cero**: `taxpayers_sharing_deduction` a `0` o a un negativo se comporta como
   `1` (`Integer.max of (n, 1)`), y la deducción es la íntegra (ADR 003 §3.e.2, regla dura del
   contrato). El art. 1.Doce.3 solo tiene sentido con dos o más contribuyentes, así que el `1` es
   también el valor que la ley supone en el caso ordinario.
7. **Escala autonómica: no aplica.** Este ticket no modela tipos de gravamen ni tramos de escala
   (art. 1.Doce es una deducción de cuota de importe fijo), así que la comprobación genérica de la
   columna «cuota íntegra» del cuadro del BOE no tiene aquí objeto.
8. **El párrafo segundo del art. 1.Doce.3** (certificado del órgano regional y certificado de
   empadronamiento) es una precondición documental del llamador: la interfaz congelada no la recibe
   como dato, así que no hay caso que la pruebe y este fichero no la reconstruye (ADR 003 §4.2).

## 2. Cuentas a mano

### 2.1 Cuantía por persona (art. 1.Doce.1)

La cuantía legal es única: **600,00 euros** por cada persona que computa.

| Personas que computan | Cadena exacta en `decimal` | `money` |
| ---: | :--- | ---: |
| 0 | 0 | $0.00 |
| 1 | 600,00 | $600.00 |
| 2 | 600,00 × 2 = 1.200,00 | $1,200.00 |
| 3 | 600,00 × 3 = 1.800,00 | $1,800.00 |

### 2.2 Prorrateo por contribuyentes (art. 1.Doce.3)

| Personas | `n` cada una | Cadena exacta | Un solo redondeo (esperado) | Redondeo por persona (prohibido) |
| ---: | :--- | :--- | ---: | ---: |
| 1 | 1 | 600,00 ÷ 1 | $600.00 | $600.00 |
| 1 | 2 | 600,00 ÷ 2 = 300,00 | $300.00 | $300.00 |
| 1 | 3 | 600,00 ÷ 3 = 200,00 | $200.00 | $200.00 |
| 1 | 4 | 600,00 ÷ 4 = 150,00 | $150.00 | $150.00 |
| 1 | 5 | 600,00 ÷ 5 = 120,00 | $120.00 | $120.00 |
| 1 | 6 | 600,00 ÷ 6 = 100,00 | $100.00 | $100.00 |
| 1 | 7 | 600,00 ÷ 7 = 85,714285… | $85.71 | $85.71 |
| 1 | 8 | 600,00 ÷ 8 = 75,00 | $75.00 | $75.00 |
| 1 | 12 | 600,00 ÷ 12 = 50,00 | $50.00 | $50.00 |
| 1 | 1.000 | 600,00 ÷ 1.000 = 0,60 | $0.60 | $0.60 |
| 1 | 60.000 | 600,00 ÷ 60.000 = 0,01 | $0.01 | $0.01 |
| 1 | 200.000 | 600,00 ÷ 200.000 = 0,003 | $0.00 | $0.00 |
| 2 | 7 y 7 | 1.200,00 ÷ 7 = 171,428571… | **$171.43** | $171.42 |
| 3 | 7, 7 y 7 | 1.800,00 ÷ 7 = 257,142857… | **$257.14** | $257.13 |
| 4 | 7, 7, 7 y 7 | 2.400,00 ÷ 7 = 342,857142… | **$342.86** | $342.84 |
| 2 | 3 y 3 | 1.200,00 ÷ 3 = 400,00 | $400.00 | $400.00 |
| 2 | 2 y 1 | 300,00 + 600,00 | $900.00 | $900.00 |
| 3 | 1, 2 y 4 | 600,00 + 300,00 + 150,00 | $1,050.00 | $1,050.00 |

Las filas marcadas en negrita son los discriminadores de redondeo: sumar los cocientes exactos y
redondear una sola vez da un céntimo más que redondear cada cuota. `$0.01` y `$0.00` son la frontera
inferior del importe deducible: con un divisor lo bastante grande la cuota desaparece, nunca se
vuelve negativa: `$0.00` es el suelo y `$0.01` el primer céntimo alcanzable.

### 2.3 Personas que computan (arts. 1.Doce.1 y 1.Doce.2) — cadena de excepciones

1. **Regla general del art. 1.Doce.1**: computa la persona con `cohabitation_days > 183`, que no
   reciba ayudas ni subvenciones de la Comunidad Autónoma de la Región de Murcia
   (`received_regional_subsidies = false`) y que sea mayor de 65 años (`age >= 65`) **o** tenga
   discapacidad igual o superior al 33 % (`disability_level` distinto de `None`).
2. **Excepción del art. 1.Doce.2**, que prevalece sobre la regla general para el supuesto de mayores:
   si el acogido tiene 65 años o más y está ligado al contribuyente por consanguinidad o afinidad de
   grado igual o inferior al cuarto (`fourth_degree_or_closer_kinship = true`), no hay deducción
   aunque cumpla todo lo demás, incluso si además tiene discapacidad.
3. **No hay una tercera excepción en este artículo**: el art. 1.Doce no tiene límite de base
   imponible (a diferencia de otras deducciones autonómicas), así que no se recibe ni se prueba.

Una persona que no computa **no consume cuantía**: si la lista trae primero una persona excluida y
después una que cumple, el total es el importe íntegro de la que cumple, sin restar ni compensar.

## 3. Fronteras y clases de entrada cubiertas

| Frontera del ticket | `u-1` (o el grado inferior) | `u` | `u+1` (o el grado superior) |
| :--- | :--- | :--- | :--- |
| 183 días (art. 1.Doce.1) | 182 días → fuera | 183 días → fuera | 184 días → dentro |
| 65 años (arts. 1.Doce.1 y 1.Doce.2) | 64 años sin discapacidad → fuera | 65 años → dentro | 66 años → dentro |
| 33 % de discapacidad (art. 1.Doce.1) | `None` → fuera | `Between33And65` → dentro | `AtLeast65` → dentro |
| 0 días de convivencia | 0 días → fuera | — | — |
| importe 0 / primer céntimo | $0.00 en toda exclusión | — | $0.01 con divisor 60.000 |

El ticket **no declara umbrales en dinero** (`boundary_thresholds` son «65 años», «33 %» y «183
días»), así que la pareja `u-0.01` / `u+0.01` de importe no existe aquí: el único importe del
artículo es la cuantía fija de 600,00, cuya frontera propia es el prorrateo (§2.2) y cuyo suelo es
`$0.00`, probado en cada caso de exclusión.

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `zero_divisor` | `taxpayers_sharing_deduction = 0` (y un negativo literal) sobre la persona acogida: el divisor se blinda con `Integer.max of (n, 1)` y la deducción es la íntegra, 600,00 |
| `empty_and_singleton_list` | lista vacía (sin personas acogidas → `$0.00`) y listas de un solo elemento (todo el resto del fichero) |
| `negative_money` | no hay ningún `input` de importe en la interfaz congelada (edad, días, grado, booleanos y contadores); la clase se documenta con el suelo de la deducción y con un divisor negativo, que no puede producir un importe negativo |
| `boundary_dates` (no declarada por el ticket) | el artículo no recibe fechas: el llamador ya cuenta los días de convivencia, así que no hay fin de mes ni 29 de febrero que probar |

## 4. Casos — frontera de 183 días (art. 1.Doce.1)

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Empty_List:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Empty_List:
  # empty_and_singleton_list: sin personas acogidas no hay deducción («600 euros por cada persona»,
  # art. 1.Doce.1). La suma de una lista vacía es 0,00 y el suelo no altera nada.
  definition result.fostered_persons equals []
  assertion result.unpaid_foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Days_Zero:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Days_Zero:
  # Frontera inferior del cómputo de días: 0 días de convivencia no llega a «más de ciento ochenta
  # y tres días al año». Persona de 70 años sin discapacidad → $0.00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 0 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Days_182:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Days_182:
  # u-1 del umbral de 183 días: no se cumple «más de ciento ochenta y tres días» → $0.00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 182 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Days_183:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Days_183:
  # u del umbral de días: 183 exactos quedan fuera («más de», ADR 003 §1.1). $0.00, no 600,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 183 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Days_184:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Days_184:
  # u+1 del umbral de días: 184 días cumplen. Lista de un solo elemento (singleton) → 600,00 ÷ 1.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 184 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Days_365:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Days_365:
  # Convivencia todo el año: 365 días superan los 183 con holgura. No hay tope por exceso de días
  # (el art. 1.Doce.1 no escala con los días) → 600,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $600.00
```

## 5. Casos — frontera de 65 años (arts. 1.Doce.1 y 1.Doce.2)

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Age_Zero:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Age_Zero:
  # Una persona acogida de 0 años, sin discapacidad, no es «mayor de sesenta y cinco años» → $0.00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 0 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Age_64:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Age_64:
  # u-1 del umbral de edad: 64 años sin discapacidad quedan fuera de «mayor de sesenta y cinco
  # años» → $0.00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 64 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Age_65:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Age_65:
  # u del umbral de edad: la convención del proyecto para «mayor de N años» es `age >= N`
  # (ADR 003 §1.3, que integra el ADR 002), así que 65 años exactos SÍ dan derecho → 600,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 65 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Age_66:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Age_66:
  # u+1 del umbral de edad: 66 años, sin discapacidad → 600,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 66 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $600.00
```

## 6. Casos — frontera del 33 por 100 de discapacidad (art. 1.Doce.1)

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Disability_None_Age_40:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Disability_None_Age_40:
  # u-1 del umbral del 33 %: `None` es «sin discapacidad acreditada». Persona de 40 años que no
  # llega a la rama de edad → fuera de la regla general del art. 1.Doce.1 → $0.00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 40 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Disability_Between33And65_Age_40:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Disability_Between33And65_Age_40:
  # u del umbral del 33 %: `Between33And65` es «discapacidad igual o superior al 33 por 100».
  # Persona de 40 años: no entra por edad, entra por discapacidad → 600,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 40 -- disability_level: Between33And65 -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Disability_AtLeast65_Age_50:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Disability_AtLeast65_Age_50:
  # u+1 del umbral del 33 %: `AtLeast65` también supera el 33 % y da derecho con 50 años → 600,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 50 -- disability_level: AtLeast65 -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Disability_Between33And65_Age_64:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Disability_Between33And65_Age_64:
  # Las dos ramas del art. 1.Doce.1 son alternativas («o»): con 64 años (no es mayor de 65) pero
  # discapacidad del 33 % sí hay derecho → 600,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 64 -- disability_level: Between33And65 -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $600.00
```

## 7. Casos — excepción del art. 1.Doce.2 (parentesco de grado igual o inferior al cuarto)

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Kinship_Age_66:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Kinship_Age_66:
  # Art. 1.Doce.2: persona de 66 años ligada por consanguinidad o afinidad de grado igual o inferior
  # al cuarto → la deducción no se puede practicar aunque cumpla el art. 1.Doce.1 → $0.00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 66 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: true -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Kinship_Age_65:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Kinship_Age_65:
  # La misma convención de edad del ADR 003 §1.3 arrastra el umbral al art. 1.Doce.2: 65 años ya
  # es «mayor de sesenta y cinco años», así que con parentesco de cuarto grado la deducción es $0.00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 65 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: true -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Kinship_Age_66_No_Kinship:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Kinship_Age_66_No_Kinship:
  # Contraste del caso anterior: 66 años SIN parentesco de grado igual o inferior al cuarto
  # (`fourth_degree_or_closer_kinship = false`, es decir quinto grado o ninguno) → 600,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 66 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Kinship_Under_65_Admitted:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Kinship_Under_65_Admitted:
  # El art. 1.Doce.2 solo excluye «en el supuesto de acogimiento de mayores de sesenta y cinco
  # años»: persona de 40 años con discapacidad del 33 % ligada en tercer grado SÍ da derecho → 600,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 40 -- disability_level: Between33And65 -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: true -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Kinship_Both_Branches_Excluded:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Kinship_Both_Branches_Excluded:
  # Concurrencia de la rama de edad y la de discapacidad: 70 años, discapacidad ≥ 65 % y parentesco
  # de primer grado. El art. 1.Doce.2 excluye el supuesto «de mayores de sesenta y cinco años» sin
  # distinguir por qué rama se entró → $0.00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: AtLeast65 -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: true -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $0.00
```

## 8. Casos — requisito de ausencia de ayudas o subvenciones (art. 1.Doce.1)

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Regional_Subsidies_Received:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Regional_Subsidies_Received:
  # Art. 1.Doce.1, último requisito: la deducción procede «cuando no diera lugar a la obtención de
  # ayudas o subvenciones de la Comunidad de Autónoma de la Región de Murcia». Con ayudas → $0.00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: true -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Regional_Subsidies_Received_Finally_184:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Regional_Subsidies_Received_Finally_184:
  # Con ayudas regionales la persona no computa aunque cumpla el resto de requisitos (65 años,
  # 184 días, sin parentesco): el requisito del art. 1.Doce.1 es copulativo → $0.00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 65 -- disability_level: AtLeast65 -- cohabitation_days: 184 -- received_regional_subsidies: true -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 2 }]
  assertion result.unpaid_foster_care_deduction = $0.00
```

## 9. Casos — prorrateo del art. 1.Doce.3

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Sharing_2:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Sharing_2:
  # Art. 1.Doce.3: dos contribuyentes con derecho simultáneamente y tributación individual.
  # 600,00 ÷ 2 = 300,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 2 }]
  assertion result.unpaid_foster_care_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Sharing_3:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Sharing_3:
  # 600,00 ÷ 3 = 200,00. El texto no limita el reparto a dos contribuyentes.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 3 }]
  assertion result.unpaid_foster_care_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Sharing_4:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Sharing_4:
  # 600,00 ÷ 4 = 150,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 4 }]
  assertion result.unpaid_foster_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Sharing_5:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Sharing_5:
  # 600,00 ÷ 5 = 120,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 5 }]
  assertion result.unpaid_foster_care_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Sharing_6:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Sharing_6:
  # 600,00 ÷ 6 = 100,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 6 }]
  assertion result.unpaid_foster_care_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Sharing_7:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Sharing_7:
  # 600,00 ÷ 7 = 85,7142857… → 85,71 (una sola conversión a `money`, céntimo más próximo).
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 7 }]
  assertion result.unpaid_foster_care_deduction = $85.71
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Sharing_8:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Sharing_8:
  # 600,00 ÷ 8 = 75,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 8 }]
  assertion result.unpaid_foster_care_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Sharing_12:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Sharing_12:
  # 600,00 ÷ 12 = 50,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 12 }]
  assertion result.unpaid_foster_care_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Sharing_1000:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Sharing_1000:
  # 600,00 ÷ 1.000 = 0,60. El texto no acota el número de contribuyentes con derecho, así que el
  # divisor puede dejar la cuota por debajo del euro.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1000 }]
  assertion result.unpaid_foster_care_deduction = $0.60
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_First_Cent_Sharing_60000:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_First_Cent_Sharing_60000:
  # Frontera inferior del importe: 600,00 ÷ 60.000 = 0,01 exacto → $0.01, el primer céntimo que la
  # deducción puede devolver (por debajo, el importe es $0.00 y nunca negativo).
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 60000 }]
  assertion result.unpaid_foster_care_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Below_First_Cent_Sharing_200000:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Below_First_Cent_Sharing_200000:
  # 600,00 ÷ 200.000 = 0,003, menos de medio céntimo → $0.00 (nunca un céntimo negativo).
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 200000 }]
  assertion result.unpaid_foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Two_Persons:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Two_Persons:
  # «600 euros por cada persona»: dos personas que computan, un contribuyente.
  # 600,00 × 2 = 1.200,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 50 -- disability_level: AtLeast65 -- cohabitation_days: 184 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Three_Persons:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Three_Persons:
  # Tres personas que computan (la tercera entra por discapacidad con 30 años, no por edad):
  # 600,00 × 3 = 1.800,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 66 -- disability_level: None -- cohabitation_days: 200 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 30 -- disability_level: Between33And65 -- cohabitation_days: 184 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Two_Persons_Sharing_7:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Two_Persons_Sharing_7:
  # Discriminador de redondeo del art. 1.Doce.3: 2 × 600,00 ÷ 7 = 171,428571… → $171.43. El
  # redondeo por persona daría 85,71 + 85,71 = 171,42 (ADR 003 §3.c.1: prohibido).
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 7 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 68 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 7 }]
  assertion result.unpaid_foster_care_deduction = $171.43
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Three_Persons_Sharing_7:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Three_Persons_Sharing_7:
  # 3 × 600,00 ÷ 7 = 257,142857… → $257.14. El redondeo por persona daría 85,71 × 3 = 257,13.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 7 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 68 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 7 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 75 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 7 }]
  assertion result.unpaid_foster_care_deduction = $257.14
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Four_Persons_Sharing_7:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Four_Persons_Sharing_7:
  # 4 × 600,00 ÷ 7 = 342,857142… → $342.86. El redondeo por persona daría 85,71 × 4 = 342,84.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 7 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 71 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 7 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 72 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 7 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 73 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 7 }]
  assertion result.unpaid_foster_care_deduction = $342.86
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Two_Persons_Sharing_3:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Two_Persons_Sharing_3:
  # 2 × 600,00 ÷ 3 = 400,00 exacto: el prorrateo no introduce céntimos cuando el cociente es exacto.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 3 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 66 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 3 }]
  assertion result.unpaid_foster_care_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Two_Persons_Sharing_2_and_1:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Two_Persons_Sharing_2_and_1:
  # Cada persona lleva su propio divisor (art. 1.Doce.3: el reparto es por persona acogida):
  # 600,00 ÷ 2 + 600,00 ÷ 1 = 300,00 + 600,00 = 900,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 2 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 80 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Three_Persons_Sharing_1_2_4:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Three_Persons_Sharing_1_2_4:
  # Divisores distintos en la misma lista: 600,00 ÷ 1 + 600,00 ÷ 2 + 600,00 ÷ 4 = 600,00 + 300,00
  # + 150,00 = 1.050,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 72 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 2 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 45 -- disability_level: Between33And65 -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 4 }]
  assertion result.unpaid_foster_care_deduction = $1,050.00
```

## 10. Casos — clases de entrada `zero_divisor` y del divisor fuera de dominio

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Zero_Divisor:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Zero_Divisor:
  # zero_divisor: `taxpayers_sharing_deduction = 0`. El divisor se blinda con
  # `Integer.max of (n, 1)` (ADR 003 §3.e.2, regla dura del contrato), así que la deducción es la
  # cuantía íntegra: 600,00 ÷ 1 = 600,00 y no una división por cero.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 0 }]
  assertion result.unpaid_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Zero_Divisor_Two_Persons:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Zero_Divisor_Two_Persons:
  # Dos personas con el divisor a 0: cada una se comporta como un solo contribuyente con derecho,
  # 600,00 + 600,00 = 1.200,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 0 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 30 -- disability_level: AtLeast65 -- cohabitation_days: 184 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 0 }]
  assertion result.unpaid_foster_care_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Negative_Divisor:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Negative_Divisor:
  # Un número de contribuyentes negativo está fuera de dominio: el suelo del divisor lo trata como
  # 1 y la cuantía es la íntegra, nunca un importe negativo. 600,00 ÷ max(-2, 1) = 600,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: -2 }]
  assertion result.unpaid_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Floor_Never_Negative:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Floor_Never_Negative:
  # Suelo de la deducción (ADR 003 §4.1): ningún camino devuelve un importe negativo, ni siquiera
  # -$0.01, aunque el divisor sea 0 o negativo y aunque haya personas excluidas en la lista. Aquí:
  # una persona que no computa (183 días) con divisor -7 y otra que computa → $600.00, no -$600.00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 183 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: -7 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 66 -- disability_level: None -- cohabitation_days: 184 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: -7 }]
  assertion result.unpaid_foster_care_deduction = $600.00
```

## 11. Casos — listas mixtas (regla general frente a las excepciones)

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Mixed_Only_One_Qualifies:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Mixed_Only_One_Qualifies:
  # Tres personas, solo computa la de 70 años: la de 60 sin discapacidad cae por la regla general
  # del art. 1.Doce.1 y la de 68 con parentesco de cuarto grado cae por el art. 1.Doce.2. → 600,00.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 60 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 68 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: true -- taxpayers_sharing_deduction: 1 }]
  assertion result.unpaid_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_Mixed_Excluded_Does_Not_Consume_Share:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_Mixed_Excluded_Does_Not_Consume_Share:
  # Dos personas con divisor 7, pero la primera está excluida por el art. 1.Doce.2 (70 años con
  # parentesco): solo computa la segunda, 600,00 ÷ 7 = 85,714285… → $85.71. Si la exclusión se
  # aplicara después de sumar, el total sería $0.00; la persona excluida no aporta ni resta.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: true -- taxpayers_sharing_deduction: 7 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 72 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 7 }]
  assertion result.unpaid_foster_care_deduction = $85.71
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU13_All_Excluded:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction
scope Test_Oracle_Murcia_W2MU13_All_Excluded:
  # Lista con personas que no computan por motivos distintos (183 días, 64 años sin discapacidad,
  # ayudas regionales, parentesco con 66 años): total $0.00, nunca un importe negativo.
  definition result.fostered_persons equals
      [Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 70 -- disability_level: None -- cohabitation_days: 183 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 64 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 80 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: true -- fourth_degree_or_closer_kinship: false -- taxpayers_sharing_deduction: 1 }
      ; Murcia_foster_care_deduction.MurciaFosterCarePerson { -- age: 66 -- disability_level: None -- cohabitation_days: 365 -- received_regional_subsidies: false -- fourth_degree_or_closer_kinship: true -- taxpayers_sharing_deduction: 2 }]
  assertion result.unpaid_foster_care_deduction = $0.00
```

## 12. Resumen de cobertura

| Umbral / clase | Casos |
| :--- | :--- |
| 183 días | `Days_Zero`, `Days_182`, `Days_183`, `Days_184`, `Days_365`, `Floor_Never_Negative` |
| 65 años | `Age_Zero`, `Age_64`, `Age_65`, `Age_66`, `Kinship_Age_65`, `Kinship_Age_66` |
| 33 % de discapacidad | `Disability_None_Age_40`, `Disability_Between33And65_Age_40`, `Disability_AtLeast65_Age_50`, `Disability_Between33And65_Age_64` |
| Art. 1.Doce.2 (parentesco) | `Kinship_Age_66`, `Kinship_Age_65`, `Kinship_Age_66_No_Kinship`, `Kinship_Under_65_Admitted`, `Kinship_Both_Branches_Excluded` |
| Art. 1.Doce.1 (ayudas regionales) | `Regional_Subsidies_Received`, `Regional_Subsidies_Received_Finally_184` |
| Art. 1.Doce.3 (prorrateo) | `Sharing_2` … `Sharing_12`, `Sharing_1000`, `First_Cent_Sharing_60000`, `Below_First_Cent_Sharing_200000`, `Two_Persons`, `Three_Persons`, `Two_Persons_Sharing_7`, `Three_Persons_Sharing_7`, `Four_Persons_Sharing_7`, `Two_Persons_Sharing_3`, `Two_Persons_Sharing_2_and_1`, `Three_Persons_Sharing_1_2_4` |
| Listas mixtas (personas que computan y personas excluidas en la misma lista) | `Mixed_Only_One_Qualifies`, `Mixed_Excluded_Does_Not_Consume_Share`, `All_Excluded` |
| `empty_and_singleton_list` | `Empty_List` (vacía) y todos los casos de un solo elemento |
| `zero_divisor` | `Zero_Divisor`, `Zero_Divisor_Two_Persons`, `Negative_Divisor`, `Floor_Never_Negative` |
| `negative_money` | `Negative_Divisor`, `Floor_Never_Negative` (suelo `$0.00`); no hay `input` de importe en la interfaz congelada |
| fronteras de importe `$0` / `$0.01` | `All_Excluded` ($0.00) y `First_Cent_Sharing_60000` ($0.01) |
