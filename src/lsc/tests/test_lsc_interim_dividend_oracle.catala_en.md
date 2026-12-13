> Using Lsc_interim_dividend

# Tests (Oracle) — W4-LSC-04 Cantidades a cuenta de dividendos (art. 277 LSC)

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto fijado del art. 277
y de la `catala-metadata` congelada, sin ejecutar el módulo y sin haber leído el código del Coder ni
sus tests (`AGENTS.md` §2 y §5.2). Si un caso falla, el hallazgo es del módulo o de la spec, y se
escala con el cierre JSON; no se ajusta aquí el número esperado.

Fuente única: `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (BOE-A-2010-10544, commit
`71d07b76177e89a689b272407a8a08ec108cd77c`), líneas 3171–3178, bloque
`cantidades_a_cuenta_art_277`.

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`6f312802e09db4023c08972c7d66a26cc072842bc554832644fa00d4a49ad458` (ADR 030 §8.4). Los dos *scopes*
del ticket son `LscInterimDividendMaximum` y `LscInterimDividendRequirement`, y todos los escenarios
de este fichero se declaran con el prefijo `Test_W4LSC04_`.

## 0. Texto fijado que se aplica

```text
###### Artículo 277. Cantidades a cuenta de dividendos.

La distribución entre los socios de cantidades a cuenta de dividendos sólo podrá acordarse por la junta general o por los administradores bajo las siguientes condiciones:

a) Los administradores formularán un estado contable en el que se ponga de manifiesto que existe liquidez suficiente para la distribución. Dicho estado se incluirá posteriormente en la memoria.

b) La cantidad a distribuir no podrá exceder de la cuantía de los resultados obtenidos desde el fin del último ejercicio, deducidas las pérdidas procedentes de ejercicios anteriores y las cantidades con las que deban dotarse las reservas obligatorias por ley o por disposición estatutaria, así como la estimación del impuesto a pagar sobre dichos resultados.
```

## 1. La cuenta del art. 277.b) a mano

La letra b) enuncia un techo con **cuatro** restas encadenadas sobre un mismo punto de partida. Leída
palabra por palabra:

| Texto del BOE | Campo de la `catala-metadata` | Signo en la cuenta |
| :--- | :--- | :--- |
| «la cuantía de los resultados obtenidos desde el fin del último ejercicio» | `results_since_last_financial_year_end` | suma (minuendo) |
| «deducidas las pérdidas procedentes de ejercicios anteriores» | `prior_years_losses` | resta |
| «y las cantidades con las que deban dotarse las reservas obligatorias por ley o por disposición estatutaria» | `mandatory_reserve_endowment` | resta |
| «así como la estimación del impuesto a pagar sobre dichos resultados» | `estimated_tax_payable` | resta |

De ahí, la cuenta que este fichero verifica en cada escenario:

```text
interim_dividend_maximum
  = results_since_last_financial_year_end
  - prior_years_losses
  - mandatory_reserve_endowment
  - estimated_tax_payable
```

Tres consecuencias de lectura literal, y las tres se prueban abajo:

1. **No hay suelo `$0` en el máximo.** El precepto dice «no podrá exceder de la cuantía»; no dice que
   la cuantía sea cero cuando las deducciones la superan, ni que las deducciones se recorten. Con
   `$1,000.00` de resultados y `$1,100.00` de deducciones la cuantía es `−$100.00` y así se publica
   (ADR 030 §4.2, ADR 023 §2). El suelo `$0` del ADR 003 §4.1 recae sobre el **exceso** de la
   cantidad a cuenta, que es una magnitud distinta y se prueba en el otro *scope*.
2. **`mandatory_reserve_endowment` agrupa la reserva legal y las estatutarias.** El BOE dice «por ley
   **o** por disposición estatutaria» y la cuenta las suma en un solo campo (ADR 030 §4.3): el
   llamador entrega la dotación total, no una de las dos.
3. **No hay redondeo.** Son sumas y restas de importes legales en `money`, sin producto ni división:
   la cadena del ADR 003 §3.d no llega a aplicarse y ningún intermedio es un `decimal` que convertir.

`amounts_deductible_from_results` es `internal` y no se afirma aquí: el contrato publica
`interim_dividend_maximum`, y las tres restas ya quedan probadas por sus resultados en los escenarios
de §3 a §7.

## 2. La cuenta del art. 277.b) en el otro *scope*: el exceso

`LscInterimDividendRequirement` recibe el máximo ya calculado (por eso es `input`, y por eso el
llamador encadena los dos *scopes*) y compara:

```text
interim_dividend_excess = Money.max of $0, (interim_dividend_amount - interim_dividend_maximum)
interim_dividend_admissible
  = agreed_by_general_meeting_or_directors
  and sufficient_liquidity_statement
  and interim_dividend_excess = $0
