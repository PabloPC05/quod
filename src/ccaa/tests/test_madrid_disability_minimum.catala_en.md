> Using Madrid_disability_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Coder) — W2-M-04 Mínimo por discapacidad del contribuyente, ascendientes y descendientes (art. 2 quater)

Los umbrales de este ticket son **porcentajes de grado de discapacidad** (33 % y 65 %), no importes
que se comparen: las cuantías del art. 2 quater son sumandos fijos de 3.219,81 y 9.659,44 euros y el
aumento de asistencia de 3.219,81 euros. El 33 % y el 65 % son los dos cortes de
`Fiscal_types.DisabilityLevel` (art. 60.3 LIRPF), de modo que cada umbral se prueba con la rama que
queda por debajo, la rama que lo cumple y la rama inmediatamente superior:

- por debajo del 33 %: `None` (no es persona con discapacidad, no genera mínimo);
- 33 %: `Between33And65`;
- 65 %: `AtLeast65`.

Cada cuantía en dinero se afirma como el valor exacto que publica el BOE: 3.219,81 euros
(art. 2 quater a) y c)), 9.659,44 euros (art. 2 quater a) y c) con grado igual o superior al 65 por
ciento) y 3.219,81 euros del aumento por gastos de asistencia (art. 2 quater b) y d)). 9.659,44 **no**
es el triple de 3.219,81: el triple daría 9.659,43 y el BOE publica 9.659,44.

Los dos umbrales en dinero son **sumandos fijos**, no importes que se comparen con una entrada, así
que su frontera es el céntimo exacto del BOE: se afirma 3.219,81 euros (y sus múltiplos y prorrateos al
céntimo) y 9.659,44 euros. Este último no llega a verse nunca solo como resultado, porque el grado
igual o superior al 65 por ciento concede por sí solo el aumento de las letras b) y d): sus casos se
prueban con la suma 12.879,25 euros y con el prorrateo de esa suma. Las tres ramas de
`DisabilityLevel` son las que llevan los puntos `u-1`, `u` y `u+1` de los umbrales 33 % y 65 %.

Clases de entrada obligatorias del ticket:

- `zero_divisor`: `taxpayers_sharing_minimum = 0` es un valor fuera de contrato (la precondición del
  `scope` es entero ≥ 1) y la protección `Integer.max of 1, …` lo convierte en un divisor 1.
- `empty_and_singleton_list`: lista vacía de ascendientes y de descendientes, y listas de un solo
  elemento de cada tipo.

Casos propios de este artículo: la concurrencia de las dos causas del aumento de las letras b) y d)
—ayuda de terceras personas o movilidad reducida y grado igual o superior al 65 por ciento—, que se
resuelven con excepciones encadenadas y sin `Conflict`; el ascendiente o descendiente que no es
persona con discapacidad, que no genera mínimo (art. 2 quater c): «que sean personas con
discapacidad»); y el redondeo único de ADR 003 §3.c.1, que se contrasta con el prorrateo del
art. 61.1.ª LIRPF frente al redondeo por persona.

## Artículo 2 quater a) y b). Mínimo del contribuyente (umbrales 33 % y 65 %)

