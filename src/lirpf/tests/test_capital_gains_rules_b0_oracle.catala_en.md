> Using Capital_gains_rules

# Tests (Oracle) — Bloque 0: simetría del art. 37.1.b) LIRPF (B0-A) y contrato de entradas del prorrateo (B0-B)

Oracle ciego de los tickets `B0-A` y `B0-B` del Bloque 0 (`docs/bloque0_backlog.json`), sobre el
scope `CapitalGainsOrLoss` del módulo `Capital_gains_rules`. Los valores esperados de este fichero
están deducidos **a mano** del texto legal fijado y de la spec congelada, con la aritmética escrita
al lado de cada caso; **no** proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Ningún caso
se ha ajustado a la implementación: si un valor no cuadra, se escala con el cierre JSON.

Texto fijado: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764), arts. 34, 35, 36
y 37.1.a)–b). Interfaz probada: la `catala-metadata` congelada en `docs/bloque0_backlog.json`
(`planner_freeze.catala_metadata`, huella
`2427d19a3c258a584243e96ca9bbc0145d379088e90d7534b385603549215933`).

Los dos artículos en juego:

- **Art. 37.1.b), párrafo quinto** (B0-A): «El valor de transmisión así calculado se tendrá en cuenta
  para determinar el valor de adquisición de los valores o participaciones que corresponda al
  adquirente». La salida `acquirer_acquisition_amount` recibe ese «valor de transmisión así
  calculado», es decir el valor **bruto** de la regla especial (el mayor del importe real y del
  suelo), y **no** el valor neto del transmitente: los gastos y tributos que el art. 35.2 descuenta
  «en cuanto resulten satisfechos por el transmitente» son suyos y no del adquirente.
- **Art. 37.1.b), párrafos tercero y cuarto** (B0-B): el suelo es «el valor del patrimonio neto **que
  corresponda a los valores transmitidos**» y «el que resulte de capitalizar al tipo del 20 por
  ciento el promedio de los resultados de los tres ejercicios sociales cerrados», también en la parte
  que corresponda a los valores transmitidos. El prorrateo lo hace quien llama; el scope no divide.

## 1. Regla de cálculo que fijan los casos

Cadena del transmitente, con las reglas ya existentes de W1-08 y los arts. 34 a 37:

- `real_acquisition_amount` = importe real de la adquisición (art. 35.1.a; en la lucrativa, el mínimo
  entre el valor del ISD y el de mercado, art. 36).
- `acquisition_value` = `real_acquisition_amount` + `investment_and_improvement_costs` +
  `acquisition_expenses_and_taxes` − `amortizations` (art. 35.1.b).
- `real_transmission_amount` = `transmission_amount` en la onerosa; en la lucrativa, el mínimo entre
  `isd_transmission_value` y `normal_market_value` (art. 36).
- `capitalized_three_year_average` = `three_year_average_results` / 20 % = × 5 (art. 37.1.b, párrafo
  cuarto). En céntimos la multiplicación por 5 es exacta, así que la capitalización no introduce
  redondeo propio; el redondeo único por operación de `money` (ADR 003 §3.d) no mueve ningún caso.
- `transmission_value_floor` = el suelo aplicable: `normal_market_value` (art. 35.2, párrafo segundo)
  en los demás elementos y en la transmisión lucrativa; `quotation_value` en valores admitidos
  onerosos (art. 37.1.a); máx(`net_equity_value`, `capitalized_three_year_average`) en valores no
  admitidos onerosos **sin** prueba de partes independientes (art. 37.1.b); con esa prueba, el suelo
  vuelve a ser `normal_market_value`.
- `gross_transmission_value` = máx(`real_transmission_amount`, `transmission_value_floor`).
- `transmission_value` = `gross_transmission_value` − `transmission_expenses_and_taxes`.
- `capital_gain_or_loss` = `transmission_value` − `acquisition_value` en la transmisión (art. 34.1.a);
  = `normal_market_value` si `is_transmission = false` (art. 34.1.b).
- `acquirer_acquisition_amount` = `Present content gross_transmission_value` solo si
  `is_transmission = true` **y** `transmission_title = Onerous` **y**
  `asset_kind = UnlistedSecurity`; `Absent` en cualquier otro caso (B0-A).

## 2. Umbrales y puntos probados

