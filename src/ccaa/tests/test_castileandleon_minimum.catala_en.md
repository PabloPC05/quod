> Using CastileAndLeon_minimum
> Using Fiscal_types
> Using Minimo_personal

# Tests de frontera — W2-CL-02. Mínimo personal y familiar autonómico de Castilla y León (art. 1 bis)

Los umbrales del ticket se prueban en sus tres puntos. Los de edad —65 y 75 años (art. 1 bis.Uno.b) y
1 bis.Tres.b)) y el de 3 años (art. 1 bis.Dos.b)— son comparaciones del texto («superior a», «mayor
de», «menor de») que el ADR 003 §1.3 resuelve con los años cumplidos, así que se prueban en `u-1`,
`u` y `u+1`; no hay céntimos de edad que probar. Los de porcentaje —33 % y 65 % (art. 1 bis.Cuatro)—
no son importes: se prueban con los tres constructores de `Fiscal_types.DisabilityLevel` (`None`,
`Between33And65` y `AtLeast65`), que es como la ley identifica a la persona con discapacidad
(art. 60.3 LIRPF).

Las tres clases de entrada del ticket se cubren así: `empty_and_singleton_list`, con la lista vacía y
con la de un solo descendiente y un solo ascendiente en los dos mínimos que los consumen;
`zero_divisor`, con un `taxpayers_sharing_minimum` a 0 en los tres `scope` que prorratean —es la
precondición que el ADR 003 §4.4 deja al llamador y el módulo acota con `Integer.max`—;
`boundary_dates`, con nacimientos en 31 de enero y en 31 de diciembre, que son las fechas en que el
cómputo de la edad cumplida cambia de un día para otro.

Los importes esperados están calculados a mano desde el art. 1 bis del Decreto Legislativo 1/2013 y
los arts. 56.3 y 57 a 61 de la Ley 35/2006, sin ejecutar el módulo: 5.550 + 1.150 + 1.400 en el
contribuyente, 2.400 / 2.700 / 4.000 / 4.500 por descendiente con 2.800 de aumento, 1.150 + 1.400 por
ascendiente mayor de 75 años y 3.000 / 9.000 con 3.000 de gastos de asistencia por discapacidad. El
prorrateo se contrasta con el caso que distingue la cadena de un solo redondeo de la de un redondeo
por parte, y el aumento por gastos de asistencia con el caso en que lo concede el propio grado del
65 % y el que no lo duplica acreditando además la ayuda de terceras personas.

## Artículo 1 bis.Uno. Mínimo del contribuyente

```catala
#[test]
declaration scope Test_W2CL02_Coder_Uno_Edad_Cero:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Coder_Uno_Edad_Cero:
  # Frontera inferior del umbral de edad: recién nacido. Art. 1 bis.Uno.a).
  definition result.taxpayer_birth_date equals |2026-06-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Uno_Edad_64:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Coder_Uno_Edad_64:
  # u-1 del umbral de 65 años: 64 años no alcanzan el aumento de 1.150 euros.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Uno_Edad_65:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Coder_Uno_Edad_65:
  # u del umbral de 65 años: «edad superior a 65 años» son 65 cumplidos o más
  # (ADR 002 y ADR 003 §1.3). 5.550 + 1.150 = 6.700.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Uno_Edad_66:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Coder_Uno_Edad_66:
  # u+1 del umbral de 65 años.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Uno_Edad_74:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Coder_Uno_Edad_74:
  # u-1 del umbral de 75 años: el aumento de 1.400 euros todavía no se aplica.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Uno_Edad_75:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Coder_Uno_Edad_75:
  # u del umbral de 75 años: el aumento «adicional» de 1.400 euros se acumula
  # sobre el de los 65 años. 5.550 + 1.150 + 1.400 = 8.100.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Uno_Edad_76:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Coder_Uno_Edad_76:
  # u+1 del umbral de 75 años.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Uno_Frontera_De_Mes_Bajo_75:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Coder_Uno_Frontera_De_Mes_Bajo_75:
  # Clase `boundary_dates`: nacido el 31 de enero, el día anterior a su 75
  # cumpleaños son todavía 74 años. La edad se computa a la fecha de devengo
  # (art. 61.3.ª) con los años cumplidos.
  definition result.taxpayer_birth_date equals |1951-01-31|
  definition result.accrual_date equals |2026-01-30|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Uno_Frontera_De_Mes_75:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Coder_Uno_Frontera_De_Mes_75:
  # Clase `boundary_dates`: el mismo nacimiento, un día después, ya son 75 años.
  definition result.taxpayer_birth_date equals |1951-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Uno_Frontera_Fin_De_Anio_Bajo_65:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Coder_Uno_Frontera_Fin_De_Anio_Bajo_65:
  # Clase `boundary_dates`: nacido el 31 de diciembre, el 30 de diciembre de 2026
  # todavía tiene 64 años y el día siguiente cumple los 65.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-30|
  assertion result.regional_taxpayer_personal_allowance = $5,550
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Uno_Frontera_Fin_De_Anio_65:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Coder_Uno_Frontera_Fin_De_Anio_65:
  # Clase `boundary_dates`: el día del aniversario ya son 65 años.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```

