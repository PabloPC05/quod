> Using Valencia_minimum
> Using Fiscal_types
> Using Minimo_personal

# Tests de frontera — W2-CV-02. Mínimo personal y familiar autonómico (art. 2 bis)

Los umbrales del ticket se prueban en sus tres puntos. Los de edad —65 y 75 años (art. 2 bis.1.b) y
2 bis.3.b)) y el de tres años del aumento del art. 2 bis.2.b)— son comparaciones del texto («superior
a», «mayor de», «menor de») que el ADR 003 §1.3 resuelve con los años cumplidos, así que se prueban
en `u-1`, `u` y `u+1`. Los de porcentaje —33 % y 65 % (art. 2 bis.4)— no son edades ni importes con
céntimos: se prueban con los tres constructores de `Fiscal_types.DisabilityLevel` (`None`,
`Between33And65` y `AtLeast65`), que es como la ley identifica a la persona con discapacidad
(art. 60.3 y 60.1, párrafo segundo, LIRPF).

Los umbrales en dinero del ticket —las diez cuantías del art. 2 bis: 6.105, 1.265, 1.540, 2.640,
2.970, 4.400, 4.950, 3.080, 3.300 y 9.900 euros— se prueban en `u-0,01`, `u` y `u+0,01` sobre las
cuatro entradas de `ValenciaPersonalAndFamilyAllowance`, que es el único `scope` que recibe importes
en dinero: es donde el céntimo de una cuantía se ve tal cual en la salida. `$0` se prueba en `$0` y
en `$0,01`, que es el importe positivo más pequeño, y no en un negativo.

Las tres clases de entrada del ticket se cubren así: `empty_and_singleton_list`, con la lista vacía y
con la de un solo descendiente y un solo ascendiente en los dos mínimos que los consumen;
`zero_divisor`, con un `taxpayers_sharing_minimum` a 0 en los tres `scope` que prorratean —es la
precondición que el ADR 003 §4.4 deja al llamador y el módulo acota con `Integer.max`—; y
`negative_money`, con una entrada negativa del llamador en la suma del art. 56.3, que el módulo no
acota porque un mínimo no es una deducción (ADR 003 §4.1) y el signo se conserva y se ve.

Los importes esperados están calculados a mano desde el art. 2 bis de la Ley 13/1997 y los arts. 56.3
y 57 a 61 de la Ley 35/2006, sin ejecutar el módulo. El prorrateo se contrasta además con el caso que
distingue la cadena de un solo redondeo de la de un redondeo por parte, y el aumento por gastos de
asistencia con el caso en que lo concede el propio grado del 65 % y el que no lo duplica acreditando
además la ayuda de terceras personas.

## Artículo 2 bis.1. Mínimo del contribuyente (umbrales de 65 y 75 años)

```catala
#[test]
declaration scope Test_W2CV02_Coder_Uno_Edad_Cero:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Coder_Uno_Edad_Cero:
  # Frontera inferior del umbral de edad: recién nacido. Art. 2 bis.1.a).
  definition result.taxpayer_birth_date equals |2026-06-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,105
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Uno_Edad_64:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Coder_Uno_Edad_64:
  # u-1 del umbral de 65 años: 64 años no alcanzan el aumento de 1.265 euros.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,105
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Uno_Edad_65:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Coder_Uno_Edad_65:
  # u del umbral de 65 años: «edad superior a 65 años» son 65 cumplidos o más
  # (ADR 002 y ADR 003 §1.3). 6.105 + 1.265 = 7.370.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,370
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Uno_Edad_66:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Coder_Uno_Edad_66:
  # u+1 del umbral de 65 años: el aumento no cambia.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,370
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Uno_Edad_74:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Coder_Uno_Edad_74:
  # u-1 del umbral de 75 años: el aumento de 1.540 euros todavía no se aplica.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,370
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Uno_Edad_75:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Coder_Uno_Edad_75:
  # u del umbral de 75 años: el aumento «adicional» de 1.540 euros se acumula
  # sobre el de los 65 años. 6.105 + 1.265 + 1.540 = 8.910.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,910
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Uno_Edad_76:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Coder_Uno_Edad_76:
  # u+1 del umbral de 75 años.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,910
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Uno_Frontera_De_Mes_Bajo_65:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Coder_Uno_Frontera_De_Mes_Bajo_65:
  # Nacido el 31 de enero, el día anterior a su 65 cumpleaños son todavía 64 años.
  # La edad se computa a la fecha de devengo (art. 61.3.ª) con los años cumplidos.
  definition result.taxpayer_birth_date equals |1961-01-31|
  definition result.accrual_date equals |2026-01-30|
  assertion result.regional_taxpayer_personal_allowance = $6,105
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Uno_Frontera_De_Mes_65:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Coder_Uno_Frontera_De_Mes_65:
  # Nacido el 31 de enero, el mismo día de su 65 cumpleaños ya tiene 65 años
  # cumplidos: 6.105 + 1.265 = 7.370.
  definition result.taxpayer_birth_date equals |1961-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.regional_taxpayer_personal_allowance = $7,370
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Uno_Frontera_De_Mes_Bajo_75:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Coder_Uno_Frontera_De_Mes_Bajo_75:
  # Nacido el 31 de enero, el día anterior a su 75 cumpleaños son 74 años: solo
  # rige el aumento de los 65. 7.370.
  definition result.taxpayer_birth_date equals |1951-01-31|
  definition result.accrual_date equals |2026-01-30|
  assertion result.regional_taxpayer_personal_allowance = $7,370
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Uno_Frontera_De_Mes_75:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Coder_Uno_Frontera_De_Mes_75:
  # Nacido el 31 de enero, el día de su 75 cumpleaños: 6.105 + 1.265 + 1.540.
  definition result.taxpayer_birth_date equals |1951-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.regional_taxpayer_personal_allowance = $8,910
```

