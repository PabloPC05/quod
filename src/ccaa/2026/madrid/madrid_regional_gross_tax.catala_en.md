> Module Madrid_regional_gross_tax
> Using Fiscal_math
> Using State_gross_tax

# W2-M-01 — Escala autonómica, cuota íntegra autonómica general y del ahorro y modulación del mínimo (art. 1 del Decreto Legislativo 1/2010 y arts. 73, 74 y 76 LIRPF)

Este módulo cierra el primer tramo del gravamen autonómico de la Comunidad de Madrid: la tabla
del art. 1 del Decreto Legislativo 1/2010 y las tres reglas estatales que la aplican (arts. 73, 74
y 75 LIRPF) más la que fija el gravamen del ahorro (art. 76 LIRPF). Tres *scope* lo cubren:
`MadridGeneralScale`, que aplica la tabla autonómica a la base liquidable general con la minoración
del mínimo del art. 74.1.2.º y la especialidad de las anualidades por alimentos del art. 75;
`MadridSavingsScale`, que aplica a la base del ahorro la escala del art. 76 LIRPF reutilizando la
tabla estatal del art. 66.1 porque esa escala no está cedida; y `MadridGrossTax`, que reparte el
mínimo personal y familiar autonómico entre las dos bases por el art. 56.2 y suma las dos cuotas
por el art. 73.

El texto legal se copia literalmente de las dos normas fijadas en `sources/MANIFEST.json`: la LIRPF
(`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`) y el Decreto Legislativo 1/2010 de la Comunidad
de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, commit `3541f55f`). Ninguno de los
preceptos del ticket figura entre los que `sources/README.md` declara con redacción de efectos 1 de
enero de 2027, y la norma madrileña no contiene ninguna nota «Téngase en cuenta» con efectos 2027
(comprobado sobre sus 2.070 renglones), de modo que la redacción fijada es la vigente en el
ejercicio 2026.

Las escalas no se declaran aquí como tipo propio: se aportan como `list of
Fiscal_math.ScaleBracket` y se aplican con `Fiscal_math.ProgressiveScale`, que devuelve la cuota de
la tabla (`docs/CATALA_1X_SPEC.md` §3 y `src/core/fiscal_math.catala_en.md`). Este módulo aporta
únicamente la tabla del art. 1, la reutilización de la tabla del art. 66.1 y las reglas de reparto y
minoración de los arts. 56.2, 73, 74, 75 y 76.

## Artículo 1 del Decreto Legislativo 1/2010. Escala autonómica.

La redacción vigente de la tabla es la que introdujo el art. único.1 de la Ley 13/2023, de 15 de
diciembre (nota de consolidación del texto fijado), aplicable a los períodos impositivos iniciados
desde el 1 de enero de 2023.

La escala autonómica en el impuesto sobre la renta de las personas físicas es la siguiente:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto Base Liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 13.362,22 | 8,50 |
| 13.362,22 | 1.135,79 | 5.642,41 | 10,70 |
| 19.004,63 | 1.739,53 | 16.421,05 | 12,80 |
| 35.425,68 | 3.841,42 | 21.894,72 | 17,40 |
| 57.320,40 | 7.651,10 | en adelante | 20,50 |

## Artículo 56.2 de la LIRPF. Mínimo personal y familiar.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

## Artículo 73 de la LIRPF. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

## Artículo 74 de la LIRPF. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.

## Artículo 75 de la LIRPF. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

## Artículo 76 de la LIRPF. Tipo de gravamen del ahorro.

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

## 1. Escala autonómica sobre la base liquidable general (arts. 74 y 75 LIRPF)

El art. 74.1 aplica la tabla del art. 1 en dos pasos, igual que el art. 63.1 estatal: primero a
toda la base liquidable general (número 1.º) y después a la parte de esa base que corresponde al
mínimo personal y familiar autonómico (número 2.º), de manera que la cuota es la diferencia entre
las dos aplicaciones. La base liquidable general y la parte de ella que corresponde al mínimo
entran como datos: la primera viene de los módulos de las bases liquidables y la segunda la reparte
`MadridGrossTax` por el art. 56.2, de modo que este *scope* no recalcula ninguno de los dos.

