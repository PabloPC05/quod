> Using Canarias_rental_market_placement_deduction

# Tests (Oracle) — W2-CA-10 Deducción por la puesta de viviendas en el mercado de arrendamiento de viviendas habituales

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el
módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`), artículo 16, líneas 657-679 (23 líneas, transcritas
íntegras en el §0). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/canarias.json`, con huella
`7102f12084af0de50157fd959bffcd8ecec0095d249176975ec165a5b82d2a37`.

## 0. Texto fijado (cita literal)

###### Artículo 16. Deducción por la puesta de viviendas en el mercado de arrendamiento de viviendas habituales.

1\. Los contribuyentes propietarios o usufructuarios de inmuebles respecto de los que durante todo el periodo impositivo anterior hubiera procedido la imputación de una renta inmobiliaria en los términos del artículo 85 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, podrán deducir en la cuota 1.000 euros por cada uno de estos bienes inmuebles radicados en Canarias que se destinen a los arrendamientos de vivienda previstos en el artículo 2 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, siempre que el arrendamiento no constituya una actividad económica.

También podrán aplicar esta deducción los contribuyentes que adquieran por cualquier título un bien inmueble, siempre que en el periodo impositivo anterior no hubiese sido arrendado y, en el plazo máximo de seis meses desde la adquisición, lo destinen al arrendamiento de viviendas previsto en el artículo 2 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, siempre que el arrendamiento no constituya una actividad económica.

2\. La deducción será única por cada inmueble y aplicable en el primer periodo impositivo en el que la vivienda sea arrendada.

El importe de la deducción se prorrateará en función del porcentaje de participación en la propiedad o usufructo del inmueble.

3\. Para aplicar esta deducción deberán concurrir todos los requisitos siguientes:

a) El contrato de arrendamiento deberá tener una duración efectiva de al menos tres años. No obstante, no se perderá el derecho a la deducción en caso de que el contrato de arrendamiento tenga una duración inferior a tres años cuando dicho inmueble pase a estar en situación de expectativa de alquiler y vuelva a ser objeto de un nuevo contrato de arrendamiento de vivienda dentro del plazo de seis meses desde la finalización del anterior contrato, siempre que la suma de los periodos de duración de estos contratos de arrendamiento sea de al menos tres años.

b) El arrendatario de la vivienda no podrá ser el cónyuge ni un pariente, por consanguinidad o por afinidad, hasta el tercer grado inclusive, del contribuyente.

c) Solo se aplicará esta deducción a un máximo de cinco inmuebles, destinados al arrendamiento de vivienda, excluidos garajes y trasteros. A los exclusivos efectos del cálculo de este número de inmuebles, cada uno computará como una unidad, con independencia del porcentaje de titularidad.

4\. El incumplimiento de los requisitos establecidos en este artículo para tener derecho a la aplicación de la deducción, dará lugar a que el contribuyente deba proceder a la integración en el Impuesto sobre la Renta de las Personas Físicas en el ejercicio del incumplimiento, de la cantidad que en su día se dedujo, liquidándose intereses de demora en los términos previstos en la Ley 58/2003, de 17 de diciembre, General Tributaria, y en su normativa de desarrollo.

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por el art. 1.2 del Decreto-ley 1/2025, de 3 de febrero. [Ref. BOE-A-2025-7592](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-7592)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.17 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

## 1. Interfaz congelada que se prueba

| *Scope* | Entrada | Tipo | Uso en el cálculo |
| :--- | :--- | :--- | :--- |
| `CanariasRentalMarketPlacementDeduction` | `placed_properties` | `list of CanariasPropertyPlacedInRentalMarket` | art. 16.1: un sumando de 1.000,00 por cada inmueble de la lista; art. 16.2: cada sumando se prorratea por su `ownership_share`; art. 16.3.c): la lista llega con cinco inmuebles como máximo |
| | salida `rental_market_placement_deduction` | `money` | suma de los sumandos, con suelo en `$0.00` |

`CanariasPropertyPlacedInRentalMarket` solo lleva `ownership_share: decimal` («el porcentaje de
participación en la propiedad o usufructo», art. 16.2). El resto de requisitos del artículo —la
imputación de renta inmobiliaria del art. 85 LIRPF en el periodo anterior (art. 16.1, párrafo
primero), la adquisición y el plazo de seis meses (art. 16.1, párrafo segundo), la duración efectiva
de tres años o la cadena de contratos con expectativa de alquiler (art. 16.3.a), la exclusión del
cónyuge y de los parientes hasta el tercer grado (art. 16.3.b), la no consideración de actividad
económica y la radicación en Canarias— son hechos del llamador y **no** son entradas del *scope*: el
contrato congelado no les da ni campo ni tipo, así que no se pueden tantear desde este fichero (§6).

