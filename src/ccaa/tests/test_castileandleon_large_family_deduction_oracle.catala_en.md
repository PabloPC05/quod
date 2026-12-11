> Using CastileAndLeon_large_family_deduction
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-CL-03 Deducción por familia numerosa, con el incremento por discapacidad y el prorrateo del art. 10

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado de
Castilla y León (`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`, norma
`BOCL-h-2013-90254`, commit `fc8b325b6bc25f43f1be19f97fd7af0dec512274`), artículos 3 y 10, con la
lectura que el Planner congeló en `docs/wave2_backlog/castilla_y_leon.json` (notas D-3, D-8 y D-17).
No se ha leído ni ejecutado el módulo del Coder ni sus tests: si algún caso falla, el hallazgo es que
la implementación (o la `catala-metadata` congelada) no reproduce el BOE, y se escala con el cierre
JSON sin tocar el caso.

El `scope` modelado es uno solo, `CastileAndLeonLargeFamilyDeduction`, con cuatro entradas
acreditadas por el llamador (`large_family_title`, `allowance_generating_descendants`,
`spouse_disability_level` y `taxpayers_sharing_deduction`) y una salida (`large_family_deduction`).
No hay ninguna escala autonómica en este ticket: la deducción del art. 3 es un importe fijo por
tramo de número de descendientes, así que §«tramos de la escala» de la chuleta no tiene objeto aquí
y se sustituye por la comprobación de las fronteras del **conteo** de descendientes.

## Texto de partida (cita literal)

### familia_numerosa — `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` líneas 200–216

```text
###### Artículo 3. Deducciones por familia numerosa.

1\. Los contribuyentes que sean miembros de una familia numerosa y convivan con los restantes miembros de la familia numerosa podrán deducirse:

a) Con carácter general, 600 euros.

b) En el caso de que se trate de una familia numerosa con cuatro descendientes que den derecho a la aplicación del mínimo por descendiente, la deducción por familia numerosa será de 1.500 euros.

c) En el caso de que se trate de una familia numerosa con cinco descendientes que den derecho a la aplicación del mínimo por descendiente, la deducción por familia numerosa será de 2.500 euros.

d) La deducción del apartado anterior se incrementará en 1.000 euros adicionales a partir del sexto y sucesivos descendientes que den derecho a la aplicación del mínimo por descendiente.

2\. Cuando alguno de los cónyuges o descendientes a los que sea de aplicación el mínimo por descendiente tenga un grado de discapacidad igual o superior al 65 %, las deducciones previstas en las letras a), b) y c) del apartado anterior se incrementarán en 600 euros.
```

### concepto_y_numero_de_orden — `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` líneas 478–480

```text
a) El concepto de familia numerosa es el establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

b) A los efectos de determinar el número de orden del hijo nacido o adoptado se tendrá en cuenta al hijo nacido o adoptado y a los restantes hijos, de cualquiera de los progenitores, que convivan con el contribuyente en la fecha de devengo del impuesto, computándose a estos efectos tanto los que lo sean por naturaleza como por adopción.
```

### limite_de_renta_excepcion — `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` líneas 474–474

```text
1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.
```

### prorrateo — `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` líneas 500–500

```text
a) Cuando exista más de un contribuyente con derecho a practicar las deducciones establecidas en los artículos 3 a 5, ambos incluidos, el importe de las mismas se prorrateará en la declaración de cada uno de ellos.
```

## Modelo de cálculo a mano

El importe se compone en tres pasos, todos aditivos salvo el último:

1. **Importe base** según el número `n` de descendientes que generan el mínimo por descendiente
   (art. 3.1). Las letras b), c) y d) son **alternativas** a la letra a): el texto dice «la deducción
   por familia numerosa **será de** 1.500 euros», no «se incrementará en», de modo que con cuatro
   descendientes la deducción es 1.500,00 y **no** 600,00 + 1.500,00. La letra d) sí es un
   incremento, pero de la letra c) («la deducción del apartado anterior»).
2. **Incremento por discapacidad** (art. 3.2): 600 euros **una sola vez**, con independencia de
   cuántas personas alcancen el 65 % (el texto dice «se incrementarán en 600 euros», en singular;
   nota D-17 del backlog).