El art. 75 añade una especialidad sobre la misma tabla cuando el contribuyente satisface anualidades
por alimentos a los hijos de la letra k) del art. 7 y los hijos no aplican el mínimo por
descendientes del art. 58: la escala se aplica por separado al importe de las anualidades y al resto
de la base liquidable general, la cuantía total se minora con la escala aplicada a la parte de la
base correspondiente al mínimo incrementado en 1.980 euros anuales y el resultado se acota a cero.
Es el espejo autonómico exacto del art. 64 estatal de `State_gross_tax`, que sigue el mismo patrón
con la misma estructura de sub-*scope*.

```catala-metadata
declaration scope MadridGeneralScale:
  # Art. 74.1.1.º LIRPF: escala autonómica del art. 1 de la norma fijada.
  input general_taxable_base content money
  # Art. 74.1.2.º LIRPF y art. 56.2: parte de la base liquidable general que
  # corresponde al mínimo personal y familiar autonómico.
  input minimum_in_general_base content money
  # Art. 75 LIRPF (anualidades por alimentos a favor de los hijos), espejo autonómico
  # del art. 64 estatal: mismo patrón que `GaliciaGeneralScale` (añadido por el
  # Integrador, Oleada 2A).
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
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output general_base_regional_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio de gravamen general autonómico, en fracción.
  output general_average_tax_rate content optional of decimal
```

```catala
scope MadridGeneralScale:
  # Art. 1 del Decreto Legislativo 1/2010: la tabla, tramo a tramo, tal como figura
  # en el texto fijado. El límite de cada tramo pertenece al tramo inferior, que es
  # la aritmética interna de la tabla (ADR 003 §1.2) y lo que exige
  # `Fiscal_math.ProgressiveScale`.
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $13,362.22 -- applicable_rate: 8.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $13,362.22 -- bracket_width: Present content $5,642.41 -- applicable_rate: 10.7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $19,004.63 -- bracket_width: Present content $16,421.05 -- applicable_rate: 12.8% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,425.68 -- bracket_width: Present content $21,894.72 -- applicable_rate: 17.4% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $57,320.40 -- bracket_width: Absent -- applicable_rate: 20.5% }
  ]

  # Art. 75: satisfacen anualidades por alimentos a sus hijos de la letra k) del
  # art. 7, los hijos no tienen derecho al mínimo por descendientes del art. 58 y el
  # importe de las anualidades es inferior a la base liquidable general. Las tres
  # condiciones son las del precepto; la negación de la segunda es el literal «sin
  # derecho a la aplicación por estos últimos del mínimo por descendientes», no un
  # atajo contra un `Conflict`, y la comparación estricta traduce «inferior a».
  definition art_75_applies equals
    food_annuities_to_children > $0
    and not children_entitled_to_descendants_allowance
    and food_annuities_to_children < general_taxable_base

  # Art. 75: el mínimo personal y familiar se incrementa en 1.980 euros anuales.
  definition food_annuities_allowance_increase equals $1,980.00

  # Art. 75: parte de la base liquidable general correspondiente al mínimo
  # incrementado. No puede exceder de la propia base, por el mismo motivo por el que
  # el art. 74.1.2.º solo alcanza a «la parte de la base liquidable general
  # correspondiente al mínimo».
  definition art_75_minimum_subtraction_base equals
    Money.min of (minimum_in_general_base + food_annuities_allowance_increase), (Money.max of $0, general_taxable_base)

  # Art. 74.1.1.º: la escala autonómica sobre toda la base liquidable general.
  definition base_scale.scale_brackets equals regional_general_scale
  definition base_scale.base_amount equals general_taxable_base

  # Art. 74.1.2.º: la escala sobre la parte de la base correspondiente al mínimo.
  definition minimum_scale.scale_brackets equals regional_general_scale
  definition minimum_scale.base_amount equals minimum_in_general_base

  # Art. 75: la escala sobre el importe de las anualidades por alimentos.
  definition food_annuities_scale.scale_brackets equals regional_general_scale
  definition food_annuities_scale.base_amount equals food_annuities_to_children

  # Art. 75: la escala sobre el resto de la base liquidable general.
  definition remaining_general_base_scale.scale_brackets equals regional_general_scale
  definition remaining_general_base_scale.base_amount equals
    general_taxable_base - food_annuities_to_children

  # Art. 75: la escala sobre la parte de la base correspondiente al mínimo
  # incrementado en 1.980 euros anuales.
  definition art_75_minimum_scale.scale_brackets equals regional_general_scale
  definition art_75_minimum_scale.base_amount equals art_75_minimum_subtraction_base

  # Art. 74.1.1.º y 2.º: cuota de la escala sobre la base, minorada en la cuota de la
  # escala sobre la parte de la base que corresponde al mínimo personal y familiar
  # autonómico. No se simplifica a `escala(base − mínimo)`: el texto manda aplicar la
  # escala dos veces y cada aplicación redondea sus tramos.
  label general_base_regional_gross_tax_rule_art_74_1
  definition general_base_regional_gross_tax equals
    base_scale.scale_gross_tax - minimum_scale.scale_gross_tax

  # Art. 75: escala aplicada separadamente a las anualidades y al resto de la base
  # liquidable general, con minoración del mínimo incrementado en 1.980 euros y
  # «sin que pueda resultar negativa como consecuencia de tal minoración».
  label food_annuities_specialty_art_75
  exception general_base_regional_gross_tax_rule_art_74_1
  definition general_base_regional_gross_tax
  under condition art_75_applies
  consequence equals
    Money.max of $0,
      (food_annuities_scale.scale_gross_tax
        + remaining_general_base_scale.scale_gross_tax
        - art_75_minimum_scale.scale_gross_tax)

  # Art. 74.2: tipo medio de gravamen general autonómico, «expresado con dos
  # decimales». Se devuelve como fracción en [0, 1] —dos decimales del porcentaje son
  # cuatro de la fracción—, que es la única representación del tipo en el proyecto
  # (ADR 003 §3.e.2): así lo hacen `State_gross_tax` para el art. 63.2 y
  # `Differential_deductions` y `Withholdings` para los suyos. El cociente no existe
  # cuando no hay base liquidable general (denominador cero) y el precepto no define
  # entonces ningún tipo medio: se devuelve `Absent` en lugar de inventar un valor
  # (ADR 003 §3.e.4).
  definition general_average_tax_rate equals
    if general_taxable_base <= $0 then Absent
    else
      Present content
        (Decimal.round_to_decimal of
          ((decimal of general_base_regional_gross_tax) / (decimal of general_taxable_base)), 4)
```

