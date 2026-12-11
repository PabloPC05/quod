> Module Canarias_scale
> Using Fiscal_types
> Using Fiscal_math

# Decreto Legislativo 1/2009 (Canarias) art. 18 bis y Ley 35/2006 (LIRPF) arts. 56.2 y 73 a 76. Cuota íntegra autonómica

Cuatro *scope* determinan la cuota íntegra autonómica del IRPF en Canarias:
`CanariasMinimumAllocation` reparte el mínimo personal y familiar autonómico entre las dos bases
liquidables conforme al art. 56.2 LIRPF; `CanariasGeneralScale` aplica la escala del art. 18 bis del
Decreto Legislativo 1/2009 a la base liquidable general con la minoración del art. 74.1.2.º LIRPF, la
especialidad de las anualidades por alimentos del art. 75 LIRPF y el tipo medio del art. 74.2 LIRPF;
`CanariasSavingsScale` aplica la escala del ahorro del art. 76 LIRPF, que no es competencia autonómica
y se transcribe del texto estatal fijado; y `CanariasGrossTax` suma las dos cuotas por el art. 73
LIRPF.

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md`
(Decreto-Legislativo 1/2009, de 21 de abril, por el que se aprueba el Texto Refundido de las
disposiciones legales vigentes dictadas por la Comunidad Autónoma de Canarias en materia de tributos
cedidos, texto consolidado fijado en `sources/MANIFEST.json`, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`) y de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`
(Ley 35/2006, de 28 de noviembre). Ninguno de los artículos 56, 73, 74, 75 y 76 LIRPF figura entre los
preceptos con reforma de efectos 1-1-2027 que enumera `sources/README.md`, y la norma canaria fijada
está consolidada a 1 de enero de 2026 sin redacción de 2027 que aislar: la redacción de los ficheros
de `2026/` es la vigente durante el ejercicio 2026. Se omiten las notas de consolidación
`<small>` que el BOE intercala entre los párrafos —historial de reformas y no texto articulado
(`sources/README.md`), y en el modo literario de Catala una línea que empieza por `>` es código—,
igual que hacen los módulos de la Oleada 1 y del resto de la Oleada 2.

Las escalas de este módulo no se declaran aquí: se aplican con `Fiscal_math.ProgressiveScale`, que
recibe la tabla de tramos (`Fiscal_math.ScaleBracket`) y la base y devuelve la cuota. Lo que aporta el
módulo son la tabla del art. 18 bis y las reglas de reparto del mínimo y de minoración de los arts.
56.2 y 73 a 76 LIRPF.

## Artículo 18 bis. Escala autonómica.

Escala transcrita de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` líneas 793 a 821 (redacción
de la disposición final 11.17 de la Ley 9/2025, de 23 de diciembre, con efectos 1 de enero de 2025).

###### Artículo 18 bis. Escala autonómica.

La escala autonómica aplicable a la base liquidable general, a la que se refiere el artículo 74.1 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, en redacción dada por la Ley 39/2010, de 22 de diciembre, de Presupuestos Generales del Estado para el año 2011, será la siguiente:

| Tramos | Base liquidable – Desde euros | Cuota íntegra – En euros | Resto base liquidable – Hasta euros | Tipo aplicable – % |
| --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 13.748,00 | 9,00 |
| 2 | 13.748,00 | 1.237,32 | 5.674,00 | 11,50 |
| 3 | 19.422,00 | 1.889,83 | 16.502,00 | 14,00 |
| 4 | 35.924,00 | 4.200,11 | 21.642,00 | 18,50 |
| 5 | 57.566,00 | 8.203,88 | 35.702,00 | 23,50 |
| 6 | 93.268,00 | 16.593,85 | 30.477,00 | 25,00 |
| 7 | 123.745,00 | 24.213,1 | en adelante | 26,00 |

## Artículo 56. Mínimo personal y familiar.

Apartado 2, transcrito de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2100 a 2115: es
la regla que reparte el mínimo autonómico entre las dos bases liquidables.

###### Artículo 56. Mínimo personal y familiar.

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

## Artículo 73. Cuota íntegra autonómica.

Transcrito de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2630 a 2632.

###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

## Artículo 74. Escala autonómica del Impuesto.

Transcrito de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2634 a 2655.

###### Artículo 74. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.

## Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Transcrito de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2656 a 2667.

###### Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

## Artículo 76. Tipo de gravamen del ahorro.

