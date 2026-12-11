> Using LaRioja_birth_and_adoption_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-LR-04 Deducción por nacimiento y adopción de hijos (art. 32.1 de La Rioja)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`), artículo 32.1 (líneas 449-462). La interfaz que se prueba
es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/la_rioja.json`, con huella
`41371515364c97a0dd360ca5baadf165a1d0c7a1516a23135fbcd2630ae1bdb7`.

## 0. Texto fijado (cita literal, art. 32.1)

```text
1\. Deducción por nacimiento y adopción de hijos. Por cada hijo nacido o adoptado en el periodo impositivo, que conviva con el contribuyente en la fecha de devengo del impuesto:

a) 600 euros, cuando se trate del primero.

b) 750 euros, cuando se trate del segundo.

c) 900 euros, cuando se trate del tercero y sucesivos.

Cuando los hijos nacidos o adoptados en el periodo impositivo convivan con ambos progenitores o adoptantes, el importe de la deducción se practicará por mitad en la declaración de cada uno de los progenitores o adoptantes, salvo que estos tributen presentando una única declaración conjunta, en cuyo caso se aplicará en la misma la totalidad del importe que corresponda por esta deducción.

En el caso de que el número de hijos de cada progenitor dé lugar a la aplicación de un importe diferente, ambos se aplicarán la deducción que corresponda en función del número de hijos preexistente. Si dándose esta circunstancia la declaración fuere conjunta, la deducción será la suma de lo que a cada uno correspondería si la declaración fuera individual, según lo dispuesto en el párrafo anterior.

En caso de nacimientos o adopciones múltiples, la deducción que corresponde a cada hijo se incrementará en 60 euros.
```

## 1. Reglas de traducción aplicadas

| Fórmula del BOE | Traducción al test | Fuente |
| :--- | :--- | :--- |
| «600 euros, cuando se trate del primero» | `child_order = 1` aporta `600,00` | art. 32.1.a), lectura literal |
| «750 euros, cuando se trate del segundo» | `child_order = 2` aporta `750,00` | art. 32.1.b), lectura literal |
| «900 euros, cuando se trate del tercero y sucesivos» | `child_order >= 3` aporta `900,00`; el 3 es el límite y pertenece al tramo alto | art. 32.1.c), ADR 003 §1.2 |
| «se practicará por mitad en la declaración de cada uno de los progenitores o adoptantes» | declaración `Individual` con `taxpayers_sharing_deduction = 2`: cada hijo aporta `importe / 2` | art. 32.1, párrafo segundo |
| «salvo que estos tributen presentando una única declaración conjunta, en cuyo caso se aplicará en la misma la totalidad del importe» | declaración `Joint` con `taxpayers_sharing_deduction = 1`: cada hijo aporta el importe íntegro | art. 32.1, párrafo segundo |
| «Si dándose esta circunstancia la declaración fuere conjunta, la deducción será la suma de lo que a cada uno correspondería si la declaración fuera individual» | `Joint` con `other_parent_child_order` presente y distinto: cada hijo aporta `(importe(orden propio) + importe(orden del otro)) / 2` | art. 32.1, párrafo tercero |
| «En caso de nacimientos o adopciones múltiples, la deducción que corresponde a cada hijo se incrementará en 60 euros» | `multiple_birth = true`: el importe de cada hijo suma `60,00` **antes** del reparto por mitad | art. 32.1, párrafo cuarto |
| «por mitad» / «la suma de lo que a cada uno correspondería» | cadena en `decimal` y una sola conversión a `money` | ADR 003 §3.c.1, §3.d.1; `AGENTS.md` §5.4 |
| toda deducción en cuota | se acota en `$0`; una lista sin hijos no suma nada | ADR 003 §4.1 |
| `taxpayers_sharing_deduction` = 0 (fuera de la precondición «>= 1») | divisor protegido a 1 (`Integer.max of …, 1`) | convención del fragmento (`zero_divisor_fields: ["taxpayers_sharing_deduction"]`) |

Aritmética de partida (todas las divisiones del artículo son exactas en céntimos, así que no hay
redondeo que discutir): `600 / 2 = 300`, `750 / 2 = 375`, `900 / 2 = 450`, `60 / 2 = 30`.

**Cadena de excepciones.** El art. 32.1 no declara ningún `label` ni ninguna incompatibilidad: no hay
excepción legal que encadenar y el *scope* no debe silenciar ningún `Conflict`. La única prevalencia
que el texto impone es la del párrafo segundo —la declaración conjunta prevalece sobre la regla de la
mitad—, y se prueba en los casos 3.x con `filing_mode = Joint` frente a los casos 2.x con
`filing_mode = Individual` sobre las mismas entradas.

