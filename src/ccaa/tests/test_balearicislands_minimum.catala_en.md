> Using BalearicIslands_minimum
> Using Fiscal_types
> Using Minimo_personal

# Tests de frontera — W2-IB-02. Mínimo personal y familiar autonómico de Illes Balears (art. 2)

Los umbrales del ticket se prueban en sus cuatro puntos. Los de edad —65 y 75 años (art. 2.a) y art.
2.c)) y el de 3 años (art. 2.b) con el art. 58.2 LIRPF)— son comparaciones del texto («mayor de»,
«menor de») que el ADR 003 §1.3 resuelve con los años cumplidos, así que se prueban en `u-1`, `u` y
`u+1`; el `0` aparece en los importes y en la lista vacía. Los de porcentaje —33 % y 65 %
(art. 2.d) y art. 60 LIRPF)— no son importes con céntimos: se prueban con los tres constructores de
`Fiscal_types.DisabilityLevel` (`None`, `Between33And65` y `AtLeast65`), que es como la ley
identifica a la persona con discapacidad (art. 60.3 LIRPF).

Las dos clases de entrada del ticket se cubren así: `empty_and_singleton_list`, con la lista vacía y
con la de un solo descendiente y un solo ascendiente en los tres `scope` que los consumen;
`zero_divisor`, con un `taxpayers_sharing_minimum` a 0 en los cuatro `scope` que prorratean —es la
precondición que el ADR 003 §4.4 deja al llamador y el módulo acota con `Integer.max`—. Se añade
`boundary_dates` con nacimientos en 31 de enero, que son las fechas en que el cómputo de la edad
cumplida cambia de un día para otro.

Los importes esperados están calculados a mano desde el art. 2 del Decreto Legislativo 1/2014 y los
arts. 56.3 y 57 a 61 de la Ley 35/2006, sin ejecutar el módulo. El caso de control del
`docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §4 —nacido el 15 de marzo de 1960, devengo el 31
de diciembre de 2026, sin descendientes, ascendientes ni discapacidad: 5.550 + 1.265 = 6.815— está
reproducido tal cual, y el prorrateo se contrasta además con el caso que distingue la cadena de un
solo redondeo de la de un redondeo por parte.

## Mínimo del contribuyente (art. 2.a)

```catala
#[test]
declaration scope Test_W2IB02_Coder_Uno_Edad_Cero:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_W2IB02_Coder_Uno_Edad_Cero:
  # Frontera inferior del umbral de edad: recién nacido. Mínimo general del art. 57.1
  # LIRPF, que el art. 2 no incrementa.
  definition result.taxpayer_birth_date equals |2026-06-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Uno_Edad_64:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_W2IB02_Coder_Uno_Edad_64:
  # u-1 del umbral de 65 años: 64 años no alcanzan el aumento de 1.265 euros.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Uno_Edad_65:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_W2IB02_Coder_Uno_Edad_65:
  # u del umbral de 65 años: «mayor de sesenta y cinco años» son 65 cumplidos o más
  # (ADR 002 y ADR 003 §1.3). 5.550 + 1.265 = 6.815.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,815
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Uno_Edad_66:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_W2IB02_Coder_Uno_Edad_66:
  # u+1 del umbral de 65 años.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,815
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Uno_Caso_De_Control_ADR_007:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_W2IB02_Coder_Uno_Caso_De_Control_ADR_007:
  # Caso de control numérico del ADR 007 §4: nacido el 15 de marzo de 1960 y devengo el
  # 31 de diciembre de 2026 son 66 años cumplidos, sin descendientes, ascendientes ni
  # discapacidad. 5.550 + 1.265 = 6.815; bajo la lectura que incrementa el mínimo
  # general serían 7.370.
  definition result.taxpayer_birth_date equals |1960-03-15|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,815
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Uno_Edad_74:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_W2IB02_Coder_Uno_Edad_74:
  # u-1 del umbral de 75 años: el aumento adicional de 1.540 euros todavía no se aplica.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,815
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Uno_Edad_75:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_W2IB02_Coder_Uno_Edad_75:
  # u del umbral de 75 años: el aumento de 1.540 euros se acumula sobre el de 65 años.
  # 5.550 + 1.265 + 1.540 = 8.355.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,355
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Uno_Edad_76:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_W2IB02_Coder_Uno_Edad_76:
  # u+1 del umbral de 75 años.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,355
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Uno_Frontera_De_Mes_Bajo_65:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_W2IB02_Coder_Uno_Frontera_De_Mes_Bajo_65:
  # Clase `boundary_dates`: nacido el 31 de enero, el día anterior a su 65 cumpleaños son
  # todavía 64 años. La edad se computa a la fecha de devengo (art. 61.3.ª) con los años
  # cumplidos.
  definition result.taxpayer_birth_date equals |1961-01-31|
  definition result.accrual_date equals |2026-01-30|
  assertion result.regional_taxpayer_personal_allowance = $5,550
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Uno_Frontera_De_Mes_65:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_W2IB02_Coder_Uno_Frontera_De_Mes_65:
  # Clase `boundary_dates`: el mismo nacimiento, el día del 65 cumpleaños del devengo.
  definition result.taxpayer_birth_date equals |1961-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.regional_taxpayer_personal_allowance = $6,815
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Uno_Frontera_De_Mes_Bajo_75:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_W2IB02_Coder_Uno_Frontera_De_Mes_Bajo_75:
  # Clase `boundary_dates`: el día anterior al 75 cumpleaños.
  definition result.taxpayer_birth_date equals |1951-01-31|
  definition result.accrual_date equals |2026-01-30|
  assertion result.regional_taxpayer_personal_allowance = $6,815
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Uno_Frontera_De_Mes_75:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_W2IB02_Coder_Uno_Frontera_De_Mes_75:
  # Clase `boundary_dates`: el día del 75 cumpleaños, 5.550 + 1.265 + 1.540 = 8.355.
  definition result.taxpayer_birth_date equals |1951-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.regional_taxpayer_personal_allowance = $8,355
