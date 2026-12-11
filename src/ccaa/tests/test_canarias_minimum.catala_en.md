> Using Canarias_minimum
> Using Fiscal_types
> Using Minimo_personal

# Tests de frontera — W2-CA-02. Mínimo personal y familiar autonómico de Canarias (art. 18 quater)

Los umbrales del ticket se prueban en sus tres puntos. Los de edad —65 y 75 años (art. 18
quater.Uno.b) y Tres.b)) y el de tres años (art. 18 quater.Dos, párrafo último)— son comparaciones del
texto («superior a», «mayor de», «menor de») que el ADR 003 §1.3 resuelve con los años cumplidos, así
que se prueban en `u-1`, `u` y `u+1`, más las dos fechas de frontera de mes en que el cómputo cambia
de un día para otro. Los de porcentaje —33 % y 65 % (art. 18 quater.Cuatro)— no son importes con
céntimos: se prueban con los tres constructores de `Fiscal_types.DisabilityLevel` (`None`,
`Between33And65` y `AtLeast65`), que es como la ley identifica a la persona con discapacidad (art.
60.3 LIRPF), y con el grado del 65 % con y sin la ayuda de terceras personas, porque el párrafo
segundo de los arts. 60.1 y 60.2 concede el aumento por el propio grado.

Las tres clases de entrada del ticket se cubren así: `empty_and_singleton_list`, con la lista vacía y
con la de un solo descendiente y un solo ascendiente en los dos mínimos que los consumen y en el de
discapacidad; `zero_divisor`, con un `taxpayers_sharing_minimum` a 0 en los tres `scope` que
prorratean —es la precondición que el ADR 003 §4.4 deja al llamador y el módulo acota con
`Integer.max`—; `boundary_dates`, con nacimientos en 31 de enero y en 31 de diciembre, que son las
fechas en que la edad cumplida cambia de un día para otro.

Los importes esperados están calculados a mano desde el art. 18 quater del Decreto Legislativo 1/2009
de Canarias y los arts. 56.3 y 57 a 61 de la Ley 35/2006, sin ejecutar el módulo. El prorrateo se
contrasta además con el caso que distingue la cadena de un solo redondeo de la de un redondeo por
parte, y el aumento por gastos de asistencia con el caso en que lo concede el propio grado del 65 % y
el que no lo duplica acreditando además la ayuda de terceras personas.

## Artículo 18 quater.Uno. Mínimo del contribuyente

```catala
#[test]
declaration scope Test_W2CA02_Coder_Uno_Edad_Cero:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Coder_Uno_Edad_Cero:
  # Frontera inferior del umbral de edad: recién nacido. Art. 18 quater.Uno.a).
  definition result.taxpayer_birth_date equals |2026-06-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,606
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Uno_Edad_64:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Coder_Uno_Edad_64:
  # u-1 del umbral de 65 años: 64 años no alcanzan el aumento de 1.162 euros.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,606
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Uno_Edad_65:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Coder_Uno_Edad_65:
  # u del umbral de 65 años: «edad superior a 65 años» son 65 cumplidos o más
  # (ADR 002 y ADR 003 §1.3). 5.606 + 1.162 = 6.768.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,768
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Uno_Edad_66:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Coder_Uno_Edad_66:
  # u+1 del umbral de 65 años.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,768
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Uno_Edad_74:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Coder_Uno_Edad_74:
  # u-1 del umbral de 75 años: el aumento de 1.414 euros todavía no se aplica.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,768
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Uno_Edad_75:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Coder_Uno_Edad_75:
  # u del umbral de 75 años: el aumento «adicional» de 1.414 euros se acumula sobre el
  # de los 65 años. 5.606 + 1.162 + 1.414 = 8.182.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,182
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Uno_Edad_76:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Coder_Uno_Edad_76:
  # u+1 del umbral de 75 años.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,182
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Uno_Frontera_Bajo_65:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Coder_Uno_Frontera_Bajo_65:
  # Clase `boundary_dates`: nacido el 31 de enero, el día anterior a su 65 cumpleaños
  # son todavía 64 años. La edad se computa a la fecha de devengo (art. 61.3.ª) con los
  # años cumplidos.
  definition result.taxpayer_birth_date equals |1961-01-31|
  definition result.accrual_date equals |2026-01-30|
  assertion result.regional_taxpayer_personal_allowance = $5,606
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Uno_Frontera_65:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Coder_Uno_Frontera_65:
  # Clase `boundary_dates`: el mismo nacimiento, un día después, ya son 65 años.
  definition result.taxpayer_birth_date equals |1961-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.regional_taxpayer_personal_allowance = $6,768
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Uno_Frontera_Bajo_75:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Coder_Uno_Frontera_Bajo_75:
  # Clase `boundary_dates`: el día anterior a su 75 cumpleaños son todavía 74 años.
  definition result.taxpayer_birth_date equals |1951-01-31|
  definition result.accrual_date equals |2026-01-30|
  assertion result.regional_taxpayer_personal_allowance = $6,768
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Uno_Frontera_75:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Coder_Uno_Frontera_75:
  # Clase `boundary_dates`: el mismo nacimiento, un día después, ya son 75 años.
  definition result.taxpayer_birth_date equals |1951-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.regional_taxpayer_personal_allowance = $8,182
```

