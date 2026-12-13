> Using Isd_state_tariff_and_tax
> Using Fiscal_math

# Tests (Oracle) — W5-ISD-05 Tarifa estatal de la donación (art. 21) y cuantía tributaria por
# coeficiente multiplicador del patrimonio preexistente (art. 22)

Oracle ciego del ticket `W5-ISD-05` (arts. 21 y 22 de la Ley 29/1987, del Impuesto sobre Sucesiones
y Donaciones, más los grupos del art. 20.2 para leer la tabla del art. 22.2). Los valores esperados
de este fichero están deducidos a mano del texto fijado, con la aritmética escrita junto a cada
caso, y **no** proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Si un caso falla, el
hallazgo es que el módulo o la spec están mal: se escala con el cierre JSON, no se ajusta el caso.

Texto fijado: `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
ecc4d995586c21893790b4a1b83594d88cdb9b58) [ISD_29_1987]. La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave5_backlog/isd_donaciones.json`, con huella
`1af42d8c253becd8dd1edff7bc0d871bdec21eb60c4a6537dfa39a0e8ac851b9`.

Esta versión incorpora el arbitraje de ADR 031 §4: el art. 22.3.c) se transcribe «hereda», el art.
21.2 se cuenta con **tres** condiciones (la segunda subsumida en la tercera, ADR 031 §4.2) y la cuota
íntegra que grava el coeficiente es la que el llamador entrega, no necesariamente la estatal (ADR 031
§4.3). No se ha cambiado ninguna cifra de los casos anteriores: el coeficiente y la cuota que
aseveran son los de la tabla estatal cuando la tabla estatal rige (ADR 031 §4.5).

## 0. Convenciones que fijan los valores esperados

- **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2 y, para el art. 22.2, la
  propia redacción: «De 0 a 402.678,11» frente a «De más de 402.678,11 a 2.007.380,43»). En el
  importe exacto `u` rige el tipo o el coeficiente del tramo que empieza en `u`, y la cuota en `u`
  es exactamente la de la columna «Cuota íntegra – Euros» de esa fila del BOE. La columna se
  comprueba fila a fila en §2.
- **Redondeo por operación de `money` y uno solo hacia `money`** (`src/core/fiscal_math.catala_en.md`
  §4 y ADR 003 §3.d): cada producto `tipo × base del tramo` redondea al céntimo alejándose de cero y
  la cuota es la **suma de importes ya redondeados**, no el redondeo de la suma exacta. Una
  consecuencia que usan casi todos los casos: un exceso de `$0.01` en un tramo aporta `0,01 × t`,
  que para todos los tipos de la tabla (7,65 % a 34 %) es menor que medio céntimo, es decir
  `$0.00`. Por eso `u - $0.01`, `u` y `u + $0.01` dan la misma cuota en los dieciséis límites, y esa
  tripleta es la prueba de que el límite se coloca en el tramo inferior.
- **Importes negativos imposibles**: la base liquidable del art. 20 y el patrimonio preexistente del
  art. 22.3 no pueden ser negativos (`AGENTS.md` §1.1: no se inventa una regla para la base
  negativa). El recorte a `$0` de cada tramo da `gross_tax = $0` con una base negativa, que es el
  valor coherente, y el tramo inferior del art. 22.2 es el único abierto por abajo, así que un
  patrimonio negativo cae en la fila «De 0 a 402.678,11».
- **La cuota con coeficiente es un solo producto**: `tax_with_multiplier = cuota íntegra ×
  coeficiente` con un `money * decimal` que redondea el importe y no el tipo (ADR 003 §3.e.3). La
  reducción del exceso del art. 22.2 y la cuota tributaria son restas de importes legales ya
  redondeados, exactas al céntimo.
- **Qué significa `gross_tax` en cada *scope*.** En `IsdStateTariff` es la cuota íntegra de la tabla
  estatal y vale `$0.00` cuando la tarifa estatal no rige —escala autonómica aprobada y su normativa
  aplicable, sin ninguno de los tres supuestos del art. 21.3—, porque el Estado no liquida entonces
  cuota íntegra ninguna: `$0.00` es una cuota estatal nula, no un centinela de «no aplicable» (ADR
  031 §4.3 y §4.5). En `IsdMultiplierCoefficient`, en cambio, `gross_tax` es un **dato del
  llamador**: la cuota íntegra aplicable, sea la estatal o la autonómica que publica el módulo de
  tarifa de la Comunidad (ADR 031 §4.3, decisión 2). Por eso los casos del coeficiente entregan
  siempre la cuota íntegra como literal y nunca esperan el `$0.00` de la tarifa estatal como si fuera
  una cuota nula (ADR 031 §4.5, punto 3).

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 21 ISD — `sources/isd_29_1987/2026/BOE-A-1987-28141.md:426-452`

```text
###### Artículo 21. Tarifa.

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
```

### Artículo 22 ISD — `sources/isd_29_1987/2026/BOE-A-1987-28141.md:488-513`

El bloque es el rango completo `:488-513`, sin saltarse ningún párrafo: el apartado 1, el apartado 2
con su tabla, el párrafo final del apartado 2 (la reducción del exceso) y sus dos párrafos de cierre
(seguros sobre la vida y causahabientes desconocidos), y el apartado 3 con sus tres letras.

```text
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

En los casos de seguros sobre la vida se aplicará el coeficiente que corresponde al patrimonio preexistente del beneficiario y al grupo en que por su parentesco con el contratante estuviese encuadrado. En los seguros colectivos o contratados por las empresas en favor de sus empleados se estará al coeficiente que corresponda al patrimonio preexistente del beneficiario y al grado de parentesco entre éste y el asegurado.

Si no fuesen conocidos los causahabientes en una sucesión, se aplicará el coeficiente establecido para los colaterales de cuarto grado y extraños cuando el patrimonio preexistente exceda de 4.020.770,98 euros, sin perjuicio de la devolución que proceda una vez que aquéllos fuesen conocidos.

3\. En la valoración del patrimonio preexistente del contribuyente se aplicarán las siguientes reglas:

a) La valoración se realizará conforme a las reglas del Impuesto sobre el Patrimonio.

b) Cuando se trate de adquisiciones "mortis causa", se excluirá el valor de los bienes y derechos por cuya adquisición se haya satisfecho el impuesto como consecuencia de una donación anterior realizada por el causante. La misma regla se aplicará en el caso de acumulación de donaciones.

c) En el patrimonio preexistente se incluirá el valor de los bienes y derechos que el cónyuge que hereda perciba como consecuencia de la disolución de la sociedad conyugal.
```

### Grupos del art. 20.2.a) ISD — `sources/isd_29_1987/2026/BOE-A-1987-28141.md:332-340`

```text
a) La que corresponda de las incluidas en los grupos siguientes:

Grupo I: adquisiciones por descendientes y adoptados menores de veintiún años, 15.956,87 euros, más 3.990,72 euros por cada año menos de veintiuno que tenga el causahabiente, sin que la reducción pueda exceder de 47.858,59 euros.

Grupo II: adquisiciones por descendientes y adoptados de veintiuno o más años, cónyuges, ascendientes y adoptantes, 15.956,87 euros.

Grupo III: adquisiciones por colaterales de segundo y tercer grado, ascendientes y descendientes por afinidad, 7.993,46 euros.

Grupo IV: en las adquisiciones por colaterales de cuarto grado, grados más distantes y extraños, no habrá lugar a reducción.
```

### Artículo 22.4 ISD — `sources/isd_29_1987/2026/BOE-A-1987-28141.md:515-515`

```text
4\. En el caso de obligación real de contribuir, el coeficiente multiplicador será el establecido en el apartado 2 anterior. El mismo coeficiente multiplicador será aplicable en el supuesto de obligación personal de contribuir, en los casos de donación de bienes inmuebles situados en el extranjero o cuando el sujeto pasivo o el causante fuesen no residentes en territorio español.
```

Del art. 22 quedan fuera de la interfaz congelada tres párrafos: los dos de cierre del apartado 2
(seguros sobre la vida y causahabientes desconocidos, `:503` y `:505`, transcritos arriba dentro del
bloque `:488-513`) y el apartado 4, que se acaba de copiar. El apartado 4 no tiene entrada propia en
`IsdMultiplierCoefficient` —el llamador lo satisface entregando `regional_coefficients_approved` en
falso— y los otros dos son hechos del llamador (seguro sobre la vida, causahabientes desconocidos):
los tres constan en §10 y el apartado 4, además, en las dudas del cierre JSON.

## 2. La tabla del art. 21.2 — transcripción literal y coherencia de la columna «Cuota íntegra»

