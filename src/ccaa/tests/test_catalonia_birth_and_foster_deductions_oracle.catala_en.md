> Using Catalonia_birth_and_foster_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CT-03 Deducción por nacimiento o adopción de un hijo o de una hija o por acogimiento (art. 612-1)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado de
Cataluña (`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:252-264`, norma `BOE-A-2024-6951`, commit
`af00db0c3136bc6b6758ca2cd20807994b70f6c2`) y desde la `catala-metadata` congelada por el Planner
(huella `b5f7859a18fd05b94af43fb702cf181d27d0e72533c5fba2430cac5e0fbf7345`). No se ha leído ni
ejecutado el módulo del Coder ni sus tests: si algún caso falla, el hallazgo es que la
implementación (o la spec congelada) no reproduce el BOE, y se escala con el cierre JSON.

## Texto de partida (cita literal)

- Art. 612-1.1: «Los contribuyentes pueden aplicarse una deducción por nacimiento o adopción de un
  hijo o de una hija, en los siguientes términos:»
- Art. 612-1.1 a): «En la declaración conjunta de los progenitores, la deducción es de 300 euros.»
- Art. 612-1.1 b): «En la declaración individual, la deducción de cada uno de los progenitores es de
  150 euros.»
- Art. 612-1.1 c): «En la declaración del progenitor o progenitora de una familia monoparental, la
  deducción es de 300 euros.»
- Art. 612-1.2: «La misma deducción es aplicable en caso de acogimiento familiar de personas menores
  de edad. El acogimiento debe haberse acordado de conformidad con lo que establece la Ley 14/2010,
  de 27 de mayo, de los derechos y las oportunidades en la infancia y la adolescencia.»
- Art. 612-1.3: «La deducción por adopción es incompatible con la deducción por acogimiento.»

## Cuentas a mano

Las dos cuantías legales son 300 y 150 euros, múltiplos exactos del céntimo, y el único factor que
las multiplica es un contador entero de personas. Por tanto **todo el ticket es aritmética exacta**:
no hay ninguna operación que produzca fracción de céntimo y el redondeo de `money` del ADR 003 §3.d
no se llega a ejercitar. Las cuantías se escriben como `money` con sus dos decimales.

### Letra a) y letra c): 300 euros por hijo

| Hijos | Operación | `money` |
| :--- | :--- | ---: |
| 0 | 300 × 0 | $0 |
| 1 | 300 × 1 | $300.00 |
| 2 | 300 + 300 | $600.00 |
| 3 | 300 × 3 | $900.00 |
| 7 | 300 × 7 = 2.100 | $2,100.00 |

### Letra b): 150 euros por progenitor, por hijo

| Hijos | Operación | `money` |
| :--- | :--- | ---: |
| 0 | 150 × 0 | $0 |
| 1 | 150 × 1 | $150.00 |
| 2 | 150 + 150 | $300.00 |
| 3 | 150 × 3 = 450 | $450.00 |
| 37 | 150 × 37 = 5.550 | $5,550.00 |

Comprobaciones cruzadas de las dos tablas: 2 hijos en individual (2 × 150 = 300) valen exactamente
lo mismo que 1 hijo en conjunta (300), y 4 hijos en individual (4 × 150 = 600) lo mismo que 2 en
conjunta (600); el caso de 4 hijos no se escribe aparte porque los de 2 y 37 ya fijan el producto.
Las dos cuantías se distinguen por el céntimo: $150.00 frente a $300.00, nunca $149.99 ni $300.01.

### Acogimiento (apartado 2): las mismas cuantías

El apartado 2 dice «la misma deducción», de modo que las tablas anteriores se aplican idénticas al
contador de menores acogidos. Un menor acogido en conjunta vale 300,00 y en individual 150,00.

### Las dos deducciones a la vez

Cada salida se calcula con **su** contador, porque el apartado 3 prohíbe que la misma persona genere
las dos deducciones y la entrada de acogimiento ya excluye a los adoptados en el período (son
poblaciones disjuntas):

| Caso | Nacidos/adoptados | Acogidos | `birth_or_adoption_deduction` | `foster_care_deduction` |
| :--- | ---: | ---: | ---: | ---: |
| Conjunta | 2 | 3 | 2 × 300 = $600.00 | 3 × 300 = $900.00 |
| Individual | 1 | 1 | 1 × 150 = $150.00 | 1 × 150 = $150.00 |
| Individual, monoparental | 2 | 1 | 2 × 300 = $600.00 | 1 × 300 = $300.00 |
| Individual | 3 | 4 | 3 × 150 = $450.00 | 4 × 150 = $600.00 |