## Artículo 1 bis.Dos. Mínimo por descendientes

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Lista_Vacia:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin descendientes con derecho no hay mínimo
  # autonómico que sumar.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Un_Descendiente:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Un_Descendiente:
  # Clase `empty_and_singleton_list`: un único descendiente de 10 años ocupa la
  # posición primera del art. 1 bis.Dos.a).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Dos_Descendientes:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Dos_Descendientes:
  # Art. 1 bis.Dos.a), guiones primero y segundo: 2.400 + 2.700 = 5.100.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,100
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Tres_Descendientes:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Tres_Descendientes:
  # Art. 1 bis.Dos.a), guiones primero a tercero: 2.400 + 2.700 + 4.000 = 9.100.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2021-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,100
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Cuatro_Descendientes:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Cuatro_Descendientes:
  # Art. 1 bis.Dos.a), cuarto guion: 9.100 + 4.500 = 13.600.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2021-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $13,600
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Cinco_Descendientes:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Cinco_Descendientes:
  # El quinto descendiente repite el importe del cuarto: 13.600 + 4.500 = 18.100.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2021-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $18,100
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Menor_De_Tres_Justo:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Menor_De_Tres_Justo:
  # u del umbral de tres años: nacido el 31 de diciembre de 2023 cumple los tres
  # años en la fecha de devengo y deja de generar el aumento del art. 1 bis.Dos.b).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Menor_De_Tres_Un_Dia_Antes:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Menor_De_Tres_Un_Dia_Antes:
  # u-1 del umbral de tres años: un día menos y el aumento se aplica.
  # 2.400 + 2.800 = 5.200.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,200
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Menor_De_Tres_Un_Dia_Despues:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Menor_De_Tres_Un_Dia_Despues:
  # u+1 del umbral de tres años: nacido el 30 de diciembre de 2023, ya los ha
  # cumplido y no hay aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Ventana_De_Adopcion:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Ventana_De_Adopcion:
  # Art. 58.2, párrafo segundo: en la ventana de adopción o acogimiento el aumento
  # del art. 1 bis.Dos.b) se practica con independencia de la edad del menor.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,200
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Segundo_Menor_De_Tres:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Segundo_Menor_De_Tres:
  # El aumento del art. 1 bis.Dos.b) sigue al descendiente que lo genera:
  # 2.400 + (2.700 + 2.800) = 7.900.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $7,900
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Prorrateo:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Prorrateo:
  # Art. 61.1.ª: el primer descendiente se comparte con otro contribuyente y el
  # segundo no. 2.400 / 2 + 2.700 = 3.900.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $3,900
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Prorrateo_Un_Solo_Redondeo:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Prorrateo_Un_Solo_Redondeo:
  # Art. 61.1.ª y ADR 003 §3.c.1: las tres partes se dividen y se suman en
  # `decimal` y se redondean una sola vez. 800,00 + 1.833,333… + 1.333,333… =
  # 3.966,666… → 3.966,67. Redondear cada parte daría 3.966,66.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $3,966.67
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Zero_Divisor:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Zero_Divisor:
  # Clase `zero_divisor`: el número de contribuyentes con derecho es una
  # precondición (entero ≥ 1); un 0 está fuera de contrato y se acota a 1 para que
  # el prorrateo no divida por cero.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Fallecido:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Fallecido:
  # Art. 61.4.ª y ADR 004 §4: por el descendiente fallecido la cuantía es de
  # 2.400 euros, sin el aumento del art. 1 bis.Dos.b) aunque fuera menor de tres
  # años (aquí nació en 2024).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-01| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Dos_Segundo_Fallecido:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Coder_Dos_Segundo_Fallecido:
  # Art. 61.4.ª: el segundo descendiente fallecido computa por 2.400 euros y no
  # por los 2.700 del art. 1 bis.Dos.a). 2.400 + 2.400 = 4.800.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-02-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $4,800