La transcripción se prueba tramo a tramo contra la tabla del BOE: dieciséis filas, la primera con
límite `$0.00` y la última con amplitud `Absent` («en adelante»), que es el contrato de
`Fiscal_math.ScaleBracket` (`src/core/fiscal_math.catala_en.md` §2).

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Table_Transcription:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Table_Transcription:
  # taxable_base: $0.00 — la tabla se publica igual con cualquier base.
  # Las tres condiciones del art. 21.2 están activas: escala autonómica no aprobada y normativa
  # autonómica inaplicable, así que rige la escala estatal y solo se comprueba su transcripción.
  definition result.taxable_base equals $0.00
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.state_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $7,993.46 -- applicable_rate: 7.6500% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $7,993.46 -- bracket_width: Present content $7,987.45 -- applicable_rate: 8.500% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $15,980.91 -- bracket_width: Present content $7,987.45 -- applicable_rate: 9.3500% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $23,968.36 -- bracket_width: Present content $7,987.45 -- applicable_rate: 10.200% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $31,955.81 -- bracket_width: Present content $7,987.45 -- applicable_rate: 11.0500% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $39,943.26 -- bracket_width: Present content $7,987.45 -- applicable_rate: 11.900% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $47,930.72 -- bracket_width: Present content $7,987.45 -- applicable_rate: 12.7500% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $55,918.17 -- bracket_width: Present content $7,987.45 -- applicable_rate: 13.600% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $63,905.62 -- bracket_width: Present content $7,987.45 -- applicable_rate: 14.4500% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $71,893.07 -- bracket_width: Present content $7,987.45 -- applicable_rate: 15.300% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $79,880.52 -- bracket_width: Present content $39,877.15 -- applicable_rate: 16.1500% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $119,757.67 -- bracket_width: Present content $39,877.16 -- applicable_rate: 18.700% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $159,634.83 -- bracket_width: Present content $79,754.30 -- applicable_rate: 21.2500% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $239,389.13 -- bracket_width: Present content $159,388.41 -- applicable_rate: 25.500% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $398,777.54 -- bracket_width: Present content $398,777.54 -- applicable_rate: 29.7500% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $797,555.08 -- bracket_width: Absent -- applicable_rate: 34.00% }
  ]
