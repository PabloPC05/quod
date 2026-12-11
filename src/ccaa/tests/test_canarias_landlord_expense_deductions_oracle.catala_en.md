> Using Canarias_landlord_expense_deductions

# Tests (Oracle) — W2-CA-09 Deducciones del arrendador: adecuación del inmueble arrendado y primas de seguros de impago

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §2.2). No se ha leído el módulo del Coder ni su fichero de tests: si un caso falla, el
hallazgo es que la implementación o la `catala-metadata` congelada no reproducen el BOE, y se escala
con el cierre JSON del ticket. Ningún caso se ajusta a la implementación.

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (norma `BOC-j-2009-90008`, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`), artículos **15 ter** (líneas 617-639) y **15 quater**
(líneas 641-655). La interfaz que se prueba es la `catala-metadata` congelada por el Planner, huella
`ab22dfbc689ec8a36d06740bc31a242ef72eee8e5e57900de1da4b18deff5375`:

- `CanariasRentedPropertyExpense`: `deductible_expenses content money`, `ownership_share content decimal`.
- `CanariasRentalPropertyPreparationDeduction`: `rented_properties content list of CanariasRentedPropertyExpense`,
  `internal property_deductions content list of decimal`, `output rental_property_preparation_deduction content money`.
- `CanariasRentDefaultInsuranceDeduction`: `insurance_premiums content money`,
  `monthly_rent content money`, `internal monthly_rent_limit_met content boolean`,
  `internal deduction_before_limit content decimal`, `output rent_default_insurance_deduction content money`.

## 0. Texto de partida (cita literal)

###### Artículo 15 ter. Deducción por gastos derivados de la adecuación de un inmueble con destino al arrendamiento como vivienda habitual.

1\. Los contribuyentes podrán deducir el 10 % de las cantidades satisfechas en el periodo impositivo de los gastos de reparación y conservación, así como cualquier otro necesario para que un inmueble se encuentre en condiciones de ser arrendado, gastos de formalización de contratos de arrendamiento, gastos de primas de seguros por daños e impagos y los gastos necesarios para la obtención de certificados de eficiencia energética.

2\. La base de esta deducción estará constituida por las cantidades justificadas con factura, que deberá cumplir todas las condiciones establecidas en el Reglamento por el que se regulan las obligaciones de facturación aprobado por el Real Decreto 1619/2012, de 30 de noviembre. La factura recibida por el contribuyente deberá conservarse durante el plazo de prescripción.

3\. El límite máximo de deducción es de 150 euros tanto en tributación individual como en tributación conjunta, por inmueble arrendado.

Cuando dos o más contribuyentes tengan derecho a esta deducción, su importe se prorrateará entre ellos en función del porcentaje de participación en la propiedad o usufructo del inmueble.

4\. La deducción solo resultará aplicable a los arrendamientos de vivienda previstos en el artículo 2 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos.

5\. En caso de incurrir en gastos de reparación y conservación del inmueble, la aplicación de la presente deducción queda condicionada a la declaración por parte del contribuyente del número de identificación fiscal del prestador de los servicios y de su importe anual.

6\. La presente deducción es incompatible con la deducción por gastos en primas de seguros de crédito para cubrir impagos de rentas de arrendamientos de vivienda regulada en el artículo 15 quater del presente texto refundido, no pudiendo aplicarse sobre las mismas cantidades ambas deducciones.

###### Artículo 15 quater. Deducción autonómica por gastos en primas de seguros de crédito para cubrir impagos de rentas de arrendamientos de vivienda.

Se establece una deducción del 75% de los gastos satisfechos por el contribuyente durante el ejercicio en concepto de primas de seguros de crédito que cubran total o parcialmente el impago de las rentas a las que el contribuyente tenga derecho por razón del arrendamiento de un bien inmueble, situado en Canarias, a un tercero destinado a vivienda, con un máximo de 150 euros anuales, siempre y cuando se cumplan los siguientes requisitos:

a) Que la duración del contrato de arrendamiento de vivienda con un mismo arrendatario sea igual o superior a un año.

b) Que se haya constituido el depósito de la fianza a la que se refiere el artículo 36.1 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, a favor del órgano competente de la Administración de la Comunidad Autónoma de Canarias.

c) Que el contribuyente declare en el impuesto sobre la renta de las personas físicas el rendimiento derivado de las rentas del arrendamiento de la vivienda como rendimientos del capital inmobiliario.

d) Que el arrendador esté al corriente de sus obligaciones fiscales e identifique en sus declaraciones de IRPF al arrendatario y el número de referencia catastral del bien arrendado.

e) Que el importe mensual del arrendamiento no sea superior a 800 euros.

Las notas de consolidación de las dos ristras de `<small>` (Decreto-ley 1/2025, Ley 5/2024, Ley
19/2019 y Ley 4/2018) se excluyen aquí citándolas: fijan la vigencia de la redacción, no el cálculo.

## 1. Cuentas a mano

### 1.1 Redondeo, suelo y composición

Toda la cadena se compone en `decimal` y se convierte a `money` **una sola vez por resultado legal**
(ADR 003 §3.c.1 y §3.d.1). El redondeo de `money` en Catala 1.3.2 es al céntimo más próximo, mitad
alejándose de cero (`src/core/fiscal_types.catala_en.md` §4): `0,005 → 0,01` y `0,045 → 0,05`, no al
par ni por truncamiento. Los topes (`$150.00`, `$800.00`) son importes legales y se comparan en
`money` con el valor exacto (ADR 003 §3.b). Toda deducción en cuota es una minoración y se acota en
`$0`, y el suelo se aplica **a cada sumando por separado** (ADR 003 §4.1). La cuota de titularidad
prorratea y se acota en `[0, 1]` (ADR 003 §3.e.2).

### 1.2 Art. 15 ter — 10 % con 150,00 por inmueble

El tope es «por inmueble arrendado», y el apartado 3 añade que «su importe se prorrateará entre
ellos en función del porcentaje de participación». La deducción de cada inmueble se compone así:

    d_i = max(0, min(0,10 × gastos_i, 150,00) × cuota_i)

y el total es la suma de las `d_i`. El tope se aplica **antes** del prorrateo y se agota una sola vez
por finca: si se prorrateara primero, dos cotitulares al 50 % de un inmueble con 3.000,00 de gastos
deducirían 150,00 cada uno (300,00 por finca), contra el límite legal de 150,00 por inmueble. Esa es
la discriminación del caso `Prep_Prorate_Half_Above_Cap` (75,00 y no 150,00) y la de
`Prep_Two_Properties_Both_Capped` (300,00: dos fincas, dos topes).

El tope de 150,00 se alcanza con 1.500,00 de gastos (150,00 ÷ 0,10). Como el 10 % de un importe con
dos decimales siempre tiene tres decimales, ±0,01 de **deducción** son ±0,10 de gasto:

| Gasto del inmueble | Cadena exacta en `decimal` | Tope | `money` |
| ---: | :--- | :--- | ---: |
| `$0.00` | 0,10 × 0,00 = 0,000 | no interviene | $0.00 |
| `$0.05` | 0,005 (media unidad de céntimo) | no interviene | $0.01 |
| `$1,000.00` | 100,000 | no interviene | $100.00 |
| `$1,234.54` | 123,454 | no interviene | $123.45 |
| `$1,234.55` | 123,455 (mitad exacta, alejándose de cero) | no interviene | $123.46 |
| `$1,499.90` | 149,990 | no interviene (u − 0,01 de la deducción) | $149.99 |
| `$1,499.95` | 149,995 | no interviene: el tope no la recorta | $150.00 |
| `$1,500.00` | 150,000 | igualdad, el tope no recorta | $150.00 |
| `$1,500.10` | 150,010 | recorta (u + 0,01) | $150.00 |
| `$50,000.00` | 5.000,000 | recorta | $150.00 |
| `−$1,000.00` | −100,000 | suelo | $0.00 |

Prorrateo, con el tope ya aplicado (`s` = `ownership_share`):

| Gastos | `s` | `min(0,10 × gastos, 150,00)` | × `s` | `money` |
| ---: | ---: | ---: | ---: | ---: |
| `$3,000.00` | 0,5 | 150,000 | 75,0000 | $75.00 |
| `$1,000.00` | 0,5 | 100,000 | 50,0000 | $50.00 |
| `$3,000.00` | 0,25 | 150,000 | 37,5000 | $37.50 |
| `$1,500.00` | 0,3333 | 150,000 | 49,9950 (mitad exacta) | $50.00 |
| `$3,000.00` | 0,0 | 150,000 | 0,0000 | $0.00 |
| `$3,000.00` | −0,5 | 150,000 | acotado a 0 | $0.00 |
| `$3,000.00` | 1,5 | 150,000 | acotado a 1 → 150,0000 | $150.00 |

Agregados y redondeo del total:

| Lista | Cuentas | `money` |
| :--- | :--- | ---: |
| dos inmuebles 3.000,00 al 100 % | 150,00 + 150,00 | $300.00 |
| dos inmuebles 1.000,00 y 500,00 | 100,00 + 50,00 | $150.00 |
| 1.000,00 y −500,00 | 100,00 + 0,00 (suelo del sumando) | $100.00 |
| tres inmuebles 333,33 | 3 × 33,333 = 99,999 | $100.00 |
| dos inmuebles 1.234,56 | 2 × 123,456 = 246,912 | $246.91 |

Las dos últimas filas fijan la unidad de redondeo: **el resultado legal del *scope* es el total**, así
que las deducciones de las fincas se arrastran en `decimal` y se convierten a `money` una sola vez,
en el último paso (ADR 003 §3.c.1 y §3.d.1, que `AGENTS.md` §5.4 hace obligatorio). El §3.c.2 no
ampara redondear finca a finca: el importe que el art. 15 ter.3 nombra con dos decimales es el
**tope** de 150,00 por inmueble, que es una comparación en `decimal`, no el importe deducible de cada
finca, que la ley no publica como cifra cerrada. Redondear por inmueble daría 33,33 × 3 = `$99.99` y
123,46 × 2 = `$246.92`, un céntimo por debajo y por encima del total exacto. Es también lo que indica
el `internal property_deductions content list of decimal` de la spec congelada: la lista se conserva
exacta para sumarla antes de convertir.

### 1.3 Art. 15 quater — 75 % con 150,00 anuales bajo el umbral de 800,00 mensuales

    d = 0 si importe_mensual > $800.00
    d = max(0, min(0,75 × primas, 150,00)) en el resto de los casos

El umbral es una condición de la base, no un tope del importe: por encima de 800,00 mensuales la
deducción es `$0.00` aunque las primas sean enormes. La letra e) dice «no sea superior a 800 euros»,
así que 800,00 exactos **sí** cumplen (ADR 003 §1.1). El tope de 150,00 se alcanza con 200,00 de
primas (150,00 ÷ 0,75).

| Primas | Importe mensual | Cadena exacta en `decimal` | `money` |
| ---: | ---: | :--- | ---: |
| `$0.00` | `$0.00` | 0,000 | $0.00 |
| `$0.02` | `$800.00` | 0,015 (mitad exacta) | $0.02 |
| `$0.05` | `$800.00` | 0,0375 | $0.04 |
| `$0.06` | `$800.00` | 0,045 (mitad exacta; truncar daría $0.04) | $0.05 |
| `$1.00` | `$800.00` | 0,750 | $0.75 |
| `$100.00` | `$799.99` | 75,000 (u − 0,01 del umbral) | $75.00 |
| `$100.00` | `$800.00` | 75,000 (u del umbral, «no superior») | $75.00 |
| `$100.00` | `$800.01` | condición incumplida (u + 0,01) | $0.00 |
| `$100.00` | `$0.00` | 75,000 | $75.00 |
| `$100.00` | `$2,000.00` | condición incumplida | $0.00 |
| `$199.99` | `$800.00` | 149,9925 (u − 0,01 de la deducción) | $149.99 |
| `$200.00` | `$800.00` | 150,000 (igualdad con el tope) | $150.00 |
| `$200.01` | `$800.00` | 150,0075, recorta | $150.00 |
| `$1,000.00` | `$800.00` | 750,000, recorta | $150.00 |
| `$1,000.00` | `$800.01` | condición incumplida: el tope no rescata nada | $0.00 |
| `−$100.00` | `$800.00` | −75,000, suelo | $0.00 |

### 1.4 Umbrales del backlog que no son fronteras de este cálculo

- **`10 %` y `75 %`** son los porcentajes de cada deducción: no se «cruzan», se fijan con un caso en
  el que el porcentaje equivocado da otra cifra (1.000,00 → `$100.00`, no `$750.00`; 100,00 →
  `$75.00`, no `$10.00`).
- **`$150.00`** es tope de **deducción** en los dos artículos, así que su frontera se traduce en
  importe de la base (1.500,00 al 10 %; 200,00 al 75 %) y está en las tablas de §1.2 y §1.3.
- **`$800.00`** es un umbral de **importe mensual**, y ahí sí hay frontera directa en `u−0,01`, `u` y
  `u+0,01`.
- La **escala autonómica** y la columna «cuota íntegra» del cuadro del BOE no aparecen en los
  arts. 15 ter ni 15 quater: la escala de Canarias es el ticket W2-CA-01 (`Canarias_scale`, cubierto
  en `test_canarias_scale_oracle.catala_en.md`). Aquí no se duplica ni se inventa.
- Los dos `internal` de la spec (`property_deductions`, `monthly_rent_limit_met`,
  `deduction_before_limit`) no son salidas declaradas del *scope* y no se aseveran directamente:
  las tres magnitudes quedan fijadas por la salida de cada escenario.

### 1.5 Clases de entrada

- **empty_and_singleton_list**: lista vacía y lista de un solo inmueble (incluido el inmueble de
  gasto `$0.00`), más listas de dos y tres elementos.
- **negative_money**: gastos `−$1.000,00` y primas `−$100.00` llevan la deducción al suelo `$0.00`,
  y una lista mixta prueba que el suelo es por sumando y no solo del total.
- **zero_divisor**: ni el art. 15 ter ni el 15 quater dividen por nada, y el backlog deja
  `zero_divisor_fields` vacío. La evidencia se aporta por los dos caminos que sí existen: una cuota
  de titularidad `0,0` (factor nulo del prorrateo) y un par de entradas a cero (primas `$0.00` con
  un arrendamiento de `$0.00` mensuales) que no deben romper ni inventar importe.
- **boundary_dates**: no aplicable. El contrato congelado no recibe ninguna fecha; el devengo del
  art. 12 LIRPF y el plazo de prescripción de la factura (art. 15 ter.2) son precondiciones del
  llamador y no entran en el cálculo.

### 1.6 La incompatibilidad del art. 15 ter.6

El art. 15 ter.6 declara la deducción incompatible con la del art. 15 quater «no pudiendo aplicarse
sobre las mismas cantidades ambas deducciones». El contrato congelado no tiene ningún campo de
incompatibilidad ni un scope de cierre que las sume: cada scope calcula su deducción por separado.
La lectura que se prueba es la del **ADR 004 §2**, la elección entre deducciones incompatibles la
hace el contribuyente y entra como dato, de modo que el llamador entrega `$0` a la que no aplica. El
caso `Both_Scopes_Same_Amounts` documenta las dos cifras que el módulo da si el llamador no elige
(20,00 y 150,00 sobre las mismas 200,00 de primas), que es exactamente lo que el art. 15 ter.6
prohíbe; queda como duda en el cierre que no haya ningún punto del módulo que lo impida.

## 2. Casos — Art. 15 ter (`CanariasRentalPropertyPreparationDeduction`)

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Empty_List:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Empty_List:
  # empty_and_singleton_list: sin inmuebles arrendados no hay gasto que deducir ni tope
  # que agotar. La suma sobre la lista vacía es 0,00 y el suelo de ADR 003 §4.1 no
  # cambia nada.
  definition result.rented_properties equals
      []
  assertion result.rental_property_preparation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Singleton_Zero_Expenses:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Singleton_Zero_Expenses:
  # empty_and_singleton_list y frontera 0 del importe: un inmueble sin gastos
  # satisfechos deduplica 0,10 × 0,00 = 0,000. Un módulo que sumara un mínimo por
  # inmueble daría otra cosa.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $0.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Ten_Percent:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Ten_Percent:
  # Art. 15 ter.1: 10 % de 1.000,00 = 100,000. Un módulo que aplicara el 75 % del
  # art. 15 quater daría $750.00.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Rounding_Half_Cent_Up:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Rounding_Half_Cent_Up:
  # 0,10 × 0,05 = 0,005: media unidad de céntimo exacta, que se redondea alejándose
  # de cero (ADR 003 §3.d.1) a 0,01. Truncar daría $0.00.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $0.05 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Rounding_Half_Cent_Third_Decimal:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Rounding_Half_Cent_Third_Decimal:
  # 0,10 × 1.234,55 = 123,455: tercer decimal 5 y nada detrás, mitad exacta, sube a
  # 123,46. Truncar daría $123.45.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,234.55 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $123.46
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Rounding_Down:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Rounding_Down:
  # 0,10 × 1.234,54 = 123,454: tercer decimal 4, baja a 123,45. Redondear al alza
  # daría $123.46.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,234.54 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $123.45
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Cap_Below:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Cap_Below:
  # u − 0,01 del tope, expresado en la base: 0,10 × 1.499,90 = 149,990, un céntimo
  # por debajo de 150,00 y el tope del art. 15 ter.3 no interviene.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,499.90 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $149.99
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Cap_Granularity_Not_Binding:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Cap_Granularity_Not_Binding:
  # 0,10 × 1.499,95 = 149,995, que redondea a 150,00: el importe coincide con el tope
  # por redondeo y no porque el tope haya recortado nada. Es la granularidad del 10 %,
  # que impide tener una frontera limpia de la deducción en u ± 0,01 (por eso
  # `Prep_Cap_Below` usa 1.499,90, que da 149,99 exactos).
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,499.95 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Cap_At:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Cap_At:
  # u del tope: 0,10 × 1.500,00 = 150,000 exactos. Igualdad con el límite del art.
  # 15 ter.3, que no recorta.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,500.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Cap_Above:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Cap_Above:
  # u + 0,01 del tope: 0,10 × 1.500,10 = 150,010, recortado a 150,00. Un módulo sin
  # tope devolvería $150.01.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,500.10 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Cap_Far_Above:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Cap_Far_Above:
  # 0,10 × 50.000,00 = 5.000,000, muy por encima del tope. Art. 15 ter.3: 150,00.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $50,000.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Two_Properties_Both_Capped:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Two_Properties_Both_Capped:
  # El tope es «por inmueble arrendado»: dos fincas que lo agotan dan 150,00 + 150,00
  # = 300,00. Un tope único sobre la suma daría $150.00.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $3,000.00 -- ownership_share: 1.0 };
       Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $3,000.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Two_Properties_Below_Cap:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Two_Properties_Below_Cap:
  # 0,10 × 1.000,00 = 100,00 y 0,10 × 500,00 = 50,00; ninguna agota su tope y el
  # total coincide con el tope de una sola finca por casualidad: 150,00.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 1.0 };
       Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $500.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Half_Above_Cap:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Half_Above_Cap:
  # Art. 15 ter.3, párrafo 2.º: el importe acotado (150,00) se prorratea por la cuota
  # de titularidad. 150,00 × 0,5 = 75,000. Prorratear antes de acotar daría $150.00 y
  # dos cotitulares duplicarían el límite por inmueble.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $3,000.00 -- ownership_share: 0.5 }]
  assertion result.rental_property_preparation_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Half_Below_Cap:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Half_Below_Cap:
  # Sin que el tope intervenga: 0,10 × 1.000,00 = 100,00 y 100,00 × 0,5 = 50,000.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 0.5 }]
  assertion result.rental_property_preparation_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Quarter:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Quarter:
  # Cuota de un cuarto: 150,00 × 0,25 = 37,500. Cuatro cotitulares al 25 % suman los
  # 150,00 del límite por inmueble.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $3,000.00 -- ownership_share: 0.25 }]
  assertion result.rental_property_preparation_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Recurring_Fraction_Half_Cent:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Recurring_Fraction_Half_Cent:
  # Una cuota que no es un porcentaje redondo: 150,00 × 0,3333 = 49,9950, mitad
  # exacta que sube a 50,00 (ADR 003 §3.d.1). Redondear la cuota antes de multiplicar
  # daría 0,33 × 150,00 = 49,50.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,500.00 -- ownership_share: 0.3333 }]
  assertion result.rental_property_preparation_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Zero_Share:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Zero_Share:
  # zero_divisor: la cuota de titularidad es un factor del prorrateo y vale 0,0, así
  # que 150,00 × 0 = 0,000 sin ninguna división que romper. El inmueble no aporta
  # nada y el suelo no lo convierte en negativo.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $3,000.00 -- ownership_share: 0.0 }]
  assertion result.rental_property_preparation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Share_Negative_Clamped:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Share_Negative_Clamped:
  # Una cuota de participación negativa es un dato fuera de dominio, pero la fracción
  # que prorratea se acota en [0, 1] (ADR 003 §3.e.2) y, además, la deducción nunca
  # puede ser negativa (ADR 003 §4.1): 150,00 × (−0,5) → $0.00.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $3,000.00 -- ownership_share: -0.5 }]
  assertion result.rental_property_preparation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Share_Above_One_Clamped:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Prorate_Share_Above_One_Clamped:
  # Cuota 1,5 acotada a 1 (ADR 003 §3.e.2): 150,00 × 1 = 150,000, que es el tope del
  # art. 15 ter.3. Sin acotar daría $225.00 y el límite por inmueble quedaría roto.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $3,000.00 -- ownership_share: 1.5 }]
  assertion result.rental_property_preparation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Negative_Expenses:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Negative_Expenses:
  # negative_money: unos gastos de −1.000,00 dan 0,10 × (−1.000,00) = −100,000, que
  # no pueden aumentar la cuota (ADR 003 §4.1): la deducción es $0.00 y no −$100.00.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: -$1,000.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Mixed_Positive_And_Negative:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Mixed_Positive_And_Negative:
  # negative_money en un sumando: 0,10 × 1.000,00 = 100,00 y 0,10 × (−500,00) =
  # −50,00 acotado a 0,00. El suelo es por sumando (ADR 003 §4.1) y el total es
  # 100,00. Acotar solo el total daría $50.00.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 1.0 };
       Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: -$500.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Three_Properties_Single_Rounding:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Three_Properties_Single_Rounding:
  # Tres inmuebles con 333,33 cada uno: 0,10 × 333,33 = 33,333 por inmueble y el total
  # exacto es 3 × 33,333 = 99,999, que se convierte a `money` una sola vez y da
  # $100.00 (ADR 003 §3.c.1 y §3.d.1). Redondear cada finca antes de sumar daría
  # 33,33 × 3 = $99.99, un céntimo por debajo del total exacto.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $333.33 -- ownership_share: 1.0 };
       Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $333.33 -- ownership_share: 1.0 };
       Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $333.33 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Prep_Two_Properties_Single_Rounding:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
scope Test_Oracle_Canarias_W2CA09_Prep_Two_Properties_Single_Rounding:
  # Dos inmuebles con 1.234,56 cada uno: 0,10 × 1.234,56 = 123,456 y el total exacto
  # es 2 × 123,456 = 246,912, que se convierte una sola vez y da $246.91. Redondear
  # cada finca antes de sumar daría 123,46 × 2 = $246.92, un céntimo por encima.
  definition result.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,234.56 -- ownership_share: 1.0 };
       Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,234.56 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $246.91
```

## 3. Casos — Art. 15 quater (`CanariasRentDefaultInsuranceDeduction`)

Todos los casos suponen cumplidos los requisitos a) a d) del art. 15 quater (duración del contrato
de un año o más, fianza depositada a favor de la Comunidad Autónoma de Canarias, rentas declaradas
como rendimientos del capital inmobiliario y arrendador al corriente que identifica arrendatario y
referencia catastral): el contrato congelado no los recibe y son precondiciones del llamador
(ADR 003 §4.4). El umbral e) del importe mensual sí entra como dato y sí se prueba.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Zero_Premiums_And_Zero_Rent:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Zero_Premiums_And_Zero_Rent:
  # zero_divisor y frontera 0 de las dos entradas: primas 0,00 y arrendamiento
  # mensual 0,00. 0,75 × 0,00 = 0,000, el umbral de 800,00 se cumple con holgura y
  # no hay ninguna división que llevar a cero.
  definition result.insurance_premiums equals $0.00
  definition result.monthly_rent equals $0.00
  assertion result.rent_default_insurance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Monthly_Rent_At_Limit:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Monthly_Rent_At_Limit:
  # u del umbral de la letra e): «no sea superior a 800 euros» incluye los 800,00
  # exactos (ADR 003 §1.1), así que la deducción se calcula: 0,75 × 100,00 = 75,000.
  definition result.insurance_premiums equals $100.00
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Monthly_Rent_Below_Limit:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Monthly_Rent_Below_Limit:
  # u − 0,01 del umbral: 799,99 mensuales cumplen la letra e) y la deducción es
  # 0,75 × 100,00 = 75,000.
  definition result.insurance_premiums equals $100.00
  definition result.monthly_rent equals $799.99
  assertion result.rent_default_insurance_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Monthly_Rent_Above_Limit:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Monthly_Rent_Above_Limit:
  # u + 0,01 del umbral: 800,01 mensuales incumplen la letra e) y la deducción es
  # $0.00, no un importe prorrateado ni un tramo.
  definition result.insurance_premiums equals $100.00
  definition result.monthly_rent equals $800.01
  assertion result.rent_default_insurance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Monthly_Rent_Far_Above_Limit:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Monthly_Rent_Far_Above_Limit:
  # Arrendamiento de 2.000,00 mensuales: la letra e) no se cumple, sin más.
  definition result.insurance_premiums equals $100.00
  definition result.monthly_rent equals $2,000.00
  assertion result.rent_default_insurance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Monthly_Rent_Zero:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Monthly_Rent_Zero:
  # zero_divisor: un importe mensual de 0,00 es el extremo inferior del dominio y
  # cumple «no superior a 800». Si el módulo reconstruyera el mensual dividiendo una
  # renta anual, aquí tendría el divisor a cero; el contrato lo recibe ya mensual.
  # 0,75 × 100,00 = 75,000.
  definition result.insurance_premiums equals $100.00
  definition result.monthly_rent equals $0.00
  assertion result.rent_default_insurance_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Seventy_Five_Percent:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Seventy_Five_Percent:
  # El porcentaje del art. 15 quater: 0,75 × 1,00 = 0,750. Un módulo que aplicara el
  # 10 % del art. 15 ter daría $0.10.
  definition result.insurance_premiums equals $1.00
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $0.75
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Rounding_Half_Cent_Up:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Rounding_Half_Cent_Up:
  # 0,75 × 0,02 = 0,015: mitad exacta de céntimo, sube a 0,02 (ADR 003 §3.d.1).
  # Truncar daría $0.01.
  definition result.insurance_premiums equals $0.02
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Rounding_Half_Cent_Third_Decimal:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Rounding_Half_Cent_Third_Decimal:
  # 0,75 × 0,06 = 0,045: tercer decimal 5 exacto, sube a 0,05. Truncar o redondear al
  # par daría $0.04.
  definition result.insurance_premiums equals $0.06
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $0.05
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Singleton_One_Cent_Premium:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Singleton_One_Cent_Premium:
  # Un céntimo de primas: 0,75 × 0,01 = 0,0075, que redondea a 0,01. Es la frontera
  # inferior del importe junto al caso de primas 0,00.
  definition result.insurance_premiums equals $0.01
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Rounding_Below_Half:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Rounding_Below_Half:
  # 0,75 × 0,05 = 0,0375: tercer decimal 7, sube a 0,04.
  definition result.insurance_premiums equals $0.05
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $0.04
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Cap_Below:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Cap_Below:
  # u − 0,01 del tope, expresado en la base: 0,75 × 199,99 = 149,9925, un céntimo por
  # debajo de 150,00 y el máximo del art. 15 quater no interviene.
  definition result.insurance_premiums equals $199.99
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $149.99
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Cap_At:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Cap_At:
  # u del tope: 0,75 × 200,00 = 150,000 exactos, igualdad con «un máximo de 150 euros
  # anuales» que no recorta nada.
  definition result.insurance_premiums equals $200.00
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Cap_Above:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Cap_Above:
  # u + 0,01 del tope: 0,75 × 200,01 = 150,0075, recortado a 150,00. Sin tope daría
  # $150.01.
  definition result.insurance_premiums equals $200.01
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Cap_Far_Above:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Cap_Far_Above:
  # 0,75 × 1.000,00 = 750,000, muy por encima del máximo: 150,00 anuales.
  definition result.insurance_premiums equals $1,000.00
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Limit_Not_Met_With_Large_Premiums:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Limit_Not_Met_With_Large_Premiums:
  # El umbral de la letra e) manda sobre el importe: con 1.000,00 de primas (que sin
  # umbral darían el tope de 150,00) y 800,01 mensuales, la deducción es $0.00.
  definition result.insurance_premiums equals $1,000.00
  definition result.monthly_rent equals $800.01
  assertion result.rent_default_insurance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Ins_Negative_Premiums:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Ins_Negative_Premiums:
  # negative_money: primas de −100,00 dan 0,75 × (−100,00) = −75,000, que nunca puede
  # aumentar la cuota (ADR 003 §4.1): $0.00.
  definition result.insurance_premiums equals -$100.00
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $0.00
```

## 4. Caso conjunto — la incompatibilidad del art. 15 ter.6

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA09_Both_Scopes_Same_Amounts:
  output prep scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction
  output ins scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction
scope Test_Oracle_Canarias_W2CA09_Both_Scopes_Same_Amounts:
  # Las mismas 200,00 de primas de seguro de impago entran en los dos scopes: el
  # art. 15 ter.1 las mete en la base del 10 % y el art. 15 quater las grava al 75 %.
  # Art. 15 ter.6: «no pudiendo aplicarse sobre las mismas cantidades ambas
  # deducciones». Cada scope, por separado, da su cifra —0,10 × 200,00 = 20,000 y
  # 0,75 × 200,00 = 150,00— y es el llamador quien entrega $0 a una de las dos
  # (ADR 004 §2). Si un día el módulo suma las dos sobre las mismas 200,00 (170,00),
  # no habrá respetado el apartado 6.
  definition prep.rented_properties equals
      [Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $200.00 -- ownership_share: 1.0 }]
  definition ins.insurance_premiums equals $200.00
  definition ins.monthly_rent equals $800.00
  assertion prep.rental_property_preparation_deduction = $20.00
  assertion ins.rent_default_insurance_deduction = $150.00
```

