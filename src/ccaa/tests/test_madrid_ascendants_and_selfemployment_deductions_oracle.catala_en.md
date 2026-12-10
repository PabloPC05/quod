> Using Madrid_ascendants_and_selfemployment_deductions

# Tests (Oracle) — W2-M-08 Deducción por cuidado de ascendientes y para el fomento del autoempleo de jóvenes menores de 35 años (arts. 7 bis y 16)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, norma
`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), artículos 7 bis y 16, y
desde la `catala-metadata` congelada del ticket (huella
`032a864ed9aab623b0d4fa6279ddc4e5ac0a983112e01b5be27a705467ea9bf0`). No se ha leído ni ejecutado el
módulo del Coder ni sus tests: si algún caso falla, el hallazgo es que la implementación (o la spec
congelada) no reproduce el BOE, y se escala con el cierre JSON.

## Texto de partida (cita literal)

- Art. 7 bis.1: «Los contribuyentes podrán aplicar una deducción de 515,50 euros por cada
  ascendiente mayor de 65 años o con discapacidad, por el que puedan aplicarse el mínimo por
  ascendientes a que se refiere el artículo 59 de la Ley 35/2006, de 28 noviembre.»
- Art. 7 bis.2: «Cuando dos o más contribuyentes tengan derecho a la aplicación de la deducción
  respecto de los mismos ascendientes, su importe se prorrateará entre ellos por partes iguales.»
- Art. 16, párrafo primero: «Los contribuyentes menores de treinta y cinco años que causen alta por
  primera vez en el Censo de Empresarios, Profesionales y Retenedores […] podrán aplicar una
  deducción en la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas de
  1.031 euros.»
- Art. 16, párrafo segundo: «La deducción se practicará en el periodo impositivo en que se produzca
  el alta en el citado censo y serán requisitos necesarios para la aplicación de la misma que la
  actividad se desarrolle principalmente en el territorio de la Comunidad de Madrid y que el
  contribuyente se mantenga en el citado censo durante al menos un año desde el alta.»
- Art. 18.1, párrafo primero: «Solo tendrán derecho a la aplicación de las deducciones establecidas
  en los artículos 6, 7 y 8 […]» — **no nombra los artículos 7 bis ni 16**, y el párrafo segundo
  solo añade el artículo 4. La `catala-metadata` congelada lo refleja al no declarar ninguna
  entrada de límite de base imponible en ninguno de los dos `scope` de este ticket, y el Oracle no
  inventa límites que el texto no impone.

## Cuentas a mano

### Art. 7 bis — una sola magnitud compuesta

El importe del art. 7 bis es **una única cadena**: `515,50 × nº de ascendientes con derecho ÷ nº de
contribuyentes con derecho`, calculada entera en `decimal` y convertida a `money` **una sola vez**
(ADR 003 §3.d.1 y nota 2 del ticket). La cuantía legal, 515,50, y el número de ascendientes son
exactos en céntimos; la única fuente de fracción es el divisor, de modo que la frontera del céntimo
se prueba ahí y no en la cuantía.

| Escenario | Cuenta exacta en `decimal` | `money` (céntimo más próximo, mitad al alza) | Redondeo por ascendiente (alternativa) |
| :--- | ---: | ---: | ---: |
| 1 ascendiente, 1 contribuyente | 515,50 ÷ 1 = 515,5 | $515.50 | $515.50 |
| 2 ascendientes, 1 contribuyente | 2 × 515,50 = 1.031,00 | $1,031.00 | $1,031.00 |
| 3 ascendientes, 1 contribuyente | 3 × 515,50 = 1.546,50 | $1,546.50 | $1,546.50 |
| 5 ascendientes, 1 contribuyente | 5 × 515,50 = 2.577,50 | $2,577.50 | $2,577.50 |
| 0 ascendientes | 0 × 515,50 = 0 | $0 | $0 |
| 1 ascendiente entre 2 | 515,50 ÷ 2 = 257,75 | $257.75 | $257.75 |
| 1 ascendiente entre 5 | 515,50 ÷ 5 = 103,10 | $103.10 | $103.10 |
| 1 ascendiente entre 10 | 515,50 ÷ 10 = 51,55 | $51.55 | $51.55 |
| 2 ascendientes entre 2 | 1.031,00 ÷ 2 = 515,50 | $515.50 | $515.50 |
| 3 ascendientes entre 2 | 1.546,50 ÷ 2 = 773,25 | $773.25 | $773.25 |
| 5 ascendientes entre 2 | 2.577,50 ÷ 2 = 1.288,75 | $1,288.75 | $1,288.75 |
| 2 ascendientes entre 4 | 1.031,00 ÷ 4 = 257,75 | $257.75 | $257.76 |
| 1 ascendiente entre 4 | 515,50 ÷ 4 = 128,875 | $128.88 (mitad exacta, al alza) | $128.88 |
| 1 ascendiente entre 3 | 515,50 ÷ 3 = 171,8333… | $171.83 | $171.83 |
| 1 ascendiente entre 6 | 515,50 ÷ 6 = 85,91666… | $85.92 | $85.92 |
| 1 ascendiente entre 7 | 515,50 ÷ 7 = 73,642857… | $73.64 | $73.64 |
| 1 ascendiente entre 8 | 515,50 ÷ 8 = 64,4375 | $64.44 | $64.44 |
| 1 ascendiente entre 9 | 515,50 ÷ 9 = 57,2777… | $57.28 | $57.28 |
| 1 ascendiente entre 12 | 515,50 ÷ 12 = 42,958333… | $42.96 | $42.96 |
| 3 ascendientes entre 4 | 1.546,50 ÷ 4 = 386,625 | $386.63 (mitad exacta, al alza) | $386.64 |
| 2 ascendientes entre 3 | 1.031,00 ÷ 3 = 343,6666… | $343.67 | $343.66 |
| 5 ascendientes entre 3 | 2.577,50 ÷ 3 = 859,1666… | $859.17 | $859.15 |
| 2 ascendientes entre 7 | 1.031,00 ÷ 7 = 147,285714… | $147.29 | $147.28 |
| 3 ascendientes entre 7 | 1.546,50 ÷ 7 = 220,928571… | $220.93 | $220.92 |
| 5 ascendientes entre 7 | 2.577,50 ÷ 7 = 368,214285… | $368.21 | $368.20 |
| 3 ascendientes entre 11 | 1.546,50 ÷ 11 = 140,590909… | $140.59 | $140.58 |

Comprobaciones de coherencia: 2 × 257,75 = 515,50; 2 × 773,25 = 1.546,50; 4 × 128,88 = 515,52 (el
redondeo por persona no reconstruye la cuantía legal, solo el redondeo único lo hace por
construcción); 3 × 515,50 = 1.546,50 y 7 × 515,50 = 3.608,50.

### Fronteras del céntimo: `u-0,01`, `u` y `u+0,01`

La cuantía de 515,50 no es una cota de ninguna entrada —ninguna entrada del contrato es un
importe—, así que no existe un `515,49`/`515,51` que probar sobre ella. La frontera de céntimo del
ticket está en el **cociente del art. 7 bis.2**, que es el único punto donde el módulo puede caer a
un lado u otro del céntimo, y se prueba en los tres lados de la mitad:

- **por debajo de la mitad** (`u-0,01` del céntimo superior): 73,642857… (÷ 7) → $73.64, y
  220,928571… (÷ 7) → $220.93, y 42,958333… (÷ 12) → $42.96;
- **mitad exacta, al alza** (`u`): 128,875 (÷ 4) → $128.88 y 386,625 (÷ 4) → $386.63;
- **por encima de la mitad** (`u+0,01`): 85,91666… (÷ 6) → $85.92, 343,6666… (÷ 3) → $343.67 y
  171,8333… (÷ 3) → $171.83.

Los cocientes exactos en céntimos (÷ 2 = 257,75; ÷ 5 = 103,10; ÷ 10 = 51,55) fijan que el redondeo
no desplaza un resultado que ya es exacto.

### Art. 16 — importe fijo y cuatro condiciones

La cuantía del art. 16 es 1.031 euros sin producto ni división: el valor esperado solo puede ser
$1,031.00 o $0, y lo decide el juego de condiciones. No hay fracción de céntimo en ningún caso y
por eso el ticket no tiene aquí frontera de céntimo que probar.

**Frontera de la edad.** «Menores de treinta y cinco años» es `completed_age < 35` (ADR 003 §1.1,
fila «menor de N años»; ADR 002): el día del trigésimo quinto aniversario **no** cumple y el día
anterior sí. Se prueban los cuatro puntos de `AGENTS.md` §3 para ese umbral: `0` años (extremo
inferior de la edad), `u-1` (34 años), `u` (35 años) y `u+1` (36 años), más los dos extremos
alejados (30 y 100 años). La edad entra como entero cumplido, de modo que no existe `34,99` ni
`35,01` en el contrato: el escalón del umbral es el par 34/35 y no un céntimo de año.

**Las tres condiciones del párrafo segundo son acumulativas.** «Serán requisitos necesarios para la
aplicación de la misma que la actividad se desarrolle principalmente en el territorio de la
Comunidad de Madrid **y** que el contribuyente se mantenga en el citado censo durante al menos un
año»: incumplir cualquiera de las tres condiciones (alta por primera vez, actividad en Madrid,
permanencia de un año) anula la deducción con independencia de las otras. Los ocho escenarios
booleanos cubren la tabla de verdad completa: un `true`/`true`/`true` con $1,031.00 y siete
combinaciones con $0.

**El 65 del art. 7 bis.1 no es una entrada de este `scope`.** El umbral de 65 años (o la
discapacidad, cualquiera que sea la edad) califica al ascendiente dentro del mínimo por
ascendientes del art. 59 LIRPF, que es materia de la Oleada 1 (`Minimo_personal`,
`AllowanceGeneratingAscendants`, y el módulo autonómico del mínimo). Este `scope` recibe ya el
número de ascendientes por los que el contribuyente «pueda aplicarse el mínimo por ascendientes»,
como dice la nota 1 del ticket, así que aquí no hay 64/65/66 que probar sobre una edad de
ascendiente: inventar una entrada de edad sería contradecir la spec congelada.

### Clase de entrada `zero_divisor`

El único divisor del ticket es `taxpayers_sharing_deduction` (art. 7 bis.2). La nota 2 de la spec
dice que se protege con `Integer.max of 1, …`, así que un divisor `0` **no puede cambiar el
importe**: se comporta como divisor 1. La ley no regula el caso (un reparto «en partes iguales»
entre cero declarantes no existe) y la única evidencia del comportamiento es esa nota y el
precedente de `Minimo_personal`, nota 3 de su cabecera; queda como duda documentada en el cierre
JSON. Los escenarios `*_Divisor_Zero_*` fijan importe íntegro, no cero y no error, y los
`*_Divisor_Negative_*` fijan que la cota inferior también absorbe los negativos, que es lo que
significa `Integer.max of 1, …`.

### Lo que este ticket no tiene

- **No hay escala autonómica ni columna «cuota íntegra»** que contrastar: los arts. 7 bis y 16 son
  deducciones de cuota, no tarifas. El prompt del rol pide esa cobertura de forma genérica; el
  cuadro del art. 1 y su columna de cuota íntegra son materia de `W2-M-01`
  (`Madrid_regional_gross_tax`) y aquí no se inventan, igual que en `W2-M-05`.
- **No hay cadena de excepciones ni `label`**: la `catala-metadata` congelada no declara ninguna
  `exception` en ninguno de los dos `scope`, y el texto tampoco hace prevalecer un supuesto sobre
  otro. El único reparto es el del art. 7 bis.2, que no excluye a nadie: divide.
- **No hay límite de base imponible** (art. 18.1 no nombra los arts. 7 bis ni 16), de modo que no
  se pasan los booleanos de `W2-M-17`.

## Artículo 7 bis.1 — cuantía por ascendiente con divisor 1

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_One_Sole_Taxpayer:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_One_Sole_Taxpayer:
  # Art. 7 bis.1: 515,50 euros por un ascendiente, sin concurrencia de contribuyentes
  # (singleton del recuento): 515,50 ÷ 1 = $515.50.
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ascendants_care_deduction = $515.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Two_Sole_Taxpayer:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Two_Sole_Taxpayer:
  # «Por cada ascendiente»: 2 × 515,50 = $1,031.00.
  definition result.entitled_ascendants_count equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ascendants_care_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Three_Sole_Taxpayer:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Three_Sole_Taxpayer:
  # 3 × 515,50 = $1,546.50, producto exacto en céntimos.
  definition result.entitled_ascendants_count equals 3
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ascendants_care_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Five_Sole_Taxpayer:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Five_Sole_Taxpayer:
  # 5 × 515,50 = $2,577.50: el producto no acumula fracción aun con cinco ascendientes.
  definition result.entitled_ascendants_count equals 5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ascendants_care_deduction = $2,577.50
```