## 2. Reglas de traducción aplicadas (ADR 003 y convenciones del fragmento)

| Fórmula del BOE | Operador | Fuente |
| :--- | :--- | :--- |
| «podrán deducir en la cuota 1.000 euros por cada uno de estos bienes inmuebles» (art. 16.1) | un sumando de base 1.000,00 por cada elemento de la lista | lectura literal |
| «El importe de la deducción se prorrateará en función del porcentaje de participación en la propiedad o usufructo del inmueble» (art. 16.2) | sumando = 1.000,00 × `ownership_share` | lectura literal |
| «La deducción será única por cada inmueble» (art. 16.2) | un sumando por elemento; los inmuebles distintos de la lista no se agrupan | lectura literal |
| «Solo se aplicará esta deducción a un máximo de cinco inmuebles» / «cada uno computará como una unidad, con independencia del porcentaje de titularidad» (art. 16.3.c) | la lista no pasa de cinco elementos y el número de sumandos es el número de inmuebles, no la suma de cuotas | lectura literal + precondición del llamador |
| «porcentaje de participación» que prorratea | se acota en `[0, 1]`: > 1 → 1, < 0 → 0 | ADR 003 §3.e.2 |
| deducción en cuota | suelo en `$0.00` en el total **y en cada sumando** | ADR 003 §4.1 |
| cadena con producto y suma | el producto y la suma se arrastran en `decimal` (`internal prorated_deductions content list of decimal` lo confirma) y se convierten a `money` **una sola vez**, al final | ADR 003 §3.d y `AGENTS.md` §5.4 |
| «1000 euros» (art. 16.1) | `$1,000.00`, dos decimales, con `$` y nunca `€` | `AGENTS.md` §1 |

### 2.1 Cómo se compone la salida

1. **Por inmueble (art. 16.2):** `1.000,00 × acotar(ownership_share, 0, 1)`. Sin la cota superior un
   porcentaje de participación de 1,00001 daría 1.000,01, que es más que el importe legal del
   art. 16.1; el ADR 003 §3.e.2 obliga a acotar, así que el máximo por inmueble es 1.000,00.
2. **Por declaración (art. 16.1):** cada inmueble arrendado aporta **su** sumando; la lista tiene
   como máximo cinco elementos (art. 16.3.c), y el número de sumandos es el número de inmuebles con
   independencia de la cuota, de modo que cinco inmuebles al 50 % agotan el tope y dan 2.500,00.
3. **Redondeo:** la suma se hace sobre los `decimal` de cada sumando y se convierte a `money` una
   única vez (§3.3). Redondear cada sumando antes de sumar da importes distintos y el ADR 003 §3.d
   lo prohíbe.

## 3. Cuentas a mano

### 3.1 Importe por inmueble (art. 16.1 × art. 16.2)

| `ownership_share` | Cadena exacta | Importe del inmueble |
| ---: | :--- | ---: |
| `-0.5` | acotado a 0 → 1.000,00 × 0 = 0,00 | $0.00 |
| `0.0` | 1.000,00 × 0 = 0,00 | $0.00 |
| `0.000001` | 1.000,00 × 0,000001 = 0,001 | $0.00 |
| `0.00001` | 1.000,00 × 0,00001 = 0,01 | $0.01 |
| `0.25` | 1.000,00 × 0,25 = 250,00 | $250.00 |
| `0.333333` | 1.000,00 × 0,333333 = 333,333 | $333.33 |
| `0.49999` | 1.000,00 × 0,49999 = 499,99 | $499.99 |
| `0.5` | 1.000,00 × 0,5 = 500,00 | $500.00 |
| `0.50001` | 1.000,00 × 0,50001 = 500,01 | $500.01 |
| `0.666667` | 1.000,00 × 0,666667 = 666,667 | $666.67 |
| `0.99999` | 1.000,00 × 0,99999 = 999,99 | $999.99 |
| `1.0` | 1.000,00 × 1 = 1.000,00 | $1,000.00 |
| `1.00001` | acotado a 1 → 1.000,00 × 1 = 1.000,00 (sin cota serían 1.000,01) | $1,000.00 |

