> Using LaRioja_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Coder) — W2-LR-02 Mínimo personal y familiar autonómico: el incremento del 10 % del mínimo por discapacidad de descendientes (art. 31 bis)

Los umbrales del ticket son **porcentajes de grado de discapacidad** (33 % y 65 %), no importes que
se comparen con una entrada: las cuantías del art. 31 bis son sumandos fijos de 3.300 y 9.900 euros y
el aumento del art. 60.2, párrafo segundo, de 3.000 euros. El 33 % y el 65 % son los dos cortes de
`Fiscal_types.DisabilityLevel` (art. 60.3 LIRPF), así que cada umbral se prueba con la rama que queda
por debajo, la que lo cumple y la inmediatamente superior:

- por debajo del 33 %: `None` (`u - 0.01`), que no es persona con discapacidad y no genera cuantía;
- 33 %: `Between33And65` (`u`), 3.300 euros anuales;
- 65 %: `AtLeast65` (`u`), 9.900 euros anuales, y el punto `u + 0.01` se cubre con la rama que ya no
  existe: el art. 31 bis no publica ninguna cuantía por encima del grado del 65 %.

Cada cuantía se afirma con el valor exacto que publica el BOE: 3.300 euros (art. 31 bis, primer
importe), 9.900 euros (art. 31 bis, grado igual o superior al 65 %) y 3.000 euros (art. 60.2, párrafo
segundo, que el art. 31 bis declara no modificado). El 10 % del art. 31 bis se aplica a las cuantías
del art. 60.2 y **no** al aumento por gastos de asistencia: el descendiente con ayuda de terceras
personas suma 6.300 (3.300 + 3.000) y el del grado del 65 % 12.900 (9.900 + 3.000).

Este ticket no declara ningún umbral en dinero, de modo que la regla de `$0` se prueba en sus dos
únicos puntos posibles: la lista vacía y el descendiente con derecho al mínimo del art. 58 pero sin
grado acreditado, que valen $0,00. Un punto `$0.01` exigiría un umbral en dinero que el art. 31 bis no
tiene.

Clases de entrada obligatorias del ticket:

- `empty_and_singleton_list`: lista vacía de descendientes y listas de un solo descendiente de cada
  rama de `DisabilityLevel`.
- `zero_divisor`: `taxpayers_sharing_minimum = 0` es un valor fuera de contrato (la precondición del
  `scope` es entero ≥ 1) y la protección `Integer.max of (n, 1)` lo convierte en un divisor 1.
- `boundary_dates`: la fecha de devengo del art. 61.3.ª en fin de año (|2026-12-31|) y en el 29 de
  febrero de un año bisiesto (|2024-02-29|), que es donde se rompen los cómputos de plazos
  (ADR 003, divergencia D-2).

Casos propios de este artículo: el descendiente sin discapacidad, que conserva su posición en la
lista y aporta $0,00 (art. 60.2: «que sean personas con discapacidad»); la concurrencia de las dos
causas del aumento del art. 60.2, párrafo segundo (ayuda de terceras personas o movilidad reducida y
grado igual o superior al 65 %), que no duplican los 3.000 euros; y el redondeo único de ADR 003
§3.d.1, que se contrasta con dos descendientes cuyas partes no son exactas al céntimo.

## Artículo 31 bis. Cuantía por descendiente con discapacidad

```catala
#[test]
declaration scope Test_W2LR02_Lista_Vacia_Sin_Descendientes:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_W2LR02_Lista_Vacia_Sin_Descendientes:
  # Extremo inferior del recorrido: sin descendientes que generen derecho no hay mínimo por
  # discapacidad de descendientes (art. 31 bis y art. 60.2 LIRPF).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_disability_allowance = $0.00
```

