> Using LaRioja_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-LR-02 Mínimo personal y familiar autonómico: el incremento del 10 % del mínimo por discapacidad de descendientes (art. 31 bis)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket
(`docs/ticket_reports/W2-LR-02__oracle.json`).

Textos fijados: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`), **art. 31 bis**, líneas 415-427; y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764), **arts. 60 y 61**, líneas
2178-2202 y 2204-2230. La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/la_rioja.json`, con huella
`18a7fc51e88b8511f13c645642920dc7a315fe1d1b8ba0b56c4fcc243faa7169`: dos *scopes*,
`LaRiojaDescendantsDisabilityAllowance` (dos `input`, dos internos y un `output`) y
`LaRiojaPersonalAndFamilyAllowance` (tres `input` y un `output`).

## 0. Texto literal de los preceptos (cita del BOE, sin resumir)

### Art. 31 bis de la Ley 10/2017 — líneas 415-427

```text
###### Artículo 31 bis. Modificación del mínimo por descendientes discapacitados.

De conformidad con lo dispuesto en el artículo 46.1.a) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se incrementa en un 10 % el mínimo por discapacidad de descendientes establecido en el artículo 60.2 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

Así, el mínimo por discapacidad de descendientes será de 3.300 euros anuales. Dicho importe será de 9.900 euros anuales cuando se acredite un grado de discapacidad igual o superior al 65 %.

No se modifica la cuantía del concepto ‘gastos de asistencia’ regulado en el párrafo segundo del mencionado artículo 60.2 de la Ley del Impuesto sobre la Renta de las Personas Físicas.

Para tener derecho a este incremento deberán cumplirse los requisitos establecidos en los artículos 60 y 61 de la Ley del Impuesto sobre la Renta, y acreditarse el grado de discapacidad.

<small>Se añade por el art. 1.2 de la Ley 2/2018, de 30 de enero de 2018. [Ref. BOE-A-2018-1917](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1917)</small>

<small>Téngase en cuenta que esta modificación entra en vigor desde el 1 de enero de 2018, según establece la disposición final única de la citada Ley.</small>
```

### Art. 60 LIRPF, apartados 2 y 3 — líneas 2186-2200

```text
2\. El mínimo por discapacidad de ascendientes o descendientes será de 3.000 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo a que se refieren los artículos 58 y 59 de esta Ley, que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.000 euros anuales, por cada uno de ellos que acrediten un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.000 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

3\. A los efectos de este Impuesto, tendrán la consideración de personas con discapacidad los contribuyentes que acrediten, en las condiciones que reglamentariamente se establezcan, un grado de discapacidad igual o superior al 33 por ciento.
```

### Art. 61 LIRPF, normas 1.ª a 5.ª — líneas 2206-2224

```text
Para la determinación del importe de los mínimos a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, se tendrán en cuenta las siguientes normas:

1.ª Cuando dos o más contribuyentes tengan derecho a la aplicación del mínimo por descendientes, ascendientes o discapacidad, respecto de los mismos ascendientes o descendientes, su importe se prorrateará entre ellos por partes iguales.

No obstante, cuando los contribuyentes tengan distinto grado de parentesco con el ascendiente o descendiente, la aplicación del mínimo corresponderá a los de grado más cercano, salvo que éstos no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros, en cuyo caso corresponderá a los del siguiente grado.

2.ª No procederá la aplicación del mínimo por descendientes, ascendientes o discapacidad, cuando los ascendientes o descendientes que generen el derecho a los mismos presenten declaración por este Impuesto con rentas superiores a 1.800 euros.

3.ª La determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de lo establecido en los artículos 57, 58, 59 y 60 de esta Ley, se realizará atendiendo a la situación existente en la fecha de devengo del Impuesto.

4.ª No obstante lo dispuesto en el apartado anterior, en caso de fallecimiento de un descendiente o ascendiente que genere el derecho al mínimo por descendientes o ascendientes, la cuantía será de 2.400 euros anuales o 1.150 euros anuales por ese descendiente o ascendiente, respectivamente.

5.ª Para la aplicación del mínimo por ascendientes, será necesario que éstos convivan con el contribuyente, al menos, la mitad del período impositivo o, en el caso de fallecimiento del ascendiente antes de la finalización de este, la mitad del período transcurrido entre el inicio del período impositivo y la fecha de fallecimiento.
```

## 1. La regla que este fichero deduce a mano del texto del BOE

### 1.1 El incremento del 10 % toca dos cuantías y solo dos

