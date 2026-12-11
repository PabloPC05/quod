> Using Madrid_deduction_limits
> Using Fiscal_types

# Tests (Coder) — W2-M-17 Límites y requisitos formales aplicables a determinadas deducciones (art. 18)

Cubre los cinco umbrales del ticket: **26.414,22 euros** (art. 18.1, párrafo primero, en tributación
individual), **37.322,20 euros** (los dos párrafos del art. 18.1 en tributación conjunta), **30.930,00
euros** (párrafo segundo en individual y apartado 2 por miembro de la unidad familiar), **61.860,00
euros** (párrafo tercero) y el **10 por ciento** de la base liquidable del apartado 3. Cada umbral se
prueba en `u - 0,01`, `u` y `u + 0,01`; los tres puntos se escriben con el importe literal en una de
las dos bases para que la frontera se lea en el propio dato, y hay casos adicionales con la base
repartida entre la general y la del ahorro para fijar que lo que se compara es la suma.

Las fronteras que no son de importe también se prueban: las dos modalidades de tributación frente al
mismo umbral (26.414,23 euros quedan fuera en individual y dentro en conjunta), el umbral móvil del
apartado 2 con una, dos y tres personas en la unidad familiar, y el tope del apartado 3 con una base
liquidable de un céntimo, de un euro, de 1.234,55 euros —que obliga a redondear 123,455 al céntimo—,
de 100.000 euros y de importe negativo.

Las dos clases de entrada del ticket están cubiertas:

- `negative_money`: una base imponible o liquidable negativa —arts. 48.a y 50.3 LIRPF, que conservan el
  signo— hace que los cuatro límites de renta se cumplan siempre y deja el tope del 10 por ciento en
  cero, porque una deducción en cuota no puede ser una minoración negativa (ADR 003 §4.1). Se prueba
  con importes negativos literales en las dos bases imponibles, en la base liquidable y en la suma de
  la unidad familiar.
- `zero_divisor`: `family_unit_members` es una precondición entera ≥ 1 y el módulo la acota con
  `Integer.max of (…, 1)`. Un cero —y también un negativo— deja el umbral del art. 18.2 en el de una
  sola persona (30.930,00 euros) en lugar de anularlo y negar el derecho a todo el mundo: los casos
  `Test_Art18_2_Zero_Members_*` fijan las dos orillas de ese umbral acotado.

El módulo no tiene ningún porcentaje que comparar: los cuatro límites de renta son comparaciones
`money` contra `money` (ADR 003 §3.b) y el único porcentaje, el 10 por ciento del art. 18.3, produce
un importe que se calcula en `decimal` con una sola conversión a `money` (ADR 003 §3.c.1 y §3.d.1).

## 1. Art. 18.1, párrafo primero — 26.414,22 euros en tributación individual

```catala
#[test]
declaration scope Test_Art18_1_Individual_One_Cent_Below_The_26_414_22_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Individual_One_Cent_Below_The_26_414_22_Limit:
  # Frontera `u - 0,01`: una base imponible de 26.414,21 euros (general más ahorro) está por debajo
  # de los 26.414,22 del párrafo primero y las deducciones de los arts. 6, 7 y 8 caben.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $26,414.21
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_6_7_8_income_limit_met = true

#[test]
declaration scope Test_Art18_1_Individual_At_The_26_414_22_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Individual_At_The_26_414_22_Limit:
  # Frontera `u`: «no sea superior a 26.414,22 euros» incluye el importe exacto (ADR 003 §1.1), así
  # que los 26.414,22 euros dan derecho.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $26,414.22
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_6_7_8_income_limit_met = true

#[test]
declaration scope Test_Art18_1_Individual_One_Cent_Above_The_26_414_22_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Individual_One_Cent_Above_The_26_414_22_Limit:
  # Frontera `u + 0,01`: 26.414,23 euros superan el límite del párrafo primero y la deducción de los
  # arts. 6, 7 y 8 no procede.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $26,414.23
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_6_7_8_income_limit_met = false

#[test]
declaration scope Test_Art18_1_Individual_Counts_The_Sum_Of_Both_Tax_Bases:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Individual_Counts_The_Sum_Of_Both_Tax_Bases:
  # «La suma de la base imponible general y la del ahorro»: 20.000,00 + 6.414,22 son exactamente los
  # 26.414,22 euros del límite, aunque la base general por sí sola esté muy por debajo.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,414.22
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_6_7_8_income_limit_met = true

#[test]
declaration scope Test_Art18_1_Individual_Sum_One_Cent_Over_The_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Individual_Sum_One_Cent_Over_The_Limit:
  # La misma base general de 20.000,00 euros con un céntimo más en la base del ahorro supera el
  # límite: lo que decide es la suma, no la base general.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,414.23
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_6_7_8_income_limit_met = false
```

