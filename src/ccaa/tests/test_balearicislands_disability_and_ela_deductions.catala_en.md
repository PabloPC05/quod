> Using BalearicIslands_disability_and_ela_deductions
> Using Fiscal_types

# Tests (Coder) — W2-IB-10 Deducción por discapacidad y por gastos derivados de la ELA (arts. 6 y 6 sexties del Decreto Legislativo 1/2014 de las Illes Balears)

Los umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`, cada punto con su
importe literal en los bloques `catala` de abajo:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$33,000.00` | art. 6.3, tributación individual | `$32,999.99`, `$33,000.00`, `$33,000.01` |
| `$52,800.00` | art. 6.3, tributación conjunta | `$52,799.99`, `$52,800.00`, `$52,800.01` |
| `$52,800.00` | art. 6 sexties.2, tributación individual | `$52,799.99`, `$52,800.00`, `$52,800.01` |
| `$84,480.00` | art. 6 sexties.2, tributación conjunta | `$84,479.99`, `$84,480.00`, `$84,480.01` |
| `$3,500.00` | art. 6 sexties.1, «límite máximo de 3.500 euros» | `$3,499.99`, `$3,500.00`, `$3,500.01` |
| `33 %` | art. 6.1.a) y c), «grado igual o superior al 33 %» | `None` frente a `Between33And65` |
| `65 %` | art. 6.1.a) y b), «inferior al 65 %» frente a «igual o superior al 65 %» | `Between33And65` frente a `AtLeast65` |

Los dos umbrales porcentuales no son importes: la frontera del 33 % se prueba con el paso de
`DisabilityLevel.None` a `Between33And65` y la del 65 % con el paso de `Between33And65` a `AtLeast65`,
que son los tres constructores de la escala del art. 60.3 LIRPF (ADR 002 y ADR 003 §1.3). Cada uno se
mide por separado para la minusvalía física o sensorial (88 euros en el tramo bajo, 165 en el alto) y
para la psíquica (165 en los dos tramos, porque la letra c) no distingue el 65 %).

Los cuatro límites de renta se miden sobre la **suma** de las bases imponibles general y del ahorro, así
que sus tres fronteras se prueban con la base general sola y con las dos bases repartidas, y se comprueba
además que el umbral de la individual no se aplica en la conjunta ni el de la conjunta en la individual:
en el art. 6.3 el umbral alto es el de la conjunta y en el art. 6 sexties.2 el de la conjunta es 84.480
frente a 52.800 de la individual. El importe `$0` se prueba en `$0` y en `$0.01`.

Las clases de entrada del ticket se cubren así: `empty_and_singleton_list` con la lista de miembros
vacía (`$0.00` de deducción) y con listas de un solo miembro; `negative_money` con un gasto de ELA
negativo, que el suelo deja en `$0` en lugar de restar, y con una base imponible general negativa, que
se conserva con su signo y no retira el derecho (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1). El ticket no
declara `zero_divisor_fields`: ninguno de los dos artículos prorratea y el módulo no divide por nada.

Los importes esperados están calculados a mano desde los dos artículos, sin ejecutar el módulo. Las
cuantías del art. 6 son importes legales fijos en céntimos y el art. 6 sexties.1 deduce el 100 % del
gasto acotado, de modo que no hay redondeo que pueda desviar un céntimo.

## Art. 6.1 — las tres cuantías según la naturaleza y el grado

