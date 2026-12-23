> Module State_gross_tax_2024
> Using Fiscal_types
> Using Fiscal_math

# Ley 35/2006 (LIRPF) — Arts. 62 a 66. Cuota íntegra estatal

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2024/BOE-A-2006-20764.md` (Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, texto consolidado fijado en `sources/MANIFEST.json`). Ninguno de los artículos 62 a 66 figura entre los preceptos con reforma de efectos 1-1-2027 que enumera `sources/README.md` (arts. 24, 85 y 101 y disposición adicional 61.ª LIRPF), así que la redacción fijada para 2024 es la vigente durante ese ejercicio.

Cuatro *scope* cubren el capítulo: `StateGeneralScale2024` (art. 63.1 y la especialidad del art. 64 sobre la base liquidable general, con el tipo medio del art. 63.2), `StateSavingsScale2024` (art. 66.1 sobre la base liquidable del ahorro), `AbroadTaxScales2024` (las dos escalas que los arts. 65 y 66.2 reservan a los contribuyentes con residencia habitual en el extranjero por los arts. 8.2 y 10.1) y `StateGrossTax2024` (art. 62: suma de las dos cuotas, con el reparto del mínimo personal y familiar del art. 56.2).

Las escalas no se declaran aquí: se aplican con `Fiscal_math.ProgressiveScale`, que recibe la tabla de tramos y la base y devuelve la cuota de la escala (`Fiscal_math.ScaleBracket`, `Fiscal_math.ProgressiveScale`). Este módulo aporta únicamente las tablas del BOE y las reglas de minoración y reparto de los arts. 56, 63 y 64.

## TÍTULO VI. Cálculo del impuesto estatal

### CAPÍTULO I. Determinación de la cuota íntegra estatal

###### Artículo 62. Cuota íntegra estatal.

La cuota íntegra estatal será la suma de las cantidades resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 63 y 66 de esta Ley, a las bases liquidables general y del ahorro, respectivamente.

###### Artículo 63. Escala general del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar a que se refiere el artículo 56 de esta Ley será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 12,00 |
| 20.200,00 | 2.112,75 | 15.000,00 | 15,00 |
| 35.200,00 | 4.362,75 | 24.800,00 | 18,50 |
| 60.000,00 | 8.950,75 | 240.000,00 | 22,50 |
| 300.000,00 | 62.950,75 | En adelante | 24,50 |

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general estatal el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general estatal se expresará con dos decimales.









###### Artículo 64. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan anualidades por alimentos a sus hijos por decisión judicial sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58 de esta Ley, cuando el importe de aquéllas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo 63 de esta Ley separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 63 de esta Ley, a la parte de la base liquidable general correspondiente al mínimo personal y familiar incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.



###### Artículo 65. Escala aplicable a los residentes en el extranjero.

En el caso de los contribuyentes que tuviesen su residencia habitual en el extranjero por concurrir alguna de las circunstancias a las que se refieren el apartado 2 del artículo 8 y el apartado 1 del artículo 10 de esta Ley, las escalas aplicables serán la establecida en el apartado 1 del artículo 63 y la siguiente:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0,00 | 0,00 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 12,00 |
| 20.200,00 | 2.112,75 | 15.000,00 | 15,00 |
| 35.200,00 | 4.362,75 | 24.800,00 | 18,50 |
| 60.000,00 | 8.950,75 | En adelante | 22,50 |




###### Artículo 66. Tipos de gravamen del ahorro.

1\. La parte de base liquidable del ahorro que exceda, en su caso, del importe del mínimo personal y familiar a que se refiere el artículo 56 de esta ley será gravada de la siguiente forma:

1.º A la base liquidable del ahorro se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 14 |

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable del ahorro correspondiente al mínimo personal y familiar, la escala prevista en el número 1.º anterior.

2\. En el caso de los contribuyentes que tuviesen su residencia habitual en el extranjero por concurrir alguna de las circunstancias a las que se refieren el apartado 2 del artículo 8 y el apartado 1 del artículo 10 de esta ley, la parte de base liquidable del ahorro que exceda, en su caso, del importe del mínimo personal y familiar a que se refiere el artículo 56 de esta ley será gravada de la siguiente forma:

1.º A la base liquidable del ahorro se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 19 |
| 6.000,00 | 1.140 | 44.000 | 21 |
| 50.000,00 | 10.380 | 150.000 | 23 |
| 200.000,00 | 44.880 | 100.000 | 27 |
| 300.000,00 | 71.880 | En adelante | 28 |

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable del ahorro correspondiente al mínimo personal y familiar, la escala prevista en el número 1.º anterior.

## 1. Escala general estatal sobre la base liquidable general (art. 63.1 y art. 64)

El art. 63.1 aplica la escala en dos pasos: primero a toda la base liquidable general (número 1.º) y después a la parte de esa base que corresponde al mínimo personal y familiar (número 2.º), de forma que la cuota es la diferencia entre ambas aplicaciones. La base liquidable general y el importe del mínimo entran como datos: son de los módulos de las reducciones de la base imponible y del mínimo personal y familiar (`Minimo_personal.TotalPersonalAndFamilyAllowance`), y este *scope* no los recalcula. La parte de la base que corresponde al mínimo se recibe ya repartida por el art. 56.2 (`minimum_in_general_base`), que fija `StateGrossTax2024`.

```catala-metadata
declaration scope StateGeneralScale2024:
  # Art. 63.1: base liquidable general y mínimo personal y familiar del art. 56.
  input general_taxable_base content money
  input state_personal_and_family_allowance content money
  # Art. 63.1.2.º y art. 56.2: parte de la base liquidable general que corresponde
  # al mínimo personal y familiar.
  input minimum_in_general_base content money
  # Art. 64: anualidades por alimentos a favor de los hijos (art. 7.k) y derecho de
  # los hijos al mínimo por descendientes del art. 58.
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal art_64_applies content boolean
  internal food_annuities_allowance_increase content money
  internal art_64_minimum_subtraction_base content money
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  food_annuities_scale scope Fiscal_math.ProgressiveScale
  remaining_general_base_scale scope Fiscal_math.ProgressiveScale
  art_64_minimum_scale scope Fiscal_math.ProgressiveScale
  output state_general_scale content list of Fiscal_math.ScaleBracket
  output general_base_gross_tax content money
  output general_average_tax_rate content optional of decimal