Umbral del bloque: `u = $100,000.00`, el suelo del art. 37.1.b) en los casos de control. Los cuatro
puntos de `AGENTS.md` §3 son `$0`, `u − 0.01 = $99,999.99`, `u = $100,000.00` y
`u + 0.01 = $100,000.01`, aplicados al **precio pactado** frente a ese suelo. El valor de adquisición
del transmitente es en todos ellos `$88,000.00`, de modo que la ganancia de la columna es el valor
bruto de transmisión menos 88.000,00.

**B0-A** — patrimonio neto de los valores transmitidos `$100,000.00` y promedio de resultados `$0.00`
(capitalizado `$0.00`), suelo `$100,000.00`:

| Punto | `transmission_amount` | `gross_transmission_value` | `capital_gain_or_loss` | `acquirer_acquisition_amount` |
| --- | --- | --- | --- | --- |
| `$0` | $0.00 | $100,000.00 | $12,000.00 | Present content $100,000.00 |
| `u − 0.01` | $99,999.99 | $100,000.00 | $12,000.00 | Present content $100,000.00 |
| `u` | $100,000.00 | $100,000.00 | $12,000.00 | Present content $100,000.00 |
| `u + 0.01` | $100,000.01 | $100,000.01 | $12,000.01 | Present content $100,000.01 |

**B0-B** — caso de control del prorrateo: sociedad con patrimonio neto `$1,000,000.00` y promedio de
resultados `$200,000.00`; se transmite el 10 %, luego `net_equity_value = $100,000.00` y
`three_year_average_results = $20,000.00` (capitalizado 20.000,00 × 5 = `$100,000.00`); el suelo es
`$100,000.00` por las dos vías a la vez:

| Punto | `transmission_amount` | `gross_transmission_value` | `capital_gain_or_loss` | `acquirer_acquisition_amount` |
| --- | --- | --- | --- | --- |
| `$0` | $0.00 | $100,000.00 | $12,000.00 | Present content $100,000.00 |
| `u − 0.01` | $99,999.99 | $100,000.00 | $12,000.00 | Present content $100,000.00 |
| `u` | $100,000.00 | $100,000.00 | $12,000.00 | Present content $100,000.00 |
| `u + 0.01` | $100,000.01 | $100,000.01 | $12,000.01 | Present content $100,000.01 |

Clases de entrada: `negative_money` se cubre con promedio de resultados negativo, patrimonio neto
negativo en la capitalización y pérdidas patrimoniales negativas. Todos los casos dejan en `$0.00`
(importes) y `false` (booleanos) las entradas que no intervienen en su rama, y fijan
`normal_market_value` y `quotation_value` en `$0.00` allí donde la rama no las usa, para que el caso
no dependa de una lectura distinta del suelo.

## 3. B0-A — valor de adquisición del adquirente (art. 37.1.b, párrafo quinto)

### 3.1 Frontera `$0`: el precio pactado nulo queda absorbido por el suelo

`real_transmission_amount = $0.00`; `capitalized_three_year_average = $0.00 / 20 % = $0.00`;
`transmission_value_floor = max($100,000.00, $0.00) = $100,000.00`;
`gross_transmission_value = max($0.00, $100,000.00) = $100,000.00`;
`transmission_value = $100,000.00 − $0.00 = $100,000.00`;
`acquisition_value = $88,000.00`; `capital_gain_or_loss = $100,000.00 − $88,000.00 = $12,000.00`;
`acquirer_acquisition_amount = Present content $100,000.00`.

```catala
#[test]
declaration scope Test_Oracle_B0A_Floor_Pact_Zero:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0A_Floor_Pact_Zero:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  # Ganancia: max($0.00, max($100,000.00, $0.00 / 20 %)) - $88,000.00 = $12,000.00
  assertion result.capital_gain_or_loss = $12,000.00
  # Sin la prueba del párrafo segundo, el precio nulo se eleva al patrimonio neto.
  assertion result.acquirer_acquisition_amount = Present content $100,000.00
```

### 3.2 Frontera `u − 0.01 = $99,999.99`: todavía por debajo del suelo

`real_transmission_amount = $99,999.99`; suelo `$100,000.00`; `gross = $100,000.00`;
`transmission_value = $100,000.00`; `capital_gain_or_loss = $100,000.00 − $88,000.00 = $12,000.00`;
`acquirer_acquisition_amount = Present content $100,000.00` (un céntimo de diferencia no mueve ni la
ganancia del transmitente ni el valor del adquirente).

