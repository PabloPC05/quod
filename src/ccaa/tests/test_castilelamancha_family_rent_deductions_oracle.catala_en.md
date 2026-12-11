> Using CastileLaMancha_family_rent_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CM-07 Deducciones por arrendamiento de vivienda habitual de familias numerosas, monoparentales y personas con discapacidad (arts. 9 ter, 9 quáter y 9 quinquies)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado de Castilla-La Mancha (`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`, norma
`BOE-A-2014-1368`, commit `48d5294f256160c6c3bca73b014a17696f623da0`), arts. 9 ter, 9 quáter y
9 quinquies, con la aritmética escrita al lado de cada caso. No procede de ninguna ejecución y no
se ha leído el módulo del Coder ni sus tests (`AGENTS.md` §5.2): si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket
sin ajustar el caso.

La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/castilla_la_mancha.json`, con huella
`aa3c3f50139bfca832279a3aeca8174f9c2d143898f63f77d18b5fa8ec7597f1`: tres *scopes* —uno por
artículo— con la misma arquitectura (un requisito subjetivo booleano, una puerta de renta con dos
umbrales, el 15 % con tope de 500 euros y el prorrateo final del apartado 4).

## 0. Texto fijado (cita literal)

### Artículo 9 ter — líneas 341–360

```text
###### Artículo 9 ter. Deducción por arrendamiento de vivienda habitual por familias numerosas.

1\. Los contribuyentes que integren una familia numerosa, reconocida como tal de conformidad con lo establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas, podrán deducirse de la cuota íntegra autonómica el 15 por ciento de las cantidades satisfechas por el arrendamiento de la vivienda que constituya o vaya a constituir su residencia habitual en Castilla-La Mancha durante el período impositivo, con un máximo de 500 euros.

2\. Para la aplicación de la deducción será necesario que se cumplan los siguientes requisitos:

a) Que la suma de la base imponible general y la del ahorro del contribuyente menos el mínimo por descendientes no supere la cuantía de 12.500 euros en tributación individual y 25.000 euros en tributación conjunta.

b) Que en la autoliquidación del Impuesto sobre la Renta de las Personas Físicas se consigne el número de identificación fiscal del arrendador de la vivienda.

c) Que a la fecha del devengo del impuesto tenga reconocida la condición de familia numerosa y se esté en posesión del título acreditativo de dicha condición.

3\. El concepto de vivienda habitual será el fijado por la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas vigente a la fecha de devengo del impuesto.

4\. El límite de esta deducción se prorrateará por el número de días en los que permanezca vigente el arrendamiento dentro del periodo impositivo y, además, cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre ellos a partes iguales.

> <small>Se modifica el apartado 1 por el art. 18.3 de la Ley 1/2026, de 26 de marzo. [Ref. BOE-A-2026-23387](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-23387)</small>

> <small>Téngase en cuenta que las deducciones fiscales sobre el Impuesto sobre la Renta de las Personas Físicas se aplicarán a hechos imponibles producidos a partir del periodo impositivo iniciado el 1 de enero de 2025, según establece la disposición final 6 de la citada Ley.</small>
```

### Artículo 9 quáter — líneas 363–382

```text
###### Artículo 9 quáter. Deducción por arrendamiento de vivienda habitual por familias monoparentales.

1\. El padre o la madre que integre una familia monoparental podrá deducirse de la cuota íntegra autonómica el 15 por ciento de las cantidades satisfechas por el arrendamiento de la vivienda que constituya o vaya a constituir su residencia habitual en Castilla-La Mancha durante el período impositivo, con un máximo de 500 euros.

2\. Para la aplicación de la deducción será necesario que se cumplan los siguientes requisitos:

a) Que la suma de la base imponible general y la del ahorro del contribuyente menos el mínimo por descendientes no supere la cuantía de 12.500 euros en tributación individual y 25.000 euros en tributación conjunta.

b) Que en la autoliquidación del Impuesto sobre la Renta de las Personas Físicas se consigne el número de identificación fiscal del arrendador de la vivienda.

3\. El concepto de vivienda habitual será el fijado por la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas vigente a la fecha de devengo del impuesto.

4\. El límite de esta deducción se prorrateará por el número de días en los que permanezca vigente el arrendamiento dentro del periodo impositivo y, además, cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre ellos a partes iguales.

5\. Se aplicarán a esta deducción lo dispuesto en los apartados 2 y 3 del artículo 2 bis, relativos a lo que ha de considerarse familia monoparental.

> <small>Se modifica el apartado 1 por el art. 18.4 de la Ley 1/2026, de 26 de marzo. [Ref. BOE-A-2026-23387](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-23387)</small>

> <small>Téngase en cuenta que las deducciones fiscales sobre el Impuesto sobre la Renta de las Personas Físicas se aplicarán a hechos imponibles producidos a partir del periodo impositivo iniciado el 1 de enero de 2025, según establece la disposición final 6 de la citada Ley.</small>
```

### Artículo 9 quinquies — líneas 385–402

```text
###### Artículo 9 quinquies. Deducción por arrendamiento de vivienda habitual por personas con discapacidad.

1\. Los contribuyentes que tengan un grado de discapacidad acreditado igual o superior al 65 por ciento y tengan derecho a la aplicación el mínimo por discapacidad del contribuyente, previsto en la Ley 35/2006, de 28 de noviembre, podrán deducirse de la cuota íntegra autonómica el 15 por ciento de las cantidades satisfechas por el arrendamiento de la vivienda que constituya o vaya a constituir su residencia habitual en Castilla-La Mancha durante el período impositivo, con un máximo de 500 euros.

2\. Para la aplicación de la deducción será necesario que se cumplan los siguientes requisitos:

a) Que la suma de la base imponible general y la del ahorro del contribuyente menos el mínimo por descendientes no supere la cuantía de 12.500 euros en tributación individual y 25.000 euros en tributación conjunta.

b) Que en la autoliquidación del Impuesto sobre la Renta de las Personas Físicas se consigne el número de identificación fiscal del arrendador de la vivienda.

3\. El concepto de vivienda habitual será el fijado por la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas vigente a la fecha de devengo del impuesto.

4\. El límite de esta deducción se prorrateará por el número de días en los que permanezca vigente el arrendamiento dentro del periodo impositivo y, además, cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre ellos a partes iguales.

