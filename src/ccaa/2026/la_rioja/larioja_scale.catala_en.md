> Module LaRioja_scale
> Using Fiscal_types
> Using Fiscal_math

# W2-LR-01 — Escala autonómica del IRPF: base liquidable general, base del ahorro y cuota íntegra (art. 31)

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md`
(`BOE-A-2017-13750`, commit `6342b51e829deabc0e0147bf848b84ec08e7c152`, fijado en
`sources/MANIFEST.json`): Ley 10/2017, de 27 de octubre, por la que se consolidan las disposiciones
legales de la Comunidad Autónoma de La Rioja en materia de impuestos propios y tributos cedidos, y de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006, de 28 de noviembre, del Impuesto sobre
la Renta de las Personas Físicas). Las notas `<small>` de consolidación del BOE se transcriben sin el
`>` inicial con que el propio BOE las cita, porque Catala lee cualquier `>` al principio de línea como
directiva de módulo.

Cuatro *scope* determinan la cuota íntegra autonómica: `LaRiojaMinimumAllocation` reparte el mínimo
personal y familiar autonómico entre las dos bases liquidables conforme al art. 56.2 LIRPF;
`LaRiojaGeneralScale` aplica la tabla del art. 31 de la Ley 10/2017 a la base liquidable general con
la minoración del art. 74.1.2.º LIRPF, la especialidad de las anualidades por alimentos del art. 75
LIRPF y el tipo medio del art. 74.2 LIRPF; `LaRiojaSavingsScale` aplica la escala del ahorro del
art. 76.1.º LIRPF, que no es competencia autonómica y se transcribe del texto estatal fijado; y
`LaRiojaGrossTax` suma las dos cuotas por el art. 73 LIRPF.

La `catala-metadata` congelada por el Planner para el ticket `W2-LR-01`
(`docs/wave2_backlog/la_rioja.json`, huella
`bda2d98d2c4d0f72b7ebcfcaea05390f0d327699def76f3ac7b7c314a11826fe`), reproducida completa y sin
cambios:

```catala-metadata
declaration scope LaRiojaMinimumAllocation:
  # Art. 31 de la Ley 10/2017 y art. 74.1.2.º LIRPF: la escala autonómica se aplica a la base
  # liquidable general y la cuota resultante se minora en el importe derivado de aplicar la
  # misma escala a la parte de la base liquidable general correspondiente al mínimo personal y
  # familiar (art. 56.2 LIRPF, cuyo párrafo tercero es el caso de base general cero).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 31 bis y arts. 56.3, 57 a 60 LIRPF: mínimo personal y familiar autonómico del ejercicio.
  input regional_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output regional_minimum_in_general_base content money
  output regional_minimum_in_savings_base content money

declaration scope LaRiojaGeneralScale:
  # Art. 31: tabla de ocho filas, del 8 % al 27 % (redacción del art. 1.1 de la Ley 13/2023).
  input general_taxable_base content money
  input regional_personal_and_family_allowance content money
  # Art. 74.1.2.º LIRPF: parte de la base liquidable general correspondiente al mínimo.
  input regional_minimum_in_general_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k LIRPF) y derecho de
  # los hijos a la aplicación del mínimo por descendientes del art. 58.
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal art_75_applies content boolean
  internal scale_base content money
  internal full_scale_gross_tax content money
  internal minimum_scale_gross_tax content money
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output regional_general_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio de gravamen general autonómico, expresado con dos decimales.
  output regional_general_average_tax_rate content optional of decimal

declaration scope LaRiojaSavingsScale:
  # Art. 76.1.º LIRPF: la Ley 10/2017 no ha aprobado escala propia para la base liquidable del
  # ahorro, así que se aplica la estatal del número 1.º con la minoración del número 2.º.
  input savings_taxable_base content money
  input regional_minimum_in_savings_base content money
  internal art_76_scale content list of Fiscal_math.ScaleBracket
  internal full_scale_gross_tax content money
  internal minimum_scale_gross_tax content money
  output regional_savings_scale content list of Fiscal_math.ScaleBracket
  output regional_savings_gross_tax content money