```
La columna «Cuota íntegra – Euros» no se guarda en el tramo (`bracket_floor`, `bracket_width` y
`applicable_rate` son las otras tres columnas) y se cierra con la aritmética de este mismo apartado: cada aportación
es la amplitud por el tipo, redondeada al céntimo, y la suma acumulada coincide al céntimo con la
columna del BOE en las dieciséis filas.

| Tramo | Límite inferior | Amplitud | Tipo | Aportación del tramo | Cuota acumulada | Cuota íntegra del BOE |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0,00 | 7.993,46 | 7,65 % | 7.993,46 × 7,65 % = 611,50 | 611,50 | 0,00 |
| 2 | 7.993,46 | 7.987,45 | 8,50 % | 7.987,45 × 8,50 % = 678,93 | 1.290,43 | 611,50 |
| 3 | 15.980,91 | 7.987,45 | 9,35 % | 7.987,45 × 9,35 % = 746,83 | 2.037,26 | 1.290,43 |
| 4 | 23.968,36 | 7.987,45 | 10,20 % | 7.987,45 × 10,20 % = 814,72 | 2.851,98 | 2.037,26 |
| 5 | 31.955,81 | 7.987,45 | 11,05 % | 7.987,45 × 11,05 % = 882,61 | 3.734,59 | 2.851,98 |
| 6 | 39.943,26 | 7.987,45 | 11,90 % | 7.987,45 × 11,90 % = 950,51 | 4.685,10 | 3.734,59 |
| 7 | 47.930,72 | 7.987,45 | 12,75 % | 7.987,45 × 12,75 % = 1.018,40 | 5.703,50 | 4.685,10 |
| 8 | 55.918,17 | 7.987,45 | 13,60 % | 7.987,45 × 13,60 % = 1.086,29 | 6.789,79 | 5.703,50 |
| 9 | 63.905,62 | 7.987,45 | 14,45 % | 7.987,45 × 14,45 % = 1.154,19 | 7.943,98 | 6.789,79 |
| 10 | 71.893,07 | 7.987,45 | 15,30 % | 7.987,45 × 15,30 % = 1.222,08 | 9.166,06 | 7.943,98 |
| 11 | 79.880,52 | 39.877,15 | 16,15 % | 39.877,15 × 16,15 % = 6.440,16 | 15.606,22 | 9.166,06 |
| 12 | 119.757,67 | 39.877,16 | 18,70 % | 39.877,16 × 18,70 % = 7.457,03 | 23.063,25 | 15.606,22 |
| 13 | 159.634,83 | 79.754,30 | 21,25 % | 79.754,30 × 21,25 % = 16.947,79 | 40.011,04 | 23.063,25 |
| 14 | 239.389,13 | 159.388,41 | 25,50 % | 159.388,41 × 25,50 % = 40.644,04 | 80.655,08 | 40.011,04 |
| 15 | 398.777,54 | 398.777,54 | 29,75 % | 398.777,54 × 29,75 % = 118.636,32 | 199.291,40 | 80.655,08 |
| 16 | 797.555,08 | en adelante | 34,00 % | — (no hay amplitud) | 199.291,40 | 199.291,40 |

Dos observaciones que el Auditor debe conocer, ninguna de ellas una corrección de la tabla:

1. **Tramo 7**: `39.943,26 + 7.987,45 = 47.930,71`, un céntimo por debajo del límite publicado
   `47.930,72`. La tabla del BOE es así y se transcribe tal cual (`AGENTS.md` §1.1); el límite del
   tramo 7 es `$47,930.72` y su amplitud `$7,987.45`, de modo que el tramo 6 mide de facto un
   céntimo de más. `Fiscal_math.ProgressiveScale` no valida la coherencia de la lista y no hay que
   corregirla: los casos de frontera (§3) fijan los valores en `$47,930.71`, `$47,930.72` y
   `$47,930.73`, los tres con la cuota de la fila 7 (`$4,685.10`).
2. **Fila 1**: la celda «Cuota íntegra» está en blanco porque el tramo arranca en cero; equivale a
   `$0.00` y es lo que devuelve la escala con base `$0.00`.
## 3. `IsdStateTariff.gross_tax` — las fronteras de los dieciséis límites del art. 21.2

Cada límite `u` se prueba en `u - $0.01`, `u` y `u + $0.01`; el límite `$0` se prueba en `$0.00` y
`$0.01` (el punto inferior sería una base negativa, que la base liquidable del art. 20 no permite).
En los dieciséis límites las tres cuotas coinciden, porque el céntimo de exceso de cualquier tramo
aporta `0,01 × t < $0.005` y redondea a `$0.00`; la cuota de `u` es siempre la de la columna «Cuota
íntegra» de la fila que empieza en `u`.

En todos los casos de este apartado rige la escala estatal: `regional_scale_approved` y
`regional_regulation_applicable` a `false` (art. 21.2) y las tres circunstancias del art. 21.3 a
`false`, de modo que el único dato que se mueve es la base.

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Base_Zero:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Base_Zero:
  # taxable_base: $0.00 — art. 21.2, fila 1. Ningún tramo aporta: todas las aportaciones son
  # $0.00 × tipo y la cuota es $0.00, como la celda en blanco de la columna «Cuota íntegra».
  definition result.taxable_base equals $0.00
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Base_Zero_Plus_One_Cent:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Base_Zero_Plus_One_Cent:
  # taxable_base: $0.01 — frontera superior de $0: el tramo 1 aporta 0,01 × 7,65 % = 0,000765,
  # que redondea a $0.00; la cuota sigue en $0.00.
  definition result.taxable_base equals $0.01
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_799346_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_799346_Below:
  # taxable_base: $7,993.45 = u - $0.01 del límite u = $7,993.46, frontera inferior:
  # el tramo 1 (límite 0,00, tipo 7,65 %) aporta
  # (7.993,46 - 0,01) × 7,65 % = 611,50 y el resto
  # $0.00; la cuota es la misma que en u (611,50).
  definition result.taxable_base equals $7,993.45
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $611.50
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_799346_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_799346_At:
  # taxable_base: $7,993.46 = u, límite del tramo 2 del art. 21.2 y extremo de la amplitud del
  # tramo 1. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 611,50.
  definition result.taxable_base equals $7,993.46
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $611.50
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_799346_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_799346_Above:
  # taxable_base: $7,993.47 = u + $0.01 del límite u = $7,993.46, frontera superior: el
  # tramo 2 (tipo 8,50 %) aporta 0,01 × 8,50 % = 0,00 → $0.00 y
  # la cuota no se mueve: 611,50.
  definition result.taxable_base equals $7,993.47
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $611.50
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_1598091_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_1598091_Below:
  # taxable_base: $15,980.90 = u - $0.01 del límite u = $15,980.91, frontera inferior:
  # el tramo 2 (límite 7.993,46, tipo 8,50 %) aporta
  # (7.987,45 - 0,01) × 8,50 % = 678,93 y el resto
  # $0.00; la cuota es la misma que en u (1.290,43).
  definition result.taxable_base equals $15,980.90
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $1,290.43
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_1598091_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_1598091_At:
  # taxable_base: $15,980.91 = u, límite del tramo 3 del art. 21.2 y extremo de la amplitud del
  # tramo 2. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 1.290,43.
  definition result.taxable_base equals $15,980.91
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $1,290.43
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_1598091_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_1598091_Above:
  # taxable_base: $15,980.92 = u + $0.01 del límite u = $15,980.91, frontera superior: el
  # tramo 3 (tipo 9,35 %) aporta 0,01 × 9,35 % = 0,00 → $0.00 y
  # la cuota no se mueve: 1.290,43.
  definition result.taxable_base equals $15,980.92
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $1,290.43
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_2396836_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_2396836_Below:
  # taxable_base: $23,968.35 = u - $0.01 del límite u = $23,968.36, frontera inferior:
  # el tramo 3 (límite 15.980,91, tipo 9,35 %) aporta
  # (7.987,45 - 0,01) × 9,35 % = 746,83 y el resto
  # $0.00; la cuota es la misma que en u (2.037,26).
  definition result.taxable_base equals $23,968.35
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $2,037.26
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_2396836_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_2396836_At:
  # taxable_base: $23,968.36 = u, límite del tramo 4 del art. 21.2 y extremo de la amplitud del
  # tramo 3. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 2.037,26.
  definition result.taxable_base equals $23,968.36
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $2,037.26
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_2396836_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_2396836_Above:
  # taxable_base: $23,968.37 = u + $0.01 del límite u = $23,968.36, frontera superior: el
  # tramo 4 (tipo 10,20 %) aporta 0,01 × 10,20 % = 0,00 → $0.00 y
  # la cuota no se mueve: 2.037,26.
  definition result.taxable_base equals $23,968.37
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $2,037.26
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_3195581_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_3195581_Below:
  # taxable_base: $31,955.80 = u - $0.01 del límite u = $31,955.81, frontera inferior:
  # el tramo 4 (límite 23.968,36, tipo 10,20 %) aporta
  # (7.987,45 - 0,01) × 10,20 % = 814,72 y el resto
  # $0.00; la cuota es la misma que en u (2.851,98).
  definition result.taxable_base equals $31,955.80
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $2,851.98
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_3195581_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_3195581_At:
  # taxable_base: $31,955.81 = u, límite del tramo 5 del art. 21.2 y extremo de la amplitud del
  # tramo 4. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 2.851,98.
  definition result.taxable_base equals $31,955.81
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $2,851.98
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_3195581_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_3195581_Above:
  # taxable_base: $31,955.82 = u + $0.01 del límite u = $31,955.81, frontera superior: el
  # tramo 5 (tipo 11,05 %) aporta 0,01 × 11,05 % = 0,00 → $0.00 y
  # la cuota no se mueve: 2.851,98.
  definition result.taxable_base equals $31,955.82
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $2,851.98
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_3994326_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_3994326_Below:
  # taxable_base: $39,943.25 = u - $0.01 del límite u = $39,943.26, frontera inferior:
  # el tramo 5 (límite 31.955,81, tipo 11,05 %) aporta
  # (7.987,45 - 0,01) × 11,05 % = 882,61 y el resto
  # $0.00; la cuota es la misma que en u (3.734,59).
  definition result.taxable_base equals $39,943.25
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $3,734.59
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_3994326_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_3994326_At:
  # taxable_base: $39,943.26 = u, límite del tramo 6 del art. 21.2 y extremo de la amplitud del
  # tramo 5. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 3.734,59.
  definition result.taxable_base equals $39,943.26
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $3,734.59
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_3994326_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_3994326_Above:
  # taxable_base: $39,943.27 = u + $0.01 del límite u = $39,943.26, frontera superior: el
  # tramo 6 (tipo 11,90 %) aporta 0,01 × 11,90 % = 0,00 → $0.00 y
  # la cuota no se mueve: 3.734,59.
  definition result.taxable_base equals $39,943.27
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $3,734.59
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_4793072_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_4793072_Below:
  # taxable_base: $47,930.71 = u - $0.01 del límite u = $47,930.72, frontera inferior:
  # el tramo 6 (límite 39.943,26, tipo 11,90 %) aporta
  # (7.987,45 - 0,01) × 11,90 % = 950,51 y el resto
  # $0.00; la cuota es la misma que en u (4.685,10).
  definition result.taxable_base equals $47,930.71
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $4,685.10
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_4793072_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_4793072_At:
  # taxable_base: $47,930.72 = u, límite del tramo 7 del art. 21.2 y extremo de la amplitud del
  # tramo 6. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 4.685,10.
  definition result.taxable_base equals $47,930.72
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $4,685.10
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_4793072_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_4793072_Above:
  # taxable_base: $47,930.73 = u + $0.01 del límite u = $47,930.72, frontera superior: el
  # tramo 7 (tipo 12,75 %) aporta 0,01 × 12,75 % = 0,00 → $0.00 y
  # la cuota no se mueve: 4.685,10.
  definition result.taxable_base equals $47,930.73
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $4,685.10
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_5591817_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_5591817_Below:
  # taxable_base: $55,918.16 = u - $0.01 del límite u = $55,918.17, frontera inferior:
  # el tramo 7 (límite 47.930,72, tipo 12,75 %) aporta
  # (7.987,45 - 0,01) × 12,75 % = 1.018,40 y el resto
  # $0.00; la cuota es la misma que en u (5.703,50).
  definition result.taxable_base equals $55,918.16
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $5,703.50
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_5591817_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_5591817_At:
  # taxable_base: $55,918.17 = u, límite del tramo 8 del art. 21.2 y extremo de la amplitud del
  # tramo 7. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 5.703,50.
  definition result.taxable_base equals $55,918.17
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $5,703.50
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_5591817_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_5591817_Above:
  # taxable_base: $55,918.18 = u + $0.01 del límite u = $55,918.17, frontera superior: el
  # tramo 8 (tipo 13,60 %) aporta 0,01 × 13,60 % = 0,00 → $0.00 y
  # la cuota no se mueve: 5.703,50.
  definition result.taxable_base equals $55,918.18
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $5,703.50
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_6390562_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_6390562_Below:
  # taxable_base: $63,905.61 = u - $0.01 del límite u = $63,905.62, frontera inferior:
  # el tramo 8 (límite 55.918,17, tipo 13,60 %) aporta
  # (7.987,45 - 0,01) × 13,60 % = 1.086,29 y el resto
  # $0.00; la cuota es la misma que en u (6.789,79).
  definition result.taxable_base equals $63,905.61
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $6,789.79
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_6390562_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_6390562_At:
  # taxable_base: $63,905.62 = u, límite del tramo 9 del art. 21.2 y extremo de la amplitud del
  # tramo 8. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 6.789,79.
  definition result.taxable_base equals $63,905.62
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $6,789.79
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_6390562_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_6390562_Above:
  # taxable_base: $63,905.63 = u + $0.01 del límite u = $63,905.62, frontera superior: el
  # tramo 9 (tipo 14,45 %) aporta 0,01 × 14,45 % = 0,00 → $0.00 y
  # la cuota no se mueve: 6.789,79.
  definition result.taxable_base equals $63,905.63
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $6,789.79
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_7189307_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_7189307_Below:
  # taxable_base: $71,893.06 = u - $0.01 del límite u = $71,893.07, frontera inferior:
  # el tramo 9 (límite 63.905,62, tipo 14,45 %) aporta
  # (7.987,45 - 0,01) × 14,45 % = 1.154,19 y el resto
  # $0.00; la cuota es la misma que en u (7.943,98).
  definition result.taxable_base equals $71,893.06
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $7,943.98
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_7189307_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_7189307_At:
  # taxable_base: $71,893.07 = u, límite del tramo 10 del art. 21.2 y extremo de la amplitud del
  # tramo 9. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 7.943,98.
  definition result.taxable_base equals $71,893.07
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $7,943.98
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_7189307_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_7189307_Above:
  # taxable_base: $71,893.08 = u + $0.01 del límite u = $71,893.07, frontera superior: el
  # tramo 10 (tipo 15,30 %) aporta 0,01 × 15,30 % = 0,00 → $0.00 y
  # la cuota no se mueve: 7.943,98.
  definition result.taxable_base equals $71,893.08
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $7,943.98
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_7988052_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_7988052_Below:
  # taxable_base: $79,880.51 = u - $0.01 del límite u = $79,880.52, frontera inferior:
  # el tramo 10 (límite 71.893,07, tipo 15,30 %) aporta
  # (7.987,45 - 0,01) × 15,30 % = 1.222,08 y el resto
  # $0.00; la cuota es la misma que en u (9.166,06).
  definition result.taxable_base equals $79,880.51
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $9,166.06
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_7988052_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_7988052_At:
  # taxable_base: $79,880.52 = u, límite del tramo 11 del art. 21.2 y extremo de la amplitud del
  # tramo 10. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 9.166,06.
  definition result.taxable_base equals $79,880.52
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $9,166.06
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_7988052_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_7988052_Above:
  # taxable_base: $79,880.53 = u + $0.01 del límite u = $79,880.52, frontera superior: el
  # tramo 11 (tipo 16,15 %) aporta 0,01 × 16,15 % = 0,00 → $0.00 y
  # la cuota no se mueve: 9.166,06.
  definition result.taxable_base equals $79,880.53
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $9,166.06
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_11975767_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_11975767_Below:
  # taxable_base: $119,757.66 = u - $0.01 del límite u = $119,757.67, frontera inferior:
  # el tramo 11 (límite 79.880,52, tipo 16,15 %) aporta
  # (39.877,15 - 0,01) × 16,15 % = 6.440,16 y el resto
  # $0.00; la cuota es la misma que en u (15.606,22).
  definition result.taxable_base equals $119,757.66
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $15,606.22
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_11975767_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_11975767_At:
  # taxable_base: $119,757.67 = u, límite del tramo 12 del art. 21.2 y extremo de la amplitud del
  # tramo 11. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 15.606,22.
  definition result.taxable_base equals $119,757.67
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $15,606.22
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_11975767_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_11975767_Above:
  # taxable_base: $119,757.68 = u + $0.01 del límite u = $119,757.67, frontera superior: el
  # tramo 12 (tipo 18,70 %) aporta 0,01 × 18,70 % = 0,00 → $0.00 y
  # la cuota no se mueve: 15.606,22.
  definition result.taxable_base equals $119,757.68
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $15,606.22
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_15963483_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_15963483_Below:
  # taxable_base: $159,634.82 = u - $0.01 del límite u = $159,634.83, frontera inferior:
  # el tramo 12 (límite 119.757,67, tipo 18,70 %) aporta
  # (39.877,16 - 0,01) × 18,70 % = 7.457,03 y el resto
  # $0.00; la cuota es la misma que en u (23.063,25).
  definition result.taxable_base equals $159,634.82
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $23,063.25
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_15963483_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_15963483_At:
  # taxable_base: $159,634.83 = u, límite del tramo 13 del art. 21.2 y extremo de la amplitud del
  # tramo 12. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 23.063,25.
  definition result.taxable_base equals $159,634.83
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $23,063.25
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_15963483_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_15963483_Above:
  # taxable_base: $159,634.84 = u + $0.01 del límite u = $159,634.83, frontera superior: el
  # tramo 13 (tipo 21,25 %) aporta 0,01 × 21,25 % = 0,00 → $0.00 y
  # la cuota no se mueve: 23.063,25.
  definition result.taxable_base equals $159,634.84
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $23,063.25
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_23938913_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_23938913_Below:
  # taxable_base: $239,389.12 = u - $0.01 del límite u = $239,389.13, frontera inferior:
  # el tramo 13 (límite 159.634,83, tipo 21,25 %) aporta
  # (79.754,30 - 0,01) × 21,25 % = 16.947,79 y el resto
  # $0.00; la cuota es la misma que en u (40.011,04).
  definition result.taxable_base equals $239,389.12
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $40,011.04
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_23938913_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_23938913_At:
  # taxable_base: $239,389.13 = u, límite del tramo 14 del art. 21.2 y extremo de la amplitud del
  # tramo 13. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 40.011,04.
  definition result.taxable_base equals $239,389.13
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $40,011.04
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_23938913_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_23938913_Above:
  # taxable_base: $239,389.14 = u + $0.01 del límite u = $239,389.13, frontera superior: el
  # tramo 14 (tipo 25,50 %) aporta 0,01 × 25,50 % = 0,00 → $0.00 y
  # la cuota no se mueve: 40.011,04.
  definition result.taxable_base equals $239,389.14
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $40,011.04
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_39877754_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_39877754_Below:
  # taxable_base: $398,777.53 = u - $0.01 del límite u = $398,777.54, frontera inferior:
  # el tramo 14 (límite 239.389,13, tipo 25,50 %) aporta
  # (159.388,41 - 0,01) × 25,50 % = 40.644,04 y el resto
  # $0.00; la cuota es la misma que en u (80.655,08).
  definition result.taxable_base equals $398,777.53
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $80,655.08
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_39877754_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_39877754_At:
  # taxable_base: $398,777.54 = u, límite del tramo 15 del art. 21.2 y extremo de la amplitud del
  # tramo 14. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 80.655,08.
  definition result.taxable_base equals $398,777.54
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $80,655.08
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_39877754_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_39877754_Above:
  # taxable_base: $398,777.55 = u + $0.01 del límite u = $398,777.54, frontera superior: el
  # tramo 15 (tipo 29,75 %) aporta 0,01 × 29,75 % = 0,00 → $0.00 y
  # la cuota no se mueve: 80.655,08.
  definition result.taxable_base equals $398,777.55
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $80,655.08
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_79755508_Below:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_79755508_Below:
  # taxable_base: $797,555.07 = u - $0.01 del límite u = $797,555.08, frontera inferior:
  # el tramo 15 (límite 398.777,54, tipo 29,75 %) aporta
  # (398.777,54 - 0,01) × 29,75 % = 118.636,32 y el resto
  # $0.00; la cuota es la misma que en u (199.291,40).
  definition result.taxable_base equals $797,555.07
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $199,291.40
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_79755508_At:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_79755508_At:
  # taxable_base: $797,555.08 = u, límite del tramo 16 del art. 21.2 y extremo de la amplitud del
  # tramo 15. El límite pertenece al tramo inferior (ADR 003 §1.2): la cuota es la «Cuota
  # íntegra» del BOE en esa fila, 199.291,40.
  definition result.taxable_base equals $797,555.08
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $199,291.40
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Boundary_79755508_Above:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Boundary_79755508_Above:
  # taxable_base: $797,555.09 = u + $0.01 del límite u = $797,555.08, frontera superior: el
  # tramo 16 (tipo 34,00 %) aporta 0,01 × 34,00 % = 0,00 → $0.00 y
  # la cuota no se mueve: 199.291,40.
  definition result.taxable_base equals $797,555.09
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $199,291.40
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Base_Ten_Thousand:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Base_Ten_Thousand:
  # taxable_base: $10,000.00, dentro del tramo 2 (de 7.993,46 a 15.980,91).
  # Tramo 1: 7.993,46 × 7,65 % = 611,4997 → $611.50.
  # Tramo 2: (10.000,00 - 7.993,46) = 2.006,54 × 8,50 % = 170,5559 → $170.56.
  # Cuota: 611,50 + 170,56 = $782.06.
  definition result.taxable_base equals $10,000.00
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $782.06
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Base_Hundred_Thousand:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Base_Hundred_Thousand:
  # taxable_base: $100,000.00, dentro del tramo 11 (de 79.880,52 a 119.757,67).
  # Cuota acumulada hasta 79.880,52 (columna del BOE, fila 11): $9,166.06.
  # Tramo 11: (100.000,00 - 79.880,52) = 20.119,48 × 16,15 % = 3.249,29602 → $3,249.30.
  # Cuota: 9.166,06 + 3.249,30 = $12,415.36.
  definition result.taxable_base equals $100,000.00
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $12,415.36
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Base_One_Million:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Base_One_Million:
  # taxable_base: $1,000,000.00, dentro del tramo 16 («en adelante», tipo 34,00 %).
  # Cuota acumulada hasta 797.555,08: $199,291.40.
  # Tramo 16: (1.000.000,00 - 797.555,08) = 202.444,92 × 34,00 % = 68.831,2728 → $68,831.27.
  # Cuota: 199.291,40 + 68.831,27 = $268,122.67.
  definition result.taxable_base equals $1,000,000.00
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $268,122.67
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Base_Negative_Money:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Base_Negative_Money:
  # taxable_base: -$100.00, evidencia de la clase de borde negative_money: la base liquidable no
  # puede ser negativa (art. 20 ISD) y la escala no inventa un resultado para ella; cada tramo se
  # recorta a $0 y la cuota es $0.00.
  definition result.taxable_base equals -$100.00
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $0.00
```
### La cadena de excepciones de los arts. 21.2 y 21.3