### 3.2 Total por declaración (art. 16.1, 16.2 y 16.3.c)

| Inmuebles (`ownership_share`) | Cadena exacta | Esperado |
| :--- | :--- | ---: |
| `[]` | sin sumandos | $0.00 |
| `[0.0]` | 1.000,00 × 0 | $0.00 |
| `[0.0, 0.0, 0.0]` | 0,00 + 0,00 + 0,00 | $0.00 |
| `[1.0]` | 1.000,00 × 1 | $1,000.00 |
| `[0.5]` | 1.000,00 × 0,5 | $500.00 |
| `[-0.5]` | acotado a 0 | $0.00 |
| `[-0.5, 1.0]` | 0,00 + 1.000,00 (el sumando negativo no descuenta: suelo por sumando) | $1,000.00 |
| `[1.0, 1.0]` | 1.000,00 × 2 | $2,000.00 |
| `[1.0, 0.5]` | 1.000,00 + 500,00 | $1,500.00 |
| `[0.25, 0.25, 0.25, 0.25]` | 250,00 × 4 | $1,000.00 |
| `[1.0, 0.5, 0.25, 0.125, 0.0625]` | 1.000,00 + 500,00 + 250,00 + 125,00 + 62,50 | $1,937.50 |
| cuatro inmuebles al 100 % | 1.000,00 × 4 | $4,000.00 |
| cinco inmuebles al 100 % | 1.000,00 × 5 | $5,000.00 |
| cinco inmuebles al 50 % | 500,00 × 5 (cada uno computa como una unidad, art. 16.3.c) | $2,500.00 |

### 3.3 Redondeo único (ADR 003 §3.d)

| Inmuebles (`ownership_share`) | Suma exacta en `decimal` | Una sola conversión | Redondeando cada sumando (prohibido) |
| :--- | :--- | ---: | ---: |
| `[0.333333, 0.333333, 0.333333]` | 333,333 × 3 = 999,999 | **$1,000.00** | 333,33 × 3 = $999.99 |
| `[0.000004, 0.000004]` | 0,004 + 0,004 = 0,008 | **$0.01** | 0,00 + 0,00 = $0.00 |

Las dos filas son discriminadores: la primera separa la suma en `decimal` de la suma de sumandos ya
redondeados, y la segunda hace lo mismo por abajo, sobre la frontera `$0` / `$0.01`. Se eligen
coeficientes que no caen en un empate exacto de medio céntimo, para que el resultado no dependa del
modo de redondeo.

## 4. Fronteras del ticket (`boundary_thresholds`)

| Frontera del backlog | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| $1,000.00 (art. 16.1, importe por inmueble) | `ownership_share` 0,99999 → 999,99 → **$999.99** | 1,0 → **$1,000.00** | 1,00001 → acotado a 1 → **$1,000.00** (sin la cota del ADR 003 §3.e.2 serían 1.000,01) |
| cinco inmuebles (art. 16.3.c) | cuatro inmuebles → **$4,000.00** | cinco inmuebles → **$5,000.00** | seis inmuebles: fuera del contrato (precondición «cinco como máximo»), no se puede asertar desde aquí (§6) |
| $0.00 (suelo, ADR 003 §4.1) | no hay importe negativo admisible: el suelo es $0.00 | `ownership_share` 0 → **$0.00** | `ownership_share` 0,00001 → 0,01 → **$0.01** |

El umbral de 1.000,00 no se puede rebasar en este contrato —el único multiplicador es el porcentaje de
participación, acotado en `[0, 1]`—, así que el punto `u + 0,01` se prueba por la vía del porcentaje
(1,00001) y el fichero documenta el valor 1.000,01 que produciría sin la cota.

## 5. Clases de entrada declaradas

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `empty_and_singleton_list` |lista vacía (`0` inmuebles → `$0.00`) y listas de un solo inmueble (al 100 % → `$1,000.00`, al 50 % → `$500.00`, al 0 % → `$0.00`) |
| `zero_divisor` | `-- ownership_share: 0.0` en la lista de un solo inmueble: el porcentaje que prorratea vale 0, el producto es 0,00 y la deducción es `$0.00` sin dividir por cero |
| `negative_money` (no declarada, pero probada) | `ownership_share` negativa `-0.5`, sola y mezclada con una positiva: se acota a 0 y el sumando no resta (`$0.00` y `$1,000.00`) |
| `boundary_dates` (no declarada) | no aplica: el contrato no tiene ninguna entrada de fecha. Los plazos del artículo —seis meses desde la adquisición (art. 16.1, párrafo segundo), tres años de duración efectiva y seis meses de expectativa de alquiler (art. 16.3.a)— son condiciones del llamador (§6) |