declaration scope LaRiojaGrossTax:
  # Art. 73 LIRPF: la cuota íntegra autonómica es la suma de las cuotas de la base liquidable
  # general y de la del ahorro.
  input general_base_regional_gross_tax content money
  input savings_base_regional_gross_tax content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```

## Artículo 31. Escala autonómica.

Conforme a lo previsto en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, la escala autonómica en el impuesto sobre la renta de las personas físicas será la siguiente (en euros):

| Base liquidable hasta | Cuota íntegra | Resto base liquidable hasta | Tipo porcentaje aplicable |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.450,00 | 8,00 |
| 12.450,00 | 996,00 | 7.750,00 | 10,60 |
| 20.200,00 | 1.817,50 | 15.000,00 | 13,60 |
| 35.200,00 | 3.857,50 | 4.800,00 | 17,80 |
| 40.000,00 | 4.711,90 | 10.000,00 | 18,30 |
| 50.000,00 | 6.541,90 | 10.000,00 | 19,00 |
| 60.000,00 | 8.441,90 | 60.000,00 | 24,50 |
| 120.000,00 | 23.141,90 | En adelante | 27,00 |

<small>Se modifica por el art. 1.1 de la Ley 13/2023, de 28 de diciembre. [Ref. BOE-A-2024-1778](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1778)</small>

<small>Se modifica el apartado 1 por el art. 1.1 de la Ley 2/2020, de 30 de enero. [Ref. BOE-A-2020-1939](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-1939)</small>

La tabla transcrita es la vigente durante el ejercicio 2026: la redacción de la primera de las dos
notas —el art. 1.1 de la Ley 13/2023, de 28 de diciembre— es la que el texto fijado lleva en el
cuerpo del artículo, y el fichero de `sources/ccaa/2026/la_rioja/` no contiene ninguna redacción con
efectos 1 de enero de 2027.

Los ocho tramos se cierran entre sí y la columna «Cuota íntegra» lo comprueba al céntimo, que es la
prueba aritmética de que el límite de cada tramo pertenece al tramo inferior
(`docs/ADR/003-convenciones-de-modelado.md` §1.2): 12.450,00 × 8 % = 996,00; 996,00 + 7.750,00 ×
10,6 % = 1.817,50; 1.817,50 + 15.000,00 × 13,6 % = 3.857,50; 3.857,50 + 4.800,00 × 17,8 % = 4.711,90;
4.711,90 + 10.000,00 × 18,3 % = 6.541,90; 6.541,90 + 10.000,00 × 19 % = 8.441,90; 8.441,90 +
60.000,00 × 24,5 % = 23.141,90; y por encima de 120.000,00, el 27 %.

## Artículo 56. Mínimo personal y familiar.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

## Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

## Artículo 74. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.

## Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

## Artículo 76. Tipo de gravamen del ahorro.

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

La tabla del número 1.º también cierra al céntimo en cada límite —6.000,00 × 9,5 % = 570,00;
570,00 + 44.000,00 × 10,5 % = 5.190,00; 5.190,00 + 150.000,00 × 11,5 % = 22.440,00; 22.440,00 +
100.000,00 × 13,5 % = 35.940,00; y por encima de 300.000,00, el 15 %—, y La Rioja no ha aprobado
ninguna escala propia para esta base, así que la tabla se transcribe del texto estatal.

## 1. Reparto del mínimo personal y familiar autonómico (art. 56.2 LIRPF)

El art. 56.2 reparte el mínimo entre las dos bases liquidables y el art. 56.3 lo modula con los
importes aprobados por la Comunidad Autónoma, que en La Rioja fija el art. 31 bis de la Ley 10/2017
(`LaRioja_minimum`, W2-LR-02). El reparto se calcula una sola vez y se pasa a las dos escalas como
entrada, igual que hace `State_gross_tax.StateGrossTax` con el mínimo estatal.

Los tres párrafos del art. 56.2 son un solo reparto continuo: el mínimo forma parte de la base general
cuando esta es superior a su importe; cuando es inferior, forma parte de la base general por el importe
de esta última y de la base del ahorro por el resto; y sin base liquidable general (párrafo tercero)
pasa íntegro al ahorro, que es el caso extremo del segundo.

```catala
scope LaRiojaMinimumAllocation:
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
  # Es el mismo recorte que aplica `StateGrossTax` al mínimo estatal. El suelo de $0
  # cierra los dos flancos: la parte del mínimo nunca es negativa —ni cuando el resto
  # lo es, por un mínimo autonómico fuera de dominio, ni cuando la base del ahorro
  # llega negativa— y nunca supera la base positiva a la que se aplica (ADR 003 §4.1).
  definition regional_minimum_in_savings_base equals
    Money.max of ($0,
                  (Money.min of minimum_not_in_general_base, savings_taxable_base))