```catala
#[test]
declaration scope Test_Art2quater_Taxpayer_No_Disability:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Taxpayer_No_Disability:
  # Extremo inferior: `None` está por debajo del 33 % del art. 60.3 LIRPF, así que no hay mínimo
  # por discapacidad ni hay mínimo que aumentar.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $0.00
```
```catala
#[test]
declaration scope Test_Art2quater_Taxpayer_No_Disability_With_Assistance:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Taxpayer_No_Disability_With_Assistance:
  # El aumento del art. 2 quater b) presupone el mínimo de la letra a): sin grado acreditado no hay
  # persona con discapacidad a la que la ley conceda la ayuda de terceras personas (decisión 3).
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $0.00
```
```catala
#[test]
declaration scope Test_Art2quater_Taxpayer_33_No_Assistance:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Taxpayer_33_No_Assistance:
  # u del umbral 33 %: persona con discapacidad sin ayuda de terceras personas ni movilidad
  # reducida; solo la cuantía de la letra a).
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $3,219.81
```
```catala
#[test]
declaration scope Test_Art2quater_Taxpayer_33_With_Assistance:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Taxpayer_33_With_Assistance:
  # 3.219,81 de la letra a) más 3.219,81 de la letra b) por la ayuda de terceras personas.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $6,439.62
```
```catala
#[test]
declaration scope Test_Art2quater_Taxpayer_65_No_Assistance:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Taxpayer_65_No_Assistance:
  # u del umbral 65 %: el grado igual o superior al 65 por ciento concede por sí solo el aumento
  # de la letra b) aunque no acredite ayuda de terceras personas ni movilidad reducida.
  # 9.659,44 + 3.219,81.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Art2quater_Taxpayer_65_With_Assistance:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Taxpayer_65_With_Assistance:
  # Las dos causas del aumento concurren sobre el mismo mínimo (ayuda de terceras personas y grado
  # igual o superior al 65 por ciento). Las excepciones están encadenadas, así que no hay `Conflict`
  # y el aumento se cuenta una sola vez: 9.659,44 + 3.219,81.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $12,879.25
```

## Artículo 2 quater c) y d). Mínimo por ascendientes y descendientes

```catala
#[test]
declaration scope Test_Art2quater_Relatives_Empty_Lists:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Relatives_Empty_Lists:
  # Frontera inferior 0 de las letras c) y d): sin ascendientes ni descendientes con derecho al
  # mínimo no hay cuantía que sumar.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $0.00
```
```catala
#[test]
declaration scope Test_Art2quater_Singleton_Descendant_33:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Singleton_Descendant_33:
  # Lista de un solo elemento y umbral 33 %: «cualquiera que sea su edad», así que la fecha de
  # nacimiento no condiciona la cuantía de la letra c).
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2026-06-01|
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
  assertion result.regional_disability_allowance = $3,219.81
```
```catala
#[test]
declaration scope Test_Art2quater_Singleton_Ascendant_65:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Singleton_Ascendant_65:
  # Lista de un solo elemento y umbral 65 %: 9.659,44 de la letra c) más el aumento de la letra d)
  # que el grado concede por sí solo, 3.219,81.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1940-05-01|
       -- disability_level: AtLeast65
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Art2quater_Descendant_Without_Disability:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Descendant_Without_Disability:
  # Art. 2 quater c): solo generan el mínimo los ascendientes o descendientes «que sean personas
  # con discapacidad». El descendiente con `None` no suma; el otro sí (decisión 7).
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2020-03-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: true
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
  assertion result.regional_disability_allowance = $3,219.81
```
```catala
#[test]
declaration scope Test_Art2quater_Ascendant_Without_Disability:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Ascendant_Without_Disability:
  # Misma lectura para el ascendiente: el que no acredita discapacidad no genera el mínimo de la
  # letra c) ni el aumento de la letra d), aunque necesite ayuda de terceras personas.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1945-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_disability_allowance = $0.00
```
```catala
#[test]
declaration scope Test_Art2quater_Two_Descendants_Mixed_Levels:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Two_Descendants_Mixed_Levels:
  # Dos descendientes con discapacidad: 3.219,81 del que acredita el grado a partir del 33 % más
  # 12.879,25 del que acredita el 65 % (9.659,44 + 3.219,81).
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2018-02-01|
       -- disability_level: Between33And65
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
       -- descendant_birth_date: |2012-09-01|
       -- disability_level: AtLeast65
       -- requires_assistance_or_reduced_mobility: true
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_disability_allowance = $16,099.06
```
```catala
#[test]
declaration scope Test_Art2quater_Ascendant_And_Descendant_With_Assistance:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Ascendant_And_Descendant_With_Assistance:
  # Las letras c) y d) se aplican por cada persona y por igual a ascendientes y descendientes:
  # 6.439,62 del descendiente (3.219,81 + 3.219,81 de ayuda) más 3.219,81 del ascendiente.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2019-04-01|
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
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1948-07-01|
       -- disability_level: Between33And65
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_disability_allowance = $9,659.43
```
```catala
#[test]
declaration scope Test_Art2quater_Taxpayer_And_Descendant:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Taxpayer_And_Descendant:
  # El mínimo del contribuyente no se prorratea y se suma al de sus descendientes
  # (art. 60, párrafo primero, LIRPF): 12.879,25 del contribuyente con el 65 % más 3.219,81 del
  # descendiente.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2015-11-01|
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
  assertion result.regional_disability_allowance = $16,099.06
```