## 6. Qué **no** se puede probar con esta interfaz (y por qué)

1. **El sexto inmueble (art. 16.3.c).** La `catala-metadata` congelada declara la lista como
   precondición del llamador («cinco como máximo») y el *scope* no recibe el número de inmuebles del
   contribuyente, así que no hay entrada con la que tantear el tope: se prueba el límite por arriba
   con cinco inmuebles ($5,000.00) y se documenta que seis quedan fuera del contrato. Queda anotado en
   el cierre JSON.
2. **La unicidad por inmueble y el «primer periodo impositivo en el que la vivienda sea arrendada»
   (art. 16.2).** No hay entrada temporal: quien llama entrega cada inmueble una sola vez y en el
   ejercicio que corresponde. Una lista con el mismo inmueble repetido sería un error del llamador y
   el *scope* no puede detectarlo.
3. **La imputación de renta inmobiliaria del art. 85 LIRPF en el periodo impositivo anterior**
   (art. 16.1, párrafo primero), la **adquisición con destino al arrendamiento en seis meses**
   (art. 16.1, párrafo segundo), la **duración de tres años** y la **cadena de contratos con
   expectativa de alquiler** (art. 16.3.a), la **exclusión del cónyuge y de los parientes hasta el
   tercer grado** (art. 16.3.b), la **no consideración de actividad económica** y la **radicación en
   Canarias**: todas son condiciones de derecho que el llamador resuelve antes de construir la lista.
   Este fichero no las puede probar porque no son entradas del *scope* (no hay booleano ni fecha).
4. **La escala autonómica y la columna «cuota íntegra» del cuadro del BOE.** El ticket W2-CA-10 no
   modela ninguna escala: la `catala-metadata` congelada declara un solo *scope* de deducción, sin
   bases liquidables ni tramos, así que aquí no hay ningún límite de tramo que frontera; es el ticket
   de `Canarias_scale`.
5. **Los límites del art. 18.1 y del art. 18.2** (la suma de las deducciones del capítulo no supera la
   cuota íntegra autonómica y no se aplica más de una deducción del capítulo sobre un mismo bien): no
   viven en este *scope*, sino en `Canarias_deduction_limits` y `Canarias_tax_liability`. Aquí se prueba
   que la salida publica el importe íntegro de la deducción, sin recortarlo.
6. **El art. 16.4** (integración en el ejercicio del incumplimiento con intereses de demora) no es un
   cálculo de la deducción sino una regularización de un ejercicio posterior: fuera del contrato.

## 7. Casos

Los literales de la estructura se escriben cualificados con el módulo, como el resto de ficheros de
prueba del repositorio: `Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket`
con su único campo `ownership_share`.

### 7.1 Lista vacía y listas de un solo inmueble (`empty_and_singleton_list`)

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Empty_List_0_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Empty_List_0_00:
  # empty_and_singleton_list: art. 16.1, «1.000 euros por cada uno de estos bienes inmuebles».
  # Sin inmuebles en la lista no hay sumando: 0 × 1.000,00 = 0,00.
  definition result.placed_properties equals
      []
  assertion result.rental_market_placement_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Singleton_Full_1000_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Singleton_Full_1000_00:
  # empty_and_singleton_list: un inmueble con el 100 % de la propiedad.
  # Art. 16.1 + art. 16.2: 1.000,00 × 1 = 1.000,00.
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 }]
  assertion result.rental_market_placement_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Singleton_Half_500_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Singleton_Half_500_00:
  # Art. 16.2: «El importe de la deducción se prorrateará en función del porcentaje de
  # participación»: 1.000,00 × 0,5 = 500,00.
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.5 }]
  assertion result.rental_market_placement_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Singleton_Zero_Share_0_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Singleton_Zero_Share_0_00:
  # zero_divisor: el porcentaje que prorratea vale 0 (inmueble en usufructo ajeno / sin cuota).
  # Art. 16.2: 1.000,00 × 0 = 0,00; el producto no divide por cero y la salida cae en el suelo.
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.0 }]
  assertion result.rental_market_placement_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Singleton_Negative_Share_0_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Singleton_Negative_Share_0_00:
  # negative_money sobre el porcentaje: -0,5 se acota a 0 (ADR 003 §3.e.2).
  # Art. 16.2: 1.000,00 × 0 = 0,00; suelo por sumando del ADR 003 §4.1.
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: -0.5 }]
  assertion result.rental_market_placement_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Singleton_Share_Above_One_1000_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Singleton_Share_Above_One_1000_00:
  # Un porcentaje de participación superior a 1 se acota a 1 (ADR 003 §3.e.2).
  # Art. 16.1: el importe por inmueble no puede pasar de 1.000,00; sin la cota daría 1.000,01.
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.00001 }]
  assertion result.rental_market_placement_deduction = $1,000.00
