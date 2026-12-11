> Module BalearicIslands_scale
> Using Fiscal_types
> Using Fiscal_math

# W2-IB-01 — Escala autonómica del IRPF en las Illes Balears, mínimo personal y familiar en las bases y cuota íntegra autonómica

Cuatro *scope* determinan la cuota íntegra autonómica del IRPF en las Illes Balears:
`BalearicIslandsMinimumAllocation` reparte el mínimo personal y familiar autonómico entre las dos
bases liquidables conforme al art. 56.2 LIRPF; `BalearicIslandsGeneralScale` aplica la escala del
art. 1 del Decreto Legislativo 1/2014 a la base liquidable general con la minoración del art. 74.1.2.º
LIRPF, la especialidad de las anualidades por alimentos del art. 75 LIRPF y el tipo medio del art. 74.2
LIRPF; `BalearicIslandsSavingsScale` aplica la escala del ahorro del art. 76 LIRPF, que no es
competencia autonómica y se transcribe del texto estatal fijado; y `BalearicIslandsGrossTax` suma las
dos cuotas por el art. 73 LIRPF.

Texto literal copiado sin modificar de `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (Decreto
Legislativo 1/2014, de 6 de junio, por el que se aprueba el Texto Refundido de las disposiciones
legales de la Comunidad Autónoma de las Illes Balears en materia de tributos cedidos por el Estado,
texto consolidado fijado en `sources/MANIFEST.json`, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`) y de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006, de 28 de noviembre). Ninguno de los
artículos 56, 73, 74, 75 y 76 LIRPF figura entre los preceptos con reforma de efectos 1-1-2027 que
enumera `sources/README.md`, y la norma balear fijada no lleva ninguna anotación de 2027: la redacción
de los ficheros de `2026/` es la vigente durante el ejercicio 2026.

Las escalas de este módulo no se declaran aquí: se aplican con `Fiscal_math.ProgressiveScale`, que
recibe la tabla de tramos (`Fiscal_math.ScaleBracket`) y la base y devuelve la cuota. Lo que aporta el
módulo son la tabla del art. 1 y las reglas de reparto del mínimo y de minoración de los arts. 56.2 y
73 a 76 LIRPF.

## Artículo 1. Escala autonómica del impuesto aplicable a la base liquidable general.

La escala autonómica del impuesto sobre la renta de las personas físicas aplicable a la base liquidable general es la siguiente:

| Base liquidable desde – Euros | Cuota íntegra – Euros | Resto de base liquidable hasta – Euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 10.000 | 9 |
| 10.000 | 900 | 8.000 | 11,25 |
| 18.000 | 1.800 | 12.000 | 14,25 |
| 30.000 | 3.510 | 18.000 | 17,50 |
| 48.000 | 6.660 | 22.000 | 19 |
| 70.000 | 10.840 | 20.000 | 21,75 |
| 90.000 | 15.190 | 30.000 | 22,75 |
| 120.000 | 22.015 | 55.000 | 23,75 |
| 175.000 | 35.077,50 | En adelante | 24,75 |

Las tres notas de consolidación que acompañan a la tabla en el texto fijado —la redacción vigente, de la
disposición final 2.1 de la Ley 12/2023, de 29 de diciembre, y las dos que documentan las redacciones de la
Ley 12/2015 y de la Ley 13/2014— se excluyen como notas, conforme a `sources/README.md`: la tabla
transcrita es la vigente en el ejercicio 2026.

Su columna «Cuota íntegra» cierra al céntimo en cada
límite (10.000,00 × 9,00 % = 900,00; 900,00 + 8.000,00 × 11,25 % = 1.800,00; 1.800,00 + 12.000,00 ×
14,25 % = 3.510,00; 3.510,00 + 18.000,00 × 17,50 % = 6.660,00; 6.660,00 + 22.000,00 × 19,00 % =
10.840,00; 10.840,00 + 20.000,00 × 21,75 % = 15.190,00; 15.190,00 + 30.000,00 × 22,75 % = 22.015,00;
22.015,00 + 55.000,00 × 23,75 % = 35.077,50), que es la prueba aritmética de que el límite de cada
tramo pertenece al tramo inferior (`docs/ADR/003-convenciones-de-modelado.md` §1.2).

## Artículo 56. Mínimo personal y familiar.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