## 2. Escala del ahorro sobre la base liquidable del ahorro (art. 76 LIRPF)

El art. 76 no es materia cedida: las comunidades autónomas no pueden modificar la tributación del
ahorro y la tabla del apartado 1 es la misma del art. 66.1 LIRPF. Por eso este *scope* no copia
tramos —una copia se desincronizaría en cuanto el legislador estatal cambiara la tabla— y llama como
sub-*scope* a `State_gross_tax.StateSavingsScale`, que es quien publica la tabla fijada y quien ya la
contrasta límite a límite contra la columna «Cuota íntegra» del BOE. Lo que sí es autonómico y por
tanto se calcula aquí es la composición de la cuota: los números 1.º y 2.º del art. 76 aplican la
escala a la base del ahorro y la minoran en la que resulta de aplicarla a la parte de esa base que
corresponde al mínimo autonómico del art. 56.3, que llega ya repartida por `MadridGrossTax`.

```catala-metadata
declaration scope MadridSavingsScale:
  # Art. 76 LIRPF: la escala del ahorro no está cedida; su tabla es la del
  # art. 66.1 y la publica State_gross_tax.StateSavingsScale.
  input savings_taxable_base content money
  input minimum_in_savings_base content money
  savings_scale_source scope State_gross_tax.StateSavingsScale
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  internal regional_savings_scale content list of Fiscal_math.ScaleBracket
  output savings_base_regional_gross_tax content money
```

```catala
scope MadridSavingsScale:
  # Art. 76.1.º: la escala estatal del art. 66.1, aplicada a la base del ahorro.
  definition savings_scale_source.savings_taxable_base equals savings_taxable_base
  definition savings_scale_source.minimum_in_savings_base equals minimum_in_savings_base

  # Art. 76.1.º: la tabla que publica `State_gross_tax` para el art. 66.1, sin
  # duplicarla en el módulo autonómico.
  definition regional_savings_scale equals savings_scale_source.state_savings_scale

  # Art. 76.1.º: la escala sobre toda la base liquidable del ahorro.
  definition base_scale.scale_brackets equals regional_savings_scale
  definition base_scale.base_amount equals savings_taxable_base

  # Art. 76.2.º: la escala sobre la parte de la base correspondiente al mínimo.
  definition minimum_scale.scale_brackets equals regional_savings_scale
  definition minimum_scale.base_amount equals minimum_in_savings_base

  # Art. 76.1.º y 2.º: cuota de la escala sobre la base del ahorro, minorada en la
  # cuota de la escala sobre la parte correspondiente al mínimo autonómico. El
  # precepto no lleva cláusula de no negatividad porque la parte correspondiente al
  # mínimo nunca supera la base a la que se aplica: `minimum_in_savings_base` es una
  # entrada ya recortada por `MadridGrossTax`.
  label savings_base_regional_gross_tax_rule_art_76
  definition savings_base_regional_gross_tax equals
    base_scale.scale_gross_tax - minimum_scale.scale_gross_tax
```

