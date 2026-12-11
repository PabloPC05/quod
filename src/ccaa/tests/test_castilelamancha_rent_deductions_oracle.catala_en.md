> Using CastileLaMancha_rent_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CM-06 Deducción por arrendamiento de vivienda habitual de menores de 36 años (art. 9) y vinculado a dación en pago (art. 9 bis)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md` (BOE-A-2014-1368, commit
`48d5294f256160c6c3bca73b014a17696f623da0`), artículo **9** (líneas 291-318) y artículo **9 bis**
(líneas 321-338). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/castilla_la_mancha.json`, con huella
`735235cf2962da7c4a5bda644e3c7e4e4a1dc828bf517c3e40953b0020d495aa`.

No hacen falta aquí ni la escala autonómica del art. 13 bis ni el art. 12 bis: las dos deducciones de
este ticket son un porcentaje de las cantidades satisfechas con un tope fijo, y no reciben ninguna
cuota íntegra. El ADR 007 §9 (residencia habitual en zonas rurales, art. 12 bis) resuelve otro
artículo y no introduce ni un `input` ni un supuesto en estos dos *scopes*.

## 0. Texto fijado (cita literal)

### Artículo 9 (líneas 291-318)

```text
###### Artículo 9. Deducción por arrendamiento de vivienda habitual por menores de 36 años.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica el 15 por ciento de las cantidades satisfechas por el arrendamiento de la vivienda que constituya o vaya a constituir su residencia habitual en Castilla-La Mancha durante el período impositivo, con un máximo de 500 euros.

2\. La anterior deducción podrá llegar hasta el 20 por ciento de las cantidades satisfechas por el arrendamiento de la vivienda que constituya o vaya a constituir su residencia habitual durante el período impositivo, con un máximo de 612 euros, en los siguientes supuestos:

a) Cuando el contribuyente tenga su domicilio habitual en un municipio de Castilla-La Mancha de hasta 2.500 habitantes.

b) Cuando el contribuyente tenga su domicilio habitual en un municipio de Castilla-La Mancha con población superior a 2.500 habitantes y hasta 10.000 habitantes, que se encuentre a una distancia mayor de 30 kilómetros de un municipio con población superior a 50.000 habitantes.

A estos efectos, para determinar el número de habitantes de cada municipio se tomará el establecido en el padrón municipal de habitantes en vigor a 1 de enero del año de devengo del impuesto.

3\. Para la aplicación de la deducción será necesario que se cumplan los siguientes requisitos:

a) Que el contribuyente sea menor de treinta y seis años a la fecha del devengo del impuesto.

b) Que la suma de la base imponible general y la del ahorro del contribuyente menos el mínimo por descendientes no supere la cuantía de 12.500 euros en tributación individual y 25.000 euros en tributación conjunta.

c) Que en la autoliquidación del Impuesto sobre la Renta de las Personas Físicas se consigne el número de identificación fiscal del arrendador de la vivienda.

4\. El concepto de vivienda habitual será el fijado por la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas vigente a la fecha de devengo del impuesto.

> <small>Se modifica el apartado 1 por el art. 18.1 de la Ley 1/2026, de 26 de marzo. [Ref. BOE-A-2026-23387](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-23387)</small>

> <small>Téngase en cuenta que las deducciones fiscales sobre el Impuesto sobre la Renta de las Personas Físicas se aplicarán a hechos imponibles producidos a partir del periodo impositivo iniciado el 1 de enero de 2025, según establece la disposición final 6 de la citada Ley.</small>

> <small>Se modifica el apartado 3 por el art. 2.3 de la Ley 1/2022, de 14 de enero. [Ref. BOE-A-2022-4919#a2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-4919)</small>
```

El bloque del ticket termina en la línea 318; el fichero fijado trae una cuarta nota de consolidación
del mismo artículo en la línea 319, que este fichero no necesita porque no altera el texto vigente
pero conviene dejar anotada:

```text
> <small>Se modifican los apartados 2 y 3 por el art. 13.1 de la Ley 11/2019, de 20 de diciembre. [Ref. BOE-A-2020-1997](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-1997)</small>
```

### Artículo 9 bis (líneas 321-338)

```text
###### Artículo 9 bis. Deducción por arrendamiento de vivienda habitual vinculado a determinadas operaciones de dación en pago.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica el 15 por 100 de las cantidades satisfechas durante el ejercicio correspondiente por el arrendamiento de la vivienda habitual situada en Castilla-La Mancha y que constituya su residencia habitual, con un máximo de 500 euros, siempre que se cumplan los siguientes requisitos:

a) Que el contrato de arrendamiento esté vinculado a una operación de adjudicación de la vivienda habitual en pago de la totalidad de la deuda pendiente del préstamo o crédito garantizados mediante hipoteca de la citada vivienda.

b) Que la suma de la base imponible general y de la base imponible del ahorro del contribuyente menos el mínimo por descendientes, no supere la cuantía de 12.500 euros en tributación individual o de 25.000 euros en tributación conjunta.

c) Que en la autoliquidación del Impuesto sobre la Renta de las Personas Físicas se consigne el número de identificación fiscal del arrendador de la vivienda.

2\. El concepto de vivienda habitual será el fijado por la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas vigente a la fecha de devengo del impuesto.

3\. El límite de esta deducción se prorrateará por el número de días en los que permanezca vigente el arrendamiento dentro del periodo impositivo y, además, cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre ellos a partes iguales.

> <small>Se modifica el apartado 1 por el art. 18.2 de la Ley 1/2026, de 26 de marzo. [Ref. BOE-A-2026-23387](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-23387)</small>

> <small>Téngase en cuenta que las deducciones fiscales sobre el Impuesto sobre la Renta de las Personas Físicas se aplicarán a hechos imponibles producidos a partir del periodo impositivo iniciado el 1 de enero de 2025, según establece la disposición final 6 de la citada Ley.</small>
```

