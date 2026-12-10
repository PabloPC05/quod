> Using Madrid_birth_and_adoption_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-M-05 Deducción por nacimiento o adopción de hijos y por adopción internacional (arts. 4 y 5)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, norma
`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), artículos 4, 5 y 18.1. No
se ha leído ni ejecutado el módulo del Coder ni sus tests: si algún caso falla, el hallazgo es que
la implementación (o la `catala-metadata` congelada) no reproduce el BOE, y se escala con el cierre
JSON.

## Texto de partida (cita literal)

- Art. 4.1: «Los contribuyentes podrán deducir 721,70 euros por cada hijo nacido o adoptado tanto en
  el período impositivo en el que se produzca el nacimiento o la adopción como en cada uno de los
  dos períodos impositivos siguientes.»
- Art. 4.2: «En el caso de partos o adopciones múltiples la cuantía correspondiente al primer
  período impositivo en que se aplique la deducción se incrementará en 721,70 euros por cada hijo.»
- Art. 4.3: «Solo tendrán derecho a practicar la deducción los padres que convivan con los hijos
  nacidos o adoptados. Cuando los hijos nacidos o adoptados convivan con ambos progenitores el
  importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos
  si optaran por tributación individual.»
- Art. 5.1: «En el supuesto de adopción internacional, los contribuyentes podrán deducir 721,70
  euros por cada hijo adoptado en el período impositivo.»
- Art. 5.3: «Cuando el niño adoptado conviva con ambos padres adoptivos el importe de la deducción
  se incrementará en un 50 % sobre la cifra establecida en los apartados anteriores, y se
  prorrateará por partes iguales en la declaración de cada uno de ellos si optaran por tributación
  individual.»
- Art. 18.1, párrafo segundo: «Solo tendrán derecho a la aplicación de la deducción establecida en
  el artículo 4 los contribuyentes cuya base imponible […] no sea superior a 30.930 euros en
  tributación individual o a 37.322,20 euros en tributación conjunta.»
- Art. 18.1, párrafo tercero: «[…] no se tendrá derecho a la aplicación de las deducciones
  contenidas en los artículos 4 y 8 cuando la suma de las bases imponibles de todos los miembros de
  la unidad familiar […] sea superior a 61.860 euros.»

## Cuentas a mano

Las dos cuantías legales son múltiplos exactos de un céntimo, así que **toda la aritmética del
ticket es exacta salvo la del prorrateo**, que es la única fuente de fracción de céntimo. En
`decimal`:

| Concepto | Operación | `decimal` exacto | `money` (ADR 003 §3.d.1: al céntimo más próximo, mitad al alza) |
| :--- | :--- | ---: | ---: |
| Cuantía del art. 4.1, un hijo | 721,70 | 721,70 | $721.70 |
| Art. 4.1, dos hijos | 2 × 721,70 | 1.443,40 | $1,443.40 |
| Art. 4.1, tres hijos | 3 × 721,70 | 2.165,10 | $2,165.10 |
| Art. 4.1, siete hijos | 7 × 721,70 | 5.051,90 | $5,051.90 |
| Art. 4.2, primer período, dos hijos | 2 × (721,70 + 721,70) | 2.887,40 | $2,887.40 |
| Art. 4.2, primer período, tres hijos | 3 × 1.443,40 | 4.330,20 | $4,330.20 |
| Art. 4.2, segundo/tercer período, dos hijos | 2 × 721,70 | 1.443,40 | $1,443.40 |
| Coeficiente del art. 5.3 | 1 + 50 % | 1,5 | — |
| Art. 5.3, un hijo, ambos padres | 721,70 × 1,5 | 1.082,55 | $1,082.55 |
| Art. 5.3, dos hijos, ambos padres | 2 × 1.082,55 | 2.165,10 | $2,165.10 |
| Art. 5.3, tres hijos, ambos padres | 3 × 1.082,55 | 3.247,65 | $3,247.65 |
| Prorrateo, un hijo entre 2 | 721,70 ÷ 2 | 360,85 | $360.85 |
| Prorrateo, un hijo entre 7 | 721,70 ÷ 7 | 103,10 | $103.10 |
| Prorrateo, un hijo entre 4 | 721,70 ÷ 4 | 180,425 | $180.43 (mitad exacta, al alza) |
| Prorrateo, un hijo entre 8 | 721,70 ÷ 8 | 90,2125 | $90.21 (por debajo de la mitad) |
| Prorrateo, un hijo entre 3 | 721,70 ÷ 3 | 240,5666… | $240.57 (por encima de la mitad) |
| Prorrateo, dos hijos entre 3 | 1.443,40 ÷ 3 | 481,1333… | $481.13 |
| Prorrateo, tres hijos entre 4 | 2.165,10 ÷ 4 | 541,275 | $541.28 (mitad exacta, al alza) |
| Prorrateo, tres hijos entre 3 | 2.165,10 ÷ 3 | 721,70 | $721.70 |
| Prorrateo, tres hijos múltiples entre 3 | 4.330,20 ÷ 3 | 1.443,40 | $1,443.40 |
| Prorrateo, tres hijos múltiples entre 4 | 4.330,20 ÷ 4 | 1.082,55 | $1,082.55 |
| Prorrateo, dos hijos múltiples entre 2 | 2.887,40 ÷ 2 | 1.443,40 | $1.443.40 |
| Prorrateo, siete hijos entre 2 | 5.051,90 ÷ 2 | 2.525,95 | $2,525.95 |
| Art. 5, un hijo entre 2 | 1.082,55 ÷ 2 | 541,275 | $541.28 (mitad exacta, al alza) |
| Art. 5, un hijo entre 3 | 1.082,55 ÷ 3 | 360,85 | $360.85 |
| Art. 5, un hijo entre 7 | 1.082,55 ÷ 7 | 154,65 | $154.65 |
| Art. 5, un hijo entre 4 | 1.082,55 ÷ 4 | 270,6375 | $270.64 |
| Art. 5, un hijo entre 8 | 1.082,55 ÷ 8 | 135,31875 | $135.32 |
| Art. 5, dos hijos entre 3 | 2.165,10 ÷ 3 | 721,70 | $721.70 |
| Art. 5, tres hijos entre 4 | 3.247,65 ÷ 4 | 811,9125 | $811.91 |

Comprobación de las cuantías redondas: 7 × 103,10 = 721,70; 7 × 154,65 = 1.082,55; 3 × 240,57 =
721,71 (el redondeo por hijo difiere del redondeo único, ver más abajo); 3 × 721,70 = 2.165,10;
4 × 1.082,55 = 4.330,20.

## Por qué el umbral $721.70 y el 50 % no tienen `u±0,01` de entrada

$721.70 y 50 % son **cuantías legales**, no cotas de una magnitud de entrada: la ley no condiciona
ningún resultado a superar o no superar 721,70 euros, y ninguna de las entradas del contrato es un
importe. Las únicas entradas son `children_count` (entero), tres booleanos de hecho, la modalidad
de tributación y el número de cotitulares. Por tanto el `u-0,01`/`u`/`u+0,01` **de la cuantía no
existe**: no hay ningún valor de entrada al que restarle un céntimo. Lo que sí tiene frontera de
céntimo es el **único paso que produce fracción**, el prorrateo, y ahí se prueba en los tres puntos
del céntimo:

- `u-0,01` del céntimo inferior: cociente 90,2125 (÷ 8) → $90.21, no $90.22.
- `u` exacto en el céntimo: cociente 103,10 (÷ 7) → $103.10, sin round-trip.
- mitad exacta de céntimo: 180,425 (÷ 4) y 541,275 (÷ 4) → $180.43 y $541.28, mitad al alza.
- `u+0,01` por encima de la mitad: 240,5666… (÷ 3) → $240.57.

De la misma manera, el 50 % del art. 5.3 se prueba en su frontera booleana (convivencia con ambos
padres adoptivos: `false` → 721,70 por hijo; `true` → 1.082,55 por hijo, exactamente el 50 % más:
721,70 × 1,5 = 1.082,55, y el incremento 360,85 es la mitad exacta de 721,70) y en el céntimo
vecino al coeficiente, que se alcanza por el prorrateo (541,275 → $541.28 frente a 541,2749 → $541.27).

## Frontera del `0` y de la lista vacía/singleton

`children_count` y `adopted_children_count` son enteros: el punto `0` se prueba con cero hijos (la
cuantía se anula) y el singleton con un hijo, que es el caso que fija la cuantía unidad (721,70).

## Clase de entrada `zero_divisor`

El divisor del prorrateo es `taxpayers_sharing_deduction`. La nota de la spec lo declara entero
`>= 1` y protegido con `Integer.max of 1, …`, así que un divisor `0` **no puede cambiar el
importe**: se comporta como divisor 1. Es la única lectura posible sin introducir una división por
cero; la ley no dice nada (un reparto «en partes iguales» entre cero declarantes no existe) y el
caso queda como duda documentada en el cierre JSON. Los escenarios `*_Zero_Divisor_*` fijan ese
comportamiento: importe íntegro, no cero y no error.

## Redondeo único (ADR 003 §3.d.1) frente a redondeo por hijo

El prorrateo del art. 4.3 y del art. 5.3 es una sola magnitud legal: la cuantía por hijo se
compone en `decimal` con el coeficiente (incremento del 50 % y reparto) y se convierte a `money`
una sola vez. Los tres escenarios que separan las dos cadenas valen un céntimo:

| Escenario | Redondeo único (correcto) | Redondeo por hijo (incorrecto) |
| :--- | ---: | ---: |
| Art. 4, 3 hijos, ambos progenitores, individual, 4 declarantes | 2.165,10 ÷ 4 = 541,275 → $541.28 | 721,70 ÷ 4 = 180,425 → 180,43; × 3 = $541.29 |
| Art. 4, 3 hijos, ambos progenitores, individual, 3 declarantes | 2.165,10 ÷ 3 = 721,70 → $721.70 | 721,70 ÷ 3 = 240,5666 → 240,57; × 3 = $721.71 |
| Art. 5, 3 hijos, ambos padres adoptivos, individual, 4 declarantes | 3.247,65 ÷ 4 = 811,9125 → $811.91 | 1.082,55 ÷ 4 = 270,6375 → 270,64; × 3 = $811.92 |

## Compatibilidad de los arts. 4 y 5 (art. 5.2)

El art. 5.2 declara la deducción por adopción internacional «compatible con la deducción por
nacimiento o adopción de hijos regulada en el artículo 4». En el contrato congelado eso se traduce
en que **no hay ninguna `exception` entre los dos `scopes`**: se calculan por separado y se suman
fuera del módulo. Este fichero no puede (ni debe) aseverar la suma: prueba cada `scope` con sus
entradas completas, también en los escenarios de adopción internacional, para que la auditoría
compruebe que ninguna de las dos deducciones se anula por la presencia de la otra.

## Artículo 4 — cuantía base y punto 0

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_One_Child_First_Period:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_One_Child_First_Period:
  # Art. 4.1: 721,70 euros en el período del nacimiento. Singleton de hijos.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $721.70
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_One_Child_Third_Period:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_One_Child_Third_Period:
  # Art. 4.1: la misma cuantía «en cada uno de los dos períodos impositivos siguientes»; el
  # incremento del art. 4.2 no se aplica porque no es el primer período.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $721.70
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Two_Children_Not_Multiple:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Two_Children_Not_Multiple:
  # Dos hijos de partos distintos: 2 × 721,70 = 1.443,40 (art. 4.1, sin incremento).
  definition result.children_count equals 2
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $1,443.40
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Seven_Children_Not_Multiple:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Seven_Children_Not_Multiple:
  # 7 × 721,70 = 5.051,90: el producto no tiene fracción de céntimo.
  definition result.children_count equals 7
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $5,051.90
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Zero_Children:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Zero_Children:
  # Punto 0 de la lista de hijos: sin hijos no hay cuantía (art. 4.1, «por cada hijo»).
  definition result.children_count equals 0
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Zero_Children_Multiple_First_Period:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Zero_Children_Multiple_First_Period:
  # El doble de nada sigue siendo cero: el incremento del art. 4.2 es por cada hijo.
  definition result.children_count equals 0
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $0
```