Transcrito de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2668 a 2702.

###### Artículo 76. Tipo de gravamen del ahorro.

La parte de base liquidable del ahorro que exceda, en su caso, del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta ley, será gravada de la siguiente forma:

1.º A la base liquidable del ahorro se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable del ahorro correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta ley, la escala prevista en el número 1.º anterior.

#### Sección 2.ª Determinación de la cuota líquida autonómica

## Interfaz pública

Es la `catala-metadata` congelada por el Planner para el ticket `W2-CA-01`
(`docs/wave2_backlog/canarias.json`, huella
`e25450bf9370c1d1f4b6149c2e427234411f673219d855df15c59ace1337c84a`), reproducida completa y sin
cambios: las diez líneas de sub-scope que el esqueleto dejó comentadas van ya declaradas dentro de su
bloque.

```catala-metadata
declaration scope CanariasMinimumAllocation:
  # Art. 56.2 LIRPF: el mínimo personal y familiar forma parte primero de la base
  # liquidable general y, por el resto, de la del ahorro.
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 18 quater: mínimo personal y familiar autonómico del ejercicio.
  input regional_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output regional_minimum_in_general_base content money
  output regional_minimum_in_savings_base content money

declaration scope CanariasGeneralScale:
  # Art. 18 bis: escala autonómica de la base liquidable general, siete tramos del 9 % al
  # 26 % (redacción de la disposición final 11.17 de la Ley 9/2025, con efectos 1-1-2025).
  # Art. 74.1.1.º LIRPF: se aplican los tipos aprobados por la Comunidad.
  input general_taxable_base content money
  # Art. 18 quater: mínimo personal y familiar autonómico total.
  input regional_personal_and_family_allowance content money
  # Art. 74.1.2.º LIRPF: parte de la base liquidable general correspondiente al mínimo.
  input regional_minimum_in_general_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k) y derecho de
  # los hijos al mínimo por descendientes del art. 58.
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal art_75_applies content boolean
  internal food_annuities_allowance_increase content money
  internal art_75_minimum_subtraction_base content money
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  food_annuities_scale scope Fiscal_math.ProgressiveScale
  remaining_general_base_scale scope Fiscal_math.ProgressiveScale
  art_75_minimum_scale scope Fiscal_math.ProgressiveScale
  # La cuota es la resta de dos importes de escala ya redondeados al céntimo por
  # `Fiscal_math.ProgressiveScale`, sin cadena en `decimal` (ADR 003 §3.c.2).
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output regional_general_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio general autonómico «expresado con dos decimales», como
  # fracción en [0, 1] (ADR 003 §3.e.2) y `Absent` si la base liquidable general es cero
  # (ADR 003 §3.e.4).
  output regional_general_average_tax_rate content optional of decimal

declaration scope CanariasSavingsScale:
  # Art. 76 LIRPF: la escala del ahorro no es competencia autonómica; se aplica la del
  # texto estatal fijado, modulada por el mínimo del art. 56.3.
  input savings_taxable_base content money
  input regional_minimum_in_savings_base content money
  internal regional_savings_scale_tax content money
  internal regional_savings_minimum_tax content money
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  output regional_savings_scale content list of Fiscal_math.ScaleBracket
  output regional_savings_gross_tax content money

declaration scope CanariasGrossTax:
  # Art. 73 LIRPF: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías
  # resultantes de aplicar los tipos de gravamen ... a la base liquidable general y del
  # ahorro, respectivamente».
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 18 quater: mínimo personal y familiar autonómico.
  input regional_personal_and_family_allowance content money
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  minimum_allocation_scope scope CanariasMinimumAllocation
  general_scale_scope scope CanariasGeneralScale
  savings_scale_scope scope CanariasSavingsScale
  internal regional_minimum_in_general_base content money
  internal regional_minimum_in_savings_base content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```

## 1. Reparto del mínimo personal y familiar autonómico (art. 56.2 LIRPF)

El art. 56.2 reparte el mínimo entre las dos bases liquidables y el art. 56.3 lo modula con los
importes aprobados por la Comunidad Autónoma, que en Canarias fija el art. 18 quater del Decreto
Legislativo 1/2009 (`Canarias_minimum`, W2-CA-02): 5.606 euros anuales con carácter general en su
apartado Uno.a). El reparto se calcula una sola vez y se pasa a las dos escalas como entrada, igual
que hace `State_gross_tax.StateGrossTax` con el mínimo estatal.

