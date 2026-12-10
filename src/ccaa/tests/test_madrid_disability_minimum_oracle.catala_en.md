> Using Madrid_disability_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-M-04 Mínimo por discapacidad del contribuyente, ascendientes y descendientes (art. 2 quater)

Oracle ciego: todos los valores esperados de este fichero están deducidos a mano del texto fijado de
la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, commit
`3541f55f01fc55603cde3709eb2757139a51af09`), sin ejecutar el módulo. No se ha leído el código del
Coder ni sus tests.

## Cuentas de partida

Texto del artículo (cita literal):

- Art. 2 quater, párrafo primero: «Para el cálculo del gravamen autonómico de la Comunidad de Madrid
  se aplicarán los siguientes importes de mínimo por discapacidad **en sustitución de los
  establecidos en el artículo 60** de la Ley 35/2006, de 28 de noviembre».
- Art. 2 quater a): «El mínimo por discapacidad del contribuyente será de 3.219,81 euros anuales
  cuando sea una persona con discapacidad y 9.659,44 euros anuales cuando sea una persona con
  discapacidad y acredite un grado de discapacidad igual o superior al 65 por ciento».
- Art. 2 quater b): «Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.219,81
  euros anuales cuando acredite necesitar ayuda de terceras personas o movilidad reducida, o un
  grado de discapacidad igual o superior al 65 por ciento».
- Art. 2 quater c): «El mínimo por discapacidad de ascendientes o descendientes será de 3.219,81
  euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación
  del mínimo a que se refieren los artículos 58 y 59 de la Ley 35/2006 … que sean personas con
  discapacidad, cualquiera que sea su edad. El mínimo será de 9.659,44 euros anuales, por cada uno de
  ellos que acrediten un grado de discapacidad igual o superior al 65 por ciento».
- Art. 2 quater d): «Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.219,81
  euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras
  personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento».

Aritmética a mano (A = 3.219,81; B = 9.659,44; I = 3.219,81):

| Concepto | Cálculo | Importe |
| :--- | :--- | ---: |
| Contribuyente con grado del 33 % al 64 %, sin asistencia | A | $3,219.81 |
| Contribuyente con grado del 33 % al 64 %, con asistencia | A + I | $6,439.62 |
| Contribuyente con grado igual o superior al 65 % | B + I | $12,879.25 |
| Por cada relativo con grado del 33 % al 64 %, sin asistencia | A | $3,219.81 |
| Por cada relativo con grado del 33 % al 64 %, con asistencia | A + I | $6,439.62 |
| Por cada relativo con grado igual o superior al 65 % | B + I | $12,879.25 |
| Relativo sin discapacidad (sin mínimo por discapacidad) | — | $0 |

Convenciones aplicadas, todas de ADR ya aceptados:

- Las cuantías autonómicas **sustituyen** las del art. 60 LIRPF (3.000 y 9.000 euros), no se suman:
  el contribuyente con grado del 33 % computa $3,219.81 y no $3,219.81 + $3,000. Igual con $9,659.44
  frente a $9,659.44 + $9,000.
- El aumento del apartado b) y el del d) son **una sola** adición: la condición es disyuntiva («ayuda
  de terceras personas o movilidad reducida, **o** un grado … igual o superior al 65 por ciento»), de
  modo que un grado del 65 % ya lo devenga sin el booleano de asistencia y, cuando concurren los dos,
  no se cobra dos veces (ADR 003 §4.3).
- El prorrateo del art. 61.1.ª («su importe se prorrateará entre ellos por partes iguales») se arrastra
  en `decimal` y se convierte a `money` una sola vez, al final (ADR 003 §3.d.1). Por eso los casos con
  dos o más relativos calculan la suma de fracciones y redondean el total, no cada fracción: dos
  relativos con grado del 65 % compartidos por tres contribuyentes son 2 × 9.659,44 / 3 =
  6.439,626666… → $8,586.17, y no $4,293.08 × 2 = $8,586.16.
- El prorrateo es **por persona** y solo alcanza a los mínimos de ascendientes y descendientes: el
  art. 61.1.ª divide el importe «respecto de los mismos ascendientes o descendientes», de modo que el
  mínimo propio del contribuyente no se reparte. Por eso la `catala-metadata` no declara ningún
  contador de contribuyentes para el tramo del contribuyente.