```

La última igualdad es la lectura del «no podrá exceder»: exceder es que la cantidad a cuenta sea
**mayor** que el máximo, de modo que una cantidad igual al máximo no excede y es admisible. El suelo
`$0` del exceso, que sí manda el ADR 003 §4.1, hace además que una cantidad a cuenta **negativa** por
debajo del máximo no genere un exceso negativo: `$0` es el mínimo del exceso, no del máximo.

Las condiciones a) y b) del art. 277 se acumulan: el precepto abre con «sólo podrá acordarse … **bajo
las siguientes condiciones**» y enumera a) y b) sin «salvo», «excepto» ni remisión entre ellas. No hay
por tanto cadena de excepciones que probar: ningún `label` de la `catala-metadata` hace prevalecer un
supuesto sobre otro, y las tres condiciones (`agreed_by_general_meeting_or_directors`,
`sufficient_liquidity_statement` y el techo de b)) se prueban una a una en §11, de modo que basta que
falle una para que la distribución no sea admisible.

## 3. `LscInterimDividendMaximum`: la cuenta con las cuatro deducciones

| `results` | `prior_years_losses` | `mandatory_reserve_endowment` | `estimated_tax_payable` | Cálculo a mano | `interim_dividend_maximum` |
| ---: | ---: | ---: | ---: | :--- | ---: |
| `$1,000.00` | `$0.00` | `$0.00` | `$0.00` | 1.000,00 − 0 − 0 − 0 | `$1,000.00` |
| `$1,000.00` | `$600.00` | `$300.00` | `$200.00` | 1.000,00 − 600,00 − 300,00 − 200,00 | `−$100.00` |
| `$5,000.00` | `$1,200.00` | `$750.00` | `$1,050.00` | 5.000,00 − 1.200,00 − 750,00 − 1.050,00 | `$2,000.00` |

El segundo escenario es el que fija el signo del máximo: las deducciones suman `$1,100.00` sobre
`$1,000.00` de resultados, y la letra b) no autoriza a recortarlas. Un módulo que devolviera `$0.00`
—el suelo aplicado a la cuantía— falla aquí, y es el caso que el ADR 030 §4.2 arbitró.

```catala
#[test]
declaration scope Test_W4LSC04_Maximum_Only_Results:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_W4LSC04_Maximum_Only_Results:
  definition result.results_since_last_financial_year_end equals $1,000.00
  definition result.prior_years_losses equals $0.00
  definition result.mandatory_reserve_endowment equals $0.00
  definition result.estimated_tax_payable equals $0.00
  assertion result.interim_dividend_maximum = $1,000.00

#[test]
declaration scope Test_W4LSC04_Maximum_Four_Deductions_Exceed_Results:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_W4LSC04_Maximum_Four_Deductions_Exceed_Results:
  definition result.results_since_last_financial_year_end equals $1,000.00
  definition result.prior_years_losses equals $600.00
  definition result.mandatory_reserve_endowment equals $300.00
  definition result.estimated_tax_payable equals $200.00
  # 1.000,00 − 600,00 − 300,00 − 200,00 = −100,00: la cuantía se publica con su signo
  # (ADR 030 §4.2) y no se acota en $0.
  assertion result.interim_dividend_maximum = -$100.00

#[test]
declaration scope Test_W4LSC04_Maximum_Four_Deductions_Below_Results:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_W4LSC04_Maximum_Four_Deductions_Below_Results:
  definition result.results_since_last_financial_year_end equals $5,000.00
  definition result.prior_years_losses equals $1,200.00
  definition result.mandatory_reserve_endowment equals $750.00
  definition result.estimated_tax_payable equals $1,050.00
  assertion result.interim_dividend_maximum = $2,000.00
```

## 4. Frontera del máximo en `$0`: `−$0.01`, `$0.00` y `$0.01`

Los tres literales que el ADR 030 §4.2 obliga a probar en el **máximo** son los que rodean al cero,
porque es donde un suelo mal puesto se ve. Con `$100.00` de resultados y `$40.00` de pérdidas, la
dotación se mueve en el céntimo:

| `mandatory_reserve_endowment` | Cálculo a mano | `interim_dividend_maximum` |
| ---: | :--- | ---: |
| `$60.01` | 100,00 − 40,00 − 60,01 | `−$0.01` |
| `$60.00` | 100,00 − 40,00 − 60,00 | `$0.00` |
| `$59.99` | 100,00 − 40,00 − 59,99 | `$0.01` |

El caso `−$0.01` es el que separa «la cuantía puede ser negativa» de «la cuantía se acota en `$0`»:
un módulo que aplicara `Money.max of $0, …` sobre el máximo devolvería `$0.00` en el primero y en el
tercero no se distinguiría nada; con la aserción del céntimo, sí.

```catala
#[test]
declaration scope Test_W4LSC04_Maximum_Zero_Minus_001:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_W4LSC04_Maximum_Zero_Minus_001:
  definition result.results_since_last_financial_year_end equals $100.00
  definition result.prior_years_losses equals $40.00
  definition result.mandatory_reserve_endowment equals $60.01
  definition result.estimated_tax_payable equals $0.00
  # $0 − $0.01 del umbral $0 del backlog: el máximo admite el céntimo negativo.
  assertion result.interim_dividend_maximum = -$0.01