```

```catala
scope StateGeneralScale2024:
  # Art. 63.1.1.º: la tabla, tramo a tramo, tal como figura en el BOE.
  definition state_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $24,800.00 -- applicable_rate: 18.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Present content $240,000.00 -- applicable_rate: 22.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 24.5% }
  ]

  # Art. 64: satisfacen anualidades por alimentos a sus hijos, los hijos no tienen
  # derecho al mínimo por descendientes y el importe de las anualidades es inferior
  # a la base liquidable general.
  definition art_64_applies equals
    food_annuities_to_children > $0
    and not children_entitled_to_descendants_allowance
    and food_annuities_to_children < general_taxable_base

  # Art. 64: el mínimo personal y familiar se incrementa en 1.980 euros anuales.
  definition food_annuities_allowance_increase equals $1,980

  # Art. 64: parte de la base liquidable general correspondiente al mínimo
  # incrementado. No puede exceder de la propia base, por el mismo motivo por el
  # que el art. 63.1.2.º solo alcanza a «la parte de la base liquidable general
  # correspondiente al mínimo».
  definition art_64_minimum_subtraction_base equals
    Money.min of (state_personal_and_family_allowance + food_annuities_allowance_increase), (Money.max of $0, general_taxable_base)

  # Art. 63.1.1.º: la escala sobre toda la base liquidable general.
  definition base_scale.scale_brackets equals state_general_scale
  definition base_scale.base_amount equals general_taxable_base

  # Art. 63.1.2.º: la escala sobre la parte de la base correspondiente al mínimo.
  definition minimum_scale.scale_brackets equals state_general_scale
  definition minimum_scale.base_amount equals minimum_in_general_base

  # Art. 64: la escala sobre el importe de las anualidades.
  definition food_annuities_scale.scale_brackets equals state_general_scale
  definition food_annuities_scale.base_amount equals food_annuities_to_children

  # Art. 64: la escala sobre el resto de la base liquidable general.
  definition remaining_general_base_scale.scale_brackets equals state_general_scale
  definition remaining_general_base_scale.base_amount equals
    general_taxable_base - food_annuities_to_children

  # Art. 64: la escala sobre la parte de la base correspondiente al mínimo
  # incrementado en 1.980 euros.
  definition art_64_minimum_scale.scale_brackets equals state_general_scale
  definition art_64_minimum_scale.base_amount equals art_64_minimum_subtraction_base

  # Art. 63.1.1.º y 2.º: cuota de la escala sobre la base, minorada en la cuota de
  # la escala sobre la parte de la base que corresponde al mínimo personal y familiar.
  label general_base_gross_tax_rule_art_63_1
  definition general_base_gross_tax equals
    base_scale.scale_gross_tax - minimum_scale.scale_gross_tax

  # Art. 64: escala aplicada separadamente a las anualidades y al resto de la base
  # liquidable general, con minoración del mínimo incrementado en 1.980 euros y
  # «sin que pueda resultar negativa como consecuencia de tal minoración».
  label food_annuities_specialty_art_64
  exception general_base_gross_tax_rule_art_63_1
  definition general_base_gross_tax
  under condition art_64_applies
  consequence equals
    Money.max of $0,
      (food_annuities_scale.scale_gross_tax
        + remaining_general_base_scale.scale_gross_tax
        - art_64_minimum_scale.scale_gross_tax)

  # Art. 63.2: tipo medio de gravamen general estatal, «expresado con dos
  # decimales». El tipo se devuelve como fracción en [0, 1] —dos decimales del
  # porcentaje son cuatro de la fracción—, que es la única representación del tipo
  # en todo el proyecto: así lo hacen ya
  # `Differential_deductions.InternationalDoubleTaxation.effective_average_tax_rate`
  # y `Withholdings.EmploymentWithholdingRate.general_withholding_rate`, y así lo
  # fija el ADR 003 §3.e.2 (divergencia D-4). El cociente no existe cuando no hay
  # base liquidable general (denominador cero) y el artículo no define el tipo
  # medio en ese supuesto: se devuelve `Absent` en lugar de inventar un valor
  # (ADR 003 §3.e.4 y divergencia D-5).
  definition general_average_tax_rate equals
    if general_taxable_base <= $0 then Absent
    else
      Present content
        (Decimal.round_to_decimal of
          ((decimal of general_base_gross_tax) / (decimal of general_taxable_base)), 4)
