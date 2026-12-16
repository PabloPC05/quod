> Module Galicia_isd_tariff
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W5-ISD-GA-05 — Tarifa autonómica gallega de la donación: las tres escalas del art. 9 y su orden de aplicación

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (Decreto
Legislativo 1/2011, de 28 de julio, texto consolidado fijado en `sources/MANIFEST.json`, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`) y de `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (Ley
29/1987, de 18 de diciembre, commit `ecc4d995586c21893790b4a1b83594d88cdb9b58`). Ni los artículos 6 y
9 del texto gallego ni los artículos 20 a 22 de la Ley 29/1987 figuran entre los preceptos con
reforma de efectos 1-1-2027 que enumera `sources/README.md`, así que la redacción de los ficheros de
`2026/` es la vigente durante el ejercicio 2026.

`GaliciaIsdTariff` publica la tabla de tarifa que corresponde al grado de parentesco y a la forma de
la donación (`applicable_scale`) y la cuota íntegra que resulta de aplicarla a la base liquidable
(`gross_tax`). Las tres tablas del art. 9 se transcriben como `list of Fiscal_math.ScaleBracket` y se
aplican con `Fiscal_math.ProgressiveScale`, que es el núcleo aritmético común de todas las escalas
del Impuesto (`ADR 003` §1.2, `ADR 012` §8.1). La columna «Cuota íntegra» no se guarda: es el
resultado del cálculo y guardarla permitiría que la tabla se contradijera a sí misma; se contrasta
límite a límite en `src/ccaa/tests/test_galicia_isd_tariff.catala_en.md`.

## 1. Texto literal del BOE

### Artículo 9. Tarifa.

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

### Artículo 6. Dos. Reducción por parentesco.

Dos. Reducción por parentesco.

En las adquisiciones por causa de muerte, incluidas las de los beneficiarios de pólizas de seguros de vida, por razón de parentesco con el causante, se aplicará la reducción que corresponda de las incluidas en los siguientes grupos:

a) Grupo I: adquisiciones por descendientes y adoptados menores de 21 años, 1.000.000 de euros, más 100.000 euros por cada año menos de 21 que tenga el causahabiente, con límite de 1.500.000 euros.

b) Grupo II: adquisiciones por descendientes y adoptados de 21 años o más, cónyuges, ascendientes y adoptantes, 1.000.000 euros.

c) Grupo III: adquisiciones por colaterales de segundo y tercero grado y ascendientes y descendientes por afinidad: 25.000 euros.

d) Grupo IV: en las adquisiciones por colaterales de cuarto grado, grados más distantes y extraños, no habrá lugar a reducción.

El art. 9 remite a los grupos de este apartado dos y no a las cuantías de la reducción: la tarifa se
elige por el grupo de parentesco, y las reducciones del art. 6 se aplican antes, en la base
liquidable (art. 20 de la Ley 29/1987). Los cuatro grupos del art. 6.dos gallego son los mismos
cuatro del art. 20.2 de la Ley 29/1987, que solo cambian de cuantía, y por eso este módulo reutiliza
la enumeración `Isd_state_tariff_and_tax.IsdRelationshipGroup` en lugar de declarar otra (`ADR 012`).

### Artículo 21. Tarifa. (Ley 29/1987)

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

La escala del art. 21.2 estatal es la misma que la de la letra c) del art. 9 gallego, salvo la
amplitud del sexto tramo —el que arranca en `39.943,26`— (`7.987,46` en el texto gallego frente a
`7.987,45` en el estatal). Cada módulo transcribe la suya: `Fiscal_math` no contiene cifras legales
(`AGENTS.md` §1.3).

## 2. Las tres escalas y su orden de aplicación

| Letra del art. 9 | Grupos del art. 6.dos | Hechos imponibles del art. 3.1 de la Ley 29/1987 | Requisito añadido | Tabla |
| :--- | :--- | :--- | :--- | :--- |
| a) | I y II | letras a) y c) | ninguno | seis tramos, del 5 % al 18 % |
| b) | I y II | letra b) | escritura pública | tres tramos, del 5 % al 9 % |
| c) | III y IV | letras a), b) y c) | ninguno | dieciséis tramos, del 7,65 % al 34 % |

El precepto se abre con una regla única —la cuota íntegra se obtiene aplicando a la base liquidable
los tipos que correspondan al grado de parentesco— y la desarrolla en tres letras excluyentes. Una
liquidación aplica una sola tabla, y el reparto no es libre: la letra a) rige para los grupos I y II
en los hechos imponibles a) y c); la letra b), para los grupos I y II en la donación formalizada en
escritura pública; y la letra c), para los grupos III y IV en cualquiera de los tres hechos
imponibles. Las dos primeras letras cubren el mismo parentesco, de modo que entre ellas hay una sola
bifurcación, y su desempate lo escribe el propio precepto al cerrar la letra b): si no se cumplen sus
requisitos, la tarifa aplicable es la de la letra anterior.