#[test]
declaration scope Test_W4LSC04_Maximum_Zero_Exactly:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_W4LSC04_Maximum_Zero_Exactly:
  definition result.results_since_last_financial_year_end equals $100.00
  definition result.prior_years_losses equals $40.00
  definition result.mandatory_reserve_endowment equals $60.00
  definition result.estimated_tax_payable equals $0.00
  # Umbral $0 del backlog en su valor exacto: las deducciones agotan los resultados.
  assertion result.interim_dividend_maximum = $0.00

#[test]
declaration scope Test_W4LSC04_Maximum_Zero_Plus_001:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_W4LSC04_Maximum_Zero_Plus_001:
  definition result.results_since_last_financial_year_end equals $100.00
  definition result.prior_years_losses equals $40.00
  definition result.mandatory_reserve_endowment equals $59.99
  definition result.estimated_tax_payable equals $0.00
  # $0 + $0.01 del umbral $0 del backlog: un céntimo distribuible.
  assertion result.interim_dividend_maximum = $0.01
```

## 5. Clase de borde `negative_money` en el máximo

La clase `negative_money` del ticket necesita al menos un importe negativo **literal**, y el art. 277
no acota ninguna de sus cuatro magnitudes: ni los resultados desde el cierre del ejercicio ni las
pérdidas de ejercicios anteriores son importes que el precepto obligue a publicar sin signo (ADR 023
§2: un gasto, una base o un sumando negativo conservan su signo). Dos escenarios lo prueban por vías
distintas:

| `results` | `prior_years_losses` | Cálculo a mano | `interim_dividend_maximum` |
| ---: | ---: | :--- | ---: |
| `−$500.00` | `$0.00` | −500,00 − 0 − 0 − 0 | `−$500.00` |
| `$0.00` | `$250.00` | 0 − 250,00 − 0 − 0 | `−$250.00` |

El primero es el importe negativo literal del llamador; el segundo es el mismo signo alcanzado por la
resta de una pérdida. Los dos tienen que dar el mismo tipo de resultado —un máximo negativo— porque
la letra b) solo distingue el origen, no el efecto.

```catala
#[test]
declaration scope Test_W4LSC04_Maximum_Negative_Results_Negative_Money:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_W4LSC04_Maximum_Negative_Results_Negative_Money:
  # results_since_last_financial_year_end: -$500.00 — importe negativo literal, evidencia de la
  # clase de borde negative_money: los resultados desde el cierre pueden ser una pérdida.
  definition result.results_since_last_financial_year_end equals -$500.00
  definition result.prior_years_losses equals $0.00
  definition result.mandatory_reserve_endowment equals $0.00
  definition result.estimated_tax_payable equals $0.00
  assertion result.interim_dividend_maximum = -$500.00

#[test]
declaration scope Test_W4LSC04_Maximum_Losses_Only:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_W4LSC04_Maximum_Losses_Only:
  definition result.results_since_last_financial_year_end equals $0.00
  definition result.prior_years_losses equals $250.00
  definition result.mandatory_reserve_endowment equals $0.00
  definition result.estimated_tax_payable equals $0.00
  assertion result.interim_dividend_maximum = -$250.00
```

## 6. La estimación del impuesto muerde el máximo hasta anularlo

La «estimación del impuesto a pagar sobre dichos resultados» es la cuarta resta y el llamador la
entrega ya calculada (el módulo no la recalcula, §13). Los tres literales que rodean al cero del
máximo por esta vía, con `$1,000.00` de resultados y sin pérdidas ni dotaciones:

| `estimated_tax_payable` | Cálculo a mano | `interim_dividend_maximum` |
| ---: | :--- | ---: |
| `$999.99` | 1.000,00 − 999,99 | `$0.01` |
| `$1,000.00` | 1.000,00 − 1.000,00 | `$0.00` |
| `$1,000.01` | 1.000,00 − 1.000,01 | `−$0.01` |

```catala
#[test]
declaration scope Test_W4LSC04_Maximum_Tax_Leaves_One_Cent:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_W4LSC04_Maximum_Tax_Leaves_One_Cent:
  definition result.results_since_last_financial_year_end equals $1,000.00
  definition result.prior_years_losses equals $0.00
  definition result.mandatory_reserve_endowment equals $0.00
  definition result.estimated_tax_payable equals $999.99
  assertion result.interim_dividend_maximum = $0.01

#[test]
declaration scope Test_W4LSC04_Maximum_Tax_Consumes_All_Results:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_W4LSC04_Maximum_Tax_Consumes_All_Results:
  definition result.results_since_last_financial_year_end equals $1,000.00
  definition result.prior_years_losses equals $0.00
  definition result.mandatory_reserve_endowment equals $0.00
  definition result.estimated_tax_payable equals $1,000.00
  assertion result.interim_dividend_maximum = $0.00

#[test]
declaration scope Test_W4LSC04_Maximum_Tax_Exceeds_Results_By_One_Cent:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_W4LSC04_Maximum_Tax_Exceeds_Results_By_One_Cent:
  definition result.results_since_last_financial_year_end equals $1,000.00
  definition result.prior_years_losses equals $0.00
  definition result.mandatory_reserve_endowment equals $0.00
  definition result.estimated_tax_payable equals $1,000.01
  assertion result.interim_dividend_maximum = -$0.01
