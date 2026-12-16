> Module Isd_state_tariff_and_tax
> Using Fiscal_math

# W5-ISD-05 — Tarifa estatal de la donación (art. 21) y cuantía tributaria por coeficiente multiplicador del patrimonio preexistente (art. 22)

Texto literal copiado sin modificar de `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (Ley 29/1987, de
18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, texto consolidado fijado en
`sources/MANIFEST.json`). Ninguno de los artículos 20 a 22 figura entre los preceptos con reforma de
efectos 1-1-2027 que enumera `sources/README.md`, así que la redacción del fichero de `2026/` es la
vigente durante el ejercicio 2026.

Dos *scope* cubren el capítulo: `IsdStateTariff` (art. 21.1 y 21.2: la escala estatal de la tarifa, y
art. 21.3: los supuestos en que esa escala rige aunque la Comunidad Autónoma haya aprobado la suya) e
`IsdMultiplierCoefficient` (art. 22.1 y 22.2: el coeficiente multiplicador del patrimonio preexistente,
la regla de reducción del exceso y la cuota tributaria resultante).

La escala del art. 21.2 no se declara aquí como un tipo propio: se transcribe como
`list of Fiscal_math.ScaleBracket` y se aplica con `Fiscal_math.ProgressiveScale`, que recibe la tabla
de tramos y la base y devuelve la cuota de la escala (`ADR 003` §1.2, `ADR 012` §8.1). La columna
«Cuota íntegra» de la tabla no se guarda: es el resultado del cálculo y se contrasta límite a límite en
`src/isd/tests/test_isd_state_tariff_and_tax.catala_en.md`.

```catala-metadata
# Arts. 21 y 22 de la Ley 29/1987: tarifa estatal de la donación y cuantía tributaria por
# aplicación del coeficiente multiplicador del patrimonio preexistente.
declaration enumeration IsdRelationshipGroup:
  -- GroupI
  -- GroupII
  -- GroupIII
  -- GroupIV

declaration scope IsdStateTariff:
  input taxable_base content money
  # Art. 21.1 ISD: la escala aprobada por la Comunidad Autónoma. Art. 21.2 ISD: «Si la
  # Comunidad Autónoma no hubiese aprobado la escala [...] o si aquélla no hubiese asumido
  # competencias normativas en materia de Impuesto sobre Sucesiones y Donaciones o no resultase
  # aplicable a los sujetos pasivos la normativa propia de la Comunidad, la base liquidable será
  # gravada a los tipos que se indican en la siguiente escala». Son tres condiciones y no dos: la
  # de no haber asumido competencias normativas se declara con `regional_regulation_applicable`
  # en falso, porque sin competencias no hay normativa propia de la Comunidad que resulte
  # aplicable (ADR 031 §4.2).
  input regional_scale_approved content boolean
  input regional_regulation_applicable content boolean
  # Art. 21.3 ISD: «En el caso de obligación real de contribuir, la tarifa aplicable será la
  # establecida en el apartado anterior. La misma tarifa será aplicable [...] en los casos de
  # donación de bienes inmuebles situados en el extranjero o cuando el sujeto pasivo o el
  # causante fuesen no residentes en territorio español».
  input real_obligation_to_contribute content boolean
  input real_estate_located_abroad content boolean
  input taxpayer_or_donor_not_resident content boolean
  internal state_tariff_applies content boolean
  scale_scope scope Fiscal_math.ProgressiveScale
  # La tabla del art. 21.2, transcrita literalmente por el Coder en el cuerpo del módulo: es la
  # que alimenta `scale_scope`.
  output state_scale content list of Fiscal_math.ScaleBracket
  # Art. 21.1 y 21.2 ISD: la cuota íntegra. Vale `$0.00` cuando la tarifa estatal no rige: la
  # cuota íntegra es entonces la de la escala autonómica del art. 21.1, que publica el módulo de
  # la Comunidad, y `$0.00` significa «la tarifa estatal no rige», no «cuota nula» (ADR 031
  # §4.3).
  output gross_tax content money