## 2. Art. 18.1, párrafo primero — 37.322,20 euros en tributación conjunta

```catala
#[test]
declaration scope Test_Art18_1_Joint_One_Cent_Below_The_37_322_20_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Joint_One_Cent_Below_The_37_322_20_Limit:
  # Frontera `u - 0,01` del límite de la conjunta: 37.322,19 euros dan derecho.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,322.19
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_6_7_8_income_limit_met = true

#[test]
declaration scope Test_Art18_1_Joint_At_The_37_322_20_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Joint_At_The_37_322_20_Limit:
  # Frontera `u`: los 37.322,20 euros exactos de la declaración conjunta dan derecho.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $37,322.20
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_6_7_8_income_limit_met = true

#[test]
declaration scope Test_Art18_1_Joint_One_Cent_Above_The_37_322_20_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Joint_One_Cent_Above_The_37_322_20_Limit:
  # Frontera `u + 0,01` del límite de la conjunta: 37.322,21 euros quedan fuera.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $37,322.21
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_6_7_8_income_limit_met = false

#[test]
declaration scope Test_Art18_1_A_Base_Of_30_000_Euros_Is_Excluded_In_Individual_Filing:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_A_Base_Of_30_000_Euros_Is_Excluded_In_Individual_Filing:
  # 30.000,00 euros superan los 26.414,22 del párrafo primero en tributación individual; la deducción
  # del art. 4, con su umbral propio de 30.930,00 euros, sí cabe.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_6_7_8_income_limit_met = false
  assertion result.article_4_income_limit_met = true

#[test]
declaration scope Test_Art18_1_A_Base_Of_30_000_Euros_Is_Included_In_Joint_Filing:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_A_Base_Of_30_000_Euros_Is_Included_In_Joint_Filing:
  # La misma base de 30.000,00 euros cabe en las dos deducciones si la declaración es conjunta,
  # porque el umbral de la conjunta es 37.322,20 en los dos párrafos del art. 18.1.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
```

## 3. Art. 18.1, párrafo segundo — 30.930,00 euros en individual y 37.322,20 en conjunta (art. 4)

```catala
#[test]
declaration scope Test_Art18_1_Article_4_Individual_One_Cent_Below_The_30_930_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Article_4_Individual_One_Cent_Below_The_30_930_Limit:
  # Frontera `u - 0,01` del límite del art. 4 en individual: 30.929,99 euros dan derecho.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,929.99
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.article_4_income_limit_met = true

#[test]
declaration scope Test_Art18_1_Article_4_Individual_At_The_30_930_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Article_4_Individual_At_The_30_930_Limit:
  # Frontera `u`: «no sea superior a 30.930 euros» incluye los 30.930,00 exactos (ADR 003 §1.1).
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,930.00
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.article_4_income_limit_met = true

#[test]
declaration scope Test_Art18_1_Article_4_Individual_One_Cent_Above_The_30_930_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Article_4_Individual_One_Cent_Above_The_30_930_Limit:
  # Frontera `u + 0,01`: 30.930,01 euros dejan la deducción del art. 4 sin derecho en individual.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,930.01
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.article_4_income_limit_met = false

#[test]
declaration scope Test_Art18_1_Article_4_Joint_One_Cent_Below_The_37_322_20_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Article_4_Joint_One_Cent_Below_The_37_322_20_Limit:
  # El párrafo segundo mantiene los 37.322,20 euros de la conjunta: 37.322,19 dan derecho. Si el
  # umbral de la conjunta se hubiera tomado del párrafo primero sin leer el segundo, el caso sería el
  # mismo; por eso el test siguiente prueba el céntimo que sí discrimina.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $37,322.19
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.article_4_income_limit_met = true

#[test]
declaration scope Test_Art18_1_Article_4_Joint_At_The_37_322_20_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Article_4_Joint_At_The_37_322_20_Limit:
  # Frontera `u` del art. 4 en conjunta: 37.322,20 euros exactos dan derecho.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $37,322.20
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.article_4_income_limit_met = true

#[test]
declaration scope Test_Art18_1_Article_4_Joint_One_Cent_Above_The_37_322_20_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Article_4_Joint_One_Cent_Above_The_37_322_20_Limit:
  # Frontera `u + 0,01` del art. 4 en conjunta: 37.322,21 euros quedan fuera.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $37,322.21
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.article_4_income_limit_met = false
```