```catala
#[test]
declaration scope Test_Oracle_B0A_Floor_Pact_Below:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0A_Floor_Pact_Below:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $99,999.99
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  # Ganancia: max($99,999.99, max($100,000.00, $0.00)) - $88,000.00 = $12,000.00
  assertion result.capital_gain_or_loss = $12,000.00
  assertion result.acquirer_acquisition_amount = Present content $100,000.00
```

### 3.3 Frontera `u = $100,000.00`: el precio pactado iguala el patrimonio neto

`real_transmission_amount = $100,000.00`; suelo `$100,000.00`; `gross = $100,000.00`;
`capital_gain_or_loss = $100,000.00 − $88,000.00 = $12,000.00`;
`acquirer_acquisition_amount = Present content $100,000.00`.

```catala
#[test]
declaration scope Test_Oracle_B0A_Floor_Pact_Equals:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0A_Floor_Pact_Equals:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $100,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  # Ganancia: max($100,000.00, max($100,000.00, $0.00)) - $88,000.00 = $12,000.00
  assertion result.capital_gain_or_loss = $12,000.00
  assertion result.acquirer_acquisition_amount = Present content $100,000.00
```

### 3.4 Frontera `u + 0.01 = $100,000.01`: manda el precio y el suelo deja de actuar

`real_transmission_amount = $100,000.01`; suelo `$100,000.00`; `gross = max($100,000.01, $100,000.00)
= $100,000.01`; `capital_gain_or_loss = $100,000.01 − $88,000.00 = $12,000.01`;
`acquirer_acquisition_amount = Present content $100,000.01` (el céntimo de más se traslada entero al
valor de adquisición del adquirente).

```catala
#[test]
declaration scope Test_Oracle_B0A_Floor_Pact_Above:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0A_Floor_Pact_Above:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $100,000.01
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  # Ganancia: max($100,000.01, max($100,000.00, $0.00)) - $88,000.00 = $12,000.01
  assertion result.capital_gain_or_loss = $12,000.01
  assertion result.acquirer_acquisition_amount = Present content $100,000.01
```

### 3.5 Con prueba de partes independientes: no hay suelo de patrimonio neto

Art. 37.1.b), párrafo segundo: «Salvo prueba de que el importe efectivamente satisfecho se
corresponde con el que habrían convenido partes independientes en condiciones normales de mercado, el
valor de transmisión no podrá ser inferior al mayor de los dos siguientes». Con la prueba, la regla
especial no actúa y el suelo es el del art. 35.2, párrafo segundo: el valor normal de mercado.

`real_transmission_amount = $90,000.00`; suelo `= normal_market_value = $80,000.00`;
`gross = max($90,000.00, $80,000.00) = $90,000.00`;
`capital_gain_or_loss = $90,000.00 − $88,000.00 = $2,000.00`; patrimonio neto de `$100,000.00`
inertes: no se aplica. `acquirer_acquisition_amount = Present content $90,000.00` (la prueba del
párrafo segundo no excluye la salida del párrafo quinto).

```catala
#[test]
declaration scope Test_Oracle_B0A_Independent_Parties_Evidence:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0A_Independent_Parties_Evidence:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $90,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $80,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals true
  # Ganancia: max($90,000.00, $80,000.00) - $88,000.00 = $2,000.00
  assertion result.capital_gain_or_loss = $2,000.00
  assertion result.acquirer_acquisition_amount = Present content $90,000.00
```

### 3.6 Con prueba de partes independientes y precio por debajo del mercado: actúa el art. 35.2

`real_transmission_amount = $70,000.00`; suelo `= normal_market_value = $80,000.00`;
`gross = max($70,000.00, $80,000.00) = $80,000.00`;
`capital_gain_or_loss = $80,000.00 − $88,000.00 = −$8,000.00` (pérdida);
`acquirer_acquisition_amount = Present content $80,000.00`: el adquirente recibe el valor normal de
mercado, no el precio inferior que se pactó.

```catala
#[test]
declaration scope Test_Oracle_B0A_Independent_Parties_Below_Market_Value:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0A_Independent_Parties_Below_Market_Value:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $70,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $80,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals true
  # Ganancia: max($70,000.00, $80,000.00) - $88,000.00 = -$8,000.00
  assertion result.capital_gain_or_loss = -$8,000.00
  assertion result.acquirer_acquisition_amount = Present content $80,000.00
```

### 3.7 Gastos del transmitente: los descuenta el transmitente y no el adquirente

Art. 35.2: «De este valor se deducirán los gastos y tributos a que se refiere la letra b) del apartado
1 en cuanto resulten satisfechos por el transmitente». El párrafo quinto del art. 37.1.b) manda tomar
para el adquirente «el valor de transmisión así calculado», que es el valor antes de esa deducción: los
gastos son del que vende.