> <small>Se modifica el apartado 1 por el art. 18.4 de la Ley 1/2026, de 26 de marzo. [Ref. BOE-A-2026-23387](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-23387)</small>

> <small>Téngase en cuenta que las deducciones fiscales sobre el Impuesto sobre la Renta de las Personas Físicas se aplicarán a hechos imponibles producidos a partir del periodo impositivo iniciado el 1 de enero de 2025, según establece la disposición final 6 de la citada Ley.</small>
```

### Artículo 13.3.f) — línea 679 (incompatibilidad entre las deducciones de estos artículos)

```text
3\. Las siguientes deducciones son incompatibles entre sí:

f) Las previstas en los artículos 9, 9 bis, 9 ter, 9 quáter y 9 quinquies.
```

### Artículo 2 bis.2 y 3 — líneas 149–165 (remisión del art. 9 quáter.5)

```text
2\. A los efectos de esta deducción, y sin perjuicio del concepto legal que pueda establecer la legislación básica estatal, o en su caso, la normativa regional, tendrá la consideración de familia monoparental la formada por la madre o el padre separados legalmente o sin vínculo matrimonial y las hijas e hijos que convivan y dependan económicamente de forma exclusiva de una u otro y que reúnan alguno de los siguientes requisitos:

a) Ser menores de edad, con excepción de quienes, con el consentimiento de los padres, vivan independientes de estos.

b) Ser mayores de edad que tengan establecidas alguna de las medidas de apoyo para el ejercicio de su capacidad jurídica de acuerdo con la legislación civil.

Se entenderá que hay dependencia económica de forma exclusiva, cuando la madre o el padre tenga derecho a la totalidad del mínimo por descendiente previsto en la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, respecto de las hijas e hijos que integran la familia monoparental y no perciba anualidades por alimentos por las hijas e hijos.

3\. A los efectos de esta deducción, en ningún caso se considerará familia monoparental la persona viuda o en situación equiparada que hubiere sido condenada por sentencia firme por la comisión de un delito doloso de homicidio en cualquiera de sus formas, cuando la víctima fuera su cónyuge o ex-cónyuge o persona que hubiera estado ligada a ella por una análoga relación de afectividad.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **«no supere la cuantía de 12.500 euros … y 25.000 euros» → `<=`** (ADR 003 §1.1, fila «no
   supere / no exceda»): **12.500,00 cumple y 12.500,01 no**; **25.000,00 cumple y 25.000,01 no**
   (§3 y §4). La suma es exacta en `money` y no necesita redondeo.
2. **La magnitud de la puerta de renta es `base general + base del ahorro − mínimo por
   descendientes`**, tal como la escribe el art. 9 ter.2.a) (idéntica en 9 quáter.2.a) y
   quinquies.2.a)): el mínimo **resta**, y por eso una familia con 15.000,00 de base y 2.500,00 de
   mínimo por descendientes está exactamente en el umbral y **sí** deduce (§3.5).
3. **Los dos umbrales de renta son excluyentes por modo de declaración.** El precepto dice
   «12.500 euros en tributación individual y 25.000 euros en tributación conjunta»: el de conjunta
   **no** se extiende a la individual (§4.4) y el de individual **no** limita a la conjunta (§4.5).
4. **El 15 por ciento se aplica sobre la base de la deducción en `decimal`, con un solo producto**
   (`0.15 × base`), y la conversión a `money` ocurre una sola vez (ADR 003 §3.c.1 y §3.d.1). No se
   encadena ningún segundo producto sobre `money`.
5. **El tope de 500 euros es un importe de deducción, no una base** (ADR 003 §3.b): se aplica
   **después** del producto con `Money.min`. Leerlo como base del alquiler daría `500 × 15 % = 75,00`
   y el texto dice «con un máximo de 500 euros», que es el importe deducible máximo.
6. **El apartado 4 prorratea el LÍMITE, no la deducción.** El texto es literal: «**El límite** de
   esta deducción se prorrateará por el número de días … y, además, … **el límite** se prorrateará
   entre ellos a partes iguales». Por tanto
   `deducción = max(0, min(0.15 × base, 500 × fracción_días × fracción_declarantes))`, y **no**
   `base × (0.15 × fracción_días × fracción_declarantes)`: la segunda lectura prorratearía también
   el porcentaje, que el precepto no manda prorratear. Los casos §6.1 y §6.2 discriminan las dos
   lecturas con la misma entrada (300,00 de producto frente a 249,32 de límite prorrateado). Queda
   abierto en el cierre JSON porque la primera nota de `rounding_notes` del backlog describe «el
   coeficiente completo (15 % × días / período / declarantes)», que es la segunda lectura.
7. **Fracciones del prorrateo**, en `decimal` y acotadas en `[0, 1]` (ADR 003 §3.e.2 y regla de
   proporciones de la Oleada 2):
   - `fracción_días = lease_days_in_period ÷ max(period_days, 1)`, acotada en `[0, 1]`;
   - `fracción_declarantes = 1 ÷ max(taxpayers_sharing_deduction, 1)`, acotada en `[0, 1]`.

   El límite prorrateado se compone en `decimal` (`500 × fracción_días × fracción_declarantes`) y se
   convierte a `money` **una sola vez** (§6.1 fija que 500 × 182 ÷ 365 = 249,3150684… → 249,32).
8. **Redondeo**: al céntimo más próximo, **mitad alejándose de cero**, en la única conversión a
   `money` (ADR 003 §3.d.1). Ejemplos usados aquí: `1.000,00 × 15 % = 150,00`; `0,01 × 15 % =
   0,0015 → 0,00`; `3.333,29 × 15 % = 499,9935 → 499,99`; `3.333,33 × 15 % = 499,9995 → 500,00`;
   `500 ÷ 365 = 1,3698630… → 1,37`; `500 ÷ 3 = 166,6666… → 166,67`.
9. **Suelo `$0` en la deducción** (ADR 003 §4.1, regla de las deducciones de la Oleada 2): una
   cantidad satisfecha negativa produce un producto negativo y la salida se acota en `$0` (§10.1 y
   §10.2). El suelo se aplica **después** del producto y del tope, no antes.