Los tres párrafos del art. 56.2 son un solo reparto continuo: el mínimo forma parte de la base general
cuando esta es superior a su importe; cuando es inferior, forma parte de la base general por el importe
de esta última y de la base del ahorro por el resto; y sin base liquidable general (párrafo tercero)
pasa íntegro al ahorro, que es el caso extremo del segundo.

```catala
scope CanariasMinimumAllocation:
  # Art. 56.2, párrafo primero: cuando la base liquidable general es superior al
  # importe del mínimo personal y familiar autonómico, el mínimo forma parte de ella.
  label regional_minimum_in_general_base_rule_art_56_2
  definition regional_minimum_in_general_base equals
    regional_personal_and_family_allowance

  # Art. 56.2, párrafo segundo: cuando la base liquidable general es inferior al
  # mínimo, este forma parte de la base general solo por el importe de la base. El
  # párrafo tercero (sin base liquidable general) es el caso de base cero y queda
  # cubierto por esta misma regla: el mínimo íntegro pasa al ahorro.
  label regional_minimum_in_general_base_limited_by_general_base_art_56_2
  exception regional_minimum_in_general_base_rule_art_56_2
  definition regional_minimum_in_general_base
  under condition regional_personal_and_family_allowance > general_taxable_base
  # Una base liquidable general negativa (arts. 48.a y 50.3 LIRPF) es el supuesto del
  # párrafo tercero, «cuando no exista base liquidable general»: el mínimo no puede
  # formar parte de ella por un importe negativo y pasa íntegro al ahorro.
  consequence equals Money.max of $0, general_taxable_base

  # Art. 56.2, párrafo segundo: «y de la base liquidable del ahorro por el resto».
  definition minimum_not_in_general_base equals
    regional_personal_and_family_allowance - regional_minimum_in_general_base

  # El resto no puede exceder de la base a la que se aplica: si el mínimo supera
  # también la base del ahorro, la parte correspondiente al mínimo es toda la base.
  # El suelo de $0 cierra los dos flancos: la parte del mínimo nunca es negativa —ni
  # cuando el resto lo es, por un mínimo autonómico fuera de dominio, ni cuando la base
  # del ahorro llega negativa— y nunca supera la base positiva a la que se aplica
  # (ADR 003 §4.1).
  definition regional_minimum_in_savings_base equals
    Money.max of ($0,
                  (Money.min of minimum_not_in_general_base, savings_taxable_base))
```

## 2. Escala autonómica sobre la base liquidable general (art. 18 bis y arts. 74 y 75 LIRPF)

Tabla del art. 18 bis, tramo a tramo y con el límite de cada tramo en el tramo inferior: la columna
«Base liquidable – Desde euros» es el límite inferior del tramo, la columna «Resto base liquidable –
Hasta euros» su amplitud y la columna «Tipo aplicable – %» su tipo. La primera columna («Tramos») es
una numeración de la tabla, no un dato del cálculo, y la columna «Cuota íntegra – En euros» no se
guarda: es el resultado del cálculo y se contrasta con él en los tests, límite a límite.

