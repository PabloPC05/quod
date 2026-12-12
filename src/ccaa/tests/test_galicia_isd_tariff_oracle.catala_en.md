> Using Galicia_isd_tariff
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# Tests (Oracle) — W5-ISD-GA-05 Tarifa autonómica gallega de la donación: las tres escalas del art. 9 y su orden de aplicación

Oracle ciego del ticket `W5-ISD-GA-05` (art. 9 del Decreto Legislativo 1/2011, de Galicia, con los
grupos del art. 6.dos del mismo texto refundido y la escala del art. 21.2 de la Ley 29/1987 como
referencia). Los valores esperados de este fichero están deducidos a mano del texto fijado, con la
aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del módulo
(`AGENTS.md` §2.2 y §5.2). Si un caso falla, el hallazgo es que el módulo o la spec están mal: se
escala con el cierre JSON, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161, commit
0cf377100bb14930bea220ecc7128940ffb15f5a) [CCAA_GALICIA] y, como referencia de la escala estatal
idéntica, `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
ecc4d995586c21893790b4a1b83594d88cdb9b58) [ISD_29_1987]. La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave5_backlog/isd_donaciones.json`, con huella
`fa2d7e5b6f6889209c61e5530416c3af61f77c9b3825bc2e35853bf2696291f3`.

## 0. Convenciones que fijan los valores esperados

- **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2). En el importe exacto `u`
  rige el tipo del tramo que empieza en `u` y la cuota es exactamente la de la columna «Cuota
  íntegra – Euros» de esa fila del BOE. La columna se cierra fila a fila en §2 y se contrasta en
  §3 para las tres tablas.
- **Redondeo por operación de `money` y uno solo hacia `money`** (`src/core/fiscal_math.catala_en.md`
  §4 y ADR 003 §3.d): cada producto `tipo × base del tramo` redondea al céntimo alejándose de cero y
  la cuota es la **suma de importes ya redondeados**, no el redondeo de la suma exacta. La
  consecuencia que usan casi todos los casos: un exceso de `$0.01` en un tramo aporta `0,01 × t`,
  que para todos los tipos de las tres tablas (5 % a 34 %) es menor que medio céntimo, es decir
  `$0.00`. Por eso `u - $0.01`, `u` y `u + $0.01` dan la **misma** cuota en cada límite, y esa
  tripleta es la prueba de que el límite se coloca en el tramo inferior.
- **Base negativa imposible**: la base liquidable del art. 9 es la que resulta del art. 20 del ISD
  y no puede ser negativa. No se inventa una regla para ella (`AGENTS.md` §1.1): el recorte a `$0`
  de cada tramo da `gross_tax = $0.00`, que es el valor coherente. Los dos casos de importe
  negativo de §8 documentan esa clase de entrada.
- **`gross_tax` es la cuota íntegra de la tabla que el propio *scope* publica** en
  `applicable_scale`, sin coeficiente multiplicador: el art. 9 dice que «la cuota íntegra del
  impuesto [...] se obtendrá aplicando a la base liquidable los tipos de gravamen siguientes», y el
  coeficiente del patrimonio preexistente es el objeto de `W5-ISD-GA-06`, no de este ticket.
- **Orden de las tres letras** (art. 9, párrafos inicial y final de la letra b)): grupos I y II con
  escritura pública → letra b); grupos I y II sin escritura → letra a), por la remisión expresa
  «En el caso de no se cumplieran los requisitos establecidos en esta letra, será de aplicación la
  tarifa señalada en la letra anterior»; grupos III y IV → letra c), con o sin escritura, porque la
  letra c) cubre los hechos imponibles de las letras a, b y c del art. 3.1 del ISD y no exige forma
  documental alguna. Se prueba en la matriz de ocho casos de §4.
- **Los cuatro grupos del art. 6.dos gallego son los del art. 20.2 del ISD**: la composición de
  §1 lo confirma (grupo I: descendientes y adoptados menores de 21 años; grupo II: descendientes y
  adoptados de 21 o más, cónyuges, ascendientes y adoptantes; grupo III: colaterales de segundo y
  tercer grado y ascendientes y descendientes por afinidad; grupo IV: colaterales de cuarto grado,
  grados más distantes y extraños). Solo cambian las cuantías de la reducción, que este *scope* no
  aplica, así que reutilizar `IsdRelationshipGroup` (ADR 012) no altera ninguna cuota.

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 9 — `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:1132-1178`