De ahí el reparto que implementa este módulo, con las tres entradas del contrato congelado:

| `relationship_group` | `donation_formalized_in_public_deed` | `applicable_scale` | Fundamento |
| :--- | :--- | :--- | :--- |
| `GroupI` / `GroupII` | `true` | `donation_scale` (letra b) | grupos I y II con escritura pública |
| `GroupI` / `GroupII` | `false` | `general_scale` (letra a) | regla final de la letra b), que devuelve a la letra a) |
| `GroupIII` / `GroupIV` | `true` o `false` | `groups_iii_and_iv_scale` (letra c) | la letra c) no exige la escritura |

La entrada `donation_formalized_in_public_deed` es un hecho del llamador y no un cálculo: la
escritura pública se otorga o no se otorga, y el módulo no la presume. En las adquisiciones por causa
de muerte y en las de beneficiarios de pólizas de seguros de vida no hay donación que formalizar, así
que el llamador entrega `false` y los grupos I y II reciben la tabla de la letra a), que es
precisamente la que el precepto les asigna en los hechos imponibles a) y c). Los grupos III y IV no
dependen de esa entrada: la letra c) es la única tabla que el texto les da.

## 3. La tabla y la aritmética del BOE

Las tres tablas cierran por dos vías, y las dos se comprueban en los tests. La primera es que el
límite de cada tramo es el límite inferior, de modo que la amplitud del tramo sumada a su límite da
el límite del tramo siguiente: en la letra a) `0 + 50.000 = 50.000`, `50.000 + 75.000 = 125.000`,
`125.000 + 175.000 = 300.000`, `300.000 + 500.000 = 800.000` y `800.000 + 800.000 = 1.600.000`; en la
letra b) `0 + 200.000 = 200.000` y `200.000 + 400.000 = 600.000`; y en la letra c) los dieciséis
límites encadenan con sus amplitudes hasta `797.555,08`. La segunda es que la columna «Cuota íntegra»
es la cuota acumulada en ese límite: `50.000 × 5 % = 2.500`, `2.500 + 75.000 × 7 % = 7.750`,
`7.750 + 175.000 × 9 % = 23.500`, `23.500 + 500.000 × 11 % = 78.500` y `78.500 + 800.000 × 15 % =
198.500` en la letra a); `200.000 × 5 % = 10.000` y `10.000 + 400.000 × 7 % = 38.000` en la letra b); y
en la letra c) `7.993,46 × 7,65 % = 611,50`, que suma el segundo tramo hasta `1.290,43`, y así hasta
`199.291,40`. Que las dieciséis cuotas de la letra c) coincidan al céntimo con la columna publicada es
la prueba aritmética de que el límite pertenece al tramo inferior (`ADR 003` §1.2).

La única diferencia entre la tabla de la letra c) y la del art. 21.2 estatal es la amplitud del sexto
tramo —el que arranca en `39.943,26`—, `7.987,46` frente a `7.987,45`; las demás amplitudes, los tipos
y los dieciséis límites coinciden. Se transcribe la cifra publicada en cada texto, sin corregir
ninguna de las dos: el Planner y el Coder no enmiendan el BOE (`AGENTS.md` §1.1). Encadenar la cifra
gallega con la fila que le pertenece cuadra al céntimo (`39.943,26 + 7.987,46 = 47.930,72`, el límite
del tramo siguiente), y la estatal deja ahí el céntimo de hueco que el texto publicado tiene
(`39.943,26 + 7.987,45 = 47.930,71`, un céntimo por debajo de ese mismo límite). La fila anterior,
la de `31.955,81`, lleva `7.987,45` en las dos tablas (`31.955,81 + 7.987,45 = 39.943,26`).

## 4. El scope

La interfaz es la spec congelada por el Planner; el cuerpo solo añade las tres tablas y la elección
entre ellas.

```catala-metadata
# Art. 9 del Decreto Legislativo 1/2011 (Galicia): tarifa autonómica del impuesto sobre
# sucesiones y donaciones. En la donación solo son aplicables las letras b) (grupos I y II con
# escritura pública) y c) (grupos III y IV), con la vuelta a la tarifa de la letra a) cuando no
# se cumplan los requisitos de la letra b).
declaration scope GaliciaIsdTariff:
  input taxable_base content money
  # Art. 9: «en función de los grados de parentesco señalados en el artículo 6.dos de este texto
  # refundido». Los grupos del art. 6.dos de Galicia son los mismos cuatro del art. 20.2 de la
  # Ley 29/1987 (solo cambian las cuantías de la reducción, que aquí no se aplican), y por eso
  # se comparte una única enumeración declarada en `Isd_state_tariff_and_tax` (ADR 012).
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  # Art. 9.b): «siempre que los sujetos pasivos estén incluidos en los grupos I y II [...] y la
  # donación se formalice en escritura pública, se aplicará la siguiente tarifa», y «En el caso
  # de no se cumplieran los requisitos establecidos en esta letra, será de aplicación la tarifa
  # señalada en la letra anterior».
  input donation_formalized_in_public_deed content boolean
  internal donation_scale content list of Fiscal_math.ScaleBracket
  internal general_scale content list of Fiscal_math.ScaleBracket
  internal groups_iii_and_iv_scale content list of Fiscal_math.ScaleBracket
  scale_scope scope Fiscal_math.ProgressiveScale
  output applicable_scale content list of Fiscal_math.ScaleBracket
  output gross_tax content money
```