El mínimo autonómico total lo publica `BalearicIslandsPersonalAndFamilyAllowance` (W2-IB-02) y este
módulo solo lo reparte entre las dos bases liquidables del apartado 2. El apartado 3 es el que autoriza
ese importe autonómico y no se transcribe aquí porque no fija ningún reparto; su lectura —el mínimo
general del contribuyente de 5.550,00 euros, sin incremento, y el 10 % limitado a los cuatro supuestos
enumerados del art. 2 del Decreto Legislativo 1/2014— está fijada en
`docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §4.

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

## Interfaz pública

Es la `catala-metadata` congelada por el Planner para el ticket `W2-IB-01`
(`docs/wave2_backlog/illes_balears.json`, huella
`899e519791044cf51aeefc47028ad150dc246748aba95ca0a6b452f4258f6a09`), reproducida completa y sin
cambios.

```catala-metadata
declaration scope BalearicIslandsMinimumAllocation:
  # Art. 56.2 LIRPF, aplicado al mínimo personal y familiar autonómico modulado por el art.
  # 56.3: el mínimo forma parte primero de la base liquidable general y, por el resto, de la
  # del ahorro (el párrafo tercero es el caso de base general cero).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 2 del Decreto Legislativo 1/2014: mínimo personal y familiar autonómico, que
  # publica `BalearicIslandsPersonalAndFamilyAllowance` (W2-IB-02).
  input regional_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output regional_minimum_in_general_base content money
  output regional_minimum_in_savings_base content money

declaration scope BalearicIslandsGeneralScale:
  # Art. 1 del Decreto Legislativo 1/2014, en la redacción de la disposición final 2.1 de la
  # Ley 12/2023: escala autonómica de la base liquidable general, de 9 tramos del 9 % al
  # 24,75 % con los cortes en 10.000, 18.000, 30.000, 48.000, 70.000, 90.000, 120.000 y
  # 175.000 euros. No se transcribe la tabla del art. 1: la lista de tramos es la salida
  # `regional_general_scale` de este scope.
  # Art. 74.1.1.º LIRPF: se aplican los tipos aprobados por la Comunidad.
  input general_taxable_base content money
  # Art. 2 del Decreto Legislativo 1/2014: mínimo autonómico total.
  input regional_personal_and_family_allowance content money
  # Art. 74.1.2.º LIRPF: parte de la base liquidable general correspondiente al mínimo.
  input regional_minimum_in_general_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k) y derecho de
  # los hijos al mínimo por descendientes del art. 58.
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal art_75_applies content boolean
  # Art. 75 LIRPF: «incrementado en 1.980 euros anuales».
  internal food_annuities_allowance_increase content money
  internal art_75_minimum_subtraction_base content money
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  food_annuities_scale scope Fiscal_math.ProgressiveScale
  remaining_general_base_scale scope Fiscal_math.ProgressiveScale
  art_75_minimum_scale scope Fiscal_math.ProgressiveScale
  # La cuota es la resta de dos importes de escala: dos importes legales ya redondeados al
  # céntimo por `Fiscal_math.ProgressiveScale`, sin cadena en `decimal` (ADR 003 §3.c.2).
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output regional_general_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio de gravamen general autonómico, «se expresará con dos
  # decimales»; se devuelve como fracción en [0, 1] (ADR 003 §3.e.2) y `Absent` si la base
  # liquidable general es cero (ADR 003 §3.e.4).
  output regional_general_average_tax_rate content optional of decimal

declaration scope BalearicIslandsSavingsScale:
  # Art. 76 LIRPF: la escala del ahorro no es competencia autonómica; se aplica la del
  # texto estatal fijado, modulada por el mínimo del art. 56.3.
  input savings_taxable_base content money
  # Art. 56.2 y 76.2.º LIRPF: parte de la base liquidable del ahorro correspondiente al
  # mínimo autonómico.
  input regional_minimum_in_savings_base content money
  internal regional_savings_scale_tax content money
  internal regional_savings_minimum_tax content money
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  output regional_savings_scale content list of Fiscal_math.ScaleBracket
  output regional_savings_gross_tax content money