- Los tipos del 33 % y del 65 % no son un porcentaje de entrada sino el constructor del enumerado
  `Fiscal_types.DisabilityLevel` (`None` / `Between33And65` / `AtLeast65`): la frontera del 33 % se
  prueba en `None` frente a `Between33And65` (art. 60.3 LIRPF: «igual o superior al 33 por ciento») y
  la del 65 % en `Between33And65` frente a `AtLeast65`.
- La lista de descendientes y la de ascendientes llegan ya depuradas por `Minimo_personal`
  (arts. 58.1, 59.1, 61.1.ª párrafo segundo, 61.2.ª y 61.5.ª). Este scope no vuelve a filtrar: aplica
  las cuantías autonómicas, el prorrateo del art. 61.1.ª y nada más. Ningún escenario de este fichero
  prueba ese filtrado.

## Fronteras de los importes del ticket ($3,219.81, $9,659.44, 33 % y 65 %)

Los dos importes del ticket son **cuantías legales, no umbrales de entrada**: ningún dato de entrada
toma el valor `u-0.01`, `u` ni `u+0.01`, porque la ley no condiciona ningún resultado a superarlos.
La evidencia de que el módulo usa el literal del BOE y no una cuantía derivada se construye de tres
maneras, todas discriminantes al céntimo:

1. **9.659,44 no es 3 × 3.219,81.** El producto da 9.659,43, un céntimo por debajo. El caso del
   contribuyente con grado del 65 % espera $9,659.44 y el de tres descendientes con grado del 65 %
   espera 3 × 12.879,25 = $38,637.75; derivar 9.659,44 del producto daría $38,637.72, tres céntimos
   menos.
2. **El prorrateo fija el céntimo.** 3.219,81 / 7 = 459,972857… → $459.97 (no $459.98 ni $459.97
   redondeado dos veces) y 12.879,25 / 4 = 3.219,8125 → $3,219.81 (no $3,219.82).
3. **Los porcentajes del 33 % y del 65 %** se recorren en los tres constructores del enumerado, que es
   la única representación de esos umbrales que admite la `catala-metadata` congelada.

Los demás umbrales en dinero que el artículo pone en juego —1.800 y 8.000 euros de rentas de los
arts. 61.2.ª y 61.1.ª párrafo segundo— se recorren en `u-0.01`, `u` y `u+0.01` en la sección de rentas
depuradas: esos dos umbrales los aplica `Minimo_personal` aguas arriba y el importe esperado no cambia
en ningún punto de la frontera, que es justamente lo que se comprueba.

El artículo no tiene escala ni cuota íntegra: no hay tramos que probar en sus límites ni columna
«cuota íntegra» del BOE que contrastar. Su resultado es un importe de mínimo por discapacidad, y la
cobertura de la escala autonómica es de `W2-M-01` (`Madrid_regional_gross_tax`).

## Artículo 2 quater a) — contribuyente sin discapacidad (frontera inferior)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_a_No_Disability:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_a_No_Disability:
  # Frontera inferior: sin discapacidad del contribuyente y las dos listas vacías.
  # El art. 2 quater solo da mínimo a «una persona con discapacidad»: $0. Es además
  # el caso de empty_and_singleton_list con lista vacía por los dos lados.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $0
```

## Artículo 2 quater a) — umbral del 33 % (u del umbral, sin asistencia)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_a_Contributor_33:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_a_Contributor_33:
  # u del umbral del 33 %: persona con discapacidad (art. 60.3 LIRPF) entre el
  # 33 % y el 64 %. Sin ayuda de terceras personas: 3.219,81.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $3,219.81
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_a_Contributor_33_Assistance:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_a_Contributor_33_Assistance:
  # Art. 2 quater b) por la primera rama («necesitar ayuda de terceras personas o
  # movilidad reducida»): 3.219,81 + 3.219,81 = 6.439,62.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $6,439.62
```