```text
###### Artículo 9. Tarifa.

La cuota íntegra del impuesto sobre sucesiones y donaciones se obtendrá aplicando a la base liquidable los tipos de gravamen siguientes en función de los grados de parentesco señalados en el artículo 6.dos de este texto refundido:

a) En caso de los hechos imponibles contemplados en los apartados a y c del artículo 3.1 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones, y siempre que los sujetos pasivos estuviesen incluidos en los grupos I y II del artículo 6.dos del presente texto refundido, se aplicará la siguiente tarifa:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0 | 0 | 50.000 | 5 |
| 50.000 | 2.500 | 75.000 | 7 |
| 125.000 | 7.750 | 175.000 | 9 |
| 300.000 | 23.500 | 500.000 | 11 |
| 800.000 | 78.500 | 800.000 | 15 |
| 1.600.000 | 198.500 | En adelante | 18 |

b) En el caso de los hechos imponibles recogidos en el párrafo b) del artículo 3.1 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones, y siempre que los sujetos pasivos estén incluidos en los grupos I y II del artículo 6.dos de este texto refundido y la donación se formalice en escritura pública, se aplicará la siguiente tarifa:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 200.000 | 5 |
| 200.000 | 10.000 | 400.000 | 7 |
| 600.000 | 38.000 | En diante | 9 |

En el caso de no se cumplieran los requisitos establecidos en esta letra, será de aplicación la tarifa señalada en la letra anterior.

c) En caso de los hechos imponibles contemplados en los apartados a, b y c del artículo 3.1 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones, y siempre que los sujetos pasivos estuviesen incluidos en los grupos III y IV del artículo 6.dos del presente texto refundido, se aplicará la siguiente tarifa:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0,00 | 0,00 | 7.993,46 | 7,65 |
| 7.993,46 | 611,50 | 7.987,45 | 8,50 |
| 15.980,91 | 1.290,43 | 7.987,45 | 9,35 |
| 23.968,36 | 2.037,26 | 7.987,45 | 10,20 |
| 31.955,81 | 2.851,98 | 7.987,45 | 11,05 |
| 39.943,26 | 3.734,59 | 7.987,46 | 11,90 |
| 47.930,72 | 4.685,10 | 7.987,45 | 12,75 |
| 55.918,17 | 5.703,50 | 7.987,45 | 13,60 |
| 63.905,62 | 6.789,79 | 7.987,45 | 14,45 |
| 71.893,07 | 7.943,98 | 7.987,45 | 15,30 |
| 79.880,52 | 9.166,06 | 39.877,15 | 16,15 |
| 119.757,67 | 15.606,22 | 39.877,16 | 18,70 |
| 159.634,83 | 23.063,25 | 79.754,30 | 21,25 |
| 239.389,13 | 40.011,04 | 159.388,41 | 25,50 |
| 398.777,54 | 80.655,08 | 398.777,54 | 29,75 |
| 797.555,08 | 199.291,40 | En adelante | 34,00 |
```

### Artículo 6, apartado Dos — `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:757-767`

```text
Dos. Reducción por parentesco.

En las adquisiciones por causa de muerte, incluidas las de los beneficiarios de pólizas de seguros de vida, por razón de parentesco con el causante, se aplicará la reducción que corresponda de las incluidas en los siguientes grupos:

a) Grupo I: adquisiciones por descendientes y adoptados menores de 21 años, 1.000.000 de euros, más 100.000 euros por cada año menos de 21 que tenga el causahabiente, con límite de 1.500.000 euros.

b) Grupo II: adquisiciones por descendientes y adoptados de 21 años o más, cónyuges, ascendientes y adoptantes, 1.000.000 euros.

c) Grupo III: adquisiciones por colaterales de segundo y tercero grado y ascendientes y descendientes por afinidad: 25.000 euros.

d) Grupo IV: en las adquisiciones por colaterales de cuarto grado, grados más distantes y extraños, no habrá lugar a reducción.
```

### Artículo 21.2 del ISD, escala de referencia — `sources/isd_29_1987/2026/BOE-A-1987-28141.md:426-450`

```text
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
```

## 2. Las tres tablas cierran: aritmética de las columnas «Cuota íntegra» y de las amplitudes

Es la comprobación que hace de la tabla del BOE un dato coherente y no una lista de cifras sueltas
(ADR 003 §1.2). Se calcula cada tramo como `amplitud × tipo` y se acumula:

Letra a), grupos I y II sin escritura:

- 50.000,00 × 5 % = 2.500,00 → columna 2.500 ✔
- 75.000,00 × 7 % = 5.250,00; 2.500,00 + 5.250,00 = 7.750,00 ✔
- 175.000,00 × 9 % = 15.750,00; 7.750,00 + 15.750,00 = 23.500,00 ✔
- 500.000,00 × 11 % = 55.000,00; 23.500,00 + 55.000,00 = 78.500,00 ✔
- 800.000,00 × 15 % = 120.000,00; 78.500,00 + 120.000,00 = 198.500,00 ✔
- Amplitudes encadenadas: 0 + 50.000 = 50.000; 50.000 + 75.000 = 125.000; 125.000 + 175.000 =
  300.000; 300.000 + 500.000 = 800.000; 800.000 + 800.000 = 1.600.000 ✔

Letra b), grupos I y II con escritura pública:

- 200.000,00 × 5 % = 10.000,00 → columna 10.000 ✔
- 400.000,00 × 7 % = 28.000,00; 10.000,00 + 28.000,00 = 38.000,00 ✔
- Amplitudes: 0 + 200.000 = 200.000; 200.000 + 400.000 = 600.000 ✔

Letra c), grupos III y IV (la misma columna del art. 21.2 del ISD, con la amplitud del sexto tramo
publicada como 7.987,46):

- 7.993,46 × 7,65 % = 611,49969 → **611,50** ✔
- 7.987,45 × 8,50 % = 678,93325 → 678,93; 611,50 + 678,93 = **1.290,43** ✔
- 7.987,45 × 9,35 % = 746,826575 → 746,83; 1.290,43 + 746,83 = **2.037,26** ✔
- 7.987,45 × 10,20 % = 814,7199 → 814,72; 2.037,26 + 814,72 = **2.851,98** ✔
- 7.987,45 × 11,05 % = 882,613225 → 882,61; 2.851,98 + 882,61 = **3.734,59** ✔
- 7.987,46 × 11,90 % = 950,50774 → 950,51; 3.734,59 + 950,51 = **4.685,10** ✔
- 7.987,45 × 12,75 % = 1.018,399875 → 1.018,40; 4.685,10 + 1.018,40 = **5.703,50** ✔
- 7.987,45 × 13,60 % = 1.086,2932 → 1.086,29; 5.703,50 + 1.086,29 = **6.789,79** ✔
- 7.987,45 × 14,45 % = 1.154,186525 → 1.154,19; 6.789,79 + 1.154,19 = **7.943,98** ✔
- 7.987,45 × 15,30 % = 1.222,07985 → 1.222,08; 7.943,98 + 1.222,08 = **9.166,06** ✔
- 39.877,15 × 16,15 % = 6.440,159725 → 6.440,16; 9.166,06 + 6.440,16 = **15.606,22** ✔
- 39.877,16 × 18,70 % = 7.457,02892 → 7.457,03; 15.606,22 + 7.457,03 = **23.063,25** ✔
- 79.754,30 × 21,25 % = 16.947,78875 → 16.947,79; 23.063,25 + 16.947,79 = **40.011,04** ✔
- 159.388,41 × 25,50 % = 40.644,04455 → 40.644,04; 40.011,04 + 40.644,04 = **80.655,08** ✔
- 398.777,54 × 29,75 % = 118.636,31815 → 118.636,32; 80.655,08 + 118.636,32 = **199.291,40** ✔
- Amplitudes encadenadas: 0 + 7.993,46 = 7.993,46; + 7.987,45 = 15.980,91; + 7.987,45 =
  23.968,36; + 7.987,45 = 31.955,81; + 7.987,45 = 39.943,26; **+ 7.987,46 = 47.930,72**;
  + 7.987,45 = 55.918,17; + 7.987,45 = 63.905,62; + 7.987,45 = 71.893,07; + 7.987,45 = 79.880,52;
  + 39.877,15 = 119.757,67; + 39.877,16 = 159.634,83; + 79.754,30 = 239.389,13; + 159.388,41 =
  398.777,54; + 398.777,54 = 797.555,08 ✔