```

### 7.2 Frontera del importe por inmueble ($1,000.00)

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Threshold_Minus_0_01_999_99:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Threshold_Minus_0_01_999_99:
  # Frontera u - 0,01 del umbral de $1,000.00 (art. 16.1) por la vía del porcentaje.
  # Art. 16.2: 1.000,00 × 0,99999 = 999,99 exacto, sin redondeo.
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.99999 }]
  assertion result.rental_market_placement_deduction = $999.99
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Threshold_Exact_1000_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Threshold_Exact_1000_00:
  # Frontera u del umbral de $1,000.00: el porcentaje exacto del 100 %.
  # Art. 16.1 + art. 16.2: 1.000,00 × 1 = 1.000,00.
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 }]
  assertion result.rental_market_placement_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Threshold_Plus_0_01_Clamped_1000_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Threshold_Plus_0_01_Clamped_1000_00:
  # Frontera u + 0,01 del umbral de $1,000.00: 1.000,00 × 1,00001 = 1.000,01.
  # El ADR 003 §3.e.2 acota el porcentaje a 1, así que el art. 16.1 manda: 1.000,00.
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.00001 }]
  assertion result.rental_market_placement_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Share_Just_Below_Half_499_99:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Share_Just_Below_Half_499_99:
  # Art. 16.2: 1.000,00 × 0,49999 = 499,99 exacto (la cuota justo por debajo del 50 %).
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.49999 }]
  assertion result.rental_market_placement_deduction = $499.99
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Share_Just_Above_Half_500_01:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Share_Just_Above_Half_500_01:
  # Art. 16.2: 1.000,00 × 0,50001 = 500,01 exacto (la cuota justo por encima del 50 %).
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.50001 }]
  assertion result.rental_market_placement_deduction = $500.01
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Share_Third_333_33:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Share_Third_333_33:
  # Art. 16.2: 1.000,00 × 0,333333 = 333,333 → 333,33 (una sola conversión a `money`).
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.333333 }]
  assertion result.rental_market_placement_deduction = $333.33
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Share_Two_Thirds_666_67:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Share_Two_Thirds_666_67:
  # Art. 16.2: 1.000,00 × 0,666667 = 666,667 → 666,67.
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.666667 }]
  assertion result.rental_market_placement_deduction = $666.67
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Share_One_Cent_0_01:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Share_One_Cent_0_01:
  # Frontera $0 / $0,01 del suelo (ADR 003 §4.1): 1.000,00 × 0,00001 = 0,01 exacto.
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.00001 }]
  assertion result.rental_market_placement_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Share_Below_One_Cent_0_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Share_Below_One_Cent_0_00:
  # Frontera $0 / $0,01 por abajo: 1.000,00 × 0,000001 = 0,001 → 0,00.
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.000001 }]
  assertion result.rental_market_placement_deduction = $0.00
```

### 7.3 Redondeo único por declaración (ADR 003 §3.d)

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Rounding_Three_Thirds_1000_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Rounding_Three_Thirds_1000_00:
  # redondeo único (ADR 003 §3.d): los tres sumandos se suman en `decimal`
  # (333,333 × 3 = 999,999) y se convierten a `money` una sola vez → 1.000,00.
  # Redondear cada sumando daría 333,33 × 3 = 999,99, que el ADR 003 §3.d prohíbe.
  definition result.placed_properties equals
      [
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.333333 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.333333 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.333333 }]
  assertion result.rental_market_placement_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Rounding_Two_Tiny_Shares_0_01:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Rounding_Two_Tiny_Shares_0_01:
  # redondeo único por abajo: 0,004 + 0,004 = 0,008 → 0,01 con una sola conversión.
  # Redondear cada sumando daría 0,00 + 0,00 = 0,00.
  definition result.placed_properties equals
      [
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.000004 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.000004 }]
  assertion result.rental_market_placement_deduction = $0.01