```catala
#[test]
declaration scope Test_W2IB10_Art6_1_Fisica_33_65:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_1_Fisica_33_65:
  # Art. 6.1.a): «Minusvalía física o sensorial de grado igual o superior al 33 % e inferior al
  # 65 %: 88 euros». Un solo miembro en el tramo bajo: 88,00.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $88.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_1_Fisica_65:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_1_Fisica_65:
  # Art. 6.1.b): «Minusvalía física o sensorial de grado igual o superior al 65 %: 165 euros». La
  # frontera del 65 % se mide aquí: el mismo miembro con `AtLeast65` pasa de 88,00 a 165,00.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_1_Psiquica_33_65:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_1_Psiquica_33_65:
  # Art. 6.1.c): «Minusvalía psíquica de grado igual o superior al 33 %: 165 euros». El tramo bajo
  # de la psíquica cobra ya los 165 euros que la física solo da a partir del 65 %.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_1_Psiquica_65:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_1_Psiquica_65:
  # Art. 6.1.c) no distingue el 65 % en la minusvalía psíquica: `AtLeast65` cobra los mismos 165
  # euros que `Between33And65`, sin escalón adicional.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_1_Fisica_Sin_Grado:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_1_Fisica_Sin_Grado:
  # Frontera inferior del 33 %: `None` no es la consideración legal de persona con discapacidad del
  # art. 60.3 LIRPF, así que la letra a) no llega a aplicarse y la deducción es 0,00. Es también el
  # caso `$0` de la deducción.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: None }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_1_Psiquica_Sin_Grado:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_1_Psiquica_Sin_Grado:
  # El mismo `None` con naturaleza psíquica: tampoco hay grado del 33 % que active la letra c) y la
  # deducción es 0,00, no 165,00.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: None }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_1_Dos_Miembros:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_1_Dos_Miembros:
  # Art. 6.1 y 6.2: «por cada contribuyente y, en su caso, por cada miembro de la unidad familiar».
  # Dos miembros con derecho, sin prorrateo: 88,00 + 165,00 = 253,00.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }; BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $253.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_1_Lista_Vacia:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_1_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin ningún miembro con discapacidad en la unidad familiar no
  # hay cuantía que sumar y la deducción es 0,00, dentro del límite de renta.
  definition result.disabled_family_members equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

## Art. 6.3 — el límite de base imponible, 33.000 en individual y 52.800 en conjunta

```catala
#[test]
declaration scope Test_W2IB10_Art6_3_Individual_32_999_99:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_3_Individual_32_999_99:
  # u - 0,01 del umbral individual: 32.999,99 <= 33.000,00, hay derecho a los 88,00.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $88.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_3_Individual_33_000_00:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_3_Individual_33_000_00:
  # u del umbral individual: «no supere el importe de 33.000 euros» es `<=` (ADR 003 §1.1), así que
  # el valor exacto SÍ da derecho: 88,00.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $88.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_3_Individual_33_000_01:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_3_Individual_33_000_01:
  # u + 0,01 del umbral individual: 33.000,01 > 33.000,00. No hay derecho a la deducción: 0,00, no
  # una deducción reducida.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_3_Conjunta_52_799_99:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_3_Conjunta_52_799_99:
  # u - 0,01 del umbral de la conjunta: 52.799,99 <= 52.800,00, hay derecho a los 165,00.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_3_Conjunta_52_800_00:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_3_Conjunta_52_800_00:
  # u del umbral de la conjunta: 52.800,00 exactos dan derecho a los 165,00.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_3_Conjunta_52_800_01:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_3_Conjunta_52_800_01:
  # u + 0,01 del umbral de la conjunta: 52.800,01 > 52.800,00. Deducción 0,00.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_3_Conjunta_Sobre_El_Individual:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_3_Conjunta_Sobre_El_Individual:
  # El umbral de 33.000 euros es solo de la individual: 40.000,00 en tributación conjunta están por
  # debajo de los 52.800,00 de su modalidad y dan derecho a los 88,00.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $88.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_3_Individual_Sobre_El_Conjunto:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_3_Individual_Sobre_El_Conjunto:
  # Los mismos 40.000,00 euros en tributación individual superan los 33.000,00 del art. 6.3 y no dan
  # derecho a nada: el umbral de la conjunta no se traslada a la individual.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_3_Suma_De_Bases_En_El_Umbral:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_3_Suma_De_Bases_En_El_Umbral:
  # El umbral se mide sobre «la suma de su base imponible total»: 20.000,00 + 13.000,00 = 33.000,00
  # exactos, que es el límite y da derecho a los 88,00.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $88.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_3_Suma_De_Bases_Un_Centimo_Mas:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_3_Suma_De_Bases_Un_Centimo_Mas:
  # La misma suma un céntimo por encima: 20.000,00 + 13.000,01 = 33.000,01 > 33.000,00, deducción
  # 0,00. El límite se cumple si y solo si la suma completa cabe.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6_3_Base_Negativa:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Art6_3_Base_Negativa:
  # Clase `negative_money`: una base imponible general de -1.000,00 se conserva con su signo (arts.
  # 48.a y 50.3 LIRPF, ADR 003 §4.1). La suma queda por debajo del umbral y la deducción es 88,00;
  # la base negativa no recorta ni el importe ni el derecho.
  definition result.disabled_family_members equals [BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $88.00
```

## Art. 6 sexties.1 — el 100 % del gasto con el tope de 3.500 euros

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_1_Gasto_0_00:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_1_Gasto_0_00:
  # Sin gastos con causa de la ELA no hay cuantía que deducir: 0,00, el caso `$0` del tope.
  definition result.ela_expenses equals $0.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_1_Gasto_0_01:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_1_Gasto_0_01:
  # El primer céntimo de gasto se deduce entero: el 100 % de 0,01 son 0,01.
  definition result.ela_expenses equals $0.01
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_1_Gasto_Sin_Tope:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_1_Gasto_Sin_Tope:
  # «el cien por cien de los gastos satisfechos durante el ejercicio derivados de la esclerosis
  # lateral amiotrófica …, con un límite máximo de 3.500 euros»: con 1.234,56 euros de gasto la
  # deducción es el gasto entero, sin coeficiente que aplique.
  definition result.ela_expenses equals $1,234.56
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $1,234.56
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_1_Tope_3_499_99:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_1_Tope_3_499_99:
  # u - 0,01 del tope: 3.499,99 euros de gasto se deducen íntegros, el tope todavía no muerde.
  definition result.ela_expenses equals $3,499.99
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $3,499.99
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_1_Tope_3_500_00:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_1_Tope_3_500_00:
  # u del tope: el «límite máximo de 3.500 euros» es un tope y no un umbral que retire el derecho, de
  # modo que 3.500,00 euros de gasto se deducen completos.
  definition result.ela_expenses equals $3,500.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $3,500.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_1_Tope_3_500_01:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_1_Tope_3_500_01:
  # u + 0,01 del tope: 3.500,01 euros de gasto se recortan en el máximo legal y la deducción se queda
  # en 3.500,00, ni un céntimo más.
  definition result.ela_expenses equals $3,500.01
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $3,500.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_1_Gasto_Negativo:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_1_Gasto_Negativo:
  # Clase `negative_money`: un gasto de -1,00 euros es una entrada fuera de dominio y el suelo de la
  # base la deja en 0,00 en lugar de devolver una deducción negativa que engordaría la cuota.
  definition result.ela_expenses equals -$1.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $0.00
```

## Art. 6 sexties.2 — el límite de base imponible, 52.800 en individual y 84.480 en conjunta

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_2_Individual_52_799_99:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_2_Individual_52_799_99:
  # u - 0,01 del umbral individual: 52.799,99 <= 52.800,00, hay derecho a los 1.000,00 deducibles.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_2_Individual_52_800_00:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_2_Individual_52_800_00:
  # u del umbral individual: «la base imponible total no supere el importe de … 52.800 euros en el
  # caso de tributación individual» es `<=`, así que el valor exacto da derecho a los 1.000,00.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_2_Individual_52_800_01:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_2_Individual_52_800_01:
  # u + 0,01 del umbral individual: 52.800,01 > 52.800,00. «En todo caso» la deducción exige el
  # límite, así que no se practica: 0,00.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_2_Conjunta_84_479_99:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_2_Conjunta_84_479_99:
  # u - 0,01 del umbral de la conjunta: 84.479,99 <= 84.480,00, deducción de 1.000,00.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $84,479.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.ela_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_2_Conjunta_84_480_00:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_2_Conjunta_84_480_00:
  # u del umbral de la conjunta: 84.480,00 exactos, en el límite y con derecho a los 1.000,00.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $84,480.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.ela_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_2_Conjunta_84_480_01:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_2_Conjunta_84_480_01:
  # u + 0,01 del umbral de la conjunta: 84.480,01 > 84.480,00, sin derecho a la deducción: 0,00.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $84,480.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.ela_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_2_Suma_De_Bases_En_El_Umbral:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_2_Suma_De_Bases_En_El_Umbral:
  # El límite se mide sobre la base imponible total: 60.000,00 + 24.480,00 = 84.480,00 exactos en
  # tributación conjunta, que dan derecho a los 1.000,00 del gasto.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $24,480.00
  definition result.filing_mode equals Joint
  assertion result.ela_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_2_Suma_De_Bases_Un_Centimo_Mas:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_2_Suma_De_Bases_Un_Centimo_Mas:
  # Un céntimo más en la base del ahorro: 60.000,00 + 24.480,01 = 84.480,01 > 84.480,00, y la
  # deducción cae a 0,00.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $24,480.01
  definition result.filing_mode equals Joint
  assertion result.ela_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_2_Conjunta_Sobre_El_Individual:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_2_Conjunta_Sobre_El_Individual:
  # El umbral de 52.800 euros es solo de la individual: los mismos 60.000,00 euros en tributación
  # conjunta caben bajo los 84.480,00 de su modalidad y dan derecho a los 1.000,00.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.ela_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_2_Individual_Sobre_El_Conjunto:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_2_Individual_Sobre_El_Conjunto:
  # 60.000,00 euros en tributación individual superan los 52.800,00 del art. 6 sexties.2: deducción
  # 0,00. El umbral de la conjunta no se traslada a la individual.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Art6Sexties_2_Base_Negativa:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Art6Sexties_2_Base_Negativa:
  # Clase `negative_money`: una base imponible general de -500,00 se conserva con su signo y el
  # límite se cumple igual, de modo que la deducción sigue siendo el gasto entero, 1.000,00.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals -$500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $1,000.00
```