El art. 31 bis enuncia el resultado, no el producto: «el mínimo por discapacidad de descendientes
será de **3.300 euros anuales**. Dicho importe será de **9.900 euros anuales** cuando se acredite un
grado de discapacidad igual o superior al 65 %». La comprobación aritmética del «10 %» se cierra
contra el art. 60.2 LIRPF, que es la norma incrementada:

| Cuantía estatal (art. 60.2) | Incremento del 10 % | Cuantía riojana (art. 31 bis) |
| ---: | ---: | ---: |
| 3.000,00 (grado ≥ 33 % y < 65 %) | 300,00 | **3.300,00** |
| 9.000,00 (grado ≥ 65 %) | 900,00 | **9.900,00** |
| 3.000,00 (gastos de asistencia) | **0,00**: «No se modifica» | **3.000,00** |

La tercera fila es la que discrimina una lectura codiciosa del incremento: el art. 31 bis dice
expresamente que «no se modifica la cuantía del concepto ‘gastos de asistencia’», de modo que un
descendiente con grado ≥ 65 % vale 9.900,00 + 3.000,00 = **12.900,00** y no 13.200,00.

### 1.2 La fórmula

```
por cada descendiente de allowance_generating_descendants con disability_level ≠ None:   (art. 60.3)
    base       = 9.900,00 si disability_level = AtLeast65, si no 3.300,00                (art. 31 bis)
    asistencia = 3.000,00 si (AtLeast65 o requires_assistance_or_reduced_mobility)        (art. 60.2 párr. 2)
                0,00 en otro caso
    importe    = base + asistencia
    prorrateo  = decimal(importe) / decimal(Integer.max(taxpayers_sharing_minimum, 1))    (art. 61.1.ª)
regional_descendants_disability_allowance = money(suma de los prorrateos)                (un solo redondeo)
```

El redondeo es **uno solo**, al final, sobre la suma en `decimal` (ADR 003 §3.d.1). La §3 de este
fichero incluye el caso que distingue las dos lecturas: dos descendientes compartidos por nueve
contribuyentes cada uno dan 733,33 con un solo redondeo y 733,34 redondeando cada cuantía por
separado.

### 1.3 Los supuestos NO se reescriben aquí

El art. 31 bis «incrementa» una cuantía; no cambia quién tiene derecho a ella. Los supuestos llegan
depurados por `Minimo_personal` (W1-11) en `allowance_generating_descendants`, que es la salida de
`AllowanceGeneratingDescendants`: convivencia, rentas anuales no exentas ≤ 8.000 y exclusión del
art. 61.2.ª ya aplicadas. Lo único que este *scope* tiene que volver a comprobar del texto legal es el
**grado** (art. 60.3), porque la lista que recibe incluye descendientes sin discapacidad —un menor de
25 años sin grado genera el mínimo del art. 58 y no el del art. 60.2—. El caso
`..._No_Disability_In_The_List` de §2 fija esa frontera en $0,00.

### 1.4 El fallecido del art. 61.4.ª no toca esta cuantía

El art. 61.4.ª sustituye «la cuantía» del mínimo **por descendientes o ascendientes** de los arts. 58
y 59 por 2.400,00 o 1.150,00 euros: 2.400,00 es exactamente el importe del primer descendiente del
art. 58.1, y el precepto se refiere a quien «genere el derecho al mínimo por descendientes o
ascendientes», no al mínimo por discapacidad del art. 60.2, que conserva sus propias cuantías
(3.300,00 y 9.900,00 más los 3.000,00 de asistencia). El caso `..._Death_Date_End_Of_Month` de §6
fija esa lectura: un descendiente con grado que fallece sigue aportando 3.300,00 al mínimo por
discapacidad; lo que baja a 2.400,00 es la cuantía del art. 58 que calcula otro módulo.

### 1.5 El cierre autonómico (art. 56.3 LIRPF)

`LaRiojaPersonalAndFamilyAllowance` recibe la suma estatal del art. 56.3, la parte estatal del mínimo
por discapacidad de descendientes y la parte riojana del mismo mínimo, y devuelve el mínimo
autonómico:

```
regional_personal_and_family_allowance
  = state_personal_and_family_allowance
    - state_descendants_disability_allowance
    + regional_descendants_disability_allowance
```

Es una suma y una resta de importes ya redondeados y legales: no hay cadena que arrastrar ni segundo
redondeo. La alternativa —recalcular los cuatro mínimos dentro del *scope* autonómico— duplicaría
cuantías estatales (AGENTS.md §1.3), y por eso la interfaz recibe el total estatal y resta solo la
porción que el art. 31 bis modifica. El resultado es siempre el mínimo estatal más la diferencia de
300,00 (grado ≥ 33 % y < 65 %) o de 900,00 (grado ≥ 65 %) **por descendiente con discapacidad ya
prorrateado**.