```

## Mínimo por descendientes (art. 2.b)

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Lista_Vacia:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin descendientes con derecho no hay mínimo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Un_Descendiente:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Un_Descendiente:
  # Clase `empty_and_singleton_list`: el primer descendiente conserva la cuantía estatal
  # de 2.400 euros, porque el art. 2.b) solo enumera del segundo en adelante.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Dos_Descendientes:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Dos_Descendientes:
  # Art. 2.b): 2.400 por el primero y 2.700 × 1,10 = 2.970 por el segundo. 5.370.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,370
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Tres_Descendientes:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Tres_Descendientes:
  # Art. 2.b): 2.400 + 2.970 + (4.000 × 1,10 = 4.400) = 9.770.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,770
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Cuatro_Descendientes:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Cuatro_Descendientes:
  # Art. 2.b): el cuarto descendiente estrena la cuantía de 4.500 × 1,10 = 4.950.
  # 2.400 + 2.970 + 4.400 + 4.950 = 14.720.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2021-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,720
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Cinco_Descendientes:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Cinco_Descendientes:
  # Art. 2.b): el quinto y siguientes repiten la cuantía del cuarto.
  # 2.400 + 2.970 + 4.400 + 4.950 + 4.950 = 19.670.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2021-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2022-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $19,670
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Menor_De_Tres:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Menor_De_Tres:
  # Art. 58.2 LIRPF: dos años cumplidos son «menor de tres años» y el aumento de 2.800
  # euros conserva la cuantía estatal, porque el art. 2.b) no lo enumera.
  # 2.400 + 2.800 = 5.200.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,200
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Tres_Anos_Exactos:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Tres_Anos_Exactos:
  # u del umbral de tres años: tres años cumplidos ya no son «menor de tres años».
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2023-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Cuatro_Anos:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Cuatro_Anos:
  # u+1 del umbral de tres años.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2022-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Frontera_De_Mes_Menor_De_Tres:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Frontera_De_Mes_Menor_De_Tres:
  # Clase `boundary_dates`: nacido el 1 de enero de 2023, al 31 de diciembre de 2025
  # todavía tiene dos años y le corresponde el aumento.
  definition result.accrual_date equals |2025-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2023-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,200
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Adopcion_Mayor_De_Tres:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Adopcion_Mayor_De_Tres:
  # Art. 58.2, párrafo segundo, LIRPF: el aumento se concede también, con independencia
  # de la edad, en el período de la adopción o acogimiento. 2.400 + 2.800 = 5.200.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,200
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Segundo_Menor_De_Tres:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Segundo_Menor_De_Tres:
  # El aumento de 2.800 euros se suma al importe autonómico del tramo que ocupe el
  # descendiente: 2.400 + (2.970 + 2.800) = 8.170.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $8,170
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Tercero_Menor_De_Tres:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Tercero_Menor_De_Tres:
  # 2.400 + 2.970 + (4.400 + 2.800) = 12.570.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $12,570
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Fallecido_Primero:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Fallecido_Primero:
  # Art. 61.4.ª LIRPF y ADR 004 §4: la cuantía del descendiente fallecido es la estatal
  # de 2.400 euros, que el art. 2 no incrementa.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Fallecido_Segundo:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Fallecido_Segundo:
  # Art. 61.4.ª: el fallecido computa por 2.400 euros aunque ocupe el segundo lugar, de
  # modo que no estrena la cuantía autonómica de 2.970. 2.400 + 2.400 = 4.800.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $4,800
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Fallecido_Y_Vivo:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Fallecido_Y_Vivo:
  # Art. 61.4.ª por el primero y art. 2.b) por el segundo: 2.400 + 2.970 = 5.370.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,370
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Prorrateo_Dos_Contribuyentes:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Prorrateo_Dos_Contribuyentes:
  # Art. 61.1.ª LIRPF: el prorrateo es por persona. 2.400 / 2 = 1.200 por el primero y
  # 2.970 / 3 = 990 por el segundo. 1.200 + 990 = 2.190.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $2,190
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Redondeo_Unico:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Redondeo_Unico:
  # Art. 61.1.ª y ADR 003 §3.c.1: la cadena va en `decimal` y se convierte una sola vez.
  # 2.400 / 7 + 2.970 / 7 = 342,857… + 424,285… = 767,142… → 767,14. Redondeando cada
  # parte por separado saldrían 342,86 + 424,29 = 767,15, un céntimo de más.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  assertion result.regional_descendants_allowance = $767.14
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Dos_Divisor_Cero_Acotado:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_W2IB02_Coder_Dos_Divisor_Cero_Acotado:
  # Clase `zero_divisor`: el número de contribuyentes con derecho es una precondición
  # (entero ≥ 1); un 0 está fuera de contrato y se acota a 1 con `Integer.max` para que
  # el prorrateo no divida por cero (ADR 003 §4.4).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_descendants_allowance = $2,400
```