## 3. Cuota íntegra autonómica (arts. 73 y 56.3 LIRPF)

El art. 73 suma las dos cuotas. Antes hay que formar el mínimo autonómico y repartirlo entre las dos
bases liquidables. El mínimo autonómico es el resultado de sumar los cuatro conceptos que el art. 56.3
remite a los arts. 57 a 60 con los importes que apruebe la comunidad: los mínimos del contribuyente,
por descendientes, por ascendientes y por discapacidad de los arts. 2, 2 bis, 2 ter y 2 quater del
Decreto Legislativo 1/2010. Cada uno llega ya calculado por su ticket y aquí solo se suman. El
reparto entre las dos bases es el del art. 56.2, el mismo que aplica `State_gross_tax.StateGrossTax`
en el lado estatal: el mínimo forma parte de la base liquidable general cuando esta es superior a su
importe; cuando es inferior, forma parte de la base general por el importe de esta última y de la
base del ahorro por el resto; y sin base liquidable general, forma parte íntegramente de la base del
ahorro. Los tres párrafos son un solo reparto continuo y el tercero es el caso extremo del segundo.

```catala-metadata
declaration scope MadridGrossTax:
  # Art. 73 LIRPF: cuota íntegra autonómica = cuota de la base general
  # (art. 74) + cuota de la base del ahorro (art. 76).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 56.3 LIRPF: los cuatro mínimos autonómicos de los arts. 2 a 2 quater.
  input regional_taxpayer_personal_allowance content money
  input regional_descendants_allowance content money
  input regional_ascendants_allowance content money
  input regional_disability_allowance content money
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal minimum_not_in_general_base content money
  general_base_scale scope MadridGeneralScale
  savings_base_scale scope MadridSavingsScale
  output regional_personal_and_family_allowance content money
  output minimum_in_general_base content money
  output minimum_in_savings_base content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```