```catala
scope CanariasGeneralScale:
  # Art. 18 bis: la tabla, tramo a tramo, tal como figura en el texto fijado y con el
  # límite de cada tramo en el tramo inferior.
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $13,748.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $13,748.00 -- bracket_width: Present content $5,674.00 -- applicable_rate: 11.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $19,422.00 -- bracket_width: Present content $16,502.00 -- applicable_rate: 14% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,924.00 -- bracket_width: Present content $21,642.00 -- applicable_rate: 18.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $57,566.00 -- bracket_width: Present content $35,702.00 -- applicable_rate: 23.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $93,268.00 -- bracket_width: Present content $30,477.00 -- applicable_rate: 25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $123,745.00 -- bracket_width: Absent -- applicable_rate: 26% }
  ]

  # Art. 75: satisfacen anualidades por alimentos a sus hijos, los hijos no tienen
  # derecho al mínimo por descendientes y el importe de las anualidades es inferior a la
  # base liquidable general. Las tres condiciones son literales del precepto; la segunda
  # se escribe como negación porque el art. 75 exige «sin derecho a la aplicación por
  # estos últimos del mínimo por descendientes», no porque exista un supuesto anterior
  # que se silencie.
  definition art_75_applies equals
    food_annuities_to_children > $0
    and not children_entitled_to_descendants_allowance
    and food_annuities_to_children < general_taxable_base

  # Art. 75: el mínimo personal y familiar se incrementa en 1.980 euros anuales.
  definition food_annuities_allowance_increase equals $1,980.00

  # Art. 75: parte de la base liquidable general correspondiente al mínimo incrementado.
  # No puede exceder de la propia base, por el mismo motivo por el que el art. 74.1.2.º
  # solo alcanza a «la parte de la base liquidable general correspondiente al mínimo».
  definition art_75_minimum_subtraction_base equals
    Money.min of
      (regional_personal_and_family_allowance + food_annuities_allowance_increase),
      (Money.max of $0, general_taxable_base)

  # Art. 74.1.1.º: la escala sobre toda la base liquidable general.
  definition base_scale.scale_brackets equals regional_general_scale
  definition base_scale.base_amount equals general_taxable_base

  # Art. 74.1.2.º: la escala sobre la parte de la base correspondiente al mínimo.
  definition minimum_scale.scale_brackets equals regional_general_scale
  definition minimum_scale.base_amount equals regional_minimum_in_general_base

  # Art. 75: la escala sobre el importe de las anualidades.
  definition food_annuities_scale.scale_brackets equals regional_general_scale
  definition food_annuities_scale.base_amount equals food_annuities_to_children

  # Art. 75: la escala sobre el resto de la base liquidable general.
  definition remaining_general_base_scale.scale_brackets equals regional_general_scale
  definition remaining_general_base_scale.base_amount equals
    general_taxable_base - food_annuities_to_children

  # Art. 75: la escala sobre la parte de la base correspondiente al mínimo incrementado
  # en 1.980 euros.
  definition art_75_minimum_scale.scale_brackets equals regional_general_scale
  definition art_75_minimum_scale.base_amount equals art_75_minimum_subtraction_base

  # Art. 74.1.1.º y 2.º: cuota de la escala sobre la base, minorada en la cuota de la
  # escala sobre la parte de la base que corresponde al mínimo personal y familiar
  # autonómico. La cuota es la resta de dos importes de escala, ambos ya redondeados al
  # céntimo por `Fiscal_math.ProgressiveScale`: no hay cadena en `decimal` que arrastrar
  # (ADR 003 §3.c.2).
  label regional_general_gross_tax_rule_art_74_1
  definition regional_general_gross_tax equals
    base_scale.scale_gross_tax - minimum_scale.scale_gross_tax

  # Art. 75: escala aplicada separadamente a las anualidades y al resto de la base
  # liquidable general, con minoración del mínimo incrementado en 1.980 euros y «sin que
  # pueda resultar negativa como consecuencia de tal minoración».
  label food_annuities_specialty_art_75
  exception regional_general_gross_tax_rule_art_74_1
  definition regional_general_gross_tax
  under condition art_75_applies
  consequence equals
    Money.max of $0,
      (food_annuities_scale.scale_gross_tax
        + remaining_general_base_scale.scale_gross_tax
        - art_75_minimum_scale.scale_gross_tax)

  # Art. 74.2: tipo medio de gravamen general autonómico, «expresado con dos decimales».
  # Se devuelve como fracción en [0, 1] —dos decimales del porcentaje son cuatro de la
  # fracción—, que es la única representación del tipo en el proyecto (ADR 003 §3.e.2,
  # divergencia D-4). El cociente no existe cuando no hay base liquidable general, y el
  # precepto no define entonces ningún tipo medio: se devuelve `Absent` en lugar de
  # inventar un valor (ADR 003 §3.e.4, divergencia D-5).
  definition regional_general_average_tax_rate equals
    if general_taxable_base <= $0 then Absent
    else
      Present content
        (Decimal.round_to_decimal of
          ((decimal of regional_general_gross_tax) / (decimal of general_taxable_base)), 4)
```

## 3. Escala del ahorro (art. 76 LIRPF)

La escala del ahorro no es competencia autonómica: se transcribe la tabla del texto estatal fijado y la
única intervención de la Comunidad es la parte del mínimo que el art. 56.2 atribuye a la base del
ahorro, que entra como `regional_minimum_in_savings_base` ya repartida por
`CanariasMinimumAllocation`.