## Mínimo por ascendientes (art. 2.c)

```catala
#[test]
declaration scope Test_W2IB02_Coder_Tres_Lista_Vacia:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_W2IB02_Coder_Tres_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin ascendientes con derecho no hay mínimo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Tres_Un_Ascendiente_64:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_W2IB02_Coder_Tres_Un_Ascendiente_64:
  # Clase `empty_and_singleton_list`: 1.150 × 1,10 = 1.265, sin el aumento adicional,
  # porque 64 años no llegan al umbral de 75.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1962-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Tres_Un_Ascendiente_74:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_W2IB02_Coder_Tres_Un_Ascendiente_74:
  # u-1 del umbral de 75 años: el aumento de 1.540 euros todavía no se aplica.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Tres_Un_Ascendiente_75:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_W2IB02_Coder_Tres_Un_Ascendiente_75:
  # u del umbral de 75 años: 1.265 + 1.540 = 2.805.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,805
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Tres_Un_Ascendiente_76:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_W2IB02_Coder_Tres_Un_Ascendiente_76:
  # u+1 del umbral de 75 años.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,805
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Tres_Dos_Ascendientes:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_W2IB02_Coder_Tres_Dos_Ascendientes:
  # Art. 2.c): 1.265 por el de 74 años y 1.265 + 1.540 = 2.805 por el de 75. 4.070.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $4,070
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Tres_Fallecido:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_W2IB02_Coder_Tres_Fallecido:
  # Art. 61.4.ª LIRPF y ADR 004 §4: por el ascendiente fallecido la cuantía es la estatal
  # de 1.150 euros, que el art. 2 no incrementa.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-05-10| } -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Tres_Fallecido_Y_Vivo:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_W2IB02_Coder_Tres_Fallecido_Y_Vivo:
  # Art. 61.4.ª por el fallecido y art. 2.c) por el de 75 años: 1.150 + 2.805 = 3.955.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1960-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-05-10| } -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $3,955
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Tres_Prorrateo_Dos_Contribuyentes:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_W2IB02_Coder_Tres_Prorrateo_Dos_Contribuyentes:
  # Art. 61.1.ª LIRPF: 1.265 / 2 = 632,50 euros por el ascendiente compartido.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $632.50
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Tres_Redondeo_Unico:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_W2IB02_Coder_Tres_Redondeo_Unico:
  # Art. 61.1.ª y ADR 003 §3.c.1: 1.265 / 3 + 1.265 / 3 = 843,333… → 843,33. Redondeando
  # cada parte por separado saldrían 421,67 + 421,67 = 843,34, un céntimo de más.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1962-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1963-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $843.33
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Tres_Frontera_De_Mes_Bajo_75:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_W2IB02_Coder_Tres_Frontera_De_Mes_Bajo_75:
  # Clase `boundary_dates`: el día anterior al 75 cumpleaños del ascendiente.
  definition result.accrual_date equals |2026-01-30|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Tres_Frontera_De_Mes_75:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_W2IB02_Coder_Tres_Frontera_De_Mes_75:
  # Clase `boundary_dates`: el día del 75 cumpleaños. 1.265 + 1.540 = 2.805.
  definition result.accrual_date equals |2026-01-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,805
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Tres_Divisor_Cero_Acotado:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_W2IB02_Coder_Tres_Divisor_Cero_Acotado:
  # Clase `zero_divisor`: el divisor fuera de contrato se acota a 1.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_ascendants_allowance = $1,265
```