## Artículo 2 bis.2. Mínimo por descendientes

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Lista_Vacia:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin descendientes con derecho no hay mínimo
  # autonómico que sumar.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Un_Descendiente:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Un_Descendiente:
  # Clase `empty_and_singleton_list`: un único descendiente de 10 años ocupa la
  # posición primera del art. 2 bis.2.a): 2.640 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_descendants_allowance = $2,640
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Dos_Descendientes:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Dos_Descendientes:
  # Art. 2 bis.2.a), guiones primero y segundo: 2.640 + 2.970 = 5.610.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2018-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_descendants_allowance = $5,610
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Tres_Descendientes:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Tres_Descendientes:
  # Art. 2 bis.2.a), guiones primero a tercero: 2.640 + 2.970 + 4.400 = 10.010.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2018-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2020-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_descendants_allowance = $10,010
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Cuatro_Descendientes:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Cuatro_Descendientes:
  # Art. 2 bis.2.a), guiones primero a cuarto: 2.640 + 2.970 + 4.400 + 4.950 = 14.960.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2012-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2014-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2018-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_descendants_allowance = $14,960
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Cinco_Descendientes:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Cinco_Descendientes:
  # El tramo «cuarto y siguientes» comparte cuantía: 2.640 + 2.970 + 4.400 + 4.950
  # + 4.950 = 19.910.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2008-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2010-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2012-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2014-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_descendants_allowance = $19,910
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Menor_De_Tres_Anios_Menos_Uno:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Menor_De_Tres_Anios_Menos_Uno:
  # u-1 del umbral de tres años: dos años cumplidos al devengo. Art. 2 bis.2.b):
  # 2.640 + 3.080 = 5.720.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2024-01-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_descendants_allowance = $5,720
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Menor_De_Tres_Anios_U:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Menor_De_Tres_Anios_U:
  # u del umbral de tres años: tres años cumplidos al devengo ya no son «menor de
  # tres años» (ADR 003 §1.3). Solo los 2.640 del primer descendiente.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2023-01-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_descendants_allowance = $2,640
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Menor_De_Tres_Anios_Mas_Uno:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Menor_De_Tres_Anios_Mas_Uno:
  # u+1 del umbral de tres años.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2022-01-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_descendants_allowance = $2,640
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Ventana_De_Adopcion:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Ventana_De_Adopcion:
  # Art. 58.2, párrafo segundo, y ADR 004 §5: el aumento del art. 2 bis.2.b) se
  # practica en la ventana de adopción o acogimiento con independencia de la edad
  # del menor. 2.640 + 3.080 = 5.720.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2015-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: true
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_descendants_allowance = $5,720
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Prorrateo_Dos_Contribuyentes:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Prorrateo_Dos_Contribuyentes:
  # Art. 61.1.ª: un descendiente compartido por dos contribuyentes computa
  # 2.640 / 2 = 1.320 euros en cada declaración.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 2
    }]
  assertion result.regional_descendants_allowance = $1,320
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Prorrateo_Con_Un_Solo_Redondeo:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Prorrateo_Con_Un_Solo_Redondeo:
  # Art. 61.1.ª y ADR 003 §3.c.1: 2.640 + 2.970 + 4.400 + 2 × (4.950 / 7) =
  # 11.424,2857… → 11.424,29 con un solo redondeo final; redondear cada parte
  # daría 11.424,28 (10.010 + 707,14 + 707,14).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2008-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2010-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2012-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2014-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 7
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 7
    }]
  assertion result.regional_descendants_allowance = $11,424.29
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Descendiente_Fallecido:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Descendiente_Fallecido:
  # Art. 61.4.ª y ADR 004 §4: por el descendiente fallecido la cuantía es de 2.400
  # euros, que sustituye a la del art. 2 bis.2.a) y a su aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Present content |2026-03-01|
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Descendiente_Fallecido_En_Ventana_De_Adopcion:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Descendiente_Fallecido_En_Ventana_De_Adopcion:
  # Un descendiente en la ventana de adopción que fallece en el período computa por
  # los 2.400 euros del art. 61.4.ª, sin sumar los 3.080 del aumento (nota 4 de
  # Minimo_personal y ADR 004 §4).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2015-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: true
      -- death_date: Present content |2026-02-01|
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Descendiente_Fallecido_En_El_Cuarto_Tramo:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Descendiente_Fallecido_En_El_Cuarto_Tramo:
  # Art. 61.4.ª en el tramo «cuarto y siguientes»: 2.640 + 2.970 + 4.400 + 2.400 =
  # 12.410.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2012-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2014-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2018-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Present content |2026-05-01|
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_descendants_allowance = $12,410
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Dos_Divisor_Cero:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Coder_Dos_Divisor_Cero:
  # Clase `zero_divisor`: un `taxpayers_sharing_minimum` a 0 está fuera del
  # contrato (entero ≥ 1, nota 3 de Minimo_personal) y el módulo lo acota a 1, de
  # modo que no divide por cero y el descendiente computa entero: 2.640.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 0
    }]
  assertion result.regional_descendants_allowance = $2,640
