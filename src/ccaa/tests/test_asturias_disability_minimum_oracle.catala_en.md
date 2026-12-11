> Using Asturias_disability_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-AS-04 Mínimo por discapacidad del contribuyente, ascendientes y descendientes (art. 2 quinquies)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado, no
desde la implementación. Fuentes:

1. Asturias: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (BOE-A-2015-945, commit
   `f5bc52e42410dd553485148208fe2b952c8d15cc`), artículo 2 quinquies completo (líneas 233 a 255).
2. LIRPF: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, artículos 59, 60 y 61 (normas comunes:
   prorrateo, exclusión por declaración y fallecimiento).

Spec congelada por el Planner (huella `53c874f6834f2f39cb80419c935a4b4d8875edd32916155887f1492c2f2fc177`).

## Texto legal del que salen las cuantías

```text
Artículo 2 quinquies. Mínimo por discapacidad.

1\. El mínimo por discapacidad será la suma del mínimo por discapacidad del contribuyente y del mínimo por discapacidad de ascendientes y descendientes.

2\. El mínimo por discapacidad del contribuyente será de 3.300 euros anuales cuando sea una persona con discapacidad y 9.900 euros anuales cuando sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.300 euros anuales cuando acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

3\. El mínimo por discapacidad de ascendientes o descendientes será de 3.300 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo a que se refieren los artículos 58 y 59 de la "Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio", que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.900 euros anuales, por cada uno de ellos que acredite un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.300 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

4\. A los efectos de este impuesto, tendrán la consideración de personas con discapacidad los contribuyentes que acrediten, en las condiciones que reglamentariamente se establezcan, un grado de discapacidad igual o superior al 33 por ciento.
```

Las cuantías se leen del propio precepto autonómico, no por remisión al art. 60 LIRPF, cuyas cifras
son 3.000 / 9.000 / 3.000: coinciden en estructura, **no** en importe, y aquí manda la norma
autonómica, que es el único texto admisible.

## Importe resultante por persona, calculado a mano

| Grado acreditado | ¿Ayuda de terceras personas o movilidad reducida? | Contribuyente (art. 2 quinquies.2) | Ascendiente o descendiente, por cada uno (art. 2 quinquies.3) |
| :--- | :---: | ---: | ---: |
| Menos del 33 % (no es persona con discapacidad) | cualquiera | 0,00 | 0,00 |
| Del 33 % al 64,99 % | no | 3.300,00 | 3.300,00 |
| Del 33 % al 64,99 % | sí | 3.300,00 + 3.300,00 = **6.600,00** | 3.300,00 + 3.300,00 = **6.600,00** |
| 65 % o más | no | 9.900,00 + 3.300,00 = **13.200,00** | 9.900,00 + 3.300,00 = **13.200,00** |
| 65 % o más | sí | **13.200,00** (el aumento no se duplica) | **13.200,00** |

Cuatro lecturas que fijan estas columnas y que el módulo tiene que respetar:

1. **9.900 sustituye a 3.300, no se suma.** El apartado 2 abre con dos cuantías alternativas de la
   misma frase —«será de 3.300 euros anuales cuando sea una persona con discapacidad y 9.900 euros
   anuales cuando sea una persona con discapacidad **y** acredite un grado … igual o superior al 65
   por ciento»—: la segunda es el supuesto más específico del mismo mínimo y lo sustituye. Sumar las
   dos daría un mínimo base de 13.200,00 y, con el aumento de asistencia, 16.500,00 para el mismo
   contribuyente del 65 %, que es justo lo que el texto no dice.
2. **El aumento de 3.300 no se duplica.** Se concede «cuando acredite necesitar ayuda de terceras
   personas **o** movilidad reducida, **o** un grado de discapacidad igual o superior al 65 por
   ciento»: son tres disparadores de **un** aumento de 3.300,00, no dos aumentos acumulables. Quien
   tiene el 65 % y además necesita ayuda cobra 13.200,00, no 16.500,00.
3. **El aumento presupone el mínimo.** «**Dicho mínimo** se aumentará» (apartados 2 y 3) remite al
   mínimo que crea el párrafo anterior; sin grado acreditado no existe persona con discapacidad
   (apartado 4) y no hay nada que aumentar. Necesitar ayuda de terceras personas sin grado
   reconocido no da derecho a 3.300,00.