10. **Los tres requisitos son acumulativos y frenan la deducción en solitario.** Cada caso aísla uno
    —condición subjetiva, puerta de renta o prorrateo— con todo lo demás cumplido, de modo que un
    fallo del importe señala el requisito que se ha movido. No hay cadena de `label`/`exception` en
    estos tres artículos: ninguno excluye a otro dentro de su propio *scope*; la incompatibilidad
    entre ellos es la del art. 13.3.f) y **no** está en la `catala-metadata` (duda del cierre JSON).
11. **Solo se puede afirmar sobre la salida.** En un `#[test]` de Catala el `result` es el registro de
    **salidas** del *scope*, así que las variables `internal` de la metadata congelada
    (`income_after_descendants_allowance`, `income_limit_met`, `day_share`, `sharing_share`,
    `prorated_limit`, `deduction_coefficient`, `taxpayer_requirement_met`) no son afirmables. Cada
    caso comprueba solo la salida del *scope* que prueba.
12. **El grado de discapacidad del 65 % se expresa con el enumerado congelado**
    `Fiscal_types.DisabilityLevel`: `AtLeast65` es «igual o superior al 65 por ciento» (art. 9
    quinquies.1) y `Between33And65` es el tramo inmediatamente inferior (del 33 % a menos del 65 %),
    que **no** alcanza el umbral. No hay campo para un 64,99 % literal, así que la frontera del 65 %
    se fija con los dos valores del enumerado (§9.1–§9.3).
13. **Hechos que acredita el llamador y que la metadata no recibe como entrada** (ADR 003 §4.4): que
    la vivienda sea la habitual del contribuyente y esté en Castilla-La Mancha (arts. 9 ter.3,
    9 quáter.3 y 9 quinquies.3), que se consigne el NIF del arrendador (apartado 2.b de los tres), que
    el contribuyente tenga «derecho a la aplicación del mínimo por discapacidad del contribuyente»
    (art. 9 quinquies.1) y que concurra el concepto de familia monoparental del art. 2 bis.2 y 3
    (remisión del art. 9 quáter.5). Quien invoca el *scope* afirma que concurren; este fichero no
    puede hacerlos fallar.
14. **Este ticket no tiene escala autonómica, ni listas, ni fechas.** Ninguno de los tres *scopes*
    recibe base liquidable ni cuota íntegra autonómica —son deducciones que se restan de la cuota— y
    por eso este fichero **no contiene casos de tramos de escala ni de la columna «cuota íntegra» del
    cuadro del BOE**: esas fronteras son de `W2-CM-01` (escala) y `W2-CM-14` (cuota). Tampoco hay
    entradas de tipo lista ni de tipo fecha, así que las clases `empty_and_singleton_list` y
    `boundary_dates` no tienen evidencia posible aquí; el ticket declara solo `negative_money` y
    `zero_divisor` y ambas se cubren en §10. La evidencia de año bisiesto se aporta como **período de
    366 días** (§6.8), que es la única forma en que este *scope* puede ver un 29 de febrero.
15. **Valores canónicos de las entradas no protagonistas**, para no repetirlos en cada caso:
    - `CastileLaManchaLargeFamilyRentDeduction`: `rent_deduction_base` `$1,000.00`,
      `large_family_title` `true`, `general_tax_base` `$10,000.00`, `savings_tax_base` `$2,000.00`
      (suma 12.000,00, por debajo del umbral individual), `descendants_allowance` `$0.00`,
      `filing_mode` `Individual`, `lease_days_in_period` `365`, `period_days` `365`,
      `taxpayers_sharing_deduction` `1` → `150,00`.
    - `CastileLaManchaSingleParentRentDeduction`: lo mismo con `single_parent_family` `true`.
    - `CastileLaManchaDisabledTenantRentDeduction`: lo mismo con `taxpayer_disability_level`
      `AtLeast65`.

    Cada caso escribe **todas** las entradas de su *scope*: las únicas que se mueven respecto de esta
    base son las que el caso nombra.

## 2. Aritmética a mano

### 2.1 La fórmula de los tres *scopes*

```
renta      ≡ general_tax_base + savings_tax_base − descendants_allowance        (money, exacta)
renta_ok   ≡ renta <= 12.500,00 (Individual) | 25.000,00 (Joint)                (art. …2.a)
requisito  ≡ large_family_title | single_parent_family | (disability_level = AtLeast65)

producto   ≡ 0,15 × rent_deduction_base                                        (decimal, un producto)
días       ≡ clamp[0,1] ( lease_days_in_period ÷ max(period_days, 1) )
declarantes≡ clamp[0,1] ( 1 ÷ max(taxpayers_sharing_deduction, 1) )
límite     ≡ 500 × días × declarantes                                          (decimal → money, una vez)
deducción  ≡ if requisito and renta_ok then max(0, min(producto, límite)) else 0
```

### 2.2 El porcentaje del 15 % y el tope de 500 euros

| Base satisfecha | `0,15 × base` | Tope | Esperado | Caso |
| ---: | ---: | ---: | ---: | :--- |
| `$0.00` | 0,00 | 500,00 | `$0.00` | §5.3 |
| `$0.01` | 0,0015 → 0,00 | 500,00 | `$0.00` | §5.4 |
| `$1,000.00` | 150,00 | 500,00 | `$150.00` | §5.1 |
| `$2,000.00` | 300,00 | 500,00 | `$300.00` | §5.2 |
| `$3,300.00` | 495,00 | 500,00 | `$495.00` | §5.5 |
| `$3,333.29` | 499,9935 → 499,99 | 500,00 | `$499.99` | §5.6 |
| `$3,333.33` | 499,9995 → 500,00 | 500,00 | `$500.00` | §5.7 |
| `$3,333.34` | 500,001 → 500,00 | 500,00 | `$500.00` | §5.8 |
| `$3,400.00` | 510,00 | 500,00 | `$500.00` (tope) | §5.9 |
| `$5,000.00` | 750,00 | 500,00 | `$500.00` (tope) | §5.10 |

El tope de 500 euros no se alcanza «en un céntimo de base»: `0,15 × base = 500` exige
`base = 3.333,333…`, que no existe en `money`. Por eso la frontera del tope se fija en el **producto**
(499,99 · 500,00 · por encima) y no en la base, y la fila `$3,333.34` documenta que por encima del
corte el resultado sigue siendo 500,00 porque el tope muerde igual.

### 2.3 El prorrateo del apartado 4

