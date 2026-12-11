> Using Andalucia_minimum
> Using Fiscal_types
> Using Minimo_personal

# Tests de frontera — W2-AN-02. Mínimo personal y familiar autonómico de Andalucía (art. 23 bis)

Los umbrales del ticket se prueban en sus cuatro puntos. Los de edad —65 y 75 años (art. 23
bis.Uno.b) y 23 bis.Tres.b)) y el de 3 años (art. 23 bis.Dos.b)— son comparaciones del texto
(«superior a», «mayor de», «menor de») que el ADR 003 §1.3 resuelve con los años cumplidos, así que
se prueban en `u-1`, `u` y `u+1`; el `0` aparece en los importes y en la lista vacía. Los de
porcentaje —33 % y 65 % (art. 23 bis.Cuatro)— no son importes con céntimos: se prueban con los tres
constructores de `Fiscal_types.DisabilityLevel` (`None`, `Between33And65` y `AtLeast65`), que es como
la ley identifica a la persona con discapacidad (art. 60.3 LIRPF).

Las tres clases de entrada del ticket se cubren así: `empty_and_singleton_list`, con la lista vacía y
con la de un solo descendiente y un solo ascendiente en los dos mínimos que los consumen;
`zero_divisor`, con un `taxpayers_sharing_minimum` a 0 en los tres `scope` que prorratean —es la
precondición que el ADR 003 §4.4 deja al llamador y el módulo acota con `Integer.max`—;
`boundary_dates`, con nacimientos en 31 de enero y en 31 de diciembre, que son las fechas en que el
cómputo de la edad cumplida cambia de un día para otro.

Los importes esperados están calculados a mano desde el art. 23 bis de la Ley 5/2021 y los arts. 56.3
y 57 a 61 de la Ley 35/2006, sin ejecutar el módulo. El prorrateo se contrasta además con el caso que
distingue la cadena de un solo redondeo de la de un redondeo por parte, y el aumento por gastos de
asistencia con el caso en que lo concede el propio grado del 65 % y el que no lo duplica acreditando
además la ayuda de terceras personas.