## 1. Interfaz congelada que se prueba

| Scope | Entrada | Tipo | Para qué |
| :--- | :--- | :--- | :--- |
| `CastileLaManchaYoungTenantRentDeduction` | `rent_deduction_base` | `money` | multiplicando del 15 % / 20 % |
| | `taxpayer_age` | `integer` | 9.3.a) `edad < 36` |
| | `municipality_population` | `integer` | 9.2 a) y b) |
| | `distance_to_large_municipality_km` | `integer` | 9.2 b) `> 30` |
| | `nearest_large_municipality_population` | `integer` | 9.2 b) `> 50.000` |
| | `general_tax_base`, `savings_tax_base`, `descendants_allowance` | `money` | 9.3.b) |
| | `filing_mode` | `Fiscal_types.FilingMode` | elige 12.500 / 25.000 |
| `CastileLaManchaDebtReliefTenantRentDeduction` | `rent_deduction_base` | `money` | multiplicando del 15 % |
| | `debt_relief_adjudication` | `boolean` | 9 bis.1.a) |
| | `lease_days_in_period`, `period_days` | `integer` | 9 bis.3, prorrateo por días |
| | `taxpayers_sharing_deduction` | `integer` | 9 bis.3, prorrateo entre declarantes |
| | `general_tax_base`, `savings_tax_base`, `descendants_allowance` | `money` | 9 bis.1.b) |
| | `filing_mode` | `Fiscal_types.FilingMode` | elige 12.500 / 25.000 |

## 2. Convenciones con las que se fijan los valores esperados

1. **«hasta U» es `<= U`** y **«superior a U», «más de U», «mayor de U» son `> U`** (ADR 003 §1.1).
   Así, 2.500 habitantes entra en el supuesto a) del art. 9.2, 2.501 no; 10.000 entra en el b), 10.001
   no; 30 kilómetros no es «más de 30» y 50.000 habitantes no es «superior a 50.000».
2. **«menor de treinta y seis años» es `edad < 36`** con la edad cumplida al devengo que entrega el
   llamador (ADR 002; ADR 003 §1.3). 35 años cumple; 36 no.
3. **«no supere la cuantía de» es `<=`** (ADR 003 §1.1). 12.500,00 € cumple en individual y
   12.500,01 € no; 25.000,00 € cumple en conjunta y 25.000,01 € no.
4. **El art. 9.2 no es una deducción distinta: es el mismo art. 9 con otro porcentaje y otro tope.**
   «La anterior deducción podrá llegar hasta el 20 por ciento … con un máximo de 612 euros» sustituye
   a la vez al 15 % y al tope de 500 € cuando concurre el supuesto a) o el b). Por eso los casos de
   §5 se leen con base de `$1,000.00`, que separa 15 % (`$150.00`) de 20 % (`$200.00`) sin que ningún
   tope enmascare la diferencia.
5. **Cadena de excepciones: no hay ninguna que probar entre los dos supuestos del art. 9.2**, porque
   son excluyentes por construcción: a) exige `población <= 2.500` y b) exige `población > 2.500 y
   <= 10.000`, de modo que ningún municipio cae en los dos y no puede haber `Conflict` que encadenar.
   La única prelación es la del punto 4 (9.2 sobre 9.1), y se prueba en §4 y §5 con el 20 % y su tope
   de 612 € frente al 15 % y su tope de 500 €. Tampoco hay prelación entre el art. 9 y el art. 9 bis:
   son *scopes* distintos que el llamador invoca por separado.
6. **Un solo producto y un solo redondeo** (ADR 003 §3.c.1 y §3.d.1, y `rounding_notes` del ticket):
   el coeficiente y la base se componen en `decimal` y se convierten a `money` una sola vez. En el
   art. 9 bis la cadena es `$500.00 × day_share × sharing_share` en `decimal`, también con una sola
   conversión, y el tope se aplica después con `Money.min`.
7. **Redondeo de `money` al céntimo más próximo, mitad al alza** (ADR 003 §3.d.1 y
   `src/core/fiscal_types.catala_en.md` §4). Ejemplos usados aquí: `333,30 × 15 % = 49,995` →
   `$50.00`; `3.333,33 × 15 % = 499,9995` → `$500.00`; `1.234,55 × 15 % = 185,1825` → `$185.18`;
   `182 ÷ 365 × 500 = 249,3150684…` → `$249.32`; `500 ÷ 3 = 166,6666…` → `$166.67`.
8. **Suelo `$0` en la deducción** (ADR 003 §4.1, «regla de las deducciones»): una cantidad satisfecha
   negativa (dato fuera de dominio) no puede producir una deducción negativa que sume a la cuota. Lo
   fijan §9.1, §9.2 y §15.4.
9. **Topes con `Money.min`** (ADR 003 §3.b). En el art. 9 bis el tope se prorratea **antes** de
   compararlo con el 15 %: «el límite de esta deducción se prorrateará» (9 bis.3).
10. **Divisores a salvo de cero y acotados en `[0, 1]`** (ADR 003 §3.e.2 y regla dura del ticket):
    `day_share` y `sharing_share` se blindan con `Integer.max of (n, 1)`. Los casos de cero de §13
    eligen a propósito un numerador nulo (`lease_days_in_period = 0` con `period_days = 0`), de modo
    que el resultado sea el mismo con cualquier blindaje razonable del divisor y la aserción no
    dependa de cómo se escriba el `Integer.max`.
11. **Sin entradas de fecha ni de lista.** La `catala-metadata` congelada no declara ninguna: el
    período impositivo entra como `period_days` y el reparto entre declarantes como un entero, así
    que las clases `boundary_dates` y `empty_and_singleton_list` no tienen evidencia posible en este
    fichero y no se declaran en el cierre.