3. **Prorrateo** (art. 10.3.a): el importe se divide por el número de contribuyentes con derecho.


| Concepto | Texto del BOE | Valor a mano |
| --- | ---: | ---: |
| Letra a) general | «600 euros» | 600,00 |
| Letra b) cuatro descendientes | «1.500 euros» | 1.500,00 |
| Letra c) cinco descendientes | «2.500 euros» | 2.500,00 |
| Letra d) sexto y sucesivos | «1.000 euros adicionales» | 1.000,00 por cada descendiente desde el sexto |
| Art. 3.2 discapacidad ≥ 65 % | «se incrementarán en 600 euros» | 600,00 una sola vez |
| Art. 10.3.a) prorrateo | «se prorrateará en la declaración de cada uno de ellos» | ÷ contribuyentes con derecho |


### Fórmula cerrada que se contrasta

```text
base = 0                                si large_family_title = false
base = 600                              si large_family_title y n ≤ 3
base = 1.500                            si large_family_title y n = 4
base = 2.500                            si large_family_title y n = 5
base = 2.500 + 1.000 × (n − 5)          si large_family_title y n ≥ 6
incremento = 600                        si large_family_title y (cónyuge ≥ 65 % o algún descendiente de la lista ≥ 65 %)
incremento = 0                          en cualquier otro caso
large_family_deduction = (base + incremento) / max(taxpayers_sharing_deduction, 1)
```

La división se arrastra en `decimal` y se convierte a `money` **una sola vez**, al céntimo más
próximo y la mitad al alza (ADR 003 §3.d.1 y §4.1; `src/core/fiscal_types.catala_en.md` §4.2 fija
empíricamente que toda operación que devuelve `money` redondea alejándose de cero). Con `n ≤ 3` y un
solo contribuyente no hay ninguna operación que redondear: la salida es un importe legal exacto.

### De dónde sale el «+1.000 por cada descendiente desde el sexto»

La letra d) del art. 3.1 dice «se incrementará en 1.000 euros adicionales a partir del sexto y
sucesivos descendientes». El plural «y sucesivos» y la nota D-3 del backlog (que recoge el Manual
práctico de Renta 2025 de la AEAT: «aplicable por cada descendiente a partir del sexto. No se trata
de un importe único») fijan la lectura **por descendiente**: con seis descendientes la deducción es
3.500,00 (2.500,00 + 1.000,00), con siete 4.500,00 y con ocho 5.500,00. Si el módulo devolviera
3.500,00 con siete u ocho descendientes, el hallazgo es del módulo.

### Por qué la letra a) se aplica también con una lista vacía

El chapeau del art. 3.1 exige ser miembro de una familia numerosa **y convivir** con los restantes
miembros; no exige que los descendientes generen el mínimo para la letra a), que es la regla
«con carácter general». El art. 10.2.d) remite el mínimo por descendiente a la normativa del IRPF,
de modo que una familia numerosa cuyos hijos ya no generan ese mínimo (por edad o por rentas) sigue
teniendo derecho a los 600 euros. Por eso `large_family_title = true` con
`allowance_generating_descendants = []` da **600,00** y no 0, y el 0 aparece solo cuando falta el
título acreditativo (art. 10.4.a).

### Fronteras del conteo (u−1, u, u+1)

Los umbrales de este ticket son **conteos enteros**, no importes: `u−0,01` y `u+0,01` no existen en
un conteo, y su papel lo hacen `n−1` y `n+1`. Los cuatro umbrales del backlog:


| Umbral del backlog | u | n = u−1 | n = u | n = u+1 |
| --- | ---: | ---: | ---: | ---: |
| cuatro descendientes (art. 3.1.b) | 4 | 3 → 600,00 | 4 → 1.500,00 | 5 → 2.500,00 (letra c) |
| cinco descendientes (art. 3.1.c) | 5 | 4 → 1.500,00 | 5 → 2.500,00 | 6 → 3.500,00 (letra d) |
| sexto descendiente (art. 3.1.d) | 6 | 5 → 2.500,00 | 6 → 3.500,00 | 7 → 4.500,00 |
| 65 % (art. 3.2) | AtLeast65 | Between33And65 → +0,00 | AtLeast65 → +600,00 | — (la enumeración no tiene un grado superior) |