## Artículo 18 quater.Dos. Mínimo por descendientes

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Lista_Vacia:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin descendientes con derecho no hay mínimo
  # autonómico que sumar.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Un_Descendiente:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Un_Descendiente:
  # Clase `empty_and_singleton_list`: un único descendiente de 10 años ocupa la posición
  # primera del art. 18 quater.Dos.a): 2.424 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,424
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Dos_Descendientes:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Dos_Descendientes:
  # Art. 18 quater.Dos.a) y b): 2.424 + 2.727 = 5.151.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,151
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Tres_Descendientes:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Tres_Descendientes:
  # Art. 18 quater.Dos.a) a c): 2.424 + 2.727 + 4.040 = 9.191.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,191
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Cuatro_Descendientes:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Cuatro_Descendientes:
  # Art. 18 quater.Dos.a) a d): 2.424 + 2.727 + 4.040 + 4.545 = 13.736.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $13,736
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Cinco_Descendientes:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Cinco_Descendientes:
  # «Cuarto y siguientes»: los dos últimos computan por 4.545.
  # 2.424 + 2.727 + 4.040 + 4.545 + 4.545 = 18.281.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2010-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $18,281
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Menor_De_Tres_Dos_Anios:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Menor_De_Tres_Dos_Anios:
  # u-1 del umbral de tres años: 2 años. Aumento de 2.828 euros del art. 18
  # quater.Dos, párrafo último. 2.424 + 2.828 = 5.252.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,252
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Menor_De_Tres_Tres_Anios:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Menor_De_Tres_Tres_Anios:
  # u del umbral de tres años: «menor de 3 años» excluye los 3 años cumplidos.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2023-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,424
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Menor_De_Tres_Cuatro_Anios:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Menor_De_Tres_Cuatro_Anios:
  # u+1 del umbral de tres años.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2022-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,424
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Frontera_Fin_De_Anio:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Frontera_Fin_De_Anio:
  # Clase `boundary_dates`: nacido el 1 de enero de 2024, a 31 de diciembre de 2026 tiene
  # dos años cumplidos y el aumento del párrafo último se aplica.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,252
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Un_Dia_Despues:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Un_Dia_Despues:
  # Clase `boundary_dates`: nacido el 31 de diciembre de 2023, el mismo devengo le da
  # exactamente tres años cumplidos y el aumento ya no se aplica.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,424
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Ventana_De_Adopcion:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Ventana_De_Adopcion:
  # Art. 18 quater.Dos sustituye cuantías, no supuestos: el aumento del párrafo último
  # se aplica también en la ventana de adopción o acogimiento del art. 58.2, párrafo
  # segundo, LIRPF con independencia de la edad del menor (ADR 004 §5).
  # 2.424 + 2.828 = 5.252.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,252
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Segundo_Menor_De_Tres:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Segundo_Menor_De_Tres:
  # El ordinal es el de la posición, no el del aumento: 2.424 + (2.727 + 2.828) = 7.979.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $7,979
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Prorrateo_Dos_Cotitulares:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Prorrateo_Dos_Cotitulares:
  # Art. 61.1.ª: 2.424 / 2 = 1.212 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $1,212
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Prorrateo_Redondeo_Unico:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Prorrateo_Redondeo_Unico:
  # Art. 61.1.ª y ADR 003 §3.c.1: cuatro descendientes con ocho contribuyentes con
  # derecho a cada uno. Las partes exactas son 303 + 340,875 + 505 + 568,125 = 1.717,00 y
  # el total es 1.717,00; redondear cada parte por separado daría 1.717,01.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 8 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 8 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 8 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 8 }]
  assertion result.regional_descendants_allowance = $1,717.00
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Divisor_Cero_Acotado:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Divisor_Cero_Acotado:
  # Clase `zero_divisor`: el divisor fuera de contrato se acota a 1 (ADR 003 §4.4).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_descendants_allowance = $2,424
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Fallecido:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Fallecido:
  # Art. 61.4.ª y ADR 004 §4: el descendiente fallecido computa por 2.400 euros, no por
  # los 2.424 del art. 18 quater.Dos.a).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Fallecido_Menor_De_Tres:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Fallecido_Menor_De_Tres:
  # Art. 61.4.ª (nota 4 de Minimo_personal): «la cuantía» del fallecido sustituye también
  # al aumento de 2.828 euros, así que no se suman.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2025-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Present content |2026-02-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Fallecido_Y_Vivo:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Fallecido_Y_Vivo:
  # Art. 61.4.ª por el primero y art. 18 quater.Dos.b) por el segundo:
  # 2.400 + 2.727 = 5.127.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,127
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Dos_Fallecido_Prorrateado:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Coder_Dos_Fallecido_Prorrateado:
  # Art. 61.1.ª y 61.4.ª: los 2.400 euros del fallecido se prorratean entre los dos
  # contribuyentes con derecho.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $1,200