```

## 7. La dotación obligatoria agrupa la reserva legal y las estatutarias (ADR 030 §4.3)

La letra b) dice «las reservas obligatorias **por ley o por disposición estatutaria**», y la
`catala-metadata` lo resuelve con un solo campo, `mandatory_reserve_endowment`, que el llamador
entrega ya sumado (reserva legal del art. 274.1 más las estatutarias). Los dos escenarios son el mismo
reparto de `$1,000.00` de resultados y `$175.00` de impuesto, y la diferencia está solo en si además
de la legal se dota la estatutaria:

| Reserva legal (art. 274.1) | Reserva estatutaria | `mandatory_reserve_endowment` | Cálculo a mano | `interim_dividend_maximum` |
| ---: | ---: | ---: | :--- | ---: |
| `$200.00` | — | `$200.00` | 1.000,00 − 200,00 − 175,00 | `$625.00` |
| `$200.00` | `$150.00` | `$350.00` | 1.000,00 − 350,00 − 175,00 | `$475.00` |

La diferencia entre los dos máximos es exactamente `$150.00`, la estatutaria. Si el módulo sumara solo
la reserva legal —o si el llamador pudiera entregar las dos por separado— el máximo del segundo
escenario sería `$625.00` y la cantidad a cuenta de `$500.00` de §12 pasaría a ser admisible; por eso
la prueba de la composición se cierra en §13.

```catala
#[test]
declaration scope Test_W4LSC04_Maximum_Legal_Reserve_Only:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_W4LSC04_Maximum_Legal_Reserve_Only:
  definition result.results_since_last_financial_year_end equals $1,000.00
  definition result.prior_years_losses equals $0.00
  # mandatory_reserve_endowment: $200.00, solo la reserva legal del art. 274.1.
  definition result.mandatory_reserve_endowment equals $200.00
  definition result.estimated_tax_payable equals $175.00
  assertion result.interim_dividend_maximum = $625.00

#[test]
declaration scope Test_W4LSC04_Maximum_Legal_Plus_Statutory_Reserve:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_W4LSC04_Maximum_Legal_Plus_Statutory_Reserve:
  definition result.results_since_last_financial_year_end equals $1,000.00
  definition result.prior_years_losses equals $0.00
  # mandatory_reserve_endowment: $350.00 = reserva legal $200.00 + estatutaria $150.00
  # (ADR 030 §4.3: el campo agrupa las dos, «por ley o por disposición estatutaria»).
  definition result.mandatory_reserve_endowment equals $350.00
  definition result.estimated_tax_payable equals $175.00
  assertion result.interim_dividend_maximum = $475.00
```

## 8. `LscInterimDividendRequirement`: el exceso cuando el máximo es `$0.00`

Con `interim_dividend_maximum = $0.00` (el escenario de §4 con `$60.00` de dotación), el exceso es la
cantidad a cuenta cuando es positiva y `$0` cuando no lo es. Es aquí donde se prueban los dos
umbrales del backlog en su valor exacto: `$0` y `$0.01`.

| `interim_dividend_amount` | Cálculo a mano | `interim_dividend_excess` | `interim_dividend_admissible` |
| ---: | :--- | ---: | :--- |
| `$0.00` | max(0, 0,00 − 0,00) | `$0.00` | `true` |
| `$0.01` | max(0, 0,01 − 0,00) | `$0.01` | `false` |
| `$0.02` | max(0, 0,02 − 0,00) | `$0.02` | `false` |
| `−$0.01` | max(0, −0,01 − 0,00) = max(0, −0,01) | `$0.00` | `true` |

El cuarto caso es el `u − 0.01` del umbral `$0.01` en el exceso —el punto inferior sería un exceso
negativo, que el suelo del ADR 003 §4.1 impide— y a la vez la evidencia de que una cantidad a cuenta
negativa no fabrica un exceso negativo. Los cuatro escenarios llevan las dos condiciones del art. 277
en `true`, de modo que lo único que decide la admisibilidad es el techo de la letra b).

```catala
#[test]
declaration scope Test_W4LSC04_Requirement_Zero_Maximum_Zero_Amount:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Zero_Maximum_Zero_Amount:
  definition result.interim_dividend_maximum equals $0.00
  definition result.interim_dividend_amount equals $0.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  # Umbral $0 del backlog en su valor exacto: una cantidad a cuenta nula no excede un máximo nulo.
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true

#[test]
declaration scope Test_W4LSC04_Requirement_Zero_Maximum_One_Cent_Amount:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Zero_Maximum_One_Cent_Amount:
  definition result.interim_dividend_maximum equals $0.00
  definition result.interim_dividend_amount equals $0.01
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  # $0 + $0.01 del umbral $0 del backlog: el céntimo de exceso ya incumple el art. 277.b).
  assertion result.interim_dividend_excess = $0.01
  assertion result.interim_dividend_admissible = false

#[test]
declaration scope Test_W4LSC04_Requirement_Zero_Maximum_Two_Cent_Amount:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Zero_Maximum_Two_Cent_Amount:
  definition result.interim_dividend_maximum equals $0.00
  definition result.interim_dividend_amount equals $0.02
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  # $0.01 + $0.01 del umbral $0.01 del backlog.
  assertion result.interim_dividend_excess = $0.02
  assertion result.interim_dividend_admissible = false