4. **Por cada ascendiente o descendiente, sin prorrateo propio dentro del apartado 3.** El
   apartado 3 dice «por cada uno de ellos»; el reparto entre contribuyentes es del art. 61.1.ª LIRPF
   («su importe se prorrateará entre ellos por partes iguales»), que se aplica a los mínimos
   autonómicos por la vía del art. 56.3 LIRPF y que la spec recoge en
   `taxpayers_sharing_minimum` de `Minimo_personal.Ascendant` y `Minimo_personal.Descendant`. El
   mínimo del contribuyente sobre sí mismo **no** se prorratea nunca.

Suelo `$0` (ADR 003 §4.1): las cinco cuantías son positivas o cero y ningún sumando puede quedar por
debajo de cero, porque el módulo no resta nada.

## Umbrales del ticket: 33 % y 65 %

Los dos umbrales declarados en el backlog se comparan contra el **grado acreditado**, que no entra
como número sino como `Fiscal_types.DisabilityLevel`, con tres valores: `None` (grado inferior al
33 %), `Between33And65` (33 % a 64,99 %) y `AtLeast65` (65 % o más). Es el mismo discretizado que usa
`Minimo_personal` (nota 7: «es exactamente `Fiscal_types.DisabilityLevel` distinto de `None`»), y no
hay ninguna otra entrada numérica de grado en el contrato congelado, así que las fronteras se prueban
en el par de valores que separa cada umbral:

| Umbral | `u - 0,01` | `u` | `u + 0,01` | Casos |
| ---: | :--- | :--- | :--- | :--- |
| 33 % | 32,99 % → `None` → 0,00 | 33,00 % → `Between33And65` → 3.300,00 | 33,01 % → `Between33And65` → 3.300,00 | `..._Taxpayer_Grade_32_99`, `..._Taxpayer_Grade_33_00`, `..._Taxpayer_Grade_33_01`, `..._Singleton_Descendant_Not_Disabled` |
| 65 % | 64,99 % → `Between33And65` → 3.300,00 | 65,00 % → `AtLeast65` → 9.900,00 + 3.300,00 | 65,01 % → `AtLeast65` → 9.900,00 + 3.300,00 | `..._Taxpayer_Grade_64_99`, `..._Taxpayer_Grade_65_00`, `..._Taxpayer_Grade_65_01` |

El umbral del 33 % es el del apartado 4 («igual o superior al 33 por ciento») y el del 65 % el de los
apartados 2 y 3 («igual o superior al 65 por ciento»); en los dos, el valor exacto `u` ya devenga la
cuantía superior («igual o **superior**»), y por eso `u` y `u + 0,01` comparten resultado. `u - 0,01`
del 33 % es el extremo inferior de la escala de grados y da 0,00, que es el suelo del ADR 003 §4.1.

Los importes 3.300,00 y 9.900,00 son `fixed_amounts` del backlog, no umbrales: no hay ninguna entrada
en dinero en este `scope` contra la que compararlos (los `money` de `Ascendant` y `Descendant` son
del art. 58 y del art. 59, y llegan ya filtrados por el llamador).

## Clases de entrada del ticket

El ticket declara una sola clase, `empty_and_singleton_list`, y aquí están sus dos extremos:

- Lista vacía: `..._Taxpayer_Empty_Lists` con `allowance_generating_ascendants = []` y
  `allowance_generating_descendants = []`; el mínimo por discapacidad es solo el del contribuyente
  (art. 2 quinquies.1: «la suma del mínimo … del contribuyente y del … de ascendientes y
  descendientes», y un sumando vacío vale 0,00).
- Lista de un solo elemento: todos los casos `..._Singleton_...` llevan exactamente una persona en
  una de las dos listas.

Evidencias adicionales que el módulo tiene que **ignorar**, no casos de clase declarada:

- Un importe negativo literal en los campos del art. 58 y del art. 59 (`..._Negatives_...`): el
  apartado 3 solo mira la discapacidad y la asistencia; el filtro de rentas es del llamador, y el
  módulo no puede reabrirlo (ni para sumar ni para excluir).