```

## Artículo 18 quater.Tres. Mínimo por ascendientes

```catala
#[test]
declaration scope Test_W2CA02_Coder_Tres_Lista_Vacia:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Coder_Tres_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin ascendientes con derecho no hay mínimo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Tres_Un_Ascendiente:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Coder_Tres_Un_Ascendiente:
  # Clase `empty_and_singleton_list`: un ascendiente de 68 años.
  # Art. 18 quater.Tres.a): 1.162 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,162
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Tres_Mayor_De_75_74:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Coder_Tres_Mayor_De_75_74:
  # u-1 del umbral de 75 años del art. 18 quater.Tres.b): 1.162 euros sin aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,162
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Tres_Mayor_De_75_75:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Coder_Tres_Mayor_De_75_75:
  # u del umbral: «mayor de 75 años» son 75 cumplidos o más (ADR 003 §1.3).
  # 1.162 + 1.414 = 2.576.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,576
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Tres_Mayor_De_75_76:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Coder_Tres_Mayor_De_75_76:
  # u+1 del umbral de 75 años.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,576
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Tres_Frontera_Bajo_75:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Coder_Tres_Frontera_Bajo_75:
  # Clase `boundary_dates`: el día anterior a su 75 cumpleaños son 74 años.
  definition result.accrual_date equals |2026-01-30|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2026-01-30| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,162
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Tres_Frontera_75:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Coder_Tres_Frontera_75:
  # Clase `boundary_dates`: el mismo nacimiento, un día después, ya son 75 años.
  definition result.accrual_date equals |2026-01-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2025-01-01| -- end: |2026-01-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,576
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Tres_Dos_Ascendientes:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Coder_Tres_Dos_Ascendientes:
  # Art. 18 quater.Tres.a) y b): 1.162 + (1.162 + 1.414) = 3.738.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $3,738
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Tres_Prorrateo_Dos_Cotitulares:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Coder_Tres_Prorrateo_Dos_Cotitulares:
  # Art. 61.1.ª: (1.162 + 1.414) / 2 = 1.288 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $1,288
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Tres_Prorrateo_Redondeo_Unico:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Coder_Tres_Prorrateo_Redondeo_Unico:
  # Art. 61.1.ª y ADR 003 §3.c.1: 1.162 / 16 = 72,625 y 2.576 / 16 = 161,00; la suma
  # exacta es 233,625 y la conversión única da 233,63, no 72,63 + 161,00 redondeados por
  # separado.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 16 };
              Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 16 }]
  assertion result.regional_ascendants_allowance = $233.63
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Tres_Divisor_Cero_Acotado:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Coder_Tres_Divisor_Cero_Acotado:
  # Clase `zero_divisor`: el divisor fuera de contrato se acota a 1.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_ascendants_allowance = $1,162
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Tres_Fallecido:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Coder_Tres_Fallecido:
  # Art. 61.4.ª y ADR 004 §4: 1.150 euros por el ascendiente fallecido, que sustituyen
  # también al aumento por mayor de 75 años.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Tres_Fallecido_Prorrateado:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Coder_Tres_Fallecido_Prorrateado:
  # Art. 61.1.ª y 61.4.ª: 1.150 / 2 = 575 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $575