## Artículo 4.2 — parto o adopción múltiple: la cuantía se duplica en el primer período

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Multiple_Twins_First_Period:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Multiple_Twins_First_Period:
  # Parto de gemelos, primer período: 2 × (721,70 + 721,70) = 2.886,80.
  # (Auditoría streaming: el Oracle había escrito 2.887,40 por un error aritmético;
  # 1.443,40 × 2 = 2.886,80.)
  definition result.children_count equals 2
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals true
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $2,886.80
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Multiple_Twins_Second_Period:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Multiple_Twins_Second_Period:
  # El incremento del art. 4.2 solo alcanza «al primer período impositivo en que se aplique»:
  # en el segundo período vuelven 2 × 721,70 = 1.443,40.
  definition result.children_count equals 2
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals false
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $1,443.40
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Multiple_Triplets_First_Period:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Multiple_Triplets_First_Period:
  # Parto de trillizos, primer período: 3 × (721,70 + 721,70) = 4.330,20, no 3 × 721,70.
  definition result.children_count equals 3
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals true
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $4,330.20
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Multiple_Twins_First_Period_Shared_Two:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Multiple_Twins_First_Period_Shared_Two:
  # Gemelos, primer período, ambos progenitores e individual con dos declarantes:
  # 2.887,40 ÷ 2 = 1.443,40 exacto.
  definition result.children_count equals 2
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $1,443.40
```

## Artículo 4.3 — prorrateo: convivencia con ambos progenitores y tributación individual

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Both_Parents_Joint_No_Proration:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Both_Parents_Joint_No_Proration:
  # El prorrateo del art. 4.3 es solo «si optaran por tributación individual»: en conjunta se
  # deduce el importe íntegro 721,70 aunque convivan ambos progenitores.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $721.70
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Not_Both_Parents_Individual_No_Proration:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Not_Both_Parents_Individual_No_Proration:
  # Sin convivencia con ambos progenitores no hay reparto aunque se tribute individualmente:
  # 721,70 íntegros (art. 4.3, primera frase: solo deducen los padres que conviven con los hijos).
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $721.70
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_One_Taxpayer:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_One_Taxpayer:
  # Divisor 1: 721,70 ÷ 1 = 721,70 (u del divisor).
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $721.70
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_Two_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_Two_Taxpayers:
  # «por partes iguales» entre dos: 721,70 ÷ 2 = 360,85 exacto.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $360.85
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_Zero_Divisor:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_Zero_Divisor:
  # Clase de entrada zero_divisor: el divisor 0 se protege con Integer.max of 1, y el importe es
  # el íntegro (721,70). Ni cero ni error.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $721.70
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_Seven_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_Seven_Taxpayers:
  # 721,70 ÷ 7 = 103,10 exacto: el cociente vuelve a ser un número entero de céntimos.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $103.10
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_Three_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_Three_Taxpayers:
  # 721,70 ÷ 3 = 240,5666… → céntimo más próximo por encima de la mitad: 240,57.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $240.57
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_Eight_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_Eight_Taxpayers:
  # 721,70 ÷ 8 = 90,2125 → por debajo de la mitad del céntimo: 90,21 (no 90,22).
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 8
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $90.21
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_Four_Taxpayers_Half_Cent:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Both_Parents_Individual_Four_Taxpayers_Half_Cent:
  # 721,70 ÷ 4 = 180,425: mitad exacta de céntimo, que se resuelve al alza (ADR 003 §3.d.1).
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 4
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $180.43
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Two_Children_Individual_Three_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Two_Children_Individual_Three_Taxpayers:
  # 1.443,40 ÷ 3 = 481,1333… → 481,13.
  definition result.children_count equals 2
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $481.13
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Three_Children_Individual_Three_Taxpayers_Single_Rounding:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Three_Children_Individual_Three_Taxpayers_Single_Rounding:
  # 2.165,10 ÷ 3 = 721,70 exacto con un solo redondeo; redondear por hijo daría
  # 240,57 × 3 = 721,71 (ADR 003 §3.d.1).
  definition result.children_count equals 3
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $721.70
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Three_Children_Individual_Four_Taxpayers_Single_Rounding:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Three_Children_Individual_Four_Taxpayers_Single_Rounding:
  # 2.165,10 ÷ 4 = 541,275 → 541,28 con un solo redondeo; redondear por hijo daría
  # 180,43 × 3 = 541,29.
  definition result.children_count equals 3
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 4
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $541.28
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Three_Children_Multiple_Individual_Three_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Three_Children_Multiple_Individual_Three_Taxpayers:
  # Trillizos, primer período y reparto entre tres: 4.330,20 ÷ 3 = 1.443,40 exacto.
  definition result.children_count equals 3
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $1,443.40
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Three_Children_Multiple_Individual_Four_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Three_Children_Multiple_Individual_Four_Taxpayers:
  # Trillizos, primer período y cuatro declarantes: 4.330,20 ÷ 4 = 1.082,55 exacto.
  definition result.children_count equals 3
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 4
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $1,082.55
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Seven_Children_Individual_Two_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Seven_Children_Individual_Two_Taxpayers:
  # 5.051,90 ÷ 2 = 2.525,95.
  definition result.children_count equals 7
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $2,525.95
```