## 4. Art. 18.1, párrafo tercero — 61.860,00 euros de suma de la unidad familiar

```catala
#[test]
declaration scope Test_Art18_1_Family_Unit_One_Cent_Below_The_61_860_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Family_Unit_One_Cent_Below_The_61_860_Limit:
  # Frontera `u - 0,01` del límite de la unidad familiar: 61.859,99 euros de suma de bases dan
  # derecho a las deducciones de los arts. 4 y 8.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.family_unit_tax_bases_sum equals $61,859.99
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.family_unit_income_limit_met = true

#[test]
declaration scope Test_Art18_1_Family_Unit_At_The_61_860_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Family_Unit_At_The_61_860_Limit:
  # Frontera `u`: el precepto niega el derecho cuando la suma «sea superior a 61.860 euros», así que
  # los 61.860,00 exactos lo conservan (ADR 003 §1.1).
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.family_unit_tax_bases_sum equals $61,860.00
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.family_unit_income_limit_met = true

#[test]
declaration scope Test_Art18_1_Family_Unit_One_Cent_Above_The_61_860_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Family_Unit_One_Cent_Above_The_61_860_Limit:
  # Frontera `u + 0,01`: 61.860,01 euros de suma de la unidad familiar retiran el derecho de los
  # arts. 4 y 8 aunque la base del contribuyente esté muy por debajo de su límite.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.family_unit_tax_bases_sum equals $61,860.01
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.family_unit_income_limit_met = false
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true

#[test]
declaration scope Test_Art18_1_Family_Unit_Limit_Holds_In_Joint_Filing:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Family_Unit_Limit_Holds_In_Joint_Filing:
  # El párrafo tercero no distingue por modalidad: con declaración conjunta, 61.860,01 euros de suma
  # familiar también quedan fuera.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.family_unit_tax_bases_sum equals $61,860.01
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.family_unit_income_limit_met = false

#[test]
declaration scope Test_Art18_1_Family_Unit_Limit_At_Its_Boundary_In_Joint_Filing:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_1_Family_Unit_Limit_At_Its_Boundary_In_Joint_Filing:
  # El mismo límite en conjunta conserva el derecho en los 61.860,00 euros exactos.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.family_unit_tax_bases_sum equals $61,860.00
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.family_unit_income_limit_met = true
```

## 5. Art. 18.2 — 30.930,00 euros por miembro de la unidad familiar