| Caso | Días | Período | Declarantes | Fracción | Límite (`500 × fr.`) | Producto | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| §6.1 | 182 | 365 | 1 | 0,4986301369… | 249,3150684… → `$249.32` | 300,00 | `$249.32` (tope) |
| §6.2 | 182 | 365 | 1 | 0,4986301369… | `$249.32` | 150,00 | `$150.00` (producto) |
| §6.3 | 100 | 200 | 1 | 0,5 | `$250.00` | 300,00 | `$250.00` |
| §6.4 | 365 | 365 | 2 | 1 × 0,5 | `$250.00` | 300,00 | `$250.00` |
| §6.5 | 365 | 365 | 3 | 1 × 0,3333… | 166,6666… → `$166.67` | 300,00 | `$166.67` |
| §6.6 | 182 | 365 | 2 | 0,49863… × 0,5 | 124,6575342… → `$124.66` | 300,00 | `$124.66` |
| §6.7 | 1 | 365 | 1 | 0,0027397… | 1,3698630… → `$1.37` | 150,00 | `$1.37` |
| §6.8 | 183 | 366 | 1 | 0,5 | `$250.00` | 750,00 | `$250.00` |
| §6.9 | 366 | 366 | 1 | 1 | `$500.00` | 300,00 | `$300.00` |
| §6.10 | 400 | 365 | 1 | 1,0958… → acotada a 1 | `$500.00` | 750,00 | `$500.00` |

### 2.4 Las fronteras de renta (base general + base del ahorro − mínimo por descendientes)

| Umbral | Modo | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- | :--- |
| `$12,500.00` | Individual | 12.499,99 → deduce 150,00 | 12.500,00 → deduce 150,00 | 12.500,01 → `$0.00` |
| `$25,000.00` | Joint | 24.999,99 → deduce 150,00 | 25.000,00 → deduce 150,00 | 25.000,01 → `$0.00` |

## 3. Artículo 9 ter — la puerta de renta en tributación individual (`$12,500.00`)

Canónico de todos los casos de esta sección: `$1,000.00` de base satisfecha
(`15 % × 1.000,00 = 150,00`), año completo, un solo declarante, `large_family_title` `true`.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Individual_12499_99:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Individual_12499_99:
  # u - 0,01 del umbral individual: 12.499,99 + 0,00 − 0,00 = 12.499,99 <= 12.500,00.
  # Deduce: 15 % × 1.000,00 = 150,00 (muy por debajo del tope de 500,00).
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Individual_12500_00:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Individual_12500_00:
  # u del umbral individual: 12.500,00 + 0,00 − 0,00 = 12.500,00. El precepto excluye solo si la
  # cuantía «supere» 12.500, de modo que el valor exacto sigue deduciendo: 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Individual_12500_01:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Individual_12500_01:
  # u + 0,01 del umbral individual: 12.500,01 supera la cuantía y la deducción es 0,00 aunque la
  # familia numerosa y el alquiler sean los mismos del caso anterior.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Individual_Zero:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Individual_Zero:
  # Punto inferior del umbral: 0,00 + 0,00 − 0,00 = 0,00, holgadamente por debajo de 12.500,00.
  # Deduce 150,00: la puerta de renta no introduce un mínimo.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Descendants_At_12500:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Descendants_At_12500:
  # El mínimo por descendientes RESTA del art. 9 ter.2.a): 15.000,00 + 0,00 − 2.500,00 = 12.500,00,
  # exactamente en el umbral individual. Deduce 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $2,500.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Descendants_12500_Plus:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Descendants_12500_Plus:
  # Un céntimo menos de mínimo por descendientes deja la cuantía en 12.500,01 y la deducción en
  # 0,00: prueba que el mínimo se resta y que la frontera está donde el texto la pone.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $2,499.99
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

## 4. Artículo 9 ter — la puerta de renta en tributación conjunta (`$25,000.00`) y la exclusividad de los dos umbrales

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Joint_24999_99:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Joint_24999_99:
  # u - 0,01 del umbral de conjunta: 24.999,99 + 0,00 − 0,00 = 24.999,99 <= 25.000,00.
  # Deduce 150,00 (esta renta supera en mucho el umbral individual: solo vale en conjunta).
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Joint_25000_00:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Joint_25000_00:
  # u del umbral de conjunta: 25.000,00 + 0,00 − 0,00 = 25.000,00, que no «supera» la cuantía.
  # Deduce 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Joint_25000_01:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Joint_25000_01:
  # u + 0,01 del umbral de conjunta: 25.000,01 supera la cuantía y la deducción es 0,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Individual_Over_Individual:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Individual_Over_Individual:
  # Los dos umbrales son excluyentes por modo de declaración: 20.000,00 está por debajo de 25.000,00
  # pero muy por encima de 12.500,00, y en tributación individual la deducción es 0,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Joint_Under_Individual:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Joint_Under_Individual:
  # El umbral individual no limita a la conjunta: 12.500,01 supera el de individual pero no el de
  # conjunta, así que en tributación conjunta deduce 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Joint_Descendants_At_25000:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Income_Joint_Descendants_At_25000:
  # Mínimo por descendientes en conjunta: 27.500,00 + 0,00 − 2.500,00 = 25.000,00, exactamente en
  # el umbral de conjunta. Deduce 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $27,500.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $2,500.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

## 5. Artículo 9 ter — el 15 por ciento y el tope de 500 euros