## Artículo 2 quater a) — umbral del 65 % (u del umbral) y el literal 9.659,44

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_a_Contributor_65:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_a_Contributor_65:
  # u del umbral del 65 %: 9.659,44 del apartado a) más 3.219,81 del b), que se
  # devenga por el propio grado. 9.659,44 + 3.219,81 = 12.879,25.
  # 9.659,44 NO es 3 × 3.219,81 (el producto da 9.659,43): el importe es el
  # literal del BOE.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_b_Contributor_65_No_Double_Increase:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_b_Contributor_65_No_Double_Increase:
  # Concurren las dos ramas del art. 2 quater b) (grado del 65 % y ayuda de
  # terceras personas): el aumento es uno solo, porque la condición del párrafo
  # es disyuntiva. 9.659,44 + 3.219,81 = 12.879,25, no 9.659,44 + 3.219,81 +
  # 3.219,81 = 16.099,06 (ADR 003 §4.3).
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_b_Assistance_Without_Disability:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_b_Assistance_Without_Disability:
  # Frontera del booleano de asistencia en el límite bajo: sin discapacidad
  # acreditada no hay mínimo que aumentar, por mucha asistencia que se acredite.
  # El art. 2 quater b) aumenta «dicho mínimo», y no hay mínimo: $0.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals []
  assertion result.regional_disability_allowance = $0
```

## Artículo 2 quater c) — cuantía por relativo (listas de un solo elemento)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_c_Descendant_33_Singleton:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_c_Descendant_33_Singleton:
  # empty_and_singleton_list por el lado de la lista de un elemento: un
  # descendiente con grado entre el 33 % y el 64 % y sin ayuda. Art. 2 quater c),
  # primera cuantía: 3.219,81. El contribuyente no tiene discapacidad.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $3,219.81
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_c_d_Descendant_33_Assistance:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_c_d_Descendant_33_Assistance:
  # Art. 2 quater c) 3.219,81 más el aumento del d) por ayuda de terceras
  # personas 3.219,81: 6.439,62.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $6,439.62
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_c_d_Descendant_65:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_c_d_Descendant_65:
  # Descendiente con grado igual o superior al 65 %: 9.659,44 del c) más 3.219,81
  # del d) (se devenga por el propio grado). 9.659,44 + 3.219,81 = 12.879,25.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_c_Disabled_Any_Age:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_c_Disabled_Any_Age:
  # Art. 2 quater c): «cualquiera que sea su edad». El descendiente tiene 30 años
  # cumplidos en 2026 (nacido en 1996) y sigue generando derecho al mínimo por
  # discapacidad, como el art. 58.1 LIRPF («menor de veinticinco años o con
  # discapacidad cualquiera que sea su edad»): 12.879,25.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |1996-05-05| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_c_d_Ascendant_65_Singleton:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_c_d_Ascendant_65_Singleton:
  # Lista de un solo ascendiente con grado igual o superior al 65 %: 9.659,44 del
  # c) más 3.219,81 del d). Misma cuantía que el descendiente: 12.879,25.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_c_Relative_Without_Disability_Excluded:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_c_Relative_Without_Disability_Excluded:
  # La lista que llega del art. 58.1 trae también descendientes sin discapacidad,
  # porque generan el mínimo por descendientes. En el mínimo por discapacidad no
  # suman: el art. 2 quater c) exige «que sean personas con discapacidad», y el
  # d) es un aumento de un mínimo que aquí no existe. Aunque el descendiente
  # acredite ayuda de terceras personas: $0.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $0
```

## Artículo 2 quater c) y d) — sumas de varios relativos (cada uno computa por separado)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_c_Two_Descendants_Mixed:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_c_Two_Descendants_Mixed:
  # Uno con grado entre el 33 % y el 64 % y ayuda de terceras personas
  # (3.219,81 + 3.219,81 = 6.439,62) y otro con grado del 65 %
  # (9.659,44 + 3.219,81 = 12.879,25): 6.439,62 + 12.879,25 = 19.318,87.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $19,318.87
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_c_Descendant_And_Ascendant_Both_65:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_c_Descendant_And_Ascendant_Both_65:
  # Un descendiente y un ascendiente, los dos con grado del 65 %:
  # 12.879,25 + 12.879,25 = 25.758,50. Las dos listas suman a la vez.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $25,758.50
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_Three_65_Literal_Not_Triple:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_Three_65_Literal_Not_Triple:
  # Tres descendientes con grado del 65 %: 3 × 12.879,25 = 38.637,75.
  # Derivar los 9.659,44 del producto 3 × 3.219,81 = 9.659,43 daría 38.637,72:
  # tres céntimos menos. El importe es el literal del BOE.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $38,637.75
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_Triple_Sum:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_Triple_Sum:
  # Los tres tramos a la vez, los tres con grado del 65 %: contribuyente
  # 12.879,25 + descendiente 12.879,25 + ascendiente 12.879,25 = 38.637,75.
  # El resultado es la suma de los tres, no la cuantía de uno de ellos.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $38,637.75
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art2quater_Maximum_Sum:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art2quater_Maximum_Sum:
  # Techo del módulo: contribuyente con grado del 65 % (12.879,25), dos
  # descendientes con grado del 65 % (25.758,50) y dos ascendientes con grado del
  # 65 % (25.758,50): 12.879,25 + 25.758,50 + 25.758,50 = 64.396,25.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $64,396.25