12. **Hechos del llamador que la *metadata* no recibe y que este fichero no puede hacer fallar:** el
    NIF del arrendador (arts. 9.3.c y 9 bis.1.c), el concepto de vivienda habitual (arts. 9.4 y
    9 bis.2), la residencia habitual en Castilla-La Mancha (art. 9.1 y 9 bis.1) y el padrón en vigor a
    1 de enero (art. 9.2, párrafo final) son precondiciones de quien invoca el *scope* (ADR 003 §4.4)
    o datos ya resueltos que entran como `input` (población y distancia). No hay campo donde hacerlos
    fallar.
13. **Los umbrales del art. 9.2 son datos del llamador, no del módulo.** El párrafo final del
    apartado 2 manda tomar el padrón a 1 de enero del año de devengo; el `input`
    `municipality_population` llega ya resuelto y el módulo solo compara.
14. **Qué municipio de más de 50.000 habitantes mide la distancia.** El art. 9.2.b) exige estar «a una
    distancia mayor de 30 kilómetros de un municipio con población superior a 50.000 habitantes»; la
    condición se cumple si **existe** uno a más de 30 km, lo que equivale a que el **más próximo** de
    los de más de 50.000 esté a más de 30 km (si el más próximo está a 10 km, ninguno lo está a más de
    30; si está a 31 km, los demás están aún más lejos). Por eso el par
    (`distance_to_large_municipality_km`, `nearest_large_municipality_population`) describe el
    municipio grande más próximo y los casos de §5 fijan los dos límites.
15. **Sin prorrateo en el art. 9.** Ni por días ni entre declarantes: el art. 9 no lo escribe y el
    art. 9 bis.3 sí, y la *metadata* congelada refleja la asimetría (el primer *scope* no recibe
    `lease_days_in_period` ni `taxpayers_sharing_deduction`). Este fichero no prueba ese reparto en
    el art. 9 porque no existe campo donde ejercerlo.

## 3. Aritmética a mano de los dos artículos

| Artículo | Fórmula | Tope | Suelo |
| :--- | :--- | ---: | ---: |
| 9.1 | `15 % × cantidades satisfechas` si se cumplen 9.3.a) y 9.3.b) | `$500.00` | `$0.00` |
| 9.2 a) y b) | `20 % × cantidades satisfechas` si además concurre a) o b) | `$612.00` | `$0.00` |
| 9 bis.1 y 9 bis.3 | `min(15 % × cantidades satisfechas, $500.00 × días ÷ período × 1 ÷ declarantes)` si 9 bis.1.a) y 9 bis.1.b) | `$500.00` prorrateado | `$0.00` |

### 3.1 El tope de 500 € del art. 9.1 y el de 612 € del art. 9.2

| Punto | No rural (tope 500) | 20 % rural (tope 612) |
| :--- | ---: | ---: |
| Dónde muerde el tope | base `$3,333.33` (`3.333,33 × 15 % = 499,9995` → redondeo a `$500.00`) | base `$3,060.00` (`3.060,00 × 20 % = 612,00` exacto) |
| Un céntimo antes del tope | `$3,333.32` → `499,998` → `$500.00` | `$3,059.99` → `611,998` → `$612.00` |
| Un céntimo más abajo, sin redondeo a favor | `$3,333.00` → `499,95` → `$499.95` | `$3,059.95` → `611,99` → `$611.99` |
| Tope mordiendo | `$4,000.00` → `600,00` → `$500.00` | `$4,000.00` → `800,00` → `$612.00` |

`u − 0,01` del tope en términos de base ya da el tope porque `3.333,32 × 15 % = 499,998` redondea al
alza a 500,00; por eso el caso que discrimina de verdad el producto es `$3,333.00` (`$499.95`).

Visto como **importe resultado**, la frontera del tope tiene sus tres puntos, pero el de arriba no
sobrevive: un producto de `$500.01` o de `$612.01` es justamente lo que el tope recorta, así que el
máximo publicable es el tope. Los casos lo fijan con la base que produce cada punto:
`$3,333.27 × 15 % = 499,9905` → `$499.99`; `$3,333.40 × 15 % = 500,01` → `$500.00`;
`$3,060.05 × 20 % = 612,01` → `$612.00`.

### 3.2 Fronteras del art. 9.2

| Punto | Municipio | Distancia | Municipio grande más próximo | Supuesto | Importe sobre `$1,000.00` |
| :--- | ---: | ---: | ---: | :--- | ---: |
| a), en el límite | 2.500 | — | — | a) (`<= 2.500`) | 20 % → `$200.00` |
| a) con hechos de b) | 2.500 | 100 | 100.000 | a) | 20 % → `$200.00` |
| b), en el límite inferior | 2.501 | 31 | 50.001 | b) | 20 % → `$200.00` |
| b), en el límite superior | 10.000 | 31 | 50.001 | b) | 20 % → `$200.00` |
| b), población por encima | 10.001 | 40 | 60.000 | ninguno | 15 % → `$150.00` |
| b), distancia exacta | 2.501 | 30 | 50.001 | ninguno (`> 30`) | 15 % → `$150.00` |
| b), grande exacto | 2.501 | 31 | 50.000 | ninguno (`> 50.000`) | 15 % → `$150.00` |
| b), los dos límites juntos | 2.501 | 30 | 50.000 | ninguno | 15 % → `$150.00` |

### 3.3 Fronteras de renta de los arts. 9.3.b) y 9 bis.1.b)

`renta = general + ahorro − mínimo por descendientes`; `renta <= 12.500` en individual y
`renta <= 25.000` en conjunta.

| Punto | Individual | Conjunta |
| :--- | ---: | ---: |
| u − 0,01 | `$12,499.99` → cumple | `$24,999.99` → cumple |
| u | `$12,500.00` → cumple | `$25,000.00` → cumple |
| u + 0,01 | `$12,500.01` → no cumple | `$25,000.01` → no cumple |

Los dos umbrales no se cruzan: 20.000 € de renta incumple en individual y cumple en conjunta.

### 3.4 Prorrateo del art. 9 bis.3

