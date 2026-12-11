> Using CastileLaMancha_birth_and_family_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CM-02 Deducciones por nacimiento o adopción, familia numerosa y familia monoparental (arts. 1, 2, 2 bis y 13)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de Castilla-La Mancha (`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`, norma
`BOE-A-2014-1368`, commit `48d5294f256160c6c3bca73b014a17696f623da0`), artículos 1, 2, 2 bis y 13,
y contrastado con el Manual práctico de Renta 2025 de la AEAT para el art. 1. No se ha leído ni
ejecutado el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que la implementación
(o la `catala-metadata` congelada) no reproduce el BOE, y se escala con el cierre JSON.

El ticket tiene **tres scopes**, uno por artículo, con la misma arquitectura: una puerta de renta
(art. 13.2), un importe legal en euros enteros y un prorrateo (art. 13.4, párrafo segundo). Ninguno
recibe cuota íntegra ni base liquidable, así que **este fichero no contiene casos de escala**: la
escala autonómica del art. 13 bis es el ticket W2-CM-01 y aquí solo se consume su resultado si el
llamador lo necesita.

## Texto de partida (cita literal)

- Art. 1, párrafo primero: «Siempre que generen el derecho a la aplicación del mínimo por
  descendientes establecido en la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de
  las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades,
  sobre la Renta de no Residentes y sobre el Patrimonio, los contribuyentes podrán deducirse de la
  cuota íntegra autonómica las siguientes cantidades por hijos nacidos o adoptados en el periodo
  impositivo:»
- Art. 1.a): «100 euros en el caso de partos o adopciones de un hijo.»
- Art. 1.b): «500 euros en el caso de partos o adopciones de dos hijos.»
- Art. 1.c): «900 euros en el caso de partos o adopciones de tres o más hijos.» — esta letra está
  en `sources/` en la línea 138 y es la que sostiene el importe de 900 euros del tramo alto; el
  bloque de texto fijado que acompaña al ticket se corta en la letra b) y por eso se cita aquí con
  sus líneas (129-138).
- Art. 2.1: «Los contribuyentes que a la fecha de devengo del impuesto tengan reconocida la
  condición de familia numerosa, de conformidad con lo establecido en la Ley 40/2003, de 18 de
  noviembre, de Protección a las Familias Numerosas, podrán deducirse de la cuota íntegra
  autonómica las siguientes cantidades: a) Familias numerosas de categoría general: 200 euros.
  b) Familias numerosas de categoría especial: 400 euros»
- Art. 2.2: «Las deducciones serán de 300 y 900 euros, respectivamente, cuando alguno de los
  cónyuges o descendientes a los que sea de aplicación el mínimo personal y familiar del impuesto,
  tenga acreditado un grado de discapacidad igual o superior al 65 por ciento y generen el derecho
  a la aplicación del mínimo por discapacidad establecido en la Ley 35/2006, de 28 de noviembre.»
- Art. 2 bis.1: «El padre o la madre que a la fecha de devengo del impuesto formen parte de una
  familia monoparental, podrán deducirse de la cuota íntegra autonómica la cantidad de 200 euros.»
- Art. 2 bis.3: «A los efectos de esta deducción, en ningún caso se considerará familia monoparental
  la persona viuda o en situación equiparada que hubiere sido condenada por sentencia firme por la
  comisión de un delito doloso de homicidio en cualquiera de sus formas, cuando la víctima fuera su
  cónyuge o ex-cónyuge o persona que hubiera estado ligada a ella por una análoga relación de
  afectividad.»
- Art. 13.2: «La aplicación de las deducciones a que se refieren los artículos 1, 2, 2 bis, 3 bis, 4,
  5 y 6 de esta ley sólo podrá realizarse por aquellos contribuyentes cuya base imponible,
  entendiendo como tal la suma de la base imponible general y la del ahorro, no sea superior a
  27.000 euros en tributación individual o a 36.000 euros en tributación conjunta.»
- Art. 13.4, párrafo segundo: «No obstante, cuando dos o más contribuyentes tengan derecho a la
  aplicación de las deducciones previstas en los artículos 1, 2, 5 y 6.2 de esta ley, respecto de
  los mismos ascendientes, descendientes o personas mayores de 75 años, y alguno de ellos no cumpla
  el requisito establecido en el apartado 2 de este artículo, el importe de la deducción para los
  demás contribuyentes quedará reducido a la proporción que resulte de la aplicación de las normas
  para el prorrateo del mínimo por descendientes, ascendientes y discapacidad previstas en la Ley
  35/2006, de 28 de noviembre.»