```

## 2. Escala del ahorro estatal sobre la base liquidable del ahorro (art. 66.1)

El art. 66.1.1.º y 2.º siguen el mismo esquema que el art. 63.1: la escala se aplica a la base liquidable del ahorro y la cuantía se minora en la que resulta de aplicarla a la parte de esa base que corresponde al mínimo personal y familiar, que el art. 56.2 deja en la base del ahorro solo por el resto que no cabe en la base general. El art. 66.1 no contiene cláusula de no negatividad porque la parte correspondiente al mínimo nunca supera la base a la que se aplica (`minimum_in_savings_base` es una entrada ya recortada por `StateGrossTax2024`).

```catala-metadata
declaration scope StateSavingsScale2024:
  # Art. 66.1: base liquidable del ahorro y parte de ella correspondiente al
  # mínimo personal y familiar (art. 56.2).
  input savings_taxable_base content money
  input minimum_in_savings_base content money
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  output state_savings_scale content list of Fiscal_math.ScaleBracket
  output savings_base_gross_tax content money
```

```catala
scope StateSavingsScale2024:
  # Art. 66.1.1.º: la tabla, tramo a tramo, tal como figura en el BOE.
  definition state_savings_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $6,000.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $6,000.00 -- bracket_width: Present content $44,000.00 -- applicable_rate: 10.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 11.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $100,000.00 -- applicable_rate: 13.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 14% }
  ]

  # Art. 66.1.1.º: la escala sobre toda la base liquidable del ahorro.
  definition base_scale.scale_brackets equals state_savings_scale
  definition base_scale.base_amount equals savings_taxable_base

  # Art. 66.1.2.º: la escala sobre la parte de la base correspondiente al mínimo.
  definition minimum_scale.scale_brackets equals state_savings_scale
  definition minimum_scale.base_amount equals minimum_in_savings_base

  # Art. 66.1.1.º y 2.º: cuota de la escala sobre la base del ahorro, minorada en
  # la cuota de la escala sobre la parte correspondiente al mínimo.
  label savings_base_gross_tax_rule_art_66_1
  definition savings_base_gross_tax equals
    base_scale.scale_gross_tax - minimum_scale.scale_gross_tax