## Mínimo por discapacidad (art. 2.d)

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Sin_Discapacidad:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Sin_Discapacidad:
  # Clase `empty_and_singleton_list` y frontera inferior del grado: sin discapacidad no
  # hay mínimo por discapacidad.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $0
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Grado_33:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Grado_33:
  # u del umbral del 33 %: 3.000 × 1,10 = 3.300 euros, sin aumento por gastos de
  # asistencia.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $3,300
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Grado_33_Con_Asistencia:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Grado_33_Con_Asistencia:
  # Art. 60.1, párrafo segundo, LIRPF: 3.300 + 3.300 = 6.600 euros.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $6,600
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Grado_65:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Grado_65:
  # u del umbral del 65 %: 9.000 × 1,10 = 9.900 euros más los 3.300 del aumento, que el
  # art. 60.1 concede por el propio grado del 65 % sin exigir la ayuda de terceras
  # personas. 9.900 + 3.300 = 13.200.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $13,200
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Grado_65_Con_Asistencia:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Grado_65_Con_Asistencia:
  # El grado del 65 % ya concede el aumento por asistencia: acreditarlo además no lo
  # duplica. 9.900 + 3.300 = 13.200.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $13,200
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Sin_Grado_Con_Asistencia:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Sin_Grado_Con_Asistencia:
  # El aumento por gastos de asistencia presupone el mínimo por discapacidad: sin grado
  # acreditado no hay persona con discapacidad a la que concederlo (art. 60.3 LIRPF).
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Descendiente_33:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Descendiente_33:
  # Art. 60.2 LIRPF y art. 2.d): 3.300 euros por el descendiente con grado del 33 %.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,300
  assertion result.regional_ascendants_disability_allowance = $0
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Descendiente_33_Con_Asistencia:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Descendiente_33_Con_Asistencia:
  # Art. 60.2, párrafo segundo: 3.300 + 3.300 = 6.600 euros por el descendiente con grado
  # del 33 % que necesita ayuda de terceras personas.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $6,600
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Descendiente_65:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Descendiente_65:
  # 9.900 + 3.300 = 13.200 euros por el descendiente con grado del 65 %.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $13,200
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Descendiente_65_Con_Asistencia:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Descendiente_65_Con_Asistencia:
  # La ayuda de terceras personas no añade un segundo aumento a los 3.300 euros que ya
  # concede el grado del 65 %: 9.900 + 3.300 = 13.200.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $13,200
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Dos_Descendientes:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Dos_Descendientes:
  # 3.300 + 13.200 = 16.500 euros.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $16,500
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Descendiente_Sin_Grado_Ignorado:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Descendiente_Sin_Grado_Ignorado:
  # Art. 60.2: solo genera el mínimo el ascendiente o descendiente que sea persona con
  # discapacidad (art. 60.3).
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $0
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Descendiente_Prorrateado:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Descendiente_Prorrateado:
  # Art. 61.1.ª: 3.300 / 2 = 1.650 euros por el descendiente compartido.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $1,650
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Descendiente_Prorrateo_Redondeo_Unico:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Descendiente_Prorrateo_Redondeo_Unico:
  # Art. 61.1.ª y ADR 003 §3.c.1: el importe de cada persona, con su aumento, se divide
  # en `decimal`: 3.300 / 7 = 471,428… y (9.900 + 3.300) / 7 = 1.885,714…; la suma
  # 2.357,142… se convierte a `money` una sola vez → 2.357,14.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $2,357.14
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Ascendiente_33:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Ascendiente_33:
  # Art. 60.2 y art. 2.d): 3.300 euros por el ascendiente con grado del 33 %.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_disability_allowance = $3,300
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Ascendiente_65_Con_Asistencia:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Ascendiente_65_Con_Asistencia:
  # 9.900 + 3.300 = 13.200 euros por el ascendiente con grado del 65 %.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1936-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_disability_allowance = $13,200
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Total:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Total:
  # Art. 60, párrafo primero, LIRPF: el mínimo por discapacidad es la suma del del
  # contribuyente (3.300) y de los de sus descendientes (3.300) y ascendientes (13.200).
  # 3.300 + 3.300 + 13.200 = 19.800.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1936-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_contributor_disability_allowance = $3,300
  assertion result.regional_descendants_disability_allowance = $3,300
  assertion result.regional_ascendants_disability_allowance = $13,200
  assertion result.regional_disability_allowance = $19,800
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cuatro_Divisor_Cero_Acotado:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_W2IB02_Coder_Cuatro_Divisor_Cero_Acotado:
  # Clase `zero_divisor`: el divisor fuera de contrato se acota a 1.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_descendants_disability_allowance = $3,300
  assertion result.regional_ascendants_disability_allowance = $3,300