El sexto tramo es el único punto en que la tabla gallega y la del art. 21.2 del ISD no coinciden:
el BOE gallego publica **7.987,46** y eso es lo que cierra la cadena (39.943,26 + 7.987,46 =
47.930,72), mientras que el art. 21.2 publica 7.987,45 y su propia cadena quedaría un céntimo
corta. Se transcribe la cifra publicada en cada norma y no se corrige ninguna (`AGENTS.md` §1.1):
el caso `Test_Galicia_Isd_Tariff_Groups_Iii_Iv_Scale_Table` de §3 es el que detecta una
transcripción que copie el 7.987,45 estatal en la tabla gallega.

## 3. Las tres tablas como dato: transcripción de `applicable_scale`

El límite inferior de cada tramo es la columna «Base liquidable – Hasta euros», la amplitud es
«Resto base liquidable – Hasta euros» (`Absent` cuando el BOE escribe «En adelante» o «En diante»)
y el tipo es la columna «Tipo aplicable – Porcentaje», en fracción de `[0, 1]` (ADR 003 §3.e.2).
La cuota acumulada no se guarda (`src/core/fiscal_math.catala_en.md` §2). Cada aserción cubre a la
vez la transcripción de los límites, de las amplitudes y de los ocho porcentajes del ticket
(5 %, 7 %, 9 %, 11 %, 15 %, 18 %, 7,65 % y 34 %).

```catala
#[test]
declaration scope Test_Galicia_Isd_Tariff_Donation_Scale_Table:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_Donation_Scale_Table:
  # Art. 9.b): tres tramos, 5 %, 7 % y 9 % «En diante», con amplitudes 200.000 y 400.000.
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals true
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $200,000.00 -- applicable_rate: 5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $400,000.00 -- applicable_rate: 7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $600,000.00 -- bracket_width: Absent -- applicable_rate: 9% }
  ]

#[test]
declaration scope Test_Galicia_Isd_Tariff_General_Scale_Table:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_General_Scale_Table:
  # Art. 9.a): seis tramos, del 5 % al 18 % «En adelante».
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $75,000.00 -- applicable_rate: 7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $125,000.00 -- bracket_width: Present content $175,000.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Present content $500,000.00 -- applicable_rate: 11% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $800,000.00 -- bracket_width: Present content $800,000.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $1,600,000.00 -- bracket_width: Absent -- applicable_rate: 18% }
  ]

#[test]
declaration scope Test_Galicia_Isd_Tariff_Groups_Iii_Iv_Scale_Table:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_Groups_Iii_Iv_Scale_Table:
  # Art. 9.c): dieciséis tramos, del 7,65 % al 34 % «En adelante». El sexto tramo lleva la
  # amplitud 7.987,46 del BOE gallego, no la 7.987,45 del art. 21.2 del ISD (§2).
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $7,993.46 -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $7,993.46 -- bracket_width: Present content $7,987.45 -- applicable_rate: 8.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $15,980.91 -- bracket_width: Present content $7,987.45 -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $23,968.36 -- bracket_width: Present content $7,987.45 -- applicable_rate: 10.2% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $31,955.81 -- bracket_width: Present content $7,987.45 -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $39,943.26 -- bracket_width: Present content $7,987.46 -- applicable_rate: 11.9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $47,930.72 -- bracket_width: Present content $7,987.45 -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $55,918.17 -- bracket_width: Present content $7,987.45 -- applicable_rate: 13.6% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $63,905.62 -- bracket_width: Present content $7,987.45 -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $71,893.07 -- bracket_width: Present content $7,987.45 -- applicable_rate: 15.3% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $79,880.52 -- bracket_width: Present content $39,877.15 -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $119,757.67 -- bracket_width: Present content $39,877.16 -- applicable_rate: 18.7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $159,634.83 -- bracket_width: Present content $79,754.30 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $239,389.13 -- bracket_width: Present content $159,388.41 -- applicable_rate: 25.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $398,777.54 -- bracket_width: Present content $398,777.54 -- applicable_rate: 29.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $797,555.08 -- bracket_width: Absent -- applicable_rate: 34% }
  ]
```

## 4. Selección de la tarifa: la matriz del art. 9 y la cadena de excepciones de la letra b)

La base elegida discrimina las tres tablas con un solo importe, `$400,000.00`:

