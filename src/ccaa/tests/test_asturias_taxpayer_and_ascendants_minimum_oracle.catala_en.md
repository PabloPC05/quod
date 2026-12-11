> Using Asturias_taxpayer_and_ascendants_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-AS-02 Mínimo del contribuyente y mínimo por ascendientes (arts. 2 bis y 2 quater)

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §5.2). Fuentes:

1. Asturias: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (BOE-A-2015-945, commit
   `f5bc52e42410dd553485148208fe2b952c8d15cc`), artículos 2 bis (líneas 195-201) y 2 quater
   (líneas 223-231).
2. LIRPF: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764), artículo 61,
   normas 1.ª a 5.ª (líneas 2204-2229).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`7e15f78b867b228fd1878c3601262ac6989ec97d29510ebcc02f4039083eeb34`.

## Cuentas de partida (cita literal y aritmética a mano)

Art. 2 bis: «1. El mínimo del contribuyente será, con carácter general, de 6.105 euros anuales.
2. Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.265 euros
anuales. Si la edad es superior a 75 años, el mínimo se aumentará **adicionalmente** en 1.540 euros
anuales.»

Art. 2 quater: «1. El mínimo por ascendientes será de 1.265 euros anuales, por cada uno de ellos
mayor de 65 años o con discapacidad cualquiera que sea su edad que conviva con el contribuyente y no
tenga rentas anuales, excluidas las exentas, superiores a 8.000 euros. […] 2. Cuando el ascendiente
sea mayor de 75 años, el mínimo a que se refiere el apartado 1 anterior se aumentará en 1.540 euros
anuales.»

| Concepto | Cálculo | Importe |
| :--- | :--- | ---: |
| Contribuyente, hasta 64 años | 6.105,00 | $6,105.00 |
| Contribuyente, de 65 a 74 años | 6.105,00 + 1.265,00 | $7,370.00 |
| Contribuyente, 75 o más años | 6.105,00 + 1.265,00 + 1.540,00 | $8,910.00 |
| Ascendiente hasta 74 años | 1.265,00 | $1,265.00 |
| Ascendiente de 75 o más años | 1.265,00 + 1.540,00 | $2,805.00 |
| Ascendiente fallecido (art. 61.4.ª) | 1.150,00 | $1,150.00 |

Los dos artículos son **nuevos** y las cuantías asturianas no coinciden con las estatales (5.550,
1.150 y 1.400 en los arts. 57 y 59 LIRPF): 6.105, 1.265 y 1.540 son los importes que manda el texto
fijado, y son los que se comprueban. La palabra «adicionalmente» del art. 2 bis.2 hace acumulativo
el aumento de 75 sobre el de 65: el tercer tramo arrastra los dos incrementos (8.910,00 y no
7.650,00).

## Convenciones aplicadas (todas de ADR aceptados, ninguna deducida del módulo)

- «edad superior a 65/75 años» (art. 2 bis.2) y «mayor de 65/75 años» (art. 2 quater.1 y .2) son
  `completed_age >= N` (ADR 002, integrado en ADR 003 §1.1 y §1.3): el año **exacto** cumple, y el
  día anterior al aniversario todavía no. Por eso cada umbral de edad se prueba en `u-1`, `u` y
  `u+1` años cumplidos, más el día anterior y el mismo día del aniversario.
- La edad se computa a la fecha de devengo (art. 61.3.ª LIRPF: «la situación existente en la fecha
  de devengo del Impuesto»), y los aniversarios que no existen en el año de referencia se recortan
  al último día del mes (`Fiscal_types.CompletedAge`, ADR 003 §2.2): quien nace el 29 de febrero
  cumple el 28 de febrero en los años no bisiestos.
- Los umbrales en dinero de este ticket ($6,105.00, $1,265.00, $1,540.00 y $1,150.00) son
  **cuantías legales, no umbrales de entrada**: la ley no condiciona ningún resultado a superarlos,
  así que no tienen `u-0.01` que probar. La prueba de que no se confunden entre sí es que cada
  escenario aísla una sola condición y los tres resultados del contribuyente (6.105,00, 7.370,00 y
  8.910,00) y los tres del ascendiente (1.265,00, 2.805,00 y 1.150,00) son importes distintos que
  ninguna suma parcial reproduce.