El art. 21.1 remite a la escala autonómica; el art. 21.2 abre la escala estatal con **tres**
condiciones alternativas: que la Comunidad «no hubiese aprobado la escala», que «no hubiese asumido
competencias normativas en materia de Impuesto sobre Sucesiones y Donaciones» **o** que «no resultase
aplicable a los sujetos pasivos la normativa propia de la Comunidad». La segunda se declara con el
booleano de la tercera —`regional_regulation_applicable` en falso—, porque una Comunidad sin
competencias normativas sobre el ISD no tiene normativa propia que resulte aplicable: son el mismo
hecho jurídico visto desde su causa y desde su efecto, y la interfaz congelada no añade una cuarta
entrada para él (ADR 031 §4.2).

El art. 21.3 añade **tres supuestos propios**, que no condiciones de las anteriores, y hace prevalecer
la tarifa estatal en ellos incluso con una escala autonómica aprobada y aplicable: obligación real de
contribuir, donación de bienes inmuebles situados en el extranjero y sujeto pasivo o causante no
residentes en territorio español.

Los casos prueban cada condición y cada supuesto de entrada por separado, nunca anidados en una
negación: cada uno debe bastar por sí solo para que rija la tarifa estatal, y el caso con la escala
autonómica aprobada y su normativa aplicable —sin ningún supuesto del art. 21.3— comprueba el otro
lado, la tarifa estatal que no rige.

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Regional_Scale_Not_Approved:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Regional_Scale_Not_Approved:
  # art. 21.2, primera condición: «Si la Comunidad Autónoma no hubiese aprobado la escala».
  # regional_scale_approved = false basta, aunque la normativa autonómica sea aplicable.
  # Base 100.000,00: cuota del tramo 11 (79.880,52 → 9.166,06) más (100.000,00 - 79.880,52) =
  # 20.119,48 × 16,15 % = 3.249,2962 → 3.249,30; total 9.166,06 + 3.249,30 = $12,415.36.
  definition result.taxable_base equals $100,000.00
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $12,415.36
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Regional_Regulation_Not_Applicable:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Regional_Regulation_Not_Applicable:
  # art. 21.2, condiciones segunda y tercera: «o si aquélla no hubiese asumido competencias
  # normativas en materia de Impuesto sobre Sucesiones y Donaciones o no resultase aplicable a los
  # sujetos pasivos la normativa propia de la Comunidad». Las dos se declaran con el mismo booleano
  # (ADR 031 §4.2): la escala está aprobada pero la normativa autonómica no se aplica al sujeto
  # pasivo, que es el efecto del supuesto en que la Comunidad no asumió competencias. Basta este
  # booleano en falso para que rija la tabla estatal, con la misma cuota que en el caso anterior.
  definition result.taxable_base equals $100,000.00
  definition result.regional_scale_approved equals true
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $12,415.36
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Regional_Scale_Applies:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Regional_Scale_Applies:
  # El otro lado de la cadena: escala autonómica aprobada y su normativa aplicable al sujeto pasivo,
  # sin ninguno de los tres supuestos del art. 21.3. Ninguna de las tres condiciones del art. 21.2
  # se cumple, así que la tarifa estatal no rige: la cuota íntegra es la de la escala autonómica del
  # art. 21.1, que publica el módulo de la Comunidad, y este scope vale $0.00. Ese cero es una cuota
  # estatal nula, no un centinela de «no aplicable»: no hay magnitud ausente (ADR 031 §4.3,
  # decisión 1). El llamador no toma de aquí la cuota íntegra del art. 22.
  definition result.taxable_base equals $100,000.00
  definition result.regional_scale_approved equals true
  definition result.regional_regulation_applicable equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Real_Obligation_Prevails:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Real_Obligation_Prevails:
  # art. 21.3, primer supuesto: «En el caso de obligación real de contribuir, la tarifa aplicable
  # será la establecida en el apartado anterior». Con escala autonómica aprobada y aplicable, la
  # tarifa estatal gana: la cuota es la del límite 398.777,54, $80,655.08 (columna del BOE).
  definition result.taxable_base equals $398,777.54
  definition result.regional_scale_approved equals true
  definition result.regional_regulation_applicable equals true
  definition result.real_obligation_to_contribute equals true
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $80,655.08
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Foreign_Real_Estate_Prevails:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Foreign_Real_Estate_Prevails:
  # art. 21.3, segundo supuesto: «en los casos de donación de bienes inmuebles situados en el
  # extranjero». Misma tarifa estatal: cuota del límite 797.555,08, $199,291.40.
  definition result.taxable_base equals $797,555.08
  definition result.regional_scale_approved equals true
  definition result.regional_regulation_applicable equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals true
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $199,291.40
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Non_Resident_Prevails:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Non_Resident_Prevails:
  # art. 21.3, tercer supuesto: «cuando el sujeto pasivo o el causante fuesen no residentes en
  # territorio español». Misma tarifa estatal: cuota del límite 7.993,46, $611.50.
  definition result.taxable_base equals $7,993.46
  definition result.regional_scale_approved equals true
  definition result.regional_regulation_applicable equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals true
  assertion result.gross_tax = $611.50
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Art_21_2_And_21_3_Both_Active:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Isd_State_Tariff_Art_21_2_And_21_3_Both_Active:
  # Las tres condiciones del art. 21.2 y los tres supuestos del art. 21.3 activos a la vez: la
  # tarifa estatal rige por las dos vías y el resultado es el mismo, la cuota del límite 398.777,54,
  # $80,655.08 (columna del BOE). El caso comprueba la cadena de excepciones: los supuestos del
  # art. 21.3 ganan a la regla general sin entrar en conflicto con las condiciones del art. 21.2, que
  # abren la misma tarifa (AGENTS.md §1.2: excepciones encadenadas, nunca hermanas).
  definition result.taxable_base equals $398,777.54
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals true
  definition result.real_estate_located_abroad equals true
  definition result.taxpayer_or_donor_not_resident equals true
  assertion result.gross_tax = $80,655.08