- Letra b): 200.000 × 5 % = 10.000,00 y 200.000 × 7 % = 14.000,00 → **24.000,00**.
- Letra a): 2.500,00 (50.000 × 5 %) + 5.250,00 (75.000 × 7 %) + 15.750,00 (175.000 × 9 %) +
  11.000,00 (100.000 × 11 %) → **34.500,00**.
- Letra c): 80.655,08 (columna del límite 398.777,54) + 1.222,46 × 29,75 % = 363,681850 → 363,68 →
  **81.018,76**.

Los ocho casos de la matriz son las dos condiciones de la letra b) y la remisión de su párrafo final,
y las dos letras restantes con el hecho documental en los dos sentidos:

```catala
#[test]
declaration scope Test_Galicia_Isd_Tariff_Group_I_With_Deed:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_Group_I_With_Deed:
  # Grupo I con escritura pública: rigen los tres tramos de la letra b).
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $24,000.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_Group_I_Without_Deed:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_Group_I_Without_Deed:
  # Párrafo final de la letra b): sin escritura pública «será de aplicación la tarifa señalada en
  # la letra anterior», la del art. 9.a).
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $34,500.00
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $75,000.00 -- applicable_rate: 7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $125,000.00 -- bracket_width: Present content $175,000.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Present content $500,000.00 -- applicable_rate: 11% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $800,000.00 -- bracket_width: Present content $800,000.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $1,600,000.00 -- bracket_width: Absent -- applicable_rate: 18% }
  ]

#[test]
declaration scope Test_Galicia_Isd_Tariff_Group_II_With_Deed:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_Group_II_With_Deed:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $24,000.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_Group_II_Without_Deed:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_Group_II_Without_Deed:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $34,500.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_Group_III_With_Deed:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_Group_III_With_Deed:
  # La letra b) exige «grupos I y II»: un grupo III con escritura pública no entra en ella y rige
  # la letra c), que cubre los hechos imponibles de las letras a, b y c del art. 3.1 del ISD sin
  # exigir forma documental.
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $81,018.76
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $7,993.46 -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $7,993.46 -- bracket_width: Present content $7,987.45 -- applicable_rate: 8.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $15,980.91 -- bracket_width: Present content $7,987.45 -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $23,968.36 -- bracket_width: Present content $7,987.45 -- applicable_rate: 10.2% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $31,955.81 -- bracket_width: Present content $7,987.45 -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $39,943.26 -- bracket_width: Present content $7,987.46 -- applicable_rate: 11.9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $47,930.72 -- bracket_width: Present content $7,987.45 -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $55,918.17 -- bracket_width: Present content $7,987.45 -- applicable_rate: 13.6% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $63,905.62 -- bracket_width: Present content $7,987.45 -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $71,893.07 -- bracket_width: Present content $7,987.45 -- applicable_rate: 15.3% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $79,880.52 -- bracket_width: Present content $39,877.15 -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $119,757.67 -- bracket_width: Present content $39,877.16 -- applicable_rate: 18.7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $159,634.83 -- bracket_width: Present content $79,754.30 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $239,389.13 -- bracket_width: Present content $159,388.41 -- applicable_rate: 25.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $398,777.54 -- bracket_width: Present content $398,777.54 -- applicable_rate: 29.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $797,555.08 -- bracket_width: Absent -- applicable_rate: 34% }
  ]

#[test]
declaration scope Test_Galicia_Isd_Tariff_Group_III_Without_Deed:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_Group_III_Without_Deed:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $81,018.76

#[test]
declaration scope Test_Galicia_Isd_Tariff_Group_IV_With_Deed:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_Group_IV_With_Deed:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupIV
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $81,018.76

#[test]
declaration scope Test_Galicia_Isd_Tariff_Group_IV_Without_Deed:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_Group_IV_Without_Deed:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupIV
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $81,018.76
```

## 5. Letra b): fronteras de los límites 200.000 y 600.000 (grupos I y II con escritura)

Umbrales `$0.00`, `$200,000.00` y `$600,000.00`; cada uno en `u - $0.01`, `u` y `u + $0.01`, más la
base `$0.00` y `$0.01`. El último tramo no tiene techo («En diante»), así que se comprueba también
el 9 % con una base por encima del último límite.

Cálculo a mano:

- `$0.00` y `$0.01`: ningún exceso positivo; 0,01 × 5 % = 0,0005 € → **0,00** en los dos.
- `u = $200,000.00`: la cuota es la columna «Cuota íntegra» de la segunda fila, 200.000 × 5 % =
  **10.000,00**. En 199.999,99 el producto es 9.999,9995 → 10.000,00; en 200.000,01 el exceso del
  segundo tramo aporta 0,01 × 7 % = 0,0007 € → 0,00. Los tres coinciden.
- `u = $600,000.00`: 10.000,00 + 400.000 × 7 % = 28.000,00 → **38.000,00** (columna de la tercera
  fila). En 599.999,99: 399.999,99 × 7 % = 27.999,9993 → 28.000,00 y la suma es 38.000,00. En
  600.000,01: 0,01 × 9 % = 0,0009 € → 0,00.
- Tramo abierto del 9 %: 1.000.000,00 → 38.000,00 + 400.000 × 9 % = 36.000,00 → **74.000,00**.

```catala
#[test]
declaration scope Test_Galicia_Isd_Tariff_B_Base_0_00:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_B_Base_0_00:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_B_Base_0_01:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_B_Base_0_01:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_B_Base_199999_99:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_B_Base_199999_99:
  definition result.taxable_base equals $199,999.99
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $10,000.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_B_Base_200000_00:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_B_Base_200000_00:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $10,000.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_B_Base_200000_01:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_B_Base_200000_01:
  definition result.taxable_base equals $200,000.01
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $10,000.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_B_Base_599999_99:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_B_Base_599999_99:
  definition result.taxable_base equals $599,999.99
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $38,000.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_B_Base_600000_00:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_B_Base_600000_00:
  definition result.taxable_base equals $600,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $38,000.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_B_Base_600000_01:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_B_Base_600000_01:
  definition result.taxable_base equals $600,000.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $38,000.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_B_Base_1000000_00_Open_Ended:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_B_Base_1000000_00_Open_Ended:
  # Tramo «En diante» al 9 %: 38.000,00 + 400.000,00 × 9 % = 74.000,00.
  definition result.taxable_base equals $1,000,000.00
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $74,000.00
```