`real_transmission_amount = $100,000.01`; suelo `$100,000.00`;
`gross_transmission_value = max($100,000.01, $100,000.00) = $100,000.01`;
`transmission_value = $100,000.01 − $1,200.00 = $98,800.01`;
`capital_gain_or_loss = $98,800.01 − $88,000.00 = $10,800.01`;
`acquirer_acquisition_amount = Present content $100,000.01` — **no** `$98,800.01`: si la salida
restara los gastos del transmitente, el caso falla con `$98,800.01`.

```catala
#[test]
declaration scope Test_Oracle_B0A_Transmission_Expenses_Not_Passed_To_Acquirer:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0A_Transmission_Expenses_Not_Passed_To_Acquirer:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $100,000.01
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $1,200.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  # Valor de transmisión: max($100,000.01, max($100,000.00, $0.00)) - $1,200.00 = $98,800.01
  # Ganancia: $98,800.01 - $88,000.00 = $10,800.01
  assertion result.capital_gain_or_loss = $10,800.01
  # El adquirente recibe el bruto: $100,000.01, sin los $1,200.00 del transmitente.
  assertion result.acquirer_acquisition_amount = Present content $100,000.01
```

### 3.8 Costes de la adquisición y amortizaciones: solo mueven la ganancia del transmitente

`acquisition_value = $88,000.00 + $5,000.00 + $1,000.00 − $2,000.00 = $92,000.00` (art. 35.1.b);
`real_transmission_amount = $100,000.00`; suelo `$100,000.00`; `gross = $100,000.00`;
`transmission_value = $100,000.00 − $0.00 = $100,000.00`;
`capital_gain_or_loss = $100,000.00 − $92,000.00 = $8,000.00`;
`acquirer_acquisition_amount = Present content $100,000.00` (ni las mejoras ni las amortizaciones del
transmitente entran en el valor del adquirente).

```catala
#[test]
declaration scope Test_Oracle_B0A_Acquisition_Costs_Do_Not_Move_Acquirer:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0A_Acquisition_Costs_Do_Not_Move_Acquirer:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $5,000.00
  definition result.acquisition_expenses_and_taxes equals $1,000.00
  definition result.amortizations equals $2,000.00
  definition result.transmission_amount equals $100,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $0.00
  definition result.independent_parties_price_evidence equals false
  # Valor de adquisición: $88,000.00 + $5,000.00 + $1,000.00 - $2,000.00 = $92,000.00
  # Ganancia: max($100,000.00, max($100,000.00, $0.00)) - $92,000.00 = $8,000.00
  assertion result.capital_gain_or_loss = $8,000.00
  assertion result.acquirer_acquisition_amount = Present content $100,000.00
```

### 3.9 Valores admitidos a negociación: la salida queda `Absent` y el suelo es la cotización

Art. 37.1.a): «la ganancia o pérdida se computará por la diferencia entre su valor de adquisición y el
valor de transmisión, determinado por su cotización en dichos mercados en la fecha en que se produzca
aquélla o por el precio pactado cuando sea superior a la cotización». El párrafo quinto del art. 37.1.b)
no le alcanza: la salida es `Absent`.

`real_transmission_amount = $60,000.00`; suelo `= quotation_value = $50,000.00`;
`gross = max($60,000.00, $50,000.00) = $60,000.00`;
`capital_gain_or_loss = $60,000.00 − $40,000.00 = $20,000.00`. Un `acquirer_acquisition_amount`
`Present content $60,000.00` aquí sería un error: el art. 37.1.a) no tiene párrafo de simetría.

```catala
#[test]
declaration scope Test_Oracle_B0A_Listed_Security_Absent:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0A_Listed_Security_Absent:
  definition result.asset_kind equals ListedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $40,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $60,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $50,000.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals true
  # Ganancia: max($60,000.00, $50,000.00) - $40,000.00 = $20,000.00
  assertion result.capital_gain_or_loss = $20,000.00
  assertion result.acquirer_acquisition_amount = Absent
```

### 3.10 Demás elementos patrimoniales: `Absent` y suelo del art. 35.2

Un elemento que no es valor negociable se queda en la regla general del art. 35.2, párrafo segundo: el
importe real se eleva al normal de mercado cuando es inferior. El párrafo quinto del art. 37.1.b) no
aplica.