```

## Artículo 2 bis.3. Mínimo por ascendientes

```catala
#[test]
declaration scope Test_W2CV02_Coder_Tres_Lista_Vacia:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Coder_Tres_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin ascendientes con derecho no hay mínimo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Tres_Edad_64:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Coder_Tres_Edad_64:
  # Clase `empty_and_singleton_list` y u-1 del umbral de 75 años: un ascendiente de
  # 64 años computa por los 1.265 euros del art. 2 bis.3.a).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1962-01-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_ascendants_allowance = $1,265
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Tres_Edad_65:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Coder_Tres_Edad_65:
  # Un ascendiente de 65 años genera el mínimo del art. 59.1 LIRPF pero no el
  # aumento del art. 2 bis.3.b), que exige ser mayor de 75: 1.265.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1961-01-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_ascendants_allowance = $1,265
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Tres_Edad_74:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Coder_Tres_Edad_74:
  # u-1 del umbral de 75 años del art. 2 bis.3.b).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1952-01-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_ascendants_allowance = $1,265
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Tres_Edad_75:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Coder_Tres_Edad_75:
  # u del umbral de 75 años: «mayor de 75 años» son 75 cumplidos o más
  # (ADR 003 §1.3). 1.265 + 1.540 = 2.805.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1951-01-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_ascendants_allowance = $2,805
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Tres_Edad_76:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Coder_Tres_Edad_76:
  # u+1 del umbral de 75 años.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1950-01-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_ascendants_allowance = $2,805
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Tres_Dos_Ascendientes_Uno_De_75:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Coder_Tres_Dos_Ascendientes_Uno_De_75:
  # 1.265 + 2.805 = 4.070: el aumento del art. 2 bis.3.b) es por ascendiente.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1952-01-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    };
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1951-01-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_ascendants_allowance = $4,070
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Tres_Ascendiente_Fallecido:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Coder_Tres_Ascendiente_Fallecido:
  # Art. 61.4.ª y ADR 004 §4: por el ascendiente fallecido la cuantía es la de
  # 1.150 euros anuales, que sustituye a la del art. 2 bis.3 y a su aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1951-01-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
      -- death_date: Present content |2026-04-01|
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_ascendants_allowance = $1,150
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Tres_Divisor_Cero:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Coder_Tres_Divisor_Cero:
  # Clase `zero_divisor`: el divisor fuera de contrato se acota a 1 y el
  # ascendiente computa entero: 1.265.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1962-01-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 0
    }]
  assertion result.regional_ascendants_allowance = $1,265