```

## 3. Escalas de los residentes en el extranjero (art. 65 y art. 66.2)

Los arts. 65 y 66.2 sustituyen las escalas de los contribuyentes que tienen su residencia habitual en el extranjero por los arts. 8.2 y 10.1. El art. 65 aporta una segunda escala para la base liquidable general (junto con la del art. 63.1) y el art. 66.2 la escala de la base liquidable del ahorro. Este módulo fija las dos tablas y no decide cómo se combinan: el art. 65 no lleva número 2.º de minoración del mínimo y el art. 66.2 no dice si sustituye al art. 66.1 o se le suma, cuestiones que corresponden al régimen que integre estas escalas (`Beckham_regime`, W1-19, y la integración autonómica de la Oleada 2). Las tablas se consumen con `Fiscal_math.ProgressiveScale`, como las demás.

```catala-metadata
declaration scope AbroadTaxScales2024:
  output abroad_general_scale content list of Fiscal_math.ScaleBracket
  output abroad_savings_scale content list of Fiscal_math.ScaleBracket
```

```catala
scope AbroadTaxScales2024:
  # Art. 65: segunda escala aplicable a los residentes en el extranjero.
  definition abroad_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $24,800.00 -- applicable_rate: 18.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Absent -- applicable_rate: 22.5% }
  ]

  # Art. 66.2: escala del ahorro aplicable a los residentes en el extranjero.
  definition abroad_savings_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $6,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $6,000.00 -- bracket_width: Present content $44,000.00 -- applicable_rate: 21% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 23% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $100,000.00 -- applicable_rate: 27% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 28% }
  ]
```

## 4. Cuota íntegra estatal (art. 62)

El art. 62 suma las dos cuotas. Antes hay que repartir el mínimo personal y familiar entre las dos bases liquidables, que es lo que fija el art. 56.2: el mínimo forma parte de la base liquidable general cuando esta es superior a su importe; cuando es inferior, forma parte de la base general por el importe de esta última y de la base del ahorro por el resto; y sin base liquidable general, forma parte íntegramente de la base del ahorro. Los tres párrafos son un solo reparto continuo, y el tercero es el caso extremo del segundo.

```catala-metadata
declaration scope StateGrossTax2024:
  # Art. 62: bases liquidables de los arts. 50 LIRPF (módulo de reducciones de la
  # base imponible) y mínimo personal y familiar antes de la modulación autonómica
  # del art. 56.3 (Minimo_personal.TotalPersonalAndFamilyAllowance).
  input general_taxable_base content money
  input savings_taxable_base content money
  input state_personal_and_family_allowance content money
  # Art. 64: datos de las anualidades por alimentos a favor de los hijos.
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal minimum_not_in_general_base content money
  general_base_scale scope StateGeneralScale2024
  savings_base_scale scope StateSavingsScale2024
  output minimum_in_general_base content money
  output minimum_in_savings_base content money
  # Art. 62: cuota íntegra estatal de cada uno de los dos tipos de renta, además
  # de su suma. El art. 80.2 necesita la cuota íntegra del tipo de renta por
  # separado para repartir la cuota líquida total (nota 8).
  output general_base_gross_tax content money
  output savings_base_gross_tax content money
  output state_gross_tax content money