Canónico: familia numerosa con título, renta 12.000,00 (holgada), año completo, un declarante.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Rate_15_Base_1000:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Rate_15_Base_1000:
  # El 15 por ciento del art. 9 ter.1 sobre 1.000,00: 0,15 × 1.000,00 = 150,00, sin que el tope
  # muerda. Es el caso canónico de todas las secciones anteriores.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Rate_15_Base_2000:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Rate_15_Base_2000:
  # El porcentaje escala con la base: 0,15 × 2.000,00 = 300,00 (el doble de 150,00, no otro
  # porcentaje), todavía por debajo de 500,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Base_Zero:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Base_Zero:
  # $0 en $0: base satisfecha 0,00 → 0,15 × 0,00 = 0,00.
  definition result.rent_deduction_base equals $0.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Base_One_Cent:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Base_One_Cent:
  # $0 en $0,01: 0,15 × 0,01 = 0,0015 → 0,00 al céntimo más próximo (mitad alejándose de cero,
  # ADR 003 §3.d.1). No hay un mínimo de deducción en el precepto.
  definition result.rent_deduction_base equals $0.01
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Cap_Under_3300:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Cap_Under_3300:
  # Todavía sin tope: 0,15 × 3.300,00 = 495,00 < 500,00.
  definition result.rent_deduction_base equals $3,300.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $495.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Cap_Just_Under_833329:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Cap_Just_Under_833329:
  # Un céntimo de producto por debajo del tope: 0,15 × 3.333,29 = 499,9935 → 499,99 (el tope de
  # 500,00 no muerde; la diferencia de un céntimo se ve en la salida).
  definition result.rent_deduction_base equals $3,333.29
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $499.99
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Cap_At_833333:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Cap_At_833333:
  # El producto toca el tope: 0,15 × 3.333,33 = 499,9995 → 500,00, que es exactamente el máximo
  # legal del art. 9 ter.1.
  definition result.rent_deduction_base equals $3,333.33
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Cap_Over_833334:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Cap_Over_833334:
  # Un céntimo por encima del corte: 0,15 × 3.333,34 = 500,001 → el tope lo recorta a 500,00 y no
  # se redondea a 500,00 «por casualidad»: el resultado es el tope aplicado.
  definition result.rent_deduction_base equals $3,333.34
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Cap_Discriminates_3400:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Cap_Discriminates_3400:
  # El tope muerde de verdad: 0,15 × 3.400,00 = 510,00, y sin el «máximo de 500 euros» la deducción
  # sería 510,00. Se esperan 500,00.
  definition result.rent_deduction_base equals $3,400.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Cap_5000:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Cap_5000:
  # Muy por encima del corte: 0,15 × 5.000,00 = 750,00 → 500,00. El tope es absoluto, no un
  # porcentaje de la base.
  definition result.rent_deduction_base equals $5,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $500.00
```

## 6. Artículo 9 ter — el prorrateo del límite (apartado 4)

Todos los casos de esta sección llevan la puerta de renta holgada (12.000,00) y el título de familia
numerosa, de modo que lo único que mueve el importe es el prorrateo. La base se elige para que el
producto (15 %) quede a un lado u otro del límite prorrateado y se vea cuál de los dos manda.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Days_182_of_365_Limit_Binds:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Days_182_of_365_Limit_Binds:
  # Medio año de arrendamiento: límite 500 × 182 ÷ 365 = 249,3150684… → 249,32. Producto
  # 0,15 × 2.000,00 = 300,00. Manda el límite prorrateado: 249,32 (no 300,00, ni 249,31).
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $249.32
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Days_182_of_365_Product_Binds:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Days_182_of_365_Product_Binds:
  # Mismo prorrateo (límite 249,32) con base de 1.000,00: el producto 150,00 es el menor y NO se
  # prorratea. Si el módulo prorrateara la deducción daría 74,79 (150,00 × 182 ÷ 365), no 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Days_100_of_200:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Days_100_of_200:
  # Fracción exacta de la mitad: 500 × 100 ÷ 200 = 250,00, sin redondeo de por medio. Producto
  # 300,00 → manda el límite: 250,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 100
  definition result.period_days equals 200
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Sharing_Two_Taxpayers:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Sharing_Two_Taxpayers:
  # Dos declarantes con derecho por la misma vivienda: el límite se prorratea «a partes iguales»,
  # 500 ÷ 2 = 250,00. Producto 300,00 → 250,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Sharing_Three_Taxpayers:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Sharing_Three_Taxpayers:
  # Tres declarantes: 500 ÷ 3 = 166,6666… → 166,67 (redondeo al céntimo, mitad alejándose de cero,
  # una sola conversión a money). Producto 300,00 → 166,67.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_rent_deduction = $166.67
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Days_And_Sharing_Combined:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Days_And_Sharing_Combined:
  # Los dos prorrateos del apartado 4 se acumulan: 500 × 182 ÷ 365 ÷ 2 = 124,6575342… → 124,66.
  # Producto 300,00 → 124,66. Ni 249,32 (solo días) ni 250,00 (solo declarantes).
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_rent_deduction = $124.66
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Days_One_of_365:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Days_One_of_365:
  # Un solo día de arrendamiento: 500 × 1 ÷ 365 = 1,3698630… → 1,37. Producto 150,00 → 1,37.
  # Es el límite inferior del prorrateo por días con un día.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 1
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $1.37
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Leap_Year_183_of_366:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Leap_Year_183_of_366:
  # Período impositivo de 366 días (año bisiesto: 2024, 2028) con medio año de arrendamiento:
  # 500 × 183 ÷ 366 = 250,00. Producto 0,15 × 5.000,00 = 750,00 → manda el límite: 250,00.
  # Es la evidencia de 29 de febrero que este scope admite (§1.14).
  definition result.rent_deduction_base equals $5,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 183
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Leap_Year_Full_366_of_366:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Leap_Year_Full_366_of_366:
  # Año bisiesto completo: la fracción de días es 366 ÷ 366 = 1 y el límite es el de la ley,
  # 500,00. Producto 300,00 → 300,00. Un período de 365 días habría dado el mismo importe, y esa
  # es la comprobación: el año bisiesto no cambia el tope cuando el arrendamiento dura todo el año.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 366
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Lease_Longer_Than_Period:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Lease_Longer_Than_Period:
  # Dato del llamador fuera de dominio (400 días de arrendamiento en un período de 365): la
  # fracción se acota en 1 (ADR 003 §3.e.2), el límite es 500,00 y el producto 750,00 se recorta a
  # 500,00. Sin la cota, el límite sería 547,95 y el tope legal se superaría.
  definition result.rent_deduction_base equals $5,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 400
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $500.00
```

## 7. Artículo 9 ter — el título de familia numerosa (apartado 2.c)

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Title_False:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Title_False:
  # Sin título acreditativo de familia numerosa (art. 9 ter.2.c) no hay deducción, aunque la renta
  # esté holgada y el alquiler sea el canónico: 0,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Title_False_And_Cap:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Title_False_And_Cap:
  # Sin título, ni siquiera un alquiler que llegaría al tope (0,15 × 5.000,00 = 750,00) produce
  # deducción: el requisito subjetivo manda sobre el importe. 0,00.
  definition result.rent_deduction_base equals $5,000.00
  definition result.large_family_title equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