## 1. Art. 3.1.a) — los 600 euros con carácter general

| Caso | Título | n | Discapacidad | Contribuyentes | Cálculo a mano | Esperado |
| :--- | :--- | ---: | :--- | ---: | :--- | ---: |
| 1 | sí | 0 (lista vacía) | no | 1 | letra a), 600,00 | $600.00 |
| 2 | sí | 1 | no | 1 | letra a), 600,00 | $600.00 |
| 3 | sí | 3 | no | 1 | letra a), 600,00 (u−1 de «cuatro») | $600.00 |
| 4 | no | 0 | no | 1 | sin título acreditativo (art. 10.4.a) → 0 | $0.00 |
| 5 | no | 3 | no | 1 | sin título → 0 | $0.00 |
| 6 | no | 5 | cónyuge ≥ 65 % | 1 | sin título → el incremento del art. 3.2 no puede crear una deducción que no existe; suelo en $0 | $0.00 |


```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_General_Empty_List:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_General_Empty_List:
  # Punto 0 de la lista: familia numerosa acreditada (art. 10.4.a) cuyos descendientes no generan
  # el mínimo por descendiente. La letra a) es «con carácter general» y no depende del conteo:
  # 600,00. Evidencia de empty_and_singleton_list (lista vacía).
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals []
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_General_Singleton_List:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_General_Singleton_List:
  # Lista de un solo elemento (empty_and_singleton_list): un descendiente que genera el mínimo
  # sigue siendo el supuesto general de la letra a), 600,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_General_Three_Descendants:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_General_Three_Descendants:
  # u−1 de «cuatro descendientes»: con tres descendientes no se entra en la letra b) y rige la
  # letra a), 600,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Zero_Empty_List_Without_Title:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Zero_Empty_List_Without_Title:
  # Sin el documento acreditativo de familia numerosa (art. 10.4.a) no hay deducción: $0.00.
  # Suelo del ADR 003 §4.1 en $0.
  definition result.large_family_title equals false
  definition result.allowance_generating_descendants equals []
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Zero_Three_Descendants_Without_Title:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Zero_Three_Descendants_Without_Title:
  # Tres descendientes que generan el mínimo, pero sin título: el chapeau del art. 3.1 exige ser
  # miembro de una familia numerosa. $0.00.
  definition result.large_family_title equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Zero_Five_Descendants_Without_Title_Spouse_Disability:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Zero_Five_Descendants_Without_Title_Spouse_Disability:
  # Cinco descendientes y cónyuge con el 65 %: sin título siguen siendo $0.00. El incremento del
  # art. 3.2 modifica «las deducciones previstas en las letras a), b) y c)», que aquí no existen.
  definition result.large_family_title equals false
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals AtLeast65
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```


## 2. Art. 3.1.b) — cuatro descendientes (u = 4, importe 1.500,00)

| Caso | n | Discapacidad | Contribuyentes | Cálculo a mano | Esperado |
| :--- | ---: | :--- | ---: | :--- | ---: |
| 7 | 4 | no | 1 | letra b), 1.500,00 (no 600,00 + 1.500,00) | $1,500.00 |
| 8 | 4 | un descendiente ≥ 65 % | 1 | 1.500,00 + 600,00 | $2,100.00 |
| 9 | 4 | cónyuge ≥ 65 % | 1 | 1.500,00 + 600,00 | $2,100.00 |


```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Four_Descendants:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Four_Descendants:
  # u = 4: la letra b) sustituye al importe general («la deducción ... será de 1.500 euros»), no
  # se suma a los 600,00 de la letra a). 1.500,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Four_Descendants_With_Descendant_Disability:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Four_Descendants_With_Descendant_Disability:
  # El descendiente de la posición 1 tiene grado ≥ 65 % (art. 3.2, vía
  # Minimo_personal.Descendant.disability_level): 1.500,00 + 600,00 = 2.100,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $2,100.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Four_Descendants_With_Spouse_Disability:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Four_Descendants_With_Spouse_Disability:
  # Mismo importe por la otra vía del art. 3.2 (el cónyuge): 1.500,00 + 600,00 = 2.100,00. Los dos
  # caminos del precepto tienen que dar lo mismo.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals AtLeast65
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $2,100.00
```