```

## Artículo 61.1.ª — prorrateo por persona, con un solo redondeo

«Cuando dos o más contribuyentes tengan derecho a la aplicación del mínimo por descendientes,
ascendientes o discapacidad, respecto de los mismos ascendientes o descendientes, su importe se
prorrateará entre ellos por partes iguales.»

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art61_1_Sharing_Descendant_By_Three:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art61_1_Sharing_Descendant_By_Three:
  # 3.219,81 / 3 = 1.073,27 exacto. El prorrateo alcanza al mínimo por
  # discapacidad de los relativos, que el art. 61.1.ª nombra expresamente.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_disability_allowance = $1,073.27
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art61_1_Sharing_By_Seven_Single_Rounding:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art61_1_Sharing_By_Seven_Single_Rounding:
  # 3.219,81 / 7 = 459,972857… → 459,97 con un solo redondeo al céntimo
  # (ADR 003 §3.d.1). Si se redondeara dos veces o se trabajara en money desde el
  # primer paso, el céntimo cambiaría.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  assertion result.regional_disability_allowance = $459.97
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art61_1_Sharing_By_Four_Single_Rounding:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art61_1_Sharing_By_Four_Single_Rounding:
  # (9.659,44 + 3.219,81) / 4 = 12.879,25 / 4 = 3.219,8125 → 3.219,81: el
  # prorrateo se aplica a la cuantía del relativo ya completa, aumento del d)
  # incluido, y se redondea una sola vez.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 }]
  assertion result.regional_disability_allowance = $3,219.81
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art61_1_Sharing_Per_Person_Different_Divisors:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art61_1_Sharing_Per_Person_Different_Divisors:
  # El divisor es por persona y no uno por declaración: 3.219,81 / 3 = 1.073,27 y
  # 3.219,81 / 4 = 804,9525 → 1.073,27 + 804,9525 = 1.878,2225 → 1.878,22 con un
  # solo redondeo del total.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 }]
  assertion result.regional_disability_allowance = $1,878.22
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art61_1_Two_Relatives_Single_Rounding:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art61_1_Two_Relatives_Single_Rounding:
  # Dos descendientes con grado del 65 % compartidos por tres contribuyentes:
  # (12.879,25 + 12.879,25) / 3 = 25.758,50 / 3 = 8.586,166666… → 8.586,17.
  # Redondear cada fracción daría 4.293,08 × 2 = 8.586,16 (un céntimo menos):
  # este escenario es el que fija el redondeo único del total (ADR 003 §3.d.1).
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2012-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_disability_allowance = $8,586.17
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art61_1_Sharing_Zero_Clamped_To_One:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
  internal sharing_divisor content integer

scope Test_Oracle_Madrid_W2M04_Art61_1_Sharing_Zero_Clamped_To_One:
  # Clase zero_divisor en la frontera inferior del divisor: un 0 está fuera de la
  # precondición del scope (entero >= 1) y se acota a 1, así que no hay división
  # por cero y el descendiente computa por su cuantía íntegra: 12.879,25.
  definition sharing_divisor equals 0
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: sharing_divisor }]
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art61_1_Sharing_Negative_Clamped_To_One:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
  internal sharing_divisor content integer

scope Test_Oracle_Madrid_W2M04_Art61_1_Sharing_Negative_Clamped_To_One:
  # Un divisor negativo tampoco está en el contrato: se acota a 1 y no invierte el
  # signo del importe. 12.879,25.
  definition sharing_divisor equals -3
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: sharing_divisor }]
  assertion result.regional_disability_allowance = $12,879.25
```

## Rentas de los relativos — umbrales de 1.800 y 8.000 euros en u-0.01, u y u+0.01