## Artículo 7 bis.1 — punto `0` del recuento (lista vacía)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Zero_Ascendants:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Zero_Ascendants:
  # Frontera inferior del recuento: ningún ascendiente con derecho al mínimo del art. 59
  # LIRPF, luego ninguna deducción (0 × 515,50 = $0), aun con un único contribuyente.
  definition result.entitled_ascendants_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ascendants_care_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Zero_Ascendants_Three_Shareholders:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Zero_Ascendants_Three_Shareholders:
  # Reparto de nada entre tres: 0 ÷ 3 = $0, no un error de división.
  definition result.entitled_ascendants_count equals 0
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.ascendants_care_deduction = $0
```

## Artículo 7 bis.2 — prorrateo exacto en céntimos

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Two_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Two_Taxpayers:
  # «Prorrateará entre ellos por partes iguales»: 515,50 ÷ 2 = $257.75, sin fracción.
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.ascendants_care_deduction = $257.75
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Five_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Five_Taxpayers:
  # 515,50 ÷ 5 = $103.10 exacto.
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 5
  assertion result.ascendants_care_deduction = $103.10
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Ten_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Ten_Taxpayers:
  # 515,50 ÷ 10 = $51.55 exacto: divisor que agota los dos decimales sin redondear.
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 10
  assertion result.ascendants_care_deduction = $51.55
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Two_Ascendants_Two_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Two_Ascendants_Two_Taxpayers:
  # Dos ascendientes compartidos por dos contribuyentes: 1.031,00 ÷ 2 = $515.50. El reparto es
  # sobre el total por ascendientes, no por ascendiente y contribuyente.
  definition result.entitled_ascendants_count equals 2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.ascendants_care_deduction = $515.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Three_Ascendants_Two_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Three_Ascendants_Two_Taxpayers:
  # 3 × 515,50 = 1.546,50; 1.546,50 ÷ 2 = $773.25 exacto.
  definition result.entitled_ascendants_count equals 3
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.ascendants_care_deduction = $773.25
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Five_Ascendants_Two_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Five_Ascendants_Two_Taxpayers:
  # 5 × 515,50 = 2.577,50; 2.577,50 ÷ 2 = $1,288.75 exacto.
  definition result.entitled_ascendants_count equals 5
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.ascendants_care_deduction = $1,288.75
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Two_Ascendants_Four_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Two_Ascendants_Four_Taxpayers:
  # 1.031,00 ÷ 4 = 257,75 exacto. El redondeo por ascendiente daría 2 × 128,88 = 257,76: la
  # aserción separa las dos cadenas ya en un cociente sin fracción.
  definition result.entitled_ascendants_count equals 2
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.ascendants_care_deduction = $257.75
```

