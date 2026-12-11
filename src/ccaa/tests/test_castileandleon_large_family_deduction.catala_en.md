> Using CastileAndLeon_large_family_deduction
> Using Fiscal_types
> Using Minimo_personal

# Tests de frontera — W2-CL-03. Deducción por familia numerosa (arts. 3 y 10 de Castilla y León)

Los cuatro umbrales del ticket son el número de descendientes con derecho al mínimo por
descendiente —cuatro, cinco y el sexto— y el grado de discapacidad del 65 %. Los tres primeros son
umbrales de números enteros, así que su frontera se prueba en `u-1`, `u` y `u+1` (ADR 003 §1.2,
punto 4: el rango de enteros es cerrado por los dos extremos y aquí los escalones del art. 3.1 son
de número exacto, de modo que `u-1` es el escalón anterior y `u+1` el siguiente). El grado del 65 %
llega como `Fiscal_types.DisabilityLevel`, cuyo constructor `AtLeast65` es «igual o superior al
65 %» y `Between33And65` el lado que no computa (ADR 003 §1.1).

Los importes esperados están calculados a mano desde el texto legal, sin ejecutar el módulo: 600
euros con carácter general (art. 3.1.a), 1.500 con cuatro descendientes (art. 3.1.b), 2.500 con
cinco (art. 3.1.c) y 1.000 euros adicionales por cada descendiente a partir del sexto, sumados a la
cuantía de la letra c) (art. 3.1.d). El incremento del art. 3.2 son 600 euros una sola vez por
declaración, no por persona. El prorrateo del art. 10.3.a) es por partes iguales, se aplica sobre la
suma ya formada y es el único producto de la cadena (ADR 003 §3.d.1).

No hay ninguna entrada en `money`, así que la frontera monetaria del `$0` se prueba donde el texto
la sitúa: la cuantía general de 600 euros es la menor cuantía legal del precepto, y el único
resultado nulo es el de quien no acredita la condición de familia numerosa (art. 3.1, párrafo
primero). Las dos clases de entrada del ticket se cubren así: `empty_and_singleton_list`, con la
lista de descendientes vacía y con la de un solo descendiente, y `zero_divisor`, con
`taxpayers_sharing_deduction` a 0 —que `Integer.max of (…, 1)` acota a 1 para que la declaración se
lleve el importe íntegro— y con el mismo dato en negativo.