## 6. Letra a): fronteras de los cinco límites (grupos I y II sin escritura)

Umbrales `$0.00`, `$50,000.00`, `$125,000.00`, `$300,000.00`, `$800,000.00` y `$1,600,000.00`; cada
uno en `u - $0.01`, `u` y `u + $0.01`, más `$0.00` y `$0.01`, y el tramo abierto del 18 %. En cada
límite la cuota es la columna «Cuota íntegra» de su fila:

- `u = $50,000.00` → 50.000 × 5 % = **2.500,00**. En 49.999,99: 2.499,9995 → 2.500,00. En
  50.000,01: 0,01 × 7 % = 0,0007 € → 0,00, total 2.500,00.
- `u = $125,000.00` → 2.500,00 + 75.000 × 7 % = 5.250,00 → **7.750,00**. En 124.999,99:
  74.999,99 × 7 % = 5.249,9993 → 5.250,00. En 125.000,01: 0,01 × 9 % = 0,0009 € → 0,00.
- `u = $300,000.00` → 7.750,00 + 175.000 × 9 % = 15.750,00 → **23.500,00**. En 299.999,99:
  174.999,99 × 9 % = 15.749,9991 → 15.750,00. En 300.000,01: 0,01 × 11 % = 0,0011 € → 0,00.
- `u = $800,000.00` → 23.500,00 + 500.000 × 11 % = 55.000,00 → **78.500,00**. En 799.999,99:
  499.999,99 × 11 % = 54.999,9989 → 55.000,00. En 800.000,01: 0,01 × 15 % = 0,0015 € → 0,00.
- `u = $1,600,000.00` → 78.500,00 + 800.000 × 15 % = 120.000,00 → **198.500,00**. En 1.599.999,99:
  799.999,99 × 15 % = 119.999,9985 → 120.000,00. En 1.600.000,01: 0,01 × 18 % = 0,0018 € → 0,00.
- `$0.00` y `$0.01` → **0,00** (0,01 × 5 % = 0,0005 €).
- Tramo abierto del 18 %: 2.000.000,00 → 198.500,00 + 400.000 × 18 % = 72.000,00 → **270.500,00**.

```catala
#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_0_00:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_0_00:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_0_01:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_0_01:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_49999_99:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_49999_99:
  definition result.taxable_base equals $49,999.99
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,500.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_50000_00:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_50000_00:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,500.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_50000_01:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_50000_01:
  definition result.taxable_base equals $50,000.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,500.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_124999_99:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_124999_99:
  definition result.taxable_base equals $124,999.99
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $7,750.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_125000_00:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_125000_00:
  definition result.taxable_base equals $125,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $7,750.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_125000_01:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_125000_01:
  definition result.taxable_base equals $125,000.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $7,750.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_299999_99:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_299999_99:
  definition result.taxable_base equals $299,999.99
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $23,500.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_300000_00:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_300000_00:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $23,500.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_300000_01:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_300000_01:
  definition result.taxable_base equals $300,000.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $23,500.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_799999_99:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_799999_99:
  definition result.taxable_base equals $799,999.99
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $78,500.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_800000_00:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_800000_00:
  definition result.taxable_base equals $800,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $78,500.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_800000_01:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_800000_01:
  definition result.taxable_base equals $800,000.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $78,500.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_1599999_99:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_1599999_99:
  definition result.taxable_base equals $1,599,999.99
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $198,500.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_1600000_00:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_1600000_00:
  definition result.taxable_base equals $1,600,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $198,500.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_1600000_01:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_1600000_01:
  definition result.taxable_base equals $1,600,000.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $198,500.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_A_Base_2000000_00_Open_Ended:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_A_Base_2000000_00_Open_Ended:
  # Tramo «En adelante» al 18 %: 198.500,00 + 400.000,00 × 18 % = 270.500,00.
  definition result.taxable_base equals $2,000,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $270,500.00
```

## 7. Letra c): fronteras de los quince límites (grupos III y IV)

La tabla tiene dieciséis tramos y quince límites interiores; cada límite `u` se prueba en
`u - $0.01`, `u` y `u + $0.01`, más la base `$0.00` y `$0.01`, y el tramo abierto del 34 %. La
aritmética de cada fila está en §2: en `u` la cuota es exactamente la columna «Cuota íntegra –
Euros» y en `u ± $0.01` el tramo añadido aporta menos de medio céntimo, de modo que los tres
puntos coinciden. Es la comprobación de que el límite pertenece al tramo inferior (ADR 003
§1.2) y de que la amplitud publicada, incluida la del sexto tramo, es la del BOE gallego.