```catala
#[test]
declaration scope Test_Art18_2_One_Member_At_The_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_2_One_Member_At_The_Limit:
  # Frontera `u`: una unidad familiar de una sola persona tiene un umbral de 30.930,00 euros y los
  # 30.930,00 exactos dan derecho a las deducciones de los arts. 10 a 13 bis.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.family_unit_tax_bases_sum equals $30,930.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_10_to_13_bis_income_limit_met = true

#[test]
declaration scope Test_Art18_2_One_Member_One_Cent_Above_The_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_2_One_Member_One_Cent_Above_The_Limit:
  # Frontera `u + 0,01` con una sola persona: 30.930,01 euros superan el umbral del apartado 2.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.family_unit_tax_bases_sum equals $30,930.01
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_10_to_13_bis_income_limit_met = false

#[test]
declaration scope Test_Art18_2_Two_Members_At_The_61_860_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_2_Two_Members_At_The_61_860_Limit:
  # El umbral se mueve con el número de miembros: con dos personas son 61.860,00 euros y la suma
  # exacta da derecho. Es el mismo importe del párrafo tercero del apartado 1, con otro alcance.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.family_unit_tax_bases_sum equals $61,860.00
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_10_to_13_bis_income_limit_met = true

#[test]
declaration scope Test_Art18_2_Two_Members_One_Cent_Above_The_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_2_Two_Members_One_Cent_Above_The_Limit:
  # Frontera `u + 0,01` con dos personas: 61.860,01 euros quedan fuera del apartado 2.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.family_unit_tax_bases_sum equals $61,860.01
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_10_to_13_bis_income_limit_met = false

#[test]
declaration scope Test_Art18_2_Three_Members_One_Cent_Below_The_92_790_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_2_Three_Members_One_Cent_Below_The_92_790_Limit:
  # Frontera `u - 0,01` con tres personas: 30.930,00 × 3 = 92.790,00 euros, y 92.789,99 dan derecho.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.family_unit_tax_bases_sum equals $92,789.99
  definition result.family_unit_members equals 3
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_10_to_13_bis_income_limit_met = true

#[test]
declaration scope Test_Art18_2_Three_Members_At_The_92_790_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_2_Three_Members_At_The_92_790_Limit:
  # Frontera `u` con tres personas: los 92.790,00 euros exactos dan derecho.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.family_unit_tax_bases_sum equals $92,790.00
  definition result.family_unit_members equals 3
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_10_to_13_bis_income_limit_met = true

#[test]
declaration scope Test_Art18_2_Three_Members_One_Cent_Above_The_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_2_Three_Members_One_Cent_Above_The_Limit:
  # Frontera `u + 0,01` con tres personas: 92.790,01 euros quedan fuera del apartado 2.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.family_unit_tax_bases_sum equals $92,790.01
  definition result.family_unit_members equals 3
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_10_to_13_bis_income_limit_met = false
```

## 6. Art. 18.2 — la clase `zero_divisor`: `family_unit_members` acotado a 1

```catala
#[test]
declaration scope Test_Art18_2_Zero_Members_Fall_Back_To_One_Member:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_2_Zero_Members_Fall_Back_To_One_Member:
  # Clase `zero_divisor`: cero miembros está fuera del contrato (la unidad familiar incluye siempre
  # al contribuyente) y el módulo lo acota a 1 con `Integer.max of (…, 1)`. El umbral queda en los
  # 30.930,00 euros de una sola persona, que es el más estricto que la ley admite, y no en cero, que
  # negaría el derecho a todo el mundo.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.family_unit_tax_bases_sum equals $30,930.00
  definition result.family_unit_members equals 0
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_10_to_13_bis_income_limit_met = true

#[test]
declaration scope Test_Art18_2_Zero_Members_Threshold_Is_One_Member:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_2_Zero_Members_Threshold_Is_One_Member:
  # La otra orilla del umbral acotado: con cero miembros un céntimo por encima de los 30.930,00
  # euros ya queda fuera, prueba de que el umbral acotado es el de una persona y no el de cero.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.family_unit_tax_bases_sum equals $30,930.01
  definition result.family_unit_members equals 0
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_10_to_13_bis_income_limit_met = false

#[test]
declaration scope Test_Art18_2_Negative_Members_Fall_Back_To_One_Member:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_2_Negative_Members_Fall_Back_To_One_Member:
  # Un número de miembros negativo es un dato fuera de dominio con el mismo tratamiento que el cero:
  # el umbral vuelve al de una sola persona (30.930,00 euros) y no se anula ni se invierte.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.family_unit_tax_bases_sum equals $30,930.00
  definition result.family_unit_members equals -2
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_10_to_13_bis_income_limit_met = true
```

## 7. Art. 18.3 — el 10 por ciento de la base liquidable