### 1.6 Lo que este fichero NO puede probar, y por qué

- **La escala autonómica y la columna «cuota íntegra» del BOE** (ADR 003 §1.2) no tienen nada que
  comprobar aquí: este ticket no es un tramo de escala, es un mínimo. La escala de La Rioja es
  `LaRioja_scale` (W2-LR-01).
- **No hay `label` ni `exception` en la `catala-metadata` congelada**, y el art. 31 bis no encadena
  excepciones: sustituye cuantías. La única prevalencia del texto —el párrafo segundo del art. 60.2
  sobre el primero para el grado ≥ 65 %— se prueba como valor, no como etiqueta: §2 fija que un
  descendiente con grado ≥ 65 % vale 9.900,00 y no 3.300,00, y que la asistencia de 3.000,00 se suma
  una sola vez aunque concurran el grado y el hecho de necesitar ayuda (§2, casos `..._AtLeast65_With_Assistance`
  y `..._AtLeast65_Without_Assistance`, los dos en 12.900,00).
- **El grado del 33 % y el del 65 %** no son importes ni edades: llegan como
  `Fiscal_types.DisabilityLevel`, una enumeración de tres valores (`None`, `Between33And65`,
  `AtLeast65`). No existe un valor para 32,99 % ni para 64,99 %, de modo que la frontera `u−0,01` de
  ambos porcentajes **no es representable** y su evidencia son los tres escalones de la
  enumeración, que §2 recorre con el resto de los datos constantes.
- **`lives_with_taxpayer`, `non_exempt_annual_income`, `files_declaration` y `declaration_income`**
  son hechos del llamador (art. 58.1 y art. 61.2.ª) y `LaRiojaDescendantsDisabilityAllowance` no los
  vuelve a comprobar (§1.3); en todos los casos van en los valores que hacen generar el mínimo.

## 2. Las dos cuantías, el grado y los gastos de asistencia

Los nueve casos de esta sección tienen un solo descendiente con `taxpayers_sharing_minimum: 1`, de
modo que no hay prorrateo y la salida es el importe legal del descendiente, al céntimo.

| Grado | Asistencia | Cálculo a mano | Esperado |
| :--- | :--- | :--- | ---: |
| sin grado (`None`) | no | art. 60.3: no es persona con discapacidad → sin mínimo | $0.00 |
| 33-64 % (`Between33And65`) | no | 3.300,00 | $3,300.00 |
| 33-64 % (`Between33And65`) | sí | 3.300,00 + 3.000,00 | $6,300.00 |
| ≥ 65 % (`AtLeast65`) | no | 9.900,00 + 3.000,00 (art. 60.2 párr. 2: el grado ya suma asistencia) | $12,900.00 |
| ≥ 65 % (`AtLeast65`) | sí | 9.900,00 + 3.000,00 (una sola vez) | $12,900.00 |

```catala
#[test]
declaration scope Test_LaRioja_LR02_Empty_List:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Empty_List:
  # Lista vacía: no hay descendiente con discapacidad y la suma de una lista vacía es $0.00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_disability_allowance = $0.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_No_Disability_In_The_List:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_No_Disability_In_The_List:
  # Un descendiente de 10 años sin grado acreditado: genera el mínimo del art. 58, no el del
  # art. 60.2 (art. 60.3: persona con discapacidad es grado ≥ 33 %). Cálculo: sin mínimo → $0.00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $0.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Between33And65_No_Assistance:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Between33And65_No_Assistance:
  # Escalón del 33 % (grado ≥ 33 % y < 65 %), sin ayuda de terceras personas: art. 31 bis,
  # 3.300,00 = 3.000,00 + 10 %. Esperado: $3,300.00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $3,300.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Between33And65_With_Assistance:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Between33And65_With_Assistance:
  # Grado 33-64 % que necesita ayuda de terceras personas: art. 60.2 párrafo 2 (cuantía no
  # modificada) → 3.300,00 + 3.000,00 = $6,300.00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $6,300.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_AtLeast65_Without_Assistance:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_AtLeast65_Without_Assistance:
  # Escalón del 65 % sin el hecho de necesitar ayuda: el art. 60.2 párrafo 2 suma los 3.000,00
  # de asistencia también cuando se acredita grado ≥ 65 % («… o un grado … igual o superior al
  # 65 por ciento»). Cálculo: 9.900,00 + 3.000,00 = $12,900.00 (con el 10 % sobre los 12.000,00
  # serían 13.200,00, y con 3.300,00 + 3.000,00 serían 6.300,00).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $12,900.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_AtLeast65_With_Assistance:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_AtLeast65_With_Assistance:
  # Las dos circunstancias del párrafo 2 del art. 60.2 concurren: la ayuda de terceras personas y
  # el grado ≥ 65 %. La asistencia se suma UNA vez: 9.900,00 + 3.000,00 = $12,900.00, no 15.900,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $12,900.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Two_Descendants_33_And_65:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Two_Descendants_33_And_65:
  # Dos descendientes, cada uno de un tramo: 3.300,00 + (9.900,00 + 3.000,00) = $16,200.00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $16,200.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Adult_Descendant_Disability_Any_Age:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Adult_Descendant_Disability_Any_Age:
  # Art. 60.2: «cualquiera que sea su edad». Un descendiente de 30 años con grado 33-64 % aporta
  # el mismo importe que un menor: $3,300.00 (la edad no interviene en esta cuantía).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |1996-01-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $3,300.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Three_Descendants_Mixed:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Three_Descendants_Mixed:
  # Tres descendientes: A 33-64 % con un solo contribuyente (3.300,00 / 1), B ≥ 65 % compartido
  # por dos ((9.900,00 + 3.000,00) / 2 = 6.450,00) y C sin grado (0,00).
  # Cálculo a mano: 3.300,00 + 6.450,00 + 0,00 = $9,750.00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $9,750.00
```