declaration scope IsdMultiplierCoefficient:
  # Art. 22.2 ISD: «establecidos en función del patrimonio preexistente del contribuyente y del
  # grupo, según el grado de parentesco, señalado en el artículo 20». El grupo es un hecho de
  # parentesco que el llamador acredita (ADR 003 §4.2), no un dato que este scope deduzca.
  input relationship_group content IsdRelationshipGroup
  input preexisting_wealth content money
  # Art. 22.1 y 22.2 ISD: coeficientes y cuantías aprobados por la Comunidad Autónoma; si no lo
  # están o su normativa no resulta aplicable, rige la tabla estatal.
  input regional_coefficients_approved content boolean
  input regional_regulation_applicable content boolean
  input gross_tax content money
  internal coefficient_scale_applies content boolean
  internal applicable_coefficient content decimal
  internal previous_coefficient content decimal
  internal preexisting_wealth_tier_ceiling content money
  internal multiplier_difference content money
  internal preexisting_wealth_difference content money
  internal excess_amount content money
  # Art. 22.1 ISD: «La cuota tributaria por este impuesto se obtendrá aplicando a la cuota
  # íntegra el coeficiente multiplicador». Las cuatro salidas son las magnitudes de la tabla
  # estatal; cuando la Comunidad ha aprobado sus coeficientes, el aplicable lo publica su módulo
  # autonómico y la reducción del exceso no opera (ADR 031 §4.3).
  output multiplier_coefficient content decimal
  output tax_with_multiplier content money
  output excess_reduction content money
  output tax_liability content money