## 8. Artículo 9 quáter — familia monoparental (15 %, 500 euros, puerta de renta y prorrateo)

El artículo repite la estructura del 9 ter (apartados 1, 2.a) y 4 idénticos) y añade en su apartado 5
la remisión al art. 2 bis.2 y 3 para el concepto de familia monoparental, que la metadata congelada
recibe como el booleano `single_parent_family` (hecho que acredita el llamador, §1.13).

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Individual_12499_99:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Individual_12499_99:
  # u - 0,01 del umbral individual del art. 9 quáter.2.a): 12.499,99 <= 12.500,00 → 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Individual_12500_00:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Individual_12500_00:
  # u del umbral individual: 12.500,00 exactos siguen deduciendo 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Individual_12500_01:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Individual_12500_01:
  # u + 0,01: 12.500,01 supera el umbral individual → 0,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Individual_Zero:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Individual_Zero:
  # Punto inferior: 0,00 de base imponible con mínimo por descendientes 0,00 → 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Joint_24999_99:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Joint_24999_99:
  # u - 0,01 del umbral de conjunta: 24.999,99 → 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Joint_25000_00:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Joint_25000_00:
  # u del umbral de conjunta: 25.000,00 → 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Joint_25000_01:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Income_Joint_25000_01:
  # u + 0,01 del umbral de conjunta: 25.000,01 → 0,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Single_Parent_False:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Single_Parent_False:
  # Sin familia monoparental (art. 9 quáter.1 y remisión del .5) no hay deducción: 0,00 con el
  # alquiler canónico y la renta holgada.
  definition result.rent_deduction_base equals $1,000.00
  definition result.single_parent_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Rate_15_Base_2000:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Rate_15_Base_2000:
  # 15 % del art. 9 quáter.1: 0,15 × 2.000,00 = 300,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Cap_Discriminates_3400:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Cap_Discriminates_3400:
  # Tope de 500 euros del art. 9 quáter.1: 0,15 × 3.400,00 = 510,00 → 500,00.
  definition result.rent_deduction_base equals $3,400.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Cap_Just_Over_833334:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Cap_Just_Over_833334:
  # Frontera del tope por arriba: 0,15 × 3.333,34 = 500,001 → 500,00.
  definition result.rent_deduction_base equals $3,333.34
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Prorate_Days_And_Sharing:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quater_Prorate_Days_And_Sharing:
  # Prorrateo del art. 9 quáter.4 con los dos factores: 500 × 182 ÷ 365 ÷ 2 = 124,6575… → 124,66.
  # Producto 0,15 × 2.000,00 = 300,00 → manda el límite: 124,66.
  definition result.rent_deduction_base equals $2,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.single_parent_rent_deduction = $124.66
```

## 9. Artículo 9 quinquies — discapacidad del contribuyente del 65 % o más

El umbral del 65 % se prueba con el enumerado `Fiscal_types.DisabilityLevel` (§1.12): `AtLeast65`
alcanza el requisito y `Between33And65`, que es el tramo inmediatamente inferior, no. El requisito
del «derecho a la aplicación del mínimo por discapacidad del contribuyente» es un hecho que acredita
el llamador (§1.13).

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Disability_None:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Disability_None:
  # Sin grado de discapacidad acreditado no hay derecho a la deducción del art. 9 quinquies.1: 0,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Disability_Between33And65:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Disability_Between33And65:
  # u - 0,01 del umbral del 65 %: el tramo entre el 33 % y por debajo del 65 % no alcanza el «igual
  # o superior al 65 por ciento» del art. 9 quinquies.1. Deducción 0,00 (un 33 % acreditable no
  # basta).
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Disability_AtLeast65:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Disability_AtLeast65:
  # u del umbral del 65 %: grado acreditado igual o superior al 65 % → 15 % × 1.000,00 = 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Income_Individual_12499_99:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Income_Individual_12499_99:
  # u - 0,01 del umbral individual del art. 9 quinquies.2.a): 12.499,99 → 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Income_Individual_12500_00:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Income_Individual_12500_00:
  # u del umbral individual con el mínimo por descendientes restando: 15.000,00 − 2.500,00 =
  # 12.500,00 → 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $2,500.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Income_Individual_12500_01:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Income_Individual_12500_01:
  # u + 0,01 del umbral individual: 12.500,01 → 0,00 aunque el grado sea AtLeast65.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Income_Joint_24999_99:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Income_Joint_24999_99:
  # u - 0,01 del umbral de conjunta: 24.999,99 → 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Income_Joint_25000_00:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Income_Joint_25000_00:
  # u del umbral de conjunta: 25.000,00 → 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Income_Joint_25000_01:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Income_Joint_25000_01:
  # u + 0,01 del umbral de conjunta: 25.000,01 → 0,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Rate_15_Base_2000:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Rate_15_Base_2000:
  # 15 % del art. 9 quinquies.1: 0,15 × 2.000,00 = 300,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Cap_Discriminates_3400:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Cap_Discriminates_3400:
  # Tope de 500 euros del art. 9 quinquies.1: 0,15 × 3.400,00 = 510,00 → 500,00.
  definition result.rent_deduction_base equals $3,400.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Cap_Just_Under_833329:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Cap_Just_Under_833329:
  # Justo por debajo del tope: 0,15 × 3.333,29 = 499,9935 → 499,99.
  definition result.rent_deduction_base equals $3,333.29
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $499.99
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Prorate_182_of_365:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Prorate_182_of_365:
  # Prorrateo del art. 9 quinquies.4: 500 × 182 ÷ 365 = 249,3150… → 249,32. Producto 300,00 →
  # manda el límite: 249,32.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $249.32
```

## 10. Clases de entrada declaradas: `negative_money` y `zero_divisor`

