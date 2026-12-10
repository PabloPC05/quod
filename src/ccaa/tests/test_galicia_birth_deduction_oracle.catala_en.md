> Using Galicia_birth_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-GA-03 Deducción por nacimiento o adopción de hijos

Oracle ciego del ticket `W2-GA-03` (art. 5.Dos del Decreto Legislativo 1/2011 de Galicia). Los
valores esperados de este fichero están deducidos **a mano** del texto fijado, con la aritmética
escrita junto a cada caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Texto
fijado: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), artículo 5.Dos completo. La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave2_backlog/galicia.json`, con huella
`740a3443223ec2f8ccfaa476810874b5c042b860907e8bb547ace8174ca92cf3`.

## 1. El texto que fija la escala

Artículo 5.Dos, copiado literalmente del texto fijado:

1\. El contribuyente podrá deducir de la cuota íntegra autonómica por cada hijo nacido o adoptado
en el período impositivo, que conviva con el contribuyente en la fecha de devengo del impuesto, la
siguiente cuantía:

a) 300 euros, siempre que la base imponible total menos los mínimos personal y familiar para los
efectos del IRPF sea mayor o igual de 22.000,01 euros. En caso de parto múltiple, esta deducción
ascenderá a 360 euros por cada hijo.

b) 360 euros, siempre que la base imponible total menos los mínimos personal y familiar para los
efectos del IRPF sea menor o igual a 22.000 euros. Esta cuantía será de 1.200 euros si se trata del
segundo hijo y de 2.400 si se trata del tercer hijo o siguientes.

La cuantía se incrementará en un 20 % para los contribuyentes residentes en municipios de menos de
5.000 habitantes y en los resultantes de procedimientos de la fusión o incorporación.

2\. La deducción se extenderá a los dos períodos impositivos siguientes al nacimiento o adopción,
siempre que el hijo nacido o adoptado conviva con el contribuyente en la fecha de devengo del
impuesto que corresponda a cada uno de ellos, según las siguientes cuantías y límites de renta:

a) 300 euros, siempre que la base imponible total menos los mínimos personal y familiar para los
efectos del IRPF esté comprendida entre 22.000,01 y 31.000 euros.

b) 360 euros, siempre que la base imponible total menos los mínimos personal y familiar para los
efectos del IRPF sea menor o igual a 22.000 euros. Esta cuantía será de 1.200 euros si se trata del
segundo hijo y de 2.400 si se trata del tercer hijo o siguientes.

3\. Cuando, en el período impositivo de nacimiento o adopción, o en los dos siguientes, los hijos
convivan con ambos progenitores la deducción se practicará por partes iguales en la declaración de
cada uno de ellos.

4\. Las cuantías fijadas por esta deducción se duplicarán en el caso de que el nacido o adoptado
tenga reconocido un grado de discapacidad igual o superior al 33 %.

La escala de cuantías, leída literalmente, es esta (`B` = base imponible total menos los mínimos
personal y familiar):

| Período | `B` | Cuantía base | Artículo |
| :--- | :--- | :--- | :--- |
| 0 (nacimiento o adopción) | `B >= $22,000.01` | 300 € (360 € si parto múltiple) | 5.Dos.1.a) |
| 0 | `B <= $22,000.00` | 360 € / 1.200 € (2.º hijo) / 2.400 € (3.º y siguientes) | 5.Dos.1.b) |
| 1 y 2 | `B` entre 22.000,01 y 31.000 | 300 € | 5.Dos.2.a) |
| 1 y 2 | `B <= $22,000.00` | 360 € / 1.200 € (2.º hijo) / 2.400 € (3.º y siguientes) | 5.Dos.2.b) |
| 1 y 2 | `B > $31,000.00` | nada (sin deducción) | 5.Dos.2.a) no alcanza |
| 3 y siguientes | cualquiera | nada (fuera del alcance temporal) | 5.Dos.2 |

## 2. Convenciones con las que se calculan los esperados

- **El límite de un tramo pertenece al tramo inferior** (ADR 003 §1.2, regla 3: escalera de tramos
  sin tabla). El apartado 1.b) cierra el tramo por arriba con «menor o igual a 22.000 euros» y el
  apartado 1.a) lo cierra por abajo con «mayor o igual de 22.000,01 euros», de modo que `$22,000.00`
  cae en b) y `$22,000.01` en a). No hay hueco: `money` tiene exactamente dos decimales.
- **El techo de 31.000 euros se cierra por el tramo de 300 €**: 2.a) dice «comprendida entre
  22.000,01 y 31.000 euros», y por ADR 003 §1.2 ese extremo pertenece al tramo de 300 € (por encima
  solo queda la ausencia de deducción). `$31,000.00` → 300 €; `$31,000.01` → 0 €.
- **El techo de 31.000 euros solo existe en el apartado 2**: el apartado 1.a) no tiene límite
  superior («mayor o igual de 22.000,01 euros», sin techo). Una base de `$100,000.00` en el período
  del nacimiento cobra los mismos 300 € que una de `$22,000.01`.
- **El ordinal del hijo solo cambia la cuantía del tramo de 22.000 euros**: 1.200 € y 2.400 € están
  dentro de la letra b) «Esta cuantía será de …», que es la cuantía de los 360 €. Por encima de
  22.000,01 euros la cuantía es 300 € sea cual sea el ordinal.
- **El parto múltiple solo incrementa la cuantía de la letra a)** del apartado 1: «En caso de parto
  múltiple, esta deducción ascenderá a 360 euros por cada hijo» está en 1.a), y ni 1.b) ni el
  apartado 2 lo mencionan. En el período 0 con `B <= $22,000.00` la cuantía ya es 360 € y el parto
  múltiple no la altera; en los períodos 1 y 2 el parto múltiple no interviene.
- **El 20 % es un incremento sobre la cuantía, no un tramo**: «La cuantía se incrementará en un
  20 %». Se compone en `decimal` con la duplicación del apartado 4 y el prorrateo del apartado 3 en
  un solo coeficiente y se aplica con un único producto y un único redondeo final (ADR 003 §3.c.1 y
  §3.d.1). Aritmética de cada caso: `cuantía_base × 1,2^incremento × 2^discapacidad ÷ cotitulares`.
- **Discapacidad del 33 %** (apartado 4): la frontera llega como `Fiscal_types.DisabilityLevel`
  (`None` / `Between33And65` / `AtLeast65`). «Igual o superior al 33 %» duplica tanto en
  `Between33And65` como en `AtLeast65`; la frontera del 33 % se prueba en `None` frente a
  `Between33And65` y la del 65 % en `Between33And65` frente a `AtLeast65`, que **no** añade una
  segunda duplicación: el apartado 4 duplica «las cuantías … si … igual o superior al 33 %», sin
  escalón adicional por el 65 %.
- **Prorrateo entre progenitores** (apartado 3): división por el número de cotitulares, arrastrada en
  `decimal` y convertida a `money` una sola vez. El divisor se blinda con `Integer.max of
  taxpayers_sharing_deduction, 1` (nota de redondeo de la especificación congelada): cero cotitulares
  no reduce la deducción.
- **Redondeo de `money`**: cada operación redondea a céntimos alejándose de cero
  (`src/core/fiscal_types.catala_en.md` §4), por lo que los casos con divisor no exacto se calculan
  con un solo producto global y un solo redondeo final.
- Ningún caso usa listas ni fechas: las entradas del scope son importes, ordinales, booleanos y un
  grado de discapacidad. La clase de entrada declarada por el ticket es `zero_divisor`, y sus
  evidencias son el divisor del apartado 3 y la base del apartado 1.

## 3. Período 0 — frontera de 22.000 euros del apartado 1

Período del nacimiento (`periods_since_birth_or_adoption = 0`), primer hijo, sin parto múltiple,
municipio de 20.000 habitantes sin fusión, un solo progenitor y sin discapacidad. Son los tres puntos
de `u - 0.01`, `u` y `u + 0.01` del umbral de 22.000 euros, y la prueba de que en este período el
techo de 31.000 euros **no** existe.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_Zero:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_Zero:
  # Frontera inferior del importe: B = $0.00 cumple «menor o igual a 22.000 euros» → 1.b) → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $0.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_Zero_Cent:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_Zero_Cent:
  # B = $0.01: sigue en 1.b) porque 0,01 < 22.000,01 → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $0.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_21999_99:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_21999_99:
  # u - 0.01 del umbral 22.000: «menor o igual a 22.000» → 1.b) → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $21,999.99
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_22000_00:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_22000_00:
  # u del umbral: 1.b) dice «menor o igual a 22.000 euros» y 1.a) arranca en 22.000,01, así
  # que $22,000.00 pertenece a b) → 360 (y no 300).
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_22000_01:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_22000_01:
  # u + 0.01: «mayor o igual de 22.000,01 euros» → 1.a) → 300.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_30999_99:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_30999_99:
  # En el período 0 el tramo de 300 de 1.a) no tiene techo: 30.999,99 ≥ 22.000,01 → 300.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $30,999.99
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_31000_00:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_31000_00:
  # u del techo de 31.000, en el período 0: el techo es del apartado 2 y aquí no aplica → 300.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_31000_01:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_31000_01:
  # u + 0.01 del techo de 31.000, en el período 0: sigue habiendo deducción → 300. Este caso
  # separa el apartado 1 (sin techo) del apartado 2 (con techo).
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_200000_00:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_200000_00:
  # Base muy alta en el período 0: 1.a) no tiene límite superior → 300.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $200,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_Negative:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Art5Dos1_Base_Negative:
  # Importe negativo literal. La comparación del 1.b) es «menor o igual a 22.000 euros», y
  # -$1.00 lo es: la letra no exige que la base sea positiva, así que la cuantía es 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals -$1.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```