`límite = 500 × días ÷ período × 1 ÷ declarantes`, compuesto en `decimal` y convertido a `money` una
sola vez.

| Caso | Días / período | Declarantes | Límite exacto | Límite |
| :--- | :--- | ---: | ---: | ---: |
| año completo | 365 / 365 | 1 | 500,000000 | `$500.00` |
| 364 días | 364 / 365 | 1 | 498,6301369… | `$498.63` |
| medio año | 182 / 365 | 1 | 249,3150685… | `$249.32` |
| un día | 1 / 365 | 1 | 1,3698630… | `$1.37` |
| sin días | 0 / 365 | 1 | 0 | `$0.00` |
| dos declarantes | 365 / 365 | 2 | 250,000000 | `$250.00` |
| tres declarantes | 365 / 365 | 3 | 166,6666666… | `$166.67` |
| tres declarantes y medio año | 182 / 365 | 3 | 83,1050228… | `$83.11` |

## 4. Art. 9.1 — el 15 % y el tope de `$500.00`

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_1_Non_Rural_15_Percent:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_1_Non_Rural_15_Percent:
  # Municipio de 20.000 habitantes: ni el supuesto a) ni el b) del art. 9.2.
  # 15 % × 1.000,00 = 150,00; el tope de 500,00 no muerde.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Rural_20_Percent_Below_Cap:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Rural_20_Percent_Below_Cap:
  # Supuesto a) del art. 9.2 (municipio de 1.500 habitantes): el porcentaje
  # sube al 20 % y el tope a 612,00. 20 % × 1.000,00 = 200,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 1500
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Cap_612_At:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Cap_612_At:
  # Tope del art. 9.2 justo en el límite: 20 % × 3.060,00 = 612,00 exacto, que
  # es el máximo legal y no se recorta.
  definition result.rent_deduction_base equals $3,060.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 1500
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $612.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Cap_612_Just_Below:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Cap_612_Just_Below:
  # u − 0,01 del tope del art. 9.2 en la base: 3.059,95 × 20 % = 611,99, un
  # céntimo por debajo de los 612,00.
  definition result.rent_deduction_base equals $3,059.95
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 1500
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $611.99
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Cap_612_Binding:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Cap_612_Binding:
  # El tope del art. 9.2 mordiendo: 20 % × 4.000,00 = 800,00 → 612,00. Es el
  # caso que separa el régimen rural del no rural: si el módulo aplicara el
  # 20 % con el tope de 500 daría 500,00, y si aplicara el 15 % con el tope de
  # 612 daría 600,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 1500
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $612.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Cap_612_Not_Reached:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Cap_612_Not_Reached:
  # 20 % × 3.000,00 = 600,00: doce euros por debajo del tope, para que el
  # 612,00 de los casos anteriores no se pueda confundir con un importe fijo.
  definition result.rent_deduction_base equals $3,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 1500
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_1_Cap_500_Just_Below:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_1_Cap_500_Just_Below:
  # u − 0,01 del tope del art. 9.1 en la base: 3.333,00 × 15 % = 499,95, por
  # debajo de los 500,00.
  definition result.rent_deduction_base equals $3,333.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $499.95
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_1_Cap_500_Rounds_Up:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_1_Cap_500_Rounds_Up:
  # u del tope del art. 9.1 en la base: 3.333,33 × 15 % = 499,9995, que
  # redondea al céntimo más próximo por exceso: 500,00. No llega a morder el
  # tope, llega justo.
  definition result.rent_deduction_base equals $3,333.33
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_1_Cap_500_Binding:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_1_Cap_500_Binding:
  # El tope del art. 9.1 mordiendo: 15 % × 4.000,00 = 600,00 → 500,00.
  # Mismas cantidades y misma edad que el caso del tope rural de §4: la única
  # diferencia es la población, y el importe baja de 612,00 a 500,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_1_Cap_500_Result_Just_Below:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_1_Cap_500_Result_Just_Below:
  # u − 0,01 del tope visto como importe resultado: 3.333,27 × 15 % =
  # 499,9905 → 499,99, un céntimo por debajo de los 500,00.
  definition result.rent_deduction_base equals $3,333.27
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $499.99
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_1_Cap_500_Result_Over_Clipped:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_1_Cap_500_Result_Over_Clipped:
  # u + 0,01 del tope visto como importe: el producto sería 3.333,40 × 15 % =
  # 500,01, y es el tope el que lo recorta a 500,00. Un módulo sin el tope
  # devolvería 500,01 y este caso lo delata.
  definition result.rent_deduction_base equals $3,333.40
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Cap_612_Result_Over_Clipped:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Cap_612_Result_Over_Clipped:
  # u + 0,01 del tope del 20 % visto como importe: 3.060,05 × 20 % = 612,01,
  # recortado a 612,00 por el máximo legal.
  definition result.rent_deduction_base equals $3,060.05
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 1500
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $612.00
```

## 5. Art. 9.2 — fronteras de población y de distancia

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_a_Population_2500_At:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_a_Population_2500_At:
  # u del supuesto a): «hasta 2.500 habitantes» es <= 2.500, así que 2.500
  # exacto entra y el 20 % aplica aunque la distancia y el municipio grande
  # sean cero (a) no los exige): 20 % × 1.000,00 = 200,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 2500
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_a_Population_2500_With_B_Facts:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_a_Population_2500_With_B_Facts:
  # 2.500 habitantes con todos los hechos del supuesto b) también presentes:
  # sigue siendo el supuesto a) y el importe no cambia (20 % = 200,00). Sirve
  # para que un módulo que encadenara a) y b) con dos excepciones hermanas no
  # provoque un conflicto en este caso.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 2500
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_b_Population_2501_At:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_b_Population_2501_At:
  # u + 1 del supuesto a) y del límite inferior del b): 2.501 habitantes ya no
  # entra en a) («hasta 2.500») pero sí en b) («superior a 2.500»), y con
  # distancia 31 > 30 y municipio grande de 50.001 > 50.000 el 20 % aplica:
  # 200,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 2501
  definition result.distance_to_large_municipality_km equals 31
  definition result.nearest_large_municipality_population equals 50001
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_b_Population_10000_At:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_b_Population_10000_At:
  # u del límite superior del b): «hasta 10.000 habitantes» es <= 10.000, así
  # que 10.000 exacto sigue en el supuesto b) y el 20 % aplica: 200,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 10000
  definition result.distance_to_large_municipality_km equals 31
  definition result.nearest_large_municipality_population equals 50001
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_b_Population_10001_Over:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_b_Population_10001_Over:
  # u + 1 del límite superior: 10.001 habitantes queda fuera del b), y aunque
  # haya un municipio de 60.000 a 40 km, el art. 9 se queda en el 15 %:
  # 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 10001
  definition result.distance_to_large_municipality_km equals 40
  definition result.nearest_large_municipality_population equals 60000
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_b_Distance_30_At:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_b_Distance_30_At:
  # u de la distancia: «mayor de 30 kilómetros» es > 30, así que 30 exacto NO
  # cumple y el 15 % se mantiene aunque el municipio grande sea de 50.001:
  # 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 2501
  definition result.distance_to_large_municipality_km equals 30
  definition result.nearest_large_municipality_population equals 50001
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_b_Large_Population_50000_At:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_b_Large_Population_50000_At:
  # u del municipio grande: «superior a 50.000 habitantes» es > 50.000, así
  # que 50.000 exacto NO cumple y el 15 % se mantiene aunque la distancia sea
  # de 31 km: 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 2501
  definition result.distance_to_large_municipality_km equals 31
  definition result.nearest_large_municipality_population equals 50000
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_b_Both_Limits_Not_Met:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_b_Both_Limits_Not_Met:
  # Los dos límites del b) fallando a la vez: 2.501 habitantes, 30 km exactos
  # y municipio grande de 50.000 exactos. Ni a) ni b), luego 15 %: 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 2501
  definition result.distance_to_large_municipality_km equals 30
  definition result.nearest_large_municipality_population equals 50000
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $150.00
```