## 3. Art. 3.1.c) — cinco descendientes (u = 5, importe 2.500,00)

| Caso | n | Discapacidad | Contribuyentes | Cálculo a mano | Esperado |
| :--- | ---: | :--- | ---: | :--- | ---: |
| 10 | 5 | no | 1 | letra c), 2.500,00 | $2,500.00 |
| 11 | 5 | cónyuge ≥ 65 % | 1 | 2.500,00 + 600,00 | $3,100.00 |


```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Five_Descendants:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Five_Descendants:
  # u = 5: letra c), 2.500,00 (la letra b) deja de aplicarse; las letras son excluyentes entre sí
  # y la c) prevalece sobre la b).
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Five_Descendants_With_Spouse_Disability:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Five_Descendants_With_Spouse_Disability:
  # 2.500,00 + 600,00 del art. 3.2 = 3.100,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals AtLeast65
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $3,100.00
```


## 4. Art. 3.1.d) — sexto y sucesivos (u = 6, 1.000,00 por cada uno)

| Caso | n | Discapacidad | Contribuyentes | Cálculo a mano | Esperado |
| :--- | ---: | :--- | ---: | :--- | ---: |
| 12 | 6 | no | 1 | 2.500,00 + 1.000,00 | $3,500.00 |
| 13 | 7 | no | 1 | 2.500,00 + 2 × 1.000,00 | $4,500.00 |
| 14 | 8 | no | 1 | 2.500,00 + 3 × 1.000,00 | $5,500.00 |
| 15 | 10 | no | 1 | 2.500,00 + 5 × 1.000,00 | $7,500.00 |
| 16 | 6 | cónyuge ≥ 65 % | 1 | 2.500,00 + 1.000,00 + 600,00 | $4,100.00 |


```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Six_Descendants:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Six_Descendants:
  # u = 6, primer descendiente que activa la letra d): 2.500,00 + 1.000,00 = 3.500,00.
  # Si el módulo devuelve 2.500,00 ha tratado la letra d) como inaplicable; si devuelve 3.100,00
  # ha aplicado la letra c) más algo distinto.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2020-09-25| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $3,500.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Seven_Descendants:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Seven_Descendants:
  # u+1 de la letra d): 2.500,00 + 2 × 1.000,00 = 4.500,00. Discrimina la lectura «por cada
  # descendiente» frente a la de un único importe de 1.000,00 (que daría 3.500,00).
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2020-09-25| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2022-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $4,500.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Eight_Descendants:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Eight_Descendants:
  # 2.500,00 + 3 × 1.000,00 = 5.500,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2020-09-25| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2022-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $5,500.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Ten_Descendants:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Ten_Descendants:
  # 2.500,00 + 5 × 1.000,00 = 7.500,00: la progresión no se detiene en el séptimo.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2020-09-25| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2022-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2026-01-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2026-02-28| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $7,500.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Six_Descendants_With_Spouse_Disability:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Six_Descendants_With_Spouse_Disability:
  # Letra d) más art. 3.2: 2.500,00 + 1.000,00 + 600,00 = 4.100,00. La suma es conmutativa, así
  # que el resultado es el mismo tanto si el incremento del 3.2 se aplica antes como después del
  # de la letra d).
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2020-09-25| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals AtLeast65
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $4,100.00
```


## 5. Art. 3.2 — el umbral del 65 %

La enumeración `Fiscal_types.DisabilityLevel` tiene tres valores: `None`, `Between33And65` (del 33 %
al 64 %, ambos incluidos en la práctica) y `AtLeast65`. El umbral del art. 3.2 es «igual o superior
al 65 %», de modo que **solo `AtLeast65` lo alcanza**: `Between33And65` es el punto `u−0,01` del
umbral y `AtLeast65` es `u`. No existe por encima de `AtLeast65` ninguna clase en la enumeración.