```
## 4. La tabla del art. 22.2 — coeficiente multiplicador por tramo de patrimonio y grupo

El art. 22.2 se aplica cuando la Comunidad Autónoma no ha aprobado el coeficiente o la cuantía de
los tramos, o cuando su normativa no resulta aplicable al sujeto pasivo. Los catorce casos de este
apartado recorren las doce celdas de la tabla (cuatro tramos × tres columnas de grupo) con
`gross_tax = $1,000.00` para que el coeficiente se lea directo en la cuota: los grupos I y II se
prueban por separado en los tramos 1, 2 y 4, porque el BOE los agrupa en la misma columna y el
módulo no debe distinguirlos; en el tramo 3 la columna de los grupos I y II se prueba con el grupo
I y el grupo IV con la reducción del exceso de §6.

En todos ellos `regional_coefficients_approved = false` (y la normativa autonómica aplicable, para
probar que la primera condición basta por sí sola).

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier1_GroupI:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier1_GroupI:
  # patrimonio preexistente: $200,000.00, tramo 1 del art. 22.2 (hasta 402.678,11);
  # grupo I: coeficiente 1.0.
  # Cuota: 1.000,00 × 1.0 = 1.000,00.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $200,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier1_GroupII:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier1_GroupII:
  # patrimonio preexistente: $200,000.00, tramo 1 del art. 22.2 (hasta 402.678,11);
  # grupo II: coeficiente 1.0.
  # Cuota: 1.000,00 × 1.0 = 1.000,00.
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $200,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier1_GroupIII:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier1_GroupIII:
  # patrimonio preexistente: $200,000.00, tramo 1 del art. 22.2 (hasta 402.678,11);
  # grupo III: coeficiente 1.5882.
  # Cuota: 1.000,00 × 1.5882 = 1.588,20.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $200,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $1,588.20
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,588.20
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier1_GroupIV:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier1_GroupIV:
  # patrimonio preexistente: $200,000.00, tramo 1 del art. 22.2 (hasta 402.678,11);
  # grupo IV: coeficiente 2.0.
  # Cuota: 1.000,00 × 2.0 = 2.000,00.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $200,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $2,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,000.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier2_GroupI:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier2_GroupI:
  # patrimonio preexistente: $500,000.00, tramo 2 del art. 22.2 (hasta 2.007.380,43);
  # grupo I: coeficiente 1.05.
  # Cuota: 1.000,00 × 1.05 = 1.050,00.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $500,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,050.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier2_GroupII:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier2_GroupII:
  # patrimonio preexistente: $500,000.00, tramo 2 del art. 22.2 (hasta 2.007.380,43);
  # grupo II: coeficiente 1.05.
  # Cuota: 1.000,00 × 1.05 = 1.050,00.
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $500,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,050.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier2_GroupIII:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier2_GroupIII:
  # patrimonio preexistente: $500,000.00, tramo 2 del art. 22.2 (hasta 2.007.380,43);
  # grupo III: coeficiente 1.6676.
  # Cuota: 1.000,00 × 1.6676 = 1.667,60.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $500,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $1,667.60
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,667.60
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier2_GroupIV:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier2_GroupIV:
  # patrimonio preexistente: $500,000.00, tramo 2 del art. 22.2 (hasta 2.007.380,43);
  # grupo IV: coeficiente 2.1.
  # Cuota: 1.000,00 × 2.1 = 2.100,00.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $500,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $2,100.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,100.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier3_GroupI:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier3_GroupI:
  # patrimonio preexistente: $3,000,000.00, tramo 3 del art. 22.2 (hasta 4.020.770,98);
  # grupo I: coeficiente 1.1.
  # Cuota: 1.000,00 × 1.1 = 1.100,00.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $3,000,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,100.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier3_GroupIII:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier3_GroupIII:
  # patrimonio preexistente: $3,000,000.00, tramo 3 del art. 22.2 (hasta 4.020.770,98);
  # grupo III: coeficiente 1.7471.
  # Cuota: 1.000,00 × 1.7471 = 1.747,10.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $3,000,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $1,747.10
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,747.10
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier4_GroupI:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier4_GroupI:
  # patrimonio preexistente: $10,000,000.00, tramo 4 del art. 22.2 (hasta sin techo («Más de 4.020.770,98»));
  # grupo I: coeficiente 1.2.
  # Cuota: 1.000,00 × 1.2 = 1.200,00.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $10,000,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $1,200.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,200.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier4_GroupII:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier4_GroupII:
  # patrimonio preexistente: $10,000,000.00, tramo 4 del art. 22.2 (hasta sin techo («Más de 4.020.770,98»));
  # grupo II: coeficiente 1.2.
  # Cuota: 1.000,00 × 1.2 = 1.200,00.
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $10,000,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $1,200.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,200.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier4_GroupIII:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier4_GroupIII:
  # patrimonio preexistente: $10,000,000.00, tramo 4 del art. 22.2 (hasta sin techo («Más de 4.020.770,98»));
  # grupo III: coeficiente 1.9059.
  # Cuota: 1.000,00 × 1.9059 = 1.905,90.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $10,000,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_with_multiplier = $1,905.90
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,905.90
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Tier4_GroupIV:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Tier4_GroupIV:
  # patrimonio preexistente: $10,000,000.00, tramo 4 del art. 22.2 (hasta sin techo («Más de 4.020.770,98»));
  # grupo IV: coeficiente 2.4.
  # Cuota: 1.000,00 × 2.4 = 2.400,00.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $10,000,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.4
  assertion result.tax_with_multiplier = $2,400.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,400.00
```
## 5. Fronteras del patrimonio preexistente — `$402.678,11`, `$2.007.380,43` y `$4.020.770,98`

El art. 22.2 redacta los tramos con «De 0 a …» y «De más de …», de modo que el importe exacto del
límite sigue en el tramo inferior (ADR 003 §1.2). En `u` el coeficiente es el del tramo que termina
en `u`; en `u + $0.01` ya es el del tramo siguiente, y por eso estas fronteras sí discriminan (a
diferencia de las del art. 21.2). En `u + $0.01` se dispara además la reducción del exceso: la
cuota tributaria queda en `cuota del coeficiente inferior + $0.01`, que es exactamente el techo que
el párrafo final del art. 22.2 impone.

Los nueve casos usan el grupo I y `gross_tax = $1,000.00` para que la aritmética sea legible: con
ese patrimonio, el coeficiente de la tabla y la diferencia entre cuotas son visibles al céntimo.