```catala
#[test]
declaration scope Test_W2LR02_Descendiente_Sin_Discapacidad:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_W2LR02_Descendiente_Sin_Discapacidad:
  # `u - 0.01` del umbral 33 %: un descendiente con derecho al mínimo del art. 58 LIRPF pero sin
  # grado acreditado no es persona con discapacidad (art. 60.3) y el art. 60.2 solo concede la
  # cuantía a los que lo son. Aporta $0,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2012-04-10| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $0.00
```

```catala
#[test]
declaration scope Test_W2LR02_Descendiente_33_Sin_Asistencia:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_W2LR02_Descendiente_33_Sin_Asistencia:
  # `u` del umbral 33 %: grado acreditado entre el 33 % y el 65 %, sin ayuda de terceras personas
  # ni movilidad reducida. Solo la cuantía del art. 31 bis: 3.300,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2009-07-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $3,300.00
```

```catala
#[test]
declaration scope Test_W2LR02_Descendiente_33_Con_Asistencia:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_W2LR02_Descendiente_33_Con_Asistencia:
  # Art. 31 bis, párrafo tercero, y art. 60.2, párrafo segundo, LIRPF: el aumento «en concepto de
  # gastos de asistencia» no se modifica, así que 3.300,00 + 3.000,00 = 6.300,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2009-07-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $6,300.00
```

```catala
#[test]
declaration scope Test_W2LR02_Descendiente_65_Sin_Asistencia:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_W2LR02_Descendiente_65_Sin_Asistencia:
  # `u` del umbral 65 %: grado igual o superior al 65 %. El art. 31 bis fija 9.900,00, cuantía que
  # sustituye a la de 3.300,00 —no se suma a ella— y que el art. 60.2, párrafo segundo, aumenta en
  # 3.000,00 porque el grado del 65 % concede el aumento por sí solo: 12.900,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2008-02-15| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $12,900.00
```

```catala
#[test]
declaration scope Test_W2LR02_Descendiente_65_Con_Asistencia:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_W2LR02_Descendiente_65_Con_Asistencia:
  # Las dos causas del aumento del art. 60.2, párrafo segundo, concurren sobre la misma cuantía
  # (ayuda de terceras personas o movilidad reducida, y grado igual o superior al 65 %). El aumento
  # se cuenta una sola vez: 9.900,00 + 3.000,00 = 12.900,00, el mismo resultado que sin la ayuda.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2008-02-15| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $12,900.00
```

```catala
#[test]
declaration scope Test_W2LR02_Prorrateo_Redondeo_Unico:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_W2LR02_Prorrateo_Redondeo_Unico:
  # Art. 61.1.ª LIRPF y ADR 003 §3.d.1: dos descendientes con un grado igual o superior al 65 %
  # compartidos por siete contribuyentes con derecho. Cada cuantía es 9.900,00 + 3.000,00 =
  # 12.900,00 y su parte 1.842,857142…; la suma exacta 3.685,714285… se redondea una sola vez y da
  # 3.685,71. Redondeando cada parte por separado saldría 1.842,86 + 1.842,86 = 3.685,72; el céntimo
  # distingue las dos cadenas.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2009-07-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 };
    Minimo_personal.Descendant { -- descendant_birth_date: |2008-02-15| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  assertion result.regional_descendants_disability_allowance = $3,685.71
```

```catala
#[test]
declaration scope Test_W2LR02_Dos_Descendientes_Un_Contribuyente:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_W2LR02_Dos_Descendientes_Un_Contribuyente:
  # Art. 60.2 LIRPF: la cuantía es «por cada uno de los descendientes», de modo que dos personas con
  # discapacidad del 33 % y del 65 % suman dos cuantías del art. 31 bis con sus dos aumentos:
  # (3.300,00 + 3.000,00) + (9.900,00 + 3.000,00) = 6.300,00 + 12.900,00 = 19.200,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2009-07-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
    Minimo_personal.Descendant { -- descendant_birth_date: |2008-02-15| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $19,200.00
```