| Caso | n | `spouse_disability_level` | Discapacidad de un descendiente | Contribuyentes | Cálculo a mano | Esperado |
| :--- | ---: | :--- | :--- | ---: | :--- | ---: |
| 17 | 0 | AtLeast65 | — | 1 | 600,00 + 600,00 | $1,200.00 |
| 18 | 0 | Between33And65 | — | 1 | 600,00 + 0 (33 %–64 % no llega al 65 %) | $600.00 |
| 19 | 3 | None | AtLeast65 | 1 | 600,00 + 600,00 | $1,200.00 |
| 20 | 3 | None | Between33And65 | 1 | 600,00 + 0 | $600.00 |
| 21 | 3 | AtLeast65 | AtLeast65 | 1 | 600,00 + 600,00 (incremento único, no por persona) | $1,200.00 |
| 22 | 3 | None | dos descendientes con AtLeast65 | 1 | 600,00 + 600,00 (no 1.800,00) | $1,200.00 |


```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Spouse_AtLeast65_Empty_List:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Spouse_AtLeast65_Empty_List:
  # El cónyuge alcanza el 65 % (u del umbral): 600,00 de la letra a) + 600,00 del art. 3.2.
  # La lista vacía no aporta ninguna persona con discapacidad.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals []
  definition result.spouse_disability_level equals AtLeast65
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Spouse_Between33And65_Empty_List:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Spouse_Between33And65_Empty_List:
  # u−0,01 del umbral del 65 %: un grado del 33 % al 64 % no llega a «igual o superior al 65 %»,
  # así que queda en 600,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals []
  definition result.spouse_disability_level equals Between33And65
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Descendant_AtLeast65_Three_Descendants:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Descendant_AtLeast65_Three_Descendants:
  # La discapacidad llega por el descendiente de la posición 0, no por el cónyuge:
  # 600,00 + 600,00 = 1.200,00. Prueba que el módulo lee el grado del descendiente de la lista y
  # no solo el campo del cónyuge.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Descendant_Between33And65_Three_Descendants:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Descendant_Between33And65_Three_Descendants:
  # Descendiente con grado del 33 % al 64 %: por debajo del umbral, 600,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Spouse_And_Descendant_AtLeast65:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Spouse_And_Descendant_AtLeast65:
  # Dos personas alcanzan el 65 % a la vez: el art. 3.2 dice «se incrementarán en 600 euros», en
  # singular, así que el incremento es 600,00 y no 1.200,00 (nota D-17 del backlog). Total 1.200,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals AtLeast65
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Two_Descendants_AtLeast65:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Two_Descendants_AtLeast65:
  # Dos descendientes con el 65 %: el incremento sigue siendo 600,00, no 600,00 por persona.
  # Si el módulo devuelve 1.800,00 ha multiplicado el incremento por el número de personas.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,200.00
```


## 6. Art. 10.3.a) — prorrateo entre los contribuyentes con derecho

El precepto: «Cuando exista más de un contribuyente con derecho a practicar las deducciones
establecidas en los artículos 3 a 5, ambos incluidos, el importe de las mismas se prorrateará en la
declaración de cada uno de ellos». El reparto es **por partes iguales**: la ley no dice «en función
de las bases» ni «al 50 %», así que la cuota es `1 / contribuyentes`.

Los divisores son los casos donde el redondeo se ve. Se arrastra en `decimal` y se convierte una sola
vez a `money`, al céntimo más próximo y la mitad al alza:

| Caso | Importe antes del reparto | Contribuyentes | División exacta | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| 23 | 600,00 | 2 | 300,000000 | $300.00 |
| 24 | 2.100,00 | 4 | 525,000000 | $525.00 |
| 25 | 3.500,00 | 3 | 1.166,666… | $1,166.67 |
| 26 | 3.100,00 | 3 | 1.033,333… | $1,033.33 |
| 27 | 3.100,00 | 6 | 516,666… | $516.67 |
| 28 | 600,00 | 7 | 85,714285… | $85.71 |
| 29 | 600,00 | 64 | 9,375 exacto (tercer decimal 5) | $9.38 |
| 30 | 4.500,00 | 2 | 2.250,000000 | $2,250.00 |
| 31 | 1.500,00 | 3 | 500,000000 | $500.00 |
| 32 | 600,00 | 0 (divisor a cero) | divisor blindado a 1 | $600.00 |
| 33 | 600,00 | −2 (divisor negativo) | divisor blindado a 1 | $600.00 |