```

## Artículo 1 bis.Tres. Mínimo por ascendientes

```catala
#[test]
declaration scope Test_W2CL02_Coder_Tres_Lista_Vacia:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Coder_Tres_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin ascendientes con derecho no hay mínimo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Tres_Un_Ascendiente:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Coder_Tres_Un_Ascendiente:
  # Clase `empty_and_singleton_list`: un ascendiente de 70 años se queda en los
  # 1.150 euros del art. 1 bis.Tres.a).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Tres_Edad_74:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Coder_Tres_Edad_74:
  # u-1 del umbral de 75 años del art. 1 bis.Tres.b): 1.150 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Tres_Edad_75:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Coder_Tres_Edad_75:
  # u del umbral de 75 años: «el supuesto previsto en el apartado 2 del artículo
  # 59» se alcanza con 75 años cumplidos (ADR 003 §1.3). 1.150 + 1.400 = 2.550.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,550
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Tres_Edad_76:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Coder_Tres_Edad_76:
  # u+1 del umbral de 75 años: el aumento no se repite.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,550
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Tres_Frontera_De_Mes_Bajo_75:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Coder_Tres_Frontera_De_Mes_Bajo_75:
  # Clase `boundary_dates`: nacido el 31 de enero, el 30 de enero de 2026 tiene 74
  # años y no ha alcanzado el supuesto del art. 59.2 LIRPF.
  definition result.accrual_date equals |2026-01-30|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Tres_Frontera_De_Mes_75:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Coder_Tres_Frontera_De_Mes_75:
  # Clase `boundary_dates`: el día del aniversario sí.
  definition result.accrual_date equals |2026-01-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,550
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Tres_Prorrateo_Un_Solo_Redondeo:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Coder_Tres_Prorrateo_Un_Solo_Redondeo:
  # Art. 61.1.ª y ADR 003 §3.c.1: dos ascendientes de 1.150 euros compartidos por
  # tres contribuyentes. 1.150 / 3 + 1.150 / 3 = 766,666… → 766,67; redondear
  # cada parte daría 766,66.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $766.67
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Tres_Zero_Divisor:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Coder_Tres_Zero_Divisor:
  # Clase `zero_divisor`: el divisor fuera de contrato se acota a 1.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_ascendants_allowance = $1,150
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Tres_Fallecido:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Coder_Tres_Fallecido:
  # Art. 61.4.ª y ADR 004 §4: por el ascendiente fallecido la cuantía es de 1.150
  # euros, sin el aumento del art. 1 bis.Tres.b) aunque hubiera cumplido los 75
  # años antes del fallecimiento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1949-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Present content |2026-03-01| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```