```catala
#[test]
declaration scope Test_Isd_Multiplier_Boundary_40267811_Below:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Boundary_40267811_Below:
  # patrimonio preexistente: $402,678.10 = u - $0.01 del límite u = $402,678.11; tramo 1 y coeficiente
  # 1.0 (grupo I).
  # El tramo 1 no tiene coeficiente inferior: la reducción es $0.00 (art. 22.2, párrafo final).
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,678.10
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Boundary_40267811_At:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Boundary_40267811_At:
  # patrimonio preexistente: $402,678.11, importe exacto del límite (u = $402,678.11); tramo 1 y
  # coeficiente 1.0 (grupo I).
  # El tramo 1 no tiene coeficiente inferior: la reducción es $0.00 (art. 22.2, párrafo final).
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,678.11
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Boundary_40267811_Above:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Boundary_40267811_Above:
  # patrimonio preexistente: $402,678.12 = u + $0.01 del límite u = $402,678.11; tramo 2 y coeficiente
  # 1.05 (grupo I).
  # Diferencia de cuotas: 1.050,00 - 1.000,00 = 50,00.
  # Diferencia de patrimonios: 402.678,12 - 402.678,11 = 0,01.
  # La primera es mayor: exceso = 50,00 - 0,01 = 49,99; la cuota
  # tributaria se reduce en ese importe: 1.050,00 - 49,99 = 1.000,01.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,678.12
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $49.99
  assertion result.tax_liability = $1,000.01
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Boundary_200738043_Below:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Boundary_200738043_Below:
  # patrimonio preexistente: $2,007,380.42 = u - $0.01 del límite u = $2,007,380.43; tramo 2 y coeficiente
  # 1.05 (grupo I).
  # Diferencia de cuotas: 1.050,00 - 1.000,00 = 50,00.
  # Diferencia de patrimonios: 2.007.380,42 - 402.678,11 = 1.604.702,31.
  # La primera no es mayor que la segunda, así que no hay reducción (art. 22.2, párrafo final).
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.42
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,050.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Boundary_200738043_At:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Boundary_200738043_At:
  # patrimonio preexistente: $2,007,380.43, importe exacto del límite (u = $2,007,380.43); tramo 2 y
  # coeficiente 1.05 (grupo I).
  # Diferencia de cuotas: 1.050,00 - 1.000,00 = 50,00.
  # Diferencia de patrimonios: 2.007.380,43 - 402.678,11 = 1.604.702,32.
  # La primera no es mayor que la segunda, así que no hay reducción (art. 22.2, párrafo final).
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,050.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Boundary_200738043_Above:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Boundary_200738043_Above:
  # patrimonio preexistente: $2,007,380.44 = u + $0.01 del límite u = $2,007,380.43; tramo 3 y coeficiente
  # 1.1 (grupo I).
  # Diferencia de cuotas: 1.100,00 - 1.050,00 = 50,00.
  # Diferencia de patrimonios: 2.007.380,44 - 2.007.380,43 = 0,01.
  # La primera es mayor: exceso = 50,00 - 0,01 = 49,99; la cuota
  # tributaria se reduce en ese importe: 1.100,00 - 49,99 = 1.050,01.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.44
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $49.99
  assertion result.tax_liability = $1,050.01
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Boundary_402077098_Below:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Boundary_402077098_Below:
  # patrimonio preexistente: $4,020,770.97 = u - $0.01 del límite u = $4,020,770.98; tramo 3 y coeficiente
  # 1.1 (grupo I).
  # Diferencia de cuotas: 1.100,00 - 1.050,00 = 50,00.
  # Diferencia de patrimonios: 4.020.770,97 - 2.007.380,43 = 2.013.390,54.
  # La primera no es mayor que la segunda, así que no hay reducción (art. 22.2, párrafo final).
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.97
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,100.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Boundary_402077098_At:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Boundary_402077098_At:
  # patrimonio preexistente: $4,020,770.98, importe exacto del límite (u = $4,020,770.98); tramo 3 y
  # coeficiente 1.1 (grupo I).
  # Diferencia de cuotas: 1.100,00 - 1.050,00 = 50,00.
  # Diferencia de patrimonios: 4.020.770,98 - 2.007.380,43 = 2.013.390,55.
  # La primera no es mayor que la segunda, así que no hay reducción (art. 22.2, párrafo final).
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.98
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,100.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Boundary_402077098_Above:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Boundary_402077098_Above:
  # patrimonio preexistente: $4,020,770.99 = u + $0.01 del límite u = $4,020,770.98; tramo 4 y coeficiente
  # 1.2 (grupo I).
  # Diferencia de cuotas: 1.200,00 - 1.100,00 = 100,00.
  # Diferencia de patrimonios: 4.020.770,99 - 4.020.770,98 = 0,01.
  # La primera es mayor: exceso = 100,00 - 0,01 = 99,99; la cuota
  # tributaria se reduce en ese importe: 1.200,00 - 99,99 = 1.100,01.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $1,200.00
  assertion result.excess_reduction = $99.99
  assertion result.tax_liability = $1,100.01
```
## 6. La reducción del exceso del párrafo final del art. 22.2

La regla, con `C` el coeficiente que corresponde, `C'` el inmediato inferior de la misma columna,
`T` el importe máximo del tramo de patrimonio que motiva `C'` y `CI` la cuota íntegra:

- `cuota(C) = CI × C` y `cuota(C') = CI × C'`, cada producto redondeado una sola vez;
- si `cuota(C) − cuota(C') > patrimonio − T`, la cuota se reduce en `(cuota(C) − cuota(C')) −
  (patrimonio − T)`;
- en el primer tramo no hay coeficiente inferior y la reducción es `$0.00`.