## 6. Art. 9.3.a) — la edad de 36 años

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_a_Age_35_Applies:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_a_Age_35_Applies:
  # «menor de treinta y seis años» es edad < 36 (ADR 002): 35 años cumple. Con
  # el municipio de 1.500 habitantes el 20 % da 200,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 1500
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_a_Age_36_Fails_Rural:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_a_Age_36_Fails_Rural:
  # u de la edad: 36 años cumplidos ya no es «menor de treinta y seis», así
  # que el requisito 9.3.a) falla y la deducción es 0,00 aunque el municipio
  # sea de 1.500 habitantes y las cantidades satisfechas las mismas del caso
  # anterior. Un requisito que falla en solitario: el resto se cumple.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.municipality_population equals 1500
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_a_Age_36_Fails_Non_Rural:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_a_Age_36_Fails_Non_Rural:
  # La edad no depende del municipio: 36 años falla también en el tramo del
  # 15 % y el importe es 0,00. Fija el umbral por los dos lados del porcentaje.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

## 7. Art. 9.3.b) — el umbral de renta

Los casos de este apartado usan el tramo no rural (municipio de 20.000 habitantes y edad 35), de modo
que lo único que cambia el importe es el requisito de renta: `$150.00` si se cumple y `$0.00` si no.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Individual_12499_99:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Individual_12499_99:
  # u − 0,01 del umbral individual: 12.499,99 + 0,00 − 0,00 = 12.499,99 <=
  # 12.500,00, cumple. 15 % × 1.000,00 = 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Individual_12500_00:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Individual_12500_00:
  # u del umbral individual: «no supere la cuantía de 12.500 euros» es <=
  # (ADR 003 §1.1), así que 12.500,00 exacto cumple: 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Individual_12500_01:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Individual_12500_01:
  # u + 0,01 del umbral individual: 12.500,01 sí supera la cuantía, el
  # requisito 9.3.b) falla y no hay deducción aunque se cumpla todo lo demás.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Individual_Sum_Of_Both_Bases_At:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Individual_Sum_Of_Both_Bases_At:
  # La suma es la de las DOS bases: 10.000,00 + 2.500,00 = 12.500,00 <=
  # 12.500,00, cumple. El módulo tiene que sumar la general y la del ahorro,
  # no comparar una sola.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,500.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Individual_Sum_Of_Both_Bases_Over:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Individual_Sum_Of_Both_Bases_Over:
  # La misma suma partida un céntimo más arriba: 10.000,00 + 2.500,01 =
  # 12.500,01 > 12.500,00, no cumple. Con la base general sola (10.000,00)
  # habría cumplido: es el caso que prueba que se suman las dos.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,500.01
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Joint_24999_99:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Joint_24999_99:
  # u − 0,01 del umbral de conjunta: 24.999,99 <= 25.000,00, cumple. 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Joint_25000_00:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Joint_25000_00:
  # u del umbral de conjunta: 25.000,00 exacto cumple: 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Joint_25000_01:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Joint_25000_01:
  # u + 0,01 del umbral de conjunta: 25.000,01 no cumple y la deducción es
  # 0,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Joint_Sum_Of_Both_Bases_At:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Joint_Sum_Of_Both_Bases_At:
  # En conjunta la suma también es la de las dos bases: 10.000,00 + 15.000,00
  # = 25.000,00 <= 25.000,00, cumple: 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Joint_Sum_Of_Both_Bases_Over:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Joint_Sum_Of_Both_Bases_Over:
  # 10.000,00 + 15.000,01 = 25.000,01 > 25.000,00 en conjunta: no cumple y la
  # deducción es 0,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Joint_20000_Applies:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Joint_20000_Applies:
  # 20.000,00 de renta en conjunta: por debajo del umbral de 25.000,00, luego
  # cumple y la deducción es 150,00. Es el otro lado del caso siguiente.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Individual_20000_Fails:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Individual_20000_Fails:
  # Los dos umbrales no se cruzan: la misma renta de 20.000,00 en individual
  # supera los 12.500,00 y la deducción es 0,00. Un módulo que aplicara el
  # umbral de conjunta en individual daría 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Descendants_Bring_Under:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Descendants_Bring_Under:
  # El mínimo por descendientes resta: 12.500,00 + 0,00 − 0,01 = 12.499,99 <=
  # 12.500,00, cumple: 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.01
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Descendants_Zero_At:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Descendants_Zero_At:
  # 12.500,00 + 0,00 − 0,00 = 12.500,00: en el límite con el mínimo por
  # descendientes a cero. 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Descendants_Negative_Pushes_Over:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Descendants_Negative_Pushes_Over:
  # Un mínimo por descendientes negativo (dato fuera de dominio) resta al
  # revés y lleva la renta a 12.500,00 + 0,00 + 0,01 = 12.500,01, que supera
  # el umbral: la deducción es 0,00. Prueba que la resta se hace con el signo
  # que trae el campo y no con un valor absoluto.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals -$0.01
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Descendants_Across_Bases_At:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Descendants_Across_Bases_At:
  # 10.000,00 + 5.000,00 − 2.500,00 = 12.500,00 exacto: cumple con las dos
  # bases y la resta del mínimo a la vez. 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.descendants_allowance equals $2,500.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Descendants_Across_Bases_Over:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_3_b_Descendants_Across_Bases_Over:
  # Un céntimo menos de mínimo: 10.000,00 + 5.000,00 − 2.499,99 = 12.500,01
  # > 12.500,00, no cumple: 0,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.descendants_allowance equals $2,499.99
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