#[test]
declaration scope Test_W4LSC04_Requirement_Zero_Maximum_Negative_Amount:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Zero_Maximum_Negative_Amount:
  definition result.interim_dividend_maximum equals $0.00
  # interim_dividend_amount: -$0.01 — importe negativo literal, evidencia de negative_money.
  definition result.interim_dividend_amount equals -$0.01
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  # max(0, −0,01) = 0,00: el suelo del exceso hace que por debajo del máximo no haya exceso.
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true
```

## 9. Fronteras del umbral `$0.01` con el máximo en `$100.00`

Para aislar el umbral `$0.01` del exceso se toma un máximo redondo, `$100.00`, y se mueve la cantidad
a cuenta en el céntimo:

| `interim_dividend_amount` | Cálculo a mano | `interim_dividend_excess` | `interim_dividend_admissible` |
| ---: | :--- | ---: | :--- |
| `$99.99` | max(0, 99,99 − 100,00) = max(0, −0,01) | `$0.00` | `true` |
| `$100.00` | max(0, 100,00 − 100,00) | `$0.00` | `true` |
| `$100.01` | max(0, 100,01 − 100,00) | `$0.01` | `false` |
| `$100.02` | max(0, 100,02 − 100,00) | `$0.02` | `false` |

El segundo caso es la frontera exacta del «no podrá exceder»: cantidad **igual** al máximo no excede.
El tercero es el `u` del umbral `$0.01` y el cuarto su `u + 0.01`. El máximo de `$100.00` es el que
publica el *scope* anterior con `$100.00` de resultados y las tres deducciones a cero (§3, primer
escenario con `$100.00`), así que estos cuatro escenarios se pueden encadenar tal cual (§13).

```catala
#[test]
declaration scope Test_W4LSC04_Requirement_Maximum_100_Amount_Minus_001:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Maximum_100_Amount_Minus_001:
  definition result.interim_dividend_maximum equals $100.00
  definition result.interim_dividend_amount equals $99.99
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true

#[test]
declaration scope Test_W4LSC04_Requirement_Maximum_100_Amount_Exactly:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Maximum_100_Amount_Exactly:
  definition result.interim_dividend_maximum equals $100.00
  definition result.interim_dividend_amount equals $100.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  # Cantidad igual al máximo: no excede (art. 277.b) «no podrá exceder»).
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true

#[test]
declaration scope Test_W4LSC04_Requirement_Maximum_100_Amount_Plus_001:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Maximum_100_Amount_Plus_001:
  definition result.interim_dividend_maximum equals $100.00
  definition result.interim_dividend_amount equals $100.01
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.01
  assertion result.interim_dividend_admissible = false

#[test]
declaration scope Test_W4LSC04_Requirement_Maximum_100_Amount_Plus_002:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Maximum_100_Amount_Plus_002:
  definition result.interim_dividend_maximum equals $100.00
  definition result.interim_dividend_amount equals $100.02
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.02
  assertion result.interim_dividend_admissible = false
```

## 10. El máximo negativo: la frontera del céntimo que separa «no exceder» de exceder

Es el caso que el ADR 030 §4.2 introduce y el que la verificación de la oleada marcó: con
`$1,000.00` de resultados, `$600.00` de pérdidas, `$300.00` de dotaciones y `$200.00` de impuesto, el
máximo es **`−$100.00`** (§3). La cantidad a cuenta se compara con ese máximo negativo, y el exceso se
mide contra cero, no contra el máximo:

| `interim_dividend_amount` | Cálculo a mano | `interim_dividend_excess` | `interim_dividend_admissible` |
| ---: | :--- | ---: | :--- |
| `$0.00` | max(0, 0,00 + 100,00) | `$100.00` | `false` |
| `−$100.00` | max(0, −100,00 + 100,00) | `$0.00` | `true` |
| `−$99.99` | max(0, −99,99 + 100,00) = max(0, 0,01) | `$0.01` | `false` |
| `−$100.01` | max(0, −100,01 + 100,00) = max(0, −0,01) | `$0.00` | `true` |
| `$0.01` | max(0, 0,01 + 100,00) | `$100.01` | `false` |
| `−$0.01` | max(0, −0,01 + 100,00) | `$99.99` | `false` |

Los dos casos centrales son los que el reintento pide explícitamente: `−$99.99` excede por **un
céntimo** (`$0.01`) y no es admisible, y `−$100.00` no excede (`$0.00`) y sí lo es. Con un máximo
negativo, un módulo que comparara contra `$0` en lugar de contra el máximo —o que acotara el máximo en
`$0`— daría admisible en `$0.00` y en `$0.01`, que es justo lo que el art. 277.b) prohíbe cuando los
resultados ya están consumidos por las deducciones: no queda cuantía alguna que distribuir.

El caso `−$100.01` cierra el otro extremo del suelo del exceso: por debajo del máximo el exceso sigue
siendo `$0.00`, no `−$0.01`.

```catala
#[test]
declaration scope Test_W4LSC04_Requirement_Negative_Maximum_Zero_Amount:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Negative_Maximum_Zero_Amount:
  # interim_dividend_maximum: -$100.00, el máximo de §3 (1.000,00 − 600,00 − 300,00 − 200,00).
  definition result.interim_dividend_maximum equals -$100.00
  definition result.interim_dividend_amount equals $0.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  # max(0, 0,00 − (−100,00)) = 100,00: exigir $0 cuando el máximo es negativo lo excede.
  assertion result.interim_dividend_excess = $100.00
  assertion result.interim_dividend_admissible = false