Los casos están elegidos para cubrir las tres columnas de grupo, los cuatro tramos y los dos lados
del «mayor que» al céntimo. Todos llevan `regional_coefficients_approved = false`: la regla del
párrafo final vive dentro del apartado 2 y solo opera con la tabla estatal viva (ADR 031 §4.5, punto
4); con coeficientes autonómicos la reducción es `$0.00`, y ese otro lado se prueba en §7.

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_First_Tier_No_Lower_Coefficient:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_First_Tier_No_Lower_Coefficient:
  # Patrimonio en el límite del tramo 1: coeficiente 1,0000, sin coeficiente inmediato inferior.
  # La reducción es $0.00 y la cuota tributaria es la cuota íntegra: $10,000.00 × 1,0000 = $10,000.00.
  # Con el grupo IV el coeficiente del mismo tramo es 2,0000 y tampoco hay inferior: $20,000.00.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,678.11
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $10,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $10,000.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_Tier2_Not_Reached_By_Wealth_Difference:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_Tier2_Not_Reached_By_Wealth_Difference:
  # Patrimonio 500.000,00 (tramo 2), coeficiente 1,0500, anterior 1,0000, techo del anterior
  # 402.678,11. Cuotas: 800.000,00 × 1,05 = $840,000.00 y 800.000,00 × 1,00 = $800,000.00;
  # diferencia 40.000,00. Diferencia de patrimonios: 500.000,00 - 402.678,11 = 97.321,89.
  # 40.000,00 < 97.321,89: no hay reducción y la cuota tributaria es $840,000.00.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $500,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $800,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $840,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $840,000.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_Tier2_GroupIII_Reduced:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_Tier2_GroupIII_Reduced:
  # Un céntimo por encima del techo del tramo 1, grupo III: coeficiente 1,6676 frente a 1,5882.
  # Cuotas: 1.000,00 × 1,6676 = $1,667.60 y 1.000,00 × 1,5882 = $1,588.20; diferencia 79,40.
  # Diferencia de patrimonios: 402.678,12 - 402.678,11 = 0,01. El exceso es 79,40 - 0,01 = 79,39 y
  # la cuota tributaria queda en 1.667,60 - 79,39 = $1,588.21, es decir 1.588,20 + 0,01.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.12
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $1,667.60
  assertion result.excess_reduction = $79.39
  assertion result.tax_liability = $1,588.21
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_Tier2_GroupIV_Not_Reduced:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_Tier2_GroupIV_Not_Reduced:
  # Grupo IV, tramo 2: coeficiente 2,1000 frente a 2,0000. Cuotas: $2,100.00 y $2,000.00;
  # diferencia 100,00. Diferencia de patrimonios: 403.000,00 - 402.678,11 = 321,89.
  # 100,00 < 321,89: sin reducción; la cuota tributaria es $2,100.00.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $403,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $2,100.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,100.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_Tier2_GroupIII_Not_Reduced:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_Tier2_GroupIII_Not_Reduced:
  # Grupo III, tramo 2, patrimonio muy por encima del techo: cuotas 10.000,00 × 1,6676 = $16,676.00
  # y 10.000,00 × 1,5882 = $15,882.00; diferencia 794,00 frente a una diferencia de patrimonios de
  # 1.000.000,00 - 402.678,11 = 597.321,89. Sin reducción.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $1,000,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $16,676.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $16,676.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_Tier3_GroupIV_Not_Reduced:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_Tier3_GroupIV_Not_Reduced:
  # Grupo IV, tramo 3: coeficiente 2,2000 frente a 2,1000. Cuotas: $110,000.00 y $105,000.00;
  # diferencia 5.000,00. Diferencia de patrimonios: 3.000.000,00 - 2.007.380,43 = 992.619,57.
  # Sin reducción; la cuota tributaria es $110,000.00.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $3,000,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $50,000.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $110,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $110,000.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_Tier3_Boundary_At:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_Tier3_Boundary_At:
  # Patrimonio en el límite 2.007.380,43: sigue en el tramo 2 (1,0500). Cuota con coeficiente
  # $105,000.00 frente a $100,000.00 con el 1,0000; diferencia 5.000,00 y diferencia de patrimonios
  # 2.007.380,43 - 402.678,11 = 1.604.702,32. Sin reducción.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $100,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $105,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $105,000.00
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_Tier3_Boundary_Above:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_Tier3_Boundary_Above:
  # Un céntimo por encima: coeficiente 1,1000 frente a 1,0500, techo del anterior 2.007.380,43.
  # Cuotas: $110,000.00 y $105,000.00; diferencia 5.000,00. Diferencia de patrimonios: 0,01.
  # Exceso 5.000,00 - 0,01 = 4.999,99 y cuota tributaria 110.000,00 - 4.999,99 = $105,000.01.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.44
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $100,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $110,000.00
  assertion result.excess_reduction = $4,999.99
  assertion result.tax_liability = $105,000.01
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_Last_Tier_Equal_To_Wealth_Difference:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_Last_Tier_Equal_To_Wealth_Difference:
  # Último tramo, un céntimo por encima del techo 4.020.770,98: coeficiente 1,2000 frente a 1,1000.
  # Cuotas: 0,10 × 1,2 = $0.12 y 0,10 × 1,1 = $0.11; diferencia 0,01. Diferencia de patrimonios:
  # 0,01. La regla exige que la diferencia de cuotas sea **mayor** que la de patrimonios: aquí es
  # igual, así que no hay reducción y la cuota tributaria es $0.12.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $0.10
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $0.12
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.12
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_Last_Tier_One_Cent_Over:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_Last_Tier_One_Cent_Over:
  # Misma frontera con cuota íntegra 0,20: cuotas $0.24 y $0.22, diferencia 0,02 frente a una
  # diferencia de patrimonios de 0,01. Exceso 0,01: la cuota tributaria es 0,24 - 0,01 = $0.23.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $0.20
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $0.24
  assertion result.excess_reduction = $0.01
  assertion result.tax_liability = $0.23
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_Last_Tier_GroupI_Reduced:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_Last_Tier_GroupI_Reduced:
  # Último tramo, grupo I, cuota íntegra 80.655,08 (la del límite 398.777,54 del art. 21.2, fila 15).
  # Cuotas: 80.655,08 × 1,2 = 96.786,096 → $96,786.10 y 80.655,08 × 1,1 = 88.720,588 → $88,720.59;
  # diferencia 8.065,51. Diferencia de patrimonios: 4.020.800,00 - 4.020.770,98 = 29,02.
  # Exceso 8.065,51 - 29,02 = 8.036,49; cuota tributaria 96.786,10 - 8.036,49 = $88,749.61.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,800.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $80,655.08
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $96,786.10
  assertion result.excess_reduction = $8,036.49
  assertion result.tax_liability = $88,749.61
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_Last_Tier_GroupIV_Reduced:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_Last_Tier_GroupIV_Reduced:
  # Último tramo, grupo IV: coeficiente 2,4000 frente a 2,2000. Cuotas $240.00 y $220.00;
  # diferencia 20,00 frente a una diferencia de patrimonios de 0,02. Exceso 19,98 y cuota
  # tributaria 240,00 - 19,98 = $220.02, que es 220,00 + 0,02: el techo del párrafo final.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,771.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 2.4
  assertion result.tax_with_multiplier = $240.00
  assertion result.excess_reduction = $19.98
  assertion result.tax_liability = $220.02
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_Last_Tier_GroupIII_Not_Reduced:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_Last_Tier_GroupIII_Not_Reduced:
  # Último tramo, grupo III: coeficiente 1,9059 frente a 1,7471. Cuotas $1,905.90 y $1,747.10;
  # diferencia 158,80 frente a 10.000.000,00 - 4.020.770,98 = 5.979.229,02. Sin reducción.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $10,000,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_with_multiplier = $1,905.90
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,905.90
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Excess_At_Last_Tier_Floor_Not_Reduced:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Excess_At_Last_Tier_Floor_Not_Reduced:
  # En el límite exacto 4.020.770,98 el coeficiente sigue siendo 1,1000 (tramo 3): la cuota es
  # 80.655,08 × 1,1 = $88,720.59 y la diferencia frente al 1,0000 ($80,655.08) es 8.065,51, menor que
  # 4.020.770,98 - 402.678,11 = 3.618.092,87. Sin reducción.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.98
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $80,655.08
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $88,720.59
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $88,720.59
```
## 7. Condiciones de entrada del coeficiente estatal

El art. 22.2 abre la tabla estatal con dos condiciones alternativas —y solo dos, a diferencia de las
tres del art. 21.2—: que la Comunidad «no hubiese aprobado el coeficiente o la cuantía de los tramos»
**o** que su normativa «no resultase aplicable a los sujetos pasivos». Cada una basta por sí sola.

```catala
#[test]
declaration scope Test_Isd_Multiplier_Regional_Coefficients_Not_Approved:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Regional_Coefficients_Not_Approved:
  # art. 22.2, primera condición: el coeficiente autonómico no está aprobado, aunque la normativa
  # autonómica sí sea aplicable. Rige la tabla estatal: coeficiente 1,6676, cuota $1,667.60.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $500,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $1,667.60
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,667.60
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Regional_Regulation_Not_Applicable:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Regional_Regulation_Not_Applicable:
  # art. 22.2, segunda condición: coeficiente autonómico aprobado pero normativa inaplicable al
  # sujeto pasivo. Rige la tabla estatal: coeficiente 1,6676, cuota $1,667.60.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $500,000.00
  definition result.regional_coefficients_approved equals true
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $1,667.60
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,667.60
```

### Coeficientes autonómicos vigentes: el otro lado de la tabla del art. 22.2

Con la Comunidad habiendo aprobado sus coeficientes y su normativa resultando aplicable no se cumple
ninguna de las dos condiciones del art. 22.2 y la tabla estatal no se aplica: el coeficiente
multiplicador que grava es el autonómico, que publica el módulo de la Comunidad (ADR 012 §9 y ADR 021
§8). El *scope* estatal sigue publicando las magnitudes de su propio régimen (ADR 031 §4.3, decisión
3), y la reducción del exceso —párrafo final del apartado 2, que vive dentro del apartado que no se
aplica— vale `$0.00` (ADR 031 §4.5, punto 4).

El caso está elegido para que la reducción discrimine: el patrimonio queda un céntimo por encima del
techo `$402,678.11`, de modo que con la tabla estatal viva el exceso del grupo III sería
`$1,667.60 − $1,588.20 − $0.01 = $79.39`. Si la reducción no se anula, el caso falla.

```catala
#[test]
declaration scope Test_Isd_Multiplier_Regional_Coefficients_Approved:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Regional_Coefficients_Approved:
  # Coeficientes autonómicos aprobados y normativa autonómica aplicable: no se cumple ninguna de las
  # dos condiciones del art. 22.2.
  # gross_tax: $1,000.00, la cuota íntegra que entrega el llamador —en este territorio la publica la
  # escala autonómica del art. 21.1, no la tarifa estatal, cuya salida vale $0.00 porque no rige—.
  # Magnitudes de la tabla estatal (ADR 031 §4.3, decisión 3): patrimonio 402.678,12 → tramo 2,
  # grupo III 1,6676; cuota 1.000,00 × 1,6676 = $1,667.60.
  # Reducción del exceso: $0.00, porque la regla del párrafo final del art. 22.2 solo opera con la
  # tabla estatal viva (ADR 031 §4.5, punto 4). Cuota tributaria: 1.667,60 − 0,00 = $1,667.60.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.12
  definition result.regional_coefficients_approved equals true
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $1,667.60
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,667.60
```
## 8. Clases de borde declaradas por el ticket

El ticket declara `edge_classes: ["negative_money", "empty_and_singleton_list"]` y ningún divisor
(`zero_divisor_fields: []`), porque ninguno de los dos *scope* divide. La evidencia de
`negative_money` son los dos casos de importe negativo de §3 (`taxable_base = -$100.00`) y de este
apartado (`preexisting_wealth = -$0.01`). La de `empty_and_singleton_list` son los dos extremos del
recorrido de la lista de tramos que alimenta la escala: una lista vacía y una lista de un solo
tramo, probadas sobre `Fiscal_math.ProgressiveScale`, que es el *scope* que el módulo declara como
`scale_scope` y cuyo contrato es «aplica la tabla que recibe, sin validarla»
(`src/core/fiscal_math.catala_en.md` §2 y §3).

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Empty_Scale_List_Edge_Class:
  output result scope Fiscal_math.ProgressiveScale

scope Test_Isd_State_Tariff_Empty_Scale_List_Edge_Class:
  # Lista vacía: ningún tramo aporta y la cuota es $0.00. Es el extremo inferior del recorrido que
  # la escala del art. 21.2 nunca usa (siempre tiene dieciséis tramos) y que el *scope* aritmético
  # tiene que resolver sin fallar.
  definition result.scale_brackets equals []
  definition result.base_amount equals $1,000.00
  assertion result.scale_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_State_Tariff_Singleton_Scale_List_Edge_Class:
  output result scope Fiscal_math.ProgressiveScale

scope Test_Isd_State_Tariff_Singleton_Scale_List_Edge_Class:
  # Lista de un solo tramo, sin amplitud: la escala degenera en un tipo único, que es el otro
  # extremo del recorrido. 1.000,00 × 7,65 % = 76,50 → $76.50.
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 7.65% }]
  definition result.base_amount equals $1,000.00
  assertion result.scale_gross_tax = $76.50
```