```catala
# Base cero: ningún exceso positivo, cuota 0,00.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_0_00:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_0_00:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $0.00

# 0,01 × 7,65 % = 0,000765 € → 0,00: no hay cuota por debajo del céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_0_01:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_0_01:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $0.00

# Frontera 7993.46 - 0,01: la cuota es la columna del límite 7993.46.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_7993_46_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_7993_46_minus_001:
  definition result.taxable_base equals $7,993.45
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $611.50

# Límite 7993.46 exacto: la fila 1 del cuadro marca $611.50.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_7993_46:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_7993_46:
  definition result.taxable_base equals $7,993.46
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $611.50

# Frontera 7993.46 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_7993_46_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_7993_46_plus_001:
  definition result.taxable_base equals $7,993.47
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $611.50

# Frontera 15980.91 - 0,01: la cuota es la columna del límite 15980.91.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_15980_91_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_15980_91_minus_001:
  definition result.taxable_base equals $15,980.90
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $1,290.43

# Límite 15980.91 exacto: la fila 2 del cuadro marca $1,290.43.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_15980_91:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_15980_91:
  definition result.taxable_base equals $15,980.91
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $1,290.43

# Frontera 15980.91 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_15980_91_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_15980_91_plus_001:
  definition result.taxable_base equals $15,980.92
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $1,290.43

# Frontera 23968.36 - 0,01: la cuota es la columna del límite 23968.36.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_23968_36_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_23968_36_minus_001:
  definition result.taxable_base equals $23,968.35
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,037.26

# Límite 23968.36 exacto: la fila 3 del cuadro marca $2,037.26.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_23968_36:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_23968_36:
  definition result.taxable_base equals $23,968.36
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,037.26

# Frontera 23968.36 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_23968_36_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_23968_36_plus_001:
  definition result.taxable_base equals $23,968.37
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,037.26

# Frontera 31955.81 - 0,01: la cuota es la columna del límite 31955.81.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_31955_81_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_31955_81_minus_001:
  definition result.taxable_base equals $31,955.80
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,851.98

# Límite 31955.81 exacto: la fila 4 del cuadro marca $2,851.98.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_31955_81:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_31955_81:
  definition result.taxable_base equals $31,955.81
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,851.98

# Frontera 31955.81 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_31955_81_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_31955_81_plus_001:
  definition result.taxable_base equals $31,955.82
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,851.98

# Frontera 39943.26 - 0,01: la cuota es la columna del límite 39943.26. Es el sexto tramo, cuya amplitud es 7.987,46 y no 7.987,45.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_39943_26_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_39943_26_minus_001:
  definition result.taxable_base equals $39,943.25
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $3,734.59

# Límite 39943.26 exacto: la fila 5 del cuadro marca $3,734.59.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_39943_26:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_39943_26:
  definition result.taxable_base equals $39,943.26
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $3,734.59

# Frontera 39943.26 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_39943_26_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_39943_26_plus_001:
  definition result.taxable_base equals $39,943.27
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $3,734.59

# Frontera 47930.72 - 0,01: la cuota es la columna del límite 47930.72.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_47930_72_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_47930_72_minus_001:
  definition result.taxable_base equals $47,930.71
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $4,685.10

# Límite 47930.72 exacto: la fila 6 del cuadro marca $4,685.10.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_47930_72:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_47930_72:
  definition result.taxable_base equals $47,930.72
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $4,685.10

# Frontera 47930.72 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_47930_72_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_47930_72_plus_001:
  definition result.taxable_base equals $47,930.73
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $4,685.10

# Frontera 55918.17 - 0,01: la cuota es la columna del límite 55918.17.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_55918_17_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_55918_17_minus_001:
  definition result.taxable_base equals $55,918.16
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $5,703.50

# Límite 55918.17 exacto: la fila 7 del cuadro marca $5,703.50.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_55918_17:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_55918_17:
  definition result.taxable_base equals $55,918.17
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $5,703.50

# Frontera 55918.17 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_55918_17_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_55918_17_plus_001:
  definition result.taxable_base equals $55,918.18
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $5,703.50

# Frontera 63905.62 - 0,01: la cuota es la columna del límite 63905.62.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_63905_62_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_63905_62_minus_001:
  definition result.taxable_base equals $63,905.61
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $6,789.79

# Límite 63905.62 exacto: la fila 8 del cuadro marca $6,789.79.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_63905_62:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_63905_62:
  definition result.taxable_base equals $63,905.62
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $6,789.79

# Frontera 63905.62 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_63905_62_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_63905_62_plus_001:
  definition result.taxable_base equals $63,905.63
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $6,789.79

# Frontera 71893.07 - 0,01: la cuota es la columna del límite 71893.07.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_71893_07_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_71893_07_minus_001:
  definition result.taxable_base equals $71,893.06
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $7,943.98

# Límite 71893.07 exacto: la fila 9 del cuadro marca $7,943.98.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_71893_07:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_71893_07:
  definition result.taxable_base equals $71,893.07
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $7,943.98

# Frontera 71893.07 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_71893_07_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_71893_07_plus_001:
  definition result.taxable_base equals $71,893.08
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $7,943.98

# Frontera 79880.52 - 0,01: la cuota es la columna del límite 79880.52.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_79880_52_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_79880_52_minus_001:
  definition result.taxable_base equals $79,880.51
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $9,166.06

# Límite 79880.52 exacto: la fila 10 del cuadro marca $9,166.06.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_79880_52:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_79880_52:
  definition result.taxable_base equals $79,880.52
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $9,166.06

# Frontera 79880.52 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_79880_52_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_79880_52_plus_001:
  definition result.taxable_base equals $79,880.53
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $9,166.06

# Frontera 119757.67 - 0,01: la cuota es la columna del límite 119757.67.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_119757_67_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_119757_67_minus_001:
  definition result.taxable_base equals $119,757.66
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $15,606.22

# Límite 119757.67 exacto: la fila 11 del cuadro marca $15,606.22.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_119757_67:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_119757_67:
  definition result.taxable_base equals $119,757.67
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $15,606.22

# Frontera 119757.67 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_119757_67_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_119757_67_plus_001:
  definition result.taxable_base equals $119,757.68
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $15,606.22

# Frontera 159634.83 - 0,01: la cuota es la columna del límite 159634.83.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_159634_83_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_159634_83_minus_001:
  definition result.taxable_base equals $159,634.82
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $23,063.25

# Límite 159634.83 exacto: la fila 12 del cuadro marca $23,063.25.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_159634_83:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_159634_83:
  definition result.taxable_base equals $159,634.83
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $23,063.25

# Frontera 159634.83 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_159634_83_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_159634_83_plus_001:
  definition result.taxable_base equals $159,634.84
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $23,063.25

# Frontera 239389.13 - 0,01: la cuota es la columna del límite 239389.13.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_239389_13_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_239389_13_minus_001:
  definition result.taxable_base equals $239,389.12
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $40,011.04

# Límite 239389.13 exacto: la fila 13 del cuadro marca $40,011.04.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_239389_13:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_239389_13:
  definition result.taxable_base equals $239,389.13
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $40,011.04

# Frontera 239389.13 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_239389_13_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_239389_13_plus_001:
  definition result.taxable_base equals $239,389.14
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $40,011.04

# Frontera 398777.54 - 0,01: la cuota es la columna del límite 398777.54.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_398777_54_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_398777_54_minus_001:
  definition result.taxable_base equals $398,777.53
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $80,655.08

# Límite 398777.54 exacto: la fila 14 del cuadro marca $80,655.08.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_398777_54:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_398777_54:
  definition result.taxable_base equals $398,777.54
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $80,655.08

# Frontera 398777.54 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_398777_54_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_398777_54_plus_001:
  definition result.taxable_base equals $398,777.55
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $80,655.08

# Frontera 797555.08 - 0,01: la cuota es la columna del límite 797555.08.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_797555_08_minus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_797555_08_minus_001:
  definition result.taxable_base equals $797,555.07
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $199,291.40

# Límite 797555.08 exacto: la fila 15 del cuadro marca $199,291.40.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_797555_08:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_797555_08:
  definition result.taxable_base equals $797,555.08
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $199,291.40

# Frontera 797555.08 + 0,01: el exceso de un céntimo aporta menos de medio céntimo.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_797555_08_plus_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_797555_08_plus_001:
  definition result.taxable_base equals $797,555.09
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $199,291.40

# Tramo «En adelante» al 34 %: 199.291,40 + 202.444,92 × 34 % = 199.291,40 + 68.831,2728 → 199.291,40 + 68.831,27.
#[test]
declaration scope Test_Galicia_Isd_Tariff_C_Base_1000000_00_Open_Ended:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_C_Base_1000000_00_Open_Ended:
  definition result.taxable_base equals $1,000,000.00
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $268,122.67
```