## Por qué este ticket no tiene `u-0,01` / `u` / `u+0,01` de importe

`boundary_thresholds` del ticket está vacío y las cuantías son `fixed_amounts` ($300.00 y $150.00):
**ninguna entrada del contrato es un importe** (`filing_mode`, un booleano y dos contadores enteros),
así que no existe ningún valor de entrada al que restar o sumar un céntimo. La frontera del importe
se prueba donde sí existe: en el valor exacto de la cuantía legal, con dos escenarios gemelos que
solo se diferencian en la letra aplicable (1 hijo individual → $150.00 frente a 1 hijo en familia
monoparental → $300.00). Un módulo que devolviera 149,99, 300,01 o que sumara las dos letras falla
esos dos casos.

Tampoco hay escala autonómica ni columna «cuota íntegra» en este artículo: el art. 612-1 es una
deducción de cuantía fija, sin tramos ni límites de base. Lo que sí tiene frontera es el **contador**:
el punto `0` (lista vacía, cuantía nula) y el `1` (singleton, cuantía unidad).

## Prelación de las letras del apartado 1

Las letras a) y b) son las reglas de la declaración conjunta y de la individual, y la letra c) es la
excepción de la individual: el progenitor de una familia monoparental declara individualmente y
aplica 300 euros, no 150 (nota 2 del fragmento del Planner). Los dos escenarios que discriminan la
prelación son de 1 y de 2 hijos en individual con `single_parent_family = true` (300,00 y 600,00)
frente a los mismos con `false` (150,00 y 300,00).

En la declaración conjunta las letras a) y c) coinciden en 300 euros, así que el caso «conjunta +
familia monoparental» **no discrimina numéricamente**: se incluye como control de que la excepción
no se resta ni se duplica cuando la unidad familiar monoparental tributa conjuntamente con sus hijos
(la letra a) habla de «la declaración conjunta de los progenitores», en plural).

## Clase de entrada `negative_money` y contadores negativos

El contrato no declara ninguna entrada de tipo `money`: sus dos únicas magnitudes son contadores
enteros. La evidencia de la clase `negative_money` del ticket se aporta con su equivalente exacto en
este contrato, un **contador negativo literal**, que es un dato fuera de dominio del llamador
(ADR 003 §4.4: las precondiciones no se enmascaran) y que, si llegara, no puede producir una
deducción negativa: ADR 003 §4.1 (regla de las deducciones de la Oleada 2) y la nota de redondeo del
ticket mandan suelo en `$0`. Los cuatro escenarios de la última sección fijan ese suelo, incluido el
caso en que solo un contador es negativo y el otro no se ve arrastrado por él.

## Precondición del apartado 3 que el contrato no puede comprobar

La incompatibilidad del art. 612-1.3 se satisface en la entrada, no en el cálculo: la spec define
`fostered_minors_not_adopted_in_period` como los menores acogidos **excluidos los adoptados en el
período**. Que el llamador no cuente dos veces a la misma persona menor es una precondición
documentada; con dos contadores no hay forma de detectarla, y por eso los escenarios mixtos usan
poblaciones disjuntas y no siembran un caso de doble cómputo (sería un dato fuera de dominio, no un
supuesto regulado).

## Art. 612-1.1 a) — declaración conjunta de los progenitores: 300 euros por hijo

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1a_Joint_One_Child:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1a_Joint_One_Child:
  # Art. 612-1.1 a): 300 euros por hijo en la declaración conjunta. Singleton del contador.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 1
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $300.00
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1a_Joint_Two_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1a_Joint_Two_Children:
  # Art. 612-1.1 a) por cada hijo (ADR 005 §11): 300 + 300 = 600,00. La conjunta no divide entre
  # los dos progenitores: la letra b) es la que ya lleva el reparto hecho en su cuantía.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 2
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $600.00
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1a_Joint_Three_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1a_Joint_Three_Children:
  # 300 × 3 = 900,00.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 3
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $900.00
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1a_Joint_Seven_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1a_Joint_Seven_Children:
  # 300 × 7 = 2.100,00: el producto no tiene fracción de céntimo (no se redondea nada).
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 7
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $2,100.00
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1a_Joint_Zero_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1a_Joint_Zero_Children:
  # Punto 0 del contador: sin nacimiento, adopción ni acogimiento no hay deducción (300 × 0).
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $0
  assertion result.foster_care_deduction = $0