`real_transmission_amount = $60,000.00`; suelo `= normal_market_value = $70,000.00`;
`gross = max($60,000.00, $70,000.00) = $70,000.00`;
`capital_gain_or_loss = $70,000.00 − $88,000.00 = −$18,000.00` (pérdida);
`acquirer_acquisition_amount = Absent`.

```catala
#[test]
declaration scope Test_Oracle_B0A_Other_Asset_Absent:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0A_Other_Asset_Absent:
  definition result.asset_kind equals OtherAsset
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $60,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $70,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  # Ganancia: max($60,000.00, $70,000.00) - $88,000.00 = -$18,000.00
  assertion result.capital_gain_or_loss = -$18,000.00
  assertion result.acquirer_acquisition_amount = Absent
```

### 3.11 Transmisión lucrativa: `Absent`; el importe real es el mínimo del ISD y el mercado

Art. 36: «se aplicarán las reglas del artículo anterior, tomando por importe real de los valores
respectivos aquéllos que resulten de la aplicación de las normas del Impuesto sobre Sucesiones y
Donaciones, sin que puedan exceder del valor de mercado». Esa regla es del art. 35, no del 37.1.b), que
solo habla de la transmisión a título oneroso de valores no admitidos: la salida es `Absent`.

`real_transmission_amount = min($45,000.00, $50,000.00) = $45,000.00`; suelo
`= normal_market_value = $50,000.00`; `gross = max($45,000.00, $50,000.00) = $50,000.00`;
`acquisition_value = $30,000.00`; `capital_gain_or_loss = $50,000.00 − $30,000.00 = $20,000.00`;
`acquirer_acquisition_amount = Absent`.

```catala
#[test]
declaration scope Test_Oracle_B0A_Lucrative_Transmission_Absent:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0A_Lucrative_Transmission_Absent:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Lucrative
  definition result.acquisition_amount equals $30,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $45,000.00
  definition result.normal_market_value equals $50,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  # Importe real de transmisión: min($45,000.00, $50,000.00) = $45,000.00
  # Ganancia: max($45,000.00, $50,000.00) - $30,000.00 = $20,000.00
  assertion result.capital_gain_or_loss = $20,000.00
  assertion result.acquirer_acquisition_amount = Absent
```

### 3.12 Sin transmisión: art. 34.1.b) y `Absent`

Art. 34.1.b): «En los demás supuestos, el valor de mercado de los elementos patrimoniales o partes
proporcionales, en su caso». No hay valor de transmisión calculado, así que no hay nada que trasladar
al adquirente.

`capital_gain_or_loss = normal_market_value = $70,000.00`; el valor de adquisición (`$88,000.00`) no
interviene; `acquirer_acquisition_amount = Absent`.

```catala
#[test]
declaration scope Test_Oracle_B0A_No_Transmission_Absent:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0A_No_Transmission_Absent:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals false
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $60,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $70,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  # Ganancia (art. 34.1.b): $70,000.00, el valor de mercado; no hay resta de adquisición.
  assertion result.capital_gain_or_loss = $70,000.00
  assertion result.acquirer_acquisition_amount = Absent
```

### 3.13 `negative_money`: promedio de resultados negativo

La capitalización de un promedio negativo da un importe negativo, y un suelo negativo no es un suelo:
el art. 37.1.b) manda tomar «el mayor de los dos», de modo que el patrimonio neto lo desplaza.

`capitalized_three_year_average = −$20,000.00 / 20 % = −$100,000.00`;
`transmission_value_floor = max($100,000.00, −$100,000.00) = $100,000.00`;
`real_transmission_amount = $60,000.00`; `gross = max($60,000.00, $100,000.00) = $100,000.00`;
`capital_gain_or_loss = $100,000.00 − $88,000.00 = $12,000.00`;
`acquirer_acquisition_amount = Present content $100,000.00`.

```catala
#[test]
declaration scope Test_Oracle_B0A_Negative_Average_Results:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0A_Negative_Average_Results:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $60,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals -$20,000.00
  definition result.independent_parties_price_evidence equals false
  # Capitalización: -$20,000.00 / 20 % = -$100,000.00
  # Suelo: max($100,000.00, -$100,000.00) = $100,000.00
  # Ganancia: max($60,000.00, $100,000.00) - $88,000.00 = $12,000.00
  assertion result.capital_gain_or_loss = $12,000.00
  assertion result.acquirer_acquisition_amount = Present content $100,000.00
```

## 4. B0-B — contrato de entradas del art. 37.1.b): el prorrateo es del llamador

