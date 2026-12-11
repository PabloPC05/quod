> Using Asturias_disability_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Coder) — W2-AS-04 Mínimo por discapacidad del contribuyente, ascendientes y descendientes (art. 2 quinquies)

Los umbrales de este ticket son **porcentajes de grado de discapacidad** (33 % y 65 %), no importes
que se comparen con una entrada: las cuantías del art. 2 quinquies son sumandos fijos de 3.300 y
9.900 euros y el aumento por gastos de asistencia es de 3.300 euros. El 33 % y el 65 % son los dos
cortes de `Fiscal_types.DisabilityLevel` (art. 2 quinquies.4 y art. 60.3 LIRPF), de modo que cada
umbral se prueba con la rama que queda por debajo, la rama que lo cumple y la rama inmediatamente
superior:

- por debajo del 33 %: `None` (no es persona con discapacidad y no genera mínimo);
- 33 %: `Between33And65` (el corte entra: el grado «igual o superior al 33 por ciento»);
- 65 %: `AtLeast65` (el corte entra: «igual o superior al 65 por ciento»).

Cada cuantía en dinero se afirma como el valor exacto que publica el BOE autonómico: 3.300 euros
(art. 2 quinquies.2 y .3), 9.900 euros (los mismos apartados con grado igual o superior al 65 por
ciento) y 3.300 euros del aumento por gastos de asistencia (párrafos segundos de .2 y .3). En
Asturias 9.900 es exactamente el triple de 3.300, pero el módulo copia la cifra publicada y no la
deriva (decisión 2), así que la suma del grado del 65 por ciento es 9.900 + 3.300 = 13.200 euros y
nunca se calcula como 3 × 3.300 + 3.300.

Clases de entrada obligatorias del ticket:

- `empty_and_singleton_list`: lista vacía de ascendientes y de descendientes, y listas de un solo
  elemento de cada tipo.
- `zero_divisor`: `taxpayers_sharing_minimum = 0` es un valor fuera de contrato (la precondición
  del `scope` es entero ≥ 1) y la protección `Integer.max of 1, …` lo convierte en un divisor 1.
  Se prueba como cobertura adicional, aunque el fragmento de Asturias no la declare para los
  tickets de mínimos.

Casos propios de este artículo: la concurrencia de las dos causas del aumento de los párrafos
segundos de los apartados 2 y 3 —ayuda de terceras personas o movilidad reducida y grado igual o
superior al 65 por ciento—, que se resuelven con excepciones encadenadas y sin `Conflict`; el
ascendiente o descendiente que no es persona con discapacidad, que no genera mínimo (art. 2
quinquies.3: «que sean personas con discapacidad»); y el redondeo único de ADR 003 §3.c.1, que se
contrasta con el prorrateo del art. 61.1.ª LIRPF frente al redondeo por persona.

## Artículo 2 quinquies.2. Mínimo del contribuyente (umbrales 33 % y 65 %)

```catala
#[test]
declaration scope Test_Art2quinquies_Taxpayer_No_Disability:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Taxpayer_No_Disability:
  # Extremo inferior: `None` está por debajo del 33 % del art. 2 quinquies.4, así que no hay
  # mínimo por discapacidad ni hay mínimo que aumentar.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $0.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Taxpayer_No_Disability_With_Assistance:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Taxpayer_No_Disability_With_Assistance:
  # El aumento del párrafo segundo del apartado 2 presupone el mínimo del párrafo primero: sin
  # grado acreditado no hay persona con discapacidad a la que la ley conceda la ayuda de terceras
  # personas (decisión 3).
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $0.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Taxpayer_33_No_Assistance:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Taxpayer_33_No_Assistance:
  # u del umbral 33 %: persona con discapacidad sin ayuda de terceras personas ni movilidad
  # reducida; solo la primera cuantía del apartado 2.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $3,300.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Taxpayer_33_With_Assistance:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Taxpayer_33_With_Assistance:
  # 3.300 de la primera cuantía del apartado 2 más 3.300 del aumento por la ayuda de terceras
  # personas.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $6,600.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Taxpayer_65_No_Assistance:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Taxpayer_65_No_Assistance:
  # u del umbral 65 %: el grado igual o superior al 65 por ciento concede por sí solo el aumento
  # del párrafo segundo aunque no acredite ayuda de terceras personas ni movilidad reducida.
  # 9.900 + 3.300.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $13,200.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Taxpayer_65_With_Assistance:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Taxpayer_65_With_Assistance:
  # Las dos causas del aumento concurren sobre el mismo mínimo (ayuda de terceras personas y grado
  # igual o superior al 65 por ciento). Las excepciones están encadenadas, así que no hay `Conflict`
  # y el aumento se cuenta una sola vez: 9.900 + 3.300.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $13,200.00
```

## Artículo 2 quinquies.3. Mínimo por ascendientes y descendientes