### 10.1 `negative_money` — importes negativos literales

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Negative_Base:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Negative_Base:
  # Cantidad satisfecha negativa (dato de llamador fuera de dominio): 0,15 × (−1.000,00) = −150,00 y
  # el suelo de la deducción lo lleva a 0,00 (ADR 003 §4.1, regla de las deducciones).
  definition result.rent_deduction_base equals -$1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Negative_Base_Large:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Negative_Base_Large:
  # Un negativo grande tampoco produce un importe negativo ni se come el tope: −750,00 → 0,00.
  definition result.rent_deduction_base equals -$5,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Negative_Savings_Base:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Negative_Savings_Base:
  # La base del ahorro es un dato del llamador y puede ser negativa: 13.000,00 + (−1.000,00) − 0,00
  # = 12.000,00 <= 12.500,00, de modo que la deducción canónica se aplica: 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $13,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Negative_General_Base:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Negative_General_Base:
  # Base imponible general negativa (pérdidas): −3.000,00 + 0,00 − 0,00 = −3.000,00, que está por
  # debajo del umbral. La puerta de renta no se cierra por el signo: deduce 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals -$3,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Negative_Base:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Quinquies_Negative_Base:
  # Misma evidencia en el tercer scope: cantidad satisfecha negativa → 0,00, no un importe que
  # reste cuota.
  definition result.rent_deduction_base equals -$2,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $0.00