```

## Art. 612-1.1 b) — declaración individual: 150 euros por progenitor y por hijo

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1b_Individual_One_Child:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1b_Individual_One_Child:
  # Art. 612-1.1 b): 150 euros en la declaración individual; frente a los 300,00 de la conjunta
  # del mismo hijo, esta es la frontera de la cuantía en su valor exacto.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 1
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $150.00
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1b_Individual_Two_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1b_Individual_Two_Children:
  # 150 + 150 = 300,00, que coincide con un hijo en conjunta.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 2
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $300.00
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1b_Individual_Three_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1b_Individual_Three_Children:
  # 150 × 3 = 450,00.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 3
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $450.00
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1b_Individual_Thirty_Seven_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1b_Individual_Thirty_Seven_Children:
  # 150 × 37 = 5.550,00: producto grande y exacto, sin redondeo intermedio.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 37
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $5,550.00
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1b_Individual_Zero_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1b_Individual_Zero_Children:
  # Punto 0 del contador en la declaración individual (150 × 0).
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $0
  assertion result.foster_care_deduction = $0
```

## Art. 612-1.1 c) — familia monoparental: 300 euros, también en la declaración individual

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1c_Single_Parent_One_Child:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1c_Single_Parent_One_Child:
  # Art. 612-1.1 c): la letra c) prevalece sobre la b) en la declaración individual (nota 2 del
  # fragmento del Planner): 300,00 y no 150,00.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals 1
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $300.00
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1c_Single_Parent_Two_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1c_Single_Parent_Two_Children:
  # 300 × 2 = 600,00 (la letra c) sube la cuantía unidad, no la del total).
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals 2
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $600.00
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1c_Single_Parent_Three_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1c_Single_Parent_Three_Children:
  # 300 × 3 = 900,00.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals 3
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $900.00
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1c_Single_Parent_Joint_One_Child:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1c_Single_Parent_Joint_One_Child:
  # Unidad familiar monoparental que tributa conjuntamente con sus hijos: las letras a) y c)
  # coinciden en 300 euros, así que el caso no discrimina y sirve de control de que la excepción
  # no duplica ni resta la cuantía.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals 1
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $300.00
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1c_Single_Parent_Joint_Two_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1c_Single_Parent_Joint_Two_Children:
  # 300 × 2 = 600,00 en conjunta con familia monoparental.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals 2
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $600.00
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_1c_Single_Parent_Zero_Children:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_1c_Single_Parent_Zero_Children:
  # Lista vacía con la excepción activa: 300 × 0 = 0,00.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $0
  assertion result.foster_care_deduction = $0
```

## Art. 612-1.2 — acogimiento familiar: «la misma deducción», mismas cuantías

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_2a_Foster_Joint_One_Minor:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_2a_Foster_Joint_One_Minor:
  # Art. 612-1.2 con la cuantía de la letra a): 300 euros por menor acogido en conjunta.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals 1
  assertion result.birth_or_adoption_deduction = $0
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_2a_Foster_Joint_Two_Minors:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_2a_Foster_Joint_Two_Minors:
  # 300 × 2 = 600,00.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals 2
  assertion result.birth_or_adoption_deduction = $0
  assertion result.foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_2b_Foster_Individual_One_Minor:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_2b_Foster_Individual_One_Minor:
  # Art. 612-1.2 con la cuantía de la letra b): 150 euros por menor acogido en individual.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals 1
  assertion result.birth_or_adoption_deduction = $0
  assertion result.foster_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_2b_Foster_Individual_Three_Minors:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_2b_Foster_Individual_Three_Minors:
  # 150 × 3 = 450,00.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals 3
  assertion result.birth_or_adoption_deduction = $0
  assertion result.foster_care_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_2c_Foster_Single_Parent_Two_Minors:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_2c_Foster_Single_Parent_Two_Minors:
  # Familia monoparental con acogimiento: la letra c) fija 300 por menor acogido, 600,00.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals 2
  assertion result.birth_or_adoption_deduction = $0
  assertion result.foster_care_deduction = $600.00
```