```catala
scope MadridGrossTax:
  # Art. 56.3: el mínimo personal y familiar es la suma del mínimo del contribuyente
  # y de los mínimos por descendientes, ascendientes y discapacidad, con los importes
  # que aprueba la Comunidad de Madrid (arts. 2, 2 bis, 2 ter y 2 quater del Decreto
  # Legislativo 1/2010). Cada concepto llega ya calculado por su ticket.
  definition regional_personal_and_family_allowance equals
    regional_taxpayer_personal_allowance
    + regional_descendants_allowance
    + regional_ascendants_allowance
    + regional_disability_allowance

  # Art. 56.2, párrafo primero: cuando la base liquidable general es superior al
  # importe del mínimo personal y familiar, el mínimo forma parte de ella.
  label minimum_in_general_base_rule_art_56_2
  definition minimum_in_general_base equals regional_personal_and_family_allowance

  # Art. 56.2, párrafo segundo: cuando la base liquidable general es inferior al
  # mínimo, este forma parte de la base general solo por el importe de la base. El
  # párrafo tercero (sin base liquidable general) es el caso de base cero y queda
  # cubierto por esta misma regla: el mínimo íntegro pasa al ahorro.
  label minimum_in_general_base_limited_by_general_base_art_56_2
  exception minimum_in_general_base_rule_art_56_2
  definition minimum_in_general_base
  under condition regional_personal_and_family_allowance > general_taxable_base
  # Una base liquidable general negativa (arts. 48.a y 50.3) es el supuesto del
  # párrafo tercero, «cuando no exista base liquidable general»: el mínimo no puede
  # formar parte de ella por un importe negativo y pasa íntegro al ahorro (ADR 003
  # §4.1).
  consequence equals Money.max of $0, general_taxable_base

  # Art. 56.2, párrafo segundo: «y de la base liquidable del ahorro por el resto».
  definition minimum_not_in_general_base equals
    regional_personal_and_family_allowance - minimum_in_general_base

  # El resto no puede exceder de la base a la que se aplica: si el mínimo supera
  # también la base del ahorro, la parte correspondiente al mínimo es toda la base.
  # El suelo de $0 cierra los dos flancos: la parte del mínimo nunca es negativa —ni
  # cuando el resto lo es, por un mínimo autonómico fuera de dominio, ni cuando la
  # base del ahorro llega negativa— y nunca supera la base positiva a la que se
  # aplica (ADR 003 §4.1 y nota 6).
  definition minimum_in_savings_base equals
    Money.max of ($0,
                  (Money.min of minimum_not_in_general_base, savings_taxable_base))

  # Arts. 74 y 75 sobre la base liquidable general.
  definition general_base_scale.general_taxable_base equals general_taxable_base
  definition general_base_scale.minimum_in_general_base equals minimum_in_general_base
  definition general_base_scale.food_annuities_to_children equals
    food_annuities_to_children
  definition general_base_scale.children_entitled_to_descendants_allowance equals
    children_entitled_to_descendants_allowance

  # Art. 76 sobre la base liquidable del ahorro.
  definition savings_base_scale.savings_taxable_base equals savings_taxable_base
  definition savings_base_scale.minimum_in_savings_base equals minimum_in_savings_base

  # Art. 73: la cuota íntegra autonómica es la suma de las cuantías resultantes de
  # aplicar los tipos de los arts. 74 y 76 a la base liquidable general y del ahorro,
  # respectivamente.
  label regional_gross_tax_rule_art_73
  definition regional_general_gross_tax equals
    general_base_scale.general_base_regional_gross_tax

  definition regional_savings_gross_tax equals
    savings_base_scale.savings_base_regional_gross_tax

  definition regional_gross_tax equals
    regional_general_gross_tax + regional_savings_gross_tax
```

## 4. Notas de modelado

1. **Art. 1 — tabla con amplitudes de céntimos impares.** Las cinco filas del art. 1 tienen
   límites y amplitudes con céntimos (13.362,22; 5.642,41; 16.421,05; 21.894,72), a diferencia de la
   escala estatal del art. 63.1, cuyas amplitudes son euros enteros. `Fiscal_math` advierte de que
   con amplitudes de céntimos la suma de los importes redondeados por tramo puede separarse un
   céntimo del redondeo de la suma exacta
   (`src/core/fiscal_math.catala_en.md` §4.3) y ninguna norma de `sources/` fija ese redondeo. En
   esta tabla no ocurre: cada tramo produce un importe exacto en céntimos hasta el límite probado y
   la cuota coincide con la columna «Cuota íntegra» del BOE en los cuatro límites (1.135,79;
   1.739,53; 3.841,42; 7.651,10), que es lo que contrastan los tests. No se añade ninguna corrección
   que el texto no manda.
2. **Art. 74.1.2.º — cuota de la base menos cuota del mínimo.** La cuota de la base liquidable
   general es `escala(base) − escala(parte de la base correspondiente al mínimo)`, literalmente el
   número 1.º seguido del número 2.º, igual que en el art. 63.1 estatal. No se simplifica a
   `escala(base − mínimo)` aunque el resultado coincida para una escala progresiva: el texto manda
   aplicar la escala dos veces y cada aplicación redondea sus tramos por separado.
3. **Art. 75 — anualidades por alimentos.** Es el espejo autonómico del art. 64 estatal y por eso
   reproduce su estructura de cinco sub-*scope* de `Fiscal_math.ProgressiveScale`. Exige tres hechos:
   que se satisfagan anualidades a los hijos de la letra k) del art. 7 (importe positivo), que los
   hijos no tengan derecho al mínimo por descendientes del art. 58
   (`children_entitled_to_descendants_allowance` en falso) y que el importe sea estrictamente
   inferior a la base liquidable general («cuando el importe de aquellas sea inferior a la base
   liquidable general», ADR 003 §1.1). El mínimo de la minoración se incrementa en 1.980 euros
   anuales, se recorta a la base y la cláusula «sin que pueda resultar negativa como consecuencia de
   tal minoración» se aplica con `Money.max of $0, …`, nunca con una condición negativa sobre otra
   regla (`AGENTS.md` §1.2). La condición `not
   children_entitled_to_descendants_allowance` es una definición interna y traduce el literal «sin
   derecho a la aplicación por estos últimos del mínimo por descendientes»; no está dentro de un
   `under condition` ni sirve para silenciar un `Conflict`.