## 3. El divisor del art. 61.1.ª y el céntimo

El prorrateo «por partes iguales» del art. 61.1.ª es el único divisor del *scope*, y ninguno de los
tres importes legales es divisible por siete ni por nueve, de modo que ahí se ve el céntimo.

| Caso | Importe legal | Contribuyentes | División exacta | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| 33-64 % compartido por dos | 3.300,00 | 2 | 1.650,0000 | $1,650.00 |
| 33-64 % compartido por seis | 3.300,00 | 6 | 550,0000 | $550.00 |
| 33-64 % compartido por siete | 3.300,00 | 7 | 471,4286 → al alza del céntimo | $471.43 |
| ≥ 65 % con asistencia compartido por tres | 12.900,00 | 3 | 4.300,0000 | $4,300.00 |
| ≥ 65 % con asistencia compartido por cuatro | 12.900,00 | 4 | 3.225,0000 | $3,225.00 |
| ≥ 65 % sin necesidad de ayuda, por siete | 12.900,00 | 7 | 1.842,8571 | $1,842.86 |
| dos descendientes 33-64 %, cada uno por nueve | 3.300,00 + 3.300,00 | 9 y 9 | 366,6667 + 366,6667 = 733,3333 | $733.33 |

```catala
#[test]
declaration scope Test_LaRioja_LR02_Prorated_Between_Two_Taxpayers:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Prorated_Between_Two_Taxpayers:
  # Art. 61.1.ª: el mínimo «se prorrateará entre ellos por partes iguales».
  # Cálculo a mano: 3.300,00 / 2 = 1.650,00
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_disability_allowance = $1,650.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Prorated_Between_Six_Taxpayers:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Prorated_Between_Six_Taxpayers:
  # Cálculo a mano: 3.300,00 / 6 = 550,00 exactos.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 6 }]
  assertion result.regional_descendants_disability_allowance = $550.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Prorated_By_Seven_Thirty_Three:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Prorated_By_Seven_Thirty_Three:
  # Cálculo a mano: 3.300,00 / 7 = 471,4285714285714 → $471.43 (471,4285 está por debajo de
  # medio céntimo; quien redondee 471,4285 hacia arriba llega al mismo sitio, pero quien trunque a
  # 471,42 falla aquí).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  assertion result.regional_descendants_disability_allowance = $471.43
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Prorated_By_Seven_AtLeast65:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Prorated_By_Seven_AtLeast65:
  # Cálculo a mano: 12.900,00 / 7 = 1.842,857142857143 → $1,842.86 (el céntimo va al alza).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  assertion result.regional_descendants_disability_allowance = $1,842.86
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Prorated_By_Three_AtLeast65_With_Assistance:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Prorated_By_Three_AtLeast65_With_Assistance:
  # Cálculo a mano: (9.900,00 + 3.000,00) / 3 = 4.300,00 exactos.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_disability_allowance = $4,300.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Prorated_By_Four_AtLeast65_With_Assistance:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Prorated_By_Four_AtLeast65_With_Assistance:
  # Cálculo a mano: (9.900,00 + 3.000,00) / 4 = 3.225,00 exactos.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 4 }]
  assertion result.regional_descendants_disability_allowance = $3,225.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_One_Single_Rounding_Over_The_Sum:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_One_Single_Rounding_Over_The_Sum:
  # Caso que distingue un solo redondeo de dos (ADR 003 §3.d.1). Dos descendientes con grado
  # 33-64 % y sin ayuda de terceras personas, cada uno compartido por nueve contribuyentes:
  #   cada uno: 3.300,00 / 9 = 366,6666666666667
  #   suma en decimal        = 733,3333333333333 → $733.33
  # Redondeando cada cuantía a money antes de sumar saldría 366,67 + 366,67 = 733,34.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2014-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 9 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 9 }]
  assertion result.regional_descendants_disability_allowance = $733.33
```