```

## Mínimo personal y familiar autonómico (art. 56.3 LIRPF)

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cinco_Control_ADR_007:
  output result scope BalearicIslands_minimum.BalearicIslandsPersonalAndFamilyAllowance
scope Test_W2IB02_Coder_Cinco_Control_ADR_007:
  # Caso de control del ADR 007 §4: contribuyente de 66 años sin descendientes,
  # ascendientes ni discapacidad. 6.815 + 0 + 0 + 0 = 6.815 euros de mínimo autonómico;
  # el ajuste del art. 56.3 LIRPF sería 6.815 − (5.550 + 1.150) = 115 euros.
  definition result.regional_taxpayer_personal_allowance equals $6,815
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $6,815
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cinco_Todos_Los_Componentes:
  output result scope BalearicIslands_minimum.BalearicIslandsPersonalAndFamilyAllowance
scope Test_W2IB02_Coder_Cinco_Todos_Los_Componentes:
  # Art. 56.3 LIRPF: suma de los cuatro mínimos. 6.815 + 5.370 + 2.805 + 3.300 = 18.290.
  definition result.regional_taxpayer_personal_allowance equals $6,815
  definition result.regional_descendants_allowance equals $5,370
  definition result.regional_ascendants_allowance equals $2,805
  definition result.regional_disability_allowance equals $3,300
  assertion result.regional_personal_and_family_allowance = $18,290
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cinco_Suelo_Cero:
  output result scope BalearicIslands_minimum.BalearicIslandsPersonalAndFamilyAllowance
scope Test_W2IB02_Coder_Cinco_Suelo_Cero:
  # Art. 56.3 LIRPF y ADR 003 §4.1: sin ningún componente el mínimo autonómico es 0,00.
  definition result.regional_taxpayer_personal_allowance equals $0
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0
```

```catala
#[test]
declaration scope Test_W2IB02_Coder_Cinco_Un_Centimo:
  output result scope BalearicIslands_minimum.BalearicIslandsPersonalAndFamilyAllowance
scope Test_W2IB02_Coder_Cinco_Un_Centimo:
  # Frontera `$0.01` del suelo `$0` en cada sumando por separado (ADR 003 §4.1).
  definition result.regional_taxpayer_personal_allowance equals $0.01
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0.01
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0.02
```