## Arts. 612-1.1, 612-1.2 y 612-1.3 — las dos deducciones a la vez, cada una con su contador

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_3_Joint_Two_Born_Three_Fostered:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_3_Joint_Two_Born_Three_Fostered:
  # Poblaciones disjuntas (art. 612-1.3): 2 × 300 = 600,00 por nacimiento o adopción y
  # 3 × 300 = 900,00 por acogimiento. Ningún contador se suma al otro.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 2
  definition result.fostered_minors_not_adopted_in_period equals 3
  assertion result.birth_or_adoption_deduction = $600.00
  assertion result.foster_care_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_3_Individual_One_Born_One_Fostered:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_3_Individual_One_Born_One_Fostered:
  # 150,00 por cada deducción (1 × 150 y 1 × 150): si el módulo sumara los dos contadores daría
  # 300,00 y 300,00, que es el error que discrimina este caso.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 1
  definition result.fostered_minors_not_adopted_in_period equals 1
  assertion result.birth_or_adoption_deduction = $150.00
  assertion result.foster_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_3_Single_Parent_Two_Born_One_Fostered:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_3_Single_Parent_Two_Born_One_Fostered:
  # Letra c) en las dos salidas: 2 × 300 = 600,00 y 1 × 300 = 300,00.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals 2
  definition result.fostered_minors_not_adopted_in_period equals 1
  assertion result.birth_or_adoption_deduction = $600.00
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CT03_Art612_1_3_Individual_Three_Born_Four_Fostered:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Art612_1_3_Individual_Three_Born_Four_Fostered:
  # 3 × 150 = 450,00 y 4 × 150 = 600,00.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 3
  definition result.fostered_minors_not_adopted_in_period equals 4
  assertion result.birth_or_adoption_deduction = $450.00
  assertion result.foster_care_deduction = $600.00
```

## Clase `negative_money` — contadores negativos literales (fuera de dominio, suelo en $0)

```catala
#[test]
declaration scope Test_W2CT03_Negative_Born_Individual:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Negative_Born_Individual:
  # Contador negativo literal: dato fuera de dominio del llamador (ADR 003 §4.4) y la deducción
  # nunca es negativa (ADR 003 §4.1 y nota de redondeo del ticket): 150 × (−1) se acota en 0,00.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals -1
  definition result.fostered_minors_not_adopted_in_period equals 0
  assertion result.birth_or_adoption_deduction = $0
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Negative_Fostered_Joint:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Negative_Fostered_Joint:
  # Lo mismo en la salida de acogimiento y en conjunta: 300 × (−1) se acota en 0,00.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 0
  definition result.fostered_minors_not_adopted_in_period equals -1
  assertion result.birth_or_adoption_deduction = $0
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Negative_Both_Counters_Single_Parent:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Negative_Both_Counters_Single_Parent:
  # Los dos contadores negativos con la letra c) activa: 300 × (−2) y 300 × (−3), ambos en 0,00.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals true
  definition result.children_born_or_adopted_in_period equals -2
  definition result.fostered_minors_not_adopted_in_period equals -3
  assertion result.birth_or_adoption_deduction = $0
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CT03_Negative_Born_Positive_Fostered:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Negative_Born_Positive_Fostered:
  # El contador negativo no arrastra al positivo: nacimiento 150 × (−1) → 0,00 y acogimiento
  # 150 × 2 = 300,00. Es la frontera del suelo en $0 aplicada por salida.
  definition result.filing_mode equals Individual
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals -1
  definition result.fostered_minors_not_adopted_in_period equals 2
  assertion result.birth_or_adoption_deduction = $0
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CT03_Positive_Born_Negative_Fostered:
  output result scope Catalonia_birth_and_foster_deductions.CataloniaBirthOrAdoptionDeduction
scope Test_W2CT03_Positive_Born_Negative_Fostered:
  # El espejo del caso anterior en conjunta: 300 × 2 = 600,00 y 300 × (−1) → 0,00.
  definition result.filing_mode equals Joint
  definition result.single_parent_family equals false
  definition result.children_born_or_adopted_in_period equals 2
  definition result.fostered_minors_not_adopted_in_period equals -1
  assertion result.birth_or_adoption_deduction = $600.00
  assertion result.foster_care_deduction = $0
```