- El prorrateo del art. 61.1.ª se arrastra en `decimal` y se convierte a `money` **una sola vez**,
  sobre la suma de las cuotas de todos los ascendientes (ADR 003 §3.c.1 y §3.d.1; la
  `catala-metadata` lo declara así: `internal amount_per_ascendant content list of decimal`). Los
  casos con división periódica llevan escrita la cuenta de las dos cadenas y el resultado que
  descarta el redondeo por ascendiente.
- La lista `allowance_generating_ascendants` llega **ya filtrada** por el art. 2 quater.1 (edad o
  discapacidad, convivencia del art. 61.5.ª y rentas no exentas ≤ 8.000 euros) y por el art. 61.2.ª
  (declaración con rentas > 1.800 euros): es precondición del llamador declarada en la spec
  congelada y ningún escenario de este fichero prueba ese filtrado. Lo que sí se prueba es que el
  módulo **no vuelve a comprobarlo** —un ascendiente de 46 años con discapacidad, que la ley admite
  «cualquiera que sea su edad», computa igual que uno de 68— y que el divisor llega por persona.
- Ascendiente fallecido: el art. 61.4.ª LIRPF, en el texto fijado de este ticket, dice «en caso de
  fallecimiento de un descendiente o ascendiente que genere el derecho al mínimo por descendientes o
  ascendientes, la cuantía será de 2.400 euros anuales o 1.150 euros anuales por ese descendiente o
  ascendiente, respectivamente». Sustituye la cuantía del art. 2 quater —también el aumento de 1.540
  por mayor de 75— y no la del mínimo por discapacidad (ADR 004 §4; el art. 2 quater no fija cuantía
  propia para el fallecimiento). El prorrateo del art. 61.1.ª se aplica sobre esos 1.150 euros.

## Fronteras del ticket

Umbrales declarados en el backlog: **65 años** y **75 años**, ambos con la misma frontera en los dos
artículos (`>= 65` y `>= 75`, ADR 002). Cada uno se prueba en el contribuyente y en el ascendiente,
en años cumplidos (`u-1`, `u`, `u+1`) y en el día exacto del aniversario.

**Art. 2 (escala autonómica): fuera de este fichero.** La tabla del art. 2, sus límites —el límite
pertenece al tramo inferior, ADR 003 §1.2.2— y la coherencia de su columna «Cuota íntegra» son el
objeto de `W2-AS-01` (`test_asturias_scale_oracle.catala_en.md`), que ya fija el caso de control de
`$70,000.00` → `$11,377.61` (ADR 007 §5: el modelo suma los productos redondeados por tramo y no la
cuota acumulada publicada). Este ticket son los arts. 2 bis y 2 quater; duplicar aquí la escala
rompería el contrato de 1 a 3 artículos por ticket (`AGENTS.md` §5.3).

## Art. 2 bis — mínimo del contribuyente

### Cuantía general y punto cero del umbral de edad

```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_Age_0:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_Age_0:
  # Frontera inferior de la edad: nacido el mismo día del devengo, 0 años cumplidos.
  # Art. 2 bis.1: cuantía general de 6.105 euros anuales.
  definition result.taxpayer_birth_date equals |2026-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $6,105.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_Age_1:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_Age_1:
  # Un año cumplido: sigue en la cuantía general del art. 2 bis.1.
  definition result.taxpayer_birth_date equals |2025-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $6,105.00
```

### Umbral de 65 años (aumento de 1.265 euros)