## Artículo 61.1.ª LIRPF. Prorrateo y redondeo único

```catala
#[test]
declaration scope Test_Art2quater_Prorated_Descendant_Between_Two:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Prorated_Descendant_Between_Two:
  # Art. 61.1.ª LIRPF: el mínimo por el mismo descendiente se reparte por partes iguales entre los
  # contribuyentes con derecho; 3.219,81 / 2 = 1.609,905 y el único redondeo, al céntimo más
  # próximo, da 1.609,91.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2015-11-01|
       -- disability_level: Between33And65
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 2
     }]
  assertion result.regional_disability_allowance = $1,609.91
```
```catala
#[test]
declaration scope Test_Art2quater_Single_Rounding_Two_Shared_Between_Three:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Single_Rounding_Two_Shared_Between_Three:
  # ADR 003 §3.c.1 y §3.d.1: cada cuantía de 12.879,25 euros (9.659,44 + 3.219,81 de la letra d),
  # el grado concede el aumento) repartida entre tres contribuyentes es 4.293,083333… por persona;
  # sumada en `decimal` y redondeada una sola vez al final da 8.586,17, mientras que redondear por
  # persona daría 4.293,08 × 2 = 8.586,16.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2012-09-01|
       -- disability_level: AtLeast65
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
       -- descendant_birth_date: |2010-04-01|
       -- disability_level: AtLeast65
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 3
     }]
  assertion result.regional_disability_allowance = $8,586.17
```
```catala
#[test]
declaration scope Test_Art2quater_Single_Rounding_Shared_Between_Seven:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Art2quater_Single_Rounding_Shared_Between_Seven:
  # 3.219,81 / 7 = 459,972857… por contribuyente; el redondeo único deja 459,97.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2016-06-01|
       -- disability_level: Between33And65
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 7
     }]
  assertion result.regional_disability_allowance = $459.97
```
```catala
#[test]
declaration scope Test_Art2quater_Zero_Sharing_Guard_Ascendant:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
  # `taxpayers_sharing_minimum` es un entero ≥ 1, precondición del `scope`; este cero es el valor
  # fuera de contrato que fija la clase de entrada `zero_divisor`.
  internal taxpayers_sharing_minimum_guard content integer
scope Test_Art2quater_Zero_Sharing_Guard_Ascendant:
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition taxpayers_sharing_minimum_guard equals 0
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1940-05-01|
       -- disability_level: AtLeast65
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: taxpayers_sharing_minimum_guard
     }]
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Art2quater_Zero_Sharing_Guard_Descendant:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
  # El mismo valor fuera de contrato, ahora sobre un descendiente: el divisor protegido por
  # `Integer.max of 1, …` es 1 y la cuantía de la letra c) no se pierde.
  internal taxpayers_sharing_minimum_guard content integer
scope Test_Art2quater_Zero_Sharing_Guard_Descendant:
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition taxpayers_sharing_minimum_guard equals 0
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2016-06-01|
       -- disability_level: Between33And65
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: taxpayers_sharing_minimum_guard
     }]
  assertion result.regional_disability_allowance = $6,439.62
```