## Artículo 7 bis.2 — frontera del céntimo del cociente

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Four_Taxpayers_Half_Up:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Four_Taxpayers_Half_Up:
  # Mitad exacta de céntimo: 515,50 ÷ 4 = 128,875 → $128.88 (alejándose de cero, ADR 003
  # §3.d.1). Truncar daría 128,87.
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.ascendants_care_deduction = $128.88
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Three_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Three_Taxpayers:
  # 515,50 ÷ 3 = 171,8333…: el tercer decimal (3) está por debajo de la mitad → $171.83.
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.ascendants_care_deduction = $171.83
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Six_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Six_Taxpayers:
  # 515,50 ÷ 6 = 85,91666…: el tercer decimal (6) está por encima de la mitad → $85.92.
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 6
  assertion result.ascendants_care_deduction = $85.92
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Seven_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Seven_Taxpayers:
  # 515,50 ÷ 7 = 73,642857…: por debajo de la mitad → $73.64, y no 73,65.
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.ascendants_care_deduction = $73.64
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Eight_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Eight_Taxpayers:
  # 515,50 ÷ 8 = 64,4375 → $64.44: mitad superada por el cuarto decimal exacto.
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 8
  assertion result.ascendants_care_deduction = $64.44
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Nine_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Nine_Taxpayers:
  # 515,50 ÷ 9 = 57,2777… → $57.28.
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 9
  assertion result.ascendants_care_deduction = $57.28
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Twelve_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_One_Ascendant_Twelve_Taxpayers:
  # 515,50 ÷ 12 = 42,958333… → $42.96 (por debajo de la mitad del céntimo, luego no redondea
  # hacia arriba pese al 95 del cuarto decimal).
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 12
  assertion result.ascendants_care_deduction = $42.96
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Two_Ascendants_Three_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Two_Ascendants_Three_Taxpayers:
  # 1.031,00 ÷ 3 = 343,6666… → $343.67. Redondeo único frente al redondeo por ascendiente
  # (2 × 171,83 = 343,66): un céntimo de diferencia, ADR 003 §3.d.1.
  definition result.entitled_ascendants_count equals 2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.ascendants_care_deduction = $343.67
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Three_Ascendants_Four_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Three_Ascendants_Four_Taxpayers:
  # 1.546,50 ÷ 4 = 386,625 → $386.63 (mitad exacta, al alza). La cadena por ascendiente daría
  # 3 × 128,88 = 386,64: la aserción discrimina las dos cadenas.
  definition result.entitled_ascendants_count equals 3
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.ascendants_care_deduction = $386.63
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Five_Ascendants_Three_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Five_Ascendants_Three_Taxpayers:
  # 2.577,50 ÷ 3 = 859,1666… → $859.17. Por ascendiente: 5 × 171,83 = 859,15 (dos céntimos de
  # diferencia, la mayor separación de la tabla).
  definition result.entitled_ascendants_count equals 5
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.ascendants_care_deduction = $859.17
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Two_Ascendants_Seven_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Two_Ascendants_Seven_Taxpayers:
  # 1.031,00 ÷ 7 = 147,285714… → $147.29.
  definition result.entitled_ascendants_count equals 2
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.ascendants_care_deduction = $147.29
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Three_Ascendants_Seven_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Three_Ascendants_Seven_Taxpayers:
  # 1.546,50 ÷ 7 = 220,928571… → $220.93. Por ascendiente: 3 × 73,64 = 220,92.
  definition result.entitled_ascendants_count equals 3
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.ascendants_care_deduction = $220.93
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Five_Ascendants_Seven_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Five_Ascendants_Seven_Taxpayers:
  # 2.577,50 ÷ 7 = 368,214285… → $368.21. Por ascendiente: 5 × 73,64 = 368,20.
  definition result.entitled_ascendants_count equals 5
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.ascendants_care_deduction = $368.21
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Three_Ascendants_Eleven_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Three_Ascendants_Eleven_Taxpayers:
  # 1.546,50 ÷ 11 = 140,590909… → $140.59. Por ascendiente: 3 × 46,86 = 140,58; el divisor 11
  # no divide exactamente 515,50 y la cadena única vuelve a ganar un céntimo.
  definition result.entitled_ascendants_count equals 3
  definition result.taxpayers_sharing_deduction equals 11
  assertion result.ascendants_care_deduction = $140.59