Los casos 25, 26, 27 y 29 discriminan **redondeo frente a truncamiento**: truncar daría $1,166.66,
$1,033.33, $516.66 y $9.37 respectivamente, y el 29 es además la mitad exacta de un céntimo
(9,375 → 9,38), que es el punto que el ADR 003 §3.d.1 manda redondear al alza.

Los casos 32 y 33 son la clase `zero_divisor`: el contrato del `scope` no impone
`taxpayers_sharing_deduction ≥ 1`, así que un 0 —o un negativo— no puede tumbar la declaración. El
ADR 003 §3.e.2 blinda el divisor con `Integer.max of (n, 1)` y acota la fracción de prorrateo a
`[0, 1]`; con 0 o con −2 la parte es la totalidad y la deducción no se pierde en un `Conflict`.


```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Two_Taxpayers_General:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Two_Taxpayers_General:
  # Art. 10.3.a): dos contribuyentes con derecho, 600,00 / 2 = 300,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Four_Taxpayers_Four_Descendants_With_Disability:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Four_Taxpayers_Four_Descendants_With_Disability:
  # 1.500,00 + 600,00 = 2.100,00, repartidos entre 4: 525,00 exactos.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.large_family_deduction = $525.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Three_Taxpayers_Six_Descendants:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Three_Taxpayers_Six_Descendants:
  # 3.500,00 / 3 = 1.166,666… → $1,166.67 (truncar daría $1,166.66).
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2020-09-25| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $1,166.67
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Three_Taxpayers_Five_Descendants_With_Disability:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Three_Taxpayers_Five_Descendants_With_Disability:
  # 2.500,00 + 600,00 = 3.100,00; / 3 = 1.033,333… → $1,033.33.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals AtLeast65
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $1,033.33
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Six_Taxpayers_Five_Descendants_With_Disability:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Six_Taxpayers_Five_Descendants_With_Disability:
  # 3.100,00 / 6 = 516,666… → $516.67.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals AtLeast65
  definition result.taxpayers_sharing_deduction equals 6
  assertion result.large_family_deduction = $516.67
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Seven_Taxpayers_General:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Seven_Taxpayers_General:
  # 600,00 / 7 = 85,714285… → $85.71.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.large_family_deduction = $85.71
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Sixty_Four_Taxpayers_Exact_Half_Cent:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Sixty_Four_Taxpayers_Exact_Half_Cent:
  # 600,00 / 64 = 9,375 exacto: el tercer decimal es 5 y la mitad se redondea al alza → $9.38
  # (truncar daría $9.37). Es el único punto de este ticket donde la mitad es exacta.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals []
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 64
  assertion result.large_family_deduction = $9.38
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Two_Taxpayers_Seven_Descendants:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Two_Taxpayers_Seven_Descendants:
  # 4.500,00 / 2 = 2.250,00 exactos: el reparto no altera la lectura «por cada descendiente» de la
  # letra d).
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2020-09-25| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2022-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $2,250.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Three_Taxpayers_Four_Descendants:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Three_Taxpayers_Four_Descendants:
  # 1.500,00 / 3 = 500,00 exactos.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Zero_Taxpayers_Divisor_Clamped:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Zero_Taxpayers_Divisor_Clamped:
  # zero_divisor: `taxpayers_sharing_deduction = 0`. El ADR 003 §3.e.2 blinda el divisor con
  # Integer.max of (n, 1), de modo que la declaración no falla y el importe queda entero: 600,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Negative_Taxpayers_Divisor_Clamped:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Sharing_Negative_Taxpayers_Divisor_Clamped:
  # zero_divisor por el otro extremo: −2 contribuyentes. La fracción de prorrateo se acota a
  # [0, 1] (ADR 003 §3.e.2), así que la parte es la totalidad: 600,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.large_family_deduction = $600.00
```


## 7. Clases de entrada del ticket y casos de contrato