```

## 1. Texto literal del BOE

### Artículo 20. Base liquidable. (solo el apartado 2.a), que fija los grupos del art. 22)

a) La que corresponda de las incluidas en los grupos siguientes:

Grupo I: adquisiciones por descendientes y adoptados menores de veintiún años, 15.956,87 euros, más 3.990,72 euros por cada año menos de veintiuno que tenga el causahabiente, sin que la reducción pueda exceder de 47.858,59 euros.

Grupo II: adquisiciones por descendientes y adoptados de veintiuno o más años, cónyuges, ascendientes y adoptantes, 15.956,87 euros.

Grupo III: adquisiciones por colaterales de segundo y tercer grado, ascendientes y descendientes por afinidad, 7.993,46 euros.

Grupo IV: en las adquisiciones por colaterales de cuarto grado, grados más distantes y extraños, no habrá lugar a reducción.

### Artículo 21. Tarifa.

1\. La cuota íntegra del impuesto se obtendrá aplicando a la base liquidable, calculada según lo dispuesto en el artículo anterior, la escala que, conforme a lo previsto en la Ley 21/2001, de 27 de diciembre, por la que se regulan las medidas fiscales y administrativas del nuevo sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, haya sido aprobada por la Comunidad Autónoma.

2\. Si la Comunidad Autónoma no hubiese aprobado la escala a que se refiere el apartado anterior o si aquélla no hubiese asumido competencias normativas en materia de Impuesto sobre Sucesiones y Donaciones o no resultase aplicable a los sujetos pasivos la normativa propia de la Comunidad, la base liquidable será gravada a los tipos que se indican en la siguiente escala:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable - Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0,00 |  | 7.993,46 | 7,65 |
| 7.993,46 | 611,50 | 7.987,45 | 8,50 |
| 15.980,91 | 1.290,43 | 7.987,45 | 9,35 |
| 23.968,36 | 2.037,26 | 7.987,45 | 10,20 |
| 31.955,81 | 2.851,98 | 7.987,45 | 11,05 |
| 39.943,26 | 3.734,59 | 7.987,45 | 11,90 |
| 47.930,72 | 4.685,10 | 7.987,45 | 12,75 |
| 55.918,17 | 5.703,50 | 7.987,45 | 13,60 |
| 63.905,62 | 6.789,79 | 7.987,45 | 14,45 |
| 71.893,07 | 7.943,98 | 7.987,45 | 15,30 |
| 79.880,52 | 9.166,06 | 39.877,15 | 16,15 |
| 119.757,67 | 15.606,22 | 39.877,16 | 18,70 |
| 159.634,83 | 23.063,25 | 79.754,30 | 21,25 |
| 239.389,13 | 40.011,04 | 159.388,41 | 25,50 |
| 398.777,54 | 80.655,08 | 398.777,54 | 29,75 |
| 797.555,08 | 199.291,40 | en adelante | 34,00 |

3\. En el caso de obligación real de contribuir, la tarifa aplicable será la establecida en el apartado anterior. La misma tarifa será aplicable, en el supuesto de obligación personal de contribuir, en los casos de donación de bienes inmuebles situados en el extranjero o cuando el sujeto pasivo o el causante fuesen no residentes en territorio español.

### Artículo 22. Cuota tributaria.

1\. La cuota tributaria por este impuesto se obtendrá aplicando a la cuota íntegra el coeficiente multiplicador en función de la cuantía de los tramos del patrimonio preexistente que, conforme a lo previsto en la Ley 21/2001, de 27 de diciembre, por la que se regulan las medidas fiscales y administrativas del nuevo sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma y del grupo, según el grado de parentesco, señalado en el artículo 20.

2\. Si la Comunidad Autónoma no hubiese aprobado el coeficiente o la cuantía de los tramos a que se refiere el apartado anterior, o no resultase aplicable a los sujetos pasivos la normativa propia de la Comunidad, se aplicará el que corresponda de los que se indican a continuación, establecidos en función del patrimonio preexistente del contribuyente y del grupo, según el grado de parentesco, señalado en el artículo 20:

|  |  |  |  |
| --- | --- | --- | --- |
| Patrimonio preexistente – Euros | Grupos del artículo 20 | Grupos del artículo 20 | Grupos del artículo 20 |
| Patrimonio preexistente – Euros | I y II | III | IV |
| De 0 a 402.678,11 .......................................... | 1,0000 | 1,5882 | 2,0000 |
| De más de 402.678,11 a 2.007.380,43...... | 1,0500 | 1,6676 | 2,1000 |
| De más de 2.007.380,43 a 4.020.770,98... | 1,1000 | 1,7471 | 2,2000 |
| Más de 4.020.770,98...................................... | 1,2000 | 1,9059 | 2,4000 |

Cuando la diferencia entre la cuota tributaria obtenida por la aplicación del coeficiente multiplicador que corresponda y la que resultaría de aplicar a la misma cuota íntegra el coeficiente multiplicador inmediato inferior sea mayor que la que exista entre el importe del patrimonio preexistente tenido en cuenta para la liquidación y el importe máximo del tramo de patrimonio preexistente que motivaría la aplicación del citado coeficiente multiplicador inferior, aquélla se reducirá en el importe del exceso.

3\. En la valoración del patrimonio preexistente del contribuyente se aplicarán las siguientes reglas:

a) La valoración se realizará conforme a las reglas del Impuesto sobre el Patrimonio.

b) Cuando se trate de adquisiciones "mortis causa", se excluirá el valor de los bienes y derechos por cuya adquisición se haya satisfecho el impuesto como consecuencia de una donación anterior realizada por el causante. La misma regla se aplicará en el caso de acumulación de donaciones.

c) En el patrimonio preexistente se incluirá el valor de los bienes y derechos que el cónyuge que hereda perciba como consecuencia de la disolución de la sociedad conyugal.

## 2. La escala del art. 21.2 como tabla de tramos

Cada fila de la tabla es un tramo y sus tres datos son exactamente las tres columnas que no son la
cuota acumulada (`Fiscal_math.ScaleBracket`): el límite inferior de la base liquidable del tramo
(`bracket_floor`), la amplitud del tramo (`bracket_width`, `Absent` en «en adelante») y el tipo
marginal (`applicable_rate`). El límite de cada tramo pertenece al tramo inferior, que es la aritmética
interna de la tabla: la fila de `7.993,46` publica como cuota acumulada `7.993,46 × 7,65 % = 611,50` y
la fila siguiente arranca de esa cuota sumando el 8,50 % del *resto* (`ADR 003` §1.2).

La tabla cierra al céntimo en los dieciséis límites, y esa comprobación es la que fija el reparto de
los extremos: `398.777,54 × 29,75 % = 118.636,32` y `80.655,08 + 118.636,32 = 199.291,40`, que es la
cuota acumulada que publica el último límite. Se verifica límite a límite en los tests, con el mismo
criterio que `src/core/tests/test_fiscal_math.catala_en.md`.

Las dos amplitudes con céntimos (`39.877,15` y `39.877,16`, y `398.777,54`) y los tipos con dos
decimales no producen fracciones de céntimo en ningún límite, así que la suma de los tramos coincide
exactamente con la columna «Cuota íntegra» del BOE. Fuera de los límites, el redondeo por operación de
`money` hace que un incremento de un céntimo por debajo del céntimo de cuota desaparezca, igual que en
el resto de escalas del proyecto (`src/core/fiscal_math.catala_en.md` §4).

## 3. Cuándo rige la tarifa estatal (art. 21.1, 21.2 y 21.3)

El art. 21.1 aplica «la escala [...] aprobada por la Comunidad Autónoma». El art. 21.2 abre la tarifa
estatal en **tres** condiciones y el art. 21.3 añade tres supuestos propios en que la tarifa estatal
también rige aunque la Comunidad haya aprobado la suya. `state_tariff_applies` reúne los cinco hechos
que el contrato declara:

1. La Comunidad Autónoma no ha aprobado la escala (art. 21.2, primera condición).
2. La Comunidad no ha asumido competencias normativas en materia del impuesto, o su normativa propia no
   resulta aplicable al sujeto pasivo (art. 21.2, segunda y tercera condiciones). Las dos se declaran
   con un solo booleano, `regional_regulation_applicable` en falso: una Comunidad sin competencias
   normativas no tiene normativa propia que resulte aplicable, de modo que el hecho que el llamador
   acredita es el mismo (`ADR 031` §4.2).
3. Obligación real de contribuir (art. 21.3, primer inciso).
4. Donación de bienes inmuebles situados en el extranjero (art. 21.3).
5. Sujeto pasivo o causante no residentes en territorio español (art. 21.3).

Los cinco son hechos del llamador: el scope no deduce la residencia ni la situación del inmueble. Los
supuestos 3 a 5 son alternativos entre sí y concurrentes con los dos primeros, y por eso se combinan
con `or` en una sola definición en lugar de encadenarse como excepciones: no hay prelación que fijar
porque el resultado es el mismo (`AGENTS.md` §1.2).

`state_scale` publica siempre la tabla del art. 21.2, que es la única que este módulo transcribe, y
`gross_tax` publica la cuota de esa escala. Cuando la tarifa estatal no rige, la cuota íntegra es la
que produzca la escala autonómica del art. 21.1, que este módulo no transcribe ni calcula: la salida
vale `$0.00`, que significa «la tarifa estatal no rige» y no «cuota nula» —no hay magnitud ausente,
hay una cuota estatal que el Estado no liquida—, y el llamador toma la cuota íntegra aplicable del
módulo de la tarifa de la Comunidad (`ADR 031` §4.3). Es la misma convención que el resto de la capa:
cada módulo publica su propio importe y el integrador elige (`ADR 012` §9).

## 4. El coeficiente multiplicador del art. 22

La tabla del art. 22.2 son cuatro tramos de patrimonio preexistente por tres columnas de grupo. Los
grupos I y II comparten columna, de modo que el coeficiente depende del grupo y del tramo. El tramo se
cierra por arriba con `<=`: el texto dice «De 0 a 402.678,11» y «De más de 402.678,11 a 2.007.380,43»,
así que el importe exactamente igual al límite pertenece al tramo inferior (`ADR 003` §1.2). El último
tramo se abre por arriba («Más de 4.020.770,98») y no tiene techo.

Los coeficientes se transcriben con sus cuatro decimales y no se redondean: `money * decimal` redondea
el importe, no el tipo (`ADR 003` §3.e.3). El producto de la cuota íntegra por el coeficiente es una
sola operación sobre `money` y redondea una única vez al céntimo, que es la magnitud legal que el art.
22.1 nombra («la cuota tributaria [...] aplicando a la cuota íntegra el coeficiente multiplicador»).

### La regla de reducción del exceso (art. 22.2, párrafo final)

El segundo párrafo del art. 22.2 compara dos diferencias y reduce la cuota tributaria en el exceso de la
primera sobre la segunda:

- `multiplier_difference`: la cuota tributaria obtenida con el coeficiente que corresponda menos la que
  resultaría de aplicar a la misma cuota íntegra el coeficiente inmediato inferior. Son dos importes
  legales —cada uno es «la cuota tributaria obtenida por la aplicación» del coeficiente respectivo—, de
  modo que cada producto redondea al céntimo por separado y la resta opera sobre importes ya redondeados
  (`ADR 003` §3.c.2).
- `preexisting_wealth_difference`: el importe del patrimonio preexistente menos el importe máximo del
  tramo de patrimonio preexistente que motivaría la aplicación del coeficiente inferior.
- `excess_amount`: el exceso, con suelo en `$0` porque una diferencia negativa no es un exceso que la
  ley mande reducir (`ADR 003` §4.1).
- `excess_reduction` y `tax_liability`: la reducción solo opera cuando rige la tabla estatal de
  coeficientes —con coeficientes autonómicos vale `$0.00`, porque la regla que se aplica entonces es la
  de la Comunidad (`ADR 031` §4.3)—, y la cuota tributaria es la diferencia entre la cuota con
  coeficiente y la reducción, con suelo en `$0` porque es una minoración (`ADR 003` §4.1).

En el primer tramo no existe coeficiente multiplicador inmediato inferior y la ley no manda reducir
nada: `previous_coefficient` se fija igual al coeficiente aplicable, con lo que
`multiplier_difference` vale `$0.00` y la reducción es `$0.00` sin ninguna rama especial (`ADR 012`
§8.2). `preexisting_wealth_tier_ceiling` vale `$0.00` en ese mismo tramo, que es el suelo del importe
del patrimonio preexistente.

La continuidad es la prueba de que la regla está bien leída: con la cuota íntegra de `$50,000.00` y el
grupo III, un patrimonio de `$402,678.11` da `1.5882 × 50.000,00 = 79.410,00`; un céntimo más de
patrimonio activa el `1,6676` (`83.380,00`) y la reducción del exceso `83.380,00 − 79.410,00 − 0,01 =
3.969,99` devuelve la cuota a `79.410,01`. Sin la reducción habría un salto de `3.970,00` por un
céntimo de patrimonio.

### El patrimonio preexistente (art. 22.3)

El art. 22.3.a) remite a «las reglas del Impuesto sobre el Patrimonio» y sus letras b) y c) contienen
reglas de exclusión (bienes por los que ya se satisfizo el impuesto en una donación anterior del
causante) e inclusión (bienes que el cónyuge hereda por la disolución de la sociedad conyugal). Ni la
Ley 19/1991 del Impuesto sobre el Patrimonio ni esas operaciones están en el alcance de este módulo: el
patrimonio preexistente entra ya valorado como `preexisting_wealth`, con su contrato escrito al lado del
`input` (`ADR 003` §4.2, `ADR 012` §8.4).

## 5. Redondeo

Se aplica `ADR 003` sin excepciones nuevas:

1. La cuota de la escala es la que calcula `Fiscal_math.ProgressiveScale`: cada tramo redondea su
   producto al céntimo y la suma redondea al céntimo, que es el redondeo nativo de `money`.
2. La cuota con coeficiente es un solo producto `cuota_íntegra * coeficiente`, con una única conversión
   a `money`.
3. La reducción del exceso es una resta de dos importes legales ya redondeados, y la cuota tributaria es
   otra resta, sin ningún producto ni división encadenados.
4. El coeficiente no se redondea y no se calcula ningún tipo medio.
5. `taxable_base` y `preexisting_wealth` son importes de entrada: no se acotan a `$0` en este módulo. La
   base liquidable no puede ser negativa porque el art. 20 lo impide en el módulo que la calcula
   (`W5-ISD-04`); si el llamador entrega una base negativa, `Fiscal_math.ProgressiveScale` devuelve
   `$0.00` en todos los tramos y la cuota es `$0.00`, que es su comportamiento documentado.

## 6. Fuera de alcance

- La escala autonómica del art. 21.1: la publica el módulo de la tarifa de cada Comunidad Autónoma
  (`Galicia_isd_tariff` en esta tanda).
- La tabla de coeficientes autonómica del art. 22.1: igualmente, es del módulo autonómico. Este módulo
  solo publica la tabla estatal del art. 22.2.
- La valoración del patrimonio preexistente del art. 22.3.
- Los párrafos del art. 22.2 sobre seguros sobre la vida y sobre causahabientes desconocidos: el
  primero reparte el coeficiente por el patrimonio del beneficiario y su parentesco con el contratante,
  que son dos hechos del llamador y no cambian la tabla; el segundo se refiere a una sucesión, fuera del
  hecho imponible de la donación.
- El art. 22.4 (coeficiente en la obligación real de contribuir) no añade coeficientes: remite al
  apartado 2, que ya es la tabla estatal de este módulo, y su segundo inciso reitera los supuestos del
  art. 21.3.
- El art. 23 bis (bonificación de Ceuta y Melilla) y el art. 23 (deducción por doble imposición
  internacional), que operan sobre la cuota tributaria ya calculada.

## 7. Implementación

```catala
scope IsdStateTariff:
  # Art. 21.3: «En el caso de obligación real de contribuir, la tarifa aplicable será la
  # establecida en el apartado anterior. La misma tarifa será aplicable [...] en los casos de
  # donación de bienes inmuebles situados en el extranjero o cuando el sujeto pasivo o el
  # causante fuesen no residentes en territorio español». Los tres supuestos son alternativos
  # entre sí y concurrentes con los del art. 21.2, y por eso se suman con `or` a la misma
  # definición en lugar de encadenarse como excepciones.
  definition state_tariff_applies equals
    not regional_scale_approved
    or not regional_regulation_applicable
    or real_obligation_to_contribute
    or real_estate_located_abroad
    or taxpayer_or_donor_not_resident

  # Art. 21.2: la escala estatal, tramo a tramo, tal como figura en el BOE. El límite de cada
  # tramo pertenece al tramo inferior y la columna «Cuota íntegra» no se guarda (ADR 003 §1.2).
  definition state_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $7,993.46 -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $7,993.46 -- bracket_width: Present content $7,987.45 -- applicable_rate: 8.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $15,980.91 -- bracket_width: Present content $7,987.45 -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $23,968.36 -- bracket_width: Present content $7,987.45 -- applicable_rate: 10.20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $31,955.81 -- bracket_width: Present content $7,987.45 -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $39,943.26 -- bracket_width: Present content $7,987.45 -- applicable_rate: 11.90% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $47,930.72 -- bracket_width: Present content $7,987.45 -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $55,918.17 -- bracket_width: Present content $7,987.45 -- applicable_rate: 13.60% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $63,905.62 -- bracket_width: Present content $7,987.45 -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $71,893.07 -- bracket_width: Present content $7,987.45 -- applicable_rate: 15.30% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $79,880.52 -- bracket_width: Present content $39,877.15 -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $119,757.67 -- bracket_width: Present content $39,877.16 -- applicable_rate: 18.70% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $159,634.83 -- bracket_width: Present content $79,754.30 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $239,389.13 -- bracket_width: Present content $159,388.41 -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $398,777.54 -- bracket_width: Present content $398,777.54 -- applicable_rate: 29.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $797,555.08 -- bracket_width: Absent -- applicable_rate: 34.00% }
  ]

  # Art. 21.1 y 21.2: la escala sobre la base liquidable de la donación.
  definition scale_scope.scale_brackets equals state_scale
  definition scale_scope.base_amount equals taxable_base

  # Art. 21.2: cuota íntegra según la escala estatal. Cuando la tarifa estatal no rige, la
  # cuota íntegra es la de la escala autonómica del art. 21.1, que no es de este módulo: la
  # salida es `$0.00` y el llamador toma el importe del módulo de la tarifa autonómica.
  definition gross_tax equals
    if state_tariff_applies then scale_scope.scale_gross_tax else $0.00

