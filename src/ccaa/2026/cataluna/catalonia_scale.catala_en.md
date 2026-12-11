> Module Catalonia_scale
> Using Fiscal_types
> Using Fiscal_math

# Decreto Legislativo 1/2024 (Cataluña) art. 611-1 y Ley 35/2006 (LIRPF) arts. 56.2 y 73 a 76. Cuota íntegra autonómica

Cuatro *scope* determinan la cuota íntegra autonómica del IRPF en Cataluña:
`CataloniaMinimumAllocation` reparte el mínimo personal y familiar autonómico entre las dos bases
liquidables conforme al art. 56.2 LIRPF; `CataloniaGeneralScale` aplica la escala del art. 611-1 a la
base liquidable general con la minoración del art. 74.1.2.º LIRPF, la especialidad de las anualidades
por alimentos del art. 75 LIRPF y el tipo medio del art. 74.2 LIRPF; `CataloniaSavingsScale` aplica
la escala del ahorro del art. 76 LIRPF, que no es competencia autonómica y se transcribe del texto
estatal fijado; y `CataloniaGrossTax` suma las dos cuotas por el art. 73 LIRPF.

Texto literal copiado sin modificar de `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (Decreto
Legislativo 1/2024, de 12 de marzo, por el que se aprueba el libro sexto del Código tributario de
Catalunya, texto consolidado fijado en `sources/MANIFEST.json`, commit
`af00db0c3136bc6b6758ca2cd20807994b70f6c2`) y de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`
(Ley 35/2006, de 28 de noviembre). El IRPF catalán es idéntico en el cuerpo del fichero fijado y en
la instantánea `pre2027` (`sources/README.md`), y el art. 611-1 no está entre los preceptos que la
redacción de 2027 toca —esa redacción se limita al art. 684-2—, como tampoco los arts. 56, 73, 74, 75
y 76 LIRPF figuran entre los reformados con efectos 1 de enero de 2027 (`sources/README.md`): la
redacción de los ficheros de `2026/` es la vigente durante el ejercicio.

Las escalas de este módulo no se declaran aquí: se aplican con `Fiscal_math.ProgressiveScale`, que
recibe la tabla de tramos (`Fiscal_math.ScaleBracket`) y la base y devuelve la cuota. Lo que aporta el
módulo son la tabla del art. 611-1 y las reglas de reparto del mínimo y de minoración de los arts.
56.2 y 73 a 76 LIRPF.

## Artículo 611-1. Escala autonómica.

La escala autonómica del impuesto sobre la renta de las personas físicas es la siguiente:

| Base liquidable Hasta (euros) | Cuota íntegra (Euros) | Resto base liquidable Hasta (euros) | Tipo aplicable porcentaje (%) |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.500,00 | 9,50 |
| 12.500,00 | 1.187,50 | 9.500,00 | 12,50 |
| 22.000,00 | 2.375,00 | 11.000,00 | 16,00 |
| 33.000,00 | 4.135,00 | 20.000,00 | 19,00 |
| 53.000,00 | 7.935,00 | 37.000,00 | 21,50 |
| 90.000,00 | 15.890,00 | 30.000,00 | 23,50 |
| 120.000,00 | 22.940,00 | 55.000,00 | 24,50 |
| 175.000,00 | 36.415,00 | En adelante | 25,50 |

La tabla transcrita es la vigente en 2026. La nota de consolidación que la acompaña en el texto
fijado —art. 3.1 del Decreto-ley 5/2025, de 25 de marzo, con efectos de 1 de enero de 2025— ya está
incorporada al cuerpo del fichero, así que la escala del cuerpo es la aplicable al ejercicio y la
nota se excluye como nota de consolidación (`sources/README.md`).

## Artículo 611-2. Mínimo del contribuyente.

El importe del mínimo personal del contribuyente es, con carácter general, de 5.550 euros anuales.

Es la única cuantía que Cataluña aprueba del mínimo del art. 56.3 LIRPF: la pone el ticket `W2-CT-02`
(`CataloniaPersonalAndFamilyAllowance`) y este módulo la recibe como `input` ya sumada a los mínimos
estatales por descendientes, ascendientes y discapacidad.