## 4. Período 0 — ordinal del hijo dentro del tramo de 22.000 euros

«Esta cuantía será de 1.200 euros si se trata del segundo hijo y de 2.400 si se trata del tercer
hijo o siguientes»: el ordinal solo opera sobre la cuantía de 360 € de la letra b). Por encima de
22.000,01 euros la cuantía vuelve a ser 300 € con cualquier ordinal.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_First_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_First_Child:
  # Primer hijo en el tramo de 22.000: la cuantía general de 1.b) → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Second_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Second_Child:
  # Segundo hijo en el tramo de 22.000: 1.b) → 1.200.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Third_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Third_Child:
  # Tercer hijo: 1.b) → 2.400.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Fourth_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Fourth_Child:
  # «tercer hijo o siguientes»: cuarto hijo → 2.400, la misma cuantía que el tercero.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 4
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Zero:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Zero:
  # Ordinal 0: no es «segundo hijo» ni «tercer hijo o siguientes», que son los dos únicos
  # ordinales que la letra b) incrementa. La cuantía se queda en la general de 1.b) → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 0
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Second_Child_Base_21999_99:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Second_Child_Base_21999_99:
  # u - 0.01 del umbral 22.000 con segundo hijo: sigue en b) → 1.200.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $21,999.99
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Second_Child_Base_22000_01:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Second_Child_Base_22000_01:
  # Segundo hijo por encima de 22.000: 1.a) fija 300 y no menciona el ordinal → 300
  # (el 1.200 del segundo hijo pertenece a la letra b)).
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Third_Child_Base_22000_01:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Ordinal_Third_Child_Base_22000_01:
  # Tercer hijo por encima de 22.000: 1.a) → 300, no 2.400.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```