## 2. Declaración individual: la mitad de cada hijo (`taxpayers_sharing_deduction = 2`)

### 2.1 Art. 32.1.a) — el primer hijo

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_First_Child_300_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_First_Child_300_00:
  # Art. 32.1.a) y párrafo segundo: un hijo de orden 1 en declaración individual de uno de los dos
  # progenitores. Cálculo a mano: 600,00 / 2 = 300,00.
  # Fecha de devengo del IRPF del periodo 2026: |2026-12-31| (fin de mes); en esa fecha el hijo
  # convive con el contribuyente, que es el requisito que fija el art. 32.1.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $300.00
```

### 2.2 Art. 32.1.b) — el segundo hijo

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Second_Child_375_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Second_Child_375_00:
  # Art. 32.1.b) y párrafo segundo: orden 2 en declaración individual. Cálculo a mano:
  # 750,00 / 2 = 375,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $375.00
```

### 2.3 Art. 32.1.c) — el tercero: límite inferior del tramo «tercero y sucesivos»

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Third_Child_450_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Third_Child_450_00:
  # Art. 32.1.c): el umbral «tercero y sucesivos» pertenece al tramo alto (ADR 003 §1.2). Orden 3
  # en declaración individual. Cálculo a mano: 900,00 / 2 = 450,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 3 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $450.00
```

### 2.4 Art. 32.1.c) — el cuarto es «sucesivo»: mismo importe que el tercero

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Fourth_Child_450_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Fourth_Child_450_00:
  # Art. 32.1.c): «el tercero y sucesivos» es un tramo plano, no creciente. Orden 4 en individual.
  # Cálculo a mano: 900,00 / 2 = 450,00 (el mismo importe que el tercero).
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 4 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $450.00
```

### 2.5 Art. 32.1.c) — el quinto: sigue plano

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Fifth_Child_450_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Fifth_Child_450_00:
  # Art. 32.1.c): tampoco crece por encima del tercero. Orden 5 en individual.
  # Cálculo a mano: 900,00 / 2 = 450,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 5 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $450.00
```

### 2.6 Dos hijos, órdenes 1 y 2: suma de las dos mitades

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Two_Children_675_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Two_Children_675_00:
  # Art. 32.1: «por cada hijo». Cálculo a mano: 600,00 / 2 = 300,00 por el primero y
  # 750,00 / 2 = 375,00 por el segundo; suma 675,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $675.00
```

### 2.7 Tres hijos, órdenes 1, 2 y 3

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Three_Children_1_125_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Three_Children_1_125_00:
  # Art. 32.1.a), b) y c) con la mitad del párrafo segundo. Cálculo a mano:
  # 300,00 + 375,00 + 450,00 = 1.125,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Absent };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 3 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $1,125.00
```

### 2.8 Cuatro hijos, órdenes 1 a 4: los dos últimos al tramo plano

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Four_Children_1_575_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Four_Children_1_575_00:
  # Cuatro hijos: 300,00 + 375,00 + 450,00 (tercero) + 450,00 (cuarto, «y sucesivos») = 1.575,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Absent };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 3 -- multiple_birth: false -- other_parent_child_order: Absent };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 4 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $1,575.00
```

### 2.9 Art. 32.1, párrafo cuarto — parto múltiple con un solo hijo de orden 3

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Third_Child_Multiple_Birth_480_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Third_Child_Multiple_Birth_480_00:
  # Párrafo cuarto: el incremento de 60,00 es por cada hijo y se suma al importe del tramo antes del
  # reparto por mitad. Cálculo a mano: (900,00 + 60,00) / 2 = 480,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 3 -- multiple_birth: true -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $480.00
```

### 2.10 Parto de gemelos de orden 1 y 2

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Twins_First_And_Second_735_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Twins_First_And_Second_735_00:
  # Gemelos: (600,00 + 60,00) / 2 = 330,00 por el primero y (750,00 + 60,00) / 2 = 405,00 por el
  # segundo; suma 735,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: true -- other_parent_child_order: Absent };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: true -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $735.00
```

### 2.11 Gemelos de orden 3 y 4: el incremento se repite en el tramo plano

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Twins_Third_And_Fourth_960_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Twins_Third_And_Fourth_960_00:
  # Dos hijos de orden 3 y 4, los dos múltiples: 480,00 + 480,00 = 960,00, cada uno
  # (900,00 + 60,00) / 2.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 3 -- multiple_birth: true -- other_parent_child_order: Absent };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 4 -- multiple_birth: true -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $960.00
```

### 2.12 Un solo progenitor con derecho: no hay mitad que practicar

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Single_Parent_600_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Single_Parent_600_00:
  # El párrafo segundo solo reparte «cuando los hijos (…) convivan con ambos progenitores». Sin
  # segundo progenitor, `taxpayers_sharing_deduction = 1` y el contribuyente aplica el importe
  # íntegro: 600,00 / 1 = 600,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $600.00
```