## Artículo 18.1 — límites de base imponible del art. 4

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art18_Article4_Limit_Not_Met:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art18_Article4_Limit_Not_Met:
  # Art. 18.1, párrafo segundo: sin derecho a la deducción del art. 4 (0 euros) si la base
  # imponible supera 30.930 en individual o 37.322,20 en conjunta.
  definition result.children_count equals 2
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals true
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals false
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art18_Family_Unit_Limit_Not_Met:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art18_Family_Unit_Limit_Not_Met:
  # Art. 18.1, párrafo tercero: la suma de bases de la unidad familiar superior a 61.860 euros
  # anula la deducción del art. 4 aunque el límite individual esté cumplido.
  definition result.children_count equals 2
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals true
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals false
  assertion result.birth_or_adoption_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art18_Both_Limits_Not_Met:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art18_Both_Limits_Not_Met:
  # Los dos límites del art. 18.1 incumplidos: sigue siendo 0 euros, no un resultado negativo.
  definition result.children_count equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals true
  definition result.lives_with_both_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.article_4_income_limit_met equals false
  definition result.family_unit_income_limit_met equals false
  assertion result.birth_or_adoption_deduction = $0
```

## Artículo 5 — adopción internacional: cuantía y punto 0

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_One_Child_Not_Both_Adoptive_Parents:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_One_Child_Not_Both_Adoptive_Parents:
  # Art. 5.1: 721,70 euros por cada hijo adoptado; singleton de hijos adoptados.
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $721.70
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Two_Children_Not_Both_Adoptive_Parents:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Two_Children_Not_Both_Adoptive_Parents:
  # 2 × 721,70 = 1.443,40 con un solo padre adoptivo.
  definition result.adopted_children_count equals 2
  definition result.lives_with_both_adoptive_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $1,443.40
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Seven_Children_Not_Both_Adoptive_Parents:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Seven_Children_Not_Both_Adoptive_Parents:
  # 7 × 721,70 = 5.051,90.
  definition result.adopted_children_count equals 7
  definition result.lives_with_both_adoptive_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $5,051.90
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Zero_Children:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Zero_Children:
  # Sin hijos adoptados no hay deducción aunque convivan ambos padres adoptivos.
  definition result.adopted_children_count equals 0
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $0
```