## 4. Divisor a cero (clase `zero_divisor`)

El art. 61.1.ª presupone al menos un contribuyente con derecho al mínimo de esa persona
(`taxpayers_sharing_minimum` ≥ 1). Un `0` está fuera del contrato del `scope` y no puede dividir por
cero: el valor seguro es 1, «por partes iguales» entre un único contribuyente, que es la lectura que
fija el backlog (`decimal of (Integer.max of taxpayers_sharing_minimum, 1)`).

```catala
#[test]
declaration scope Test_LaRioja_LR02_Zero_Sharing_Divisor:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Zero_Sharing_Divisor:
  # Sin contribuyentes con derecho no hay reparto posible; el divisor se blinda a 1 y el
  # descendiente aporta el importe entero: 3.300,00 / max(0, 1) = 3.300,00 → $3,300.00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_descendants_disability_allowance = $3,300.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Zero_Sharing_Divisor_AtLeast65:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Zero_Sharing_Divisor_AtLeast65:
  # El mismo blindaje en el importe alto: (9.900,00 + 3.000,00) / max(0, 1) = 12.900,00 → $12,900.00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_descendants_disability_allowance = $12,900.00
```

## 5. Fechas de borde (clase `boundary_dates`)

La cuantía del art. 31 bis no depende de la edad ni del tiempo transcurrido: el art. 60.2 dice
«cualquiera que sea su edad» y el art. 61.3.ª solo obliga a valorar las circunstancias en la fecha de
devengo. Las fechas de borde lo confirman: ni un nacimiento en el 29 de febrero bisiesto ni un
devengo el último día de un mes alteran un céntimo.

```catala
#[test]
declaration scope Test_LaRioja_LR02_Leap_Day_Birth_End_Of_Month_Accrual:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Leap_Day_Birth_End_Of_Month_Accrual:
  # Nacido el 29 de febrero de 2024 y devengo el 31 de diciembre de 2026 (fin de mes): el cómputo
  # de la edad no interviene en el art. 60.2 («cualquiera que sea su edad») → $3,300.00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $3,300.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Leap_Day_Accrual_Date:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Leap_Day_Accrual_Date:
  # Devengo el 29 de febrero de 2024 y nacimiento el mismo día bisiesto: un día de edad, grado
  # ≥ 65 % → 9.900,00 + 3.000,00 = $12,900.00.
  definition result.accrual_date equals |2024-02-29|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $12,900.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Death_Date_End_Of_Month:
  output result scope LaRioja_minimum.LaRiojaDescendantsDisabilityAllowance
scope Test_LaRioja_LR02_Death_Date_End_Of_Month:
  # Descendiente con grado 33-64 % fallecido el 31 de enero de 2026 (fin de mes). El art. 61.4.ª
  # sustituye «la cuantía» del mínimo por descendientes del art. 58 (2.400,00), no la del mínimo
  # por discapacidad del art. 60.2, que conserva la suya: 3.300,00 → $3,300.00 (§1.4).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-01-31| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_disability_allowance = $3,300.00
```

## 6. El cierre autonómico del art. 56.3 (scope `LaRiojaPersonalAndFamilyAllowance`)

Cada caso de esta sección parte del mínimo estatal completo, que se compone a mano con los arts. 57,
58 y 60.2 LIRPF (5.550,00 generales del contribuyente; 2.400,00 el primer descendiente y 2.700,00 el
segundo, art. 58.1; las cuantías del art. 60.2 por la discapacidad de los descendientes), y aplica
después la resta y la suma del art. 31 bis. La diferencia entre los dos mínimos tiene que ser
exactamente 300,00 por descendiente prorrateado con grado 33-64 % y 900,00 con grado ≥ 65 %.