```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_Age_64:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_Age_64:
  # u-1 del umbral de 65: nacido el 01-01-1962, cumple 64 el 1 de enero de 2026.
  # Sin aumento: 6.105,00.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $6,105.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_Day_Before_65:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_Day_Before_65:
  # El día antes del aniversario de los 65: devengo el 30-12-2026 y nacimiento el 31-12-1961.
  # Todavía 64 cumplidos: 6.105,00.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-30|
  assertion result.regional_taxpayer_minimum = $6,105.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_Age_65:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_Age_65:
  # u del umbral de 65: nacido el 01-01-1961, 65 cumplidos. ADR 002: el año exacto cumple.
  # 6.105,00 + 1.265,00 = 7.370,00.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_On_65th_Birthday:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_On_65th_Birthday:
  # Cumple los 65 el mismo día del devengo (31-12-2026, fin de año): el aumento ya se aplica.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_Age_66:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_Age_66:
  # u+1 del umbral de 65: el aumento no cambia por encima del umbral. 7.370,00.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $7,370.00
```

### Umbral de 75 años (aumento adicional de 1.540 euros)

```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_Age_74:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_Age_74:
  # u-1 del umbral de 75: sigue sin el aumento adicional de 1.540,00. 7.370,00.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_Day_Before_75:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_Day_Before_75:
  # El día antes de los 75: devengo el 30-12-2026, nacimiento el 31-12-1951. 74 cumplidos.
  # 6.105,00 + 1.265,00 = 7.370,00.
  definition result.taxpayer_birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-30|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_On_75th_Birthday:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_On_75th_Birthday:
  # u del umbral de 75, cumplidos el mismo día del devengo: el aumento es acumulativo
  # («adicionalmente»).
  # 6.105,00 + 1.265,00 + 1.540,00 = 8.910,00.
  definition result.taxpayer_birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $8,910.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_Age_76:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_Age_76:
  # u+1 del umbral de 75: no hay cuarto tramo, el importe se mantiene. 8.910,00.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $8,910.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_Age_100:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_Age_100:
  # Techo del recorrido: 100 años cumplidos no añaden nada sobre el tramo de 75. 8.910,00.
  definition result.taxpayer_birth_date equals |1926-06-30|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $8,910.00
```

### Clase de entrada `boundary_dates` — fin de mes y 29 de febrero

```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_Month_End_Day_Before_65:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_Month_End_Day_Before_65:
  # Nacido el 31-08-1961 (fin de mes) y devengo el 30-08-2026: 64 cumplidos. 6.105,00.
  definition result.taxpayer_birth_date equals |1961-08-31|
  definition result.accrual_date equals |2026-08-30|
  assertion result.regional_taxpayer_minimum = $6,105.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_Month_End_On_65th_Birthday:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_Month_End_On_65th_Birthday:
  # Devengo el 31-08-2026 (fin de mes): cumple 65 y aplica el aumento. 7.370,00.
  definition result.taxpayer_birth_date equals |1961-08-31|
  definition result.accrual_date equals |2026-08-31|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_29_February_Day_Before:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_29_February_Day_Before:
  # Nacido el 29-02-1960 (año bisiesto). En 2026, no bisiesto, el aniversario se recorta al
  # 28-02 (ADR 003 §2.2): el 27-02-2026 tiene 65 cumplidos, no 66. 7.370,00.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-02-27|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_29_February_On_Anniversary:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_29_February_On_Anniversary:
  # El 28-02-2026 cumple 66: el año se cumple el último día de febrero, no el 01-03. 7.370,00.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_29_February_Age_74:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_29_February_Age_74:
  # Nacido el 29-02-1952: el 28-02-2026 tiene 74 cumplidos (recorte al último día de febrero),
  # así que no aplica el aumento adicional de 75. 7.370,00.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2bis_Leap_Day_Accrual_Age_75:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_W2AS02_Oracle_Art2bis_Leap_Day_Accrual_Age_75:
  # Fecha de devengo en 29 de febrero de un año bisiesto (2028-02-29) y nacimiento el
  # 28-02-1953: 75 cumplidos en ese mismo día. 6.105,00 + 1.265,00 + 1.540,00 = 8.910,00.
  definition result.taxpayer_birth_date equals |1953-02-28|
  definition result.accrual_date equals |2028-02-29|
  assertion result.regional_taxpayer_minimum = $8,910.00
```