## Artículo 56. Mínimo personal y familiar.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

El apartado 2 es el reparto que implementa `CataloniaMinimumAllocation`. El apartado 3 no se transcribe
porque la cuantía que aprueba Cataluña entra como `input` (art. 611-2).

## Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

## Artículo 74. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.

El número 1.º remite a la escala del art. 611-1, que es la que aprueba la Comunidad; el número 2.º es la
minoración por la parte de la base que corresponde al mínimo; el apartado 2 fija el tipo medio. Las
cinco notas de consolidación que acompañan al apartado 1 se excluyen (`sources/README.md`): la
vigente en 2026 es la del art. 62.2 de la Ley 39/2010, con efectos desde el 1 de enero de 2011.

## Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

El precepto es la versión autonómica del art. 64 estatal: la escala se aplica por separado a las
anualidades del art. 7.k) y al resto de la base, y la minoración por el mínimo se hace con el mínimo
incrementado en 1.980 euros anuales. Las tres notas de consolidación se excluyen; la vigente en 2026
es la de la disposición final 14.3 de la Ley Orgánica 1/2025, con efectos de 3 de abril de 2025.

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

La escala del ahorro no es competencia autonómica: se transcribe la del texto estatal fijado y la única
intervención de la Comunidad es la parte del mínimo del art. 56.3 que el art. 56.2 atribuye a la base
del ahorro, que entra como `input` ya repartida. Las cinco notas de consolidación se excluyen; la
vigente en 2026 es la de la disposición final 7.2 de la Ley 7/2024, con efectos desde el 1 de enero de
2025.

## Interfaz pública

Es la `catala-metadata` congelada por el Planner para el ticket `W2-CT-01`
(`docs/wave2_backlog/cataluna.json`, huella
`f27531386dee71dbc3bf6d611a5a7a9634dce17b0b147a6fdae6095ff5b1154e`), reproducida completa y sin
cambios: los diez sub-scopes que el esqueleto traía comentados se declaran aquí tal como los congeló
el Planner.

```catala-metadata
declaration scope CataloniaMinimumAllocation:
  # Art. 56.2 LIRPF, aplicado al mínimo personal y familiar autonómico modulado por el
  # art. 56.3: el mínimo forma parte primero de la base liquidable general y, por el resto,
  # de la del ahorro (el párrafo tercero es el caso de base general cero).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 611-2 del Decreto Legislativo 1/2024: mínimo personal y familiar autonómico.
  input regional_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output regional_minimum_in_general_base content money
  output regional_minimum_in_savings_base content money

declaration scope CataloniaGeneralScale:
  # Art. 611-1 del Decreto Legislativo 1/2024: escala autonómica de la base liquidable
  # general. Art. 74.1.1.º LIRPF: se aplican los tipos aprobados por la Comunidad.
  input general_taxable_base content money
  # Art. 611-2 del Decreto Legislativo 1/2024: mínimo autonómico total.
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

declaration scope CataloniaSavingsScale:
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

declaration scope CataloniaGrossTax:
  # Art. 73 LIRPF: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías
  # resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y
  # 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente».
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 611-2 del Decreto Legislativo 1/2024: mínimo autonómico.
  input regional_personal_and_family_allowance content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  minimum_allocation_scope scope CataloniaMinimumAllocation
  general_scale_scope scope CataloniaGeneralScale
  savings_scale_scope scope CataloniaSavingsScale
  # Parte de cada base que corresponde al mínimo autonómico (art. 56.2), tal como la
  # reparte `CataloniaMinimumAllocation`, para alimentar las dos escalas.
  internal regional_minimum_in_general_base content money
  internal regional_minimum_in_savings_base content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```

## 1. Reparto del mínimo personal y familiar autonómico (art. 56.2 LIRPF)

El precepto describe un único reparto continuo, con los tres párrafos encadenados en el orden del
texto: el mínimo forma parte de la base liquidable general; si la general es menor que el mínimo,
entra en ella por el importe de la base y el resto en la del ahorro; y si no hay base general, el
mínimo íntegro va al ahorro. La regla general lleva `label` y el caso de base insuficiente es su
`exception`, sin ninguna condición negativa que silencie un conflicto (`AGENTS.md` §1.2).