```

## Artículo 18 quater.Cuatro. Mínimo por discapacidad

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Grado_Cero:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Grado_Cero:
  # Frontera inferior del umbral del 33 %: sin grado acreditado no hay persona con
  # discapacidad (art. 60.3 LIRPF) ni mínimo por discapacidad. Es el $0 del umbral.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $0
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Grado_Cero_Con_Asistencia:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Grado_Cero_Con_Asistencia:
  # El aumento por gastos de asistencia presupone el mínimo por discapacidad: sin grado
  # acreditado no hay persona con discapacidad a la que concederlo (art. 60.3 LIRPF), ni
  # siquiera con el importe mínimo de $0.01 en juego.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $0
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Grado_33:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Grado_33:
  # u del umbral del 33 %: 3.030 euros del art. 18 quater.Cuatro.a) sin aumento por
  # gastos de asistencia.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $3,030
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Grado_33_Con_Asistencia:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Grado_33_Con_Asistencia:
  # Art. 18 quater.Cuatro.b): 3.030 + 3.030 = 6.060 euros cuando, con un grado del 33 %,
  # acredita necesitar ayuda de terceras personas o movilidad reducida.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $6,060
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Grado_65:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Grado_65:
  # u del umbral del 65 %: 9.090 euros del art. 18 quater.Cuatro.a) más los 3.030 del
  # apartado b), que el art. 60.1, párrafo segundo, concede por el propio grado del 65 %
  # sin exigir además la ayuda de terceras personas. 9.090 + 3.030 = 12.120.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $12,120
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Grado_65_Con_Asistencia:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Grado_65_Con_Asistencia:
  # El grado del 65 % ya concede el aumento por asistencia: acreditarlo además no lo
  # duplica. 9.090 + 3.030 = 12.120 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $12,120
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Descendiente_33:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Descendiente_33:
  # Art. 18 quater.Cuatro.c): 3.030 euros por el descendiente con grado del 33 %.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $3,030
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Descendiente_65:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Descendiente_65:
  # Art. 18 quater.Cuatro.c) y d): 9.090 euros por el descendiente con grado del 65 % más
  # los 3.030 del aumento, que el art. 60.2, párrafo segundo, concede por el propio grado.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $12,120
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Descendiente_65_Con_Asistencia:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Descendiente_65_Con_Asistencia:
  # Art. 18 quater.Cuatro.d): la ayuda de terceras personas no añade un segundo aumento a
  # los 3.030 euros que ya concede el grado del 65 %.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $12,120
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Dos_Descendientes:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Dos_Descendientes:
  # Art. 18 quater.Cuatro.c) y d): 3.030 + (9.090 + 3.030) = 15.150 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $15,150
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Descendiente_Sin_Grado_Ignorado:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Descendiente_Sin_Grado_Ignorado:
  # Art. 18 quater.Cuatro.c): solo genera el mínimo el descendiente que sea persona con
  # discapacidad (arts. 60.2 y 60.3 LIRPF).
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $3,030
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Ascendiente_33:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Ascendiente_33:
  # Art. 18 quater.Cuatro.c): 3.030 euros por el ascendiente con grado del 33 %.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $3,030
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Prorrateo:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Prorrateo:
  # Art. 61.1.ª: 3.030 / 2 = 1.515 por el descendiente y (9.090 + 3.030) / 2 = 6.060 por
  # el ascendiente con el grado del 65 %; el total es 7.575.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_disability_allowance = $7,575
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Divisor_Cero_Acotado:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Divisor_Cero_Acotado:
  # Clase `zero_divisor`: el divisor fuera de contrato se acota a 1.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $3,030
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Cuatro_Suma_De_Los_Tres_Minimos:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Coder_Cuatro_Suma_De_Los_Tres_Minimos:
  # El mínimo del art. 60 LIRPF es la suma del del contribuyente y de los de sus
  # ascendientes y descendientes: (9.090 + 3.030) + 3.030 + (9.090 + 3.030) = 27.270.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $27,270
```