## Cuentas a mano (regla única de cálculo)

Los importes legales son euros enteros; la única operación con riesgo de redondeo es el producto
por la fracción de prorrateo. La cadena se arrastra en `decimal` exacto y se convierte a `money` una
sola vez, al céntimo más próximo y la mitad al alza (ADR 003 §3.c.1 y §3.d): `money` no se encadena
dos veces, de modo que **ningún caso de este fichero depende de un doble redondeo**.

| Concepto | Operación | `money` |
| :--- | :--- | ---: |
| Art. 1, un hijo | — | $100.00 |
| Art. 1, dos hijos | — | $500.00 |
| Art. 1, tres hijos | — | $900.00 |
| Art. 1, cuatro hijos | — | $900.00 |
| Art. 2.1, categoría general | — | $200.00 |
| Art. 2.1, categoría especial | — | $400.00 |
| Art. 2.2, general con discapacidad ≥ 65 % | — | $300.00 |
| Art. 2.2, especial con discapacidad ≥ 65 % | — | $900.00 |
| Art. 2 bis.1 | — | $200.00 |
| Art. 13.2, puerta individual | suma de bases ≤ 27.000,00 | 27000.00 |
| Art. 13.2, puerta conjunta | suma de bases ≤ 36.000,00 | 36000.00 |
| Art. 13.4, prorrateo | importe × fracción, un solo producto | — |

**El prorrateo se aplica después del importe legal, no antes:** `500 × 0,33333 = 166,665 → $166.67`
(la mitad exacta sube; truncar daría $166.66) y `300 × 0,33333 = 99,999 → $100.00`. Los casos de
céntimo del §4, §9 y §14 son los que discriminan redondeo frente a truncamiento.

**Selección de casos que no se escriben y por qué.** La fracción de prorrateo está declarada en
`[0, 1]` por la `catala-metadata` congelada; un valor fuera de ese intervalo es un dato fuera de
dominio del llamador (ADR 003 §4.4) y el *scope* no lo corrige, así que no se prueba `1.5` ni
`-0.5`. Tampoco se prueban combinaciones contradictorias de las entradas de familia
(`large_family_title` en `false` con `large_family_special_category` en `true`, o
`single_parent_family` en `false` con una fracción de prorrateo distinta de 1): la categoría especial
y el prorrateo presuponen la condición que la otra entrada niega, y un caso así no es un supuesto
regulado por el texto fijado. El detalle está en el cierre JSON del ticket.

## 1. Art. 1 — lista de hijos por parto, importes de las letras a), b) y c)