| Caso | Mínimo estatal | Discapacidad estatal | Discapacidad riojana | Cálculo del cierre | Esperado |
| :--- | ---: | ---: | ---: | :--- | ---: |
| sin descendientes con grado | 5.550,00 | 0,00 | 0,00 | 5.550,00 − 0,00 + 0,00 | $5,550.00 |
| sin descendientes (lista vacía) | 8.250,00 | 0,00 | 0,00 | 8.250,00 − 0,00 + 0,00 | $8,250.00 |
| un descendiente 33-64 % | 10.950,00 | 3.000,00 | 3.300,00 | 10.950,00 − 3.000,00 + 3.300,00 | $11,250.00 |
| un descendiente 33-64 % con asistencia | 13.950,00 | 6.000,00 | 6.300,00 | 13.950,00 − 6.000,00 + 6.300,00 | $14,250.00 |
| un descendiente ≥ 65 % (asistencia incluida) | 19.950,00 | 12.000,00 | 12.900,00 | 19.950,00 − 12.000,00 + 12.900,00 | $20,850.00 |
| un descendiente 33-64 % compartido por dos | 9.450,00 | 1.500,00 | 1.650,00 | 9.450,00 − 1.500,00 + 1.650,00 | $9.600,00 |
| dos descendientes 33-64 % compartidos por dos | 13.650,00 | 3.000,00 | 3.300,00 | 13.650,00 − 3.000,00 + 3.300,00 | $13.950,00 |
| todos los importes a cero | 0,00 | 0,00 | 0,00 | 0,00 − 0,00 + 0,00 | $0.00 |
| mínimo estatal alto con un ≥ 65 % | 100.000,00 | 12.000,00 | 12.900,00 | 100.000,00 − 12.000,00 + 12.900,00 | $100,900.00 |

Composición a mano del mínimo estatal de cada fila:

- **10.950,00** = 5.550,00 (art. 57.1) + 2.400,00 (art. 58.1, primer descendiente) + 3.000,00
  (art. 60.2, 3.000,00 del grado 33-64 %). Riojano: mismo cálculo con 3.300,00 → 11.250,00.
- **13.950,00** = 5.550,00 + 2.400,00 + (3.000,00 + 3.000,00 de asistencia). Riojano:
  5.550,00 + 2.400,00 + (3.300,00 + 3.000,00) = 14.250,00. Diferencia 300,00, la misma que sin
  asistencia: el concepto de asistencia no se modifica.
- **19.950,00** = 5.550,00 + 2.400,00 + (9.000,00 + 3.000,00). Riojano: 5.550,00 + 2.400,00 +
  (9.900,00 + 3.000,00) = 20.850,00. Diferencia 900,00, el 10 % de 9.000,00.
- **9.450,00** = 5.550,00 + 2.400,00 + 3.000,00 / 2 = 5.550,00 + 2.400,00 + 1.500,00. Riojano:
  5.550,00 + 2.400,00 + 3.300,00 / 2 = 9.600,00.
- **13.650,00** = 5.550,00 + (2.400,00 + 2.700,00) + (3.000,00 / 2 + 3.000,00 / 2) =
  5.550,00 + 5.100,00 + 3.000,00. Riojano: 5.550,00 + 5.100,00 + 3.300,00 = 13.950,00.