## 8. Clases de entrada declaradas por el ticket

El ticket declara `edge_classes: ["negative_money", "empty_and_singleton_list"]` y ningún divisor
(`zero_divisor_fields: []`), porque el *scope* no divide por ningún campo: aplica una tabla y suma
productos. La evidencia de `negative_money` es un importe negativo literal en cada una de las tres
letras del art. 9 (el recorte a `$0` de cada tramo da `gross_tax = $0.00`, sin inventar una regla
para una base liquidable que el art. 20 del ISD no permite). La de `empty_and_singleton_list` son
los dos extremos del recorrido de la lista de tramos que alimenta la escala, probados sobre
`Fiscal_math.ProgressiveScale`, que es el *scope* que el módulo declara como `scale_scope` y cuyo
contrato es «aplica la tabla que recibe, sin validarla» (`src/core/fiscal_math.catala_en.md` §2 y
§3): una lista vacía y una lista de un solo tramo.

```catala
#[test]
declaration scope Test_Galicia_Isd_Tariff_Negative_Base_Donation_Scale:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_Negative_Base_Donation_Scale:
  # Base -$0,01 con la letra b): ningún tramo tiene exceso positivo y la cuota es $0.00.
  definition result.taxable_base equals -$0.01
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_Negative_Base_General_Scale:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_Negative_Base_General_Scale:
  # Base -$100,00 con la letra a): mismo recorte a $0 en los seis tramos, cuota $0.00.
  definition result.taxable_base equals -$100.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_Negative_Base_Groups_Iii_Iv_Scale:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_Galicia_Isd_Tariff_Negative_Base_Groups_Iii_Iv_Scale:
  # Base -$1,000.00 con la letra c): los dieciséis tramos recortan y la cuota es $0.00.
  definition result.taxable_base equals -$1,000.00
  definition result.relationship_group equals GroupIV
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_Empty_Scale_List:
  output result scope Fiscal_math.ProgressiveScale

scope Test_Galicia_Isd_Tariff_Empty_Scale_List:
  # Extremo inferior del recorrido de la lista de tramos: sin tramos, ningún importe suma y la
  # cuota es $0.00. Ninguna de las tres tablas del art. 9 está vacía, pero el *scope* aritmético
  # que el módulo declara como `scale_scope` tiene que resolverlo sin fallar.
  definition result.scale_brackets equals []
  definition result.base_amount equals $1,000.00
  assertion result.scale_gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Isd_Tariff_Singleton_Scale_List:
  output result scope Fiscal_math.ProgressiveScale

scope Test_Galicia_Isd_Tariff_Singleton_Scale_List:
  # Extremo superior del mismo recorrido: una lista de un solo tramo sin amplitud degenera en un
  # tipo único. Con el 9 % de la letra b) y base 1.000.000,00 → 90.000,00.
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 9% }]
  definition result.base_amount equals $1,000,000.00
  assertion result.scale_gross_tax = $90,000.00
```

## 9. Trazabilidad de los umbrales en porcentaje

Los ocho porcentajes del backlog no son entradas del *scope* (ninguna escala autonómica recibe su
tipo del llamador), así que se prueban por sus dos vías posibles: el literal del tramo, en la
aserción de `applicable_scale` de §3 y §4, y la cuota que produce.