```

## 2. Escala autonómica sobre la base liquidable general (art. 31 y arts. 74 y 75 LIRPF)

El art. 74.1 aplica la escala en dos pasos: primero a toda la base liquidable general (número 1.º) y
después a la parte de esa base que corresponde al mínimo personal y familiar autonómico (número 2.º),
de forma que la cuota es la diferencia entre ambas aplicaciones. La base liquidable general es un dato
del módulo de las reducciones (W1-14) y el mínimo autonómico lo fija `LaRioja_minimum` (W2-LR-02);
este *scope* no recalcula ninguno de los dos y recibe la parte de la base correspondiente al mínimo ya
repartida por `LaRiojaMinimumAllocation`.

Las anualidades por alimentos del art. 75 obligan a aplicar la escala por separado al importe de las
anualidades y al resto de la base, y a minorar la suma en la escala del mínimo incrementado en 1.980
euros anuales, sin resultado negativo. Esa cifra es del texto estatal y no se modifica por ninguna
norma autonómica.

```catala
scope LaRiojaGeneralScale:
  # Art. 31: la tabla, tramo a tramo, tal como figura en el cuerpo del artículo de la
  # Ley 10/2017 y con el límite de cada tramo en el tramo inferior.
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 8% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 10.6% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 13.6% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $4,800.00 -- applicable_rate: 17.8% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $40,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 18.3% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Present content $60,000.00 -- applicable_rate: 24.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Absent -- applicable_rate: 27% }
  ]

  # Art. 75: satisfacen anualidades por alimentos a sus hijos, los hijos no tienen
  # derecho al mínimo por descendientes y el importe de las anualidades es inferior a
  # la base liquidable general. Las tres condiciones son literales del precepto; la
  # segunda se escribe como negación porque el art. 75 exige «sin derecho a la
  # aplicación por estos últimos del mínimo por descendientes», no porque exista un
  # supuesto anterior que se silencie (`AGENTS.md` §1.2).
  definition art_75_applies equals
    food_annuities_to_children > $0
    and not (children_entitled_to_descendants_allowance)
    and food_annuities_to_children < general_taxable_base

  # Art. 74.1.1.º: la base a la que se aplica la escala del número 1.º es la base
  # liquidable general.
  label scale_base_rule_art_74_1_1
  definition scale_base equals general_taxable_base

  # Art. 75: la escala se aplica «separadamente al importe de las anualidades por
  # alimentos y al resto de la base liquidable general», así que la aplicación del
  # número 1.º sobre el resto deja de ser la de toda la base.
  label scale_base_food_annuities_art_75
  exception scale_base_rule_art_74_1_1
  definition scale_base
  under condition art_75_applies
  consequence equals general_taxable_base - food_annuities_to_children

  # Art. 74.1.1.º: cuota de la escala sobre la base. La tabla se aplica con la misma
  # expresión que `Fiscal_math.ProgressiveScale` —exceso sobre el suelo del tramo
  # acotado con `Money.max`, amplitud del tramo con `Money.min`, producto por el tipo
  # del tramo y suma de los importes ya redondeados—, porque la `catala-metadata`
  # congelada de este ticket declara los internos y no el sub-*scope* del núcleo
  # aritmético (nota 2 de §5). Cada producto redondea al céntimo con el redondeo
  # nativo de `money`, igual que el núcleo, así que la cuota es la misma.
  label full_scale_gross_tax_rule_art_74_1_1
  definition full_scale_gross_tax equals
    Money.sum of
      (map each bracket among regional_general_scale to
        let base_excess equals
          Money.max of (scale_base - bracket.bracket_floor), $0
        in
        let taxable_amount equals
          match bracket.bracket_width with pattern
          -- Absent: base_excess
          -- Present content width: Money.min of base_excess, width
        in
        bracket.applicable_rate * taxable_amount)

  # Art. 75: «aplicarán la escala ... separadamente al importe de las anualidades por
  # alimentos y al resto de la base liquidable general». La cuantía total es la suma de
  # las dos aplicaciones y no la de una sola sobre la base entera.
  label full_scale_gross_tax_food_annuities_art_75
  exception full_scale_gross_tax_rule_art_74_1_1
  definition full_scale_gross_tax
  under condition art_75_applies
  consequence equals
    Money.sum of
      (map each bracket among regional_general_scale to
        let base_excess equals
          Money.max of (food_annuities_to_children - bracket.bracket_floor), $0
        in
        let taxable_amount equals
          match bracket.bracket_width with pattern
          -- Absent: base_excess
          -- Present content width: Money.min of base_excess, width
        in
        bracket.applicable_rate * taxable_amount)
    + Money.sum of
      (map each bracket among regional_general_scale to
        let base_excess equals
          Money.max of (scale_base - bracket.bracket_floor), $0
        in
        let taxable_amount equals
          match bracket.bracket_width with pattern
          -- Absent: base_excess
          -- Present content width: Money.min of base_excess, width
        in
        bracket.applicable_rate * taxable_amount)

  # Art. 74.1.2.º: la escala sobre la parte de la base liquidable general que
  # corresponde al mínimo personal y familiar autonómico. Bajo el art. 75 esa parte es
  # el mínimo «incrementado en 1.980 euros anuales», sin exceder de la propia base: el
  # art. 74.1.2.º solo alcanza a «la parte de la base liquidable general
  # correspondiente al mínimo».
  definition minimum_scale_gross_tax equals
    Money.sum of
      (map each bracket among regional_general_scale to
        let minimum_base equals
          if art_75_applies then
            Money.min of
              (regional_personal_and_family_allowance + $1,980.00),
              (Money.max of $0, general_taxable_base)
          else regional_minimum_in_general_base
        in
        let base_excess equals
          Money.max of (minimum_base - bracket.bracket_floor), $0
        in
        let taxable_amount equals
          match bracket.bracket_width with pattern
          -- Absent: base_excess
          -- Present content width: Money.min of base_excess, width
        in
        bracket.applicable_rate * taxable_amount)

  # Art. 74.1.1.º y 2.º: cuota de la escala sobre la base, minorada en la cuota de la
  # escala sobre la parte de la base que corresponde al mínimo personal y familiar
  # autonómico. La cuota es la resta de dos importes de escala, ambos ya redondeados al
  # céntimo tramo a tramo: no hay cadena en `decimal` que arrastrar (ADR 003 §3.c.2).
  label regional_general_gross_tax_rule_art_74_1
  definition regional_general_gross_tax equals
    full_scale_gross_tax - minimum_scale_gross_tax

  # Art. 75: cuantía total de las dos aplicaciones, minorada en la escala del mínimo
  # incrementado en 1.980 euros y «sin que pueda resultar negativa como consecuencia de
  # tal minoración». La cláusula se aplica con `Money.max` sobre el resultado y no con
  # una condición negativa sobre la regla base (`AGENTS.md` §1.2).
  label food_annuities_specialty_art_75
  exception regional_general_gross_tax_rule_art_74_1
  definition regional_general_gross_tax
  under condition art_75_applies
  consequence equals
    Money.max of $0, (full_scale_gross_tax - minimum_scale_gross_tax)

  # Art. 74.2: tipo medio de gravamen general autonómico, «expresado con dos
  # decimales». Se devuelve como fracción en [0, 1] —dos decimales del porcentaje son
  # cuatro de la fracción—, que es la única representación del tipo en el proyecto
  # (ADR 003 §3.e.2, divergencia D-4). El cociente no existe cuando no hay base
  # liquidable general, y el precepto no define entonces ningún tipo medio: se devuelve
  # `Absent` en lugar de inventar un valor (ADR 003 §3.e.4, divergencia D-5).
  definition regional_general_average_tax_rate equals
    if general_taxable_base <= $0 then Absent
    else
      Present content
        (Decimal.round_to_decimal of
          ((decimal of regional_general_gross_tax) / (decimal of general_taxable_base)), 4)