- Un divisor a `0` (`..._Prorate_Divisor_Zero`): `taxpayers_sharing_minimum` es una precondición
  ≥ 1 del llamador y se acota con `Integer.max` (ADR 003 §3.e), de modo que un 0 no divide por cero
  y deja la cuantía íntegra.
- Una fecha de fin de mes (`|2026-06-30|` en `death_date`) y un 29 de febrero bisiesto
  (`|2024-02-29|` como fecha de nacimiento): este `scope` **no recibe** `accrual_date`, así que no
  computa edades ni plazos; las fechas de las estructuras no pueden cambiar el importe.

No se declaran `negative_money`, `zero_divisor` ni `boundary_dates` porque el `scope` no recibe
importes, ni fechas, ni divide por un nombre propio: las tres evidencias de arriba están para probar
que el módulo no se sale de su artículo.

## Nota sobre el art. 2 (escala autonómica), que no es de este ticket

Este ticket no modela la escala: el art. 2 es de `Asturias_scale` (W2-AS-01) y aquí no se afirma nada
sobre él. Como el cierre del ticket pide comprobar la coherencia de la columna «Cuota íntegra» del
cuadro del BOE, queda comprobada a mano sobre el texto fijado (`BOE-A-2015-945.md:172-187`), fila a
fila, sin escribir aserciones sobre un módulo ajeno: cada «Cuota íntegra» es la acumulación de los
productos anteriores, y cada «Base liquidable – Hasta euros» es la suma de los «Resto base
liquidable» anteriores.

| Base liquidable hasta | Cuota del BOE | Cálculo acumulado exacto | Resto siguiente hasta |
| ---: | ---: | :--- | ---: |
| 12.450,00 | 1.120,50 | 12.450,00 × 9,00 % = 1.120,50 | 12.450 + 5.257,20 = 17.707,20 |
| 17.707,20 | 1.751,36 | 1.120,50 + 5.257,20 × 12,00 % = 1.120,50 + 630,864 = 1.751,364 → 1.751,36 | 17.707,20 + 15.300,00 = 33.007,20 |
| 33.007,20 | 3.893,36 | 1.751,364 + 15.300,00 × 14,00 % = 1.751,364 + 2.142,00 = 3.893,364 → 3.893,36 | 33.007,20 + 20.400,00 = 53.407,20 |
| 53.407,20 | 7.810,16 | 3.893,364 + 20.400,00 × 19,20 % = 3.893,364 + 3.916,80 = 7.810,164 → 7.810,16 | 53.407,20 + 16.592,80 = 70.000,00 |
| 70.000,00 | 11.377,62 | 7.810,164 + 16.592,80 × 21,50 % = 7.810,164 + 3.567,452 = 11.377,616 → 11.377,62 | 70.000 + 20.000 = 90.000,00 |
| 90.000,00 | 15.877,62 | 11.377,616 + 20.000,00 × 22,50 % = 11.377,616 + 4.500,00 = 15.877,616 → 15.877,62 | 90.000 + 85.000 = 175.000,00 |
| 175.000,00 | 37.127,62 | 15.877,616 + 85.000,00 × 25,00 % = 15.877,616 + 21.250,00 = 37.127,616 → 37.127,62 | En adelante, 26,00 % |

Las siete filas cierran al céntimo con **un solo redondeo** del acumulado y los límites son contiguos
(«Resto base liquidable» encadena con la «Base liquidable Hasta» siguiente), de modo que el límite
pertenece al tramo inferior (ADR 003 §1.2). La divergencia de un céntimo que aparece si se suman los
productos ya redondeados tramo a tramo (11.377,61 frente a 11.377,62) está resuelta en el ADR 007 §5
a favor del cálculo por tramos de `Fiscal_math.ProgressiveScale`; ninguna magnitud de este ticket
depende de esa escala y el mínimo por discapacidad se suma en dinero, sin escala.