## 5. Recapitulación de fronteras y clases

| Umbral del backlog | `u−0,01` | `u` | `u+0,01` |
| :--- | :--- | :--- | :--- |
| `$150.00` (art. 15 ter, por inmueble) | gastos 1.499,90 → `$149.99` | gastos 1.500,00 → `$150.00` | gastos 1.500,10 → `$150.00` |
| `$150.00` (art. 15 quater) | primas 199,99 → `$149.99` | primas 200,00 → `$150.00` | primas 200,01 → `$150.00` |
| `$800.00` (art. 15 quater e) | renta 799,99 → deducción sí | renta 800,00 → deducción sí | renta 800,01 → `$0.00` |
| `10 %` (art. 15 ter.1) | gastos 1.000,00 → `$100.00` (el 75 % daría `$750.00`) | porcentaje exacto | — |
| `75 %` (art. 15 quater) | primas 1,00 → `$0.75` (el 10 % daría `$0.10`) | porcentaje exacto | — |

| Clase de entrada | Casos |
| :--- | :--- |
| `empty_and_singleton_list` | `Prep_Empty_List`, `Prep_Singleton_Zero_Expenses`, `Prep_Two_Properties_Both_Capped`, `Prep_Three_Properties_Single_Rounding` |
| `negative_money` | `Prep_Negative_Expenses`, `Prep_Mixed_Positive_And_Negative`, `Ins_Negative_Premiums` |
| `zero_divisor` | `Prep_Prorate_Zero_Share`, `Ins_Zero_Premiums_And_Zero_Rent`, `Ins_Monthly_Rent_Zero` |

Fronteras de `$0` en `$0` y `$0.01`: `Prep_Singleton_Zero_Expenses` y
`Prep_Rounding_Half_Cent_Up` (`$0.05 → $0.01`), `Ins_Zero_Premiums_And_Zero_Rent` y
`Ins_Singleton_One_Cent_Premium` (`$0.01 → 0,0075 → $0.01`).