## 5. Período 0 — parto múltiple (1.a)

«En caso de parto múltiple, esta deducción ascenderá a 360 euros por cada hijo» es una cláusula de
la letra a). No toca la letra b) ni el apartado 2.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Multiple_Birth_Above_22000:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Multiple_Birth_Above_22000:
  # u + 0.01 con parto múltiple: 1.a) eleva los 300 a 360 «por cada hijo» → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Multiple_Birth_At_22000:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Multiple_Birth_At_22000:
  # u del umbral con parto múltiple: 1.b) ya da 360, así que el parto múltiple no cambia nada → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Multiple_Birth_Second_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Multiple_Birth_Second_Child:
  # Gemelos en el tramo de 22.000: cada hijo se calcula con su propio ordinal, y el segundo
  # hijo en 1.b) vale 1.200. El «360 por cada hijo» del 1.a) no alcanza a la letra b) → 1.200.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Multiple_Birth_Third_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Multiple_Birth_Third_Child:
  # Tercer hijo de un parto múltiple en el tramo de 22.000: 1.b) → 2.400.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $21,999.99
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Multiple_Birth_No_Ceiling:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Multiple_Birth_No_Ceiling:
  # Parto múltiple con base de 30.000 en el período 0: 1.a) no tiene techo y el parto múltiple
  # eleva la cuantía → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $30,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Single_Birth_No_Ceiling:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Single_Birth_No_Ceiling:
  # El mismo caso sin parto múltiple: 300. Es el control del caso anterior.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $30,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```