```

### 7.4 Sumas de varios inmuebles

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Negative_Share_Does_Not_Reduce_1000_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Negative_Share_Does_Not_Reduce_1000_00:
  # Art. 16.2 con suelo por sumando (ADR 003 §4.1): el primer inmueble aporta 0,00 porque su
  # cuota se acota a 0, y el segundo sus 1.000,00; el negativo no descuenta del total.
  # 0,00 + 1.000,00 = 1.000,00.
  definition result.placed_properties equals
      [
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: -0.5 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 }]
  assertion result.rental_market_placement_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Three_Zero_Shares_0_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Three_Zero_Shares_0_00:
  # Tres inmuebles con cuota cero: 0,00 + 0,00 + 0,00 = 0,00.
  definition result.placed_properties equals
      [
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.0 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.0 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.0 }]
  assertion result.rental_market_placement_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Two_Properties_2000_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Two_Properties_2000_00:
  # Art. 16.1: «1.000 euros por cada uno de estos bienes inmuebles»: 1.000,00 × 2 = 2.000,00.
  definition result.placed_properties equals
      [
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 }]
  assertion result.rental_market_placement_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Full_And_Half_1500_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Full_And_Half_1500_00:
  # Art. 16.2: 1.000,00 × 1 + 1.000,00 × 0,5 = 1.000,00 + 500,00 = 1.500,00.
  definition result.placed_properties equals
      [
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.5 }]
  assertion result.rental_market_placement_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Four_Quarters_1000_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Four_Quarters_1000_00:
  # Cuatro inmuebles al 25 %: 250,00 × 4 = 1.000,00.
  definition result.placed_properties equals
      [
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.25 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.25 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.25 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.25 }]
  assertion result.rental_market_placement_deduction = $1,000.00
```

### 7.5 Frontera del tope de cinco inmuebles (art. 16.3.c)

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Five_Properties_Mixed_1937_50:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Five_Properties_Mixed_1937_50:
  # Cinco inmuebles, el máximo del art. 16.3.c), con cuotas distintas:
  # 1.000,00 + 500,00 + 250,00 + 125,00 + 62,50 = 1.937,50.
  definition result.placed_properties equals
      [
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.5 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.25 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.125 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.0625 }]
  assertion result.rental_market_placement_deduction = $1,937.50
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Four_Properties_4000_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Four_Properties_4000_00:
  # Frontera del tope de cinco inmuebles (art. 16.3.c) por abajo: cuatro inmuebles al 100 %.
  # 1.000,00 × 4 = 4.000,00.
  definition result.placed_properties equals
      [
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 }]
  assertion result.rental_market_placement_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Five_Properties_Full_5000_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Five_Properties_Full_5000_00:
  # Frontera u del tope del art. 16.3.c): cinco inmuebles, «un máximo de cinco inmuebles».
  # 1.000,00 × 5 = 5.000,00. Un sexto inmueble queda fuera del contrato (§6).
  definition result.placed_properties equals
      [
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 1.0 }]
  assertion result.rental_market_placement_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA10_Five_Properties_Half_Each_2500_00:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_Oracle_Canarias_W2CA10_Five_Properties_Half_Each_2500_00:
  # Art. 16.3.c), párrafo segundo: «cada uno computará como una unidad, con independencia del
  # porcentaje de titularidad». Cinco inmuebles al 50 % agotan el tope y aportan 500,00 cada uno:
  # 500,00 × 5 = 2.500,00.
  definition result.placed_properties equals
      [
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.5 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.5 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.5 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.5 };
       Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket { -- ownership_share: 0.5 }]
  assertion result.rental_market_placement_deduction = $2,500.00
```
### 7.5 Varios inmuebles y su suma

Los casos de este fichero cubren las dos clases de entrada declaradas por el ticket
(`empty_and_singleton_list` y `zero_divisor`), las tres fronteras del umbral de $1,000.00 y las
tres del tope de cinco inmuebles, con el cálculo a mano escrito al lado de cada aserción.