## Artículo 56.3 LIRPF. Suma del mínimo personal y familiar autonómico

```catala
#[test]
declaration scope Test_W2CA02_Coder_Suma_Todo_Cero:
  output result scope Canarias_minimum.CanariasPersonalAndFamilyAllowance
scope Test_W2CA02_Coder_Suma_Todo_Cero:
  # Art. 56.3 LIRPF con los cuatro mínimos a cero.
  definition result.regional_taxpayer_personal_allowance equals $0
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Suma_Todo_Cero_Con_Centimo:
  output result scope Canarias_minimum.CanariasPersonalAndFamilyAllowance
scope Test_W2CA02_Coder_Suma_Todo_Cero_Con_Centimo:
  # El $0.01 que hace visibles los céntimos de la suma: el mínimo autonómico no se
  # redondea de nuevo, es la suma exacta de los cuatro importes legales.
  definition result.regional_taxpayer_personal_allowance equals $0.01
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0.01
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Suma_Caso_General:
  output result scope Canarias_minimum.CanariasPersonalAndFamilyAllowance
scope Test_W2CA02_Coder_Suma_Caso_General:
  # Art. 56.3 LIRPF: 5.606 + 2.424 + 1.162 + 3.030 = 12.222 euros.
  definition result.regional_taxpayer_personal_allowance equals $5,606
  definition result.regional_descendants_allowance equals $2,424
  definition result.regional_ascendants_allowance equals $1,162
  definition result.regional_disability_allowance equals $3,030
  assertion result.regional_personal_and_family_allowance = $12,222
```

```catala
#[test]
declaration scope Test_W2CA02_Coder_Suma_Caso_Completo:
  output result scope Canarias_minimum.CanariasPersonalAndFamilyAllowance
scope Test_W2CA02_Coder_Suma_Caso_Completo:
  # Art. 56.3 LIRPF: la suma de los cuatro importes del art. 18 quater, cada uno ya
  # redondeado por su `scope`: 8.182 + 18.281 + 3.738 + 27.270 = 57.471 euros.
  definition result.regional_taxpayer_personal_allowance equals $8,182
  definition result.regional_descendants_allowance equals $18,281
  definition result.regional_ascendants_allowance equals $3,738
  definition result.regional_disability_allowance equals $27,270
  assertion result.regional_personal_and_family_allowance = $57,471
```
