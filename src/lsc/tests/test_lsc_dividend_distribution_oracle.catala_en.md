> Using Lsc_dividend_distribution

# Tests (Oracle) — W4-LSC-03 Límites al reparto de dividendos (art. 273) y prorrata de la distribución (art. 275)

Oracle ciego del ticket `W4-LSC-03` (arts. 273 y 275 del texto refundido de la Ley de Sociedades de
Capital). Cada valor esperado de este fichero está deducido **a mano** del texto fijado y de la spec
congelada, con la aritmética escrita al lado de cada caso, y **no** procede de ninguna ejecución del
módulo (`AGENTS.md` §2 y §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso de este
fichero falla, el hallazgo es que el módulo o la spec congelada están mal, y se escala con el cierre
JSON, no se ajusta el caso.

Texto fijado: `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (BOE-A-2010-10544, commit
`71d07b76177e89a689b272407a8a08ec108cd77c`) [LSC_1_2010], art. 273 en las líneas 3125-3146 y art. 275
en las líneas 3153-3158. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave4_backlog/lsc.json`, con huella
`ac582671f3eef07a7487c2428d94fc00f2c5f5c5e60ec8948fba0345fa8219d3` (la de `ADR 030` §8.3).

Los tres *scopes* del ticket son `LscDividendDistributionLimit` (art. 273.2),
`LscResearchAndDevelopmentDistributionLimit` (art. 273.3) y `LscDividendDistribution` (art. 275.1 y
275.2). Todos los escenarios de este fichero se declaran con el prefijo
`Test_LscDividendDistribution…_Oracle_`, que es la marca propia del ticket en el espacio de nombres del
`typecheck` global.

## 0. Texto fijado que se aplica

### Artículo 273 — `sources/lsc_1_2010/2026/BOE-A-2010-10544.md:3125-3146`

```text
###### Artículo 273. Aplicación del resultado.

1\. La junta general resolverá sobre la aplicación del resultado del ejercicio de acuerdo con el balance aprobado.

2\. Una vez cubiertas las atenciones previstas por la ley o los estatutos, sólo podrán repartirse dividendos con cargo al beneficio del ejercicio, o a reservas de libre disposición, si el valor del patrimonio neto no es o, a consecuencia del reparto, no resulta ser inferior al capital social. A estos efectos, los beneficios imputados directamente al patrimonio neto no podrán ser objeto de distribución, directa ni indirecta.

Si existieran pérdidas de ejercicios anteriores que hicieran que ese valor del patrimonio neto de la sociedad fuera inferior a la cifra del capital social, el beneficio se destinará a la compensación de estas pérdidas.

3\. Se prohíbe igualmente toda distribución de beneficios a menos que el importe de las reservas disponibles sea, como mínimo, igual al importe de los gastos de investigación y desarrollo que figuren en el activo del balance.

4\. **(Suprimido)**
```

Las notas de consolidación del apartado 4 van transcritas **sin** el `>` inicial que trae el extracto
del BOE (Catala lee cualquier `>` inicial como directiva de módulo), sangradas:

    Téngase en cuenta que el apartado 4 se suprime por la disposición final 4.12 de la Ley 22/2015, de 20 de julio. [Ref. BOE-A-2015-8147#dfcuaa](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-8147)., con efectos de 17 de junio de 2016 y esta modificación será de aplicación a los estados financieros que se correspondan con los ejercicios que comiencen a partir de 1 de enero de 2016, según establece la disposición final 14 de la citada ley.

    <small>Se suprime el apartado 4 por la disposición final 4.12 de la Ley 22/2015, de 20 de julio. [Ref. BOE-A-2015-8147#dfcuaa](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-8147).</small>

    <small>Téngase en cuenta que esta modificación será de aplicación a los estados financieros que se correspondan con los ejercicios que comiencen a partir de 1 de enero de 2016, como establece la disposición final 14.4 de la citada norma.</small>

El apartado 4 está suprimido en el texto vigente: no hay reserva por fondo de comercio que modelar y
este fichero no la prueba (`ADR 020` §2 y §3, nota del fragmento).

### Artículo 275 — `sources/lsc_1_2010/2026/BOE-A-2010-10544.md:3153-3158`

```text
###### Artículo 275. Distribución de dividendos.

1\. En la sociedad de responsabilidad limitada, salvo disposición contraria de los estatutos, la distribución de dividendos a los socios se realizará en proporción a su participación en el capital social.

2\. En la sociedad anónima la distribución de dividendos a las acciones ordinarias se realizará en proporción al capital que hubieran desembolsado.
```

## 1. Convenciones con las que se deducen los valores esperados

### 1.1 La base del reparto del art. 273.2, sumando cada término con su signo

El art. 273.2 permite repartir «con cargo al beneficio del ejercicio, o a reservas de libre disposición»
**una vez cubiertas las atenciones previstas por la ley o los estatutos**. La base es, por tanto

    profit_after_legal_reserve        = profit_of_the_year − legal_reserve_endowment
    distributable_reserves_and_profit = profit_after_legal_reserve + freely_disposable_reserves

y **cada término se suma con su signo**: un resultado del ejercicio negativo resta y unas reservas de
libre disposición negativas también. Es la regla del `ADR 030` §0.3.1 y §2.2 —«un sumando (o sustraendo)
de una base o de una cadena aritmética conserva su signo; no se acota antes de operar»— y la del
`ADR 023` §2. El suelo `$0` recae **solo sobre el total**, nunca sobre un sumando, porque el precepto no
contiene ninguna cláusula de no negatividad sobre el beneficio ni sobre las reservas (`ADR 003` §4.1,
que solo autoriza el recorte donde la ley lo dice y con cita al lado).

La cita correcta de esta regla es `ADR 003` §4.1 **con** `ADR 023` §2. La frase «suelo `$0` en toda
deducción **en cuota** y en **cada sumando** por separado» es una línea de la chuleta de reglas duras, no
un ADR: `ADR 023` §2.4 dejó escrito que nunca estuvo en el `ADR 003`, `ADR 023` §7 la corrigió en el
script y `ADR 030` §0.2 la cierra para la LSC. Leída sobre una base, esa frase dice lo contrario de
`ADR 003` §4.1, y es lo que `ADR 030` §2.2 rechaza.

### 1.2 La holgura del patrimonio neto es el menor de los dos límites del párrafo primero

El párrafo primero del art. 273.2 impone dos topes a la vez: el reparto no puede dejar el patrimonio
neto por debajo del capital social, y los beneficios imputados directamente al patrimonio neto «no podrán
ser objeto de distribución, directa ni indirecta». La conjunción se resuelve con el mínimo (`ADR 030`
§2.4):

    net_assets_room_for_distribution = max($0, min(net_assets − share_capital,
                                                   net_assets − profit_directly_recognised_in_net_assets − share_capital))

El suelo `$0` de la holgura sí es una cláusula del precepto: es un **tope**, y un tope negativo es una
contradicción en los términos (`ADR 030` §0.3.2). Con los imputados negativos —una pérdida imputada a
patrimonio neto— el límite vinculante es `net_assets − share_capital`, que es lo que el mínimo devuelve;
no es un suelo inventado sobre un sumando (`ADR 030` §2.4, fundamento).

### 1.3 El máximo distribuible es el menor entre la base y la holgura

Lo que se puede repartir es lo que la base ofrece **y** lo que el patrimonio neto admite:

    distributable_profit = max($0, min(distributable_reserves_and_profit, net_assets_room_for_distribution))

El suelo `$0` recae sobre la salida publicada (`ADR 030` §0.3.2: el precepto habla de la salida, «no
resulta ser inferior al capital social», y de una cifra que no puede ser negativa). Es también la
lectura que `ADR 020` §8 da a «beneficios repartibles»: el máximo distribuible del art. 273.2, no el
resultado contable.

### 1.4 Las pérdidas de ejercicios anteriores

El párrafo segundo manda destinar «el beneficio» a compensar las pérdidas de ejercicios anteriores, y lo
condiciona a que esas pérdidas hagan que el patrimonio neto quede por debajo del capital social. La
cantidad aplicada es `min(beneficio, pérdidas)` con las dos cifras positivas —son un beneficio y una
pérdida, no deducciones—: «el beneficio se destinará a la compensación de estas pérdidas», es decir,
todo el beneficio y no más que las pérdidas. Una pérdida de ejercicios anteriores negativa no es una
pérdida que compensar y no consume beneficio.

La prohibición de repartir ya la impone la holgura de §1.2: cuando el patrimonio neto queda por debajo
del capital, `net_assets_room_for_distribution` vale `$0.00` y `distributable_profit` también. Este
fichero afirma las pérdidas de ejercicios anteriores solo en ese tramo (§2.7), donde todas las lecturas
del párrafo segundo coinciden, y deja la discrepancia del tramo contrario abierta en §5.2.

### 1.5 El patrimonio neto después del reparto es un cálculo, no un límite

`net_assets_after_distribution = net_assets − distributable_profit`. Es una resta de dos importes
legales que **conserva su signo**: el `ADR 030` (indicaciones al Auditor, punto 4) y el `ADR 020` §2
dicen expresamente que esta salida no se acota al capital ni en `$0`, porque publica un cálculo del
balance y no un límite. Cuando la holgura es `$0.00` el patrimonio neto después del reparto es el de
partida, aunque esté por debajo del capital (§2.6).

### 1.6 El art. 273.3: el importe exigido, no el déficit

`available_reserves_required` es **el importe que las reservas disponibles deben alcanzar**: el saldo de
gastos de investigación y desarrollo del activo del balance, con su signo. No es el déficit
`max(gastos − reservas, 0)`, que ya tiene su propio hueco conceptual y no está en la interfaz (`ADR 030`
§2.3). La condición es `available_reserves >= available_reserves_required`, con `>=` porque el texto
admite la igualdad («como mínimo, igual»; `ADR 003` §1.1). Con `$80,000.00` de reservas y `$50,000.00`
de gastos el importe exigido es `$50,000.00` y no `$0.00`.

### 1.7 El art. 275: una fracción en `[0, 1]` y un solo producto en `money`

- En la sociedad de responsabilidad limitada la distribución va «en proporción a su participación en el
  capital social» (apartado 1) y en la anónima «en proporción al capital que hubieran desembolsado»
  (apartado 2). El llamador entrega la fracción: `partner_share_in_share_capital` o
  `partner_paid_in_share`. La fracción que no corresponde al tipo social se ignora.
- Las fracciones que prorratean se acotan en `[0, 1]` (`ADR 003` §3.e.2): un socio sin participación es
  el `0 %` del art. 275 y un socio único, o el accionista que ha desembolsado todo, es el `100 %`.
- `partner_dividend` es **un solo producto** `money * decimal` con un único redondeo al céntimo
  (`ADR 003` §3.c y §3.d). El redondeo del repo es alejarse de cero, mitad hacia arriba en valor absoluto
  (`src/core/fiscal_types.catala_en.md` §4): `$10.10 × 0.05 = $0.505` vale `$0.51`, `$0.03 × 0.5 =
  $0.015` vale `$0.02` y `$0.01 × 0.5 = $0.005` vale `$0.01`.
- El art. 275 no tiene cláusula de no negatividad ni publica un exceso: un importe acordado negativo
  conserva su signo en el producto y no se acota en `$0` (`ADR 030` §0.3.1 y §0.3.2, `ADR 023` §2).

### 1.8 Lo que este fichero no prueba, y por qué

- **No hay escala ni «cuota íntegra»**: el art. 273 y el art. 275 no tienen tramos, así que no hay límite
  de tramo que asignar al inferior (`ADR 003` §1.2) ni columna del BOE que cuadrar.
- **No hay cadena de excepciones**: la spec congelada no declara ni un `label` ni una `exception` en los
  tres *scopes*, de modo que aquí no hay excepción que haga prevalecer a otra (`AGENTS.md` §1.2). Las
  condiciones de los tres apartados se prueban por comportamiento, sin `not` sobre otras entradas.
- **Los `internal` no se aseveran** (`profit_after_legal_reserve`, `distributable_reserves_and_profit`,
  `net_assets_room_for_distribution`, `partner_share`): un test de Catala no puede definir una magnitud
  `internal` de un subscope. Se prueban **por la salida**: la holgura, por `distributable_profit` cuando
  la base es mayor que ella (§2.5) y por el patrimonio neto después del reparto (§2.6).
- **Las clases de entrada del ticket** son solo `negative_money`; su evidencia literal es `-$50,000.00`,
  `-$0.01`, `-$10,000.00`, `-$30,000.00`, `-$1,234.56` y `-$308.64`, repartidos por §2 y §4. El ticket no
  declara `zero_divisor`, `empty_and_singleton_list` ni `boundary_dates` y este fichero no inventa
  entradas para ellas: la interfaz no divide por ninguna base, no recorre listas y no maneja fechas.

## 2. `LscDividendDistributionLimit` — art. 273.2

Las siete entradas se entregan siempre, y todas las cifras de esta sección son del balance aprobado
(art. 273.1). Cada escenario aísla una sola variable para que el valor esperado se pueda recalcular a
mano.

### 2.1 El ejercicio en pérdidas resta de la base (`ADR 030` §2.2)

`$80,000.00` de reservas de libre disposición y un resultado de `-$50,000.00`: la pérdida del ejercicio
se aplica al resultado del art. 273.1 y **resta**, de modo que la base es `-$50,000.00 + $80,000.00 =
$30,000.00`. La holgura no limita (`$200,000.00 − $150,000.00 = $50,000.00`, y los imputados son
`$0.00`), así que se reparten `$30,000.00` y el patrimonio neto queda en `$200,000.00 − $30,000.00 =
$170,000.00`. Es el caso que `ADR 030` §2.2 fija: acotar el sumando negativo en `$0` dejaría repartir
`$80,000.00`, unas reservas que la pérdida ya se ha comido.

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Loss_Year_Rests_In_The_Base:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Loss_Year_Rests_In_The_Base:
  # profit_of_the_year: -$50,000.00 — resultado del ejercicio en pérdidas (art. 273.1).
  definition result.profit_of_the_year equals -$50,000.00
  # freely_disposable_reserves: $80,000.00 — reservas de libre disposición del balance (art. 273.2).
  definition result.freely_disposable_reserves equals $80,000.00
  # legal_reserve_endowment: $0.00 — la reserva legal ya está en su techo, nada que cubrir antes.
  definition result.legal_reserve_endowment equals $0.00
  # net_assets: $200,000.00 — patrimonio neto del balance aprobado (art. 273.2).
  definition result.net_assets equals $200,000.00
  # share_capital: $150,000.00 — cifra de capital social (art. 273.2).
  definition result.share_capital equals $150,000.00
  # prior_years_losses: $0.00 — no hay pérdidas de ejercicios anteriores (párrafo segundo).
  definition result.prior_years_losses equals $0.00
  # profit_directly_recognised_in_net_assets: $0.00 — ningún beneficio imputado a patrimonio neto.
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  # -50.000,00 + 80.000,00 = 30.000,00; holgura min(200.000 - 150.000, 200.000 - 0 - 150.000) = 50.000.
  assertion result.distributable_profit = $30,000.00
  # No hay pérdidas de ejercicios anteriores que compensar.
  assertion result.profit_applied_to_prior_years_losses = $0.00
  # 200.000,00 - 30.000,00 = 170.000,00 (ADR 030 §2.2).
  assertion result.net_assets_after_distribution = $170,000.00
```

### 2.2 El suelo `$0` recae sobre el total de la base: `-$0.01`, `$0.00` y `$0.01`

El único término que varía es el resultado del ejercicio; las reservas, la dotación y la holgura
(`$200,000.00 − $100,000.00 = $100,000.00`) quedan fijas. Un resultado de `-$0.01` deja la base en
`-$0.01` y el total acotado en `$0.00`; uno de `$0.00` deja la base en `$0.00`; uno de `$0.01` se
reparte entero. Es la frontera de `$0` del backlog en sus dos literales (`$0.00` y `$0.01`, más el
negativo `-$0.01`).

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Base_Floor_At_Zero_Minus_One_Cent:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Base_Floor_At_Zero_Minus_One_Cent:
  # profit_of_the_year: -$0.01 — resultado negativo de un céntimo (art. 273.1).
  definition result.profit_of_the_year equals -$0.01
  # freely_disposable_reserves: $0.00 — sin reservas de libre disposición.
  definition result.freely_disposable_reserves equals $0.00
  # legal_reserve_endowment: $0.00 — reserva legal en su techo.
  definition result.legal_reserve_endowment equals $0.00
  # net_assets: $200,000.00 — holgura sobrada (200.000 - 100.000 = 100.000).
  definition result.net_assets equals $200,000.00
  # share_capital: $100,000.00 — cifra de capital social.
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $0.00 — sin pérdidas de ejercicios anteriores.
  definition result.prior_years_losses equals $0.00
  # profit_directly_recognised_in_net_assets: $0.00 — sin beneficios imputados.
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  # Base -0,01: el suelo $0 lo deja en 0,00 y no se reparte nada (ADR 030 §0.3.2).
  assertion result.distributable_profit = $0.00
  # No se reparte: el patrimonio neto después del reparto es el de partida.
  assertion result.net_assets_after_distribution = $200,000.00
```

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Base_Floor_At_Zero_Exactly_Zero:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Base_Floor_At_Zero_Exactly_Zero:
  # profit_of_the_year: $0.00 — resultado nulo del ejercicio.
  definition result.profit_of_the_year equals $0.00
  # freely_disposable_reserves: $0.00 — sin reservas de libre disposición.
  definition result.freely_disposable_reserves equals $0.00
  # legal_reserve_endowment: $0.00 — reserva legal en su techo.
  definition result.legal_reserve_endowment equals $0.00
  # net_assets: $200,000.00 — holgura sobrada.
  definition result.net_assets equals $200,000.00
  # share_capital: $100,000.00 — cifra de capital social.
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $0.00 — sin pérdidas de ejercicios anteriores.
  definition result.prior_years_losses equals $0.00
  # profit_directly_recognised_in_net_assets: $0.00 — sin beneficios imputados.
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  # Base 0,00: máximo distribuible nulo.
  assertion result.distributable_profit = $0.00
  # 200.000,00 - 0,00 = 200.000,00.
  assertion result.net_assets_after_distribution = $200,000.00
```

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Base_Floor_At_Zero_Plus_One_Cent:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Base_Floor_At_Zero_Plus_One_Cent:
  # profit_of_the_year: $0.01 — resultado positivo de un céntimo.
  definition result.profit_of_the_year equals $0.01
  # freely_disposable_reserves: $0.00 — sin reservas de libre disposición.
  definition result.freely_disposable_reserves equals $0.00
  # legal_reserve_endowment: $0.00 — reserva legal en su techo.
  definition result.legal_reserve_endowment equals $0.00
  # net_assets: $200,000.00 — holgura sobrada.
  definition result.net_assets equals $200,000.00
  # share_capital: $100,000.00 — cifra de capital social.
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $0.00 — sin pérdidas de ejercicios anteriores.
  definition result.prior_years_losses equals $0.00
  # profit_directly_recognised_in_net_assets: $0.00 — sin beneficios imputados.
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  # Base 0,01 y holgura 100.000,00: se reparte el céntimo.
  assertion result.distributable_profit = $0.01
  # 200.000,00 - 0,01 = 199.999,99.
  assertion result.net_assets_after_distribution = $199,999.99
```

### 2.3 Los dos sumandos negativos restan de la base sin acotarse

Un resultado de `-$50,000.00` y unas reservas de libre disposición de `-$10,000.00` dan una base de
`-$60,000.00`, que el suelo del total deja en `$0.00`. Ningún sumando se acota antes de operar
(`ADR 030` §0.3.1).

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Both_Negative_Summands_Rest:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Both_Negative_Summands_Rest:
  # profit_of_the_year: -$50,000.00 — resultado del ejercicio en pérdidas.
  definition result.profit_of_the_year equals -$50,000.00
  # freely_disposable_reserves: -$10,000.00 — reservas de libre disposición negativas.
  definition result.freely_disposable_reserves equals -$10,000.00
  # legal_reserve_endowment: $0.00 — reserva legal en su techo.
  definition result.legal_reserve_endowment equals $0.00
  # net_assets: $200,000.00 — holgura sobrada.
  definition result.net_assets equals $200,000.00
  # share_capital: $100,000.00 — cifra de capital social.
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $0.00 — sin pérdidas de ejercicios anteriores.
  definition result.prior_years_losses equals $0.00
  # profit_directly_recognised_in_net_assets: $0.00 — sin beneficios imputados.
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  # -50.000,00 - 10.000,00 = -60.000,00, acotado en el total: 0,00.
  assertion result.distributable_profit = $0.00
  # 200.000,00 - 0,00 = 200.000,00.
  assertion result.net_assets_after_distribution = $200,000.00
```

### 2.4 La dotación de la reserva legal (art. 274.1) se detrae del beneficio

La dotación es una de «las atenciones previstas por la ley» del art. 273.2, y el módulo la recibe del
ticket `W4-LSC-02`. Con un beneficio de `$100,000.00` y una dotación de `$10,000.00` la base es
`$90,000.00`, que la holgura (`$200,000.00 − $100,000.00 = $100,000.00`) no recorta.

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Legal_Reserve_Subtracted_From_Profit:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Legal_Reserve_Subtracted_From_Profit:
  # profit_of_the_year: $100,000.00 — beneficio del ejercicio del balance aprobado.
  definition result.profit_of_the_year equals $100,000.00
  # freely_disposable_reserves: $0.00 — sin reservas de libre disposición.
  definition result.freely_disposable_reserves equals $0.00
  # legal_reserve_endowment: $10,000.00 — dotación del art. 274.1 (W4-LSC-02).
  definition result.legal_reserve_endowment equals $10,000.00
  # net_assets: $200,000.00 — holgura 100.000,00, mayor que la base.
  definition result.net_assets equals $200,000.00
  # share_capital: $100,000.00 — cifra de capital social.
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $0.00 — sin pérdidas de ejercicios anteriores.
  definition result.prior_years_losses equals $0.00
  # profit_directly_recognised_in_net_assets: $0.00 — sin beneficios imputados.
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  # 100.000,00 - 10.000,00 + 0,00 = 90.000,00.
  assertion result.distributable_profit = $90,000.00
  # 200.000,00 - 90.000,00 = 110.000,00, por encima del capital de 100.000,00.
  assertion result.net_assets_after_distribution = $110,000.00
```

La dotación puede ser mayor que el beneficio del ejercicio cuando la reserva legal está por debajo de su
techo y «lo que falta» excede el diez por ciento del beneficio: el art. 274.1 manda destinar el diez por
ciento **hasta que** la reserva alcance el veinte por ciento del capital. Con un beneficio de
`$5,000.00` y una dotación de `$10,000.00` el tramo del beneficio queda en `-$5,000.00` —sin acotar,
porque es un sumando de la base (`ADR 030` §0.3.1)— y las reservas de `$20,000.00` lo cubren:
`-$5,000.00 + $20,000.00 = $15,000.00`. La holgura es `min($120,000.00 − $100,000.00, …) = $20,000.00`,
mayor que la base.

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Endowment_Above_Profit_Reserves_Cover_It:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Endowment_Above_Profit_Reserves_Cover_It:
  # profit_of_the_year: $5,000.00 — beneficio pequeño del ejercicio.
  definition result.profit_of_the_year equals $5,000.00
  # freely_disposable_reserves: $20,000.00 — reservas que cubren la atención del art. 274.1.
  definition result.freely_disposable_reserves equals $20,000.00
  # legal_reserve_endowment: $10,000.00 — dotación del art. 274.1 mayor que el beneficio.
  definition result.legal_reserve_endowment equals $10,000.00
  # net_assets: $120,000.00 — holgura min(20.000, 20.000) = 20.000,00.
  definition result.net_assets equals $120,000.00
  # share_capital: $100,000.00 — cifra de capital social.
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $0.00 — sin pérdidas de ejercicios anteriores.
  definition result.prior_years_losses equals $0.00
  # profit_directly_recognised_in_net_assets: $0.00 — sin beneficios imputados.
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  # (5.000,00 - 10.000,00) + 20.000,00 = 15.000,00: el tramo negativo no se acota.
  assertion result.distributable_profit = $15,000.00
  # 120.000,00 - 15.000,00 = 105.000,00.
  assertion result.net_assets_after_distribution = $105,000.00
```

### 2.5 La holgura del patrimonio neto es el menor de los dos límites (`ADR 030` §2.4)

Con `$150,000.00` de patrimonio neto, `$100,000.00` de capital y `$30,000.00` de beneficios imputados
directamente al patrimonio neto, el primer límite es `$50,000.00` y el segundo
`$150,000.00 − $30,000.00 − $100,000.00 = $20,000.00`: la holgura es `$20,000.00` y la base de
`$90,000.00` no se reparte entera. Es el mínimo del `ADR 030` §2.4 y, con imputados positivos, también el
`net_assets − share_capital − imputados` del módulo.

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Room_Is_Net_Of_Recognised_Profit:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Room_Is_Net_Of_Recognised_Profit:
  # profit_of_the_year: $90,000.00 — beneficio del ejercicio.
  definition result.profit_of_the_year equals $90,000.00
  # freely_disposable_reserves: $0.00 — sin reservas de libre disposición.
  definition result.freely_disposable_reserves equals $0.00
  # legal_reserve_endowment: $0.00 — reserva legal en su techo.
  definition result.legal_reserve_endowment equals $0.00
  # net_assets: $150,000.00 — patrimonio neto del balance.
  definition result.net_assets equals $150,000.00
  # share_capital: $100,000.00 — cifra de capital social.
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $0.00 — sin pérdidas de ejercicios anteriores.
  definition result.prior_years_losses equals $0.00
  # profit_directly_recognised_in_net_assets: $30,000.00 — no distribuibles, directa ni indirectamente.
  definition result.profit_directly_recognised_in_net_assets equals $30,000.00
  # min(150.000 - 100.000 = 50.000; 150.000 - 30.000 - 100.000 = 20.000) = 20.000,00.
  assertion result.distributable_profit = $20,000.00
  # 150.000,00 - 20.000,00 = 130.000,00, por encima del capital.
  assertion result.net_assets_after_distribution = $130,000.00
```

Un beneficio imputado **negativo** —una pérdida reconocida directamente en el patrimonio neto— no es un
beneficio que el precepto quiera excluir: el límite vinculante vuelve a ser `net_assets − share_capital`
(`$150,000.00 − $100,000.00 = $50,000.00`, frente a `$150,000.00 + $30,000.00 − $100,000.00 =
$80,000.00`), así que se reparten los `$50,000.00` de la holgura y el patrimonio neto queda justo en el
capital (`ADR 030` §2.4, fundamento; el art. 273.2 admite la igualdad: «no resulta ser inferior al
capital social»).

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Room_With_Negative_Recognised_Profit:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Room_With_Negative_Recognised_Profit:
  # profit_of_the_year: $90,000.00 — beneficio del ejercicio.
  definition result.profit_of_the_year equals $90,000.00
  # freely_disposable_reserves: $0.00 — sin reservas de libre disposición.
  definition result.freely_disposable_reserves equals $0.00
  # legal_reserve_endowment: $0.00 — reserva legal en su techo.
  definition result.legal_reserve_endowment equals $0.00
  # net_assets: $150,000.00 — patrimonio neto del balance.
  definition result.net_assets equals $150,000.00
  # share_capital: $100,000.00 — cifra de capital social.
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $0.00 — sin pérdidas de ejercicios anteriores.
  definition result.prior_years_losses equals $0.00
  # profit_directly_recognised_in_net_assets: -$30,000.00 — pérdida imputada a patrimonio neto.
  definition result.profit_directly_recognised_in_net_assets equals -$30,000.00
  # min(50.000; 150.000 + 30.000 - 100.000 = 80.000) = 50.000,00, y la base (90.000) se recorta ahí.
  assertion result.distributable_profit = $50,000.00
  # 150.000,00 - 50.000,00 = 100.000,00: el patrimonio neto queda exactamente en el capital.
  assertion result.net_assets_after_distribution = $100,000.00
```

Sin beneficios imputados los dos límites coinciden: `$200,000.00 − $100,000.00 = $100,000.00`, y un
beneficio de `$100,000.00` se reparte íntegro dejando el patrimonio neto exactamente en el capital
social.

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Room_Equals_Capital_After_Distribution:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Room_Equals_Capital_After_Distribution:
  # profit_of_the_year: $100,000.00 — beneficio del ejercicio.
  definition result.profit_of_the_year equals $100,000.00
  # freely_disposable_reserves: $0.00 — sin reservas de libre disposición.
  definition result.freely_disposable_reserves equals $0.00
  # legal_reserve_endowment: $0.00 — reserva legal en su techo.
  definition result.legal_reserve_endowment equals $0.00
  # net_assets: $200,000.00 — patrimonio neto del balance.
  definition result.net_assets equals $200,000.00
  # share_capital: $100,000.00 — cifra de capital social.
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $0.00 — sin pérdidas de ejercicios anteriores.
  definition result.prior_years_losses equals $0.00
  # profit_directly_recognised_in_net_assets: $0.00 — sin beneficios imputados.
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  # min(100.000,00 base; 100.000,00 holgura) = 100.000,00.
  assertion result.distributable_profit = $100,000.00
  # 200.000,00 - 100.000,00 = 100.000,00 = capital social: el art. 273.2 admite la igualdad.
  assertion result.net_assets_after_distribution = $100,000.00
```

### 2.6 La frontera del capital en la holgura: el capital es el límite

El apartado 2 prohíbe el reparto «si el valor del patrimonio neto no es o, a consecuencia del reparto, no
resulta ser inferior al capital social»: lo que se compara es el patrimonio neto **después** del reparto,
y el capital es el umbral exacto. Con `$100,000.00` de capital y una base de `$50,000.00`, un patrimonio
neto de `$100,000.01` deja una holgura de `$0.01`, uno de `$100,000.00` deja `$0.00` y uno de
`$99,999.99` deja `-$0.01`, que el tope acota en `$0.00`.

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Room_Upper_Boundary_Plus_One_Cent:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Room_Upper_Boundary_Plus_One_Cent:
  # profit_of_the_year: $50,000.00 — base muy superior a la holgura.
  definition result.profit_of_the_year equals $50,000.00
  # freely_disposable_reserves: $0.00 — sin reservas de libre disposición.
  definition result.freely_disposable_reserves equals $0.00
  # legal_reserve_endowment: $0.00 — reserva legal en su techo.
  definition result.legal_reserve_endowment equals $0.00
  # net_assets: $100,000.01 — un céntimo por encima del capital (u + 0,01 con u = capital).
  definition result.net_assets equals $100,000.01
  # share_capital: $100,000.00 — cifra de capital social (el umbral u).
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $0.00 — sin pérdidas de ejercicios anteriores.
  definition result.prior_years_losses equals $0.00
  # profit_directly_recognised_in_net_assets: $0.00 — sin beneficios imputados.
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  # Holgura 100.000,01 - 100.000,00 = 0,01: se reparte el céntimo.
  assertion result.distributable_profit = $0.01
  # 100.000,01 - 0,01 = 100.000,00 = capital social exacto.
  assertion result.net_assets_after_distribution = $100,000.00
```

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Room_Upper_Boundary_Exactly_Capital:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Room_Upper_Boundary_Exactly_Capital:
  # profit_of_the_year: $50,000.00 — base muy superior a la holgura.
  definition result.profit_of_the_year equals $50,000.00
  # freely_disposable_reserves: $0.00 — sin reservas de libre disposición.
  definition result.freely_disposable_reserves equals $0.00
  # legal_reserve_endowment: $0.00 — reserva legal en su techo.
  definition result.legal_reserve_endowment equals $0.00
  # net_assets: $100,000.00 — patrimonio neto igual al capital (u).
  definition result.net_assets equals $100,000.00
  # share_capital: $100,000.00 — cifra de capital social (el umbral u).
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $0.00 — sin pérdidas de ejercicios anteriores.
  definition result.prior_years_losses equals $0.00
  # profit_directly_recognised_in_net_assets: $0.00 — sin beneficios imputados.
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  # Holgura 0,00: cualquier reparto dejaría el patrimonio neto por debajo del capital.
  assertion result.distributable_profit = $0.00
  # 100.000,00 - 0,00 = 100.000,00.
  assertion result.net_assets_after_distribution = $100,000.00
```

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Room_Upper_Boundary_Minus_One_Cent:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Room_Upper_Boundary_Minus_One_Cent:
  # profit_of_the_year: $50,000.00 — base muy superior a la holgura.
  definition result.profit_of_the_year equals $50,000.00
  # freely_disposable_reserves: $0.00 — sin reservas de libre disposición.
  definition result.freely_disposable_reserves equals $0.00
  # legal_reserve_endowment: $0.00 — reserva legal en su techo.
  definition result.legal_reserve_endowment equals $0.00
  # net_assets: $99,999.99 — un céntimo por debajo del capital (u - 0,01).
  definition result.net_assets equals $99,999.99
  # share_capital: $100,000.00 — cifra de capital social (el umbral u).
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $0.00 — sin pérdidas de ejercicios anteriores.
  definition result.prior_years_losses equals $0.00
  # profit_directly_recognised_in_net_assets: $0.00 — sin beneficios imputados.
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  # Holgura -0,01, acotada en el tope de la cláusula de no negatividad: 0,00.
  assertion result.distributable_profit = $0.00
  # 99.999,99 - 0,00 = 99.999,99: la salida no se acota al capital (ADR 020 §2).
  assertion result.net_assets_after_distribution = $99,999.99
```

### 2.7 Pérdidas de ejercicios anteriores (párrafo segundo del art. 273.2)

Con `$90,000.00` de patrimonio neto, `$100,000.00` de capital y `$50,000.00` de pérdidas de ejercicios
anteriores, esas pérdidas son las que dejan el patrimonio neto por debajo del capital: el supuesto de
hecho del párrafo segundo se cumple, el beneficio de `$40,000.00` se destina a compensarlas y no se
reparte nada —la holgura es `$0.00` por sí sola—. La cantidad aplicada es el beneficio entero,
`min($40,000.00, $50,000.00) = $40,000.00`, porque el precepto destina «el beneficio» y no puede aplicar
más que las pérdidas existentes.

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Prior_Losses_Absorb_The_Profit:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Prior_Losses_Absorb_The_Profit:
  # profit_of_the_year: $40,000.00 — beneficio del ejercicio que se destina a las pérdidas.
  definition result.profit_of_the_year equals $40,000.00
  # freely_disposable_reserves: $0.00 — sin reservas de libre disposición.
  definition result.freely_disposable_reserves equals $0.00
  # legal_reserve_endowment: $0.00 — reserva legal en su techo.
  definition result.legal_reserve_endowment equals $0.00
  # net_assets: $90,000.00 — por debajo del capital por las pérdidas de ejercicios anteriores.
  definition result.net_assets equals $90,000.00
  # share_capital: $100,000.00 — cifra de capital social.
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $50,000.00 — pérdidas pendientes de compensación (párrafo segundo).
  definition result.prior_years_losses equals $50,000.00
  # profit_directly_recognised_in_net_assets: $0.00 — sin beneficios imputados.
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  # Holgura max(0, 90.000 - 100.000 = -10.000) = 0,00: no se reparte nada.
  assertion result.distributable_profit = $0.00
  # min(40.000,00; 50.000,00) = 40.000,00 destinados a compensar pérdidas.
  assertion result.profit_applied_to_prior_years_losses = $40,000.00
  # 90.000,00 - 0,00 = 90.000,00.
  assertion result.net_assets_after_distribution = $90,000.00
```

Si las pérdidas exceden al beneficio, todo el beneficio se aplica y **no más**: con `$20,000.00` de
beneficio y `$60,000.00` de pérdidas la cantidad aplicada es `min($20,000.00, $60,000.00) = $20,000.00`.
El remanente de pérdidas no se publica en ninguna salida del *scope*.

```catala
#[test]
declaration scope Test_LscDividendDistributionLimit_Oracle_Prior_Losses_Exceed_The_Profit:
  output result scope Lsc_dividend_distribution.LscDividendDistributionLimit

scope Test_LscDividendDistributionLimit_Oracle_Prior_Losses_Exceed_The_Profit:
  # profit_of_the_year: $20,000.00 — beneficio del ejercicio menor que las pérdidas.
  definition result.profit_of_the_year equals $20,000.00
  # freely_disposable_reserves: $0.00 — sin reservas de libre disposición.
  definition result.freely_disposable_reserves equals $0.00
  # legal_reserve_endowment: $0.00 — reserva legal en su techo.
  definition result.legal_reserve_endowment equals $0.00
  # net_assets: $90,000.00 — por debajo del capital.
  definition result.net_assets equals $90,000.00
  # share_capital: $100,000.00 — cifra de capital social.
  definition result.share_capital equals $100,000.00
  # prior_years_losses: $60,000.00 — pérdidas mayores que el beneficio.
  definition result.prior_years_losses equals $60,000.00
  # profit_directly_recognised_in_net_assets: $0.00 — sin beneficios imputados.
  definition result.profit_directly_recognised_in_net_assets equals $0.00
  # Holgura 0,00: no se reparte.
  assertion result.distributable_profit = $0.00
  # min(20.000,00; 60.000,00) = 20.000,00: el beneficio entero, no más.
  assertion result.profit_applied_to_prior_years_losses = $20,000.00
  # 90.000,00 - 0,00 = 90.000,00.
  assertion result.net_assets_after_distribution = $90,000.00
```

## 3. `LscResearchAndDevelopmentDistributionLimit` — art. 273.3

### 3.1 El importe exigido es el saldo de gastos de I+D del activo (`ADR 030` §2.3)

Con `$80,000.00` de reservas disponibles y `$50,000.00` de gastos de investigación y desarrollo
capitalizados en el activo, el importe que las reservas deben alcanzar es `$50,000.00` —el saldo del
activo, **no** el déficit `max($50,000.00 − $80,000.00, 0) = $0.00`— y la distribución está permitida
porque `$80,000.00 >= $50,000.00`.

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Rnd_Required_Is_The_Asset_Balance:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_LscDividendDistribution_Oracle_Rnd_Required_Is_The_Asset_Balance:
  # research_and_development_assets: $50,000.00 — saldo del activo del balance (art. 273.3).
  definition result.research_and_development_assets equals $50,000.00
  # available_reserves: $80,000.00 — reservas disponibles del balance (art. 273.3).
  definition result.available_reserves equals $80,000.00
  # El importe exigido es el saldo de gastos de I+D, no el déficit (ADR 030 §2.3).
  assertion result.available_reserves_required = $50,000.00
  # 80.000,00 >= 50.000,00: la distribución está permitida.
  assertion result.distribution_permitted = true
```

### 3.2 La frontera del art. 273.3: «como mínimo, igual»

El umbral es el importe exigido `u = $50,000.00`. «Sea, como mínimo, igual al importe de los gastos»
incluye la igualdad (`ADR 003` §1.1), de modo que `$49,999.99` de reservas no alcanza, `$50,000.00`
alcanza justo y `$50,000.01` alcanza con holgura. El importe exigido no se mueve con las reservas: es
siempre el saldo del activo.

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Rnd_Boundary_Minus_One_Cent:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_LscDividendDistribution_Oracle_Rnd_Boundary_Minus_One_Cent:
  # research_and_development_assets: $50,000.00 — el umbral u del art. 273.3.
  definition result.research_and_development_assets equals $50,000.00
  # available_reserves: $49,999.99 — un céntimo por debajo de u.
  definition result.available_reserves equals $49,999.99
  # El importe exigido sigue siendo el saldo del activo.
  assertion result.available_reserves_required = $50,000.00
  # 49.999,99 < 50.000,00: la prohibición del art. 273.3 se activa.
  assertion result.distribution_permitted = false
```

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Rnd_Boundary_Exactly_The_Threshold:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_LscDividendDistribution_Oracle_Rnd_Boundary_Exactly_The_Threshold:
  # research_and_development_assets: $50,000.00 — el umbral u del art. 273.3.
  definition result.research_and_development_assets equals $50,000.00
  # available_reserves: $50,000.00 — exactamente u («como mínimo, igual»).
  definition result.available_reserves equals $50,000.00
  # El importe exigido sigue siendo el saldo del activo.
  assertion result.available_reserves_required = $50,000.00
  # 50.000,00 >= 50.000,00: la igualdad queda dentro (ADR 003 §1.1).
  assertion result.distribution_permitted = true
```

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Rnd_Boundary_Plus_One_Cent:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_LscDividendDistribution_Oracle_Rnd_Boundary_Plus_One_Cent:
  # research_and_development_assets: $50,000.00 — el umbral u del art. 273.3.
  definition result.research_and_development_assets equals $50,000.00
  # available_reserves: $50,000.01 — un céntimo por encima de u.
  definition result.available_reserves equals $50,000.01
  # El importe exigido sigue siendo el saldo del activo.
  assertion result.available_reserves_required = $50,000.00
  # 50.000,01 >= 50.000,00: la distribución está permitida.
  assertion result.distribution_permitted = true
```

### 3.3 La frontera de `$0` en el importe exigido

Un activo sin gastos de investigación y desarrollo exige `$0.00` y no bloquea nada cuando no hay reservas
disponibles; un céntimo de gasto sí bloquea a unas reservas de `$0.00`. Son los dos literales del umbral
`$0` del backlog.

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Rnd_Required_Zero_With_Zero_Reserves:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_LscDividendDistribution_Oracle_Rnd_Required_Zero_With_Zero_Reserves:
  # research_and_development_assets: $0.00 — sin gastos de I+D en el activo.
  definition result.research_and_development_assets equals $0.00
  # available_reserves: $0.00 — sin reservas disponibles.
  definition result.available_reserves equals $0.00
  # El importe exigido es el saldo del activo: 0,00.
  assertion result.available_reserves_required = $0.00
  # 0,00 >= 0,00: el art. 273.3 no prohíbe nada.
  assertion result.distribution_permitted = true
```

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Rnd_Required_One_Cent_With_Zero_Reserves:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_LscDividendDistribution_Oracle_Rnd_Required_One_Cent_With_Zero_Reserves:
  # research_and_development_assets: $0.01 — un céntimo de gastos de I+D en el activo.
  definition result.research_and_development_assets equals $0.01
  # available_reserves: $0.00 — sin reservas disponibles.
  definition result.available_reserves equals $0.00
  # El importe exigido es el saldo del activo: 0,01.
  assertion result.available_reserves_required = $0.01
  # 0,00 < 0,01: la prohibición del art. 273.3 se activa.
  assertion result.distribution_permitted = false
```

### 3.4 Un saldo de gastos de I+D negativo conserva su signo

Un saldo de activo negativo no es un gasto que haya que cubrir: `available_reserves_required` publica
`-$50,000.00`, el saldo del activo **con su signo** y no el déficit (`ADR 030` §2.3 y §0.3.1), y unas
reservas de `$0.00` cumplen la condición del precepto (`$0.00 >= -$50,000.00`). Unas reservas
disponibles negativas, en cambio, conservan su signo frente a un importe exigido positivo y dejan la
distribución prohibida.

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Rnd_Negative_Asset_Balance:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_LscDividendDistribution_Oracle_Rnd_Negative_Asset_Balance:
  # research_and_development_assets: -$50,000.00 — saldo negativo de gastos de I+D en el activo.
  definition result.research_and_development_assets equals -$50,000.00
  # available_reserves: $0.00 — sin reservas disponibles.
  definition result.available_reserves equals $0.00
  # El importe exigido es el saldo del activo con su signo, no el déficit: -50.000,00.
  assertion result.available_reserves_required = -$50,000.00
  # 0,00 >= -50.000,00: nada que cubrir y la distribución no está prohibida.
  assertion result.distribution_permitted = true
```

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Rnd_Negative_Available_Reserves:
  output result scope Lsc_dividend_distribution.LscResearchAndDevelopmentDistributionLimit

scope Test_LscDividendDistribution_Oracle_Rnd_Negative_Available_Reserves:
  # research_and_development_assets: $50,000.00 — gastos de I+D en el activo.
  definition result.research_and_development_assets equals $50,000.00
  # available_reserves: -$10,000.00 — reservas disponibles negativas, con su signo.
  definition result.available_reserves equals -$10,000.00
  # El importe exigido no depende de las reservas: sigue siendo el saldo del activo.
  assertion result.available_reserves_required = $50,000.00
  # -10.000,00 < 50.000,00: la prohibición del art. 273.3 se activa.
  assertion result.distribution_permitted = false
```

## 4. `LscDividendDistribution` — art. 275

### 4.1 La sociedad limitada reparte en proporción a la participación en el capital (art. 275.1)

De `$1,234.56` acordados y una participación de `0.25`, el dividendo del socio es
`$1,234.56 × 0.25 = $308.64`, exacto al céntimo. En la sociedad limitada manda
`partner_share_in_share_capital` y `partner_paid_in_share` se ignora.

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Srl_Proportional_To_Share_In_Capital:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Srl_Proportional_To_Share_In_Capital:
  # distributed_amount: $1,234.56 — importe acordado a repartir (art. 275.1).
  definition result.distributed_amount equals $1,234.56
  # is_limited_liability_company: true — sociedad de responsabilidad limitada (art. 275.1).
  definition result.is_limited_liability_company equals true
  # partner_share_in_share_capital: 0.25 — participación del socio en el capital social.
  definition result.partner_share_in_share_capital equals 0.25
  # partner_paid_in_share: 0.90 — dato de la anónima, ignorado en la limitada.
  definition result.partner_paid_in_share equals 0.90
  # 1.234,56 x 0,25 = 308,64 exacto al céntimo.
  assertion result.partner_dividend = $308.64
```

### 4.2 La sociedad anónima reparte en proporción al capital desembolsado (art. 275.2)

De `$8,000.00` acordados y una proporción desembolsada de `0.75`, el dividendo es `$6,000.00`. El dato de
la participación en el capital (`0.10`) se ignora: el apartado 2 toma «el capital que hubieran
desembolsado».

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Sa_Proportional_To_Paid_In_Capital:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Sa_Proportional_To_Paid_In_Capital:
  # distributed_amount: $8,000.00 — importe acordado a repartir (art. 275.2).
  definition result.distributed_amount equals $8,000.00
  # is_limited_liability_company: false — sociedad anónima (art. 275.2).
  definition result.is_limited_liability_company equals false
  # partner_share_in_share_capital: 0.10 — participación en el capital, ignorada en la anónima.
  definition result.partner_share_in_share_capital equals 0.10
  # partner_paid_in_share: 0.75 — proporción del capital desembolsado por el accionista.
  definition result.partner_paid_in_share equals 0.75
  # 8.000,00 x 0,75 = 6.000,00.
  assertion result.partner_dividend = $6,000.00
```

### 4.3 Un solo producto y un solo redondeo, alejándose de cero

`partner_dividend` es un único producto `money * decimal` (`ADR 003` §3.c y §3.d). `$5,000.00 × 0.3333 =
$1,666.50` es exacto; `$10.10 × 0.05 = $0.505` redondea a `$0.51`; `$0.03 × 0.5 = $0.015` a `$0.02`; y
`$0.01 × 0.5 = $0.005` a `$0.01`, mitad hacia arriba en valor absoluto
(`src/core/fiscal_types.catala_en.md` §4). `$10,000.00 × 0.9999 = $9,999.00` cierra la escala por
abajo del `100 %`.

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Srl_One_Third_Of_Capital:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Srl_One_Third_Of_Capital:
  # distributed_amount: $5,000.00 — importe acordado a repartir.
  definition result.distributed_amount equals $5,000.00
  # is_limited_liability_company: true — sociedad limitada (art. 275.1).
  definition result.is_limited_liability_company equals true
  # partner_share_in_share_capital: 0.3333 — una participación de un tercio aproximado.
  definition result.partner_share_in_share_capital equals 0.3333
  # partner_paid_in_share: 0.00 — dato de la anónima, ignorado.
  definition result.partner_paid_in_share equals 0.00
  # 5.000,00 x 0,3333 = 1.666,50 exacto.
  assertion result.partner_dividend = $1,666.50
```

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Srl_Rounds_Half_Away_From_Zero:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Srl_Rounds_Half_Away_From_Zero:
  # distributed_amount: $10.10 — importe acordado a repartir.
  definition result.distributed_amount equals $10.10
  # is_limited_liability_company: true — sociedad limitada (art. 275.1).
  definition result.is_limited_liability_company equals true
  # partner_share_in_share_capital: 0.05 — un cinco por ciento del capital.
  definition result.partner_share_in_share_capital equals 0.05
  # partner_paid_in_share: 0.00 — dato de la anónima, ignorado.
  definition result.partner_paid_in_share equals 0.00
  # 10,10 x 0,05 = 0,505 -> 0,51 (mitad hacia arriba en valor absoluto, ADR 003 §3.d).
  assertion result.partner_dividend = $0.51
```

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Sa_Rounds_One_Cent_Half_Up:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Sa_Rounds_One_Cent_Half_Up:
  # distributed_amount: $0.03 — importe acordado a repartir.
  definition result.distributed_amount equals $0.03
  # is_limited_liability_company: false — sociedad anónima (art. 275.2).
  definition result.is_limited_liability_company equals false
  # partner_share_in_share_capital: 0.00 — dato de la limitada, ignorado.
  definition result.partner_share_in_share_capital equals 0.00
  # partner_paid_in_share: 0.5 — la mitad del capital desembolsado.
  definition result.partner_paid_in_share equals 0.5
  # 0,03 x 0,5 = 0,015 -> 0,02 (mitad hacia arriba en valor absoluto).
  assertion result.partner_dividend = $0.02
```

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Srl_Rounds_One_Cent_Up_From_Half:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Srl_Rounds_One_Cent_Up_From_Half:
  # distributed_amount: $0.01 — importe acordado a repartir.
  definition result.distributed_amount equals $0.01
  # is_limited_liability_company: true — sociedad limitada (art. 275.1).
  definition result.is_limited_liability_company equals true
  # partner_share_in_share_capital: 0.5 — la mitad del capital social.
  definition result.partner_share_in_share_capital equals 0.5
  # partner_paid_in_share: 0.00 — dato de la anónima, ignorado.
  definition result.partner_paid_in_share equals 0.00
  # 0,01 x 0,5 = 0,005 -> 0,01 (mitad hacia arriba en valor absoluto).
  assertion result.partner_dividend = $0.01
```

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Srl_Almost_All_The_Capital:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Srl_Almost_All_The_Capital:
  # distributed_amount: $10,000.00 — importe acordado a repartir.
  definition result.distributed_amount equals $10,000.00
  # is_limited_liability_company: true — sociedad limitada (art. 275.1).
  definition result.is_limited_liability_company equals true
  # partner_share_in_share_capital: 0.9999 — participación de casi todo el capital.
  definition result.partner_share_in_share_capital equals 0.9999
  # partner_paid_in_share: 0.00 — dato de la anónima, ignorado.
  definition result.partner_paid_in_share equals 0.00
  # 10.000,00 x 0,9999 = 9.999,00 exacto.
  assertion result.partner_dividend = $9,999.00
```

### 4.4 El `0 %` del art. 275: el socio sin participación

El socio sin participación en el capital (limitada) y el accionista sin capital desembolsado (anónima)
son el umbral `0 %` del backlog. `$1,000.00 × 0.00 = $0.00` en los dos tipos sociales.

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Srl_Partner_Without_Participation:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Srl_Partner_Without_Participation:
  # distributed_amount: $1,000.00 — importe acordado a repartir.
  definition result.distributed_amount equals $1,000.00
  # is_limited_liability_company: true — sociedad limitada (art. 275.1).
  definition result.is_limited_liability_company equals true
  # partner_share_in_share_capital: 0.00 — socio sin participación en el capital (0 %).
  definition result.partner_share_in_share_capital equals 0.00
  # partner_paid_in_share: 0.50 — dato de la anónima, ignorado.
  definition result.partner_paid_in_share equals 0.50
  # 1.000,00 x 0,00 = 0,00 (umbral 0 %).
  assertion result.partner_dividend = $0.00
```

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Sa_Shareholder_Without_Paid_In_Capital:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Sa_Shareholder_Without_Paid_In_Capital:
  # distributed_amount: $1,000.00 — importe acordado a repartir.
  definition result.distributed_amount equals $1,000.00
  # is_limited_liability_company: false — sociedad anónima (art. 275.2).
  definition result.is_limited_liability_company equals false
  # partner_share_in_share_capital: 0.50 — dato de la limitada, ignorado.
  definition result.partner_share_in_share_capital equals 0.50
  # partner_paid_in_share: 0.00 — accionista sin capital desembolsado (0 % del art. 275.2).
  definition result.partner_paid_in_share equals 0.00
  # 1.000,00 x 0,00 = 0,00 (umbral 0 %).
  assertion result.partner_dividend = $0.00
```

### 4.5 El `100 %` del art. 275: socio único y accionista con todo desembolsado

El socio único de la limitada y el accionista que ha desembolsado todo el capital son el umbral `100 %`
del backlog: el dividendo coincide con el importe acordado. En la limitada se toma la participación en el
capital y en la anónima el capital desembolsado, cada uno hasta su tope.

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Srl_Sole_Partner:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Srl_Sole_Partner:
  # distributed_amount: $12,345.67 — importe acordado a repartir.
  definition result.distributed_amount equals $12,345.67
  # is_limited_liability_company: true — sociedad limitada (art. 275.1).
  definition result.is_limited_liability_company equals true
  # partner_share_in_share_capital: 1.00 — socio único, todo el capital (100 %).
  definition result.partner_share_in_share_capital equals 1.00
  # partner_paid_in_share: 0.00 — dato de la anónima, ignorado.
  definition result.partner_paid_in_share equals 0.00
  # 12.345,67 x 1,00 = 12.345,67 (umbral 100 %).
  assertion result.partner_dividend = $12,345.67
```

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Sa_Fully_Paid_In_Shareholder:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Sa_Fully_Paid_In_Shareholder:
  # distributed_amount: $12,345.67 — importe acordado a repartir.
  definition result.distributed_amount equals $12,345.67
  # is_limited_liability_company: false — sociedad anónima (art. 275.2).
  definition result.is_limited_liability_company equals false
  # partner_share_in_share_capital: 0.00 — dato de la limitada, ignorado.
  definition result.partner_share_in_share_capital equals 0.00
  # partner_paid_in_share: 1.00 — accionista con todo el capital desembolsado (100 %).
  definition result.partner_paid_in_share equals 1.00
  # 12.345,67 x 1,00 = 12.345,67 (umbral 100 %).
  assertion result.partner_dividend = $12,345.67
```

### 4.6 Las fracciones se acotan en `[0, 1]` (`ADR 003` §3.e.2)

Una participación por debajo de `0` no existe: la fracción se acota en `0` y el dividendo es `$0.00`. Una
participación por encima del `100 %` se acota en `1` y el socio percibe el importe acordado completo, no
más. El precepto no autoriza a repartir más de lo acordado ni un importe negativo por una fracción
imposible.

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Srl_Negative_Share_Clamped_To_Zero:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Srl_Negative_Share_Clamped_To_Zero:
  # distributed_amount: $1,000.00 — importe acordado a repartir.
  definition result.distributed_amount equals $1,000.00
  # is_limited_liability_company: true — sociedad limitada (art. 275.1).
  definition result.is_limited_liability_company equals true
  # partner_share_in_share_capital: -0.50 — participación imposible, por debajo del 0 %.
  definition result.partner_share_in_share_capital equals -0.50
  # partner_paid_in_share: 0.00 — dato de la anónima, ignorado.
  definition result.partner_paid_in_share equals 0.00
  # Fracción acotada en [0, 1]: 1.000,00 x 0 = 0,00 (ADR 003 §3.e.2).
  assertion result.partner_dividend = $0.00
```

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Sa_Share_Above_All_Capital_Clamped:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Sa_Share_Above_All_Capital_Clamped:
  # distributed_amount: $1,000.00 — importe acordado a repartir.
  definition result.distributed_amount equals $1,000.00
  # is_limited_liability_company: false — sociedad anónima (art. 275.2).
  definition result.is_limited_liability_company equals false
  # partner_share_in_share_capital: 0.00 — dato de la limitada, ignorado.
  definition result.partner_share_in_share_capital equals 0.00
  # partner_paid_in_share: 1.50 — desembolso imposible, por encima del 100 %.
  definition result.partner_paid_in_share equals 1.50
  # Fracción acotada en [0, 1]: 1.000,00 x 1 = 1.000,00, nunca más de lo acordado.
  assertion result.partner_dividend = $1,000.00
```

### 4.7 Un importe acordado negativo conserva su signo

El art. 275 no tiene cláusula de no negatividad ni publica un exceso: un importe acordado negativo —un
dato fuera de dominio del llamador, `ADR 003` §4.4— entra con su signo en el producto y el dividendo lo
conserva (`ADR 030` §0.3.1 y §0.3.2, `ADR 023` §2). `-$1,234.56 × 0.25 = -$308.64`. Es una de las
evidencias literales de la clase `negative_money` del ticket.

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Srl_Negative_Distributed_Amount:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Srl_Negative_Distributed_Amount:
  # distributed_amount: -$1,234.56 — importe acordado negativo, fuera de dominio del llamador.
  definition result.distributed_amount equals -$1,234.56
  # is_limited_liability_company: true — sociedad limitada (art. 275.1).
  definition result.is_limited_liability_company equals true
  # partner_share_in_share_capital: 0.25 — participación del socio en el capital social.
  definition result.partner_share_in_share_capital equals 0.25
  # partner_paid_in_share: 0.00 — dato de la anónima, ignorado.
  definition result.partner_paid_in_share equals 0.00
  # -1.234,56 x 0,25 = -308,64: el producto conserva el signo y no se acota en $0.
  assertion result.partner_dividend = -$308.64
```

Un importe acordado de `$0.00` deja el dividendo en `$0.00` con cualquier fracción válida, que es el
límite inferior del reparto del art. 275.

```catala
#[test]
declaration scope Test_LscDividendDistribution_Oracle_Sa_Zero_Distributed_Amount:
  output result scope Lsc_dividend_distribution.LscDividendDistribution

scope Test_LscDividendDistribution_Oracle_Sa_Zero_Distributed_Amount:
  # distributed_amount: $0.00 — no se acuerda reparto alguno.
  definition result.distributed_amount equals $0.00
  # is_limited_liability_company: false — sociedad anónima (art. 275.2).
  definition result.is_limited_liability_company equals false
  # partner_share_in_share_capital: 0.00 — dato de la limitada, ignorado.
  definition result.partner_share_in_share_capital equals 0.00
  # partner_paid_in_share: 0.25 — un cuarto del capital desembolsado.
  definition result.partner_paid_in_share equals 0.25
  # 0,00 x 0,25 = 0,00.
  assertion result.partner_dividend = $0.00
```

## 5. Cierre: umbrales, clases y dudas que este fichero deja abiertas

### 5.1 Tabla de umbrales y clases

| Umbral / clase | Literales probados | Escenarios |
| :--- | :--- | :--- |
| `$0` (importes) | `$0.00`, `$0.01` y el negativo `-$0.01` | §2.2, §2.3, §2.5, §2.6, §3.3, §4.4, §4.6, §4.7 |
| capital social como umbral de la holgura | `$99,999.99`, `$100,000.00`, `$100,000.01` | §2.6 |
| importe exigido del art. 273.3 | `$49,999.99`, `$50,000.00`, `$50,000.01` | §3.2 |
| `0 %` (art. 275.1 y 275.2) | fracción `0.00` en los dos tipos sociales | §4.4 |
| `100 %` (art. 275.1 y 275.2) | fracción `1.00` en los dos tipos sociales | §4.5 |
| `negative_money` | `-$50,000.00`, `-$0.01`, `-$10,000.00`, `-$30,000.00`, `-$1,234.56`, `-$308.64` | §2.1, §2.2, §2.3, §2.5, §3.4, §4.7 |

No hay escala ni cuota íntegra que cuadrar (§1.8) y no hay `label` ni `exception` que encadenar: la
metadata congelada no declara ninguna.

### 5.2 La duda que este fichero no asevera

La spec congelada publica `profit_applied_to_prior_years_losses` y el párrafo segundo del art. 273.2
condiciona la compensación a que las pérdidas de ejercicios anteriores dejen el patrimonio neto **por
debajo** del capital social. Este fichero solo afirma la cantidad aplicada en ese tramo (§2.7), donde
todas las lecturas coinciden. Quedan dos lecturas posibles cuando el patrimonio neto **no** baja del
capital teniendo pérdidas pendientes:

1. **Lectura literal del párrafo segundo.** La obligación de destinar el beneficio a compensar pérdidas
   solo nace si el patrimonio neto queda por debajo del capital, de modo que con `$200,000.00` de
   patrimonio neto, `$100,000.00` de capital, `$30,000.00` de pérdidas pendientes y `$50,000.00` de
   beneficio no se aplica nada: `profit_applied_to_prior_years_losses = $0.00` y el máximo distribuible
   es `$50,000.00`.
2. **Lectura de compensación previa.** Compensar las pérdidas es una «atención» que se cubre antes de
   repartir, así que se aplican `min($50,000.00, $30,000.00) = $30,000.00` y el máximo distribuible baja
   a `$20,000.00`.

Las dos lecturas dan importes distintos y el texto no permite elegir sin decidir qué alcance tiene la
condición «si existieran pérdidas … que hicieran que ese valor del patrimonio neto … fuera inferior a la
cifra del capital social». Se abre en el cierre JSON como duda de severidad `media` sin `needs_adr`: no
contradice el BOE —es una lectura que la spec no fija— y el mínimo de la holgura de §1.2 ya impide
repartir cuando el patrimonio neto está por debajo del capital. Mientras no se decida, este fichero no
asevera `distributable_profit` ni `profit_applied_to_prior_years_losses` en ese tramo.