```catala
scope CanariasSavingsScale:
  # Art. 76, número 1.º: la tabla, tramo a tramo, tal como figura en el texto estatal
  # fijado.
  definition regional_savings_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $6,000.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $6,000.00 -- bracket_width: Present content $44,000.00 -- applicable_rate: 10.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 11.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $100,000.00 -- applicable_rate: 13.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 15% }
  ]

  # Art. 76, número 1.º: la escala sobre toda la base liquidable del ahorro.
  definition base_scale.scale_brackets equals regional_savings_scale
  definition base_scale.base_amount equals savings_taxable_base

  # Art. 76, número 2.º: la escala sobre la parte de la base correspondiente al mínimo.
  definition minimum_scale.scale_brackets equals regional_savings_scale
  definition minimum_scale.base_amount equals regional_minimum_in_savings_base

  # Art. 76, número 1.º: cuota de la escala sobre toda la base del ahorro.
  definition regional_savings_scale_tax equals base_scale.scale_gross_tax

  # Art. 76, número 2.º: cuota de la escala sobre la parte correspondiente al mínimo.
  definition regional_savings_minimum_tax equals minimum_scale.scale_gross_tax

  # Art. 76, números 1.º y 2.º: cuota de la base del ahorro, minorada en la cuota de la
  # escala sobre la parte correspondiente al mínimo. La resta es exacta sobre dos
  # importes de escala ya redondeados (ADR 003 §3.c.2).
  label regional_savings_gross_tax_rule_art_76_1
  definition regional_savings_gross_tax equals
    regional_savings_scale_tax - regional_savings_minimum_tax
```

## 4. Cuota íntegra autonómica (art. 73 LIRPF)

```catala
scope CanariasGrossTax:
  # Art. 56.2: reparto del mínimo autonómico entre las dos bases liquidables.
  definition minimum_allocation_scope.general_taxable_base equals general_taxable_base
  definition minimum_allocation_scope.savings_taxable_base equals savings_taxable_base
  definition minimum_allocation_scope.regional_personal_and_family_allowance equals
    regional_personal_and_family_allowance

  definition regional_minimum_in_general_base equals
    minimum_allocation_scope.regional_minimum_in_general_base
  definition regional_minimum_in_savings_base equals
    minimum_allocation_scope.regional_minimum_in_savings_base

  # Art. 18 bis y arts. 74 y 75 sobre la base liquidable general.
  definition general_scale_scope.general_taxable_base equals general_taxable_base
  definition general_scale_scope.regional_personal_and_family_allowance equals
    regional_personal_and_family_allowance
  definition general_scale_scope.regional_minimum_in_general_base equals
    regional_minimum_in_general_base
  definition general_scale_scope.food_annuities_to_children equals
    food_annuities_to_children
  definition general_scale_scope.children_entitled_to_descendants_allowance equals
    children_entitled_to_descendants_allowance

  # Art. 76 sobre la base liquidable del ahorro.
  definition savings_scale_scope.savings_taxable_base equals savings_taxable_base
  definition savings_scale_scope.regional_minimum_in_savings_base equals
    regional_minimum_in_savings_base

  # Art. 73: la cuota íntegra autonómica es la suma de las cuantías resultantes de
  # aplicar los tipos de los arts. 74 y 76 a las bases liquidables general y del ahorro,
  # respectivamente.
  definition regional_general_gross_tax equals
    general_scale_scope.regional_general_gross_tax

  definition regional_savings_gross_tax equals
    savings_scale_scope.regional_savings_gross_tax

  label regional_gross_tax_rule_art_73
  definition regional_gross_tax equals
    regional_general_gross_tax + regional_savings_gross_tax
```

## 5. Notas de modelado

1. **Art. 18 bis — la tabla y el defecto del tramo 7.** La escala se transcribe con sus cuatro
   columnas de datos y se modela con `Fiscal_math.ProgressiveScale`, sin reimplementar la aritmética
   (`AGENTS.md` §1.1 y §5). El texto fijado imprime «24.213,1» en la columna «Cuota íntegra» del tramo
   7: es un defecto de la tabla consolidada, porque 16.593,85 + 30.477,00 × 25 % = 24.213,10 y la
   columna no cerraría con un decimal; el tramo entra con su límite y su tipo y el cálculo devuelve
   24.213,10, que es lo que se contrasta en los tests. El resto de la columna cierra al céntimo
   (13.748,00 × 9 % = 1.237,32; 1.237,32 + 5.674,00 × 11,5 % = 1.889,83; 1.889,83 + 16.502,00 × 14 %
   = 4.200,11; 4.200,11 + 21.642,00 × 18,5 % = 8.203,88; 8.203,88 + 35.702,00 × 23,5 % = 16.593,85), lo
   que confirma que el límite de cada tramo pertenece al tramo inferior (ADR 003 §1.2).