```

### 10.2 `zero_divisor` — los tres divisores del prorrateo a cero

Los tres campos del prorrateo son `lease_days_in_period` (numerador: su cero anula la fracción),
`period_days` (denominador de la fracción de días) y `taxpayers_sharing_deduction` (denominador de la
fracción de declarantes). El blindaje es `max(n, 1)` y la cota `[0, 1]` de la fracción (ADR 003
§3.e.2): ningún caso puede dividir por cero.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Zero_Lease_Days:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Zero_Lease_Days:
  # Cero días de vigencia del arrendamiento: la fracción de días es 0 y el límite prorrateado
  # 500 × 0 = 0,00. El producto 150,00 se recorta a 0,00 (no hay arrendamiento que deducir).
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 0
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Zero_Period_Days:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Zero_Period_Days:
  # Período impositivo de 0 días (dato imposible del llamador): el divisor se blinda con
  # max(period_days, 1) y la fracción se acota en 1, de modo que el límite es el legal, 500,00, y
  # la deducción el producto sin tocar: 150,00. Lo que no puede pasar es dividir por cero.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Zero_Taxpayers_Sharing:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Zero_Taxpayers_Sharing:
  # Cero declarantes con derecho: el divisor se blinda con max(taxpayers_sharing_deduction, 1) y la
  # fracción de declarantes es 1, así que el límite es 500,00 y la deducción 150,00. Un cero aquí no
  # puede repartir el límite en infinito ni lanzar un error.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Zero_Base_And_Zero_Days:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM07_Ter_Zero_Base_And_Zero_Days:
  # Los dos ceros a la vez (base 0,00 y cero días de arrendamiento): 0,15 × 0,00 = 0,00 y límite
  # 0,00. La deducción es 0,00 y no hay ningún cociente prohibido.
  definition result.rent_deduction_base equals $0.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 0
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

## 11. Índice de casos y valores esperados

| # | Caso | Entrada que se mueve | Esperado | Cálculo a mano |
| :--- | :--- | :--- | ---: | :--- |
| §3.1 | `Ter_Income_Individual_12499_99` | renta 12.499,99 | `$150.00` | 0,15 × 1.000,00 |
| §3.2 | `Ter_Income_Individual_12500_00` | renta 12.500,00 | `$150.00` | 0,15 × 1.000,00 |
| §3.3 | `Ter_Income_Individual_12500_01` | renta 12.500,01 | `$0.00` | puerta cerrada |
| §3.4 | `Ter_Income_Individual_Zero` | renta 0,00 | `$150.00` | 0,15 × 1.000,00 |
| §3.5 | `Ter_Income_Descendants_At_12500` | 15.000,00 − 2.500,00 | `$150.00` | 12.500,00 ≤ 12.500,00 |
| §3.6 | `Ter_Income_Descendants_12500_Plus` | 15.000,00 − 2.499,99 | `$0.00` | 12.500,01 > 12.500,00 |
| §4.1 | `Ter_Income_Joint_24999_99` | renta 24.999,99 (Joint) | `$150.00` | 0,15 × 1.000,00 |
| §4.2 | `Ter_Income_Joint_25000_00` | renta 25.000,00 (Joint) | `$150.00` | 25.000,00 ≤ 25.000,00 |
| §4.3 | `Ter_Income_Joint_25000_01` | renta 25.000,01 (Joint) | `$0.00` | puerta cerrada |
| §4.4 | `Ter_Income_Individual_Over_Individual` | renta 20.000,00 (Individual) | `$0.00` | el umbral de conjunta no ayuda |
| §4.5 | `Ter_Income_Joint_Under_Individual` | renta 12.500,01 (Joint) | `$150.00` | el umbral individual no limita |
| §4.6 | `Ter_Income_Joint_Descendants_At_25000` | 27.500,00 − 2.500,00 (Joint) | `$150.00` | 25.000,00 ≤ 25.000,00 |
| §5.1 | `Ter_Rate_15_Base_1000` | base 1.000,00 | `$150.00` | 0,15 × 1.000,00 |
| §5.2 | `Ter_Rate_15_Base_2000` | base 2.000,00 | `$300.00` | 0,15 × 2.000,00 |
| §5.3 | `Ter_Base_Zero` | base 0,00 | `$0.00` | 0,15 × 0,00 |
| §5.4 | `Ter_Base_One_Cent` | base 0,01 | `$0.00` | 0,0015 → 0,00 |
| §5.5 | `Ter_Cap_Under_3300` | base 3.300,00 | `$495.00` | 0,15 × 3.300,00 |
| §5.6 | `Ter_Cap_Just_Under_833329` | base 3.333,29 | `$499.99` | 499,9935 → 499,99 |
| §5.7 | `Ter_Cap_At_833333` | base 3.333,33 | `$500.00` | 499,9995 → 500,00 |
| §5.8 | `Ter_Cap_Over_833334` | base 3.333,34 | `$500.00` | 500,001 → tope 500,00 |
| §5.9 | `Ter_Cap_Discriminates_3400` | base 3.400,00 | `$500.00` | 510,00 → tope |
| §5.10 | `Ter_Cap_5000` | base 5.000,00 | `$500.00` | 750,00 → tope |
| §6.1 | `Ter_Days_182_of_365_Limit_Binds` | 182/365, base 2.000,00 | `$249.32` | 500 × 182 ÷ 365 = 249,3150… |
| §6.2 | `Ter_Days_182_of_365_Product_Binds` | 182/365, base 1.000,00 | `$150.00` | 150,00 < 249,32 |
| §6.3 | `Ter_Days_100_of_200` | 100/200, base 2.000,00 | `$250.00` | 500 × 0,5 |
| §6.4 | `Ter_Sharing_Two_Taxpayers` | 2 declarantes, base 2.000,00 | `$250.00` | 500 ÷ 2 |
| §6.5 | `Ter_Sharing_Three_Taxpayers` | 3 declarantes, base 2.000,00 | `$166.67` | 166,6666… → 166,67 |
| §6.6 | `Ter_Days_And_Sharing_Combined` | 182/365 y 2 declarantes | `$124.66` | 500 × 182 ÷ 365 ÷ 2 = 124,6575… |
| §6.7 | `Ter_Days_One_of_365` | 1/365, base 1.000,00 | `$1.37` | 500 ÷ 365 = 1,3698… |
| §6.8 | `Ter_Leap_Year_183_of_366` | 183/366, base 5.000,00 | `$250.00` | 500 × 0,5 |
| §6.9 | `Ter_Leap_Year_Full_366_of_366` | 366/366, base 2.000,00 | `$300.00` | 500 × 1; producto 300,00 |
| §6.10 | `Ter_Lease_Longer_Than_Period` | 400/365, base 5.000,00 | `$500.00` | fracción acotada a 1 |
| §7.1 | `Ter_Title_False` | título `false` | `$0.00` | requisito subjetivo |
| §7.2 | `Ter_Title_False_And_Cap` | título `false`, base 5.000,00 | `$0.00` | el requisito manda sobre el tope |
| §8.1 | `Quater_Income_Individual_12499_99` | renta 12.499,99 | `$150.00` | 0,15 × 1.000,00 |
| §8.2 | `Quater_Income_Individual_12500_00` | renta 12.500,00 | `$150.00` | 12.500,00 ≤ 12.500,00 |
| §8.3 | `Quater_Income_Individual_12500_01` | renta 12.500,01 | `$0.00` | puerta cerrada |
| §8.4 | `Quater_Income_Individual_Zero` | renta 0,00 | `$150.00` | 0,15 × 1.000,00 |
| §8.5 | `Quater_Income_Joint_24999_99` | renta 24.999,99 (Joint) | `$150.00` | 0,15 × 1.000,00 |
| §8.6 | `Quater_Income_Joint_25000_00` | renta 25.000,00 (Joint) | `$150.00` | 25.000,00 ≤ 25.000,00 |
| §8.7 | `Quater_Income_Joint_25000_01` | renta 25.000,01 (Joint) | `$0.00` | puerta cerrada |
| §8.8 | `Quater_Single_Parent_False` | monoparental `false` | `$0.00` | requisito subjetivo |
| §8.9 | `Quater_Rate_15_Base_2000` | base 2.000,00 | `$300.00` | 0,15 × 2.000,00 |
| §8.10 | `Quater_Cap_Discriminates_3400` | base 3.400,00 | `$500.00` | 510,00 → tope |
| §8.11 | `Quater_Cap_Just_Over_833334` | base 3.333,34 | `$500.00` | 500,001 → tope |
| §8.12 | `Quater_Prorate_Days_And_Sharing` | 182/365 y 2 declarantes | `$124.66` | 500 × 182 ÷ 365 ÷ 2 |
| §9.1 | `Quinquies_Disability_None` | grado `None` | `$0.00` | sin grado acreditado |
| §9.2 | `Quinquies_Disability_Between33And65` | grado `Between33And65` | `$0.00` | por debajo del 65 % |
| §9.3 | `Quinquies_Disability_AtLeast65` | grado `AtLeast65` | `$150.00` | 0,15 × 1.000,00 |
| §9.4 | `Quinquies_Income_Individual_12499_99` | renta 12.499,99 | `$150.00` | 0,15 × 1.000,00 |
| §9.5 | `Quinquies_Income_Individual_12500_00` | 15.000,00 − 2.500,00 | `$150.00` | 12.500,00 ≤ 12.500,00 |
| §9.6 | `Quinquies_Income_Individual_12500_01` | renta 12.500,01 | `$0.00` | puerta cerrada |
| §9.7 | `Quinquies_Income_Joint_24999_99` | renta 24.999,99 (Joint) | `$150.00` | 24.999,99 ≤ 25.000,00 |
| §9.8 | `Quinquies_Income_Joint_25000_00` | renta 25.000,00 (Joint) | `$150.00` | 25.000,00 ≤ 25.000,00 |
| §9.9 | `Quinquies_Income_Joint_25000_01` | renta 25.000,01 (Joint) | `$0.00` | puerta cerrada |
| §9.10 | `Quinquies_Rate_15_Base_2000` | base 2.000,00 | `$300.00` | 0,15 × 2.000,00 |
| §9.11 | `Quinquies_Cap_Discriminates_3400` | base 3.400,00 | `$500.00` | 510,00 → tope |
| §9.12 | `Quinquies_Cap_Just_Under_833329` | base 3.333,29 | `$499.99` | 499,9935 → 499,99 |
| §9.13 | `Quinquies_Prorate_182_of_365` | 182/365, base 2.000,00 | `$249.32` | 500 × 182 ÷ 365 |
| §10.1 | `Ter_Negative_Base` | base −1.000,00 | `$0.00` | suelo tras producto −150,00 |
| §10.2 | `Ter_Negative_Base_Large` | base −5.000,00 | `$0.00` | suelo tras producto −750,00 |
| §10.3 | `Ter_Negative_Savings_Base` | ahorro −1.000,00 | `$150.00` | renta 12.000,00 |
| §10.4 | `Ter_Negative_General_Base` | general −3.000,00 | `$150.00` | renta −3.000,00 |
| §10.5 | `Quinquies_Negative_Base` | base −2.000,00 | `$0.00` | suelo |
| §10.6 | `Ter_Zero_Lease_Days` | días de arrendamiento 0 | `$0.00` | límite 500 × 0 |
| §10.7 | `Ter_Zero_Period_Days` | período 0 | `$150.00` | max(0, 1) = 1, fracción 1 |
| §10.8 | `Ter_Zero_Taxpayers_Sharing` | declarantes 0 | `$150.00` | max(0, 1) = 1, fracción 1 |
| §10.9 | `Ter_Zero_Base_And_Zero_Days` | base 0,00 y días 0 | `$0.00` | 0,15 × 0,00 y límite 0,00 |