#[test]
declaration scope Test_W4LSC04_Requirement_Negative_Maximum_Amount_Equal:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Negative_Maximum_Amount_Equal:
  definition result.interim_dividend_maximum equals -$100.00
  # interim_dividend_amount: -$100.00 — importe negativo literal, evidencia de negative_money.
  definition result.interim_dividend_amount equals -$100.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  # max(0, −100,00 + 100,00) = 0,00: la cantidad igual al máximo negativo no excede.
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true

#[test]
declaration scope Test_W4LSC04_Requirement_Negative_Maximum_Amount_Above_By_One_Cent:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Negative_Maximum_Amount_Above_By_One_Cent:
  definition result.interim_dividend_maximum equals -$100.00
  definition result.interim_dividend_amount equals -$99.99
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  # max(0, −99,99 + 100,00) = 0,01: un céntimo por encima del máximo negativo ya excede.
  assertion result.interim_dividend_excess = $0.01
  assertion result.interim_dividend_admissible = false

#[test]
declaration scope Test_W4LSC04_Requirement_Negative_Maximum_Amount_Below_By_One_Cent:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Negative_Maximum_Amount_Below_By_One_Cent:
  definition result.interim_dividend_maximum equals -$100.00
  definition result.interim_dividend_amount equals -$100.01
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  # max(0, −100,01 + 100,00) = max(0, −0,01) = 0,00: el exceso no baja de cero.
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true

#[test]
declaration scope Test_W4LSC04_Requirement_Negative_Maximum_Amount_One_Cent_Positive:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Negative_Maximum_Amount_One_Cent_Positive:
  definition result.interim_dividend_maximum equals -$100.00
  definition result.interim_dividend_amount equals $0.01
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  # max(0, 0,01 + 100,00) = 100,01: el exceso arrastra los cien euros del máximo negativo.
  assertion result.interim_dividend_excess = $100.01
  assertion result.interim_dividend_admissible = false

#[test]
declaration scope Test_W4LSC04_Requirement_Negative_Maximum_Amount_One_Cent_Negative:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Negative_Maximum_Amount_One_Cent_Negative:
  definition result.interim_dividend_maximum equals -$100.00
  definition result.interim_dividend_amount equals -$0.01
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  # max(0, −0,01 + 100,00) = 99,99: casi el máximo, pero excede por 99,99.
  assertion result.interim_dividend_excess = $99.99
  assertion result.interim_dividend_admissible = false
```

## 11. Las condiciones a) y b) del art. 277 se acumulan

El precepto no elige entre sus condiciones: «sólo podrá acordarse … **bajo las siguientes
condiciones**» y a continuación a) y b), sin excepción ni alternativa. Con el techo holgado
(`$100.00` de máximo y `$100.00` de cantidad, es decir exceso `$0.00`), lo único que puede volver la
distribución inadmisible es que falte una de las dos condiciones; y con el techo excedido, ni
teniendo las dos se salva.

| `agreed_…` | `sufficient_…` | Cantidad | Exceso | Admisible | Qué falla |
| :---: | :---: | ---: | ---: | :---: | :--- |
| `true` | `true` | `$100.00` | `$0.00` | `true` | nada |
| `false` | `true` | `$100.00` | `$0.00` | `false` | falta el acuerdo de la junta o de los administradores |
| `true` | `false` | `$100.00` | `$0.00` | `false` | falta el estado contable de liquidez del art. 277.a) |
| `false` | `false` | `$100.00` | `$0.00` | `false` | faltan las dos |
| `true` | `true` | `$150.00` | `$50.00` | `false` | el techo de la letra b) |
| `false` | `true` | `$150.00` | `$50.00` | `false` | faltan el acuerdo y el techo |

```catala
#[test]
declaration scope Test_W4LSC04_Requirement_Both_Conditions_Met:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Both_Conditions_Met:
  definition result.interim_dividend_maximum equals $100.00
  definition result.interim_dividend_amount equals $100.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true

#[test]
declaration scope Test_W4LSC04_Requirement_Missing_Agreement:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Missing_Agreement:
  definition result.interim_dividend_maximum equals $100.00
  definition result.interim_dividend_amount equals $100.00
  definition result.agreed_by_general_meeting_or_directors equals false
  definition result.sufficient_liquidity_statement equals true
  # Sin acuerdo de la junta general o de los administradores no hay distribución a cuenta,
  # aunque la cantidad quepa en el máximo.
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = false

#[test]
declaration scope Test_W4LSC04_Requirement_Missing_Liquidity_Statement:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Missing_Liquidity_Statement:
  definition result.interim_dividend_maximum equals $100.00
  definition result.interim_dividend_amount equals $100.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals false
  # Sin estado contable de liquidez suficiente (art. 277.a)) tampoco.
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = false