## Art. 2 quater — mínimo por ascendientes

### Lista vacía y lista de un solo elemento (`empty_and_singleton_list`)

```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_No_Ascendants:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_No_Ascendants:
  # Frontera inferior de la lista: ningún ascendiente con derecho al mínimo. La suma de la
  # lista vacía es 0 y no hay importe que sumar: 0,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_Singleton_Under_75:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_Singleton_Under_75:
  # Lista de un solo elemento: ascendiente de 68 años (nacido el 01-01-1958).
  # Art. 2 quater.1: 1.265,00 sin aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```

### Umbral de 65 años (art. 2 quater.1: «mayor de 65 años o con discapacidad»)

```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_Age_64:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_Age_64:
  # u-1 del umbral de 65 sin discapacidad acreditada. La lista llega filtrada por el art.
  # 2 quater.1 (precondición del llamador): este ascendiente solo entraría por el 2 quater.1 si
  # tuviera discapacidad, y el módulo no vuelve a comprobarlo; computa por la cuantía base.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1962-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_Age_65:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_Age_65:
  # u del umbral de 65 (nacido el 01-01-1961): ascendiente con derecho por edad según el
  # art. 2 quater.1 («mayor de 65 años» con 65 cumplidos, ADR 002). 1.265,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1961-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_Disability_Any_Age:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_Disability_Any_Age:
  # Art. 2 quater.1: el ascendiente con discapacidad genera el mínimo «cualquiera que sea su
  # edad». Nacido el 01-01-1980 (46 años) con grado entre el 33 % y el 65 %: 1.265,00, la misma
  # cuantía que un ascendiente de 68 años.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1980-01-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_Disability_At_Least_65_Percent_Under_75:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_Disability_At_Least_65_Percent_Under_75:
  # Grado igual o superior al 65 % a los 46 años (nacido el 01-01-1980): el art. 2 quater no
  # distingue por grado ni por edad del ascendiente, así que sigue siendo 1.265,00. El aumento de
  # 1.540,00 del apartado 2 depende de la edad, no del grado.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1980-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $7,999.99 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```

### Umbral de 75 años (art. 2 quater.2: aumento de 1.540 euros)

```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_Age_74:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_Age_74:
  # u-1 del umbral de 75: 1.265,00, sin el aumento del apartado 2.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_Day_Before_75:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_Day_Before_75:
  # El día antes de los 75 años del ascendiente: devengo el 30-12-2026 y nacimiento el
  # 31-12-1951. 74 cumplidos: 1.265,00.
  definition result.accrual_date equals |2026-12-30|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_On_75th_Birthday:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_On_75th_Birthday:
  # u del umbral de 75, cumplidos el mismo día del devengo: 1.265,00 + 1.540,00 = 2.805,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,805.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_Age_76:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_Age_76:
  # u+1 del umbral de 75: 2.805,00, sin cuarto tramo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,805.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_Two_Ascendants_Mixed:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_Two_Ascendants_Mixed:
  # «por cada uno de ellos» (art. 2 quater.1): 68 años → 1.265,00 y 78 años → 2.805,00.
  # Total 1.265,00 + 2.805,00 = 4.070,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $4,070.00
```

### Clase de entrada `boundary_dates` — 29 de febrero y fin de mes en el ascendiente

```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_29_February_Age_74:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_29_February_Age_74:
  # Nacido el 29-02-1952: en el devengo del 31-12-2026 tiene 74 cumplidos, porque el aniversario
  # se recorta al 28-02 de los años no bisiestos (ADR 003 §2.2). Sin el aumento de 75: 1.265,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_29_February_On_75th:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_29_February_On_75th:
  # Nacido el 29-02-1952 con devengo el 28-02-2027 (año no bisiesto): cumple 75 ese día porque
  # el aniversario se recorta al último día de febrero. 1.265,00 + 1.540,00 = 2.805,00.
  definition result.accrual_date equals |2027-02-28|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2027-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,805.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_Month_End_On_76th:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_Month_End_On_76th:
  # Nacido el 31-01-1950 (fin de mes) con devengo el 31-01-2026: 76 cumplidos. 2.805,00.
  definition result.accrual_date equals |2026-01-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,805.00
```