4. **Art. 74.2 — tipo medio de gravamen.** Se divide la cuota del apartado 1 por la base liquidable
   general y el cociente se expresa como fracción en `[0, 1]` redondeada a cuatro decimales con
   `Decimal.round_to_decimal`: los dos decimales del porcentaje que pide el precepto son cuatro de la
   fracción (`10,84 %` = `0.1084`), la única unidad que usa el proyecto (ADR 003 §3.e.2, divergencia
   D-4). El cociente no existe cuando la base es cero y el precepto no fija entonces ningún tipo
   medio, así que la salida es `optional of decimal` con `Absent` en ese único caso; tampoco se
   inventa un tipo para una base negativa, que el art. 50.1 y el art. 50.3 LIRPF excluyen pero que el
   *scope* no convierte en un tipo cero (ADR 003 §3.e.4, divergencia D-5).
5. **Art. 76 — escala del ahorro reutilizada, no copiada.** Las comunidades autónomas no tienen
   competencia sobre la tributación del ahorro y el art. 76 remite a la tabla del art. 66.1. El
   *scope* llama a `State_gross_tax.StateSavingsScale` como sub-*scope* y toma de él la tabla
   publicada, en lugar de duplicar los cinco tramos: una copia se desincronizaría del texto estatal
   en cuanto cambiara la tabla. Lo que se calcula aquí es la composición de los números 1.º y 2.º del
   art. 76, que el módulo estatal no puede hacer porque allí el mínimo es el del art. 56.3 antes de
   la modulación autonómica.
6. **Art. 56.2 — reparto del mínimo autonómico.** El reparto se calcula una sola vez en
   `MadridGrossTax` y se pasa a los dos *scope* de escala como entrada, igual que en
   `State_gross_tax.StateGrossTax`. La parte del ahorro se recorta con `Money.min` a la propia base
   por la misma razón por la que el art. 74.1.2.º habla de «la parte de la base liquidable general
   correspondiente al mínimo»: esa parte es, por definición, una parte de la base. Una base
   liquidable general negativa hace que el mínimo pase íntegro al ahorro, que es la lectura del
   párrafo tercero que fija el ADR 003 §4.1. El recorte se completa con un suelo de `$0` en
   `Money.max`: la parte del mínimo no puede ser negativa ni cuando el resto lo es ni cuando la base
   del ahorro llega negativa, y el importe que se resta en el art. 76 nunca devuelve una cuota
   negativa.
7. **Art. 56.3 — los cuatro mínimos entran como datos.** Los importes de los arts. 2 a 2 quater los
   calculan los tickets de los mínimos autonómicos (W2-M-02, W2-M-03 y W2-M-04) y aquí solo se suman:
   este módulo no sustituye cuantías ni decide qué descendiente o ascendiente genera derecho al
   mínimo, cuestiones de esos módulos y del ADR 004. Las cuatro entradas son importes legales ya
   redondeados al céntimo, de modo que la suma no encadena redondeos (ADR 003 §3.c.2).
8. **Precondiciones del llamador.** `minimum_in_general_base` no puede exceder de
   `general_taxable_base` y `minimum_in_savings_base` no puede exceder de `savings_taxable_base`:
   ambos recortes los hace `MadridGrossTax` por el art. 56.2, y el art. 74.1 no lleva cláusula de no
   negatividad que cubra el caso contrario. `MadridSavingsScale` y `MadridGeneralScale` pueden
   invocarse por separado con los datos ya repartidos, y quien lo haga es responsable de ese reparto
   (ADR 003 §4.4: las precondiciones se documentan, no se enmascaran).
9. **Redondeo.** Todas las cuotas se obtienen de `Fiscal_math.ProgressiveScale` y su redondeo es el
   nativo de `money` en Catala 1.3.2, documentado en `src/core/fiscal_types.catala_en.md` §4 y fijado
   en `src/core/tests/test_fiscal_math.catala_en.md`. Las restas `escala(base) − escala(mínimo)` son
   operaciones sobre dos importes legales ya redondeados y no una cadena en `decimal` (ADR 003
   §3.c.2). `sources/` no contiene ninguna regla de redondeo para los arts. 73 a 76 y no se inventa
   ninguna.