### 2.13 Párrafo tercero en individual: cuenta el orden propio y solo la mitad

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Own_Order_Second_Other_First_375_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Own_Order_Second_Other_First_375_00:
  # Ejemplo publicado del Manual de Renta 2025 (nota del ticket): un hijo previo de él y un
  # nacimiento común. En la declaración individual de él el hijo es de orden 2 aunque para ella sea
  # el 1: «ambos se aplicarán la deducción que corresponda en función del número de hijos
  # preexistente». Cálculo a mano: 750,00 / 2 = 375,00 (el orden del otro progenitor no altera la
  # declaración individual).
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Present content 1 }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $375.00
```

### 2.14 Párrafo tercero en individual, lado de la madre

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Own_Order_First_Other_Second_300_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Own_Order_First_Other_Second_300_00:
  # La otra mitad del ejemplo del Manual: para ella el hijo es el primero. Cálculo a mano:
  # 600,00 / 2 = 300,00. 300,00 + 375,00 (caso 2.13) = 675,00, la conjunta del caso 3.4.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Present content 2 }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $300.00
```

### 2.15 El 29 de febrero bisiesto: hecho del nacimiento dentro del periodo

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_Child_Born_Leap_Day_300_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_Child_Born_Leap_Day_300_00:
  # Fecha límite: el hijo nace el |2028-02-29| (año bisiesto) y la fecha de devengo del periodo 2028
  # es |2028-12-31| (fin de mes); cumple «nacido (…) en el periodo impositivo» y «conviva (…) en la
  # fecha de devengo». Cálculo a mano: 600,00 / 2 = 300,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $300.00
```

## 3. Declaración conjunta: el «salvo» del párrafo segundo prevalece sobre la mitad

### 3.1 Conjunta con un hijo de orden 1: la totalidad

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Joint_First_Child_600_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Joint_First_Child_600_00:
  # «salvo que estos tributen presentando una única declaración conjunta, en cuyo caso se aplicará en
  # la misma la totalidad del importe»: con `taxpayers_sharing_deduction = 1` el importe íntegro del
  # orden 1 es 600,00 (frente a los 300,00 del caso 2.1 con las mismas entradas en individual).
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $600.00
```

### 3.2 Conjunta con un hijo de orden 2

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Joint_Second_Child_750_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Joint_Second_Child_750_00:
  # Conjunta, hijo de orden 2: 750,00 / 1 = 750,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $750.00
```

### 3.3 Conjunta con un hijo de orden 3 y con uno de orden 4

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Joint_Third_Child_900_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Joint_Third_Child_900_00:
  # Conjunta, hijo de orden 3: 900,00 / 1 = 900,00 (el umbral «tercero» es el del tramo alto).
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 3 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Joint_Fourth_Child_900_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Joint_Fourth_Child_900_00:
  # Conjunta, hijo de orden 4: «tercero y sucesivos» → 900,00 / 1 = 900,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 4 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $900.00
```

### 3.4 El ejemplo del Manual: órdenes distintos en conjunta (675,00)

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Joint_Different_Order_675_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Joint_Different_Order_675_00:
  # Párrafo tercero: «Si dándose esta circunstancia la declaración fuere conjunta, la deducción será
  # la suma de lo que a cada uno correspondería si la declaración fuera individual». Él tiene un hijo
  # previo (orden 2) y el común para ella es el primero (orden 1). Cálculo a mano:
  # 750,00 / 2 = 375,00 (él) + 600,00 / 2 = 300,00 (ella) = 675,00: es el importe publicado por el
  # Manual de Renta 2025 para este matrimonio y no puede ser ni 750,00 (solo el orden propio) ni
  # 1.350,00 (las dos totalidades).
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Present content 1 }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $675.00
```

### 3.5 Conjunta con el mismo orden para los dos progenitores

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Joint_Same_Order_Second_750_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Joint_Same_Order_Second_750_00:
  # Si el número de hijos de cada progenitor no da lugar a importes diferentes, no entra el párrafo
  # tercero y la conjunta aplica la totalidad del párrafo segundo. Cálculo a mano: 750,00 / 2 =
  # 375,00 + 750,00 / 2 = 375,00 → 750,00, que coincide con el importe íntegro del orden 2.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Present content 2 }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $750.00
```