## Art. 61.1.ª LIRPF — prorrateo por persona, con un solo redondeo

```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art61_1_Sharing_Two:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art61_1_Sharing_Two:
  # Ascendiente de 68 años compartido por dos contribuyentes: 1.265,00 / 2 = 632,50 exacto.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $632.50
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art61_1_Sharing_Three:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art61_1_Sharing_Three:
  # 1.265,00 / 3 = 421,6666… → 421,67 con un solo redondeo al céntimo (ADR 003 §3.c.1).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $421.67
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art61_1_Sharing_Four_Over_75:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art61_1_Sharing_Four_Over_75:
  # El prorrateo divide «el mínimo» del ascendiente, aumento incluido (art. 61.1.ª):
  # 2.805,00 / 4 = 701,25.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 4 }]
  assertion result.regional_ascendants_allowance = $701.25
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art61_1_Sharing_Per_Person:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art61_1_Sharing_Per_Person:
  # El divisor es por persona (art. 61.1.ª, primer párrafo): un ascendiente compartido por dos
  # contribuyentes (1.265,00 / 2 = 632,50) y otro compartido por cuatro (2.805,00 / 4 = 701,25).
  # Total 632,50 + 701,25 = 1.333,75.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 4 }]
  assertion result.regional_ascendants_allowance = $1,333.75
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art61_1_Single_Final_Rounding:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art61_1_Single_Final_Rounding:
  # Dos ascendientes de 68 años, cada uno compartido por tres contribuyentes:
  #   1.265,00 / 3 = 421,66666…; dos veces = 843,33333… → 843,33 con un solo redondeo final
  #   (ADR 003 §3.c.1 y §3.d.1; la metadata declara `amount_per_ascendant` en `decimal`).
  # La cadena alternativa —redondear cada cuota a 421,67 y sumar— daría 843,34 y es la que este
  # caso descarta.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $843.33
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art61_1_Mixed_Amounts_Single_Final_Rounding:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art61_1_Mixed_Amounts_Single_Final_Rounding:
  # Tres cuotas periódicas que se suman antes de redondear:
  #   1.265,00 / 3 = 421,66666…  (ascendiente de 68 años)
  #   2.805,00 / 3 = 935,00      (ascendiente de 78 años)
  #   1.265,00 / 3 = 421,66666…  (ascendiente de 70 años)
  #   suma exacta 1.778,33333… → 1.778,33; redondeando cada cuota daría 1.778,34.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $1,778.33
```

### Clase de entrada `zero_divisor` — el divisor fuera de contrato

`taxpayers_sharing_minimum` es un entero ≥ 1 (precondición del llamador). Un cero o un negativo
está fuera de contrato y el módulo lo acota a 1 con `Integer.max` (ADR 003 §3.e.2 y la chuleta de
reglas duras del ticket), de modo que no hay división por cero, el importe no se invierte y el
ascendiente computa íntegro.

```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art61_1_Sharing_Zero_Clamped_To_One:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
  internal sharing_divisor content integer

scope Test_W2AS02_Oracle_Art61_1_Sharing_Zero_Clamped_To_One:
  # Divisor 0: se acota a 1 y el ascendiente de 68 años computa por 1.265,00.
  definition sharing_divisor equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: sharing_divisor }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art61_1_Sharing_Negative_Clamped_To_One:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
  internal sharing_divisor content integer

scope Test_W2AS02_Oracle_Art61_1_Sharing_Negative_Clamped_To_One:
  # Divisor negativo: tampoco está en el contrato; se acota a 1 y no invierte el signo.
  definition sharing_divisor equals -3
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: sharing_divisor }]
  assertion result.regional_ascendants_allowance = $1,265.00
```