```catala
scope CataloniaMinimumAllocation:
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

## 2. Escala autonómica de la base liquidable general (art. 611-1 y arts. 74 y 75 LIRPF)

La tabla se declara tramo a tramo con el límite de cada tramo en el tramo inferior (ADR 003 §1.2):
cada fila del BOE trae como «Base liquidable Hasta» el límite superior del tramo anterior y su
«Resto base liquidable Hasta» es la amplitud, de modo que la cuota de la columna «Cuota íntegra»
cierra al céntimo en cada límite.

```catala
scope CataloniaGeneralScale:
  # Art. 611-1: la tabla, tramo a tramo, tal como figura en el Decreto Legislativo 1/2024
  # y con el límite de cada tramo en el tramo inferior.
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,500.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,500.00 -- bracket_width: Present content $9,500.00 -- applicable_rate: 12.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $22,000.00 -- bracket_width: Present content $11,000.00 -- applicable_rate: 16% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $33,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $53,000.00 -- bracket_width: Present content $37,000.00 -- applicable_rate: 21.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $90,000.00 -- bracket_width: Present content $30,000.00 -- applicable_rate: 23.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $55,000.00 -- applicable_rate: 24.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $175,000.00 -- bracket_width: Absent -- applicable_rate: 25.5% }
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

La tabla del art. 76, número 1.º, se transcribe del texto estatal fijado sin ninguna modificación
autonómica: la escala del ahorro es única para todo el territorio común y lo que cambia por
Comunidad es solo la parte del mínimo que el art. 56.2 atribuye a esta base.

```catala
scope CataloniaSavingsScale:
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

El art. 73 suma las dos cuantías. El *scope* publica además cada sumando por separado porque son las
magnitudes que el art. 80.2 LIRPF necesita para diferenciar el tipo de gravamen de cada tipo de renta
(ADR 003 §3.e.5) y las que consume `Catalonia_tax_liability` (W2-CT-13) como cuota íntegra
autonómica.

```catala
scope CataloniaGrossTax:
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
   tratamiento está en el módulo: `CataloniaMinimumAllocation` la acota a `$0` al repartir el mínimo
   (párrafo tercero del art. 56.2) y `Fiscal_math.ProgressiveScale` no grava importe alguno por debajo
   de `$0`, de modo que una base negativa da cuota cero y tipo medio `Absent`. No se corrige ningún
   dato fuera de esos supuestos: un mínimo autonómico negativo o una lista de tramos incoherente son
   errores de quien llama (ADR 003 §4.4). El backlog lo anota como precondición del ticket.
2. **Art. 611-1 — la tabla del BOE cierra al céntimo.** Cada fila trae el límite superior del tramo
   anterior en «Base liquidable Hasta», su amplitud en «Resto base liquidable Hasta» y la cuota
   acumulada en «Cuota íntegra», de modo que el límite pertenece al tramo inferior (ADR 003 §1.2) y la
   aritmética interna de la tabla lo confirma: 12.500,00 × 9,50 % = 1.187,50; 9.500,00 × 12,50 % =
   1.187,50 y 1.187,50 + 1.187,50 = 2.375,00; 11.000,00 × 16,00 % = 1.760,00 y 2.375,00 + 1.760,00 =
   4.135,00; 20.000,00 × 19,00 % = 3.800,00 y 4.135,00 + 3.800,00 = 7.935,00; 37.000,00 × 21,50 % =
   7.955,00 y 7.935,00 + 7.955,00 = 15.890,00; 30.000,00 × 23,50 % = 7.050,00 y 15.890,00 + 7.050,00 =
   22.940,00; 55.000,00 × 24,50 % = 13.475,00 y 22.940,00 + 13.475,00 = 36.415,00. El último tramo se
   abre en «En adelante» con el 25,50 %, sin techo.