```

## Artículo 2 bis.4. Mínimo por discapacidad (umbrales de 33 % y 65 %)

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cuatro_Sin_Discapacidad:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Coder_Cuatro_Sin_Discapacidad:
  # Grado `None` —por debajo del 33 por ciento del art. 60.3 LIRPF— y listas
  # vacías (clase `empty_and_singleton_list` y frontera `$0`): los cuatro importes
  # del mínimo por discapacidad son 0.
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
declaration scope Test_W2CV02_Coder_Cuatro_Contribuyente_Umbral_33:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Coder_Cuatro_Contribuyente_Umbral_33:
  # u del umbral del 33 por ciento: `Between33And65` es persona con discapacidad
  # (art. 60.3) y le corresponde el primer guion del art. 2 bis.4: 3.300 euros. Sin
  # ayuda de terceras personas ni movilidad reducida no hay aumento.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $3,300
  assertion result.regional_disability_allowance = $3,300
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cuatro_Contribuyente_Umbral_65:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Coder_Cuatro_Contribuyente_Umbral_65:
  # u del umbral del 65 por ciento: el segundo guion del art. 2 bis.4 fija 9.900
  # euros, que sustituyen a los 3.300 (mismo supuesto con un grado mayor), y el
  # párrafo segundo del art. 60.1 concede además el aumento de 3.300 en concepto de
  # gastos de asistencia por el propio grado: 9.900 + 3.300 = 13.200.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $13,200
  assertion result.regional_disability_allowance = $13,200
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cuatro_Contribuyente_Umbral_33_Con_Asistencia:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Coder_Cuatro_Contribuyente_Umbral_33_Con_Asistencia:
  # Con un grado del 33 por ciento el aumento por gastos de asistencia exige
  # acreditar ayuda de terceras personas o movilidad reducida: 3.300 + 3.300.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $6,600
  assertion result.regional_disability_allowance = $6,600
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cuatro_Contribuyente_Umbral_65_Con_Asistencia:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Coder_Cuatro_Contribuyente_Umbral_65_Con_Asistencia:
  # El aumento por gastos de asistencia es uno solo: el grado del 65 por ciento no
  # lo duplica cuando se acredita además la ayuda de terceras personas. 13.200.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $13,200
  assertion result.regional_disability_allowance = $13,200
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cuatro_Descendiente_Umbral_33:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Coder_Cuatro_Descendiente_Umbral_33:
  # Art. 2 bis.4.b), primer guion: 3.300 euros por el descendiente con un grado del
  # 33 por ciento y sin ayuda acreditada.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: Between33And65
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_descendants_disability_allowance = $3,300
  assertion result.regional_disability_allowance = $3,300
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cuatro_Descendiente_Umbral_65:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Coder_Cuatro_Descendiente_Umbral_65:
  # Art. 2 bis.4.b), segundos guiones: 9.900 euros por el descendiente con grado
  # igual o superior al 65 por ciento, más los 3.300 del párrafo segundo del
  # art. 60.2 que concede el propio grado: 13.200.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: AtLeast65
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $13,200
  assertion result.regional_disability_allowance = $13,200
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cuatro_Descendiente_Umbral_33_Con_Asistencia:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Coder_Cuatro_Descendiente_Umbral_33_Con_Asistencia:
  # Con el 33 por ciento y ayuda de terceras personas: 3.300 + 3.300 = 6.600 por el
  # descendiente.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: Between33And65
      -- requires_assistance_or_reduced_mobility: true
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $6,600
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cuatro_Prorrateo_Descendientes_Discapacitados:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Coder_Cuatro_Prorrateo_Descendientes_Discapacitados:
  # Art. 61.1.ª: el mínimo por discapacidad de cada descendiente se prorratea entre
  # los contribuyentes con derecho a él. 3.300 / 3 + 3.300 / 3 = 2.200 con un solo
  # redondeo.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: Between33And65
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 3
    };
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2018-06-01|
      -- disability_level: Between33And65
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 3
    }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $2,200
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cuatro_Ascendiente_Umbral_33:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Coder_Cuatro_Ascendiente_Umbral_33:
  # Art. 2 bis.4.b), primer guion, por el ascendiente: 3.300 euros.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1951-01-01|
      -- disability_level: Between33And65
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_ascendants_disability_allowance = $3,300
  assertion result.regional_disability_allowance = $3,300
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cuatro_Divisor_Cero:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Coder_Cuatro_Divisor_Cero:
  # Clase `zero_divisor`: con el divisor del descendiente a 0 —fuera de contrato—
  # el prorrateo no divide por cero y computa 3.300.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: Between33And65
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 0
    }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,300
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cuatro_Contribuyente_Descendiente_Y_Ascendiente:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Coder_Cuatro_Contribuyente_Descendiente_Y_Ascendiente:
  # Art. 60, párrafo primero, LIRPF: el mínimo por discapacidad suma el del
  # contribuyente y los de sus ascendientes y descendientes. 3.300 × 3 = 9.900.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant {
      -- descendant_birth_date: |2016-06-01|
      -- disability_level: Between33And65
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: false
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  definition result.allowance_generating_ascendants equals [
    Minimo_personal.Ascendant {
      -- ascendant_birth_date: |1951-01-01|
      -- disability_level: Between33And65
      -- requires_assistance_or_reduced_mobility: false
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_contributor_disability_allowance = $3,300
  assertion result.regional_descendants_disability_allowance = $3,300
  assertion result.regional_ascendants_disability_allowance = $3,300
  assertion result.regional_disability_allowance = $9,900
```