La entrada es una **lista**, una posición por parto o adopción, con el número de hijos de cada uno:
es lo que dice el texto («partos o adopciones de un/ dos/ tres o más hijos`) y lo que confirma el
Manual de Renta 2025, que atiende al número de hijos de cada parto y no al total de nacimientos del
ejercicio. Todos los casos de esta sección van con bases imponibles a cero (puerta del art. 13.2
holgada) y fracción de prorrateo 1.

| `children_per_birth` | Cuenta | Esperado |
| :--- | :--- | ---: |
| `[]` | lista vacía: no hay parto que deducir | $0.00 |
| `[1]` | 100,00 | $100.00 |
| `[2]` | 500,00 | $500.00 |
| `[3]` | 900,00 (primera posición de «tres o más») | $900.00 |
| `[4]` | 900,00 (cuatro hijos siguen siendo «tres o más») | $900.00 |
| `[1; 1]` | 100,00 + 100,00 (dos partos de un hijo) | $200.00 |
| `[2; 3]` | 500,00 + 900,00 | $1,400.00 |
| `[1; 2; 3]` | 100,00 + 500,00 + 900,00 | $1,500.00 |
| `[1; 2; 3; 4]` | 100,00 + 500,00 + 900,00 + 900,00 | $2,400.00 |
| `[0]` | cero hijos no es un parto: el sumando se acota en $0 | $0.00 |
| `[-1]` | parto de un número negativo de hijos no existe: $0 | $0.00 |
| `[0; 1]` | 0,00 + 100,00 (suelo por sumando, ADR 003 §4.1) | $100.00 |
| `[-1; 2]` | 0,00 + 500,00 (suelo por sumando, ADR 003 §4.1) | $500.00 |

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Empty_List:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Empty_List:
  # Extremo inferior de la lista: sin partos no hay cantidades de las letras a) a c) que sumar.
  definition result.children_per_birth equals []
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Singleton_One_Child:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Singleton_One_Child:
  # Extremo superior mínimo: lista de un solo elemento, art. 1.a) «partos o adopciones de un hijo».
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Two_Children:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Two_Children:
  # Art. 1.b) en su valor exacto: un parto de dos hijos son 500 euros.
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Three_Children:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Three_Children:
  # Art. 1.c) en su frontera inferior: «tres o más hijos» empieza exactamente en tres.
  definition result.children_per_birth equals [3]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Four_Children:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Four_Children:
  # «tres o más» no escala: cuatro hijos siguen dando 900 euros y no 1.400.
  definition result.children_per_birth equals [4]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Two_Singleton_Births:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Two_Singleton_Births:
  # Dos listas de un hijo en el mismo período (p. ej. mellizos no, dos alumbramientos distintos):
  # la letra a) se aplica a cada parto, 100 + 100 = 200.
  definition result.children_per_birth equals [1; 1]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Two_Then_Three:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Two_Then_Three:
  # 500 (parto de dos) + 900 (parto de tres) = 1.400: los tramos se suman, no se sustituyen.
  definition result.children_per_birth equals [2; 3]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $1,400.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_One_Two_Three:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_One_Two_Three:
  # Las tres letras del art. 1 en la misma lista: 100 + 500 + 900 = 1.500.
  definition result.children_per_birth equals [1; 2; 3]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Four_Positions_Cap:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Four_Positions_Cap:
  # 100 + 500 + 900 + 900 = 2.400: el techo por parto es 900, pero no hay techo para la suma.
  definition result.children_per_birth equals [1; 2; 3; 4]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $2,400.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Zero_Children_Position:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Zero_Children_Position:
  # El cero de la lista no es un parto de cero hijos (no existe): no puede caer en la letra c)
  # y dar 900 euros. Su sumando se acota en $0 (ADR 003 §4.1) y la deducción es cero.
  definition result.children_per_birth equals [0]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Negative_Children_Position:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Negative_Children_Position:
  # Un número negativo de hijos tampoco es un parto: sumando acotado en $0, nunca una deducción
  # negativa (ADR 003 §4.1, regla de las deducciones en cuota).
  definition result.children_per_birth equals [-1]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Zero_Then_One:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Zero_Then_One:
  # El suelo es por sumando: 0 + 100 = 100, no 0 ni 900. Una implementación que acote la suma
  # en vez de cada sumando sigue pasando este caso, y la que tenga 0 como tramo alto da 900.
  definition result.children_per_birth equals [0; 1]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Negative_Then_Two:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Negative_Then_Two:
  # Suelo por sumando con signo: 0 + 500 = 500 (restar 500 sería una deducción negativa).
  definition result.children_per_birth equals [-1; 2]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $500.00
```

## 2. Art. 1 — puerta del art. 13.2 en la deducción por nacimiento

`u` es la suma de la base imponible general y la del ahorro, comparada con `<=` («no sea superior
a»): el valor exacto del umbral **sí** entra (ADR 003 §1.1) y el céntimo siguiente lo cierra. Se
prueban los tres puntos de los dos umbrales ($27.000,00 individual y $36.000,00 conjunta), el
céntimo anterior al umbral, la suma de las dos bases y el cambio de modalidad.

| Bases (general / ahorro) | Modalidad | Suma | Puerta | Lista | Esperado |
| :--- | :--- | ---: | :--- | :--- | ---: |
| 26.999,99 / 0,00 | individual | 26.999,99 | sí | `[2]` | $500.00 |
| 27.000,00 / 0,00 | individual | 27.000,00 | sí (= umbral) | `[2]` | $500.00 |
| 27.000,01 / 0,00 | individual | 27.000,01 | no | `[2]` | $0.00 |
| 35.999,99 / 0,00 | conjunta | 35.999,99 | sí | `[2]` | $500.00 |
| 36.000,00 / 0,00 | conjunta | 36.000,00 | sí (= umbral) | `[2]` | $500.00 |
| 36.000,01 / 0,00 | conjunta | 36.000,01 | no | `[2]` | $0.00 |
| 13.500,00 / 13.500,00 | individual | 27.000,00 | sí (= umbral) | `[1]` | $100.00 |
| 20.000,00 / 7.000,01 | individual | 27.000,01 | no | `[1]` | $0.00 |
| 30.000,00 / 6.000,00 | conjunta | 36.000,00 | sí (= umbral) | `[3]` | $900.00 |
| 30.000,00 / 6.000,01 | conjunta | 36.000,01 | no | `[3]` | $0.00 |
| 20.000,00 / 7.500,00 | conjunta | 27.500,00 | sí (la modalidad salva el exceso) | `[2]` | $500.00 |
| 20.000,00 / 7.500,00 | individual | 27.500,00 | no | `[2]` | $0.00 |
| −1.000,00 / 0,00 | individual | −1.000,00 | sí | `[1]` | $100.00 |

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Individual_Limit_Below:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Individual_Limit_Below:
  # u − 0,01 del umbral individual: 26.999,99 no es superior a 27.000, la deducción se aplica.
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Individual_Limit_Exact:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Individual_Limit_Exact:
  # u del umbral individual: el art. 13.2 dice «no sea superior a 27.000 euros», luego 27.000,00
  # está dentro y la deducción completa se mantiene.
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Individual_Limit_Above:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Individual_Limit_Above:
  # u + 0,01: un céntimo por encima de 27.000 euros cierra la puerta y la deducción es $0.
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Joint_Limit_Below:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Joint_Limit_Below:
  # u − 0,01 del umbral conjunto: 35.999,99 está dentro de los 36.000 de tributación conjunta.
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $35,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Joint_Limit_Exact:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Joint_Limit_Exact:
  # u del umbral conjunto: 36.000,00 exactos siguen dentro del «no sea superior a».
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Joint_Limit_Above:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Joint_Limit_Above:
  # u + 0,01 del umbral conjunto: 36.000,01 cierra la puerta también en conjunta.
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $36,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Sum_Of_Both_Bases_Exact:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Sum_Of_Both_Bases_Exact:
  # La puerta mide «la suma de la base imponible general y la del ahorro»: 13.500 + 13.500 =
  # 27.000,00 exactos, dentro del umbral individual.
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals $13,500.00
  definition result.savings_tax_base equals $13,500.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Sum_Of_Both_Bases_Above:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Sum_Of_Both_Bases_Above:
  # 20.000 + 7.000,01 = 27.000,01: el exceso lo produce la base del ahorro, no la general.
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.01
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Joint_Sum_Exact:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Joint_Sum_Exact:
  # 30.000 + 6.000 = 36.000,00 exactos en conjunta: la deducción de tres hijos se aplica entera.
  definition result.children_per_birth equals [3]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Joint_Sum_Above:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Joint_Sum_Above:
  # 30.000 + 6.000,01 = 36.000,01 en conjunta: un céntimo de más y no hay deducción.
  definition result.children_per_birth equals [3]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.01
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_27500_Joint:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_27500_Joint:
  # La misma suma, 27.500,00, en tributación conjunta: cabe en los 36.000 y la deducción se aplica.
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,500.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_27500_Individual:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_27500_Individual:
  # La misma suma en tributación individual: 27.500,00 supera los 27.000 y no hay deducción.
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,500.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Negative_Tax_Base:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Negative_Tax_Base:
  # Importe negativo: una base general de −1.000 euros es un dato fuera de dominio, pero la
  # deducción en cuota nunca hereda el signo (ADR 003 §4.1) y vale lo que dice el art. 1.a).
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $100.00
```

## 3. Art. 1 con prorrateo del art. 13.4, párrafo segundo

«el importe de la deducción para los demás contribuyentes quedará reducido a la proporción que
resulte de la aplicación de las normas para el prorrateo del mínimo por descendientes», que el
art. 61.1.ª LIRPF reparte a partes iguales. El producto se hace una sola vez y la mitad exacta
sube.

| Importe legal | Fracción | Producto exacto | Esperado |
| ---: | ---: | ---: | ---: |
| 100,00 | 1.0 | 100,00000 | $100.00 |
| 100,00 | 0.5 | 50,00000 | $50.00 |
| 500,00 | 0.33333 | 166,66500 | $166.67 |
| 100,00 | 0.12345 | 12,34500 | $12.35 |
| 100,00 | 0.00005 | 0,00500 | $0.01 |
| 900,00 | 0.0001 | 0,09000 | $0.09 |
| 900,00 | 0.0 | 0,00000 | $0.00 |
| 200,00 | 0.7 | 140,00000 | $140.00 |

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_One:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_One:
  # Fracción 1: no hay otro contribuyente con derecho sobre los mismos descendientes.
  definition result.children_per_birth equals [1; 2]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Half:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Half:
  # Dos contribuyentes a partes iguales: 100 × 0,5 = 50,00.
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.5
  assertion result.birth_or_adoption_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Third_Rounds_Half_Up:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Third_Rounds_Half_Up:
  # 500 × 0,33333 = 166,665: la mitad exacta de céntimo sube a $166.67 (truncar daría $166.66).
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.33333
  assertion result.birth_or_adoption_deduction = $166.67
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Fraction_Half_Cent:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Fraction_Half_Cent:
  # 100 × 0,12345 = 12,345: la mitad exacta sube a $12.35 (truncar daría $12.34).
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.12345
  assertion result.birth_or_adoption_deduction = $12.35
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Tiny_Fraction_Up:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Tiny_Fraction_Up:
  # 100 × 0,00005 = 0,005: el céntimo más pequeño con mitad exacta sube a $0.01, no $0.00.
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.00005
  assertion result.birth_or_adoption_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Tiny_Nine_Cents:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Tiny_Nine_Cents:
  # 900 × 0,0001 = 0,09 exactos: sin redondeo de ningún tipo.
  definition result.children_per_birth equals [3]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.0001
  assertion result.birth_or_adoption_deduction = $0.09
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Zero:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Zero:
  # Fracción cero (clase zero_divisor por el campo `…_share`): el prorrateo deja la deducción en $0.
  definition result.children_per_birth equals [3]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.0
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Above_Limit_Gate_First:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Birth_Share_Above_Limit_Gate_First:
  # La puerta del art. 13.2 manda sobre el prorrateo: con la base por encima del umbral la
  # deducción es $0 aunque la fracción sea 0,5.
  definition result.children_per_birth equals [1; 2; 3]
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.5
  assertion result.birth_or_adoption_deduction = $0.00
```

## 4. Art. 2 — familia numerosa

El título de familia numerosa es la condición de la deducción (art. 2.1, «tengan reconocida la
condición de familia numerosa»): sin título no hay deducción, ni siquiera con un miembro con
discapacidad, porque el art. 2.2 solo eleva «las deducciones» del apartado 1.

| Título | Especial | Discapacidad ≥ 65 % | Importe | Esperado |
| :--- | :--- | :--- | ---: | ---: |
| sí | no | no | 200,00 | $200.00 |
| sí | sí | no | 400,00 | $400.00 |
| sí | no | sí | 300,00 | $300.00 |
| sí | sí | sí | 900,00 | $900.00 |
| no | no | no | — | $0.00 |
| no | no | sí | — (el art. 2.2 no crea deducción sin título) | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_General:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_General:
  # Art. 2.1.a): categoría general sin discapacidad acreditada, 200 euros.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Special:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Special:
  # Art. 2.1.b): categoría especial sin discapacidad acreditada, 400 euros.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_General_Disabled_Member:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_General_Disabled_Member:
  # Art. 2.2: categoría general con un miembro con discapacidad ≥ 65 %, 300 euros (y no 200).
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Special_Disabled_Member:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Special_Disabled_Member:
  # Art. 2.2: categoría especial con un miembro con discapacidad ≥ 65 %, 900 euros (y no 400).
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_No_Title:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_No_Title:
  # Sin título reconocido a la fecha de devengo (art. 2.1) no hay deducción, ni general ni especial.
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_No_Title_Disabled_Member:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_No_Title_Disabled_Member:
  # El art. 2.2 no crea una deducción nueva: eleva las del apartado 1, que exige el título. Sin
  # título, un miembro con discapacidad ≥ 65 % no da 300 euros.
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $0.00
```

## 5. Art. 2 — puerta del art. 13.2

Mismos umbrales que el §2, aplicados a las cuatro cuantías del art. 2.

| Bases / modalidad | Cuantía | Esperado |
| :--- | ---: | ---: |
| individual 26.999,99 | general 200,00 | $200.00 |
| individual 27.000,00 | general 200,00 | $200.00 |
| individual 27.000,01 | general 200,00 | $0.00 |
| conjunta 35.999,99 | especial 400,00 | $400.00 |
| conjunta 36.000,00 | especial 400,00 | $400.00 |
| conjunta 36.000,01 | especial 400,00 | $0.00 |
| individual 27.000,01 | general con discapacidad 300,00 | $0.00 |
| individual 20.000 + 7.000 = 27.000,00 | especial con discapacidad 900,00 | $900.00 |

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Individual_Limit_Below:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Individual_Limit_Below:
  # u − 0,01 del umbral individual: 26.999,99 aplica los 200 euros de la categoría general.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Individual_Limit_Exact:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Individual_Limit_Exact:
  # u del umbral individual: 27.000,00 exactos siguen dentro del «no sea superior a».
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Individual_Limit_Above:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Individual_Limit_Above:
  # u + 0,01: 27.000,01 en individual cierra la puerta del art. 13.2.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Joint_Limit_Below:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Joint_Limit_Below:
  # u − 0,01 del umbral conjunto: 35.999,99 aplica los 400 euros de la categoría especial.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $35,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Joint_Limit_Exact:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Joint_Limit_Exact:
  # u del umbral conjunto: 36.000,00 exactos en conjunta mantienen los 400 euros.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Joint_Limit_Above:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Joint_Limit_Above:
  # u + 0,01 del umbral conjunto: 36.000,01 en conjunta no deja deducción.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $36,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Disabled_Above_Limit:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Disabled_Above_Limit:
  # La puerta del art. 13.2 también alcanza la cuantía elevada del art. 2.2: 300 euros no se pagan
  # con 27.000,01 de base imponible.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Sum_Exact_Nine_Hundred:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Sum_Exact_Nine_Hundred:
  # 20.000 + 7.000 = 27.000,00 en individual: la cuantía de 900 euros del art. 2.2 se aplica entera.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $900.00
```

## 6. Art. 2 con prorrateo del art. 13.4

| Cuantía legal | Fracción | Producto exacto | Esperado |
| ---: | ---: | ---: | ---: |
| 400,00 | 0.5 | 200,00000 | $200.00 |
| 300,00 | 0.33333 | 99,99900 | $100.00 |
| 900,00 | 0.7 | 630,00000 | $630.00 |
| 200,00 | 0.0025 | 0,50000 | $0.50 |
| 400,00 | 0.00125 | 0,50000 | $0.50 |
| 200,00 | 0.0 | 0,00000 | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Share_Half:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Share_Half:
  # Art. 13.4: 400 × 0,5 = 200,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.5
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Share_Third_Rounds_To_Whole:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Share_Third_Rounds_To_Whole:
  # 300 × 0,33333 = 99,999: redondeado al céntimo son $100.00 (truncar daría $99.99).
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.33333
  assertion result.large_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Share_Seven_Tenths:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Share_Seven_Tenths:
  # 900 × 0,7 = 630,00 exactos, sin residuo de redondeo.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.7
  assertion result.large_family_deduction = $630.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Share_Half_Cent_General:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Share_Half_Cent_General:
  # 200 × 0,0025 = 0,50 exactos: el medio euro no se pierde.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.0025
  assertion result.large_family_deduction = $0.50
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Large_Share_Zero:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Large_Share_Zero:
  # Fracción cero: el prorrateo anula la deducción y no queda importe negativo.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.0
  assertion result.large_family_deduction = $0.00
```

## 7. Art. 2 bis — familia monoparental

| Caso | Entradas | Esperado |
| :--- | :--- | ---: |
| familia monoparental, bases 0, fracción 1 | 200,00 | $200.00 |
| no monoparental | — | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Yes:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Yes:
  # Art. 2 bis.1: 200 euros para el padre o la madre que forme parte de una familia monoparental.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_No:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_No:
  # Fuera de los supuestos del art. 2 bis.2 (o en la exclusión del 2 bis.3, que el llamador
  # resuelve dentro del booleano): la deducción es cero.
  definition result.single_parent_family equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $0.00
```

## 8. Art. 2 bis — puerta del art. 13.2

| Bases / modalidad | Esperado |
| :--- | ---: |
| individual 26.999,99 | $200.00 |
| individual 27.000,00 | $200.00 |
| individual 27.000,01 | $0.00 |
| conjunta 35.999,99 | $200.00 |
| conjunta 36.000,00 | $200.00 |
| conjunta 36.000,01 | $0.00 |
| individual 18.000 + 9.000 = 27.000,00 | $200.00 |
| individual 20.000 + 7.000,01 = 27.000,01 | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Individual_Limit_Below:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Individual_Limit_Below:
  # u − 0,01 del umbral individual del art. 13.2: 26.999,99 mantiene los 200 euros.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Individual_Limit_Exact:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Individual_Limit_Exact:
  # u del umbral individual: 27.000,00 exactos están dentro («no sea superior a»).
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Individual_Limit_Above:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Individual_Limit_Above:
  # u + 0,01: 27.000,01 en individual deja la deducción en cero.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Joint_Limit_Below:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Joint_Limit_Below:
  # u − 0,01 del umbral conjunto: 35.999,99 mantiene los 200 euros.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $35,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Joint_Limit_Exact:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Joint_Limit_Exact:
  # u del umbral conjunto: 36.000,00 exactos en conjunta mantienen los 200 euros.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Joint_Limit_Above:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Joint_Limit_Above:
  # u + 0,01 del umbral conjunto: 36.000,01 en conjunta deja la deducción en cero.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $36,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Sum_Exact:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Sum_Exact:
  # 18.000 + 9.000 = 27.000,00: la base del ahorro entra en la suma del art. 13.2.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $9,000.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Sum_Above:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Sum_Above:
  # 20.000 + 7.000,01 = 27.000,01: un céntimo por encima del umbral y no hay deducción.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.01
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_No_And_Above_Limit:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_No_And_Above_Limit:
  # Las dos condiciones del art. 2 bis.1 y del art. 13.2 fallan a la vez: sigue siendo $0 y no un
  # conflicto entre dos reglas.
  definition result.single_parent_family equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $0.00
```

## 9. Art. 2 bis con prorrateo (lectura de la spec congelada)

La `catala-metadata` congelada declara `proration_share` también en este *scope*, con el art. 13.4,
párrafo segundo, como cita. Se prueba un único punto —la mitad— porque el texto fijado de ese
párrafo enumera solo los artículos 1, 2, 5 y 6.2 y **no** el 2 bis: el caso se escribe conforme a
la spec, y la discrepancia queda abierta en el cierre JSON para que la resuelva el Planner (el
apartado 2 del propio art. 2 bis exige dependencia económica exclusiva, de modo que la situación que
el prorrateo regula no puede darse en una familia monoparental; con la lectura literal del BOE este
caso daría $200.00).

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Share_Half_Frozen_Spec:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction
scope Test_Oracle_CastileLaMancha_W2CM02_Single_Parent_Share_Half_Frozen_Spec:
  # Lectura de la spec congelada: 200 × 0,5 = 100,00. El art. 13.4, párrafo segundo, no nombra el
  # art. 2 bis; la duda está en el cierre JSON con severidad media y sin ADR bloqueante.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.5
  assertion result.single_parent_family_deduction = $100.00
```

## 10. Resumen de las clases de entrada exigidas por el ticket

| Clase | Evidencia en este fichero |
| :--- | :--- |
| `empty_and_singleton_list` | `children_per_birth equals []` (§1) y `equals [1]` (§1); también `[-1]` y `[0]` como listas de un elemento degeneradas |
| `negative_money` | `general_tax_base equals -$1,000.00` (§2) y el sumando negativo de `[-1]`/`[-1; 2]` (§1) |
| `zero_divisor` | `proration_share equals 0.0` en los tres *scopes* (§3, §6, y el campo `…_share` es el prorrateo del art. 13.4) |

No hay clase `boundary_dates` en este ticket: ninguna entrada es una fecha y el art. 13.2 se ancla
en la base imponible, no en un plazo. El devengo del art. 2.1 y del 2 bis.1 («a la fecha de
devengo») entra resuelto por el llamador en el booleano de familia.