```

## 3. Escala del ahorro (art. 76 LIRPF)

La Ley 10/2017 no aprueba una escala autonómica para la base liquidable del ahorro: su art. 31 solo
regula la tabla de la base liquidable general. El art. 76 LIRPF no es, por tanto, competencia de la
Comunidad Autónoma y su tabla se transcribe tal cual del texto estatal fijado. Los números 1.º y 2.º
siguen el esquema del art. 74.1: la escala se aplica a la base liquidable del ahorro y la cuantía se
minora en la que resulta de aplicarla a la parte de esa base que corresponde al mínimo autonómico, que
el art. 56.2 deja en el ahorro solo por el resto que no cabe en la base general. El art. 76 no contiene
cláusula de no negatividad porque esa parte nunca supera la base a la que se aplica
(`regional_minimum_in_savings_base` es una entrada ya recortada por `LaRiojaMinimumAllocation`).

```catala
scope LaRiojaSavingsScale:
  # Art. 76, número 1.º: la tabla, tramo a tramo, tal como figura en el texto estatal
  # fijado. Es la escala del número 1.º —la de los contribuyentes con residencia
  # habitual en territorio español—, no la del número 2 —reservada a quienes tienen su
  # residencia habitual en el extranjero—.
  definition art_76_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $6,000.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $6,000.00 -- bracket_width: Present content $44,000.00 -- applicable_rate: 10.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 11.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $100,000.00 -- applicable_rate: 13.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 15% }
  ]

  # Art. 76, número 1.º: la escala del ahorro es una salida del *scope*, para que el
  # llamador pueda reconstruir la cuota sin volver al texto legal.
  definition regional_savings_scale equals art_76_scale

  # Art. 76, número 1.º: cuota de la escala sobre toda la base liquidable del ahorro,
  # con la misma expresión de `Fiscal_math.ProgressiveScale` (nota 2 de §5).
  definition full_scale_gross_tax equals
    Money.sum of
      (map each bracket among art_76_scale to
        let base_excess equals
          Money.max of (savings_taxable_base - bracket.bracket_floor), $0
        in
        let taxable_amount equals
          match bracket.bracket_width with pattern
          -- Absent: base_excess
          -- Present content width: Money.min of base_excess, width
        in
        bracket.applicable_rate * taxable_amount)

  # Art. 76, número 2.º: cuota de la escala sobre la parte de la base del ahorro
  # correspondiente al mínimo autonómico.
  definition minimum_scale_gross_tax equals
    Money.sum of
      (map each bracket among art_76_scale to
        let base_excess equals
          Money.max of (regional_minimum_in_savings_base - bracket.bracket_floor), $0
        in
        let taxable_amount equals
          match bracket.bracket_width with pattern
          -- Absent: base_excess
          -- Present content width: Money.min of base_excess, width
        in
        bracket.applicable_rate * taxable_amount)

  # Art. 76, números 1.º y 2.º: cuota de la base del ahorro, minorada en la cuota de la
  # escala sobre la parte correspondiente al mínimo. La resta es exacta sobre dos
  # importes de escala ya redondeados (ADR 003 §3.c.2).
  label regional_savings_gross_tax_rule_art_76_1
  definition regional_savings_gross_tax equals
    full_scale_gross_tax - minimum_scale_gross_tax