## 8. Art. 9 — base en `$0.00`, en `$0.01` y redondeo

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_Base_Zero:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_Base_Zero:
  # Cantidades satisfechas de 0,00: 15 % × 0,00 = 0,00. Se prueba en $0.00 y
  # en $0.01 (AGENTS.md §3).
  definition result.rent_deduction_base equals $0.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_Base_One_Cent:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_Base_One_Cent:
  # 15 % × 0,01 = 0,0015, que redondea a 0,00 al céntimo.
  definition result.rent_deduction_base equals $0.01
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Base_One_Cent:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Base_One_Cent:
  # El céntimo por la vía del 20 %: 20 % × 0,01 = 0,002 → 0,00.
  definition result.rent_deduction_base equals $0.01
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 1500
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_Rounding_Half_Up:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_Rounding_Half_Up:
  # 15 % × 333,30 = 49,995 exacto, mitad de céntimo: redondeo al céntimo más
  # próximo por exceso (ADR 003 §3.d.1) → 50,00.
  definition result.rent_deduction_base equals $333.30
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_Rounding_15_Percent_Down:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_Rounding_15_Percent_Down:
  # 15 % × 1.234,55 = 185,1825, que redondea a 185,18 (la tercera cifra
  # decimal es 2).
  definition result.rent_deduction_base equals $1,234.55
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $185.18
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Rounding_20_Percent_Exact:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Rounding_20_Percent_Exact:
  # 20 % × 1.234,55 = 246,91 exacto: un solo producto, sin fracción de
  # céntimo. Sirve de contraste con el caso anterior sobre la misma base.
  definition result.rent_deduction_base equals $1,234.55
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 1500
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $246.91
```

## 9. Art. 9 — `negative_money` y suelo en `$0`

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_Negative_Base_Floored:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_Negative_Base_Floored:
  # negative_money en las cantidades satisfechas: 15 % × (−1.000,00) =
  # −150,00, y una deducción que minora la cuota no puede ser negativa, así
  # que se acota en 0,00 (ADR 003 §4.1).
  definition result.rent_deduction_base equals -$1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Negative_Base_Floored:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_2_Negative_Base_Floored:
  # negative_money por la vía del 20 %: 20 % × (−1.000,00) = −200,00 → 0,00.
  definition result.rent_deduction_base equals -$1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 1500
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9_Negative_General_Base:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9_Negative_General_Base:
  # negative_money en la base imponible general: −5.000,00 + 0,00 − 0,00 =
  # −5.000,00, que no supera los 12.500,00, luego el requisito se cumple y la
  # deducción es 15 % × 1.000,00 = 150,00. El signo de la base se conserva
  # (ADR 003 §4.1): no se recorta a cero.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $150.00
```

## 10. Art. 9 bis.1 — el 15 % y el tope de `$500.00`