## 6. Apartado 2 — los dos períodos siguientes y el techo de 31.000 euros

El apartado 2 repite las cuantías del apartado 1 con un techo nuevo: el tramo de 300 € está
«comprendido entre 22.000,01 y 31.000 euros» y por encima de 31.000 euros no hay deducción. El parto
múltiple no aparece en el apartado 2, y el período 3 queda fuera del alcance temporal.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_21999_99:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_21999_99:
  # Período 1, u - 0.01 del umbral 22.000: 2.b) «menor o igual a 22.000» → 360.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $21,999.99
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_22000_00:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_22000_00:
  # Período 1, u del umbral 22.000: el límite pertenece a 2.b) (ADR 003 §1.2) → 360.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_22000_01:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_22000_01:
  # Período 1, u + 0.01: arranca el tramo «entre 22.000,01 y 31.000» de 2.a) → 300.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_30999_99:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_30999_99:
  # Período 1, u - 0.01 del techo: dentro del tramo de 2.a) → 300.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $30,999.99
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_31000_00:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_31000_00:
  # Período 1, u del techo: «entre 22.000,01 y 31.000 euros» incluye el extremo superior, que
  # pertenece al tramo de 300 (ADR 003 §1.2) → 300.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_31000_01:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_31000_01:
  # Período 1, u + 0.01 del techo: fuera del tramo de 2.a) y por encima de 22.000, de modo que
  # tampoco cabe en 2.b). No hay deducción → $0.00.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_50000_00:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_50000_00:
  # Período 1 muy por encima del techo: ninguna letra del apartado 2 la cubre → $0.00.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $50,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_Zero:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period1_Base_Zero:
  # Período 1, frontera inferior del importe: B = $0.00 cae en 2.b) → 360.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $0.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period1_Second_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period1_Second_Child:
  # Período 1, segundo hijo: 2.b) repite la escala del 1.b) → 1.200.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period1_Third_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period1_Third_Child:
  # Período 1, tercer hijo: 2.b) → 2.400.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period1_Second_Child_Above_22000:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period1_Second_Child_Above_22000:
  # Período 1, segundo hijo por encima de 22.000: 2.a) → 300, el ordinal no interviene.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period1_Multiple_Birth_Inside_22_31:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period1_Multiple_Birth_Inside_22_31:
  # Período 1 con parto múltiple y base de 25.000: el apartado 2 no menciona el parto múltiple,
  # así que 2.a) da 300 y no 360 → 300.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $25,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period1_Multiple_Birth_Over_Ceiling:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period1_Multiple_Birth_Over_Ceiling:
  # Período 1, parto múltiple y base por encima de 31.000: el techo pesa más que el parto
  # múltiple y no hay deducción → $0.00.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $40,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period2_Base_22000_00:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period2_Base_22000_00:
  # Período 2, u del umbral 22.000: 2.b) → 360.
  definition result.periods_since_birth_or_adoption equals 2
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period2_Base_22000_01:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period2_Base_22000_01:
  # Período 2, u + 0.01 del umbral: 2.a) → 300.
  definition result.periods_since_birth_or_adoption equals 2
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period2_Base_31000_00:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period2_Base_31000_00:
  # Período 2, u del techo: extremo superior incluido en el tramo de 300 → 300.
  definition result.periods_since_birth_or_adoption equals 2
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period2_Base_31000_01:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period2_Base_31000_01:
  # Período 2, u + 0.01 del techo: fuera de los dos tramos del apartado 2 → $0.00.
  definition result.periods_since_birth_or_adoption equals 2
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period2_Second_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period2_Second_Child:
  # Período 2, segundo hijo en el tramo de 22.000: 2.b) → 1.200.
  definition result.periods_since_birth_or_adoption equals 2
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period3_Out_Of_Scope:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period3_Out_Of_Scope:
  # Tercer período siguiente al nacimiento: el apartado 2 solo alcanza a «los dos períodos
  # impositivos siguientes», así que en el período 3 no hay deducción → $0.00.
  definition result.periods_since_birth_or_adoption equals 3
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Period3_With_Everything_On:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Period3_With_Everything_On:
  # Período 3 con el incremento del 20 % y la duplicación por discapacidad: el alcance
  # temporal del apartado 2 no se amplía por ningún incremento → $0.00.
  definition result.periods_since_birth_or_adoption equals 3
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $0.00
```

## 7. Último párrafo del apartado 1 — incremento del 20 %

«La cuantía se incrementará en un 20 % para los contribuyentes residentes en municipios de menos de
5.000 habitantes y en los resultantes de procedimientos de la fusión o incorporación». Frontera del
umbral en 4.999 / 5.000 / 5.001 habitantes —el texto dice «menos de 5.000», de modo que 5.000 no
incrementa— y los dos hechos del párrafo, que alternan («y» enumera dos supuestos de residencia, no
dos requisitos acumulativos).

```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Population_Zero:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Population_Zero:
  # Frontera inferior del padrón: 0 habitantes es «menos de 5.000» → incremento.
  # 360 × 1,20 = 432.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 0
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $432.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Population_4999:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Population_4999:
  # u - 1 del umbral de habitantes: 4.999 es «menos de 5.000» → incremento.
  # 360 × 1,20 = 432.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $432.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Population_5000:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Population_5000:
  # u del umbral de habitantes: 5.000 no es «menos de 5.000» y el municipio no viene de una
  # fusión, así que no hay incremento → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 5000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Population_5001:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Population_5001:
  # u + 1 del umbral de habitantes: por encima de 5.000 y sin fusión → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 5001
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Merger_Large_Municipality:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Merger_Large_Municipality:
  # Municipio de 20.000 habitantes resultante de una fusión: el párrafo final lo nombra sin
  # límite de población → incremento. 360 × 1,20 = 432.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $432.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Merger_At_5000:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Merger_At_5000:
  # Municipio de exactamente 5.000 habitantes resultante de una incorporación: la población no
  # basta pero la fusión sí → incremento. 360 × 1,20 = 432.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 5000
  definition result.municipality_from_merger_or_incorporation equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $432.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_No_Merger_Large_Municipality:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_No_Merger_Large_Municipality:
  # Control del caso de fusión: 20.000 habitantes y sin fusión → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Increment_Above_22000:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Increment_Above_22000:
  # Incremento sobre el tramo de 300: 300 × 1,20 = 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Increment_Second_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Increment_Second_Child:
  # Incremento sobre el 1.200 del segundo hijo: 1.200 × 1,20 = 1.440.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $1,440.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Increment_Third_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Increment_Third_Child:
  # Incremento sobre el 2.400 del tercer hijo: 2.400 × 1,20 = 2.880.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $2,880.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Increment_Multiple_Birth:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Increment_Multiple_Birth:
  # Parto múltiple por encima de 22.000 con el incremento: 360 × 1,20 = 432.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $432.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Increment_Ordinal_Above_22000:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Increment_Ordinal_Above_22000:
  # Tercer hijo con base de 25.000 e incremento: el tramo de 1.a) da 300 y el ordinal no
  # interviene → 300 × 1,20 = 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $25,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Increment_Period2:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Increment_Period2:
  # Período 2 con incremento: la deducción «se extiende» con sus cuantías y el incremento del
  # último párrafo viaja con ella. 300 × 1,20 = 360.
  definition result.periods_since_birth_or_adoption equals 2
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```

## 8. Apartado 4 — discapacidad igual o superior al 33 %

La frontera del 33 % llega como `Fiscal_types.DisabilityLevel`. «Igual o superior al 33 %» duplica
tanto en `Between33And65` como en `AtLeast65`, y el grado igual o superior al 65 % no añade una
segunda duplicación: el apartado 4 tiene un solo escalón.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Disability_None:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Disability_None:
  # Frontera inferior del 33 %: sin grado reconocido no hay duplicación → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Disability_33:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Disability_33:
  # u del umbral del 33 %: grado entre 33 y 65 → duplicación. 360 × 2 = 720.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals Between33And65
  assertion result.birth_or_adoption_deduction = $720.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Disability_65:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Disability_65:
  # u del umbral del 65 %: el grado alto sigue duplicando una sola vez. 360 × 2 = 720.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $720.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Disability_Above_22000:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Disability_Above_22000:
  # Duplicación sobre el tramo de 300: 300 × 2 = 600.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals Between33And65
  assertion result.birth_or_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Disability_Second_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Disability_Second_Child:
  # Segundo hijo con grado entre 33 y 65: 1.200 × 2 = 2.400.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals Between33And65
  assertion result.birth_or_adoption_deduction = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Disability_Third_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Disability_Third_Child:
  # Tercer hijo con grado igual o superior al 65 %: 2.400 × 2 = 4.800.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $4,800.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Disability_With_Increment:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Disability_With_Increment:
  # Los tres factores del coeficiente: 360 × 1,20 × 2 = 864.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $864.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Disability_Period1_At_Ceiling:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Disability_Period1_At_Ceiling:
  # Período 1 en el techo de 31.000 con duplicación: 300 × 2 = 600.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Disability_Period1_Over_Ceiling:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Disability_Period1_Over_Ceiling:
  # Período 1 por encima del techo con duplicación: el doble de nada sigue siendo nada → $0.00.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $0.00
```