#[test]
declaration scope Test_W4LSC04_Requirement_Missing_Both_Conditions:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Missing_Both_Conditions:
  definition result.interim_dividend_maximum equals $100.00
  definition result.interim_dividend_amount equals $100.00
  definition result.agreed_by_general_meeting_or_directors equals false
  definition result.sufficient_liquidity_statement equals false
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = false

#[test]
declaration scope Test_W4LSC04_Requirement_Conditions_Met_But_Exceeds:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Conditions_Met_But_Exceeds:
  definition result.interim_dividend_maximum equals $100.00
  definition result.interim_dividend_amount equals $150.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  # max(0, 150,00 − 100,00) = 50,00: las dos condiciones no compran el exceso.
  assertion result.interim_dividend_excess = $50.00
  assertion result.interim_dividend_admissible = false

#[test]
declaration scope Test_W4LSC04_Requirement_Missing_Agreement_And_Exceeds:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Missing_Agreement_And_Exceeds:
  definition result.interim_dividend_maximum equals $100.00
  definition result.interim_dividend_amount equals $150.00
  definition result.agreed_by_general_meeting_or_directors equals false
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $50.00
  assertion result.interim_dividend_admissible = false
```

## 12. La reserva estatutaria decide la admisibilidad de una misma cantidad a cuenta

El §7 deja dos máximos para el mismo reparto (`$1,000.00` de resultados, `$175.00` de impuesto):
`$625.00` con solo la reserva legal y `$475.00` con la legal y la estatutaria. La cantidad a cuenta es
la misma, `$500.00`, en los dos escenarios:

| `mandatory_reserve_endowment` | Máximo | Cálculo del exceso | Exceso | Admisible |
| ---: | ---: | :--- | ---: | :--- |
| `$200.00` (solo legal) | `$625.00` | max(0, 500,00 − 625,00) | `$0.00` | `true` |
| `$350.00` (legal + estatutaria) | `$475.00` | max(0, 500,00 − 475,00) | `$25.00` | `false` |

Es el caso que el reintento pide: **con solo la reserva legal el reparto sería admisible y con la
estatutaria añadida no**, que es exactamente lo que la letra b) ordena al decir «por ley **o** por
disposición estatutaria».

```catala
#[test]
declaration scope Test_W4LSC04_Requirement_Legal_Reserve_Only_Admissible:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Legal_Reserve_Only_Admissible:
  # Máximo de §7 con $200.00 de dotación (solo la reserva legal del art. 274.1).
  definition result.interim_dividend_maximum equals $625.00
  definition result.interim_dividend_amount equals $500.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true

#[test]
declaration scope Test_W4LSC04_Requirement_Legal_Plus_Statutory_Reserve_Not_Admissible:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Requirement_Legal_Plus_Statutory_Reserve_Not_Admissible:
  # Máximo de §7 con $350.00 de dotación (legal $200.00 + estatutaria $150.00).
  definition result.interim_dividend_maximum equals $475.00
  definition result.interim_dividend_amount equals $500.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  # max(0, 500,00 − 475,00) = 25,00: la misma cantidad a cuenta pasa a exceder.
  assertion result.interim_dividend_excess = $25.00
  assertion result.interim_dividend_admissible = false
```

## 13. Composición de los dos *scopes*: de la cuenta de b) al exceso

El llamador encadena `LscInterimDividendMaximum.interim_dividend_maximum` con el `input` homónimo de
`LscInterimDividendRequirement` (el cierre del ticket lo declara así). Los dos escenarios siguientes
declaran los dos *scopes* en el mismo test y alimentan el segundo con la salida del primero, que es la
única forma de que el `−$100.00` y el `$100.00` de §3 y §10 sean la misma cuenta y no dos números
escritos a mano:

1. **Máximo negativo.** Resultados `$1,000.00`, pérdidas `$600.00`, dotaciones `$300.00`, impuesto
   `$200.00` → máximo `−$100.00`; cantidad a cuenta `$0.00`, condiciones a) y b) en `true` → exceso
   `$0.00 − (−$100.00) = $100.00` y **no** admisible.
2. **Reserva estatutaria.** Resultados `$1,000.00`, sin pérdidas, dotaciones `$350.00` e impuesto
   `$175.00` → máximo `$475.00`; cantidad a cuenta `$500.00`, condiciones en `true` → exceso
   `$500.00 − $475.00 = $25.00` y **no** admisible. El control está al lado: con dotaciones
   `$200.00` el máximo es `$625.00` y la misma cantidad cabe.

```catala
#[test]
declaration scope Test_W4LSC04_Chain_Negative_Maximum_To_Excess:
  output computed scope Lsc_interim_dividend.LscInterimDividendMaximum
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Chain_Negative_Maximum_To_Excess:
  definition computed.results_since_last_financial_year_end equals $1,000.00
  definition computed.prior_years_losses equals $600.00
  definition computed.mandatory_reserve_endowment equals $300.00
  definition computed.estimated_tax_payable equals $200.00
  definition result.interim_dividend_maximum equals computed.interim_dividend_maximum
  definition result.interim_dividend_amount equals $0.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion computed.interim_dividend_maximum = -$100.00
  assertion result.interim_dividend_excess = $100.00
  assertion result.interim_dividend_admissible = false