## Art. 2 quinquies.2 — mínimo por discapacidad del contribuyente

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Taxpayer_Grade_32_99:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Taxpayer_Grade_32_99:
  # u-0,01 del umbral del 33 %: 32,99 % no es persona con discapacidad (art. 2
  # quinquies.4: «igual o superior al 33 por ciento») → el apartado 2 no da mínimo.
  # Suelo $0 del ADR 003 §4.1.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Taxpayer_Grade_33_00:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Taxpayer_Grade_33_00:
  # u del umbral del 33 %: 33,00 % ya es persona con discapacidad y no llega al
  # 65 %, luego 3.300,00 y sin aumento (no acredita ayuda ni movilidad reducida):
  # 3.300,00 → $3,300.00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $3,300.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Taxpayer_Grade_33_01:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Taxpayer_Grade_33_01:
  # u+0,01 del umbral del 33 %: 33,01 % cae en el mismo tramo que el 33,00 %.
  # Con ayuda de terceras personas: 3.300,00 + 3.300,00 = 6.600,00 → $6,600.00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $6,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Taxpayer_Grade_64_99:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Taxpayer_Grade_64_99:
  # u-0,01 del umbral del 65 %: 64,99 % sigue en el tramo del 33 %, así que la
  # cuantía es 3.300,00 y no 9.900,00. Sin ayuda → $3,300.00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $3,300.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Taxpayer_Grade_65_00:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Taxpayer_Grade_65_00:
  # u del umbral del 65 %: 9.900,00 (el 65 % sustituye al 3.300,00, no se suma) más
  # el aumento de 3.300,00, que el apartado 2 concede también «o un grado de
  # discapacidad igual o superior al 65 por ciento» → 9.900,00 + 3.300,00 =
  # 13.200,00 → $13,200.00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $13,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Taxpayer_Grade_65_01:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Taxpayer_Grade_65_01:
  # u+0,01 del umbral del 65 %, y el caso que fija que el aumento no se duplica:
  # 65,01 % con ayuda de terceras personas sigue siendo 9.900,00 + 3.300,00 =
  # 13.200,00 (no 16.500,00) → $13,200.00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $13,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Taxpayer_No_Disability_Requires_Assistance:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Taxpayer_No_Disability_Requires_Assistance:
  # Necesitar ayuda de terceras personas sin grado acreditado no da derecho a nada:
  # el aumento recae sobre «dicho mínimo» (art. 2 quinquies.2, segundo párrafo), y
  # sin discapacidad del apartado 4 no hay mínimo que aumentar → $0.00.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Taxpayer_Empty_Lists:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Taxpayer_Empty_Lists:
  # empty_and_singleton_list, extremo vacío: sin ascendientes ni descendientes el
  # mínimo por discapacidad es solo el del contribuyente (art. 2 quinquies.1):
  # 3.300,00 + 0,00 + 0,00 = 3.300,00 → $3,300.00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $3,300.00