El punto que fija el ticket: `net_equity_value` y `three_year_average_results` llegan ya prorrateados a
los valores transmitidos. Los casos de control toman una sociedad con patrimonio neto de
`$1,000,000.00` y promedio de resultados de `$200,000.00` de la que se transmite el 10 %: el llamador
entrega `$100,000.00` y `$20,000.00` (10 % de cada magnitud), y el suelo es
`max($100,000.00, $20,000.00 × 5) = $100,000.00`. Con el total de la sociedad (`$1,000,000.00`) el
suelo absorbería cualquier precio por debajo de un millón y la ganancia sería falsa por diez veces; el
caso 4.7 fija que el scope **no** prorratea por su cuenta.

### 4.1 Control del prorrateo, frontera `$0`

`real_transmission_amount = $0.00`; `net_equity_value = $100,000.00` (10 % de $1,000,000.00);
`three_year_average_results = $20,000.00` (10 % de $200,000.00);
`capitalized_three_year_average = $20,000.00 × 5 = $100,000.00`;
`transmission_value_floor = max($100,000.00, $100,000.00) = $100,000.00`;
`gross = max($0.00, $100,000.00) = $100,000.00`; `capital_gain_or_loss = $100,000.00 − $88,000.00 =
$12,000.00`; `acquirer_acquisition_amount = Present content $100,000.00`.

```catala
#[test]
declaration scope Test_Oracle_B0B_Control_Pact_Zero:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0B_Control_Pact_Zero:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $0.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  # 10 % de 1.000.000,00 = 100.000,00 de patrimonio neto; 10 % de 200.000,00 = 20.000,00
  # Capitalización: $20,000.00 x 5 = $100,000.00; suelo: max($100,000.00, $100,000.00)
  # Ganancia: max($0.00, $100,000.00) - $88,000.00 = $12,000.00
  assertion result.capital_gain_or_loss = $12,000.00
  assertion result.acquirer_acquisition_amount = Present content $100,000.00
```

### 4.2 Control del prorrateo, frontera `u − 0.01 = $99,999.99`

`real_transmission_amount = $99,999.99`; suelo `max($100,000.00, $100,000.00) = $100,000.00`;
`gross = $100,000.00`; `capital_gain_or_loss = $100,000.00 − $88,000.00 = $12,000.00`;
`acquirer_acquisition_amount = Present content $100,000.00`.

```catala
#[test]
declaration scope Test_Oracle_B0B_Control_Pact_Below:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0B_Control_Pact_Below:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $99,999.99
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  # Ganancia: max($99,999.99, max($100,000.00, $20,000.00 x 5)) - $88,000.00 = $12,000.00
  assertion result.capital_gain_or_loss = $12,000.00
  assertion result.acquirer_acquisition_amount = Present content $100,000.00
```

### 4.3 Control del prorrateo, frontera `u = $100,000.00`

`real_transmission_amount = $100,000.00`; las dos vías del suelo coinciden en `$100,000.00`;
`gross = $100,000.00`; `capital_gain_or_loss = $12,000.00`;
`acquirer_acquisition_amount = Present content $100,000.00`.

```catala
#[test]
declaration scope Test_Oracle_B0B_Control_Pact_Equals:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0B_Control_Pact_Equals:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $100,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  # Ganancia: max($100,000.00, max($100,000.00, $100,000.00)) - $88,000.00 = $12,000.00
  assertion result.capital_gain_or_loss = $12,000.00
  assertion result.acquirer_acquisition_amount = Present content $100,000.00
```

### 4.4 Control del prorrateo, frontera `u + 0.01 = $100,000.01`

`real_transmission_amount = $100,000.01`; suelo `$100,000.00`;
`gross = max($100,000.01, $100,000.00) = $100,000.01`;
`capital_gain_or_loss = $100,000.01 − $88,000.00 = $12,000.01`;
`acquirer_acquisition_amount = Present content $100,000.01`.

```catala
#[test]
declaration scope Test_Oracle_B0B_Control_Pact_Above:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0B_Control_Pact_Above:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $100,000.01
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $20,000.00
  definition result.independent_parties_price_evidence equals false
  # Ganancia: max($100,000.01, max($100,000.00, $100,000.00)) - $88,000.00 = $12,000.01
  assertion result.capital_gain_or_loss = $12,000.01
  assertion result.acquirer_acquisition_amount = Present content $100,000.01
```

### 4.5 Manda la capitalización y no el patrimonio neto