## Artículo 1 bis.Cuatro. Mínimo por discapacidad

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Contribuyente_Sin_Discapacidad:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Contribuyente_Sin_Discapacidad:
  # Frontera inferior del umbral del 33 % (art. 60.3 LIRPF): `None` no es persona
  # con discapacidad. Ni el mínimo ni los gastos de asistencia se conceden, aunque
  # el llamador afirme la ayuda de terceras personas.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Contribuyente_33:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Contribuyente_33:
  # u del umbral del 33 %: 3.000 euros del art. 1 bis.Cuatro.a), primer guion.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $3,000
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Contribuyente_33_Con_Asistencia:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Contribuyente_33_Con_Asistencia:
  # Art. 60.1, párrafo segundo: con un grado del 33 % los 3.000 euros de gastos de
  # asistencia exigen acreditar la ayuda de terceras personas o la movilidad
  # reducida. 3.000 + 3.000 = 6.000.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $6,000
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Contribuyente_65:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Contribuyente_65:
  # u del umbral del 65 %: 9.000 euros, más los 3.000 de gastos de asistencia que
  # el grado concede por sí solo. 12.000.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,000
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Contribuyente_65_Con_Asistencia:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Contribuyente_65_Con_Asistencia:
  # El aumento por gastos de asistencia es uno: acreditar además la ayuda de
  # terceras personas no lo duplica. Sigue en 12.000.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,000
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Descendiente_Sin_Discapacidad:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Descendiente_Sin_Discapacidad:
  # Art. 1 bis.Cuatro.b) y art. 60.3: solo genera el mínimo el descendiente que sea
  # persona con discapacidad; el que no lo es no entra en la lista.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $0
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Descendiente_33:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Descendiente_33:
  # u del 33 % por descendiente: 3.000 euros, sin gastos de asistencia.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,000
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Descendiente_33_Con_Asistencia:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Descendiente_33_Con_Asistencia:
  # 3.000 + 3.000 = 6.000 con la ayuda acreditada y un grado del 33 %.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $6,000
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Descendiente_65:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Descendiente_65:
  # u del 65 % por descendiente: 9.000 + 3.000 = 12.000.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $12,000
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Descendiente_Prorrateo:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Descendiente_Prorrateo:
  # Art. 61.1.ª por persona: 3.000 / 2 + 12.000 / 4 = 1.500 + 3.000 = 4.500.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $4,500
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Descendiente_Zero_Divisor:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Descendiente_Zero_Divisor:
  # Clase `zero_divisor`: el divisor fuera de contrato se acota a 1.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,000
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Ascendiente_33:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Ascendiente_33:
  # u del 33 % por ascendiente: 3.000 euros, sin gastos de asistencia.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_disability_allowance = $3,000
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Ascendiente_65:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Ascendiente_65:
  # u del 65 % por ascendiente: 9.000 + 3.000 = 12.000.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_disability_allowance = $12,000
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Ascendiente_Negativo:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Ascendiente_Negativo:
  # Clase `zero_divisor` por el otro extremo: un divisor negativo también está
  # fuera de contrato y se acota a 1, de modo que el prorrateo no cambia de signo.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: -4 }]
  assertion result.regional_ascendants_disability_allowance = $3,000
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cuatro_Total:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Coder_Cuatro_Total:
  # Art. 60, párrafo primero: el mínimo por discapacidad es la suma del del
  # contribuyente y de los de ascendientes y descendientes. 12.000 + 3.000 + 3.000
  # = 18.000.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $18,000
```

## Artículo 56.3 LIRPF. Mínimo personal y familiar autonómico

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cinco_Suma_De_Los_Cuatro_Minimos:
  output result scope CastileAndLeon_minimum.CastileAndLeonPersonalAndFamilyAllowance
scope Test_W2CL02_Coder_Cinco_Suma_De_Los_Cuatro_Minimos:
  # Art. 56.3 LIRPF: 6.700 + 9.100 + 2.550 + 12.000 = 30.350.
  definition result.regional_taxpayer_personal_allowance equals $6,700
  definition result.regional_descendants_allowance equals $9,100
  definition result.regional_ascendants_allowance equals $2,550
  definition result.regional_disability_allowance equals $12,000
  assertion result.regional_personal_and_family_allowance = $30,350
```

```catala
#[test]
declaration scope Test_W2CL02_Coder_Cinco_Todos_Cero:
  output result scope CastileAndLeon_minimum.CastileAndLeonPersonalAndFamilyAllowance
scope Test_W2CL02_Coder_Cinco_Todos_Cero:
  # El suelo del mínimo personal y familiar: sin ningún mínimo, la suma es $0
  # (ADR 003 §4.1).
  definition result.regional_taxpayer_personal_allowance equals $0
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0
```