declaration scope BalearicIslandsGrossTax:
  # Art. 73 LIRPF: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías
  # resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y
  # 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente».
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 2 del Decreto Legislativo 1/2014: mínimo autonómico.
  input regional_personal_and_family_allowance content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  minimum_allocation_scope scope BalearicIslandsMinimumAllocation
  general_scale_scope scope BalearicIslandsGeneralScale
  savings_scale_scope scope BalearicIslandsSavingsScale
  # Parte de cada base que corresponde al mínimo autonómico (art. 56.2), tal como la reparte
  # `BalearicIslandsMinimumAllocation`, para alimentar las dos escalas.
  internal regional_minimum_in_general_base content money
  internal regional_minimum_in_savings_base content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```

## 1. Reparto del mínimo personal y familiar autonómico (art. 56.2 LIRPF)

El art. 56.2 reparte el mínimo entre las dos bases liquidables y el art. 56.3 lo modula con los
importes aprobados por la Comunidad Autónoma, que en las Illes Balears fija el art. 2 del Decreto
Legislativo 1/2014 (`BalearicIslandsPersonalAndFamilyAllowance`, W2-IB-02). El reparto se calcula una
sola vez y se pasa a las dos escalas como entrada, igual que hace `State_gross_tax.StateGrossTax` con
el mínimo estatal.

Los tres párrafos del art. 56.2 son un solo reparto continuo: el mínimo forma parte de la base general
cuando esta es superior a su importe; cuando es inferior, forma parte de la base general por el importe
de esta última y de la base del ahorro por el resto; y sin base liquidable general (párrafo tercero)
pasa íntegro al ahorro, que es el caso extremo del segundo.

```catala
scope BalearicIslandsMinimumAllocation:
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

## 2. Escala autonómica sobre la base liquidable general (art. 1 y arts. 74 y 75 LIRPF)

El art. 74.1 aplica la escala en dos pasos: primero a toda la base liquidable general (número 1.º) y
después a la parte de esa base que corresponde al mínimo personal y familiar autonómico (número 2.º),
de forma que la cuota es la diferencia entre ambas aplicaciones. La base liquidable general es un dato
del módulo de las reducciones (W1-16) y el mínimo autonómico lo fija
`BalearicIslandsPersonalAndFamilyAllowance` (W2-IB-02); este *scope* no recalcula ninguno de los dos y
recibe la parte de la base correspondiente al mínimo ya repartida por
`BalearicIslandsMinimumAllocation`.

La tabla del art. 1 se transcribe literalmente arriba, como exige `scripts/check_legal_text.py`; el
comentario de la `catala-metadata` congelada que remite la tabla a la salida `regional_general_scale`
describe la interfaz, no una dispensa de la transcripción. Las dos cosas dicen lo mismo: la lista de
`Fiscal_math.ScaleBracket` que publica este *scope* es, tramo a tramo, la tabla del BOE.

```catala
scope BalearicIslandsGeneralScale:
  # Art. 1: la tabla, tramo a tramo, tal como figura en el Decreto Legislativo 1/2014
  # y con el límite de cada tramo en el tramo inferior.
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $10,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $18,000.00 -- bracket_width: Present content $12,000.00 -- applicable_rate: 14.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $30,000.00 -- bracket_width: Present content $18,000.00 -- applicable_rate: 17.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $48,000.00 -- bracket_width: Present content $22,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $70,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 21.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $90,000.00 -- bracket_width: Present content $30,000.00 -- applicable_rate: 22.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $55,000.00 -- applicable_rate: 23.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $175,000.00 -- bracket_width: Absent -- applicable_rate: 24.75% }
  ]

  # Art. 75: satisfacen anualidades por alimentos a sus hijos, los hijos no tienen
  # derecho al mínimo por descendientes y el importe de las anualidades es inferior a
  # la base liquidable general. Las tres condiciones son literales del precepto; la
  # segunda se escribe como negación porque el art. 75 exige «sin derecho a la
  # aplicación por estos últimos del mínimo por descendientes», no porque exista un
  # supuesto anterior que se silencie.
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

  # Art. 75: la escala sobre la parte de la base correspondiente al mínimo
  # incrementado en 1.980 euros.
  definition art_75_minimum_scale.scale_brackets equals regional_general_scale
  definition art_75_minimum_scale.base_amount equals art_75_minimum_subtraction_base

  # Art. 74.1.1.º y 2.º: cuota de la escala sobre la base, minorada en la cuota de la
  # escala sobre la parte de la base que corresponde al mínimo personal y familiar
  # autonómico. La cuota es la resta de dos importes de escala, ambos ya redondeados al
  # céntimo por `Fiscal_math.ProgressiveScale`: no hay cadena en `decimal` que
  # arrastrar (ADR 003 §3.c.2).
  label regional_general_gross_tax_rule_art_74_1
  definition regional_general_gross_tax equals
    base_scale.scale_gross_tax - minimum_scale.scale_gross_tax

  # Art. 75: escala aplicada separadamente a las anualidades y al resto de la base
  # liquidable general, con minoración del mínimo incrementado en 1.980 euros y «sin
  # que pueda resultar negativa como consecuencia de tal minoración».
  label food_annuities_specialty_art_75
  exception regional_general_gross_tax_rule_art_74_1
  definition regional_general_gross_tax
  under condition art_75_applies
  consequence equals
    Money.max of $0,
      (food_annuities_scale.scale_gross_tax
        + remaining_general_base_scale.scale_gross_tax
        - art_75_minimum_scale.scale_gross_tax)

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

El art. 76 no es competencia de la Comunidad Autónoma: su tabla es la del texto estatal fijado y se
transcribe tal cual. Los números 1.º y 2.º siguen el esquema del art. 74.1: la escala se aplica a la
base liquidable del ahorro y la cuantía se minora en la que resulta de aplicarla a la parte de esa base
que corresponde al mínimo autonómico, que el art. 56.2 deja en el ahorro solo por el resto que no cabe
en la base general. El art. 76 no contiene cláusula de no negatividad porque esa parte nunca supera la
base a la que se aplica (`regional_minimum_in_savings_base` es una entrada ya recortada por
`BalearicIslandsMinimumAllocation`).

```catala
scope BalearicIslandsSavingsScale:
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

  # Art. 76, número 2.º: la escala sobre la parte de la base correspondiente al
  # mínimo.
  definition minimum_scale.scale_brackets equals regional_savings_scale
  definition minimum_scale.base_amount equals regional_minimum_in_savings_base

  # Art. 76, número 1.º: cuota de la escala sobre toda la base del ahorro.
  definition regional_savings_scale_tax equals base_scale.scale_gross_tax

  # Art. 76, número 2.º: cuota de la escala sobre la parte correspondiente al mínimo.
  definition regional_savings_minimum_tax equals minimum_scale.scale_gross_tax

  # Art. 76, números 1.º y 2.º: cuota de la base del ahorro, minorada en la cuota de
  # la escala sobre la parte correspondiente al mínimo. La resta es exacta sobre dos
  # importes de escala ya redondeados (ADR 003 §3.c.2).
  label regional_savings_gross_tax_rule_art_76_1
  definition regional_savings_gross_tax equals
    regional_savings_scale_tax - regional_savings_minimum_tax