```

```catala
scope StateGrossTax2024:
  # Art. 56.2, párrafo primero: cuando la base liquidable general es superior al
  # importe del mínimo personal y familiar, el mínimo forma parte de ella.
  label minimum_in_general_base_rule_art_56_2
  definition minimum_in_general_base equals state_personal_and_family_allowance

  # Art. 56.2, párrafo segundo: cuando la base liquidable general es inferior al
  # mínimo, este forma parte de la base general solo por el importe de la base.
  # El párrafo tercero (sin base liquidable general) es el caso de base cero y
  # queda cubierto por esta misma regla: el mínimo íntegro pasa al ahorro.
  label minimum_in_general_base_limited_by_general_base_art_56_2
  exception minimum_in_general_base_rule_art_56_2
  definition minimum_in_general_base
  under condition state_personal_and_family_allowance > general_taxable_base
  # Una base liquidable general negativa (arts. 48.a y 50.3) es el supuesto del
  # párrafo tercero, «cuando no exista base liquidable general»: el mínimo no puede
  # formar parte de ella por un importe negativo, y pasa íntegro al ahorro.
  consequence equals Money.max of $0, general_taxable_base

  # Art. 56.2, párrafo segundo: «y de la base liquidable del ahorro por el resto».
  definition minimum_not_in_general_base equals
    state_personal_and_family_allowance - minimum_in_general_base

  # El resto no puede exceder de la base a la que se aplica: si el mínimo supera
  # también la base del ahorro, la parte correspondiente al mínimo es toda la base.
  definition minimum_in_savings_base equals
    Money.min of minimum_not_in_general_base, savings_taxable_base

  # Art. 63.1 y art. 64 sobre la base liquidable general.
  definition general_base_scale.general_taxable_base equals general_taxable_base
  definition general_base_scale.state_personal_and_family_allowance equals
    state_personal_and_family_allowance
  definition general_base_scale.minimum_in_general_base equals minimum_in_general_base
  definition general_base_scale.food_annuities_to_children equals
    food_annuities_to_children
  definition general_base_scale.children_entitled_to_descendants_allowance equals
    children_entitled_to_descendants_allowance

  # Art. 66.1 sobre la base liquidable del ahorro.
  definition savings_base_scale.savings_taxable_base equals savings_taxable_base
  definition savings_base_scale.minimum_in_savings_base equals minimum_in_savings_base

  # Art. 62: la cuota íntegra estatal es la suma de las cantidades resultantes de
  # aplicar los tipos de los arts. 63 y 66 a las bases liquidables general y del
  # ahorro, respectivamente.
  label state_gross_tax_rule_art_62
  definition general_base_gross_tax equals
    general_base_scale.general_base_gross_tax

  definition savings_base_gross_tax equals
    savings_base_scale.savings_base_gross_tax

  definition state_gross_tax equals
    general_base_gross_tax + savings_base_gross_tax