### 3.6 Conjunta con órdenes distintos y parto múltiple

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Joint_Different_Order_Multiple_Birth_735_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Joint_Different_Order_Multiple_Birth_735_00:
  # Párrafos tercero y cuarto combinados: el incremento de 60,00 entra en el importe de cada hijo
  # antes de la suma de las mitades. Cálculo a mano: (750,00 + 60,00) / 2 = 405,00 (él, orden 2) +
  # (600,00 + 60,00) / 2 = 330,00 (ella, orden 1) = 735,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: true -- other_parent_child_order: Present content 1 }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $735.00
```

### 3.7 Conjunta con órdenes 3 y 1: tramo plano frente al primero

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Joint_Own_Third_Other_First_750_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Joint_Own_Third_Other_First_750_00:
  # Párrafo tercero con un orden propio que ya cae en «tercero y sucesivos». Cálculo a mano:
  # 900,00 / 2 = 450,00 + 600,00 / 2 = 300,00 = 750,00 (no 900,00 ni 1.500,00).
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 3 -- multiple_birth: false -- other_parent_child_order: Present content 1 }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $750.00
```

### 3.8 Conjunta con dos hijos de órdenes 1 y 2

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Joint_Two_Children_1_350_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Joint_Two_Children_1_350_00:
  # Conjunta sin reparto: 600,00 + 750,00 = 1.350,00 (el doble del caso 2.6, como manda el párrafo
  # segundo: la conjunta aplica «la totalidad del importe»).
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,350.00
```

### 3.9 Conjunta con tres hijos de órdenes 1, 2 y 3

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Joint_Three_Children_2_250_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Joint_Three_Children_2_250_00:
  # 600,00 + 750,00 + 900,00 = 2.250,00 (el doble de los 1.125,00 del caso 2.7).
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Absent };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 3 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $2,250.00
```

## 4. Clases de entrada obligatorias del ticket

### 4.1 `empty_and_singleton_list`: lista vacía y lista de un solo elemento

La lista de un solo elemento son los casos 2.1 a 2.5 y 2.12 (`[ … ]` sin `;`). El extremo vacío:

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Empty_List_0_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Empty_List_0_00:
  # `empty_and_singleton_list`: sin hijos nacidos o adoptados en el periodo no hay sumando que
  # añadir y la deducción es 0,00 (suelo de toda deducción, ADR 003 §4.1), sin `Conflict` por lista
  # vacía.
  definition result.born_or_adopted_children equals []
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $0.00
```

### 4.2 `zero_divisor`: el divisor blindado a 1

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Zero_Divisor_0_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Zero_Divisor_0_00:
  # `zero_divisor` sobre el divisor del ticket: `taxpayers_sharing_deduction` está fuera de su
  # precondición (>= 1) y vale 0. El divisor se protege con `Integer.max of …, 1` (ADR 003 §3.e.2),
  # así que la lista vacía no divide por cero y sigue en 0,00.
  definition result.born_or_adopted_children equals []
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.birth_or_adoption_deduction = $0.00
```

## 5. Casos límite del suelo y de la suma

### 5.1 Un hijo, importe mínimo en juego (600,00) frente al siguiente tramo

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Joint_First_And_Threshold_Step_1_350_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Joint_First_And_Threshold_Step_1_350_00:
  # Coherencia del escalón entre a) y b): un hijo de orden 1 más otro de orden 2 en conjunta dan
  # 600,00 + 750,00 = 1.350,00; el salto por el segundo hijo es de 150,00, que es la diferencia
  # 750,00 − 600,00 del texto (y no 60,00, que es solo el incremento del parto múltiple).
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 2 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,350.00
```

### 5.2 Parto múltiple de un hijo de orden 1 en individual: la mitad del incremento

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_First_Child_Multiple_Birth_330_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_First_Child_Multiple_Birth_330_00:
  # El incremento de 60,00 del párrafo cuarto también se reparte por mitad porque es parte del
  # «importe de la deducción». Cálculo a mano: (600,00 + 60,00) / 2 = 330,00.
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: true -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $330.00
```

### 5.3 Orden 1 y orden 3 en individual: el tramo alto multiplica por 1,5 el primero

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR04_Individual_First_And_Third_750_00:
  output result scope LaRioja_birth_and_adoption_deduction.LaRiojaBirthOrAdoptionDeduction
scope Test_Oracle_LaRioja_W2LR04_Individual_First_And_Third_750_00:
  # 300,00 (orden 1) + 450,00 (orden 3) = 750,00: dos hijos, uno de cada escalón extremo, cuestan
  # en la individual lo mismo que un único hijo de orden 2 en la conjunta (caso 3.2).
  definition result.born_or_adopted_children equals
      [LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 1 -- multiple_birth: false -- other_parent_child_order: Absent };
       LaRioja_birth_and_adoption_deduction.LaRiojaBornOrAdoptedChild { -- child_order: 3 -- multiple_birth: false -- other_parent_child_order: Absent }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $750.00
```