Párrafo cuarto del art. 37.1.b): «El que resulte de capitalizar al tipo del 20 por ciento el promedio
de los resultados de los tres ejercicios sociales cerrados». Con un promedio alto frente a un
patrimonio neto bajo, el suelo es la capitalización.

`net_equity_value = $40,000.00`; `three_year_average_results = $12,000.00`;
`capitalized_three_year_average = $12,000.00 × 5 = $60,000.00`;
`transmission_value_floor = max($40,000.00, $60,000.00) = $60,000.00`;
`real_transmission_amount = $50,000.00`; `gross = max($50,000.00, $60,000.00) = $60,000.00`;
`capital_gain_or_loss = $60,000.00 − $30,000.00 = $30,000.00`;
`acquirer_acquisition_amount = Present content $60,000.00`.

```catala
#[test]
declaration scope Test_Oracle_B0B_Capitalization_Over_Net_Equity:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0B_Capitalization_Over_Net_Equity:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $30,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $50,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $40,000.00
  definition result.three_year_average_results equals $12,000.00
  definition result.independent_parties_price_evidence equals false
  # Capitalización: $12,000.00 x 5 = $60,000.00; suelo: max($40,000.00, $60,000.00)
  # Ganancia: max($50,000.00, $60,000.00) - $30,000.00 = $30,000.00
  assertion result.capital_gain_or_loss = $30,000.00
  assertion result.acquirer_acquisition_amount = Present content $60,000.00
```

### 4.6 Manda el patrimonio neto y no la capitalización

`net_equity_value = $100,000.00`; `three_year_average_results = $10,000.00`;
`capitalized_three_year_average = $50,000.00`;
`transmission_value_floor = max($100,000.00, $50,000.00) = $100,000.00`;
`real_transmission_amount = $90,000.00`; `gross = $100,000.00`;
`capital_gain_or_loss = $100,000.00 − $88,000.00 = $12,000.00`;
`acquirer_acquisition_amount = Present content $100,000.00`.

```catala
#[test]
declaration scope Test_Oracle_B0B_Net_Equity_Over_Capitalization:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0B_Net_Equity_Over_Capitalization:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $88,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $90,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $100,000.00
  definition result.three_year_average_results equals $10,000.00
  definition result.independent_parties_price_evidence equals false
  # Capitalización: $10,000.00 x 5 = $50,000.00; suelo: max($100,000.00, $50,000.00)
  # Ganancia: max($90,000.00, $100,000.00) - $88,000.00 = $12,000.00
  assertion result.capital_gain_or_loss = $12,000.00
  assertion result.acquirer_acquisition_amount = Present content $100,000.00
```

### 4.7 El scope no prorratea: con los totales de la sociedad, el suelo es el total

Contraprueba del contrato del ticket. Si el llamador entregase el patrimonio neto de la sociedad entera
(`$1,000,000.00`) y el promedio de sus resultados (`$200,000.00`), el scope los usa tal cual —no divide
por el porcentaje transmitido— y el suelo es `$1,000,000.00`. Es exactamente el error silencioso que
B0-B documenta: con el total, cualquier precio por debajo de un millón queda absorbido.

`capitalized_three_year_average = $200,000.00 × 5 = $1,000,000.00`;
`transmission_value_floor = max($1,000,000.00, $1,000,000.00) = $1,000,000.00`;
`real_transmission_amount = $500,000.00`; `gross = max($500,000.00, $1,000,000.00) = $1,000,000.00`;
`capital_gain_or_loss = $1,000,000.00 − $400,000.00 = $600,000.00`;
`acquirer_acquisition_amount = Present content $1,000,000.00`.

```catala
#[test]
declaration scope Test_Oracle_B0B_Total_Is_Not_Prorated_By_The_Scope:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0B_Total_Is_Not_Prorated_By_The_Scope:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $400,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $500,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $1,000,000.00
  definition result.three_year_average_results equals $200,000.00
  definition result.independent_parties_price_evidence equals false
  # Capitalización: $200,000.00 x 5 = $1,000,000.00; suelo: max($1,000,000.00, $1,000,000.00)
  # Ganancia: max($500,000.00, $1,000,000.00) - $400,000.00 = $600,000.00
  assertion result.capital_gain_or_loss = $600,000.00
  assertion result.acquirer_acquisition_amount = Present content $1,000,000.00
```

### 4.8 `negative_money`: promedio negativo con la capitalización por debajo del patrimonio neto