```catala
#[test]
declaration scope Test_Art2quinquies_Relatives_Empty_Lists:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Relatives_Empty_Lists:
  # Frontera inferior de las sumas: sin ascendientes ni descendientes con derecho al mínimo no hay
  # cuantía que añadir a la del contribuyente.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $0.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Singleton_Descendant_33:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Singleton_Descendant_33:
  # Lista de un solo elemento y umbral 33 %: «cualquiera que sea su edad», así que la fecha de
  # nacimiento no condiciona la cuantía del apartado 3.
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
  assertion result.regional_disability_allowance = $3,300.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Singleton_Ascendant_65:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Singleton_Ascendant_65:
  # Lista de un solo elemento y umbral 65 %: 9.900 del apartado 3 más el aumento de 3.300 que el
  # grado concede por sí solo.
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
  assertion result.regional_disability_allowance = $13,200.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Descendant_Without_Disability:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Descendant_Without_Disability:
  # Art. 2 quinquies.3: solo generan el mínimo los ascendientes o descendientes «que sean personas
  # con discapacidad». El descendiente con `None` no suma —aunque necesite ayuda de terceras
  # personas— y el otro sí (decisión 7).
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
  assertion result.regional_disability_allowance = $3,300.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Ascendant_Without_Disability:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Ascendant_Without_Disability:
  # Misma lectura para el ascendiente: el que no acredita discapacidad no genera el mínimo del
  # apartado 3 ni el aumento del párrafo segundo, aunque necesite ayuda de terceras personas.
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
declaration scope Test_Art2quinquies_Two_Descendants_Mixed_Levels:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Two_Descendants_Mixed_Levels:
  # Dos descendientes con discapacidad: 3.300 del que acredita el grado a partir del 33 % más
  # 13.200 del que acredita el 65 % (9.900 + 3.300).
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2018-09-01|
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
       -- descendant_birth_date: |2012-02-01|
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
  assertion result.regional_disability_allowance = $16,500.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Descendant_Shared_Between_Two:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Descendant_Shared_Between_Two:
  # Art. 61.1.ª LIRPF: el mínimo por el mismo descendiente se prorratea por partes iguales entre
  # los contribuyentes con derecho. 3.300 / 2 = 1.650,00, sin fracción de céntimo.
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
       -- taxpayers_sharing_minimum: 2
     }]
  assertion result.regional_disability_allowance = $1,650.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Relative_With_Assistance:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Relative_With_Assistance:
  # El aumento por gastos de asistencia del párrafo segundo del apartado 3 es por cada persona:
  # 3.300 + 3.300 = 6.600,00, prorrateados entre cuatro contribuyentes con derecho,
  # 6.600,00 / 4 = 1.650,00.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2014-04-01|
       -- disability_level: Between33And65
       -- requires_assistance_or_reduced_mobility: true
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 4
     }]
  assertion result.regional_disability_allowance = $1,650.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Taxpayer_Descendant_And_Ascendant:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Taxpayer_Descendant_And_Ascendant:
  # Art. 2 quinquies.1: la suma del mínimo del contribuyente y de los de sus ascendientes y
  # descendientes. Contribuyente con el 33 % y ayuda de terceras personas (3.300 + 3.300), un
  # descendiente con el 33 % compartido entre dos (3.300 / 2) y un ascendiente con el 65 %
  # (9.900 + 3.300): 6.600,00 + 1.650,00 + 13.200,00 = 21.450,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1938-11-01|
       -- disability_level: AtLeast65
       -- requires_assistance_or_reduced_mobility: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2015-07-01|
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
  assertion result.regional_disability_allowance = $21,450.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Single_Rounding_Two_Ascendants_Shared_Between_Seven:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Art2quinquies_Single_Rounding_Two_Ascendants_Shared_Between_Seven:
  # 13.200,00 / 7 = 1.885,714285… por ascendiente. El redondeo único de ADR 003 §3.d.1 deja
  # 26.400,00 / 7 = 3.771,4285… → 3.771,43; un redondeo por persona daría
  # 1.885,71 + 1.885,71 = 3.771,42, un céntimo menos.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1935-03-01|
       -- disability_level: AtLeast65
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 7
     };
     Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1937-08-01|
       -- disability_level: AtLeast65
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 7
     }]
  assertion result.regional_disability_allowance = $3,771.43
```
```catala
#[test]
declaration scope Test_Art2quinquies_Zero_Sharing_Guard_Ascendant:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
  # `taxpayers_sharing_minimum` es un entero ≥ 1, precondición del `scope`; este cero es el valor
  # fuera de contrato que fija la clase de entrada `zero_divisor`.
  internal taxpayers_sharing_minimum_guard content integer
scope Test_Art2quinquies_Zero_Sharing_Guard_Ascendant:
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
  assertion result.regional_disability_allowance = $13,200.00
```
```catala
#[test]
declaration scope Test_Art2quinquies_Zero_Sharing_Guard_Descendant:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
  # El mismo valor fuera de contrato, ahora sobre un descendiente: el divisor protegido por
  # `Integer.max of 1, …` es 1 y la cuantía del apartado 3 no se pierde.
  internal taxpayers_sharing_minimum_guard content integer
scope Test_Art2quinquies_Zero_Sharing_Guard_Descendant:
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
  assertion result.regional_disability_allowance = $6,600.00
```