```

## Clase de entrada `zero_divisor` — divisor 0 y divisor negativo

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Divisor_Zero_One_Ascendant:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Divisor_Zero_One_Ascendant:
  # zero_divisor: `Integer.max of 1, …` sobre taxpayers_sharing_deduction deja el divisor en 1,
  # luego 515,50 ÷ 1 = $515.50 (importe íntegro, no cero ni error).
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.ascendants_care_deduction = $515.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Divisor_Zero_Three_Ascendants:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Divisor_Zero_Three_Ascendants:
  # zero_divisor con tres ascendientes: 3 × 515,50 = $1,546.50, el acotado se aplica antes de
  # multiplicar o después, pero nunca divide por cero.
  definition result.entitled_ascendants_count equals 3
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.ascendants_care_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Ascendants_Divisor_Negative:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_Oracle_Madrid_W2M08_Ascendants_Divisor_Negative:
  # Fuera de contrato por abajo: -2 se acota a 1 con `Integer.max of 1, …`, luego $515.50 y no
  # un importe negativo (la deducción no puede restar cuota).
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.ascendants_care_deduction = $515.50
```

## Artículo 16 — 1.031 euros y la frontera de la edad

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_Age_34_All_Requirements:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_Age_34_All_Requirements:
  # `u-1` del umbral (34 < 35) con los tres requisitos del párrafo segundo cumplidos:
  # $1,031.00.
  definition result.taxpayer_age equals 34
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_Age_35_All_Requirements:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_Age_35_All_Requirements:
  # `u` del umbral: «menores de treinta y cinco años» es `completed_age < 35`, así que el día del
  # trigésimo quinto aniversario ya no cumple y la deducción es $0 aunque todo lo demás se cumpla.
  definition result.taxpayer_age equals 35
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_Age_36_All_Requirements:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_Age_36_All_Requirements:
  # `u+1` del umbral: 36 años queda fuera → $0.
  definition result.taxpayer_age equals 36
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_Age_0_All_Requirements:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_Age_0_All_Requirements:
  # Extremo inferior de la edad: `0` cumple `0 < 35` y la deducción es $1,031.00 (el texto no fija
  # edad mínima para el alta censal).
  definition result.taxpayer_age equals 0
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_Age_30_All_Requirements:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_Age_30_All_Requirements:
  # Punto intermedio de la edad, lejos de la frontera: $1,031.00.
  definition result.taxpayer_age equals 30
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_Age_100_All_Requirements:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_Age_100_All_Requirements:
  # Extremo superior de la edad, muy por encima del umbral: $0.
  definition result.taxpayer_age equals 100
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $0
```

## Artículo 16 — tabla de verdad de los tres requisitos (edad 34)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_Not_First_Registration:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_Not_First_Registration:
  # «Causen alta por primera vez» incumplido: un alta posterior a la primera no da derecho → $0
  # aunque la actividad esté en Madrid y se mantenga el año.
  definition result.taxpayer_age equals 34
  definition result.first_census_registration equals false
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_Activity_Not_In_Madrid:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_Activity_Not_In_Madrid:
  # «La actividad se desarrolle principalmente en el territorio de la Comunidad de Madrid»
  # incumplido → $0.
  definition result.taxpayer_age equals 34
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals false
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_Not_Registered_One_Year:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_Not_Registered_One_Year:
  # «Se mantenga en el citado censo durante al menos un año desde el alta» incumplido → $0.
  definition result.taxpayer_age equals 34
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals false
  assertion result.young_selfemployment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_Only_One_Year_Kept:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_Only_One_Year_Kept:
  # Combinación (false, false, true): dos requisitos incumplidos → $0.
  definition result.taxpayer_age equals 34
  definition result.first_census_registration equals false
  definition result.activity_mainly_in_madrid equals false
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_Only_Activity_In_Madrid:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_Only_Activity_In_Madrid:
  # Combinación (false, true, false) → $0.
  definition result.taxpayer_age equals 34
  definition result.first_census_registration equals false
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals false
  assertion result.young_selfemployment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_Only_First_Registration:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_Only_First_Registration:
  # Combinación (true, false, false) → $0: el alta por primera vez, sola, no basta.
  definition result.taxpayer_age equals 34
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals false
  definition result.registered_for_one_year equals false
  assertion result.young_selfemployment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_No_Requirements:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_No_Requirements:
  # Combinación (false, false, false) con edad que sí cumple: sin ningún requisito, $0.
  definition result.taxpayer_age equals 34
  definition result.first_census_registration equals false
  definition result.activity_mainly_in_madrid equals false
  definition result.registered_for_one_year equals false
  assertion result.young_selfemployment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M08_Young_Not_First_Registration_Age_35:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_Oracle_Madrid_W2M08_Young_Not_First_Registration_Age_35:
  # Las dos causas a la vez (edad fuera y alta no inicial): $0. El módulo no debe premiar una
  # condición cumplida cuando la otra falta.
  definition result.taxpayer_age equals 35
  definition result.first_census_registration equals false
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $0
```