Los casos de este apartado llevan el año completo (`365 / 365`) y un solo declarante con derecho, de
modo que el límite prorrateado del art. 9 bis.3 coincide con los 500,00 € del apartado 1.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_15_Percent:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_15_Percent:
  # 15 % × 1.000,00 = 150,00, muy por debajo del límite de 500,00 prorrateado
  # al año completo y a un declarante.
  definition result.rent_deduction_base equals $1,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Below_Cap:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Below_Cap:
  # 15 % × 3.000,00 = 450,00, por debajo del límite de 500,00: manda el
  # producto.
  definition result.rent_deduction_base equals $3,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Cap_Just_Below:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Cap_Just_Below:
  # u − 0,01 del límite en la base: 3.333,00 × 15 % = 499,95.
  definition result.rent_deduction_base equals $3,333.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $499.95
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Cap_Rounds_Up:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Cap_Rounds_Up:
  # u del límite en la base: 3.333,33 × 15 % = 499,9995 → 500,00.
  definition result.rent_deduction_base equals $3,333.33
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Cap_Binding:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Cap_Binding:
  # El máximo del art. 9 bis.1 mordiendo: 15 % × 4.000,00 = 600,00 → 500,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Cap_Result_Just_Below:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Cap_Result_Just_Below:
  # u − 0,01 del límite visto como importe resultado: 3.333,27 × 15 % =
  # 499,9905 → 499,99.
  definition result.rent_deduction_base equals $3,333.27
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $499.99
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Cap_Result_Over_Clipped:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Cap_Result_Over_Clipped:
  # u + 0,01 del límite visto como importe: 3.333,40 × 15 % = 500,01,
  # recortado a 500,00 por el máximo del art. 9 bis.1.
  definition result.rent_deduction_base equals $3,333.40
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```

## 11. Art. 9 bis.3 — prorrateo por días

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_365_At:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_365_At:
  # u del prorrateo por días: 365 / 365 = 1, límite = 500,00 × 1 = 500,00;
  # 15 % × 4.000,00 = 600,00 → manda el límite: 500,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_364_Under:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_364_Under:
  # u − 1 día: 500,00 × 364 ÷ 365 = 498,6301369… → 498,63; el 15 % de la base
  # (600,00) no muerde. Un día menos de arrendamiento baja el tope un euro y
  # treinta y siete céntimos.
  definition result.rent_deduction_base equals $4,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 364
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $498.63
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_182_Half_Year:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_182_Half_Year:
  # Medio año: 500,00 × 182 ÷ 365 = 249,3150684… → 249,32. El 15 % de
  # 4.000,00 es 600,00, así que manda el límite prorrateado.
  definition result.rent_deduction_base equals $4,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $249.32
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_182_Product_Below_Limit:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_182_Product_Below_Limit:
  # Con el mismo medio año, 15 % × 1.660,00 = 249,00 < 249,32: manda el
  # producto por 32 céntimos. Es el otro lado de la frontera entre el 15 % de
  # la base y el límite prorrateado.
  definition result.rent_deduction_base equals $1,660.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $249.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_182_Product_Above_Limit:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_182_Product_Above_Limit:
  # 15 % × 1.670,00 = 250,50 > 249,32: manda el límite prorrateado. Entre
  # este caso y el anterior se ve que el tope prorrateado es el que manda en
  # cuanto el producto lo supera.
  definition result.rent_deduction_base equals $1,670.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $249.32
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_1_Minimum:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_1_Minimum:
  # Un solo día de arrendamiento vigente: 500,00 × 1 ÷ 365 = 1,3698630… →
  # 1,37. El límite se prorratea también cuando deja el tope casi en nada.
  definition result.rent_deduction_base equals $4,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 1
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $1.37
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_0_No_Lease:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Days_0_No_Lease:
  # Cero días de arrendamiento vigente en el período: 500,00 × 0 ÷ 365 = 0,00,
  # y el 15 % de la base no puede elevar la deducción por encima de un límite
  # nulo: 0,00.
  definition result.rent_deduction_base equals $4,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 0
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

## 12. Art. 9 bis.3 — prorrateo entre declarantes

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Sharing_1:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Sharing_1:
  # Un declarante con derecho: no hay reparto y el límite son 500,00. La base
  # de todo este grupo es de 4.000,00 (15 % = 600,00) para que el límite mande
  # en todos los casos y el reparto se lea en el resultado.
  definition result.rent_deduction_base equals $4,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Sharing_2:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Sharing_2:
  # Dos declarantes con derecho por la misma vivienda: el límite se prorratea
  # «a partes iguales», 500,00 ÷ 2 = 250,00. El 15 % de la base (600,00) no
  # muerde.
  definition result.rent_deduction_base equals $4,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Sharing_3:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Sharing_3:
  # Tres declarantes: 500,00 ÷ 3 = 166,6666666… → 166,67 (redondeo al céntimo
  # más próximo, mitad al alza).
  definition result.rent_deduction_base equals $4,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $166.67
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Sharing_3_And_Days_182:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Sharing_3_And_Days_182:
  # Los dos prorrateos a la vez, compuestos en decimal y redondeados una sola
  # vez: 500,00 × 182 ÷ 365 ÷ 3 = 83,1050228… → 83,11. Los dos redondeos
  # intermedios (249,32 ÷ 3 = 83,1066…) darían 83,11 también, pero el caso
  # fija la cadena exacta con un cociente que no es redondo.
  definition result.rent_deduction_base equals $4,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $83.11
```

## 13. Art. 9 bis — `zero_divisor`