Los arts. 61.2.ª («declaración por este Impuesto con rentas superiores a 1.800 euros») y 61.1.ª
párrafo segundo («rentas anuales … superiores a 8.000 euros») son umbrales de la depuración de las
listas, no de este scope: el importe esperado es el mismo en los tres puntos de cada frontera, y el
caso lo que demuestra es que el scope autonómico no vuelve a filtrar ni recorta la cuantía por rentas.
En los dos umbrales el valor exacto pertenece al tramo inferior («superiores a»), de modo que en `u` el
mínimo sigue existiendo.

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Income_1799_99_No_Refilter:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Income_1799_99_No_Refilter:
  # u-0.01 del umbral de 1.800 euros del art. 61.2.ª, con declaración presentada:
  # el descendiente llega en la lista y computa íntegro, 12.879,25.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $1,799.99 -- files_declaration: true -- declaration_income: $1,100.00 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Income_1800_00_No_Refilter:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Income_1800_00_No_Refilter:
  # u del umbral: 1.800,00 no es «superior a 1.800 euros» (la frontera pertenece
  # al tramo inferior), así que el descendiente conserva el mínimo: 12.879,25.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $1,800.00 -- files_declaration: true -- declaration_income: $1,800.00 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Income_1800_01_No_Refilter:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Income_1800_01_No_Refilter:
  # u+0.01 del umbral: por encima de 1.800 euros el art. 61.2.ª priva del mínimo
  # de descendientes, pero la lista llega ya depurada al scope y la cuantía del
  # art. 2 quater c) no depende de la renta: 12.879,25.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $1,800.01 -- files_declaration: true -- declaration_income: $1,800.01 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Income_7999_99_No_Refilter:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Income_7999_99_No_Refilter:
  # u-0.01 del umbral de 8.000 euros del art. 58.1 y del 61.1.ª párrafo segundo:
  # 12.879,25.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $7,999.99 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Income_8000_00_No_Refilter:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Income_8000_00_No_Refilter:
  # u del umbral: 8.000,00 exactos siguen dentro del supuesto («no … superiores a
  # 8.000 euros») y, sobre todo, el scope no re-filtra. 12.879,25.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $8,000.00 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Income_8000_01_No_Refilter:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Income_8000_01_No_Refilter:
  # u+0.01 del umbral de 8.000 euros: la cuantía del art. 2 quater c) no depende de
  # la renta del descendiente; la exclusión, si procede, la hace Minimo_personal
  # antes de llegar aquí. 12.879,25.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $8,000.01 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,879.25
```

## Artículo 61.4.ª — relativo fallecido: el mínimo por discapacidad no se sustituye

El art. 61.4.ª LIRPF dice: «en caso de fallecimiento de un descendiente o ascendiente **que genere el
derecho al mínimo por descendientes o ascendientes**, la cuantía será de 2.400 euros anuales o 1.150
euros anuales por ese descendiente o ascendiente, respectivamente». La sustitución alcanza a las
cuantías de los arts. 58 y 59, que son las que el precepto nombra; el mínimo por discapacidad del art.
2 quater c) y d) es el del art. 60 y no depende de la edad ni del momento del fallecimiento: la
circunstancia del 61.3.ª es la discapacidad a la fecha de devengo, y el 61.4.ª no la altera. Por eso
los tres escenarios esperan la cuantía íntegra del art. 2 quater, sin 2.400 ni 1.150.

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art61_4_Deceased_Descendant_65:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art61_4_Deceased_Descendant_65:
  # Descendiente con grado del 65 % fallecido el 15-03-2026. El art. 61.4.ª
  # sustituye la cuantía del mínimo por descendientes (2.400 euros para el primer
  # descendiente), no la del mínimo por discapacidad: 12.879,25.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art61_4_Deceased_Ascendant_65:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art61_4_Deceased_Ascendant_65:
  # Ascendiente con grado del 65 % fallecido el 30-06-2026: tampoco aquí sustituye
  # el art. 61.4.ª la cuantía del art. 2 quater c) por los 1.150 euros de la del
  # art. 59. 12.879,25.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,879.25
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M04_Art61_4_Deceased_Relative_33:
  output result scope Madrid_disability_minimum.MadridDisabilityAllowance
scope Test_Oracle_Madrid_W2M04_Art61_4_Deceased_Relative_33:
  # Fallecido con grado entre el 33 % y el 64 % y sin ayuda: 3.219,81, la cuantía
  # del art. 2 quater c) y no los 1.150 euros del art. 59. El fallecimiento no
  # rebaja el mínimo por discapacidad.
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_ascendants equals []
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-09-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $3,219.81
```