```catala
#[test]
declaration scope Test_Art18_3_Ten_Percent_Of_The_Sum_Of_Both_Taxable_Bases:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_3_Ten_Percent_Of_The_Sum_Of_Both_Taxable_Bases:
  # «La suma de la base liquidable general y la del ahorro»: 70.000,00 + 30.000,00 son 100.000,00 y
  # el tope de la base de la deducción del art. 9 es el 10 por ciento, 10.000,00 euros.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $30,000.00
  assertion result.donations_base_limit = $10,000.00

#[test]
declaration scope Test_Art18_3_Single_Rounding_Half_Up:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_3_Single_Rounding_Half_Up:
  # ADR 003 §3.c.1 y §3.d.1: el 10 por ciento de 1.234,55 euros es 123,455 y se convierte a `money`
  # una sola vez, al céntimo más próximo y mitad al alza (123,46). Una cadena que truncara o que
  # redondeara dos veces daría 123,45 o un céntimo distinto.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $1,234.55
  definition result.savings_taxable_base equals $0.00
  assertion result.donations_base_limit = $123.46

#[test]
declaration scope Test_Art18_3_Ten_Percent_Of_One_Euro:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_3_Ten_Percent_Of_One_Euro:
  # Control de escala del porcentaje: el 10 por ciento de 1,00 euro es 0,10 y no 1,00 ni 0,01.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $1.00
  definition result.savings_taxable_base equals $0.00
  assertion result.donations_base_limit = $0.10

#[test]
declaration scope Test_Art18_3_Zero_Taxable_Base:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_3_Zero_Taxable_Base:
  # Extremo inferior del apartado 3: sin base liquidable no hay base de deducción que limitar, y el
  # tope es `$0` y no un importe negativo.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.donations_base_limit = $0.00

#[test]
declaration scope Test_Art18_3_One_Cent_Taxable_Base:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_3_One_Cent_Taxable_Base:
  # El céntimo siguiente al cero: el 10 por ciento de 0,01 euros es 0,001 y no llega al céntimo, de
  # modo que el tope es `$0.00`. Es el `u + 0,01` del extremo inferior `$0` del apartado 3.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $0.00
  assertion result.donations_base_limit = $0.00

#[test]
declaration scope Test_Art18_3_Negative_Taxable_Base_Leaves_The_Cap_At_Zero:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Art18_3_Negative_Taxable_Base_Leaves_The_Cap_At_Zero:
  # Clase `negative_money`: los arts. 48.a y 50.3 LIRPF conservan el signo de la base liquidable, y
  # el 10 por ciento de una base negativa sería un tope negativo. Una deducción en cuota no puede ser
  # una minoración negativa (ADR 003 §4.1), así que el tope se acota en `$0`.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.family_unit_tax_bases_sum equals $0.00
  definition result.family_unit_members equals 1
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals -$500.00
  assertion result.donations_base_limit = $0.00
```

## 8. Clase `negative_money` — bases imponibles negativas

```catala
#[test]
declaration scope Test_Negative_Tax_Bases_Meet_Every_Income_Limit:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Negative_Tax_Bases_Meet_Every_Income_Limit:
  # Una base imponible negativa (art. 48.a LIRPF) y una suma familiar negativa cumplen los cuatro
  # límites de renta del art. 18, que comparan con `<=` contra umbrales positivos, y dejan el tope
  # del apartado 3 en cero. El módulo no recorta las bases a `$0` (ADR 003 §4.1): solo acota el tope
  # de la deducción del art. 9.
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$2,000.00
  definition result.family_unit_tax_bases_sum equals -$3,000.00
  definition result.family_unit_members equals 2
  definition result.general_taxable_base equals -$10,000.00
  definition result.savings_taxable_base equals -$5,000.00
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = true
  assertion result.articles_10_to_13_bis_income_limit_met = true
  assertion result.donations_base_limit = $0.00

#[test]
declaration scope Test_Negative_Income_Limit_Is_Still_Bounded_By_A_Positive_Family_Sum:
  output result scope Madrid_deduction_limits.MadridDeductionsIncomeLimits

scope Test_Negative_Income_Limit_Is_Still_Bounded_By_A_Positive_Family_Sum:
  # La base del contribuyente negativa no salva el límite de la unidad familiar del párrafo tercero
  # ni el del apartado 2: cada umbral se mide con su propia suma, y 92.790,01 euros con tres miembros
  # quedan fuera del apartado 2 mientras la suma familiar de 61.860,01 queda fuera del párrafo
  # tercero.
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals -$500.00
  definition result.savings_tax_base equals -$250.00
  definition result.family_unit_tax_bases_sum equals $92,790.01
  definition result.family_unit_members equals 3
  definition result.general_taxable_base equals -$2,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.articles_6_7_8_income_limit_met = true
  assertion result.article_4_income_limit_met = true
  assertion result.family_unit_income_limit_met = false
  assertion result.articles_10_to_13_bis_income_limit_met = false
  assertion result.donations_base_limit = $0.00
```