#[test]
declaration scope Test_W4LSC04_Chain_Statutory_Reserve_To_Excess:
  output computed scope Lsc_interim_dividend.LscInterimDividendMaximum
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Chain_Statutory_Reserve_To_Excess:
  definition computed.results_since_last_financial_year_end equals $1,000.00
  definition computed.prior_years_losses equals $0.00
  # $350.00 = legal $200.00 + estatutaria $150.00 (ADR 030 §4.3).
  definition computed.mandatory_reserve_endowment equals $350.00
  definition computed.estimated_tax_payable equals $175.00
  definition result.interim_dividend_maximum equals computed.interim_dividend_maximum
  definition result.interim_dividend_amount equals $500.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion computed.interim_dividend_maximum = $475.00
  assertion result.interim_dividend_excess = $25.00
  assertion result.interim_dividend_admissible = false

#[test]
declaration scope Test_W4LSC04_Chain_Legal_Reserve_Only_Is_Admissible:
  output computed scope Lsc_interim_dividend.LscInterimDividendMaximum
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_W4LSC04_Chain_Legal_Reserve_Only_Is_Admissible:
  definition computed.results_since_last_financial_year_end equals $1,000.00
  definition computed.prior_years_losses equals $0.00
  # $200.00: solo la reserva legal del art. 274.1, sin la estatutaria.
  definition computed.mandatory_reserve_endowment equals $200.00
  definition computed.estimated_tax_payable equals $175.00
  definition result.interim_dividend_maximum equals computed.interim_dividend_maximum
  definition result.interim_dividend_amount equals $500.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion computed.interim_dividend_maximum = $625.00
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true
```

## 14. Fronteras y clases de borde: qué cubre este fichero

Los dos umbrales del ticket (`boundary_thresholds`: `$0` y `$0.01`) son de **exceso**, no de máximo,
y se prueban en sus tres literales más el punto inferior que admite el suelo del ADR 003 §4.1:

| Umbral | `u − 0.01` | `u` | `u + 0.01` | Dónde |
| :--- | :--- | :--- | :--- | :--- |
| `$0` | importe negativo (`−$0.01`, exceso `$0.00`) | `$0.00` (§8, §9, §10) | `$0.01` (§8, §10) | §8 y §10 |
| `$0.01` | `$0.00` (§8, §9, §10) | `$0.01` (§8, §9, §10) | `$0.02` (§8, §9) | §8, §9 y §10 |

Además, y porque el ADR 030 §4.2 convierte el cero del **máximo** en frontera propia, ese cero se
prueba por las tres vías del céntimo: `−$0.01`, `$0.00` y `$0.01` (§4), y de nuevo por la vía del
impuesto (§6) y con el máximo negativo de la cuenta completa (§3 y §10).

La única clase de entrada que el ticket declara es `negative_money`, y su evidencia son cuatro
importes negativos literales: `results_since_last_financial_year_end = −$500.00` (§5),
`interim_dividend_amount = −$0.01` (§8), `interim_dividend_maximum = −$100.00` e
`interim_dividend_amount = −$100.00` / `−$99.99` / `−$100.01` (§10).

Las clases `zero_divisor`, `empty_and_singleton_list` y `boundary_dates` no se prueban aquí y no
pueden probarse: la interfaz congelada del ticket no tiene ningún `decimal` que divida, ninguna lista
y ninguna fecha. Los cuatro `input` de cada *scope* son tres importes y dos booleanos en el segundo,
sin cociente, sin colección y sin fecha, así que no hay divisor que blindar, ni recorrido con dos
extremos, ni fin de mes ni 29 de febrero que romper.

El límite del ADR 003 §1.2 (el límite pertenece al tramo inferior) tampoco tiene escala aquí: el
art. 277 no tiene tramos y lo único que se compara es un importe con un techo, con el criterio «no
podrá exceder» que deja el valor exacto del techo del lado admisible (§9, segundo caso).

## 15. Lo que este fichero no prueba, y por qué

- **El estado contable de liquidez del art. 277.a)** es un requisito documental: el módulo lo recibe
  como hecho del llamador (`sufficient_liquidity_statement`) y no lo sustituye por una prueba de
  tesorería. Este fichero prueba la consecuencia de su ausencia (§11), no su formación.
- **La estimación del impuesto** la calcula el llamador con la base imponible y el tipo de la Oleada
  4B. Aquí se prueba su efecto aritmético sobre el máximo (§6), no su cálculo.
- **La reserva legal del art. 274.1** la publica W4-LSC-02; este ticket solo recibe su dotación
  sumada a las estatutarias (§7 y §12).
- **La restitución de dividendos del art. 278** y el resto de límites al reparto (art. 273 y 276) son
  de otros tickets: la cantidad a cuenta se compara solo con el máximo del art. 277.b), porque así lo
  declara el `input` `interim_dividend_maximum`.
- **La cadena de excepciones** no existe en este precepto (§2): las condiciones del art. 277 se
  acumulan y no hay `label` ni `exception` que probar.