```

## Art. 2 quinquies.3 — mínimo por discapacidad de ascendientes y descendientes

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Singleton_Descendant_33:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Singleton_Descendant_33:
  # Un descendiente con discapacidad del 40 % que genera derecho al mínimo del art.
  # 2 ter y no necesita ayuda: 3.300,00 → $3,300.00. Contribuyente sin discapacidad.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $3,300.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Singleton_Descendant_33_With_Assistance:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Singleton_Descendant_33_With_Assistance:
  # El mismo descendiente del 40 % con movilidad reducida reconocida: 3.300,00 +
  # 3.300,00 = 6.600,00 → $6,600.00. El aumento del apartado 3 va «por cada
  # ascendiente o descendiente», no en el mínimo del contribuyente.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $6,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Singleton_Descendant_65:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Singleton_Descendant_65:
  # Descendiente con el 65 % y sin ayuda acreditada: 9.900,00 + 3.300,00 =
  # 13.200,00 → $13,200.00, porque el apartado 3 concede el aumento también por el
  # grado igual o superior al 65 por ciento.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2010-03-15| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $13,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Singleton_Descendant_Not_Disabled:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Singleton_Descendant_Not_Disabled:
  # Un descendiente de 10 años que genera derecho al mínimo del art. 2 ter pero NO
  # es persona con discapacidad (32,99 %, `None`): el apartado 3 exige «que sean
  # personas con discapacidad», así que aporta 0,00 → $0.00. La lista llega
  # filtrada por los arts. 58 y 59, que no discriminan por discapacidad.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Singleton_Ascendant_65:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Singleton_Ascendant_65:
  # Ascendiente de 80 años con el 70 %: 9.900,00 + 3.300,00 = 13.200,00 →
  # $13,200.00. Aquí NO se añaden los 1.540,00 del art. 2 quater.2 por ser mayor de
  # 75 años: ese aumento es del mínimo por ascendientes (W2-AS-02) y sumarlo otra vez
  # lo duplicaría en el total del art. 56.3.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-04-10| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $13,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Singleton_Ascendant_33_Over_75:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Singleton_Ascendant_33_Over_75:
  # Ascendiente de 90 años con el 40 % y sin ayuda: el apartado 3 da 3.300,00
  # «cualquiera que sea su edad»; los 1.540,00 del art. 2 quater.2 no entran aquí →
  # $3,300.00.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1936-01-20| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $3,300.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Singleton_Ascendant_Month_End_Death:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Singleton_Ascendant_Month_End_Death:
  # Ascendiente con el 70 % fallecido el último día de junio. El art. 61.4.ª solo
  # sustituye la cuantía del mínimo por descendientes (2.400,00) y la del mínimo por
  # ascendientes (1.150,00); el mínimo por discapacidad del art. 2 quinquies.3 no se
  # toca, así que sigue 9.900,00 + 3.300,00 = 13.200,00 → $13,200.00.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-06-30| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $13,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Singleton_Descendant_Leap_Day:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Singleton_Descendant_Leap_Day:
  # Descendiente nacido el 29 de febrero de 2024 con el 40 % y sin ayuda: el
  # apartado 3 no mira la edad («cualquiera que sea su edad») y este `scope` no
  # recibe fecha de devengo, así que el 29 de febrero no altera nada: 3.300,00 →
  # $3,300.00.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $3,300.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Two_Descendants_33_And_65:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Two_Descendants_33_And_65:
  # Dos descendientes con discapacidad, uno del 40 % sin ayuda y otro del 70 %:
  # 3.300,00 + (9.900,00 + 3.300,00) = 3.300,00 + 13.200,00 = 16.500,00 →
  # $16,500.00. El apartado 3 es «por cada uno de ellos».
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-09-30| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $16,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Descendant_And_Ascendant:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Descendant_And_Ascendant:
  # Una lista de cada: descendiente del 40 % sin ayuda (3.300,00) y ascendiente del
  # 70 % (13.200,00) → 16.500,00 → $16,500.00. Prueba que las dos listas se suman y
  # que un descendiente y un ascendiente valen lo mismo con el mismo grado.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-06-30| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $16,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Negatives_Do_Not_Reopen_Artificial_Thresholds:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Negatives_Do_Not_Reopen_Artificial_Thresholds:
  # Evidencia de importe negativo literal en los campos del art. 59 (rentas del
  # ascendiente): el apartado 3 no los consulta —el filtro de 8.000 y 1.800 euros es
  # del llamador y de `Minimo_personal`—, así que un ascendiente del 40 % sin ayuda
  # sigue aportando 3.300,00 → $3,300.00, ni excluido ni incrementado.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-02-28| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: -$1,000.00 -- files_declaration: false -- declaration_income: -$500.00 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $3,300.00
```

## Art. 2 quinquies.1 — la suma del mínimo del contribuyente y el de ascendientes y descendientes

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Sum_Taxpayer_65_And_Descendant_65:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Sum_Taxpayer_65_And_Descendant_65:
  # Contribuyente del 70 % sin ayuda (13.200,00) más un descendiente del 65 %
  # (13.200,00): el apartado 1 manda sumar los dos mínimos → 26.400,00 →
  # $26,400.00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2010-03-15| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $26,400.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Sum_Taxpayer_65_And_Descendant_33:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Sum_Taxpayer_65_And_Descendant_33:
  # Contribuyente del 70 % con ayuda de terceras personas (13.200,00) más un
  # descendiente del 40 % con ayuda (3.300,00 + 3.300,00 = 6.600,00): 19.800,00 →
  # $19,800.00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $19,800.00