## Artículo 5.3 — incremento del 50 % por convivencia con ambos padres adoptivos

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_One_Child_Both_Adoptive_Parents_Fifty_Percent:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_One_Child_Both_Adoptive_Parents_Fifty_Percent:
  # 721,70 × 1,5 = 1.082,55 (el incremento es 360,85, exactamente el 50 % de 721,70).
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $1,082.55
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Two_Children_Both_Adoptive_Parents_Joint:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Two_Children_Both_Adoptive_Parents_Joint:
  # 2 × 1.082,55 = 2.165,10.
  definition result.adopted_children_count equals 2
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $2,165.10
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Three_Children_Both_Adoptive_Parents_Joint:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Three_Children_Both_Adoptive_Parents_Joint:
  # 3 × 1.082,55 = 3.247,65.
  definition result.adopted_children_count equals 3
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $3,247.65
```

## Artículo 5.3 — prorrateo del importe incrementado

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_One_Taxpayer:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_One_Taxpayer:
  # Divisor 1: 1.082,55 ÷ 1 = 1.082,55.
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $1,082.55
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_Two_Taxpayers_Half_Cent:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_Two_Taxpayers_Half_Cent:
  # 1.082,55 ÷ 2 = 541,275: mitad exacta de céntimo, al alza → 541,28.
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $541.28
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_Three_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_Three_Taxpayers:
  # 1.082,55 ÷ 3 = 360,85 exacto.
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.international_adoption_deduction = $360.85
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_Four_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_Four_Taxpayers:
  # 1.082,55 ÷ 4 = 270,6375 → 270,64.
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.international_adoption_deduction = $270.64
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_Seven_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_Seven_Taxpayers:
  # 1.082,55 ÷ 7 = 154,65 exacto.
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.international_adoption_deduction = $154.65
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_Eight_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_Eight_Taxpayers:
  # 1.082,55 ÷ 8 = 135,31875 → 135,32.
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 8
  assertion result.international_adoption_deduction = $135.32
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_Zero_Divisor:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Both_Adoptive_Parents_Individual_Zero_Divisor:
  # Clase de entrada zero_divisor: divisor 0 protegido con Integer.max of 1; importe íntegro
  # 1.082,55 (ni cero ni error).
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.international_adoption_deduction = $1,082.55
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Not_Both_Adoptive_Parents_Individual_No_Proration:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Not_Both_Adoptive_Parents_Individual_No_Proration:
  # El art. 5.3 hace depender el reparto de la convivencia con ambos padres adoptivos: sin esa
  # convivencia, en individual se deduce el importe íntegro 721,70, sin dividir por el divisor.
  definition result.adopted_children_count equals 1
  definition result.lives_with_both_adoptive_parents equals false
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $721.70
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Two_Children_Individual_Three_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Two_Children_Individual_Three_Taxpayers:
  # 2.165,10 ÷ 3 = 721,70 exacto.
  definition result.adopted_children_count equals 2
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.international_adoption_deduction = $721.70
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Three_Children_Individual_Three_Taxpayers:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Three_Children_Individual_Three_Taxpayers:
  # 3.247,65 ÷ 3 = 1.082,55 exacto; con tres hijos y tres declarantes coincide con la cuantía
  # íntegra de un solo hijo incrementado.
  definition result.adopted_children_count equals 3
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.international_adoption_deduction = $1,082.55
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Three_Children_Individual_Four_Taxpayers_Single_Rounding:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Three_Children_Individual_Four_Taxpayers_Single_Rounding:
  # 3.247,65 ÷ 4 = 811,9125 → 811,91 con un solo redondeo; redondear por hijo daría
  # 270,64 × 3 = 811,92 (ADR 003 §3.d.1).
  definition result.adopted_children_count equals 3
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.international_adoption_deduction = $811.91
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Three_Children_Not_Both_Adoptive_Parents_Individual_Three:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Three_Children_Not_Both_Adoptive_Parents_Individual_Three:
  # Sin convivencia con ambos padres adoptivos no hay incremento del 50 % ni reparto: 3 × 721,70
  # = 2.165,10 íntegros aunque el divisor sea 3, porque el art. 5.3 ata el prorrateo al mismo
  # supuesto que el incremento. Se contrasta con el escenario de tres hijos y ambos padres.

  definition result.adopted_children_count equals 3
  definition result.lives_with_both_adoptive_parents equals false
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.international_adoption_deduction = $2,165.10
```

