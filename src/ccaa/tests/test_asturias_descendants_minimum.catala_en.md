> Using Asturias_descendants_minimum
> Using Fiscal_types
> Using Minimo_personal

# Tests de frontera — W2-AS-03. Mínimo por descendientes de Asturias (art. 2 ter)

Los importes esperados están calculados a mano desde el art. 2 ter del Decreto Legislativo 2/2014
(texto refundido de tributos cedidos del Principado de Asturias) y desde los arts. 58, 61.1.ª,
61.3.ª y 61.4.ª de la Ley 35/2006, sin ejecutar el módulo. Las cuantías son 2.640 euros por el
primero, 2.970 por el segundo, 4.400 por el tercero y 4.950 por el cuarto y siguientes, más un
aumento de 3.080 euros cuando el descendiente es menor de tres años.

El único umbral de edad del ticket es «menor de 3 años» (art. 2 ter.2), que es `completed_age < 3`
sobre los años cumplidos (ADR 003 §1.1). Se prueba en `u-1` —2 años cumplidos, con 3.080 euros—,
en `u` —3 años cumplidos, sin aumento— y en `u+1` —4 años—, y además en el día exacto del tercer
cumpleaños, que es la frontera que una fecha puede mover de un día para otro: nacido el 31 de
diciembre, la víspera del cumpleaños son 2 años y el mismo día son 3. El `` `$0` en `$0` y `$0.01` ``
del umbral se cubre con la lista vacía y con la lista de un solo descendiente.

Las dos clases de entrada del ticket se cubren así: `empty_and_singleton_list`, con la lista vacía y
con la de un solo descendiente; `boundary_dates`, con nacimientos el 31 de diciembre y el 28 de
febrero —incluido un 29 de febrero, cuyo aniversario se recorta al 28 en los años no bisiestos
(`Fiscal_types.CompletedAge`)— y con devengos que caen el mismo día del cumpleaños y el día anterior.
La clase `zero_divisor` aparece en las dos últimas pruebas, con el `taxpayers_sharing_minimum` a 0 y
negativo que el ADR 003 §4.4 deja como precondición del llamador y el módulo acota con
`Integer.max`.

Las pruebas de prorrateo discriminan la cadena de un solo redondeo de la de un redondeo por parte:
con cuatro descendientes y cuatro cotitulares, la suma de las cuotas ya redondeadas daría 3.741,00
euros y la cadena en `decimal` con una sola conversión final da 3.740,00 euros (ADR 003 §3.d.1).