## 9. Apartado 3 — prorrateo entre progenitores y `zero_divisor`

La división por `taxpayers_sharing_deduction` es el único cociente del módulo. Su frontera inferior se
prueba en 0: con cero cotitulares no hay reparto y la cuantía legal no se reduce (el divisor se blinda
a 1). Los casos con dos cotitulares son el supuesto normal del apartado 3, y los de 3 y 7 cotitulares
comprueban que el prorrateo es un solo producto con un solo redondeo final (ADR 003 §3.c.1): si el
módulo dividiera en `money` antes de aplicar el incremento, el céntimo cambiaría.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Zero_Sharing_Taxpayers:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Zero_Sharing_Taxpayers:
  # zero_divisor: cero cotitulares. El apartado 3 reparte «por partes iguales» entre los que
  # convivan con el hijo; sin ninguno que reparta, la cuantía de 1.b) no se toca → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 0
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Zero_Sharing_Taxpayers_Full_Chain:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Zero_Sharing_Taxpayers_Full_Chain:
  # zero_divisor con todo lo demás encendido: segundo hijo, incremento y duplicación.
  # 1.200 × 1,20 × 2 = 2.880, sin reparto → 2.880.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 0
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $2,880.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Sharing_One:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Sharing_One:
  # Frontera superior del reparto: un solo progenitor, sin división → 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Two:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Two:
  # El supuesto del apartado 3: dos progenitores conviven con el hijo. 360 ÷ 2 = 180.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $180.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Two_Second_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Two_Second_Child:
  # Segundo hijo con dos progenitores: 1.200 ÷ 2 = 600.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Two_With_Increment:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Two_With_Increment:
  # Incremento y reparto en un solo coeficiente: 360 × 1,20 ÷ 2 = 432 ÷ 2 = 216.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $216.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Two_With_Increment_And_Disability:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Two_With_Increment_And_Disability:
  # 360 × 1,20 × 2 ÷ 2 = 864 ÷ 2 = 432.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $432.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Three_Second_Child:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Three_Second_Child:
  # Tres cotitulares con segundo hijo: 1.200 ÷ 3 = 400, exacto hasta el céntimo.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 3
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Three_Third_Child_With_Increment:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Three_Third_Child_With_Increment:
  # 2.400 × 1,20 ÷ 3 = 2.880 ÷ 3 = 960.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 3
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $960.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Seven_Single_Rounding:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Seven_Single_Rounding:
  # Divisor no exacto y prueba del redondeo único (ADR 003 §3.c.1): el coeficiente 1,20 ÷ 7 se
  # aplica en un solo producto. 360 × 1,20 = 432; 432 ÷ 7 = 61,714285… → 61,71. Si el módulo
  # dividiera primero en money (360 ÷ 7 = 51,43) y aplicara luego el 20 % (51,43 × 1,20 =
  # 61,716 → 61,72), el céntimo sería otro: este caso fija 61,71.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 7
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $61.71
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Seven_Second_Child_Disability:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Sharing_Seven_Second_Child_Disability:
  # Caso de redondeo único con los tres factores: 1.200 × 1,20 × 2 = 2.880; 2.880 ÷ 7 =
  # 411,428571… → 411,43.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 7
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $411.43
```

## 10. La cadena de excepciones completa

Las cuantías del artículo se resuelven en escalera: el tramo de renta decide la cuantía base; el
ordinal del hijo sube la cuantía solo dentro del tramo de 22.000; el parto múltiple solo dentro del
tramo de 300 del período 0; el techo de 31.000 solo existe en los períodos 1 y 2; y los tres factores
del coeficiente (20 %, duplicación y prorrateo) se aplican al final, sobre la cuantía ya decidida. Los
tres primeros casos recorren la escalera entera con todo encendido; el último comprueba que la
ausencia de deducción sobrevive a todos los incrementos.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Chain_Full_Below_22000:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Chain_Full_Below_22000:
  # Cadena completa en el tramo inferior: B = $22,000.00 → 1.b) → tercer hijo → 2.400 →
  # 20 % (municipio de 4.999) → × 2 (grado ≥ 65 %) → ÷ 2 progenitores.
  # 2.400 × 1,20 × 2 ÷ 2 = 5.760 ÷ 2 = 2.880.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $2,880.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Chain_Full_Above_22000:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Chain_Full_Above_22000:
  # Cadena completa en el tramo superior: B = $22,000.01 → 1.a) → parto múltiple 360 (el
  # ordinal del tercer hijo no cuenta aquí) → 20 % → × 2 → ÷ 2.
  # 360 × 1,20 × 2 ÷ 2 = 864 ÷ 2 = 432.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $432.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Chain_Full_Second_Child_Two_Progenitors:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Chain_Full_Second_Child_Two_Progenitors:
  # Segundo hijo en el tramo inferior con 20 % y dos progenitores, sin discapacidad:
  # 1.200 × 1,20 ÷ 2 = 1.440 ÷ 2 = 720. El parto múltiple no altera la letra b).
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $720.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Birth_Deduction_Chain_Full_Period2_Over_Ceiling:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_Oracle_Galicia_Birth_Deduction_Chain_Full_Period2_Over_Ceiling:
  # La cadena completa en el período 2 por encima del techo: B = $31,000.01 no cae en ninguna
  # letra del apartado 2, de modo que el 20 %, la duplicación y el prorrateo no tienen importe
  # que multiplicar → $0.00.
  definition result.periods_since_birth_or_adoption equals 2
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.01
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $0.00
```