```catala
scope GaliciaIsdTariff:
  # Art. 9.a): «En caso de los hechos imponibles contemplados en los apartados a y c del artículo
  # 3.1 [...] y siempre que los sujetos pasivos estuviesen incluidos en los grupos I y II [...] se
  # aplicará la siguiente tarifa». Seis tramos: 5 %, 7 %, 9 %, 11 %, 15 % y 18 %, con «En adelante»
  # a partir de 1.600.000 euros.
  definition general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $75,000.00 -- applicable_rate: 7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $125,000.00 -- bracket_width: Present content $175,000.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Present content $500,000.00 -- applicable_rate: 11% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $800,000.00 -- bracket_width: Present content $800,000.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $1,600,000.00 -- bracket_width: Absent -- applicable_rate: 18% }
  ]

  # Art. 9.b): la tarifa de la donación de los grupos I y II con escritura pública. Tres tramos: 5 %,
  # 7 % y 9 %, con «En diante» a partir de 600.000 euros.
  definition donation_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $200,000.00 -- applicable_rate: 5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $400,000.00 -- applicable_rate: 7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $600,000.00 -- bracket_width: Absent -- applicable_rate: 9% }
  ]

  # Art. 9.c): la tarifa de los grupos III y IV, la misma para los tres hechos imponibles y sin
  # exigir escritura pública. Dieciséis tramos, del 7,65 % al 34 %, con «En adelante» a partir de
  # 797.555,08 euros. El sexto tramo lleva la amplitud que publica el texto gallego, 7.987,46.
  definition groups_iii_and_iv_scale equals [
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

  # Art. 9: la tarifa se aplica «en función de los grados de parentesco señalados en el artículo
  # 6.dos». Los grupos I y II eligen entre la letra b) y, por la regla final de esa letra, la letra
  # a); los grupos III y IV tienen una única tabla, que no depende de la escritura pública.
  definition applicable_scale equals
    match relationship_group with pattern
    -- GroupI: (if donation_formalized_in_public_deed then donation_scale else general_scale)
    -- GroupII: (if donation_formalized_in_public_deed then donation_scale else general_scale)
    -- GroupIII: groups_iii_and_iv_scale
    -- GroupIV: groups_iii_and_iv_scale

  # Art. 9: la cuota íntegra se obtiene aplicando a la base liquidable la tabla del grupo. El
  # cálculo es el de `Fiscal_math.ProgressiveScale`, que recibe la tabla y la base y devuelve el
  # importe legal ya redondeado al céntimo: no hay ningún intermedio en `money` entre dos
  # operaciones (ADR 003 §3.d).
  definition scale_scope.scale_brackets equals applicable_scale
  definition scale_scope.base_amount equals taxable_base
  definition gross_tax equals scale_scope.scale_gross_tax
```

## 5. Fronteras probadas

Los umbrales del texto son los límites de tramo de las tres tablas, y coinciden con los del backlog
del ticket: `$0`, `$50,000.00`, `$125,000.00`, `$300,000.00`, `$800,000.00` y `$1,600,000.00` en la
letra a); `$0`, `$200,000.00` y `$600,000.00` en la letra b); y `$0`, `$7,993.46` y `$398,777.54` en
la letra c). Cada umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`, más la base `$0` y la base
`$0.01`; en `u = $0` no se evalúa `u - $0.01` porque la base liquidable no puede ser negativa (art. 20
de la Ley 29/1987, que la calcula en el módulo que la reduce).

En los tres puntos de una frontera la cuota es la misma que en el límite exacto, y ese importe es la
columna «Cuota íntegra» del BOE: por debajo, el céntimo que falta se descuenta del tramo inferior y
su producto redondea al mismo céntimo; por arriba, el céntimo que sobra entra en el tramo superior y
el 34 % de un céntimo redondea a cero (`src/core/fiscal_math.catala_en.md` §4).

## 6. Fuera de alcance

- Las reducciones del art. 6, incluida la del apartado dos a la que remite la tarifa: se aplican a la
  base liquidable antes de este *scope*.
- El coeficiente multiplicador del patrimonio preexistente del art. 22 de la Ley 29/1987 y la cuota
  tributaria que resulta de aplicarlo: son de los módulos del coeficiente.
- La escala estatal del art. 21.2 como tarifa aplicable: se aplica en `Isd_state_tariff_and_tax`, y
  aquí solo se cita para contrastar la letra c).
- La deducción de la cuota íntegra por doble imposición y las bonificaciones: no forman parte del
  art. 9.