```catala
#[test]
declaration scope Test_Isd_Multiplier_Negative_Preexisting_Wealth:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Isd_Multiplier_Negative_Preexisting_Wealth:
  # preexisting_wealth: -$0.01, segunda evidencia de negative_money. El tramo «De 0 a 402.678,11»
  # es el único abierto por abajo (ADR 003 §1.2): coeficiente 1,0000 y cuota $1,000.00 con el
  # grupo I. Un patrimonio negativo es un dato imposible del art. 22.3 y el *scope* no inventa una
  # fila para él.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals -$0.01
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,000.00
```
## 9. Resumen de valores esperados para la auditoría *streaming*

| Caso | Entradas | Valor esperado | Deducción |
| :--- | :--- | :--- | :--- |
| `Test_Isd_State_Tariff_Base_Zero` / `_Zero_Plus_One_Cent` | base $0.00 y $0.01 | `gross_tax` $0.00 | ninguna aportación positiva |
| `Test_Isd_State_Tariff_Boundary_799346_*` | base $7,993.45 / $7,993.46 / $7,993.47 | `gross_tax` $611.50 en los tres | columna «Cuota íntegra», fila 2 |
| `Test_Isd_State_Tariff_Boundary_1598091_*` | base $15,980.90 / $15,980.91 / $15,980.92 | `gross_tax` $1,290.43 en los tres | columna «Cuota íntegra», fila 3 |
| `Test_Isd_State_Tariff_Boundary_2396836_*` | base $23,968.35 / $23,968.36 / $23,968.37 | `gross_tax` $2,037.26 en los tres | columna «Cuota íntegra», fila 4 |
| `Test_Isd_State_Tariff_Boundary_3195581_*` | base $31,955.80 / $31,955.81 / $31,955.82 | `gross_tax` $2,851.98 en los tres | columna «Cuota íntegra», fila 5 |
| `Test_Isd_State_Tariff_Boundary_3994326_*` | base $39,943.25 / $39,943.26 / $39,943.27 | `gross_tax` $3,734.59 en los tres | columna «Cuota íntegra», fila 6 |
| `Test_Isd_State_Tariff_Boundary_4793072_*` | base $47,930.71 / $47,930.72 / $47,930.73 | `gross_tax` $4,685.10 en los tres | columna «Cuota íntegra», fila 7 |
| `Test_Isd_State_Tariff_Boundary_5591817_*` | base $55,918.16 / $55,918.17 / $55,918.18 | `gross_tax` $5,703.50 en los tres | columna «Cuota íntegra», fila 8 |
| `Test_Isd_State_Tariff_Boundary_6390562_*` | base $63,905.61 / $63,905.62 / $63,905.63 | `gross_tax` $6,789.79 en los tres | columna «Cuota íntegra», fila 9 |
| `Test_Isd_State_Tariff_Boundary_7189307_*` | base $71,893.06 / $71,893.07 / $71,893.08 | `gross_tax` $7,943.98 en los tres | columna «Cuota íntegra», fila 10 |
| `Test_Isd_State_Tariff_Boundary_7988052_*` | base $79,880.51 / $79,880.52 / $79,880.53 | `gross_tax` $9,166.06 en los tres | columna «Cuota íntegra», fila 11 |
| `Test_Isd_State_Tariff_Boundary_11975767_*` | base $119,757.66 / $119,757.67 / $119,757.68 | `gross_tax` $15,606.22 en los tres | columna «Cuota íntegra», fila 12 |
| `Test_Isd_State_Tariff_Boundary_15963483_*` | base $159,634.82 / $159,634.83 / $159,634.84 | `gross_tax` $23,063.25 en los tres | columna «Cuota íntegra», fila 13 |
| `Test_Isd_State_Tariff_Boundary_23938913_*` | base $239,389.12 / $239,389.13 / $239,389.14 | `gross_tax` $40,011.04 en los tres | columna «Cuota íntegra», fila 14 |
| `Test_Isd_State_Tariff_Boundary_39877754_*` | base $398,777.53 / $398,777.54 / $398,777.55 | `gross_tax` $80,655.08 en los tres | columna «Cuota íntegra», fila 15 |
| `Test_Isd_State_Tariff_Boundary_79755508_*` | base $797,555.07 / $797,555.08 / $797,555.09 | `gross_tax` $199,291.40 en los tres | columna «Cuota íntegra», fila 16 |
| `Test_Isd_Multiplier_Boundary_40267811_Below` | patrimonio $402,678.10, grupo I, cuota íntegra $1,000.00 | coef 1.0, cuota $1,000.00, reducción $0.00, tributaria $1,000.00 | art. 22.2, fila del tramo y párrafo final |
| `Test_Isd_Multiplier_Boundary_40267811_At` | patrimonio $402,678.11, grupo I, cuota íntegra $1,000.00 | coef 1.0, cuota $1,000.00, reducción $0.00, tributaria $1,000.00 | art. 22.2, fila del tramo y párrafo final |
| `Test_Isd_Multiplier_Boundary_40267811_Above` | patrimonio $402,678.12, grupo I, cuota íntegra $1,000.00 | coef 1.05, cuota $1,050.00, reducción $49.99, tributaria $1,000.01 | art. 22.2, fila del tramo y párrafo final |
| `Test_Isd_Multiplier_Boundary_200738043_Below` | patrimonio $2,007,380.42, grupo I, cuota íntegra $1,000.00 | coef 1.05, cuota $1,050.00, reducción $0.00, tributaria $1,050.00 | art. 22.2, fila del tramo y párrafo final |
| `Test_Isd_Multiplier_Boundary_200738043_At` | patrimonio $2,007,380.43, grupo I, cuota íntegra $1,000.00 | coef 1.05, cuota $1,050.00, reducción $0.00, tributaria $1,050.00 | art. 22.2, fila del tramo y párrafo final |
| `Test_Isd_Multiplier_Boundary_200738043_Above` | patrimonio $2,007,380.44, grupo I, cuota íntegra $1,000.00 | coef 1.1, cuota $1,100.00, reducción $49.99, tributaria $1,050.01 | art. 22.2, fila del tramo y párrafo final |
| `Test_Isd_Multiplier_Boundary_402077098_Below` | patrimonio $4,020,770.97, grupo I, cuota íntegra $1,000.00 | coef 1.1, cuota $1,100.00, reducción $0.00, tributaria $1,100.00 | art. 22.2, fila del tramo y párrafo final |
| `Test_Isd_Multiplier_Boundary_402077098_At` | patrimonio $4,020,770.98, grupo I, cuota íntegra $1,000.00 | coef 1.1, cuota $1,100.00, reducción $0.00, tributaria $1,100.00 | art. 22.2, fila del tramo y párrafo final |
| `Test_Isd_Multiplier_Boundary_402077098_Above` | patrimonio $4,020,770.99, grupo I, cuota íntegra $1,000.00 | coef 1.2, cuota $1,200.00, reducción $99.99, tributaria $1,100.01 | art. 22.2, fila del tramo y párrafo final |
| `Test_Isd_State_Tariff_Art_21_2_And_21_3_Both_Active` | base $398,777.54, las tres condiciones del art. 21.2 y los tres supuestos del art. 21.3 activos | `gross_tax` $80,655.08 | cadena de excepciones sin conflicto; columna «Cuota íntegra», fila 15 |
| `Test_Isd_State_Tariff_Regional_Scale_Applies` | base $100,000.00, escala autonómica aprobada y aplicable, sin supuesto del art. 21.3 | `gross_tax` $0.00 | tarifa estatal que no rige (ADR 031 §4.3, decisión 1) |
| `Test_Isd_Multiplier_Regional_Coefficients_Approved` | patrimonio $402,678.12, grupo III, cuota íntegra $1,000.00, coeficientes autonómicos aprobados y aplicables | coef 1.6676, cuota $1,667.60, reducción $0.00, tributaria $1,667.60 | magnitudes de la tabla estatal con la reducción del exceso anulada (ADR 031 §4.3 y §4.5) |

Cada fila de esta tabla se ha calculado desde la tabla del BOE, no desde una ejecución; la
aritmética completa de cada caso está en el comentario del *scope* correspondiente.

## 10. Fuera de alcance de este fichero

- La escala autonómica del art. 21.1 y el coeficiente autonómico del art. 22.1: sus importes no
  están en la norma estatal, entran por `regional_scale_approved` / `regional_coefficients_approved`
  y no hay tabla que transcribir. Con la escala autonómica viva, la cuota íntegra aplicable la
  publica el módulo de tarifa de la Comunidad y es la que el llamador entrega a
  `IsdMultiplierCoefficient.gross_tax` (ADR 031 §4.3, decisiones 1 y 2).
- La valoración del patrimonio preexistente del art. 22.3 (reglas del Impuesto sobre el Patrimonio,
  exclusión de la donación anterior y acumulación, inclusión de los bienes del cónyuge): es un dato
  del llamador (ADR 012 §8).
- El art. 22.4: el coeficiente multiplicador de la obligación real de contribuir, del inmueble en el
  extranjero y del no residente es «el establecido en el apartado 2 anterior», y `IsdMultiplierCoefficient`
  no tiene una entrada propia para esos tres hechos; el llamador los satisface entregando
  `regional_coefficients_approved` en falso. Queda como duda en el cierre JSON.
- Los dos párrafos de cierre del apartado 2 del art. 22 (seguros sobre la vida y causahabientes
  desconocidos, `:503` y `:505`): son hechos del llamador —quién es el beneficiario del seguro y qué
  grado se aplica cuando los causahabientes no son conocidos— y no tienen entrada en la interfaz
  congelada.
- La bonificación del art. 23 bis, que el llamador aplica sobre `tax_liability`.