```

## 4. Cuota íntegra autonómica (art. 73 LIRPF)

El art. 73 suma las dos cuotas. La `catala-metadata` congelada recibe las dos por separado —las publica
`LaRiojaGeneralScale` y `LaRiojaSavingsScale`, y son las que el art. 80.2 LIRPF necesita para
diferenciar el tipo de gravamen de cada tipo de renta (ADR 003 §3.e.5)—, así que este *scope* no
encadena sub-*scope*: suma, y además publica cada sumando por separado.

```catala
scope LaRiojaGrossTax:
  # Art. 73: cuota de la base liquidable general (art. 74 LIRPF).
  definition regional_general_gross_tax equals general_base_regional_gross_tax

  # Art. 73: cuota de la base liquidable del ahorro (art. 76 LIRPF).
  definition regional_savings_gross_tax equals savings_base_regional_gross_tax

  # Art. 73: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías
  # resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos
  # 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente».
  label regional_gross_tax_rule_art_73
  definition regional_gross_tax equals
    regional_general_gross_tax + regional_savings_gross_tax
```

## 5. Notas de modelado

1. **Precondiciones del llamador.** `general_taxable_base` y `savings_taxable_base` son bases
   liquidables de los arts. 50.1 y 50.2 LIRPF. La general puede ser negativa (arts. 48.a y 50.3) y su
   tratamiento está en el módulo: `LaRiojaMinimumAllocation` la acota a `$0` al repartir el mínimo
   (párrafo tercero del art. 56.2) y la tabla no grava importe alguno por debajo de `$0` porque el
   exceso de cada tramo se acota con `Money.max`, de modo que una base negativa da cuota cero y tipo
   medio `Absent`. No se corrige ningún dato fuera de esos supuestos: un mínimo autonómico negativo o
   un reparto del mínimo que exceda la base son errores de quien llama (ADR 003 §4.4).
2. **Los escalones se aplican con la expresión de `Fiscal_math.ProgressiveScale`.** La
   `catala-metadata` congelada de este ticket declara tres internos —`scale_base`,
   `full_scale_gross_tax` y `minimum_scale_gross_tax`— y no los sub-*scope* de
   `Fiscal_math.ProgressiveScale`, que es como los declaran los módulos de la Oleada 2A
   (`Andalucia_scale`, `Galicia_scale`). Catala 1.3.2 solo admite la declaración de un sub-*scope* en
   el bloque `catala-metadata`, que la spec congela y este rol no puede tocar, así que el módulo
   reproduce **la misma expresión** del núcleo aritmético, tramo a tramo: exceso sobre el suelo del
   tramo acotado con `Money.max`, amplitud del tramo con `Money.min` y producto por el tipo del tramo,
   sumado con `Money.sum`. El resultado es idéntico al del sub-*scope* genérico, con su mismo redondeo
   por tramo (`src/core/fiscal_math.catala_en.md` §4), y así lo comprueba la columna «Cuota íntegra»
   del BOE en los tests de frontera.
3. **Art. 74.1.2.º — cuota de la base menos cuota del mínimo.** La cuota de la base liquidable general
   es `escala(base) − escala(parte de la base correspondiente al mínimo)`, literalmente el número 1.º
   seguido del número 2.º. No se simplifica a `escala(base − mínimo)` aunque el resultado coincida para
   una escala progresiva: el texto manda aplicar la escala dos veces y la diferencia es el importe que
   resulta de cada aplicación.
4. **Art. 75 — anualidades por alimentos.** La especialidad exige tres hechos: que se satisfagan
   anualidades del art. 7.k por importe positivo, que los hijos no tengan derecho al mínimo por
   descendientes del art. 58 y que el importe de las anualidades sea **inferior** a la base liquidable
   general (`<`, ADR 003 §1.1). Las dos aplicaciones de la escala se hacen por separado —anualidades y
   resto de la base—, el mínimo de la minoración se incrementa en 1.980 euros y se recorta a la base, y
   la cláusula «sin que pueda resultar negativa» se aplica con `Money.max`, no con una condición
   negativa sobre otra regla (`AGENTS.md` §1.2).
5. **Art. 74.2 — tipo medio de gravamen.** Se divide la cuota del apartado 1 por la base liquidable
   general y se expresa el cociente como fracción en `[0, 1]` con cuatro decimales de fracción
   (`Decimal.round_to_decimal`): los dos decimales del porcentaje que pide el precepto son cuatro de la
   fracción (`19,25 %` = `0.1925`), de modo que el resultado es el mismo y la unidad es la única que usa
   el proyecto (ADR 003 §3.e.2, divergencia D-4). El cociente no existe con base cero y la ley no fija
   entonces ningún tipo medio, así que la salida es `optional of decimal` con `Absent` en ese único
   caso y en el de base negativa (ADR 003 §3.e.4, divergencia D-5). Bajo el art. 75 el divisor sigue
   siendo la base liquidable general completa, que es literalmente el divisor del precepto.
6. **Redondeo.** Cada aplicación de la tabla suma importes ya redondeados al céntimo, que es el
   redondeo nativo de `money` en Catala 1.3.2 (`src/core/fiscal_types.catala_en.md` §4). La cuota
   autonómica es la resta de dos importes de escala y la suma del art. 73 de dos cuotas; las tres
   operaciones son exactas sobre importes ya redondeados, así que no hay cadena en `decimal` que
   arrastrar (ADR 003 §3.c.2 y §3.d.1). El único redondeo propio del módulo es el del tipo medio
   (nota 5), que es un tipo y no un importe.
7. **Art. 73 — la cuota de cada tipo de renta.** Además de la suma, `LaRiojaGrossTax` publica la cuota
   de la base liquidable general y la de la del ahorro, que son las que el art. 80.2 necesita para
   diferenciar el tipo de gravamen de cada tipo de renta (ADR 003 §3.e.5) y las que consumirá
   `LaRioja_tax_liability` como cuota íntegra autonómica.
8. **Art. 76 — la escala del ahorro no se modula por Comunidad.** Se transcribe la tabla del texto
   estatal fijado; la única intervención autonómica en la base del ahorro es la parte del mínimo del
   art. 56.3 que el art. 56.2 le atribuye, y esa parte entra como `input` ya repartida.
9. **Art. 31 ter — deflactación automática.** El art. 31 ter de la Ley 10/2017 prevé una deflactación
   de la escala cuando el IPC de La Rioja de diciembre supere el 3 %, pero no hay escala deflactada
   aprobada para 2026: la tabla vigente es la del art. 31 (redacción de la Ley 13/2023) y la salida
   `regional_general_scale` publica exactamente esos ocho tramos. Se modelará cuando exista la tabla
   deflactada publicada.
10. **Fuera de alcance.** El mínimo personal y familiar autonómico (art. 31 bis) lo fija
    `LaRioja_minimum` (W2-LR-02); las deducciones del art. 32 y la cuota líquida autonómica del art. 77
    LIRPF son de otros tickets. Este módulo recibe el mínimo ya cuantificado y devuelve la cuota
    íntegra autonómica.