| Umbral | Tramo del BOE | Caso que lo fija |
| :--- | :--- | :--- |
| 5 % | art. 9.a) tramo 1 y art. 9.b) tramo 1 | `Test_Galicia_Isd_Tariff_Donation_Scale_Table`, `Test_Galicia_Isd_Tariff_General_Scale_Table`, y las cuotas 10.000,00 (§5) y 2.500,00 (§6) |
| 7 % | art. 9.a) tramo 2 y art. 9.b) tramo 2 | los mismos dos casos de transcripción y las cuotas 38.000,00 (§5) y 7.750,00 (§6) |
| 9 % | art. 9.a) tramo 3 y art. 9.b) tramo 3 | transcripciones de §3 y la cuota 74.000,00 del tramo «En diante» de §5 |
| 11 % | art. 9.a) tramo 4 | `Test_Galicia_Isd_Tariff_A_Base_800000_00` con 78.500,00 |
| 15 % | art. 9.a) tramo 5 | `Test_Galicia_Isd_Tariff_A_Base_1600000_00` con 198.500,00 |
| 18 % | art. 9.a) tramo 6 | `Test_Galicia_Isd_Tariff_A_Base_2000000_00_Open_Ended` con 270.500,00 |
| 7,65 % | art. 9.c) tramo 1 | `Test_Galicia_Isd_Tariff_Groups_Iii_Iv_Scale_Table` y `Test_Galicia_Isd_Tariff_C_Base_7993_46` con 611,50 |
| 34 % | art. 9.c) tramo 16 | `Test_Galicia_Isd_Tariff_Groups_Iii_Iv_Scale_Table` y `Test_Galicia_Isd_Tariff_C_Base_1000000_00_Open_Ended` con 268.122,67 |

La prueba de que un tipo es el del tramo y no el de al lado es la tripleta `u - $0.01`, `u`,
`u + $0.01` de §5 a §7: el límite pertenece al tramo inferior y la cuota no se mueve hasta que el
exceso supera el medio céntimo.

## 10. Resumen de valores esperados para la auditoría *streaming*

| Caso | Entradas | `gross_tax` esperada | Deducción |
| :--- | :--- | :--- | :--- |
| `Test_Galicia_Isd_Tariff_Group_I_With_Deed` | base $400.000,00, grupo I, escritura | $24,000.00 | 200.000 × 5 % + 200.000 × 7 % |
| `Test_Galicia_Isd_Tariff_Group_I_Without_Deed` | base $400.000,00, grupo I, sin escritura | $34,500.00 | 2.500 + 5.250 + 15.750 + 11.000 |
| `Test_Galicia_Isd_Tariff_Group_III_With_Deed` | base $400.000,00, grupo III, escritura | $81,018.76 | 80.655,08 + 363,68 |
| `Test_Galicia_Isd_Tariff_B_Base_200000_00` | base $200.000,00, letra b) | $10,000.00 | columna «Cuota íntegra», fila 2 de la letra b) |
| `Test_Galicia_Isd_Tariff_B_Base_600000_00` | base $600.000,00, letra b) | $38,000.00 | columna «Cuota íntegra», fila 3 de la letra b) |
| `Test_Galicia_Isd_Tariff_B_Base_1000000_00_Open_Ended` | base $1.000.000,00, letra b) | $74,000.00 | 38.000 + 400.000 × 9 % |
| `Test_Galicia_Isd_Tariff_A_Base_50000_00` | base $50.000,00, letra a) | $2,500.00 | columna «Cuota íntegra», fila 2 de la letra a) |
| `Test_Galicia_Isd_Tariff_A_Base_125000_00` | base $125.000,00, letra a) | $7,750.00 | columna «Cuota íntegra», fila 3 |
| `Test_Galicia_Isd_Tariff_A_Base_300000_00` | base $300.000,00, letra a) | $23,500.00 | columna «Cuota íntegra», fila 4 |
| `Test_Galicia_Isd_Tariff_A_Base_800000_00` | base $800.000,00, letra a) | $78,500.00 | columna «Cuota íntegra», fila 5 |
| `Test_Galicia_Isd_Tariff_A_Base_1600000_00` | base $1.600.000,00, letra a) | $198,500.00 | columna «Cuota íntegra», fila 6 |
| `Test_Galicia_Isd_Tariff_A_Base_2000000_00_Open_Ended` | base $2.000.000,00, letra a) | $270,500.00 | 198.500 + 400.000 × 18 % |
| `Test_Galicia_Isd_Tariff_C_Base_7993_46` | base $7.993,46, letra c) | $611.50 | columna «Cuota íntegra», fila 2 de la letra c) |
| `Test_Galicia_Isd_Tariff_C_Base_398777_54` | base $398.777,54, letra c) | $80,655.08 | columna «Cuota íntegra», fila 15 |
| `Test_Galicia_Isd_Tariff_C_Base_797555_08` | base $797.555,08, letra c) | $199,291.40 | columna «Cuota íntegra», fila 16 |
| `Test_Galicia_Isd_Tariff_C_Base_1000000_00_Open_Ended` | base $1.000.000,00, letra c) | $268,122.67 | 199.291,40 + 68.831,27 |
| `Test_Galicia_Isd_Tariff_Negative_Base_*` | bases -$0,01, -$100,00 y -$1.000,00 | $0.00 | recorte a $0 de cada tramo |
| `Test_Galicia_Isd_Tariff_Empty_Scale_List` | lista de tramos vacía | $0.00 | ningún tramo aporta |
| `Test_Galicia_Isd_Tariff_Singleton_Scale_List` | un tramo `Absent` al 9 % | $90,000.00 | 1.000.000 × 9 % |

En todos los límites de §5 a §7 los tres literales `u - $0.01`, `u` y `u + $0.01` comparten el
importe de la columna «Cuota íntegra» de su fila; la única excepción posible sería un tipo que
hiciera visible un exceso de un céntimo, y ninguno de los tipos del art. 9 (5 % a 34 %) llega a
medio céntimo con `$0.01`.
