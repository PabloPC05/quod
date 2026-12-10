> Using Madrid_foster_care_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-M-06 Deducción por acogimiento familiar de menores y por acogimiento no remunerado de mayores de 65 años y/o con discapacidad (arts. 6 y 7)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, norma
`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), artículos 6, 7 y 18.1, y
desde la `catala-metadata` congelada del ticket (huella
`0dc288cab9f1d83fe513244f6474013707b190322de5401dc252e0d5f95485ca`). No se ha leído ni ejecutado el
módulo del Coder ni sus tests: si algún caso falla, el hallazgo es que la implementación (o la spec
congelada) no reproduce el BOE, y se escala con el cierre JSON.

## Texto de partida (cita literal)

- Art. 6.1: «Los contribuyentes podrán deducir, por cada menor en régimen de acogimiento familiar
  simple, permanente o preadoptivo, administrativo o judicial, siempre que convivan con el menor
  durante más de ciento ochenta y tres días del período impositivo, las siguientes cantidades:
  a) 618,60 euros si se trata del primer menor en régimen de acogimiento familiar. b) 773,25 euros
  si se trata del segundo menor en régimen de acogimiento familiar. c) 927,90 euros si se trata del
  tercer menor en régimen de acogimiento familiar o sucesivo.»
- Art. 6.2: «A efectos de determinación del número de orden del menor acogido solamente se computarán
  aquellos menores que hayan permanecido en dicho régimen durante más de ciento ochenta y tres días
  del período impositivo. En ningún caso, se computarán los menores que hayan sido adoptados durante
  dicho período impositivo por el contribuyente.»
- Art. 6.3: «No dará lugar a esta deducción el supuesto de acogimiento familiar preadoptivo cuando se
  produjera la adopción del menor durante el período impositivo, sin perjuicio de la aplicación de la
  deducción establecida en el artículo 4 de esta ley.»
- Art. 6.4: «En el supuesto de acogimiento de menores por matrimonios o uniones de hecho, el importe
  de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos si optaran
  por tributación individual.»
- Art. 7.1: «Los contribuyentes podrán deducir 1.546,50 euros por cada persona mayor de sesenta y
  cinco años o con discapacidad igual o superior al 33 por 100, que conviva con el contribuyente
  durante más de ciento ochenta y tres días al año en régimen de acogimiento sin contraprestación,
  cuando no diera lugar a la obtención de ayudas o subvenciones de la Comunidad de Madrid.»
- Art. 7.2: «No se podrá practicar la presente deducción en el supuesto de acogimiento de mayores de
  sesenta y cinco años, cuando el acogido esté ligado al contribuyente por un vínculo de parentesco de
  consanguinidad o de afinidad de grado igual o inferior al cuarto.»
- Art. 7.3: «Cuando la persona acogida genere el derecho a la deducción para más de un contribuyente
  simultáneamente, el importe de la misma se prorrateará por partes iguales en la declaración de cada
  uno de ellos si optaran por tributación individual.»
- Art. 18.1, párrafo primero: «Solo tendrán derecho a la aplicación de las deducciones establecidas en
  los artículos 6, 7 y 8 aquellos contribuyentes cuya base imponible, entendiendo como tal la suma de
  la base imponible general y la del ahorro, no sea superior a 26.414,22 euros en tributación
  individual o a 37.322,20 euros en tributación conjunta.» El límite llega al módulo ya resuelto como
  booleano (`articles_6_7_8_income_limit_met`, ticket W2-M-17) y este Oracle no reconstruye la base.

## Reglas de traducción aplicadas (ADR 003)

| Fórmula del BOE | Operador | Fuente |
| :--- | :--- | :--- |
| «durante más de ciento ochenta y tres días» (arts. 6.1, 6.2 y 7.1) | `foster_care_days > 183` | ADR 003 §1.1, fila «más de U»: el valor exacto queda fuera |
| «mayor de sesenta y cinco años» (arts. 7.1 y 7.2) | `age >= 65` | ADR 003 §1.1 y §1.3, fila «mayor de N años»: `completed_age >= N` |
| «discapacidad igual o superior al 33 por 100» (art. 7.1) | `disability_level` distinto de `None` | `Fiscal_types.DisabilityLevel` (`None` / `Between33And65` / `AtLeast65`) |
| «grado igual o inferior al cuarto» (art. 7.2) | `relationship_degree <= 4` | ADR 003 §1.1, fila «igual o inferior a U»: el valor exacto queda dentro |
| prorrateo «por partes iguales» (arts. 6.4 y 7.3) | una sola conversión a `money` al final | ADR 003 §3.c.1 y §3.d.1 |

Consecuencias que se usan en las cuentas:

1. **183 días exactos no dan derecho** (art. 6.1 y 6.2); **184 sí**. En el art. 7.1, idéntico.
2. **65 años exactos sí dan derecho** (art. 7.1 y 7.2): la convención del proyecto para «mayor de N
   años» es `completed_age >= N`, no `> N`. Los 64 años quedan fuera.
3. **Grado cuarto exacto queda excluido** por el art. 7.2; el quinto no. El art. 7.2 solo alcanza al
   supuesto «de mayores de sesenta y cinco años», de modo que una persona con discapacidad menor de
   65 años ligada por parentesco sí genera derecho.
4. **Un solo redondeo por resultado**: cada importe unitario se divide por
   `taxpayers_sharing_deduction` en `decimal`, se suman todos los cocientes y el total se convierte a
   `money` una única vez (ADR 003 §3.c.1 y §3.d.1). Redondear cada cuota por separado y sumar los
   céntimos es la alternativa prohibida, y hay dos casos que la discriminan (3 menores entre 8:
   289,97 frente a 289,98; 2 personas entre 8: 386,63 frente a 386,62).
5. **Escala autonómica: no aplica.** Este ticket no modela ningún tipo de gravamen ni tramo de escala
   (arts. 6 y 7 son deducciones de cuota con importe fijo), así que la comprobación genérica de la
   columna «cuota íntegra» del cuadro del BOE no tiene aquí objeto. El papel de «tramos» lo hacen los
   puestos de la escala del art. 6.1 (618,60 / 773,25 / 927,90) y se prueban en sus tres fronteras.

## Cuentas a mano — Art. 6 (acogimiento familiar de menores)

### Cuantías por puesto (art. 6.1)

| Menores que computan | Cadena exacta en `decimal` | `money` |
| ---: | :--- | ---: |
| 0 | 0 | $0 |
| 1 | 618,60 | $618.60 |
| 2 | 618,60 + 773,25 = 1.391,85 | $1,391.85 |
| 3 | 1.391,85 + 927,90 = 2.319,75 | $2,319.75 |
| 4 | 2.319,75 + 927,90 = 3.247,65 | $3.247.65 |
| 5 | 3.247,65 + 927,90 = 4.175,55 | $4.175.55 |
| 6 | 4.175,55 + 927,90 = 5.103,45 | $5.103.45 |

### Prorrateo por contribuyentes (art. 6.4)

| Menores | `n` | Cadena exacta | Un solo redondeo (correcto) | Redondeo por menor (prohibido) |
| ---: | ---: | :--- | ---: | ---: |
| 1 | 2 | 618,60 ÷ 2 = 309,30 | $309.30 | $309.30 |
| 1 | 3 | 618,60 ÷ 3 = 206,20 | $206.20 | $206.20 |
| 1 | 8 | 618,60 ÷ 8 = 77,325 | $77.33 | $77.33 |
| 3 | 2 | 2.319,75 ÷ 2 = 1.159,875 | $1,159.88 | $1,159.88 |
| 3 | 3 | 2.319,75 ÷ 3 = 773,25 | $773.25 | $773.25 |
| 3 | 7 | 2.319,75 ÷ 7 = 331,392857… | $331.39 | $331.39 |
| **3** | **8** | **2.319,75 ÷ 8 = 289,96875** | **$289.97** | **$289.98** |
| 5 | 7 | 4.175,55 ÷ 7 = 596,507142… | $596.51 | $596.51 |

La fila 3/8 es la que discrimina: 618,60 ÷ 8 = 77,325 → 77,33; 773,25 ÷ 8 = 96,65625 → 96,66;
927,90 ÷ 8 = 115,9875 → 115,99; suma de los tres redondeos 289,98 frente a 289,97 del cociente
exacto. Se espera **$289.97**.

### Filtro de menores (arts. 6.2 y 6.3)

Un menor computa si y solo si se cumplen las dos condiciones:

1. `foster_care_days > 183`;
2. `adopted_during_period = false` («En ningún caso, se computarán los menores que hayan sido
   adoptados durante dicho período impositivo», art. 6.2, segunda frase).

Un menor que no computa **no consume puesto**: si la lista trae primero un menor de 183 días (o
adoptado en el período) y después uno de 184 días, este último es el **primer** menor y se lleva
618,60. El orden de los puestos es el de la lista del llamador (decisión de la spec congelada).

## Cuentas a mano — Art. 7 (acogimiento no remunerado de mayores de 65 y/o con discapacidad)

### Cuantía por persona (art. 7.1)

| Personas que computan | Cadena exacta | `money` |
| ---: | :--- | ---: |
| 0 | 0 | $0 |
| 1 | 1.546,50 | $1,546.50 |
| 2 | 1.546,50 × 2 = 3.093,00 | $3,093.00 |
| 3 | 1.546,50 × 3 = 4.639,50 | $4,639.50 |

### Prorrateo por contribuyentes (art. 7.3)

| Personas | `n` | Cadena exacta | Un solo redondeo (correcto) | Redondeo por persona (prohibido) |
| ---: | ---: | :--- | ---: | ---: |
| 1 | 2 | 1.546,50 ÷ 2 = 773,25 | $773.25 | $773.25 |
| 1 | 3 | 1.546,50 ÷ 3 = 515,50 | $515.50 | $515.50 |
| 1 | 4 | 1.546,50 ÷ 4 = 386,625 | $386.63 | $386.63 |
| 1 | 5 | 1.546,50 ÷ 5 = 309,30 | $309.30 | $309.30 |
| 1 | 7 | 1.546,50 ÷ 7 = 220,928571… | $220.93 | $220.93 |
| 1 | 8 | 1.546,50 ÷ 8 = 193,3125 | $193.31 | $193.31 |
| **2** | **8** | **3.093,00 ÷ 8 = 386,625** | **$386.63** | **$386.62** |

La fila 2/8 discrimina: 1.546,50 ÷ 8 = 193,3125 → 193,31 por persona, y 193,31 × 2 = 386,62 frente
a los 386,625 exactos → **$386.63**.

### Filtro de personas (arts. 7.1 y 7.2) — cadena de excepciones

1. **Regla general del art. 7.1**: computa quien tenga `foster_care_days > 183`, no reciba ayudas de
   la Comunidad de Madrid (`received_regional_grants = false`) y sea mayor de 65 años **o** tenga
   discapacidad ≥ 33 %.
2. **Excepción del art. 7.2**, que prevalece sobre la regla general: si el acogido es mayor de 65
   años y está ligado por parentesco de grado ≤ 4, no hay deducción aunque cumpla todo lo demás
   (incluso si además tiene discapacidad, porque el supuesto excluido es el «de mayores de sesenta y
   cinco años»).
3. **Excepción del art. 18.1**, que prevalece sobre las dos anteriores: sin derecho al límite de base
   imponible, la deducción es $0 aunque la persona compute.

## Puntos de frontera y clases de entrada cubiertas

| Frontera del ticket | `u-1` | `u` | `u+1` |
| :--- | :--- | :--- | :--- |
| 183 días (arts. 6.1, 6.2 y 7.1) | 182 días → fuera | 183 días → fuera | 184 días → dentro |
| 65 años (arts. 7.1 y 7.2) | 64 años → fuera si no hay discapacidad | 65 años → dentro | 66 años → dentro |
| 33 % de discapacidad (art. 7.1) | `None` → fuera | `Between33And65` → dentro | `AtLeast65` → dentro |
| 4.º grado (art. 7.2) | 4 → excluido | 4 → excluido | 5 → admitido |

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `zero_divisor` | `taxpayers_sharing_deduction = 0` en ambos `scope` (la spec congelada protege el divisor con `Integer.max of 1`, así que el importe es el íntegro) |
| `empty_and_singleton_list` | lista vacía y lista de un solo elemento en ambos `scope` |
| `negative_money` | no aplica: ningún `input` del ticket es un importe; las entradas son días, edad, grado y contadores |
| `boundary_dates` | no aplica: el ticket no recibe fechas, recibe el número de días ya contado por el llamador |

## Casos — Art. 6 (MadridFamilyFosterCareDeduction)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Empty_List:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Empty_List:
  # empty_and_singleton_list: sin menores acogidos no hay deducción (art. 6.1: «por cada menor»).
  definition result.fostered_minors equals []
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Singleton_Zero_Days:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Singleton_Zero_Days:
  # Frontera 0 del umbral de días: un menor con 0 días de convivencia no llega a los 183 del art. 6.1.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 0 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Singleton_182_Days:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Singleton_182_Days:
  # u-1 del umbral de 183 días: «más de ciento ochenta y tres días» no se cumple con 182. $0.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 182 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Singleton_183_Days:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Singleton_183_Days:
  # u del umbral: 183 días exactos quedan fuera («más de», ADR 003 §1.1). $0, no 618,60.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 183 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Singleton_184_Days:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Singleton_184_Days:
  # u+1 del umbral: 184 días. Primer menor del art. 6.1.a): 618,60.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $618.60
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Two_184_Days:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Two_184_Days:
  # Puestos 1.º y 2.º del art. 6.1: 618,60 + 773,25 = 1.391,85.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 365 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $1,391.85
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Three_184_Days:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Three_184_Days:
  # Puestos 1.º a 3.º: 618,60 + 773,25 + 927,90 = 2.319,75.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 200 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 365 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $2,319.75
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Four_184_Days:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Four_184_Days:
  # El 4.º menor ya va al tipo del 3.º y sucesivos: 2.319,75 + 927,90 = 3.247,65.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 190 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 250 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 365 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $3,247.65
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Five_184_Days:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Five_184_Days:
  # Quinto menor, otra vez 927,90: 3.247,65 + 927,90 = 4.175,55.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 185 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 200 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 300 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 365 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $4,175.55
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Six_184_Days:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Six_184_Days:
  # Sexto menor: 4.175,55 + 927,90 = 5.103,45.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $5,103.45
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_183_Days_Does_Not_Consume_Ordinal:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_183_Days_Does_Not_Consume_Ordinal:
  # Art. 6.2: «A efectos de determinación del número de orden […] solamente se computarán aquellos
  # menores que hayan permanecido […] más de ciento ochenta y tres días». El menor de 183 días no
  # computa ni consume puesto: el de 184 días es el PRIMER menor → 618,60 (no 773,25).
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 183 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $618.60
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Adopted_Does_Not_Consume_Ordinal:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Adopted_Does_Not_Consume_Ordinal:
  # Art. 6.2, segunda frase: «En ningún caso, se computarán los menores que hayan sido adoptados
  # durante dicho período impositivo por el contribuyente», y art. 6.3 (la adopción en acogimiento
  # preadoptivo no da lugar a esta deducción; da derecho al art. 4). El adoptado no computa ni
  # consume puesto: el segundo de la lista es el PRIMER menor → 618,60.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 300 -- adopted_during_period: true -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 300 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $618.60
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_All_Adopted:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_All_Adopted:
  # Dos menores acogidos y adoptados en el período: art. 6.2 segunda frase y art. 6.3 → $0 por el
  # art. 6 (les corresponde el art. 4, que no es materia de este ticket).
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 200 -- adopted_during_period: true -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 365 -- adopted_during_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Mixed_Qualifying:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Mixed_Qualifying:
  # Tres entradas, una sola computa (184 días, no adoptada) y es la primera: 618,60.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 183 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 365 -- adopted_during_period: true -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $618.60
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Limit_Not_Met:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Limit_Not_Met:
  # Art. 18.1: base imponible por encima del límite → sin derecho, aunque computen tres menores.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals false
  assertion result.family_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Two:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Two:
  # Art. 6.4, un menor entre dos contribuyentes: 618,60 ÷ 2 = 309,30.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 2 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $309.30
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Three_Single:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Three_Single:
  # Un menor entre tres: 618,60 ÷ 3 = 206,20 exacto.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 3 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $206.20
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Eight_Single_Half_Cent:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Eight_Single_Half_Cent:
  # Un menor entre ocho: 618,60 ÷ 8 = 77,325 → el medio céntimo sube (ADR 003 §3.d.1): 77,33.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 8 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $77.33
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Two_Three_Minors:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Two_Three_Minors:
  # Tres menores entre dos: 2.319,75 ÷ 2 = 1.159,875 → 1.159,88.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 2 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 200 -- adopted_during_period: false -- taxpayers_sharing_deduction: 2 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 365 -- adopted_during_period: false -- taxpayers_sharing_deduction: 2 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $1,159.88
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Three_Three_Minors:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Three_Three_Minors:
  # Tres menores entre tres: 2.319,75 ÷ 3 = 773,25 exacto (no 773,26).
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 3 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 200 -- adopted_during_period: false -- taxpayers_sharing_deduction: 3 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 365 -- adopted_during_period: false -- taxpayers_sharing_deduction: 3 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $773.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Seven_Three_Minors:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Seven_Three_Minors:
  # Tres menores entre siete: 2.319,75 ÷ 7 = 331,392857… → 331,39.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 7 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 200 -- adopted_during_period: false -- taxpayers_sharing_deduction: 7 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 365 -- adopted_during_period: false -- taxpayers_sharing_deduction: 7 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $331.39
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Eight_Three_Minors:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Eight_Three_Minors:
  # El caso que discrimina el redondeo único (ADR 003 §3.c.1 y §3.d.1): tres menores entre ocho.
  # 2.319,75 ÷ 8 = 289,96875 → 289,97. Redondear cuota a cuota daría 77,33 + 96,66 + 115,99 = 289,98.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 8 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 200 -- adopted_during_period: false -- taxpayers_sharing_deduction: 8 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 365 -- adopted_during_period: false -- taxpayers_sharing_deduction: 8 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $289.97
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Zero_Divisor:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Zero_Divisor:
  # zero_divisor: divisor literal a 0. El BOE no prevé «cero contribuyentes»; la spec congelada
  # protege el divisor con Integer.max of 1, así que el importe es el íntegro de los tres menores:
  # 618,60 + 773,25 + 927,90 = 2.319,75. Lo que se prueba aquí es que no hay división por cero.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 0 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 200 -- adopted_during_period: false -- taxpayers_sharing_deduction: 0 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 365 -- adopted_during_period: false -- taxpayers_sharing_deduction: 0 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $2,319.75
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Five_Seven_Minors:
  output result scope Madrid_foster_care_deductions.MadridFamilyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Minors_Prorate_Five_Seven_Minors:
  # Cinco menores entre siete: 4.175,55 ÷ 7 = 596,507142… → 596,51.
  definition result.fostered_minors equals
      [Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 184 -- adopted_during_period: false -- taxpayers_sharing_deduction: 7 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 185 -- adopted_during_period: false -- taxpayers_sharing_deduction: 7 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 200 -- adopted_during_period: false -- taxpayers_sharing_deduction: 7 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 300 -- adopted_during_period: false -- taxpayers_sharing_deduction: 7 }
      ; Madrid_foster_care_deductions.MadridFosteredMinor { -- foster_care_days: 365 -- adopted_during_period: false -- taxpayers_sharing_deduction: 7 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.family_foster_care_deduction = $596.51
```