### Clase de entrada `negative_money` — importes negativos literales

```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art2quater_Negative_Income_Literal:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art2quater_Negative_Income_Literal:
  # Importes negativos literales en los datos de rentas del ascendiente. El módulo no los filtra
  # (la depuración del art. 2 quater.1 y del art. 61.2.ª es del llamador), así que la cuantía no
  # cambia: 1.265,00 y nunca un importe negativo como resultado.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: -$1,265.00 -- files_declaration: true -- declaration_income: -$1.00 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```

## Art. 61.4.ª LIRPF — ascendiente fallecido (la cuantía que prevalece)

El texto fijado del art. 61.4.ª sustituye «la cuantía» del mínimo por ascendientes: 1.150 euros
anuales por ese ascendiente, sin el aumento del art. 2 quater.2 aunque hubiera cumplido 75 años
(ADR 004 §4, aplicable al mínimo autonómico mientras la ley de la comunidad no fije cuantía propia
para el fallecimiento, que no es el caso del art. 2 quater).

```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art61_4_Deceased_Over_75:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art61_4_Deceased_Over_75:
  # Nacido el 01-01-1948 y fallecido el 15-03-2026 con 78 años: 1.150,00, no 2.805,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-03-15| } -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art61_4_Deceased_Under_75:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art61_4_Deceased_Under_75:
  # Nacido el 01-01-1956 (70 años) y fallecido el 30-06-2026: 1.150,00, no 1.265,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art61_4_Deceased_Sharing_Two:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art61_4_Deceased_Sharing_Two:
  # El prorrateo del art. 61.1.ª recae sobre la cuantía del art. 61.4.ª: 1.150,00 / 2 = 575,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $575.00
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art61_4_Deceased_Sharing_Three_Single_Rounding:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art61_4_Deceased_Sharing_Three_Single_Rounding:
  # 1.150,00 / 3 = 383,3333… → 383,33 con un solo redondeo final.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $383.33
```
```catala
#[test]
declaration scope Test_W2AS02_Oracle_Art61_4_Deceased_And_Living:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_W2AS02_Oracle_Art61_4_Deceased_And_Living:
  # La excepción alcanza solo al ascendiente fallecido: 1.150,00 (fallecido a los 70) +
  # 2.805,00 (vivo de 76 años) = 3.955,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $3,955.00
```

## Resumen de los controles que fija este fichero

| Condición del texto | Casos | Valor esperado |
| :--- | :--- | ---: |
| Art. 2 bis.1, cuantía general | `Age_0`, `Age_1`, `Art2bis_Age_64`, `Day_Before_65` | $6,105.00 |
| Art. 2 bis.2, edad superior a 65 | `Age_65`, `On_65th_Birthday`, `Age_66` y los `boundary_dates` de 65 | $7,370.00 |
| Art. 2 bis.2, edad superior a 75 (adicional) | `Age_74`, `Day_Before_75`, `On_75th_Birthday`, `Age_76`, `Age_100` | $8,910.00 |
| Art. 2 quater.1, un ascendiente | `Singleton_Under_75`, `Age_65`, `Disability_*`, `29_February_Age_74` | $1,265.00 |
| Art. 2 quater.2, ascendiente mayor de 75 | `Age_74`, `Day_Before_75`, `On_75th_Birthday`, `Age_76` | $2,805.00 |
| Art. 2 quater.1, «por cada uno de ellos» | `Two_Ascendants_Mixed` | $4,070.00 |
| Art. 61.1.ª, prorrateo por persona | `Sharing_Two`, `Sharing_Three`, `Sharing_Four_Over_75`, `Sharing_Per_Person` | $632.50 / $421.67 / $701.25 / $1,333.75 |
| ADR 003 §3.d.1, un solo redondeo al sumar | `Single_Final_Rounding`, `Mixed_Amounts_Single_Final_Rounding` | $843.33 / $1,778.33 |
| Art. 61.4.ª, ascendiente fallecido | `Deceased_*` | $1,150.00 y sus prorrateos |