Los dos divisores del art. 9 bis.3 son `period_days` (días del período) y
`taxpayers_sharing_deduction` (declarantes que reparten). Los dos casos están elegidos para que la
aserción valga con cualquier blindaje razonable del divisor (el `Integer.max of (n, 1)` y la
acotación en `[0, 1]` de ADR 003 §3.e.2):

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Zero_Period_Days:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Zero_Period_Days:
  # zero_divisor en el denominador del prorrateo por días, con el numerador
  # también a cero: 0 ÷ max(0, 1) = 0 (y la acotación en [0, 1] deja 0), luego
  # el límite es 0,00 y la deducción 0,00. Con el numerador nulo el resultado
  # no depende de si el blindaje sustituye el divisor por 1 o devuelve la
  # fracción acotada.
  definition result.rent_deduction_base equals $4,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 0
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Zero_Sharing:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Zero_Sharing:
  # zero_divisor en el número de declarantes: 1 ÷ max(0, 1) = 1, así que el
  # límite no se reparte y son 500,00; 15 % × 4.000,00 = 600,00 → manda el
  # límite. La cuota de un reparto no puede salir mayor que uno ni menor que
  # cero, y el 1 acotado es el único valor razonable.
  definition result.rent_deduction_base equals $4,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```

## 14. Art. 9 bis.1 — los requisitos

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_No_Adjudication:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_No_Adjudication:
  # El contrato no está vinculado a una adjudicación en pago de la deuda
  # hipotecaria (9 bis.1.a): la deducción no aplica y el importe es 0,00
  # aunque se cumpla todo lo demás.
  definition result.rent_deduction_base equals $1,000.00
  definition result.debt_relief_adjudication equals false
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Individual_12499_99:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Individual_12499_99:
  # u − 0,01 del umbral individual del art. 9 bis.1.b): 12.499,99 cumple y la
  # deducción es 15 % × 1.000,00 = 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Individual_12500_00:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Individual_12500_00:
  # u del umbral individual: 12.500,00 exacto cumple («no supere» es <=):
  # 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Individual_12500_01:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Individual_12500_01:
  # u + 0,01 del umbral individual: 12.500,01 no cumple y la deducción es
  # 0,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Joint_24999_99:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Joint_24999_99:
  # u − 0,01 del umbral de conjunta: 24.999,99 cumple: 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.debt_relief_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Joint_25000_00:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Joint_25000_00:
  # u del umbral de conjunta: 25.000,00 exacto cumple: 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.debt_relief_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Joint_25000_01:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Joint_25000_01:
  # u + 0,01 del umbral de conjunta: 25.000,01 no cumple: 0,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Individual_Sum_And_Descendants_At:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Individual_Sum_And_Descendants_At:
  # Suma de las dos bases menos el mínimo por descendientes, en el límite:
  # 10.000,00 + 5.000,00 − 2.500,00 = 12.500,00, cumple: 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.descendants_allowance equals $2,500.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Individual_Sum_And_Descendants_Over:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Individual_Sum_And_Descendants_Over:
  # 10.000,00 + 5.000,00 − 2.499,99 = 12.500,01 > 12.500,00: 0,00. Confirma
  # en 9 bis la misma resta del mínimo que aísla el §7 del art. 9.
  definition result.rent_deduction_base equals $1,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.descendants_allowance equals $2,499.99
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Joint_20000_Applies:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Joint_20000_Applies:
  # 20.000,00 de renta en conjunta: cumple, 150,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.debt_relief_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Individual_20000_Fails:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Individual_20000_Fails:
  # Los umbrales de 9 bis.1.b) tampoco se cruzan: 20.000,00 en individual
  # supera los 12.500,00 y la deducción es 0,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Income_Fails_Ignores_Days:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Income_Fails_Ignores_Days:
  # Un requisito fallido no se compensa con el otro: renta de 12.500,01 con el
  # año completo y un solo declarante (el límite más alto posible de
  # 9 bis.3) sigue dando 0,00. Así el 0,00 de los casos de renta no puede
  # venir de un límite prorrateado a cero.
  definition result.rent_deduction_base equals $4,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

## 15. Art. 9 bis — base en `$0.00`, en `$0.01`, redondeo y `negative_money`

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Base_Zero:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Base_Zero:
  # Cantidades satisfechas de 0,00: 15 % × 0,00 = 0,00.
  definition result.rent_deduction_base equals $0.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Base_One_Cent:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Base_One_Cent:
  # 15 % × 0,01 = 0,0015 → 0,00.
  definition result.rent_deduction_base equals $0.01
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Rounding_Half_Up:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Rounding_Half_Up:
  # 15 % × 333,30 = 49,995 → 50,00 (mitad al alza), con el límite de 500,00
  # muy lejos.
  definition result.rent_deduction_base equals $333.30
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Negative_Base_Floored:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction
scope Test_Oracle_CastileLaMancha_W2CM06_9bis_Negative_Base_Floored:
  # negative_money: 15 % × (−1.000,00) = −150,00 → 0,00 (ADR 003 §4.1), con
  # el resto de requisitos cumplidos para que el 0,00 no venga de otro lado.
  definition result.rent_deduction_base equals -$1,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

## 16. Resumen de cobertura

| Umbral del backlog | Artículo | Casos |
| :--- | :--- | :--- |
| `$12,500.00` | 9.3.b) y 9 bis.1.b), individual | §7 (`$12,499.99`, `$12,500.00`, `$12,500.01`) y §14 |
| `$25,000.00` | 9.3.b) y 9 bis.1.b), conjunta | §7 (`$24,999.99`, `$25,000.00`, `$25,000.01`) y §14 |
| `2.500 habitantes` | 9.2.a) y 9.2.b) | §5 (`2.500` entra en a); `2.501` sale de a) y entra en b) con sus dos hechos) |
| `10.000 habitantes` | 9.2.b) | §5 (`10.000` entra; `10.001` sale) |
| `30 kilómetros` | 9.2.b) | §5 (`30` no cumple; `31` cumple) |
| `50.000 habitantes` | 9.2.b) | §5 (`50.000` no cumple; `50.001` cumple) |
| `36 años` | 9.3.a) | §6 (`35` cumple; `36` no) |
| `15 %` | 9.1 y 9 bis.1 | §4, §10 y §15 (`$1,000.00` → `$150.00`) |
| `20 %` | 9.2 | §4 y §5 (`$1,000.00` → `$200.00`) |
| `$500.00` | 9.1 y 9 bis.1, tope | §4 y §10 como importe (`$499.99`, `$500.00`, `$500.01` recortado), y §11 con el prorrateo por días |
| `$612.00` | 9.2, tope | §4 como importe (`$611.99`, `$612.00`, `$612.01` recortado y el tope mordiendo con 800,00) |

| Clase de entrada | Evidencia | Casos |
| :--- | :--- | :--- |
| `negative_money` | `rent_deduction_base = -$1,000.00`, `general_tax_base = -$5,000.00`, `descendants_allowance = -$0.01` | §9.1, §9.2, §9.3, §7 (`Descendants_Negative_Pushes_Over`) y §15.4 |
| `zero_divisor` | `period_days = 0`, `taxpayers_sharing_deduction = 0`, `lease_days_in_period = 0`, y las bases en `$0.00` / `$0.01` | §13.1, §13.2, §8.1, §8.2, §15.1 y §15.2 |

Las clases `empty_and_singleton_list` y `boundary_dates` no tienen evidencia posible en estos dos
*scopes*: la `catala-metadata` congelada no declara ninguna entrada de tipo lista ni de tipo fecha
(§2.11), y por eso no se declaran en el cierre del ticket.