El ticket declara `empty_and_singleton_list` y `zero_divisor`. Las evidencias están en los casos 1 y
2 (lista vacía y lista de un solo elemento) y en los casos 32 y 33 (divisor a 0 y a −2). Se añaden,
aunque el ticket no las declare, `negative_money` y `boundary_dates`: las dos entran por los campos
de `Minimo_personal.Descendant` que este `scope` recibe como lista, y ningún importe negativo ni una
fecha de fin de mes puede alterar el conteo de descendientes que generan el mínimo (el llamador ya
los ha filtrado en `AllowanceGeneratingDescendants`, de la Oleada 1).

| Caso | Evidencia | Efecto esperado | Esperado |
| :--- | :--- | :--- | ---: |
| 34 | `non_exempt_annual_income: -$1,000.00` en un descendiente y `descendant_birth_date: \|2024-02-29\|` | el módulo no mira las rentas ni la fecha: solo cuenta y mira el grado; letra b) = 1.500,00 | $1,500.00 |
| 35 | nueve descendientes con fechas de fin de mes (`\|2026-01-31\|`, `\|2026-02-28\|`) y un 29 de febrero bisiesto (`\|2024-02-29\|`) | el conteo no depende de la fecha: 2.500,00 + 4 × 1.000,00 | $6,500.00 |


```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Negative_Income_Descendant_Ignored:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Negative_Income_Descendant_Ignored:
  # negative_money y boundary_dates: el descendiente 0 declara rentas negativas (−$1.000) y nace un
  # 29 de febrero bisiesto (2024-02-29). Este `scope` no evalúa rentas ni edades —eso es de
  # `Minimo_personal`—, así que con cuatro descendientes la letra b) da 1.500,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: -$1,000.00 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2026-01-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: -$1,000.00 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2026-02-28| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: -$1,000.00 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: -$1,000.00 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Nine_Descendants_Boundary_Dates:
  output result scope CastileAndLeon_large_family_deduction.CastileAndLeonLargeFamilyDeduction
scope Test_Oracle_CastileAndLeon_LargeFamily_W2CL03_Nine_Descendants_Boundary_Dates:
  # boundary_dates: nueve descendientes con dos fechas de fin de mes (2026-01-31 y 2026-02-28) y un
  # 29 de febrero bisiesto (2024-02-29) en la lista. 2.500,00 + 4 × 1.000,00 = 6.500,00.
  definition result.large_family_title equals true
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-15| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-20| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-08| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2016-11-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-14| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2020-09-25| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2022-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }; Minimo_personal.Descendant { -- descendant_birth_date: |2026-01-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.spouse_disability_level equals None
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $6,500.00
```


## 8. Lo que este ticket no contiene, y por qué

- **No hay escala autonómica.** La deducción del art. 3 es un importe fijo por tramo de conteo; el
  `scope` no recibe base liquidable ni cuota íntegra. El punto «tramos de la escala en sus límites»
  de la chuleta no aplica a este módulo; la frontera que sí se prueba es la del conteo.
- **No hay límite de renta.** El art. 10.1 exceptúa expresamente el art. 3 («salvo las previstas en
  los artículos 3, 4, ...»), de modo que la base imponible no condiciona la deducción (nota D-8 del
  backlog) y el `scope` no tiene entradas de base imponible. El caso 15, con diez descendientes,
  cobra los 7.500,00 sin comprobación de bases.
- **No hay comprobación de la convivencia ni del documento acreditativo.** Son hechos del llamador
  (`large_family_title`, art. 10.2.a y 10.4.a), tal como congela la `catala-metadata`; por eso el
  único caso en que la deducción es cero por esta vía son los casos 4, 5 y 6.
- **No hay cadena de `label`/`exception` observable por la salida.** Las letras b), c) y d) prevalecen
  sobre la a) y el art. 3.2 se suma; los tres efectos se observan en los importes de §1 a §5, sin
  necesidad de un conflicto. Si el módulo devolviera 2.100,00 con cuatro descendientes (600,00 +
  1.500,00), estaría sumando letras alternativas; si devolviera 600,00 con seis, habría perdido la
  letra d).
- **No hay importes negativos de entrada.** `money` solo aparece dentro de `Minimo_personal.Descendant`
  y este módulo no lo lee: el caso 34 lo deja fijado.