2. **Art. 74.1.2.º — cuota de la base menos cuota del mínimo.** La cuota de la base liquidable general
   es la escala aplicada a toda la base menos la escala aplicada a la parte de esa base que corresponde
   al mínimo autonómico, literalmente el número 1.º seguido del número 2.º. No se simplifica a
   escala(base − mínimo) aunque el resultado coincida para una escala progresiva: el texto manda
   aplicar la escala dos veces y la diferencia es lo que `Fiscal_math.ProgressiveScale` devuelve en
   cada aplicación, con su redondeo por tramo.
3. **Art. 75 — anualidades por alimentos.** La especialidad exige tres hechos: que se satisfagan
   anualidades del art. 7.k por importe positivo, que los hijos no tengan derecho al mínimo por
   descendientes del art. 58 y que el importe de las anualidades sea **inferior** a la base liquidable
   general (`<`, ADR 003 §1.1). El mínimo de la minoración se incrementa en 1.980 euros y se recorta a
   la base. La cláusula «sin que pueda resultar negativa» se aplica con `Money.max`, no con una
   condición negativa sobre otra regla (`AGENTS.md` §1.2).
4. **Art. 74.2 — tipo medio de gravamen.** Se divide la cuota del apartado 1 por la base liquidable
   general y se expresa el cociente como fracción en `[0, 1]` con cuatro decimales de fracción
   (`Decimal.round_to_decimal`): los dos decimales del porcentaje que pide el precepto son cuatro de la
   fracción (9,55 % = `0.0955`), de modo que el resultado es el mismo y la unidad es la única que usa el
   proyecto (ADR 003 §3.e.2, divergencia D-4). El cociente no existe con base cero y la ley no fija
   entonces ningún tipo medio, así que la salida es `optional of decimal` con `Absent` en ese único
   caso y en el de base negativa (ADR 003 §3.e.4, divergencia D-5).
5. **Redondeo.** Todas las cuotas se obtienen de `Fiscal_math.ProgressiveScale` y su redondeo es el
   nativo de `money` en Catala 1.3.2, documentado en `src/core/fiscal_types.catala_en.md` §4: cada
   producto redondea al céntimo. La cuota autonómica es la resta de dos importes de escala y la suma del
   art. 73, de dos cuotas: las operaciones son exactas sobre importes ya redondeados, así que no hay
   cadena en `decimal` que arrastrar (ADR 003 §3.c.2 y §3.d.1). El único redondeo propio del módulo es
   el del tipo medio (nota 4), que es un tipo y no un importe.
6. **Art. 76 — la escala del ahorro no se modula por Comunidad.** Se transcribe la tabla del texto
   estatal fijado; la única intervención autonómica en la base del ahorro es la parte del mínimo del
   art. 56.3 que el art. 56.2 le atribuye, y esa parte entra como `input` ya repartida.
7. **Art. 73 — la cuota de cada tipo de renta.** Además de la suma, `CanariasGrossTax` publica la cuota
   de la base liquidable general y la de la del ahorro, que son las que el art. 80.2 necesita para
   diferenciar el tipo de gravamen de cada tipo de renta (ADR 003 §3.e.5) y las que consume
   `Canarias_tax_liability` como cuota íntegra autonómica. La suma es exacta sobre dos importes ya
   redondeados; el art. 73 no lleva cláusula de no negatividad y no se le añade ninguna.
8. **Mínimo autonómico como entrada y bases fuera de dominio.** El mínimo personal y familiar
   autonómico lo publica `Canarias_minimum` (W2-CA-02, art. 18 quater) y este módulo no lo recalcula ni
   comprueba su importe: los tests usan 5.606,00 (art. 18 quater.Uno.a) como valor de ejemplo. Una base
   liquidable general negativa (arts. 48.a y 50.3 LIRPF) se conserva en la cadena y el módulo la trata
   como el párrafo tercero del art. 56.2 a efectos del mínimo, con cuota cero porque la escala no grava
   por debajo de `$0`. Una base del ahorro negativa es un dato fuera de dominio de los arts. 50.1 y
   50.2 LIRPF: el reparto la acota con el suelo de `$0` y no se inventa un supuesto regulado (ADR 003
   §4.1 y §4.4).