Una capitalización negativa nunca puede ser el suelo si el patrimonio neto es positivo: el art. 37.1.b)
toma «el mayor de los dos».

`net_equity_value = $25,000.00`; `three_year_average_results = −$30,000.00`;
`capitalized_three_year_average = −$30,000.00 × 5 = −$150,000.00`;
`transmission_value_floor = max($25,000.00, −$150,000.00) = $25,000.00`;
`real_transmission_amount = $10,000.00`; `gross = max($10,000.00, $25,000.00) = $25,000.00`;
`capital_gain_or_loss = $25,000.00 − $20,000.00 = $5,000.00`;
`acquirer_acquisition_amount = Present content $25,000.00`.

```catala
#[test]
declaration scope Test_Oracle_B0B_Negative_Average_Results:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0B_Negative_Average_Results:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $20,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $10,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $25,000.00
  definition result.three_year_average_results equals -$30,000.00
  definition result.independent_parties_price_evidence equals false
  # Capitalización: -$30,000.00 x 5 = -$150,000.00; suelo: max($25,000.00, -$150,000.00)
  # Ganancia: max($10,000.00, $25,000.00) - $20,000.00 = $5,000.00
  assertion result.capital_gain_or_loss = $5,000.00
  assertion result.acquirer_acquisition_amount = Present content $25,000.00
```

### 4.9 La capitalización se traslada al céntimo

`net_equity_value = $30,000.00`; `three_year_average_results = $10,000.03`;
`capitalized_three_year_average = $10,000.03 × 5 = $50,000.15` (el producto por cinco en céntimos es
exacto, así que no hay redondeo intermedio que perder);
`transmission_value_floor = max($30,000.00, $50,000.15) = $50,000.15`;
`real_transmission_amount = $50,000.00`; `gross = max($50,000.00, $50,000.15) = $50,000.15`;
`capital_gain_or_loss = $50,000.15 − $45,000.00 = $5,000.15`;
`acquirer_acquisition_amount = Present content $50,000.15`.

```catala
#[test]
declaration scope Test_Oracle_B0B_Capitalization_Cents:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0B_Capitalization_Cents:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $45,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $50,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $30,000.00
  definition result.three_year_average_results equals $10,000.03
  definition result.independent_parties_price_evidence equals false
  # Capitalización: $10,000.03 x 5 = $50,000.15; suelo: max($30,000.00, $50,000.15)
  # Ganancia: max($50,000.00, $50,000.15) - $45,000.00 = $5,000.15
  assertion result.capital_gain_or_loss = $5,000.15
  assertion result.acquirer_acquisition_amount = Present content $50,000.15
```

### 4.10 Precio pactado por encima del suelo de capitalización

Cierra la frontera por arriba: con el precio por encima de las dos vías del suelo, manda el precio.

`net_equity_value = $30,000.00`; `three_year_average_results = $10,000.03`;
`transmission_value_floor = max($30,000.00, $50,000.15) = $50,000.15`;
`real_transmission_amount = $60,000.00`; `gross = max($60,000.00, $50,000.15) = $60,000.00`;
`capital_gain_or_loss = $60,000.00 − $45,000.00 = $15,000.00`;
`acquirer_acquisition_amount = Present content $60,000.00`.

```catala
#[test]
declaration scope Test_Oracle_B0B_Price_Above_Capitalization_Floor:
  output result scope Capital_gains_rules.CapitalGainOrLoss

scope Test_Oracle_B0B_Price_Above_Capitalization_Floor:
  definition result.asset_kind equals UnlistedSecurity
  definition result.is_transmission equals true
  definition result.acquisition_title equals Onerous
  definition result.transmission_title equals Onerous
  definition result.acquisition_amount equals $45,000.00
  definition result.isd_acquisition_value equals $0.00
  definition result.acquisition_market_value equals $0.00
  definition result.investment_and_improvement_costs equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.amortizations equals $0.00
  definition result.transmission_amount equals $60,000.00
  definition result.isd_transmission_value equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.quotation_value equals $0.00
  definition result.net_equity_value equals $30,000.00
  definition result.three_year_average_results equals $10,000.03
  definition result.independent_parties_price_evidence equals false
  # Suelo: max($30,000.00, $10,000.03 x 5) = max($30,000.00, $50,000.15) = $50,000.15
  # Ganancia: max($60,000.00, $50,000.15) - $45,000.00 = $15,000.00
  assertion result.capital_gain_or_loss = $15,000.00
  assertion result.acquirer_acquisition_amount = Present content $60,000.00
```