```catala
#[test]
declaration scope Test_W2LR02_Divisor_Cero_Protegido:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_W2LR02_Divisor_Cero_Protegido:
  # Clase `zero_divisor`: `taxpayers_sharing_minimum = 0` está fuera de contrato (la precondición
  # del `scope` es un entero ≥ 1) y `Integer.max of (n, 1)` lo convierte en un divisor 1, de modo
  # que la única persona con derecho recibe la cuantía íntegra de 3.300,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2009-07-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_descendants_disability_allowance = $3,300.00
```

```catala
#[test]
declaration scope Test_W2LR02_Devengo_29_Febrero:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_W2LR02_Devengo_29_Febrero:
  # Clase `boundary_dates`: la fecha de devengo del art. 61.3.ª es el 29 de febrero de un año
  # bisiesto. El art. 31 bis no depende de la edad ni del momento del fallecimiento —la lista llega
  # depurada—, así que la cuantía es la misma que a 31 de diciembre: 9.900,00 + 3.000,00.
  definition result.accrual_date equals |2024-02-29|
  definition result.allowance_generating_descendants equals [
    Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $12,900.00
```

## Artículo 56.3 LIRPF. Cierre del mínimo personal y familiar autonómico

```catala
#[test]
declaration scope Test_W2LR02_Cierre_Sustituye_El_Estatal:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_W2LR02_Cierre_Sustituye_El_Estatal:
  # Art. 56.3 LIRPF y art. 31 bis: el mínimo riojano es el estatal menos el mínimo estatal por
  # discapacidad de descendientes más el de este módulo. Con un descendiente con discapacidad del
  # 33 % y sin gastos de asistencia, el estatal suma 5.550,00 + 3.000,00 = 8.550,00 y el mínimo por
  # discapacidad de descendientes pasa de 3.000,00 a 3.300,00: 8.550,00 - 3.000,00 + 3.300,00 =
  # 8.850,00.
  definition result.state_personal_and_family_allowance equals $8,550.00
  definition result.state_descendants_disability_allowance equals $3,000.00
  definition result.regional_descendants_disability_allowance equals $3,300.00
  assertion result.regional_personal_and_family_allowance = $8,850.00
```

```catala
#[test]
declaration scope Test_W2LR02_Cierre_Descendiente_65:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_W2LR02_Cierre_Descendiente_65:
  # Art. 60.2 LIRPF con el grado del 65 %: el estatal aporta 9.000,00 + 3.000,00 = 12.000,00 por el
  # descendiente y el art. 31 bis 9.900,00 + 3.000,00 = 12.900,00. El mínimo estatal total es
  # 5.550,00 + 12.000,00 = 17.550,00 y el riojano 17.550,00 - 12.000,00 + 12.900,00 = 18.450,00.
  definition result.state_personal_and_family_allowance equals $17,550.00
  definition result.state_descendants_disability_allowance equals $12,000.00
  definition result.regional_descendants_disability_allowance equals $12,900.00
  assertion result.regional_personal_and_family_allowance = $18,450.00
```

```catala
#[test]
declaration scope Test_W2LR02_Cierre_Sin_Discapacidad_De_Descendientes:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_W2LR02_Cierre_Sin_Discapacidad_De_Descendientes:
  # Sin descendientes con discapacidad, el art. 31 bis no cambia nada y el mínimo autonómico es el
  # estatal: 5.550,00 - 0,00 + 0,00. El suelo en $0 de ADR 003 §4.1 no interviene (decisión 8: no es
  # una deducción en cuota).
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.state_descendants_disability_allowance equals $0.00
  definition result.regional_descendants_disability_allowance equals $0.00
  assertion result.regional_personal_and_family_allowance = $5,550.00
```

```catala
#[test]
declaration scope Test_W2LR02_Cierre_Todo_Cero:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_W2LR02_Cierre_Todo_Cero:
  # Punto `$0` del cierre: sin mínimos y sin discapacidad de descendientes, el resultado es 0,00.
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.state_descendants_disability_allowance equals $0.00
  definition result.regional_descendants_disability_allowance equals $0.00
  assertion result.regional_personal_and_family_allowance = $0.00
```