```

## Art. 61.1.ª LIRPF — prorrateo entre los contribuyentes con derecho a la misma persona

El art. 61.1.ª («Cuando dos o más contribuyentes tengan derecho a la aplicación del mínimo por
descendientes, ascendientes o discapacidad, respecto de los mismos ascendientes o descendientes, su
importe se prorrateará entre ellos por partes iguales») alcanza a este mínimo, y la spec lo recoge en
`taxpayers_sharing_minimum` de cada persona. Los divisores elegidos (2, 3 y 4) dividen las cuantías
**exactas**: 13.200,00 / 2 = 6.600,00; 3.300,00 / 3 = 1.100,00; 13.200,00 / 4 = 3.300,00. Así la
aserción no depende de ninguna regla de redondeo (ADR 003 §3.d): el cociente ya tiene dos decimales.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Prorate_Descendant_65_Two_Taxpayers:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Prorate_Descendant_65_Two_Taxpayers:
  # Descendiente del 70 % compartido por dos contribuyentes: 13.200,00 / 2 =
  # 6.600,00 → $6,600.00 (art. 61.1.ª, partes iguales).
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2010-03-15| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_disability_allowance = $6,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Prorate_Descendant_33_Three_Taxpayers:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Prorate_Descendant_33_Three_Taxpayers:
  # Descendiente del 40 % sin ayuda compartido por tres contribuyentes:
  # 3.300,00 / 3 = 1.100,00 → $1,100.00.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_disability_allowance = $1,100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Prorate_Ascendant_65_Four_Taxpayers:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Prorate_Ascendant_65_Four_Taxpayers:
  # Ascendiente del 70 % con el mínimo compartido por cuatro contribuyentes:
  # 13.200,00 / 4 = 3.300,00 → $3,300.00. El prorrateo es por persona, y el número
  # lo trae el llamador en el campo del art. 61.1.ª.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-06-30| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 4 }]
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $3,300.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Prorate_Taxpayer_Not_Divided:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Prorate_Taxpayer_Not_Divided:
  # El mínimo del contribuyente sobre sí mismo no se prorratea nunca: 13.200,00
  # íntegros más el descendiente del 70 % compartido por dos (6.600,00) = 19.800,00
  # → $19,800.00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2010-03-15| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_disability_allowance = $19,800.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS04_Prorate_Divisor_Zero:
  output result scope Asturias_disability_minimum.AsturiasDisabilityMinimum
scope Test_Oracle_Asturias_W2AS04_Prorate_Divisor_Zero:
  # Un `taxpayers_sharing_minimum` a 0 está fuera de la precondición (entero ≥ 1) y
  # se acota a 1 con `Integer.max` (ADR 003 §3.e): 3.300,00 / max(0, 1) = 3.300,00
  # → $3,300.00, sin división por cero y sin devolver un importe inventado.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_disability_allowance = $3,300.00
```

## Cadena de excepciones del precepto

El art. 2 quinquies no tiene excepciones entre apartados, sino **cuantías que prevalecen** dentro del
mismo mínimo, y cada una está probada arriba:

| Cuantía que prevalece | Sobre | Caso que la fija |
| :--- | :--- | :--- |
| 9.900,00 del grado ≥ 65 % (apartados 2 y 3) | 3.300,00 del grado ≥ 33 % | `..._Taxpayer_Grade_65_00`, `..._Singleton_Descendant_65` |
| 3.300,00 del grado ≥ 33 % | 0,00 de quien no es persona con discapacidad | `..._Taxpayer_Grade_33_00`, `..._Singleton_Descendant_Not_Disabled` |
| 3.300,00 de ayuda o movilidad reducida (apartados 2 y 3) | el mismo mínimo sin aumento | `..._Taxpayer_Grade_33_01`, `..._Singleton_Descendant_33_With_Assistance` |
| 0,00 sin grado acreditado | el aumento de 3.300,00 | `..._Taxpayer_No_Disability_Requires_Assistance` |

No hay ninguna otra regla del texto fijado que sustituya un importe de este artículo: el art. 2
quinquies.4 solo define quién es persona con discapacidad y el art. 61.4.ª LIRPF no alcanza al mínimo
por discapacidad (`..._Singleton_Ascendant_Month_End_Death`).