```

## 4. Cuota íntegra autonómica (art. 73 LIRPF)

El art. 73 suma las dos cuotas. El reparto del mínimo se calcula una sola vez en
`BalearicIslandsMinimumAllocation` y se pasa a las dos escalas como entrada, igual que `StateGrossTax`
hace con el del art. 56.2 estatal.

```catala
scope BalearicIslandsGrossTax:
  # Art. 56.2: reparto del mínimo autonómico entre las dos bases liquidables.
  definition minimum_allocation_scope.general_taxable_base equals general_taxable_base
  definition minimum_allocation_scope.savings_taxable_base equals savings_taxable_base
  definition minimum_allocation_scope.regional_personal_and_family_allowance equals
    regional_personal_and_family_allowance

  definition regional_minimum_in_general_base equals
    minimum_allocation_scope.regional_minimum_in_general_base
  definition regional_minimum_in_savings_base equals
    minimum_allocation_scope.regional_minimum_in_savings_base

  # Art. 74.1 y art. 75 sobre la base liquidable general.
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
  # aplicar los tipos de los arts. 74 y 76 a las bases liquidables general y del
  # ahorro, respectivamente.
  definition regional_general_gross_tax equals
    general_scale_scope.regional_general_gross_tax

  definition regional_savings_gross_tax equals
    savings_scale_scope.regional_savings_gross_tax

  label regional_gross_tax_rule_art_73
  definition regional_gross_tax equals
    regional_general_gross_tax + regional_savings_gross_tax