## Saneamiento de la tanda 2B — contadores de hijos negativos

El art. 4.1 dice «721,70 euros por cada hijo nacido o adoptado» y el art. 5.1 «721,70 euros por cada
hijo adoptado»: un número negativo de hijos no describe ningún supuesto de la ley y es un dato fuera de
dominio del llamador (ADR 003 §4.4). Como los dos importes son deducciones **en la cuota**, el modelo no
puede devolver un importe negativo que la aumente (ADR 003 §4.1): el contador se acota a `0` en las
cuatro ramas del coeficiente, de modo que un `-1` da `$0.00` y no `-$721.70`, y el factor `2,0` del
art. 4.2 no convierte `-2` en `-4`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Negative_Children_Count:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Negative_Children_Count:
  definition result.children_count equals -3
  definition result.multiple_birth_or_adoption equals false
  definition result.first_period equals false
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art4_Negative_Children_Count_Multiple_First_Period:
  output result scope Madrid_birth_and_adoption_deductions.MadridBirthOrAdoptionDeduction
scope Test_Oracle_Madrid_Art4_Negative_Children_Count_Multiple_First_Period:
  # Art. 4.2: la cuantía del primer período «se incrementará en 721,70 euros por cada hijo», es
  # decir, se duplica. Con -4 hijos el coeficiente sería -8 y el importe -5.773,60; el contador
  # acotado a 0 deja la deducción en 0,00.
  definition result.children_count equals -4
  definition result.multiple_birth_or_adoption equals true
  definition result.first_period equals true
  definition result.lives_with_both_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.article_4_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Negative_Adopted_Children_Count:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Negative_Adopted_Children_Count:
  definition result.adopted_children_count equals -2
  definition result.lives_with_both_adoptive_parents equals false
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Art5_Negative_Adopted_Children_Count_Both_Parents:
  output result scope Madrid_birth_and_adoption_deductions.MadridInternationalAdoptionDeduction
scope Test_Oracle_Madrid_Art5_Negative_Adopted_Children_Count_Both_Parents:
  # Art. 5.3: con ambos padres adoptivos el importe se incrementa un 50 % y se prorratea. Con -2
  # hijos el coeficiente sería 1,5 × (-2) ÷ 3 y el importe negativo; el contador acotado a 0 y el
  # prorrateo del art. 5.3 sin tocar dejan el resultado en 0,00.
  definition result.adopted_children_count equals -2
  definition result.lives_with_both_adoptive_parents equals true
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.international_adoption_deduction = $0.00
```