scope IsdMultiplierCoefficient:
  # Art. 22.2: «Si la Comunidad Autónoma no hubiese aprobado el coeficiente o la cuantía de los
  # tramos [...] o no resultase aplicable a los sujetos pasivos la normativa propia de la
  # Comunidad, se aplicará el que corresponda de los que se indican a continuación».
  definition coefficient_scale_applies equals
    not regional_coefficients_approved or not regional_regulation_applicable

  # Art. 22.2, tramo primero («De 0 a 402.678,11») frente a los siguientes («De más de ...»): el
  # importe exactamente igual al límite pertenece al tramo inferior (ADR 003 §1.2). El último
  # tramo («Más de 4.020.770,98») no tiene techo.
  definition applicable_coefficient equals
    match relationship_group with pattern
    -- GroupI: (if preexisting_wealth <= $402,678.11 then 1.0000
                else if preexisting_wealth <= $2,007,380.43 then 1.0500
                else if preexisting_wealth <= $4,020,770.98 then 1.1000
                else 1.2000)
    -- GroupII: (if preexisting_wealth <= $402,678.11 then 1.0000
                 else if preexisting_wealth <= $2,007,380.43 then 1.0500
                 else if preexisting_wealth <= $4,020,770.98 then 1.1000
                 else 1.2000)
    -- GroupIII: (if preexisting_wealth <= $402,678.11 then 1.5882
                  else if preexisting_wealth <= $2,007,380.43 then 1.6676
                  else if preexisting_wealth <= $4,020,770.98 then 1.7471
                  else 1.9059)
    -- GroupIV: (if preexisting_wealth <= $402,678.11 then 2.0000
                 else if preexisting_wealth <= $2,007,380.43 then 2.1000
                 else if preexisting_wealth <= $4,020,770.98 then 2.2000
                 else 2.4000)

  # Art. 22.2, párrafo final: «el coeficiente multiplicador inmediato inferior». En el primer
  # tramo no hay coeficiente inferior: se fija igual al aplicable, con lo que la diferencia de
  # cuotas vale `$0.00` y la ley no manda reducir nada (ADR 012 §8.2).
  definition previous_coefficient equals
    match relationship_group with pattern
    -- GroupI: (if preexisting_wealth <= $402,678.11 then 1.0000
                else if preexisting_wealth <= $2,007,380.43 then 1.0000
                else if preexisting_wealth <= $4,020,770.98 then 1.0500
                else 1.1000)
    -- GroupII: (if preexisting_wealth <= $402,678.11 then 1.0000
                 else if preexisting_wealth <= $2,007,380.43 then 1.0000
                 else if preexisting_wealth <= $4,020,770.98 then 1.0500
                 else 1.1000)
    -- GroupIII: (if preexisting_wealth <= $402,678.11 then 1.5882
                  else if preexisting_wealth <= $2,007,380.43 then 1.5882
                  else if preexisting_wealth <= $4,020,770.98 then 1.6676
                  else 1.7471)
    -- GroupIV: (if preexisting_wealth <= $402,678.11 then 2.0000
                 else if preexisting_wealth <= $2,007,380.43 then 2.0000
                 else if preexisting_wealth <= $4,020,770.98 then 2.1000
                 else 2.2000)

  # Art. 22.2, párrafo final: «el importe máximo del tramo de patrimonio preexistente que
  # motivaría la aplicación del citado coeficiente multiplicador inferior». En el primer tramo
  # no hay tramo inferior y el suelo del patrimonio preexistente es `$0.00`.
  definition preexisting_wealth_tier_ceiling equals
    if preexisting_wealth <= $402,678.11 then $0.00
    else if preexisting_wealth <= $2,007,380.43 then $402,678.11
    else if preexisting_wealth <= $4,020,770.98 then $2,007,380.43
    else $4,020,770.98

  # Art. 22.2, párrafo final: «la diferencia entre la cuota tributaria obtenida por la
  # aplicación del coeficiente multiplicador que corresponda y la que resultaría de aplicar a
  # la misma cuota íntegra el coeficiente multiplicador inmediato inferior». Son dos importes
  # legales y cada producto redondea una sola vez al céntimo (ADR 003 §3.c.2).
  definition multiplier_difference equals
    (gross_tax * applicable_coefficient) - (gross_tax * previous_coefficient)

  # Art. 22.2, párrafo final: «la que exista entre el importe del patrimonio preexistente
  # tenido en cuenta para la liquidación y el importe máximo del tramo de patrimonio preexistente
  # que motivaría la aplicación del citado coeficiente multiplicador inferior». Es una
  # diferencia de importes, con suelo en `$0` (ADR 003 §4.1).
  definition preexisting_wealth_difference equals
    Money.max of $0, (preexisting_wealth - preexisting_wealth_tier_ceiling)

  # Art. 22.2, párrafo final: «aquélla se reducirá en el importe del exceso», con suelo en `$0`
  # porque una diferencia negativa no es un exceso que la ley mande reducir (ADR 003 §4.1).
  definition excess_amount equals
    Money.max of $0, (multiplier_difference - preexisting_wealth_difference)

  # Art. 22.1: «La cuota tributaria por este impuesto se obtendrá aplicando a la cuota íntegra
  # el coeficiente multiplicador». El coeficiente no se redondea: `money * decimal` redondea el
  # importe, no el tipo (ADR 003 §3.e.3).
  definition multiplier_coefficient equals applicable_coefficient
  definition tax_with_multiplier equals gross_tax * multiplier_coefficient

  # Art. 22.2, párrafo final: la reducción del exceso solo opera cuando rige la tabla estatal de
  # coeficientes; si la Comunidad ha aprobado los suyos, la regla que se aplica es la suya.
  definition excess_reduction equals
    if coefficient_scale_applies then excess_amount else $0.00

  # Art. 22.1 y 22.2: cuota tributaria, con el suelo de toda minoración en `$0` (ADR 003 §4.1).
  definition tax_liability equals
    Money.max of $0, (tax_with_multiplier - excess_reduction)
```