```catala
#[test]
declaration scope Test_W2CL03_Coder_01_Sin_Titulo_De_Familia_Numerosa:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_01_Sin_Titulo_De_Familia_Numerosa:
  # Art. 3.1, párrafo primero: «Los contribuyentes que sean miembros de una familia numerosa y
  # convivan con los restantes miembros … podrán deducirse». Sin título acreditado no hay derecho y
  # la deducción es 0,00 (suelo en `$0`, ADR 003 §4.1).
  definition result.large_family_title equals false
  definition result.allowance_generating_descendants equals []
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_02_Sin_Titulo_Con_Cinco_Descendientes:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_02_Sin_Titulo_Con_Cinco_Descendientes:
  # Art. 3.1, párrafo primero: el tamaño de la familia no sustituye al título. Cinco descendientes
  # con derecho al mínimo sin condición de familia numerosa acreditada devuelven 0,00 y no los
  # 2.500 euros de la letra c).
  definition result.large_family_title equals false
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2010-03-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-05-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-09-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-11-11| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_03_Lista_Vacia:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_03_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin descendientes con derecho al mínimo la familia numerosa
  # cobra la cuantía general del art. 3.1.a), que depende solo del título y no del número de hijos:
  # 600 euros.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals []
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_04_Un_Solo_Descendiente:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_04_Un_Solo_Descendiente:
  # Clase `empty_and_singleton_list`: un único descendiente con derecho al mínimo sigue en la
  # cuantía general del art. 3.1.a), 600 euros.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_05_Tres_Descendientes_Umbral_Cuatro_Menos_Uno:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_05_Tres_Descendientes_Umbral_Cuatro_Menos_Uno:
  # Frontera del umbral de cuatro descendientes, lado `u-1`: tres descendientes con derecho al
  # mínimo no llegan al supuesto de la letra b) y se quedan en la cuantía general de la letra a),
  # 600 euros.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-04-10| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2015-08-22| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2019-01-05| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_06_Cuatro_Descendientes_Umbral:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_06_Cuatro_Descendientes_Umbral:
  # Frontera del umbral de cuatro descendientes, valor exacto `u`: art. 3.1.b), «la deducción por
  # familia numerosa será de 1.500 euros».
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2010-02-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2013-06-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2017-10-09| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2021-12-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_07_Cinco_Descendientes_Umbral_De_Cuatro_Mas_Uno:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_07_Cinco_Descendientes_Umbral_De_Cuatro_Mas_Uno:
  # Frontera del umbral de cuatro descendientes, lado `u+1`, y frontera del umbral de cinco, valor
  # exacto: art. 3.1.c), «una familia numerosa con cinco descendientes …, la deducción … será de
  # 2.500 euros».
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2008-01-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2011-04-11| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-09-07| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-02-28| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2022-05-16| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $2,500.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_08_Seis_Descendientes_Umbral_Del_Sexto:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_08_Seis_Descendientes_Umbral_Del_Sexto:
  # Frontera del sexto descendiente, valor exacto `u`: art. 3.1.d), «La deducción del apartado
  # anterior se incrementará en 1.000 euros adicionales a partir del sexto». 2.500 + 1.000 = 3.500.
  # El Manual de Renta 2025 precisa que el incremento es por cada descendiente a partir del sexto.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2006-03-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2009-06-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-08-24| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2015-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2019-04-18| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2023-07-03| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $3,500.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_09_Siete_Descendientes_Sexto_Mas_Uno:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_09_Siete_Descendientes_Sexto_Mas_Uno:
  # Frontera del sexto descendiente, lado `u+1`: el art. 3.1.d) incrementa en 1.000 euros «a partir
  # del sexto y sucesivos descendientes», de modo que el séptimo añade otro tramo: 2.500 + 2.000 =
  # 4.500 euros.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2005-05-05| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2007-07-07| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2010-10-10| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2013-03-21| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-09-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2020-01-27| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $4,500.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_10_Diez_Descendientes:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_10_Diez_Descendientes:
  # Art. 3.1.d) con varios tramos: diez descendientes con derecho al mínimo son 2.500 + 5 × 1.000 =
  # 7.500 euros (del sexto al décimo hay cinco incrementos).
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2002-01-02| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2003-02-03| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2005-03-04| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2007-04-05| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2009-05-06| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2011-06-07| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2013-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2015-08-09| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-09-10| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2021-10-11| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_11_Conyuge_Con_Grado_65:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_11_Conyuge_Con_Grado_65:
  # Frontera del grado del 65 %, lado que computa, por el cónyuge: art. 3.2, «Cuando alguno de los
  # cónyuges … tenga un grado de discapacidad igual o superior al 65 %». Cuatro descendientes (art.
  # 3.1.b, 1.500) más 600 = 2.100 euros.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2011-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2013-03-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-05-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2020-07-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals AtLeast65
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $2,100.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_12_Conyuge_Entre_33_Y_65:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_12_Conyuge_Entre_33_Y_65:
  # Frontera del grado del 65 %, lado que no computa, por el cónyuge: un grado `Between33And65` no
  # es «igual o superior al 65 %» (ADR 003 §1.1) y no genera el incremento del art. 3.2. Cuatro
  # descendientes sin discapacidad: 1.500 euros.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2011-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2013-03-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-05-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2020-07-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals Between33And65
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_13_Descendiente_Con_Grado_65:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_13_Descendiente_Con_Grado_65:
  # Frontera del grado del 65 %, lado que computa, por un descendiente: art. 3.2 sobre las letras a),
  # b) y c). Cinco descendientes (2.500) con uno de ellos `AtLeast65` más 600 = 3.100 euros.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2009-02-02| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2011-04-04| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-06| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2017-08-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2021-10-10| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $3,100.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_14_Dos_Personas_Con_Grado_65:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_14_Dos_Personas_Con_Grado_65:
  # Art. 3.2: el incremento es único y no se multiplica por el número de personas con el grado. El
  # cónyuge y un descendiente con `AtLeast65` sobre una familia de cuatro descendientes (1.500)
  # suman 600 euros una sola vez: 2.100 y no 2.700.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2010-05-12| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-07-19| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2015-09-26| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2019-11-02| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals AtLeast65
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $2,100.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_15_Discapacidad_Con_Cuantia_General:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_15_Discapacidad_Con_Cuantia_General:
  # Art. 3.2 sobre la letra a): el incremento de 600 euros también alcanza la cuantía general de 600
  # euros. Un solo descendiente con `AtLeast65` y el cónyuge sin discapacidad: 600 + 600 = 1.200.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-03| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_16_Discapacidad_Con_Seis_Descendientes:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_16_Discapacidad_Con_Seis_Descendientes:
  # Arts. 3.1.d) y 3.2 juntos: la deducción de la letra c) con su incremento del sexto (3.500) más
  # los 600 euros del grado del 65 % = 4.100 euros.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2006-01-09| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2008-03-18| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2011-05-27| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-06| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-09-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2022-11-24| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals AtLeast65
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $4,100.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_17_Prorrateo_Entre_Dos_Contribuyentes:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_17_Prorrateo_Entre_Dos_Contribuyentes:
  # Art. 10.3.a): el importe «se prorrateará en la declaración de cada uno de ellos». Cuatro
  # descendientes (1.500) entre dos contribuyentes con derecho: 750,00 euros.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2011-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2013-03-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-05-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2020-07-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_18_Prorrateo_Entre_Tres_Contribuyentes:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_18_Prorrateo_Entre_Tres_Contribuyentes:
  # Art. 10.3.a) con fracción de céntimo: cinco descendientes con el grado del 65 % en uno de ellos
  # son 2.500 + 600 = 3.100 euros entre tres contribuyentes, 1.033,333… que se convierte a `money`
  # una sola vez (ADR 003 §3.d.1): 1.033,33.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2009-02-02| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2011-04-04| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-06| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2017-08-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2021-10-10| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $1,033.33
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_19_Prorrateo_Entre_Cuatro_Contribuyentes:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_19_Prorrateo_Entre_Cuatro_Contribuyentes:
  # Art. 10.3.a) con seis descendientes (3.500) entre cuatro contribuyentes: 875,00 euros exactos,
  # sin céntimo de resto.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2006-03-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2009-06-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-08-24| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2015-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2019-04-18| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2023-07-03| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.large_family_deduction = $875.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_20_Divisor_Cero:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_20_Divisor_Cero:
  # Clase `zero_divisor`: un número de contribuyentes de 0 es un dato fuera de dominio del llamador
  # (ADR 003 §4.4) y se acota a 1 con `Integer.max of (…, 1)`, de modo que la declaración se lleva
  # el importe íntegro de cuatro descendientes: 1.500 euros. No hay división por cero.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2011-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2013-03-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-05-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2020-07-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL03_Coder_21_Divisor_Negativo:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_W2CL03_Coder_21_Divisor_Negativo:
  # Clase `zero_divisor` por el otro extremo: un número negativo de contribuyentes también se acota
  # a 1 con `Integer.max of (…, 1)` y la deducción por cinco descendientes (2.500) llega íntegra a la
  # declaración. La fracción de reparto nunca resulta negativa (ADR 003 §3.e.2).
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2008-01-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2011-04-11| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-09-07| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-02-28| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2022-05-16| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.large_family_deduction = $2,500.00
```