```

## 5. Notas de modelado

1. **Precondiciones del llamador.** `general_taxable_base` y `savings_taxable_base` son bases
   liquidables de los arts. 50.1 y 50.2 LIRPF. La general puede ser negativa (arts. 48.a y 50.3) y su
   tratamiento está en el módulo: `BalearicIslandsMinimumAllocation` la acota a `$0` al repartir el
   mínimo (párrafo tercero del art. 56.2) y `Fiscal_math.ProgressiveScale` no grava importe alguno por
   debajo de `$0`, de modo que una base negativa da cuota cero y tipo medio `Absent`. No se corrige
   ningún otro dato: un mínimo autonómico negativo o una lista de tramos incoherente son errores de
   quien llama (ADR 003 §4.4).
2. **Art. 74.1.2.º — cuota de la base menos cuota del mínimo.** La cuota de la base liquidable general
   es `escala(base) − escala(parte de la base correspondiente al mínimo)`, literalmente el número 1.º
   seguido del número 2.º. No se simplifica a `escala(base − mínimo)` aunque el resultado coincida para
   una escala progresiva: el texto manda aplicar la escala dos veces y la diferencia es lo que
   `Fiscal_math.ProgressiveScale` devuelve en cada aplicación, con su redondeo por tramo.
3. **Art. 75 — anualidades por alimentos.** La especialidad exige tres hechos: que se satisfagan
   anualidades del art. 7.k por importe positivo, que los hijos no tengan derecho al mínimo por
   descendientes del art. 58 y que el importe de las anualidades sea **inferior** a la base liquidable
   general (`<`, ADR 003 §1.1). El mínimo de la minoración se incrementa en 1.980 euros y se recorta a
   la base. La cláusula «sin que pueda resultar negativa» se aplica con `Money.max`, no con una
   condición negativa sobre otra regla (`AGENTS.md` §1.2).
4. **Art. 74.2 — tipo medio de gravamen.** Se divide la cuota del apartado 1 por la base liquidable
   general y se expresa el cociente como fracción en `[0, 1]` con cuatro decimales de fracción
   (`Decimal.round_to_decimal`): los dos decimales del porcentaje que pide el precepto son cuatro de la
   fracción (`19,25 %` = `0.1925`), de modo que el resultado es el mismo y la unidad es la única que usa
   el proyecto (ADR 003 §3.e.2, divergencia D-4). El cociente no existe con base cero y la ley no fija
   entonces ningún tipo medio, así que la salida es `optional of decimal` con `Absent` en ese único
   caso y en el de base negativa (ADR 003 §3.e.4, divergencia D-5).
5. **Art. 2 del Decreto Legislativo 1/2014 — el mínimo general no se incrementa.** El módulo no
   recalcula el mínimo: lo recibe como `input`. La cifra que recibe el llamador está fijada en
   `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §4 —5.550,00 euros de mínimo general del
   contribuyente, sin el 10 %, y el 10 % solo sobre los cuatro supuestos que enumera el art. 2—, y
   `BalearicIslandsPersonalAndFamilyAllowance` (W2-IB-02) es quien la publica. Aquí no se codifica
   ninguna cuantía de mínimo, igual que no se codifica ninguna base.
6. **Redondeo.** Todas las cuotas se obtienen de `Fiscal_math.ProgressiveScale` y su redondeo es el
   nativo de `money` en Catala 1.3.2, documentado en `src/core/fiscal_types.catala_en.md` §4: cada
   producto redondea al céntimo. La cuota autonómica es la resta de dos importes de escala y la suma del
   art. 73 de dos cuotas; las tres operaciones son exactas sobre importes ya redondeados, así que no hay
   cadena en `decimal` que arrastrar (ADR 003 §3.c.2 y §3.d.1). El único redondeo propio del módulo es
   el del tipo medio (nota 4), que es un tipo y no un importe.
7. **Art. 73 — la cuota de cada tipo de renta.** Además de la suma, `BalearicIslandsGrossTax` publica
   la cuota de la base liquidable general y la de la del ahorro, que son las que el art. 80.2 necesita
   para diferenciar el tipo de gravamen de cada tipo de renta (ADR 003 §3.e.5) y las que consumirá el
   módulo de la cuota líquida autonómica (W2-IB-15) como cuota íntegra autonómica.
8. **Art. 76 — la escala del ahorro no se modula por Comunidad.** Se transcribe la tabla del texto
   estatal fijado; la única intervención autonómica en la base del ahorro es la parte del mínimo del
   art. 56.3 que el art. 56.2 le atribuye, y esa parte entra como `input` ya repartida.

## 6. Fronteras probadas

Los límites de tramo del art. 1 son `$0`, `$10,000.00`, `$18,000.00`, `$30,000.00`, `$48,000.00`,
`$70,000.00`, `$90,000.00`, `$120,000.00` y `$175,000.00`, que coinciden con los del backlog del
ticket; los de la escala del ahorro del art. 76 son `$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y
`$300,000.00`. Cada umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`, más la base `$0` y `$0.01`.
En `u = $0` no se evalúa `u - $0.01`: la base liquidable no puede ser negativa (arts. 50.1 y 50.2
LIRPF). Los tests fijan también el incremento de 1.980 euros del art. 75, el tipo medio del art. 74.2
en sus dos ramas y las dos clases de entrada del ticket.