## Casos — Art. 7 (MadridUnpaidElderlyFosterCareDeduction)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Empty_List:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Empty_List:
  # empty_and_singleton_list: sin personas acogidas no hay deducción (art. 7.1: «por cada persona»).
  definition result.fostered_persons equals []
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Singleton_Zero_Days:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Singleton_Zero_Days:
  # Frontera 0 del umbral de convivencia: 0 días no llegan a los 183 del art. 7.1.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 0 -- received_regional_grants: false -- relationship_degree: 9 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Singleton_182_Days:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Singleton_182_Days:
  # u-1 del umbral de 183 días: «durante más de ciento ochenta y tres días al año» no se cumple.
  # Persona de 70 años, sin parentesco computable y sin ayudas: $0 por los días, no por otra causa.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 182 -- received_regional_grants: false -- relationship_degree: 9 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Singleton_183_Days:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Singleton_183_Days:
  # u del umbral: 183 días exactos quedan fuera (ADR 003 §1.1, «más de»). $0.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 183 -- received_regional_grants: false -- relationship_degree: 9 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Singleton_184_Days:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Singleton_184_Days:
  # u+1 del umbral: 184 días, 70 años, sin parentesco computable, sin ayudas → 1.546,50 (art. 7.1).
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 184 -- received_regional_grants: false -- relationship_degree: 9 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Age_64_No_Disability:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Age_64_No_Disability:
  # u-1 del umbral de edad: 64 años y sin discapacidad ≥ 33 % no abre ninguna de las dos ramas
  # del art. 7.1 («mayor de sesenta y cinco años o con discapacidad»). $0.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 64 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 9 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Age_65_No_Disability:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Age_65_No_Disability:
  # u del umbral de edad: «mayor de sesenta y cinco años» es completed_age >= 65 (ADR 003 §1.1 y
  # §1.3), así que 65 años exactos SÍ dan derecho → 1.546,50.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 65 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 9 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Age_66_No_Disability:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Age_66_No_Disability:
  # u+1 del umbral de edad: 66 años → 1.546,50.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 66 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 9 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Age_64_Disability_33:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Age_64_Disability_33:
  # u del umbral del 33 %: `Between33And65` es «discapacidad igual o superior al 33 por 100».
  # 64 años + discapacidad del 33 % → 1.546,50 por la segunda rama del art. 7.1.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 64 -- disability_level: Between33And65 -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 9 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Age_50_Disability_65:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Age_50_Disability_65:
  # u+1 del umbral del 33 %: `AtLeast65` (discapacidad ≥ 65 %) con 50 años → 1.546,50.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 50 -- disability_level: AtLeast65 -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 9 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Degree_4_Excluded:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Degree_4_Excluded:
  # Art. 7.2, u del umbral: «grado igual o inferior al cuarto» incluye el cuarto (ADR 003 §1.1).
  # Acogido de 70 años ligado en cuarto grado: no hay deducción aunque compute por días y edad. $0.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 4 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Degree_1_Excluded:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Degree_1_Excluded:
  # Art. 7.2 por el otro extremo de la escala: primer grado (hijo/padre) con 70 años. La excepción
  # del art. 7.2 prevalece sobre la regla general del art. 7.1 → $0.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Degree_5_Admitted:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Degree_5_Admitted:
  # u+1 del umbral del grado: quinto grado queda fuera del «igual o inferior al cuarto» → 1.546,50.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 5 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Degree_3_Under_65_Admitted:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Degree_3_Under_65_Admitted:
  # El art. 7.2 solo excluye «en el supuesto de acogimiento de mayores de sesenta y cinco años»:
  # persona de 40 años con discapacidad del 33 % ligada en tercer grado SÍ da derecho → 1.546,50.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 40 -- disability_level: Between33And65 -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 3 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Age_65_Disabled_Degree_2_Excluded:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Age_65_Disabled_Degree_2_Excluded:
  # Concurrencia de la rama de edad y la de discapacidad: 65 años, discapacidad ≥ 65 % y parentesco
  # de segundo grado. El art. 7.2 excluye el supuesto «de mayores de sesenta y cinco años» sin
  # distinguir la rama por la que se entró → $0.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 65 -- disability_level: AtLeast65 -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Regional_Grants_Received:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Regional_Grants_Received:
  # Art. 7.1, último requisito: «cuando no diera lugar a la obtención de ayudas o subvenciones de la
  # Comunidad de Madrid». Con ayudas, 70 años y 365 días → $0.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: true -- relationship_degree: 9 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Mixed_Qualifying:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Mixed_Qualifying:
  # Tres personas, solo computa una (70 años, quinto grado, sin ayudas, 365 días): 1.546,50. Las
  # otras dos caen por el art. 7.1 (60 años sin discapacidad) y por el art. 7.2 (68 años, 4.º grado).
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 5 -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 60 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 2 -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 68 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 4 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Two_Persons:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Two_Persons:
  # Dos personas que computan (70 años y 50 años con discapacidad ≥ 65 %): 1.546,50 × 2 = 3.093,00.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 5 -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 50 -- disability_level: AtLeast65 -- foster_care_days: 200 -- received_regional_grants: false -- relationship_degree: 9 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $3,093.00
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Three_Persons:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Three_Persons:
  # Tres personas que computan: 1.546,50 × 3 = 4.639,50.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 5 -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 65 -- disability_level: None -- foster_care_days: 200 -- received_regional_grants: false -- relationship_degree: 6 -- taxpayers_sharing_deduction: 1 }
      ; Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 50 -- disability_level: AtLeast65 -- foster_care_days: 184 -- received_regional_grants: false -- relationship_degree: 9 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $4,639.50
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Limit_Not_Met:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Limit_Not_Met:
  # Art. 18.1: por encima del límite de base imponible no hay derecho, aunque la persona compute.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 5 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_6_7_8_income_limit_met equals false
  assertion result.unpaid_elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Two:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Two:
  # Art. 7.3, una persona entre dos contribuyentes: 1.546,50 ÷ 2 = 773,25.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 5 -- taxpayers_sharing_deduction: 2 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $773.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Three:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Three:
  # Una persona entre tres: 1.546,50 ÷ 3 = 515,50 exacto.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 5 -- taxpayers_sharing_deduction: 3 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $515.50
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Four_Half_Cent:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Four_Half_Cent:
  # Una persona entre cuatro: 1.546,50 ÷ 4 = 386,625 → el medio céntimo sube: 386,63.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 5 -- taxpayers_sharing_deduction: 4 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $386.63
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Eight_Single:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Eight_Single:
  # Una persona entre ocho: 1.546,50 ÷ 8 = 193,3125 → 193,31.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 5 -- taxpayers_sharing_deduction: 8 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $193.31
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Seven_Single:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Seven_Single:
  # Una persona entre siete: 1.546,50 ÷ 7 = 220,928571… → 220,93.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 5 -- taxpayers_sharing_deduction: 7 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $220.93
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Eight_Two_Persons:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Eight_Two_Persons:
  # El caso que discrimina el redondeo único (ADR 003 §3.c.1 y §3.d.1): dos personas entre ocho.
  # 3.093,00 ÷ 8 = 386,625 → 386,63. Redondear persona a persona daría 193,31 × 2 = 386,62.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 5 -- taxpayers_sharing_deduction: 8 }
      ; Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 50 -- disability_level: AtLeast65 -- foster_care_days: 200 -- received_regional_grants: false -- relationship_degree: 9 -- taxpayers_sharing_deduction: 8 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $386.63
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Zero_Divisor:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Zero_Divisor:
  # zero_divisor: divisor literal a 0. Como en el art. 6, la spec congelada protege el divisor con
  # Integer.max of 1: el importe es el íntegro, 1.546,50, y no hay división por cero.
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 5 -- taxpayers_sharing_deduction: 0 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,546.50
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Three_Two_Persons:
  output result scope Madrid_foster_care_deductions.MadridUnpaidElderlyFosterCareDeduction
scope Test_Oracle_Madrid_W2M06_Elderly_Prorate_Three_Two_Persons:
  # Dos personas entre tres: 3.093,00 ÷ 3 = 1.031,00 exacto (un tercio de 1.546,50 es 515,50).
  definition result.fostered_persons equals
      [Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 70 -- disability_level: None -- foster_care_days: 365 -- received_regional_grants: false -- relationship_degree: 5 -- taxpayers_sharing_deduction: 3 }
      ; Madrid_foster_care_deductions.MadridFosteredPerson { -- age: 50 -- disability_level: AtLeast65 -- foster_care_days: 200 -- received_regional_grants: false -- relationship_degree: 9 -- taxpayers_sharing_deduction: 3 }]
  definition result.articles_6_7_8_income_limit_met equals true
  assertion result.unpaid_elderly_foster_care_deduction = $1,031.00
```