## Artículo 56.3 LIRPF. Mínimo personal y familiar autonómico (fronteras en dinero)

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cinco_En_El_Umbral:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Coder_Cinco_En_El_Umbral:
  # u de las cuantías 6.105, 2.640, 1.265 y 3.300:
  # 6.105 + 2.640 + 1.265 + 3.300 = 13.310.
  definition result.regional_taxpayer_personal_allowance equals $6,105
  definition result.regional_descendants_allowance equals $2,640
  definition result.regional_ascendants_allowance equals $1,265
  definition result.regional_disability_allowance equals $3,300
  assertion result.regional_personal_and_family_allowance = $13,310
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cinco_Bajo_El_Umbral:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Coder_Cinco_Bajo_El_Umbral:
  # u-0,01 de las cuantías 6.105, 2.640, 1.265 y 3.300:
  # 6.104,99 + 2.639,99 + 1.264,99 + 3.299,99 = 13.309,96.
  definition result.regional_taxpayer_personal_allowance equals $6,104.99
  definition result.regional_descendants_allowance equals $2,639.99
  definition result.regional_ascendants_allowance equals $1,264.99
  definition result.regional_disability_allowance equals $3,299.99
  assertion result.regional_personal_and_family_allowance = $13,309.96
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cinco_Sobre_El_Umbral:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Coder_Cinco_Sobre_El_Umbral:
  # u+0,01 de las cuantías 6.105, 2.640, 1.265 y 3.300:
  # 6.105,01 + 2.640,01 + 1.265,01 + 3.300,01 = 13.310,04.
  definition result.regional_taxpayer_personal_allowance equals $6,105.01
  definition result.regional_descendants_allowance equals $2,640.01
  definition result.regional_ascendants_allowance equals $1,265.01
  definition result.regional_disability_allowance equals $3,300.01
  assertion result.regional_personal_and_family_allowance = $13,310.04
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cinco_En_El_Umbral_Segundo:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Coder_Cinco_En_El_Umbral_Segundo:
  # u de las cuantías 2.970, 4.400, 4.950 y 3.080:
  # 2.970 + 4.400 + 4.950 + 3.080 = 15.400.
  definition result.regional_taxpayer_personal_allowance equals $2,970
  definition result.regional_descendants_allowance equals $4,400
  definition result.regional_ascendants_allowance equals $4,950
  definition result.regional_disability_allowance equals $3,080
  assertion result.regional_personal_and_family_allowance = $15,400
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cinco_Bajo_El_Umbral_Segundo:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Coder_Cinco_Bajo_El_Umbral_Segundo:
  # u-0,01 de las cuantías 2.970, 4.400, 4.950 y 3.080:
  # 2.969,99 + 4.399,99 + 4.949,99 + 3.079,99 = 15.399,96.
  definition result.regional_taxpayer_personal_allowance equals $2,969.99
  definition result.regional_descendants_allowance equals $4,399.99
  definition result.regional_ascendants_allowance equals $4,949.99
  definition result.regional_disability_allowance equals $3,079.99
  assertion result.regional_personal_and_family_allowance = $15,399.96
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cinco_Sobre_El_Umbral_Segundo:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Coder_Cinco_Sobre_El_Umbral_Segundo:
  # u+0,01 de las cuantías 2.970, 4.400, 4.950 y 3.080:
  # 2.970,01 + 4.400,01 + 4.950,01 + 3.080,01 = 15.400,04.
  definition result.regional_taxpayer_personal_allowance equals $2,970.01
  definition result.regional_descendants_allowance equals $4,400.01
  definition result.regional_ascendants_allowance equals $4,950.01
  definition result.regional_disability_allowance equals $3,080.01
  assertion result.regional_personal_and_family_allowance = $15,400.04
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cinco_En_El_Umbral_Tercero:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Coder_Cinco_En_El_Umbral_Tercero:
  # u de las cuantías 9.900 y 1.540: 9.900 + 1.540 = 11.440.
  definition result.regional_taxpayer_personal_allowance equals $9,900
  definition result.regional_descendants_allowance equals $1,540
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $11,440
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cinco_Bajo_El_Umbral_Tercero:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Coder_Cinco_Bajo_El_Umbral_Tercero:
  # u-0,01 de las cuantías 9.900 y 1.540: 9.899,99 + 1.539,99 = 11.439,98.
  definition result.regional_taxpayer_personal_allowance equals $9,899.99
  definition result.regional_descendants_allowance equals $1,539.99
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $11,439.98
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cinco_Sobre_El_Umbral_Tercero:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Coder_Cinco_Sobre_El_Umbral_Tercero:
  # u+0,01 de las cuantías 9.900 y 1.540: 9.900,01 + 1.540,01 = 11.440,02.
  definition result.regional_taxpayer_personal_allowance equals $9,900.01
  definition result.regional_descendants_allowance equals $1,540.01
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $11,440.02
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cinco_Todo_Cero:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Coder_Cinco_Todo_Cero:
  # Frontera `$0`: sin ninguno de los cuatro mínimos la suma es 0 y no se inventa
  # ningún importe.
  definition result.regional_taxpayer_personal_allowance equals $0
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cinco_Centimo:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Coder_Cinco_Centimo:
  # Frontera `$0,01`: el importe positivo más pequeño se suma sin pérdida.
  # 0,01 × 4 = 0,04.
  definition result.regional_taxpayer_personal_allowance equals $0.01
  definition result.regional_descendants_allowance equals $0.01
  definition result.regional_ascendants_allowance equals $0.01
  definition result.regional_disability_allowance equals $0.01
  assertion result.regional_personal_and_family_allowance = $0.04
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cinco_Importe_Negativo:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Coder_Cinco_Importe_Negativo:
  # Clase `negative_money` y ADR 003 §4.1: un mínimo no es una deducción, así que
  # el módulo no acota la suma en $0 y el signo de una entrada fuera de contrato se
  # conserva y se ve: 6.105 + 2.640 − 1.265 + 3.300 = 10.780.
  definition result.regional_taxpayer_personal_allowance equals $6,105
  definition result.regional_descendants_allowance equals $2,640
  definition result.regional_ascendants_allowance equals -$1,265
  definition result.regional_disability_allowance equals $3,300
  assertion result.regional_personal_and_family_allowance = $10,780
```

```catala
#[test]
declaration scope Test_W2CV02_Coder_Cinco_Encadenado_Con_Los_Cuatro_Minimos:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Coder_Cinco_Encadenado_Con_Los_Cuatro_Minimos:
  # Art. 56.3 LIRPF con las cuantías mayores del art. 2 bis: contribuyente de 75
  # años (8.910), dos descendientes (2.640 + 2.970) y discapacidad del contribuyente
  # con grado del 33 por ciento y ayuda acreditada (6.600). 8.910 + 5.610 + 0 + 6.600
  # = 21.120.
  definition result.regional_taxpayer_personal_allowance equals $8,910
  definition result.regional_descendants_allowance equals $5,610
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $6,600
  assertion result.regional_personal_and_family_allowance = $21,120
```