3. **Art. 611-2 — el mínimo autonómico es una entrada, no un cálculo.** La cuantía de 5.550 euros es
   la única que Cataluña aprueba del mínimo del art. 56.3 LIRPF; el módulo no la escribe ni la deduce,
   la recibe en `regional_personal_and_family_allowance` del ticket `W2-CT-02`. Los mínimos por
   descendientes, ascendientes y discapacidad son los estatales y llegan ya depurados por
   `Minimo_personal` (W1-11). Un llamador que entregara el mínimo estatal sin modular no sería
   detectado aquí: es contrato del llamador (ADR 003 §4.4).
4. **Art. 74.1.2.º — cuota de la base menos cuota del mínimo.** La cuota de la base liquidable general
   es `escala(base) − escala(parte de la base correspondiente al mínimo)`, literalmente el número 1.º
   seguido del número 2.º. No se simplifica a `escala(base − mínimo)` aunque el resultado coincida para
   una escala progresiva: el texto manda aplicar la escala dos veces y la diferencia es lo que
   `Fiscal_math.ProgressiveScale` devuelve en cada aplicación, con su redondeo por tramo.
5. **Art. 75 — anualidades por alimentos.** La especialidad exige tres hechos: que se satisfagan
   anualidades del art. 7.k por importe positivo, que los hijos no tengan derecho al mínimo por
   descendientes del art. 58 y que el importe de las anualidades sea **inferior** a la base liquidable
   general (`<`, ADR 003 §1.1). El mínimo de la minoración se incrementa en 1.980 euros y se recorta a
   la base. La cláusula «sin que pueda resultar negativa» se aplica con `Money.max`, no con una
   condición negativa sobre otra regla (`AGENTS.md` §1.2); con la escala aplicada por separado a las
   anualidades y al resto, la suma de las dos cuotas coincide con la de la base entera, de modo que el
   suelo solo actúa si el redondeo por tramo separase las dos ramas.
6. **Art. 74.2 — tipo medio de gravamen.** Se divide la cuota del apartado 1 por la base liquidable
   general y se expresa el cociente como fracción en `[0, 1]` con cuatro decimales de fracción
   (`Decimal.round_to_decimal`): los dos decimales del porcentaje que pide el precepto son cuatro de la
   fracción (`19,25 %` = `0.1925`), de modo que el resultado es el mismo y la unidad es la única que
   usa el proyecto (ADR 003 §3.e.2, divergencia D-4). El cociente no existe con base cero y la ley no
   fija entonces ningún tipo medio, así que la salida es `optional of decimal` con `Absent` en ese
   único caso y en el de base negativa (ADR 003 §3.e.4, divergencia D-5).
7. **Redondeo.** Todas las cuotas se obtienen de `Fiscal_math.ProgressiveScale` y su redondeo es el
   nativo de `money` en Catala 1.3.2, documentado en `src/core/fiscal_types.catala_en.md` §4: cada
   producto redondea al céntimo. La cuota autonómica es la resta de dos importes de escala y la suma
   del art. 73 de dos cuotas; las tres operaciones son exactas sobre importes ya redondeados, así que
   no hay cadena en `decimal` que arrastrar (ADR 003 §3.c.2 y §3.d.1). El único redondeo propio del
   módulo es el del tipo medio (nota 6), que es un tipo y no un importe.
8. **Art. 76 — la escala del ahorro no se modula por Comunidad.** Se transcribe la tabla del texto
   estatal fijado (6.000, 50.000, 200.000 y 300.000 euros; 9,5 %, 10,5 %, 11,5 %, 13,5 % y 15 %); la
   única intervención autonómica en la base del ahorro es la parte del mínimo del art. 56.3 que el art.
   56.2 le atribuye, y esa parte entra como `input` ya repartida por
   `CataloniaMinimumAllocation`.
9. **Art. 73 — la cuota de cada tipo de renta.** Además de la suma, `CataloniaGrossTax` publica la
   cuota de la base liquidable general y la de la del ahorro, que son las que el art. 80.2 necesita
   para diferenciar el tipo de gravamen de cada tipo de renta (ADR 003 §3.e.5) y las que consume
   `Catalonia_tax_liability` (W2-CT-13). La cuota íntegra autonómica es además la magnitud de
   referencia de los topes del 10 % y del 5 % de la cuota íntegra autonómica de los arts. 612-6,
   612-7, 612-8 y 612-14 y de la deducción del art. 612-10, todas de esta misma comunidad.