```catala
#[test]
declaration scope Test_LaRioja_LR02_Closing_No_Disabled_Descendants:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_LaRioja_LR02_Closing_No_Disabled_Descendants:
  # Art. 56.3: 5.550,00 + 0,00 + 0,00 y el art. 31 bis no cambia nada (no hay descendiente con
  # grado) → 5.550,00 − 0,00 + 0,00 = $5,550.00.
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.state_descendants_disability_allowance equals $0.00
  definition result.regional_descendants_disability_allowance equals $0.00
  assertion result.regional_personal_and_family_allowance = $5,550.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Closing_Empty_Descendant_List:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_LaRioja_LR02_Closing_Empty_Descendant_List:
  # Lista de descendientes vacía: el mínimo es el del contribuyente más nada más.
  # 8.250,00 − 0,00 + 0,00 = $8,250.00 (el importe estatal de 8.250,00 podría venir de un mínimo
  # del contribuyente con 65 años incrementado; el cierre solo resta y suma discapacidad).
  definition result.state_personal_and_family_allowance equals $8,250.00
  definition result.state_descendants_disability_allowance equals $0.00
  definition result.regional_descendants_disability_allowance equals $0.00
  assertion result.regional_personal_and_family_allowance = $8,250.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Closing_One_Between33And65:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_LaRioja_LR02_Closing_One_Between33And65:
  # Estatal 5.550,00 + 2.400,00 + 3.000,00 = 10.950,00; riojano 5.550,00 + 2.400,00 + 3.300,00.
  # 10.950,00 − 3.000,00 + 3.300,00 = $11,250.00 (diferencia de 300,00).
  definition result.state_personal_and_family_allowance equals $10,950.00
  definition result.state_descendants_disability_allowance equals $3,000.00
  definition result.regional_descendants_disability_allowance equals $3,300.00
  assertion result.regional_personal_and_family_allowance = $11,250.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Closing_One_Between33And65_Assistance:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_LaRioja_LR02_Closing_One_Between33And65_Assistance:
  # Estatal 5.550,00 + 2.400,00 + (3.000,00 + 3.000,00) = 13.950,00; riojano
  # 5.550,00 + 2.400,00 + (3.300,00 + 3.000,00). 13.950,00 − 6.000,00 + 6.300,00 = $14,250.00:
  # la asistencia no se incrementa, así que la diferencia sigue siendo 300,00.
  definition result.state_personal_and_family_allowance equals $13,950.00
  definition result.state_descendants_disability_allowance equals $6,000.00
  definition result.regional_descendants_disability_allowance equals $6,300.00
  assertion result.regional_personal_and_family_allowance = $14,250.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Closing_One_AtLeast65:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_LaRioja_LR02_Closing_One_AtLeast65:
  # Estatal 5.550,00 + 2.400,00 + (9.000,00 + 3.000,00) = 19.950,00; riojano
  # 5.550,00 + 2.400,00 + (9.900,00 + 3.000,00) = 20.850,00.
  # 19.950,00 − 12.000,00 + 12.900,00 = $20,850.00 (diferencia de 900,00).
  definition result.state_personal_and_family_allowance equals $19,950.00
  definition result.state_descendants_disability_allowance equals $12,000.00
  definition result.regional_descendants_disability_allowance equals $12,900.00
  assertion result.regional_personal_and_family_allowance = $20,850.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Closing_Prorated_Between_Two:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_LaRioja_LR02_Closing_Prorated_Between_Two:
  # Un descendiente 33-64 % compartido por dos: estatal 5.550,00 + 2.400,00 + 1.500,00 = 9.450,00;
  # riojano 5.550,00 + 2.400,00 + 1.650,00. 9.450,00 − 1.500,00 + 1.650,00 = $9.600,00.
  definition result.state_personal_and_family_allowance equals $9,450.00
  definition result.state_descendants_disability_allowance equals $1,500.00
  definition result.regional_descendants_disability_allowance equals $1,650.00
  assertion result.regional_personal_and_family_allowance = $9,600.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Closing_Two_Prorated_Descendants:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_LaRioja_LR02_Closing_Two_Prorated_Descendants:
  # Dos descendientes 33-64 %, cada uno compartido por dos: estatal
  # 5.550,00 + (2.400,00 + 2.700,00) + (1.500,00 + 1.500,00) = 13.650,00; riojano
  # 5.550,00 + 5.100,00 + (1.650,00 + 1.650,00) = 13.950,00.
  # 13.650,00 − 3.000,00 + 3.300,00 = $13,950.00.
  definition result.state_personal_and_family_allowance equals $13,650.00
  definition result.state_descendants_disability_allowance equals $3,000.00
  definition result.regional_descendants_disability_allowance equals $3,300.00
  assertion result.regional_personal_and_family_allowance = $13,950.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Closing_Zero_Everything:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_LaRioja_LR02_Closing_Zero_Everything:
  # Punto $0 del cierre: sin mínimo estatal ni discapacidad no hay nada que restar ni sumar.
  # 0,00 − 0,00 + 0,00 = $0.00 (y el suelo de ADR 003 §4.1 impide que la resta dé negativo).
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.state_descendants_disability_allowance equals $0.00
  definition result.regional_descendants_disability_allowance equals $0.00
  assertion result.regional_personal_and_family_allowance = $0.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Closing_Zero_State_Disability_With_Regional:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_LaRioja_LR02_Closing_Zero_State_Disability_With_Regional:
  # Art. 56.3 sin parte estatal de discapacidad de descendientes pero con la riojana: el cierre
  # suma lo que no resta. 5.550,00 − 0,00 + 3.300,00 = $8,850.00. Un módulo que restara dos veces,
  # o que ignorara `regional_descendants_disability_allowance`, falla aquí.
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.state_descendants_disability_allowance equals $0.00
  definition result.regional_descendants_disability_allowance equals $3,300.00
  assertion result.regional_personal_and_family_allowance = $8,850.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Closing_High_Minimum:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_LaRioja_LR02_Closing_High_Minimum:
  # Importes grandes para descartar cotas ocultas: 100.000,00 − 12.000,00 + 12.900,00 = $100,900.00.
  definition result.state_personal_and_family_allowance equals $100,000.00
  definition result.state_descendants_disability_allowance equals $12,000.00
  definition result.regional_descendants_disability_allowance equals $12,900.00
  assertion result.regional_personal_and_family_allowance = $100,900.00
```