```

## 5. Notas de modelado

1. **Art. 56.2 — reparto del mínimo entre las dos bases.** El mínimo se reparte según el art. 56.2 y no según el art. 63.1 o el 66.1, que solo lo consumen. El reparto se calcula una sola vez en `StateGrossTax2024` y se pasa a los dos *scope* de escala como entrada. La aplicación del mínimo a la base del ahorro se recorta con `Money.min` a la propia base por la misma razón por la que el art. 63.1.2.º habla de «la parte de la base liquidable general correspondiente al mínimo personal y familiar»: esa parte es, por definición, una parte de la base y no puede excederla.
2. **Art. 63.1.2.º — cuota de la base menos cuota del mínimo.** La cuota de la base liquidable general es `escala(base) − escala(parte de la base correspondiente al mínimo)`, literalmente el número 1.º seguido del número 2.º. No se simplifica a `escala(base − mínimo)` aunque el resultado coincida para una escala progresiva: el texto manda aplicar la escala dos veces y la diferencia es lo que `Fiscal_math.ProgressiveScale` devuelve en cada aplicación (con su redondeo por tramo, `docs/CATALA_1X_SPEC.md` §6).
3. **Art. 63.2 — tipo medio de gravamen.** Se divide la cuota del apartado 1 por la base liquidable general y se expresa el cociente como fracción en `[0, 1]`, redondeada a cuatro decimales de fracción con `Decimal.round_to_decimal`: los dos decimales del porcentaje que pide el precepto son cuatro de la fracción (`19,25 %` = `0.1925`), de modo que el resultado es el mismo y la unidad es la única que usa el proyecto (ADR 003 §3.e.2, divergencia D-4). El cociente no existe cuando la base es cero y la ley no fija entonces ningún tipo medio, así que la salida es de tipo `optional of decimal` (`Absent` en ese único caso); no se inventa un tipo (ADR 003 §3.e.4, divergencia D-5).
4. **Art. 64 — anualidades por alimentos.** Se aplica solo a la base liquidable general (es una especialidad de la escala del art. 63.1) y exige tres hechos: que se satisfagan anualidades a los hijos del art. 7.k (importe positivo), que los hijos no tengan derecho al mínimo por descendientes del art. 58 (`children_entitled_to_descendants_allowance`) y que el importe sea inferior a la base liquidable general. El mínimo de la minoración se incrementa en 1.980 euros y se recorta a la base. La cláusula «sin que pueda resultar negativa» se aplica con `Money.max`, no con una condición negativa sobre otra regla.
5. **Art. 62 — alcance de la cuota íntegra estatal.** `StateGrossTax2024` es la suma del art. 62 con las escalas de los arts. 63.1 y 66.1, que son las que el propio art. 62 nombra. Este *scope* no reparte la cuota entre el Estado y las Comunidades Autónomas ni calcula la cuota íntegra autonómica (arts. 73 a 77, Oleada 2): el mínimo que aquí se usa es el del art. 56.3 antes de la modulación autonómica, porque los arts. 63 y 66 aplican sus escalas al mínimo «a que se refiere el artículo 56» sin ese incremento o disminución, que el art. 56.3 reserva al cálculo del gravamen autonómico.
6. **Arts. 65 y 66.2 — residentes en el extranjero.** Se fijan las dos tablas, sin decidir su combinación con las de los arts. 63.1 y 66.1: el art. 65 dice que las escalas aplicables son «la establecida en el apartado 1 del artículo 63 y la siguiente», pero no incorpora el número 2.º de minoración del mínimo, y el art. 66.2 no aclara si su tabla sustituye o acompaña a la del art. 66.1. Esa integración es del régimen especial de trabajadores desplazados (W1-19) y de la Oleada 2, y queda como duda abierta en el informe del ticket en lugar de resolverse aquí en silencio.
7. **Redondeo.** Todas las cuotas se obtienen de `Fiscal_math.ProgressiveScale` y su redondeo es el nativo de `money` en Catala 1.3.2, documentado en `src/core/fiscal_types.catala_en.md` §4 y fijado en `src/core/tests/test_fiscal_math.catala_en.md`. No se añade ninguna regla de la AEAT: `sources/` no contiene ninguna para los arts. 62 a 66.
8. **Art. 62 — la cuota íntegra por tipo de renta.** Además de la suma, `StateGrossTax2024` publica la cuota de la base liquidable general y la de la base liquidable del ahorro (art. 62: «aplicar los tipos de gravamen [...] a las bases liquidables general y del ahorro, respectivamente»). Las dos salidas son la parte estatal: la autonómica es materia de la Oleada 2 y quien integre la cuota íntegra total las suma. Se publican porque el art. 80.2 ordena «diferenciar el tipo de gravamen que corresponda a las rentas generales y del ahorro» y reparte la cuota líquida total en proporción a la cuota íntegra del tipo de renta (`docs/ADR/003-convenciones-de-modelado.md` §3.e.5): sin ellas el llamador no puede hacer la diferenciación. `Filing_obligation_and_modelo100.Modelo100StateReturn` las consume y les suma la cuota íntegra autonómica de cada tipo.
