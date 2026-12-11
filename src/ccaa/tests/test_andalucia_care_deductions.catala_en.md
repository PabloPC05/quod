> Using Andalucia_care_deductions
> Using Fiscal_types
> Using Minimo_personal

# Tests (Coder) — W2-AN-08 Deducciones por asistencia a personas con discapacidad y por ayuda
# doméstica

Umbrales del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`:

- **80.000,00 euros** del art. 18.1, párrafo segundo, en tributación individual: 79.999,99, 80.000,00
  y 80.000,01, medidos sobre la suma de las bases imponibles general y del ahorro, y con las dos bases
  repartidas en un caso.
- **100.000,00 euros** del mismo párrafo en tributación conjunta: 99.999,99, 100.000,00 y 100.000,01,
  también sobre la suma de las dos bases y con las dos repartidas en un caso.
- **500,00 euros**, el tope de los arts. 18.3 y 19.1. Aquí el umbral se lee en la propia deducción
  —499,99, 500,00 y 500,01 euros—, porque el artículo no compara ninguna base con el tope sino que
  recorta el resultado de aplicar el 20 %: 499,99 euros salen de una cotización de 2.499,95, 500,00 de
  2.500,00 y 500,01 de 2.500,05, que el límite deja en 500,00. Se añaden además las cotizaciones
  2.499,99 (499,998, que redondea a 500,00), 2.500,01 (500,002, que también redondea a 500,00) y
  2.501,00 (500,20, que el tope recorta), que fijan el efecto del céntimo de `money` en la frontera.
- **75 años** del art. 19.1.b): la frontera se prueba en 74, 75 y 76 años cumplidos a la fecha de
  devengo. «Igual o superior a 75 años» es `completed_age >= 75` (ADR 002 y ADR 003 §1.1), de modo que
  quien cumple 75 años el mismo 31 de diciembre da derecho y quien los cumple el 1 de enero siguiente
  no. La edad se calcula con `Fiscal_types.CompletedAge` dentro del módulo, así que estas fronteras sí
  son casos ejecutables, a diferencia de los contadores ya depurados de otros tickets.

El art. 18.1 concede 100 euros «por persona con discapacidad» y las listas que publica
`Minimo_personal` no filtran por discapacidad, porque los arts. 58.1 y 59 LIRPF solo miran el derecho
al mínimo por descendientes y por ascendientes: los casos de la sección de recuento incluyen un
descendiente y un ascendiente con `disability_level: None` que no suman, porque el grado igual o
superior al 33 por ciento del art. 60.3 LIRPF es el que da derecho al mínimo por discapacidad.

El `$0` aparece en cada umbral de dinero en `$0.00` y `$0.01` donde la magnitud es una cotización
(arts. 18.3 y 19.1) y en `$0.00` para las bases imponibles del art. 18.1.

Las tres clases de entrada del ticket se cubren así: `negative_money`, con bases imponibles negativas
—que se conservan con su signo y cumplen el límite (ADR 003 §4.1)— y con cotizaciones negativas, que
la deducción acota en `$0`; `empty_and_singleton_list`, con las dos listas vacías y con un solo
descendiente y un solo ascendiente; `zero_divisor`, con `taxpayers_sharing_deduction` a 0 en el
prorrateo del art. 18.2 —precondición entero >= 1 que el módulo blinda con `Integer.max`—.

Los importes esperados están calculados a mano desde los arts. 18 y 19 de la Ley 5/2021, sin ejecutar
el módulo.

## Artículo 18.1 y 18.2 — 100 euros por persona con discapacidad y prorrateo

### Cuantía y lista vacía

```catala
#[test]
declaration scope Test_W2AN08_Art18_Una_Persona:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Una_Persona:
  # Art. 18.1: 100 euros por una persona con discapacidad que genera el mínimo de descendientes, con
  # un solo contribuyente con derecho y las bases muy por debajo del límite: 100,00 x 1 / 1 = 100,00.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_Listas_Vacias:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Listas_Vacias:
  # Clase `empty_and_singleton_list`: sin ninguna persona con discapacidad en las dos listas no hay
  # derecho, aunque la base imponible esté muy por debajo del límite. La regla base de importe cero se
  # aplica sin condición negativa.
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $0.00
```

### Recuento de personas y prorrateo del art. 18.2

```catala
#[test]
declaration scope Test_W2AN08_Art18_Dos_Descendientes:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Dos_Descendientes:
  # Art. 18.1: la cuantía es «por persona con discapacidad», no por familia: 100,00 x 2 = 200,00.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_Descendientes_Y_Ascendientes:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Descendientes_Y_Ascendientes:
  # Art. 18.1: el mínimo por discapacidad de descendientes y el de ascendientes se suman, porque la
  # ley dice «de descendientes o ascendientes»: dos descendientes y un ascendiente son tres personas y
  # 100,00 x 3 = 300,00.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant { -- ascendant_birth_date: |1945-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_Descendiente_Sin_Discapacidad_No_Cuenta:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Descendiente_Sin_Discapacidad_No_Cuenta:
  # Art. 18.1 y art. 60.3 LIRPF: la cuantía es «por persona con discapacidad», y la lista de
  # `Minimo_personal` no filtra por discapacidad (arts. 58.1 y 59). Con un descendiente con
  # discapacidad y otro con `disability_level: None`, solo suma el primero: 100,00 y no 200,00.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_Ascendiente_Sin_Discapacidad_No_Cuenta:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Ascendiente_Sin_Discapacidad_No_Cuenta:
  # El mismo filtro del art. 60.3 LIRPF sobre la lista de ascendientes: un ascendiente que convive y
  # genera el mínimo del art. 59 sin discapacidad no da derecho a los 100 euros del art. 18.1, así
  # que la regla base de importe cero se aplica sin condición negativa.
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant { -- ascendant_birth_date: |1945-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_Prorrateo_Dos_Contribuyentes:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Prorrateo_Dos_Contribuyentes:
  # Art. 18.2: con dos contribuyentes con derecho, la mitad de los 300,00 euros: 150,00. La cadena se
  # compone en `decimal` y solo el último producto toca `money` (ADR 003 §3.c.1 y §3.d.1).
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant { -- ascendant_birth_date: |1945-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_person_assistance_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_Prorrateo_Tres_Contribuyentes:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Prorrateo_Tres_Contribuyentes:
  # Art. 18.2: con tres contribuyentes con derecho y una sola persona con discapacidad, 100,00 / 3 =
  # 33,33. La cadena anterior —dividir primero y multiplicar después sobre `money`— daría 33,34.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.disabled_person_assistance_deduction = $33.33
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_Divisor_Cero:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Divisor_Cero:
  # Clase `zero_divisor`: el número de contribuyentes con derecho es una precondición del llamador
  # (entero >= 1, ADR 003 §4.4) y el módulo acota el divisor con `Integer.max of (…, 1)`, así que el
  # valor fuera de contrato no divide por cero y la deducción es la de un solo contribuyente.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.disabled_person_assistance_deduction = $100.00
```

### Frontera de 80.000 euros en tributación individual

```catala
#[test]
declaration scope Test_W2AN08_Art18_Individual_79999_99:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Individual_79999_99:
  # u - 0,01 del límite del art. 18.1, párrafo segundo, en individual: 79.999,99 euros de suma de
  # bases dan derecho.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $79,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_Individual_80000_00:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Individual_80000_00:
  # u del límite en individual: «no sea superior a 80.000 euros» es `<=` (ADR 003 §1.1), así que los
  # 80.000,00 euros exactos dan derecho.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_Individual_80000_01:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Individual_80000_01:
  # u + 0,01 del límite en individual: 80.000,01 euros lo superan y la deducción se pierde.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_Individual_80000_Repartida:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Individual_80000_Repartida:
  # Art. 18.1, párrafo segundo: el límite se mide sobre la suma de las dos bases, no sobre una sola,
  # y las bases llegan repartidas del cierre de la Oleada 1 (W1-13): 40.000,00 + 40.000,00 son
  # 80.000,00 euros y dan derecho; 40.000,00 + 40.000,01 lo perderían.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

### Frontera de 100.000 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2AN08_Art18_Conjunta_99999_99:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Conjunta_99999_99:
  # u - 0,01 del límite del art. 18.1, párrafo segundo, en conjunta: 99.999,99 euros dan derecho.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $99,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_Conjunta_100000_00:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Conjunta_100000_00:
  # u del límite en conjunta: 100.000,00 euros exactos dan derecho.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_Conjunta_100000_Repartida:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Conjunta_100000_Repartida:
  # Art. 18.1, párrafo segundo: con las dos bases repartidas, 60.000,00 + 40.000,00 son los
  # 100.000,00 euros del límite en conjunta y dan derecho.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_Conjunta_100000_01:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Conjunta_100000_01:
  # u + 0,01 del límite en conjunta: 100.000,01 euros lo superan y no hay deducción.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $100,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $0.00
```

### Bases negativas

```catala
#[test]
declaration scope Test_W2AN08_Art18_Base_General_Negativa:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Art18_Base_General_Negativa:
  # Clase `negative_money`: la base imponible general negativa se conserva con su signo (arts. 48.a y
  # 50.3 LIRPF y ADR 003 §4.1) y el límite de 80.000 euros se cumple con holgura.
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals -$12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

## Artículo 18.3 — 20 % de la cuota fija de Empleados del Hogar

```catala
#[test]
declaration scope Test_W2AN08_Art18_3_Cotizacion_2000:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Art18_3_Cotizacion_2000:
  # Art. 18.3: el 20 % de 2.000,00 euros son 400,00, por debajo del tope.
  definition result.social_security_household_employee_contributions equals $2,000.00
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_3_Cotizacion_2499_99:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Art18_3_Cotizacion_2499_99:
  # u - 0,01 de la cotización que alcanza el tope del art. 18.3: 2.499,99 x 20 % = 499,998, que el
  # céntimo de `money` redondea a 500,00 (ADR 003 §3.d.4).
  definition result.social_security_household_employee_contributions equals $2,499.99
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_3_Cotizacion_2500:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Art18_3_Cotizacion_2500:
  # u: 2.500,00 x 20 % = 500,00, exactamente el límite «de 500 euros anuales por contribuyente».
  definition result.social_security_household_employee_contributions equals $2,500.00
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_3_Cotizacion_2499_95:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Art18_3_Cotizacion_2499_95:
  # u - 0,01 del tope leído sobre la propia deducción: 2.499,95 x 20 % son 499,99 euros, el último
  # céntimo por debajo del límite de 500 euros anuales del art. 18.3.
  definition result.social_security_household_employee_contributions equals $2,499.95
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_3_Cotizacion_2500_01:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Art18_3_Cotizacion_2500_01:
  # u + 0,01 del tope leído sobre la propia deducción: 2.500,05 x 20 % son 500,01 euros y el límite
  # de 500 euros anuales por contribuyente los recorta a 500,00 ($500.01 de producto frente a
  # $500.00 de deducción).
  definition result.social_security_household_employee_contributions equals $2,500.05
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_3_Cotizacion_2501:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Art18_3_Cotizacion_2501:
  # Art. 18.3: 2.501,00 x 20 % = 500,20, y el límite de 500 euros lo recorta: 500,00.
  definition result.social_security_household_employee_contributions equals $2,501.00
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_3_Cotizacion_Cero:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Art18_3_Cotizacion_Cero:
  # El $0 de la magnitud: sin cotización no hay deducción.
  definition result.social_security_household_employee_contributions equals $0.00
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_3_Cotizacion_0_01:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Art18_3_Cotizacion_0_01:
  # El $0,01 de la magnitud: el 20 % de un céntimo son 0,002 euros, que no llegan a un céntimo de
  # deducción (ADR 003 §3.d.4).
  definition result.social_security_household_employee_contributions equals $0.01
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_3_Sin_Ayuda_De_Terceras_Personas:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Art18_3_Sin_Ayuda_De_Terceras_Personas:
  # Art. 18.3: el derecho exige que se acredite que la persona con discapacidad necesita ayuda de
  # terceras personas y genera el mínimo por gastos de asistencia (art. 60.1, párrafo segundo, LIRPF).
  definition result.social_security_household_employee_contributions equals $2,500.00
  definition result.disabled_person_requires_third_party_assistance equals false
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_3_Sin_Afiliacion_En_Andalucia:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Art18_3_Sin_Afiliacion_En_Andalucia:
  # Art. 18.3, último párrafo: «Únicamente tendrá derecho a esta deducción el contribuyente titular
  # del hogar familiar que conste como tal en la Tesorería General de la Seguridad Social, por la
  # afiliación en Andalucía».
  definition result.social_security_household_employee_contributions equals $2,500.00
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals false
  assertion result.dependent_care_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art18_3_Cotizacion_Negativa:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Art18_3_Cotizacion_Negativa:
  # Clase `negative_money`: una cotización negativa está fuera del dominio del llamador; la deducción
  # es una minoración de cuota y se acota en $0 (ADR 003 §4.1).
  definition result.social_security_household_employee_contributions equals -$2,000.00
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $0.00
```

## Artículo 19 — 20 % de la cotización del empleado o empleada del hogar

### Letra a) del art. 19.1: hijos y rendimientos

```catala
#[test]
declaration scope Test_W2AN08_Art19_Letra_A_Sin_Conyuge:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Letra_A_Sin_Conyuge:
  # Art. 19.1.a): el titular sin cónyuge ni pareja es madre o padre de hijos con derecho al mínimo por
  # descendientes y percibe rendimientos del trabajo: 2.000,00 x 20 % = 400,00. Sin cónyuge, la fecha
  # de nacimiento del cónyuge llega `Absent` y el requisito se agota en el titular.
  definition result.social_security_household_employee_contributions equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Letra_A_Conyuge_Ambos_Rendimientos:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Letra_A_Conyuge_Ambos_Rendimientos:
  # Art. 19.1.a), párrafo segundo: «ambos deberán percibir rendimientos del trabajo o de actividades
  # económicas». Con los dos rendimientos, la deducción es 2.000,00 x 20 % = 400,00.
  definition result.social_security_household_employee_contributions equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals true
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Present content |1987-07-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Letra_A_Conyuge_Sin_Rendimientos:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Letra_A_Conyuge_Sin_Rendimientos:
  # Art. 19.1.a), párrafo segundo: si hay cónyuge o pareja y solo uno percibe rendimientos, no hay
  # deducción, porque «ambos deberán percibir».
  definition result.social_security_household_employee_contributions equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Present content |1987-07-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Sin_Hijos_Ni_Rendimientos:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Sin_Hijos_Ni_Rendimientos:
  # Art. 19.1.a): sin hijos con derecho al mínimo por descendientes y sin rendimientos del trabajo o
  # de actividades económicas no se cumple la letra a), y con 41 años tampoco la b).
  definition result.social_security_household_employee_contributions equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

### Letra b) del art. 19.1: frontera de los 75 años

```catala
#[test]
declaration scope Test_W2AN08_Art19_Edad_Titular_74:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Edad_Titular_74:
  # u - 1 de la frontera de edad: 74 años cumplidos el 31 de diciembre de 2026 no llegan al «igual o
  # superior a 75 años» de la letra b) (ADR 002 y ADR 003 §1.3), y sin la letra a) no hay deducción.
  definition result.social_security_household_employee_contributions equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1952-06-01|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Edad_Titular_75:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Edad_Titular_75:
  # u de la frontera de edad: 75 años cumplidos dan derecho por la letra b); 2.000,00 x 20 % = 400,00.
  definition result.social_security_household_employee_contributions equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1951-06-01|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Edad_Titular_76:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Edad_Titular_76:
  # u + 1 de la frontera de edad: 76 años cumplidos cumplen la letra b) con holgura.
  definition result.social_security_household_employee_contributions equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1950-06-01|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Edad_Conyuge_75:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Edad_Conyuge_75:
  # Art. 19.1.b): la edad la puede cumplir «su cónyuge o pareja». Titular de 41 años y cónyuge de 75:
  # hay deducción por la letra b) aunque no haya hijos ni rendimientos.
  definition result.social_security_household_employee_contributions equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Present content |1951-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Edad_Conyuge_74:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Edad_Conyuge_74:
  # u - 1 de la frontera de edad del cónyuge: 74 años no llegan, y el titular tampoco los cumple, así
  # que no hay deducción.
  definition result.social_security_household_employee_contributions equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Present content |1952-06-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Edad_Aniversario_El_Dia_De_Devengo:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Edad_Aniversario_El_Dia_De_Devengo:
  # Clase `boundary_dates`: quien cumple 75 años el mismo 31 de diciembre, fecha de devengo del
  # ejercicio (art. 12.2 LIRPF), los tiene cumplidos ese día (Fiscal_types.CompletedAge) y cumple la
  # letra b) del art. 19.1.
  definition result.social_security_household_employee_contributions equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1951-12-31|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Edad_Aniversario_Al_Dia_Siguiente:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Edad_Aniversario_Al_Dia_Siguiente:
  # Clase `boundary_dates`: quien nace el 1 de enero de 1952 cumple 75 años el 1 de enero de 2027, un
  # día después del devengo, así que a 31 de diciembre de 2026 tiene 74 y no cumple la letra b).
  definition result.social_security_household_employee_contributions equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1952-01-01|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

### Tope de 500 euros del art. 19.1

```catala
#[test]
declaration scope Test_W2AN08_Art19_Tope_2499_99:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Tope_2499_99:
  # u - 0,01 de la cotización que alcanza el tope: 2.499,99 x 20 % = 499,998, que redondeado al
  # céntimo es 500,00.
  definition result.social_security_household_employee_contributions equals $2,499.99
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Tope_2500:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Tope_2500:
  # u: 2.500,00 x 20 % = 500,00, exactamente «un límite máximo de 500 euros anuales».
  definition result.social_security_household_employee_contributions equals $2,500.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Tope_2500_01:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Tope_2500_01:
  # u + 0,01: 2.500,01 x 20 % = 500,002, que redondeado sigue siendo 500,00; el tope muerde con el
  # céntimo 2.501,00 (500,20), que se prueba en el caso siguiente.
  definition result.social_security_household_employee_contributions equals $2,500.01
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Tope_2501:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Tope_2501:
  # Art. 19.1: 2.501,00 x 20 % = 500,20 y el límite máximo de 500 euros anuales lo recorta: 500,00.
  definition result.social_security_household_employee_contributions equals $2,501.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $500.00
```

### Sin derecho, cotización nula y cotización negativa

```catala
#[test]
declaration scope Test_W2AN08_Art19_Sin_Afiliacion_En_Andalucia:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Sin_Afiliacion_En_Andalucia:
  # Art. 19.1: el derecho exige ser «la persona titular del hogar familiar … que conste en la
  # Tesorería General de la Seguridad Social por la afiliación en Andalucía» y que la vivienda
  # constituya su vivienda habitual.
  definition result.social_security_household_employee_contributions equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals false
  assertion result.household_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Cotizacion_Cero:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Cotizacion_Cero:
  # El $0 de la magnitud: sin cotización no hay deducción aunque se cumpla la letra a).
  definition result.social_security_household_employee_contributions equals $0.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Cotizacion_0_01:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Cotizacion_0_01:
  # El $0,01 de la magnitud: el 20 % de un céntimo son 0,002 euros, que no llegan a un céntimo de
  # deducción (ADR 003 §3.d.4).
  definition result.social_security_household_employee_contributions equals $0.01
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Art19_Cotizacion_Negativa:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Art19_Cotizacion_Negativa:
  # Clase `negative_money`: una cotización negativa está fuera del dominio del llamador; la deducción
  # es una minoración de cuota y se acota en $0 (ADR 003 §4.1).
  definition result.social_security_household_employee_contributions equals -$1,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1985-03-15|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```