```catala
#[test]
declaration scope Test_LaRioja_LR02_Closing_One_Cent_Difference:
  output result scope LaRioja_minimum.LaRiojaPersonalAndFamilyAllowance
scope Test_LaRioja_LR02_Closing_One_Cent_Difference:
  # El cierre trabaja al céntimo porque sus tres entradas ya vienen redondeadas: un céntimo de más
  # en la parte riojana se conserva en la salida.
  # 10.950,00 − 3.000,00 = 7.950,00 y 7.950,00 + 3.300,01 = $11,250.01.
  definition result.state_personal_and_family_allowance equals $10,950.00
  definition result.state_descendants_disability_allowance equals $3,000.00
  definition result.regional_descendants_disability_allowance equals $3,300.01
  assertion result.regional_personal_and_family_allowance = $11,250.01
```

## 7. Tabla de cobertura de umbrales

| Umbral del BOE | Valor | Frontera probada | Casos | Sección |
| :--- | :--- | :--- | :--- | :--- |
| Grado de discapacidad (art. 60.3) | 33 % | `< 33 %` (`None`) · `≥ 33 %` (`Between33And65`) | `..._No_Disability_In_The_List` · `..._Between33And65_No_Assistance` | §2 |
| Grado de discapacidad (art. 60.2) | 65 % | `33-64 %` · `≥ 65 %` | `..._Between33And65_No_Assistance` · `..._AtLeast65_Without_Assistance` | §2 |
| Importe por descendiente | $3,300.00 | importe exacto · mitad exacta (1.650,00) · un céntimo por debajo/encima del reparto por siete (471,43) | `..._Between33And65_No_Assistance` · `..._Prorated_Between_Two_Taxpayers` · `..._Prorated_By_Seven_Thirty_Three` | §2, §3 |
| Importe por descendiente ≥ 65 % | $9,900.00 | 9.900,00 + 3.000,00 de asistencia, sin duplicarla | `..._AtLeast65_Without_Assistance` · `..._AtLeast65_With_Assistance` | §2 |
| Gastos de asistencia (no modificados) | $3,000.00 | se suma con el hecho · se suma por el grado · no se suma sin ninguno de los dos | `..._Between33And65_With_Assistance` · `..._AtLeast65_Without_Assistance` · `..._Between33And65_No_Assistance` | §2 |
| Participación por contribuyente (art. 61.1.ª) | 1 | 0 (blindado) · 1 · 2 · 3 · 4 · 6 · 7 | `..._Zero_Sharing_Divisor` · `..._Prorated_Between_Two_Taxpayers` · `..._Prorated_By_Seven_Thirty_Three` | §3, §4 |
| Fecha de devengo (art. 61.3.ª) | 31-12-2026 | fin de mes · 29 de febrero bisiesto | `..._Leap_Day_Birth_End_Of_Month_Accrual` · `..._Leap_Day_Accrual_Date` | §5 |
| Fallecimiento (art. 61.4.ª) | 2.400,00 / 1.150,00 | no alcanza al mínimo por discapacidad del art. 60.2 | `..._Death_Date_End_Of_Month` | §5 |
| Diferencia autonómica (art. 31 bis) | +300,00 / +900,00 por descendiente | 300,00 al céntimo · 900,00 al céntimo | `..._Closing_One_Between33And65` · `..._Closing_One_AtLeast65` | §6 |

Clases de entrada del ticket (`edge_classes_strict: true`):

- **`empty_and_singleton_list`**: lista vacía `[]` en `..._Empty_List` (§2) y lista de un solo
  elemento en todos los casos de §2 y §3.
- **`zero_divisor`**: `-- taxpayers_sharing_minimum: 0` en `..._Zero_Sharing_Divisor` y
  `..._Zero_Sharing_Divisor_AtLeast65` (§4).
- **`boundary_dates`**: `|2026-12-31|`, `|2026-01-31|` (fines de mes) y `|2024-02-29|` (29 de
  febrero bisiesto) en §5.

`negative_money` **no** la declara este ticket y este fichero no inventa importes negativos: las
cuatro magnitudes que intervienen (3.300,00, 9.900,00, 3.000,00 y el mínimo del contribuyente) son
cuantías legales positivas y el art. 31 bis no admite un mínimo por discapacidad negativo. Un
descendiente sin grado aporta $0,00 (§2), que es la frontera inferior real del precepto.