```catala
#[test]
declaration scope Test_W2AN02_Coder_Uno_Edad_Cero:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Coder_Uno_Edad_Cero:
  # Frontera inferior del umbral de edad: recién nacido. Art. 23 bis.Uno.a).
  definition result.taxpayer_birth_date equals |2026-06-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,790
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Uno_Edad_64:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Coder_Uno_Edad_64:
  # u-1 del umbral de 65 años: 64 años no alcanzan el aumento de 1.200 euros.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,790
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Uno_Edad_65:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Coder_Uno_Edad_65:
  # u del umbral de 65 años: «edad superior a 65 años» son 65 cumplidos o más
  # (ADR 002 y ADR 003 §1.3). 5.790 + 1.200 = 6.990.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,990
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Uno_Edad_66:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Coder_Uno_Edad_66:
  # u+1 del umbral de 65 años.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,990
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Uno_Edad_74:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Coder_Uno_Edad_74:
  # u-1 del umbral de 75 años: el aumento de 1.460 euros todavía no se aplica.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,990
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Uno_Edad_75:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Coder_Uno_Edad_75:
  # u del umbral de 75 años: el aumento «adicional» de 1.460 euros se acumula
  # sobre el de los 65 años. 5.790 + 1.200 + 1.460 = 8.450.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,450
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Uno_Edad_76:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Coder_Uno_Edad_76:
  # u+1 del umbral de 75 años.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,450
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Uno_Frontera_De_Mes_Bajo_75:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Coder_Uno_Frontera_De_Mes_Bajo_75:
  # Clase `boundary_dates`: nacido el 31 de enero, el día anterior a su 75
  # cumpleaños son todavía 74 años. La edad se computa a la fecha de devengo
  # (art. 61.3.ª) con los años cumplidos.
  definition result.taxpayer_birth_date equals |1951-01-31|
  definition result.accrual_date equals |2026-01-30|
  assertion result.regional_taxpayer_personal_allowance = $6,990
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Uno_Frontera_De_Mes_75:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Coder_Uno_Frontera_De_Mes_75:
  # Clase `boundary_dates`: el mismo nacimiento, un día después, ya son 75 años.
  definition result.taxpayer_birth_date equals |1951-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.regional_taxpayer_personal_allowance = $8,450
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Lista_Vacia:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin descendientes con derecho no hay mínimo
  # autonómico que sumar.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Un_Descendiente:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Un_Descendiente:
  # Clase `empty_and_singleton_list`: un único descendiente de 10 años ocupa la
  # posición primera del art. 23 bis.Dos.a).1.º.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,510
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Dos_Descendientes:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Dos_Descendientes:
  # Arts. 23 bis.Dos.a).1.º y 2.º: 2.510 + 2.820 = 5.330.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,330
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Tres_Descendientes:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Tres_Descendientes:
  # Arts. 23 bis.Dos.a).1.º a 3.º: 2.510 + 2.820 + 4.170 = 9.500.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,500
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Cuatro_Descendientes:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Cuatro_Descendientes:
  # Arts. 23 bis.Dos.a).1.º a 4.º: 2.510 + 2.820 + 4.170 + 4.700 = 14.200.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,200
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Cinco_Descendientes:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Cinco_Descendientes:
  # Art. 23 bis.Dos.a).4.º: el quinto y siguientes computan por 4.700 euros.
  # 14.200 + 4.700 = 18.900.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2010-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $18,900
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Menor_De_Tres_Dos_Anios:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Menor_De_Tres_Dos_Anios:
  # u-1 del umbral de tres años: con 2 años se aplica el aumento del
  # art. 23 bis.Dos.b). 2.510 + 2.920 = 5.430.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,430
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Menor_De_Tres_Tres_Anios:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Menor_De_Tres_Tres_Anios:
  # u del umbral de tres años: «menor de tres años» excluye los tres cumplidos
  # (ADR 003 §1.1), así que no hay aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2023-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,510
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Menor_De_Tres_Cuatro_Anios:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Menor_De_Tres_Cuatro_Anios:
  # u+1 del umbral de tres años.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2022-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,510
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Menor_De_Tres_Frontera_Fin_De_Anio:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Menor_De_Tres_Frontera_Fin_De_Anio:
  # Clase `boundary_dates`: nacido el 31 de diciembre de 2023 cumple los tres años
  # justo en la fecha de devengo y deja de generar el aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,510
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Menor_De_Tres_Un_Dia_Despues:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Menor_De_Tres_Un_Dia_Despues:
  # Clase `boundary_dates`: un día después del caso anterior todavía no los ha
  # cumplido y el aumento se aplica.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,430
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Ventana_De_Adopcion:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Ventana_De_Adopcion:
  # Art. 58.2, párrafo segundo: en la ventana de adopción o acogimiento el aumento
  # del art. 23 bis.Dos.b) se practica con independencia de la edad del menor.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,430
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Segundo_Menor_De_Tres:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Segundo_Menor_De_Tres:
  # El aumento del art. 23 bis.Dos.b) sigue al descendiente que lo genera:
  # 2.510 + (2.820 + 2.920) = 8.250.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $8,250
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Prorrateo_Dos_Cotitulares:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Prorrateo_Dos_Cotitulares:
  # Art. 61.1.ª: 5.330 / 2 = 2.665 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $2,665
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Prorrateo_Redondeo_Unico:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Prorrateo_Redondeo_Unico:
  # Art. 61.1.ª y ADR 003 §3.c.1: 14.200 / 3 = 4.733,333… euros se redondea una
  # sola vez al final. Redondear cada parte daría 4.733,34 (836,67 + 940,00 +
  # 1.390,00 + 1.566,67).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $4,733.33
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Divisor_Cero_Acotado:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Divisor_Cero_Acotado:
  # Clase `zero_divisor`: el número de contribuyentes con derecho es una
  # precondición (entero ≥ 1); un 0 está fuera de contrato y se acota a 1 para que
  # el prorrateo no divida por cero.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_descendants_allowance = $2,510
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Fallecido:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Fallecido:
  # Art. 61.4.ª y ADR 004 §4: por el descendiente fallecido la cuantía es la de
  # 2.400 euros anuales, que sustituye a la del art. 23 bis.Dos.a).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Fallecido_Menor_De_Tres:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Fallecido_Menor_De_Tres:
  # Art. 61.4.ª (nota 4 de Minimo_personal): «la cuantía» del fallecido sustituye
  # también al aumento del art. 23 bis.Dos.b), así que no se suman 2.920 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2025-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Present content |2026-02-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Fallecido_Y_Vivo:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Fallecido_Y_Vivo:
  # Art. 61.4.ª por el primero y art. 23 bis.Dos.a).2.º por el segundo:
  # 2.400 + 2.820 = 5.220.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,220
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Dos_Fallecido_Prorrateado:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Coder_Dos_Fallecido_Prorrateado:
  # Art. 61.1.ª y 61.4.ª: los 2.400 euros del fallecido se prorratean entre los dos
  # contribuyentes con derecho.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $1,200
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Tres_Lista_Vacia:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Coder_Tres_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin ascendientes con derecho no hay mínimo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Tres_Un_Ascendiente:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Coder_Tres_Un_Ascendiente:
  # Clase `empty_and_singleton_list`: un ascendiente de 70 años, art. 23 bis.Tres.a).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,200
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Tres_Mayor_De_75_74:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Coder_Tres_Mayor_De_75_74:
  # u-1 del umbral de 75 años del art. 23 bis.Tres.b): sin aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,200
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Tres_Mayor_De_75_75:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Coder_Tres_Mayor_De_75_75:
  # u del umbral de 75 años: «mayor de 75 años» son 75 cumplidos o más
  # (ADR 002 y ADR 003 §1.3). 1.200 + 1.460 = 2.660.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,660
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Tres_Mayor_De_75_76:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Coder_Tres_Mayor_De_75_76:
  # u+1 del umbral de 75 años.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,660
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Tres_Frontera_De_Mes_Bajo_75:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Coder_Tres_Frontera_De_Mes_Bajo_75:
  # Clase `boundary_dates`: nacido el 31 de enero, el día anterior a su 75
  # cumpleaños son todavía 74 años.
  definition result.accrual_date equals |2026-01-30|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,200
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Tres_Frontera_De_Mes_75:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Coder_Tres_Frontera_De_Mes_75:
  # Clase `boundary_dates`: el mismo nacimiento, un día después, ya son 75 años.
  definition result.accrual_date equals |2026-01-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,660
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Tres_Dos_Ascendientes:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Coder_Tres_Dos_Ascendientes:
  # Art. 23 bis.Tres: 1.200 por el primero y (1.200 + 1.460) por el segundo,
  # mayor de 75 años: 3.860 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $3,860
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Tres_Prorrateo_Dos_Cotitulares:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Coder_Tres_Prorrateo_Dos_Cotitulares:
  # Art. 61.1.ª: 2.660 / 2 = 1.330 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $1,330
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Tres_Prorrateo_Redondeo_Unico:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Coder_Tres_Prorrateo_Redondeo_Unico:
  # Art. 61.1.ª y ADR 003 §3.c.1: 3.860 / 3 = 1.286,666… euros se redondea una
  # sola vez al final; redondear cada parte daría 1.286,67 (400,00 + 886,67).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $1,286.67
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Tres_Divisor_Cero_Acotado:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Coder_Tres_Divisor_Cero_Acotado:
  # Clase `zero_divisor`: el divisor fuera de contrato se acota a 1.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_ascendants_allowance = $2,660
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Tres_Fallecido:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Coder_Tres_Fallecido:
  # Art. 61.4.ª y ADR 004 §4: por el ascendiente fallecido, 1.150 euros anuales,
  # que sustituyen también al aumento del art. 23 bis.Tres.b).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Present content |2026-07-01| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Tres_Fallecido_Prorrateado:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Coder_Tres_Fallecido_Prorrateado:
  # Art. 61.1.ª y 61.4.ª: 1.150 / 2 = 575 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Present content |2026-07-01| -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $575
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Grado_Cero:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Grado_Cero:
  # Frontera inferior del umbral del 33 %: sin grado acreditado no hay persona con
  # discapacidad (art. 60.3 LIRPF) ni mínimo por discapacidad.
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
declaration scope Test_W2AN02_Coder_Cuatro_Grado_33:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Grado_33:
  # u del umbral del 33 %: 3.130 euros del art. 23 bis.Cuatro.a).1.º sin aumento por
  # gastos de asistencia.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $3,130
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Grado_33_Con_Asistencia:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Grado_33_Con_Asistencia:
  # Art. 23 bis.Cuatro.a).2.º: 3.130 + 3.130 = 6.260 euros con el aumento por gastos
  # de asistencia del art. 60.1, párrafo segundo, LIRPF.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $6,260
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Grado_65:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Grado_65:
  # u del umbral del 65 %: 9.390 euros del art. 23 bis.Cuatro.a).1.º más los 3.130 del
  # apartado a).2.º, que el art. 60.1, párrafo segundo, concede por el propio grado
  # del 65 % sin exigir además la ayuda de terceras personas.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,520
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Grado_65_Con_Asistencia:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Grado_65_Con_Asistencia:
  # El grado del 65 % ya concede el aumento por asistencia: acreditarlo además no
  # lo duplica. 9.390 + 3.130 = 12.520 euros.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,520
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Sin_Grado_Con_Asistencia:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Sin_Grado_Con_Asistencia:
  # El aumento por gastos de asistencia presupone el mínimo por discapacidad: sin
  # grado acreditado no hay persona con discapacidad a la que concederlo
  # (art. 60.3 LIRPF).
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Descendiente_33:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Descendiente_33:
  # Art. 23 bis.Cuatro.b).1.º: 3.130 euros por el descendiente con grado del 33 %.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,130
  assertion result.regional_ascendants_disability_allowance = $0
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Descendiente_65:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Descendiente_65:
  # Art. 23 bis.Cuatro.b).2.º y 3.º: 9.390 euros por el descendiente con grado del
  # 65 % más los 3.130 del aumento, que el art. 60.2, párrafo segundo, concede por
  # el propio grado.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $12,520
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Descendiente_65_Con_Asistencia:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Descendiente_65_Con_Asistencia:
  # Art. 23 bis.Cuatro.b).3.º: la ayuda de terceras personas no añade un segundo
  # aumento a los 3.130 euros que ya concede el grado del 65 %.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $12,520
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Dos_Descendientes:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Dos_Descendientes:
  # Art. 23 bis.Cuatro.b).1.º a 3.º: 3.130 + (9.390 + 3.130) = 15.650 euros.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $15,650
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Descendiente_Sin_Grado_Ignorado:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Descendiente_Sin_Grado_Ignorado:
  # Art. 23 bis.Cuatro.b): solo genera el mínimo el descendiente que sea persona con
  # discapacidad (arts. 60.2 y 60.3 LIRPF).
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,130
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Ascendiente_33:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Ascendiente_33:
  # Art. 23 bis.Cuatro.b).1.º: 3.130 euros por el ascendiente con grado del 33 %.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_disability_allowance = $3,130
  assertion result.regional_descendants_disability_allowance = $0
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Prorrateo:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Prorrateo:
  # Art. 61.1.ª: 3.130 / 2 = 1.565 por el descendiente y (9.390 + 3.130) / 2 =
  # 6.260 por el ascendiente con el grado del 65 %.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_disability_allowance = $1,565
  assertion result.regional_ascendants_disability_allowance = $6,260
  assertion result.regional_disability_allowance = $7,825
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Divisor_Cero_Acotado:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Divisor_Cero_Acotado:
  # Clase `zero_divisor`: el divisor fuera de contrato se acota a 1.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,130
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Cuatro_Suma_De_Los_Tres_Minimos:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Coder_Cuatro_Suma_De_Los_Tres_Minimos:
  # El mínimo del art. 60 LIRPF es la suma del del contribuyente y de los de sus
  # ascendientes y descendientes: (9.390 + 3.130) + 3.130 + (9.390 + 3.130) = 28.170.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_contributor_disability_allowance = $12,520
  assertion result.regional_descendants_disability_allowance = $3,130
  assertion result.regional_ascendants_disability_allowance = $12,520
  assertion result.regional_disability_allowance = $28,170
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Suma_Todo_Cero:
  output result scope Andalucia_minimum.AndaluciaPersonalAndFamilyAllowance
scope Test_W2AN02_Coder_Suma_Todo_Cero:
  # Art. 56.3 LIRPF con los cuatro mínimos a cero.
  definition result.regional_taxpayer_personal_allowance equals $0
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Suma_Caso_General:
  output result scope Andalucia_minimum.AndaluciaPersonalAndFamilyAllowance
scope Test_W2AN02_Coder_Suma_Caso_General:
  # Art. 56.3 LIRPF: 5.790 + 2.510 + 1.200 + 3.130 = 12.630 euros.
  definition result.regional_taxpayer_personal_allowance equals $5,790
  definition result.regional_descendants_allowance equals $2,510
  definition result.regional_ascendants_allowance equals $1,200
  definition result.regional_disability_allowance equals $3,130
  assertion result.regional_personal_and_family_allowance = $12,630
```

```catala
#[test]
declaration scope Test_W2AN02_Coder_Suma_Caso_Completo:
  output result scope Andalucia_minimum.AndaluciaPersonalAndFamilyAllowance
scope Test_W2AN02_Coder_Suma_Caso_Completo:
  # Art. 56.3 LIRPF: la suma de los cuatro importes del art. 23 bis, cada uno ya
  # redondeado por su `scope`: 8.450 + 18.900 + 3.860 + 28.170 = 59.380 euros.
  definition result.regional_taxpayer_personal_allowance equals $8,450
  definition result.regional_descendants_allowance equals $18,900
  definition result.regional_ascendants_allowance equals $3,860
  definition result.regional_disability_allowance equals $28,170
  assertion result.regional_personal_and_family_allowance = $59,380
```