```catala
#[test]
declaration scope Test_W2AS03_Coder_01_Lista_Vacia:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_01_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin descendientes con derecho no hay mínimo
  # autonómico que sumar (decisión 6 del módulo). El `$0` del umbral.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_02_Un_Descendiente:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_02_Un_Descendiente:
  # Clase `empty_and_singleton_list`: un único descendiente de 10 años ocupa el
  # ordinal primero y percibe 2.640 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $2,640
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_03_Menor_De_Tres_Dos_Anios:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_03_Menor_De_Tres_Dos_Anios:
  # u-1 del umbral de 3 años: 2 años cumplidos son «menor de 3 años», así que
  # 2.640 + 3.080 = 5.720 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $5,720
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_04_Tres_Anios_Exactos:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_04_Tres_Anios_Exactos:
  # u del umbral: el día del tercer cumpleaños son 3 años cumplidos y ya no es
  # «menor de 3 años» (ADR 003 §1.1): 2.640 euros, sin aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2023-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $2,640
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_05_Cuatro_Anios:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_05_Cuatro_Anios:
  # u+1 del umbral: 4 años cumplidos.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2022-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $2,640
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_06_Frontera_31_Diciembre_Vespera:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_06_Frontera_31_Diciembre_Vespera:
  # Clase `boundary_dates`: nacido el 31 de diciembre, el 30 de diciembre de 2026
  # todavía tiene 2 años: 2.640 + 3.080 = 5.720 euros.
  definition result.accrual_date equals |2026-12-30|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $5,720
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_07_Frontera_31_Diciembre_Cumple:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_07_Frontera_31_Diciembre_Cumple:
  # Clase `boundary_dates`: el mismo nacimiento, un día después —31 de diciembre
  # de 2026—, ya son 3 años y el aumento desaparece.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $2,640
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_08_Frontera_28_Febrero_Vespera:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_08_Frontera_28_Febrero_Vespera:
  # Clase `boundary_dates`: nacido el 28 de febrero, un día antes de su tercer
  # cumpleaños siguen siendo 2 años.
  definition result.accrual_date equals |2026-02-27|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2023-02-28| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $5,720
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_09_Frontera_28_Febrero_Cumple:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_09_Frontera_28_Febrero_Cumple:
  # Clase `boundary_dates`: el día de su tercer cumpleaños ya son 3 años.
  definition result.accrual_date equals |2026-02-28|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2023-02-28| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $2,640
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_10_Frontera_29_Febrero_Vespera:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_10_Frontera_29_Febrero_Vespera:
  # Clase `boundary_dates`: nacido el 29 de febrero de 2024, el 27 de febrero de
  # 2027 tiene 2 años.
  definition result.accrual_date equals |2027-02-27|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $5,720
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_11_Frontera_29_Febrero_Aniversario:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_11_Frontera_29_Febrero_Aniversario:
  # Clase `boundary_dates`: el aniversario de un nacido el 29 de febrero se
  # recorta al 28 en los años no bisiestos (`Fiscal_types.CompletedAge`), así
  # que el 28 de febrero de 2027 ya son 3 años y no hay aumento.
  definition result.accrual_date equals |2027-02-28|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $2,640
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_12_Dos_Descendientes:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_12_Dos_Descendientes:
  # Arts. 2 ter.1: 2.640 + 2.970 = 5.610 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $5,610
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_13_Tres_Descendientes:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_13_Tres_Descendientes:
  # Art. 2 ter.1: 2.640 + 2.970 + 4.400 = 10.010 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2010-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2013-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $10,010
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_14_Cuatro_Descendientes:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_14_Cuatro_Descendientes:
  # Art. 2 ter.1: 2.640 + 2.970 + 4.400 + 4.950 = 14.960 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2005-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2008-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2015-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $14,960
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_15_Cinco_Descendientes:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_15_Cinco_Descendientes:
  # Art. 2 ter.1, «cuarto y siguientes»: 14.960 + 4.950 = 19.910 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2003-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2006-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2009-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2015-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $19,910
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_16_Segundo_Menor_De_Tres:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_16_Segundo_Menor_De_Tres:
  # Art. 2 ter.2 sobre el ordinal segundo: 2.640 + (2.970 + 3.080) = 8.690 euros.
  # El aumento se suma a la cuantía del ordinal que ocupa el menor.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $8,690
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_17_Cuatro_Con_Dos_Aumentos:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_17_Cuatro_Con_Dos_Aumentos:
  # Arts. 2 ter.1 y 2 ter.2: 2.640 + 2.970 + (4.400 + 3.080) + (4.950 + 3.080) =
  # 21.120 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2005-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2008-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2025-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $21,120
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_18_Adopcion_Sin_Menor_De_Tres:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_18_Adopcion_Sin_Menor_De_Tres:
  # Art. 2 ter.2, párrafo segundo, y ADR 004 §5: con independencia de la edad del
  # menor, en el período de la inscripción y los dos siguientes el aumento se
  # practica igualmente: 2.640 + 3.080 = 5.720 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $5,720
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_19_Dos_Adopciones:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_19_Dos_Adopciones:
  # Art. 2 ter.2, párrafo segundo: 2.640 + 3.080 + 2.970 + 3.080 = 11.770 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $11,770
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_20_Fallecido_Menor_De_Tres:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_20_Fallecido_Menor_De_Tres:
  # Art. 61.4.ª LIRPF y ADR 004 §4: por el descendiente fallecido la cuantía es de
  # 2.400 euros anuales y sustituye a la del art. 2 ter, también al aumento del
  # apartado 2, aunque el menor tuviera menos de tres años al morir.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-01| -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $2,400
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_21_Fallecido_Y_Uno_Vivo:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_21_Fallecido_Y_Uno_Vivo:
  # Art. 61.4.ª: el fallecido ocupa el ordinal primero con 2.400 euros y el
  # segundo —vivo y de 8 años— computa por 2.970: 5.370 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-01| -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 } ]
  assertion result.regional_descendants_allowance = $5,370
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_22_Prorrateo_Dos_Cotitulares:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_22_Prorrateo_Dos_Cotitulares:
  # Art. 61.1.ª: 5.610 / 2 = 2.805 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 } ]
  assertion result.regional_descendants_allowance = $2,805
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_23_Prorrateo_Redondeo_Unico:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_23_Prorrateo_Redondeo_Unico:
  # Art. 61.1.ª y ADR 003 §3.d.1: 14.960 / 4 = 3.740 euros exactos. Si cada cuota
  # se redondeara antes de sumar, 2.970/4 = 742,50 se iría a 743 y 4.950/4 =
  # 1.237,50 a 1.238, y la suma daría 3.741,00 euros.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2005-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2008-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2015-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 } ]
  assertion result.regional_descendants_allowance = $3,740
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_24_Prorrateo_Fraccion_De_Centimo:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_24_Prorrateo_Fraccion_De_Centimo:
  # Art. 61.1.ª: (2.640 + 2.970) / 16 = 350,625 euros, que se redondea una sola
  # vez al final (mitad al alza): 350,63.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 16 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 16 } ]
  assertion result.regional_descendants_allowance = $350.63
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_25_Prorrateo_Del_Aumento:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_25_Prorrateo_Del_Aumento:
  # Arts. 2 ter.2 y 61.1.ª: (2.640 + 3.080) / 3 = 1.906,666… euros, redondeado una
  # sola vez: 1.906,67.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 } ]
  assertion result.regional_descendants_allowance = $1,906.67
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_26_Divisor_Cero:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_26_Divisor_Cero:
  # Clase `zero_divisor` y ADR 003 §4.4: un `taxpayers_sharing_minimum` a 0 está
  # fuera de contrato y el módulo lo acota a 1, así que el mínimo es el íntegro.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 } ]
  assertion result.regional_descendants_allowance = $2,640
```

```catala
#[test]
declaration scope Test_W2AS03_Coder_27_Divisor_Negativo:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_W2AS03_Coder_27_Divisor_Negativo:
  # Clase `zero_divisor`: un `taxpayers_sharing_minimum` negativo tampoco divide:
  # `Integer.max` lo lleva a 1 y el mínimo es el íntegro.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [ Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: -2 } ]
  assertion result.regional_descendants_allowance = $5,720
```
