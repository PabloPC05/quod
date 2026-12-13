> Using Lsc_legal_reserve

# Tests (Oracle) — W4-LSC-02 Reserva legal: dotación del art. 274.1, disponibilidad del art. 274.2 y condición del art. 326

Oracle ciego del ticket `W4-LSC-02`. Cada valor esperado de este fichero está deducido a mano del
texto legal fijado, con la aritmética escrita al lado de cada caso, y **no** procede de ninguna
ejecución del módulo (`AGENTS.md` §2 y §5.2). No se ha leído el módulo del Coder ni sus tests: si un
caso de este fichero falla, el hallazgo es que el módulo o la spec congelada están mal, y se escala
con el cierre JSON.

Fuente fijada: `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (BOE-A-2010-10544, commit
`71d07b76177e89a689b272407a8a08ec108cd77c`), art. 274 en las líneas 3147-3152 y art. 326 en las
líneas 3545-3548.

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`c6b11fad8e666e0bc3d07b8e87559ed824557774dc85118cfa12bd23e8eb2b3e`: la recongelación que registra
`ADR 030` §8.2, que no cambia ningún campo respecto de la huella anterior
`db474e4e1e1883a4de7d134e08ca531336d1ac43c20ec9f2cdcfc9d9e83aff6f` y solo ajusta los comentarios
de los tres `scope` para fijar las lecturas de §1. Ahora los tres umbrales porcentuales del capital se
comparan en `decimal` contra la fracción exacta y el importe legal se publica en `money` con un solo
redondeo (`ADR 003` §3.a, `ADR 020` §5 y `ADR 030` §3.2).

Los tres *scopes* del ticket son `LscLegalReserveEndowment` (art. 274.1),
`LscLegalReserveAvailability` (art. 274.2) y `LscLegalReserveAfterCapitalReduction` (art. 326), y todos
los escenarios de este fichero se declaran con el prefijo `Test_LscLegalReserve…_Oracle_`.

## 0. Texto fijado que se aplica

```text
###### Artículo 274. Reserva legal.

1\. En todo caso, una cifra igual al diez por ciento del beneficio del ejercicio se destinará a la reserva legal hasta que esta alcance, al menos, el veinte por ciento del capital social.

2\. La reserva legal, mientras no supere el límite indicado, solo podrá destinarse a la compensación de pérdidas en el caso de que no existan otras reservas disponibles suficientes para este fin.
```

```text
###### Artículo 326. Condición para el reparto de dividendos.

Para que la sociedad pueda repartir dividendos una vez reducido el capital será preciso que la reserva legal alcance el diez por ciento del nuevo capital.
```

## 1. Convenciones con las que se deducen los valores esperados

### 1.1 El umbral es la fracción exacta del capital; el importe publicado es una comodidad del llamador

El art. 274.1 dice que la reserva se dota «hasta que esta alcance, al menos, el veinte por ciento del
capital social» (`:3149`), el art. 274.2 habla del límite «mientras no supere» (`:3151`) y el art. 326
exige que la reserva «alcance el diez por ciento del nuevo capital» (`:3547`). Ninguno de los tres
preceptos dice que la reserva tenga que alcanzar **un importe en céntimos**: el umbral es la fracción
exacta del capital.

Por eso el fichero separa dos cosas, tal como congela el comentario de los tres `scope` y decide
`ADR 030` §3.2:

- **La comparación se decide en `decimal`** contra la fracción exacta del capital
  (`decimal of capital × 0.20` o `× 0.10`, multiplicando y nunca dividiendo, `ADR 003` §3.a y
  `ADR 020` §5). Redondear primero a céntimos y comparar después desplaza el umbral hasta un céntimo,
  que es justo el error que el ADR prohíbe.
- **El importe legal se publica en `money`** con un solo redondeo al céntimo, mitad al alza
  (`ADR 003` §3.b y §3.d): es lo que el llamador necesita para su balance, no el umbral.

Las dos cosas discrepan cuando la fracción exacta no es un número entero de céntimos, y ahí este
fichero es explícito: con capital `$0.02` el 20 % es `0,004`, ningún saldo expresado en céntimos lo
alcanza y sin embargo el techo publicado es `$0.00`; con capital `$12,345.67` el 20 % es `2.469,134`,
el techo publicado es `$2,469.13` y un saldo de `$2,469.13` está **por debajo** del umbral aunque
coincida con el importe publicado (§2.1, §2.4 y §3.2).

### 1.2 La dotación es el mínimo entre el 10 % del beneficio y lo que falta para el techo

El art. 274.1 manda destinar «una cifra igual al diez por ciento del beneficio del ejercicio» a la
reserva legal **hasta que esta alcance** el 20 % del capital social. La dotación es, por tanto,
`min(0,10 × beneficio, techo − saldo)`: el 10 % es una cifra de la ley (producto de `money`, ADR 003
§3.b, redondeado una vez) y lo que falta para el techo es una resta exacta de dos importes legales
sobre el techo **publicado** en `money` (`rounding_notes` del ticket). El suelo es `$0`
(ADR 003 §4.1 y ADR 030 §0.3.3): un beneficio negativo no obliga a dotar nada y una reserva no se dota
con cargo a pérdidas; y un saldo ya por encima del techo deja «lo que falta» en negativo, que la
dotación no puede devolver (art. 274.1 solo habla de destinar, nunca de liberar reserva).

### 1.3 «Mientras no supere el límite indicado» es `<=` (art. 274.2)

La tabla de desigualdades del ADR 003 §1.1 es explícita: «no supere U» se modela `<= U`, el valor
exacto queda dentro. Un saldo de reserva legal **igual** al 20 % del capital está, por tanto, dentro
del límite, y uno de un céntimo más está fuera. La frontera se prueba en `u − 0.01`, `u` y `u + 0.01`
en §2.4 y §3.2.

### 1.4 «Hasta que esta alcance» es `>=`: el booleano mira la reserva después de la dotación

`legal_reserve_reaches_ceiling` responde a la pregunta del precepto —si con la dotación del ejercicio
la reserva ya ha llegado al 20 % del capital— y por eso compara el saldo **de después** de la dotación,
no el de antes (`ADR 030` §3.3.1, que cita el comentario del `scope`). Quien necesite el estado previo
compara `legal_reserve_balance` con `legal_reserve_ceiling`, que son dos salidas del mismo `scope`.
«Alcanza» incluye la igualdad (`ADR 003` §1.1).

Los escenarios discriminantes son los del mínimo de §2.3 y el `u − 0.01` de §2.4: allí el saldo previo
está por debajo del techo y el posterior lo alcanza exactamente. En todos ellos se afirma el booleano.

### 1.5 Las otras reservas disponibles y el importe que deben cubrir (art. 274.2)

El apartado 2 solo permite aplicar la reserva legal a compensar pérdidas «en el caso de que no existan
otras reservas disponibles suficientes para este fin». De ahí:

- **`available_reserves_required` es el importe que las demás reservas deben cubrir: la propia cifra de
  pérdidas, con su signo**, sin suelo (`ADR 030` §3.3.3 y `ADR 023` §2). Lo que falta de verdad es el
  interno `available_reserves_shortfall`, `max($0, pérdidas − disponibles)`, que no se publica.
- el déficit se acota en `$0` porque un déficit negativo sería una contradicción en los términos; unas
  reservas disponibles negativas conservan su signo y **aumentan** el déficit en su cuantía, de modo
  que unas pérdidas de `$1,000.00` con `-$500.00` disponibles dejan un déficit de `$1,500.00`.

El art. 274.2 no contiene ninguna cláusula de no negatividad (no dice «no podrá ser negativo», ni «sin
que pueda resultar negativa», ni «en todo caso será cero»), de modo que sobre `available_reserves_required`
no recae suelo (`ADR 003` §4.1). Con `-$1,000.00` de pérdidas la cifra exigida es `-$1,000.00`: nada
hay que cubrir y el dato conserva su signo (`ADR 023` §2).

### 1.6 La reserva legal que se puede destinar a pérdidas, en los dos tramos del límite

La salida es `min(max($0, saldo), max($0, pérdidas − otras reservas disponibles))`, **sin depender de
que el saldo esté por debajo del techo** (`ADR 030` §3.3.2 y el comentario del `scope`): por debajo del
techo porque la reserva legal es el último recurso y solo cubre lo que las demás no cubren; por encima,
porque la restricción del art. 274.2 ya no opera y la reserva se aplica como cualquier otra. El
booleano `legal_reserve_within_ceiling` publica en qué tramo está. El suelo `$0` recoge el saldo
negativo de una reserva legal ficticia (`ADR 023` §2 y `ADR 003` §4.1).

### 1.7 El art. 326 es el 10 % del capital **nuevo**

Tras la reducción, la condición para repartir dividendos es que la reserva legal «alcance el diez por
ciento del nuevo capital». La comparación se decide en `decimal` contra la fracción exacta de la cifra
**ya reducida** y el importe requerido se publica en `money` con un solo redondeo (§1.1). «Alcance»
incluye la igualdad (`ADR 003` §1.1). Con capital nuevo de un céntimo, el 10 % es `0,001`: ningún saldo
en céntimos lo alcanza y sin embargo el importe publicado es `$0.00`.

### 1.8 Qué afirma este fichero

Los 54 escenarios que siguen —22 del art. 274.1, 19 del art. 274.2 y 13 del art. 326— afirman **todas**
las salidas de los tres `scope` en cada caso, incluidas
las dos que en el intento anterior quedaban sin afirmar: `legal_reserve_reaches_ceiling` (§1.4) y
`legal_reserve_usable_for_losses` en los dos tramos del límite (§1.6). No queda ninguna salida
congelada sin valor esperado.

## 2. `LscLegalReserveEndowment` — art. 274.1: techo del 20 % y dotación del 10 %

### 2.1 El techo publicado y el umbral exacto

Capital `$12,345.67` → techo `12.345,67 × 0,20 = 2.469,134` → publicado **$2,469.13**, umbral exacto
`2,469134`. Capital `$12,345.68` → `2.469,136` → **$2,469.14**, umbral `2,469136`. Capital `$0.02` →
`0,004` → **$0.00**, umbral `0,004`. Capital `$0.03` → `0,006` → **$0.01**, umbral `0,006`. Capital
`$0.01` → `0,002` → **$0.00**, umbral `0,002`. Capital `$0.00` → **$0.00**, umbral `0`.

Con saldo `$0.00` y sin beneficio la dotación es `$0.00` en los seis casos, y el booleano se decide
contra el umbral exacto: `0 ≥ 2,469134`, `0 ≥ 2,469136`, `0 ≥ 0,004`, `0 ≥ 0,006` y `0 ≥ 0,002` son
`false`, y solo `0 ≥ 0` es `true`.

```catala
#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Rounds_Down:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Rounds_Down:
  # 12.345,67 x 0,20 = 2.469,134 -> $2,469.13 publicado; umbral exacto 2,469134 y saldo 0 -> false.
  definition result.share_capital equals $12,345.67
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $0.00
  assertion result.legal_reserve_ceiling = $2,469.13
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = false

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Rounds_Up:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Rounds_Up:
  # 12.345,68 x 0,20 = 2.469,136 -> $2,469.14 publicado; umbral exacto 2,469136 y saldo 0 -> false.
  definition result.share_capital equals $12,345.68
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $0.00
  assertion result.legal_reserve_ceiling = $2,469.14
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = false

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Rounds_Down_To_Zero:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Rounds_Down_To_Zero:
  # 0,02 x 0,20 = 0,004 -> $0.00 publicado, pero el umbral exacto es 0,004 y un saldo de $0.00 no lo
  # alcanza: la obligación de dotar no cesa (ADR 030 §3.2).
  definition result.share_capital equals $0.02
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $0.00
  assertion result.legal_reserve_ceiling = $0.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = false

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Rounds_Half_Up:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Rounds_Half_Up:
  # 0,03 x 0,20 = 0,006 -> $0.01 publicado (mitad al alza); umbral exacto 0,006 y saldo 0 -> false.
  definition result.share_capital equals $0.03
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $0.00
  assertion result.legal_reserve_ceiling = $0.01
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = false

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Capital_One_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Capital_One_Cent:
  # 0,01 x 0,20 = 0,002 -> $0.00 publicado; el umbral es 0,002 y 0 < 0,002 -> no alcanza.
  definition result.share_capital equals $0.01
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $0.00
  assertion result.legal_reserve_ceiling = $0.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = false

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Capital_Zero:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Capital_Zero:
  # Umbral $0: capital $0.00 -> techo $0.00 y umbral 0; un saldo de $0.00 sí lo alcanza.
  definition result.share_capital equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $0.00
  assertion result.legal_reserve_ceiling = $0.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = true
```

### 2.2 El 10 % del beneficio, con el techo lejos

Capital `$50,000.00` → techo `$10,000.00` (umbral `10,000`, exacto) y saldo `$0.00`, de modo que lo que
falta es el techo entero y manda el 10 % del beneficio: `$0.01 × 0,10 = 0,001` → **$0.00**;
`$0.05 × 0,10 = 0,005` → **$0.01**; `$1.00 × 0,10 = 0,10` → **$0.10**; `$0.00` → **$0.00**. Ninguna de
esas dotaciones llega al techo, así que el booleano es `false` en los cuatro casos.

```catala
#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Profit_Zero:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Profit_Zero:
  # Umbral $0: sin beneficio no hay cifra que destinar (art. 274.1).
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $0.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = false

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Profit_One_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Profit_One_Cent:
  # 0,01 x 0,10 = 0,001 -> $0.00; la reserva se queda en 0 y no alcanza el techo de 10.000.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $0.01
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = false

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Profit_Five_Cents:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Profit_Five_Cents:
  # 0,05 x 0,10 = 0,005 -> $0.01 (mitad al alza); 0,01 < 10.000 -> no alcanza.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $0.05
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $0.01
  assertion result.legal_reserve_reaches_ceiling = false

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Profit_One_Euro:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Profit_One_Euro:
  # 1,00 x 0,10 = 0,10 -> $0.10; sigue sin llegar al techo.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $1.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $0.10
  assertion result.legal_reserve_reaches_ceiling = false
```

### 2.3 La frontera del 10 %: el mínimo entre la dotación y lo que falta

Capital `$50,000.00` (techo `$10,000.00`) y saldo `$4,000.00`: falta para el techo
`10.000,00 − 4.000,00 = $6,000.00`. Los tres puntos del 10 % son el beneficio que produce exactamente
`$6,000.00`, que es `$60,000.00`:

| Beneficio | 10 % del beneficio | Falta para el techo | Dotación esperada | Reserva después | `legal_reserve_reaches_ceiling` |
| --- | ---: | ---: | ---: | ---: | --- |
| `$59,999.90` | `5.999,99` | `$6,000.00` | **$5,999.99** (manda el 10 %) | `9.999,99` | **`false`** |
| `$60,000.00` | `6.000,00` | `$6,000.00` | **$6,000.00** (empate) | `10.000,00` | **`true`** |
| `$60,000.10` | `6.000,01` | `$6,000.00` | **$6,000.00** (manda el techo) | `10.000,00` | **`true`** |
| `$1,000,000.00` | `100.000,00` | `$6,000.00` | **$6,000.00** (manda el techo) | `10.000,00` | **`true`** |

```catala
#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ten_Percent_Below_Missing:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ten_Percent_Below_Missing:
  # 59.999,90 x 0,10 = 5.999,99 < 6.000,00 de falta: dota el 10 % y la reserva queda en 9.999,99,
  # un céntimo por debajo del techo.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $4,000.00
  definition result.profit_of_the_year equals $59,999.90
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $5,999.99
  assertion result.legal_reserve_reaches_ceiling = false

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ten_Percent_Equals_Missing:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ten_Percent_Equals_Missing:
  # 60.000,00 x 0,10 = 6.000,00 = falta: el mínimo vale lo mismo por los dos lados y la reserva
  # queda exactamente en el techo, que «alcanza» con igualdad (ADR 003 §1.1).
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $4,000.00
  definition result.profit_of_the_year equals $60,000.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $6,000.00
  assertion result.legal_reserve_reaches_ceiling = true

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ten_Percent_Above_Missing:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ten_Percent_Above_Missing:
  # 60.000,10 x 0,10 = 6.000,01 > 6.000,00 de falta: manda el techo del 20 % y alcanza exactamente.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $4,000.00
  definition result.profit_of_the_year equals $60,000.10
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $6,000.00
  assertion result.legal_reserve_reaches_ceiling = true

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Capped_By_Missing:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Capped_By_Missing:
  # Beneficio de un millón: 10 % = 100.000,00, pero solo faltan 6.000,00 para el techo.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $4,000.00
  definition result.profit_of_the_year equals $1,000,000.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $6,000.00
  assertion result.legal_reserve_reaches_ceiling = true
```

### 2.4 La frontera del 20 %: el saldo contra el techo

Capital `$50,000.00` → techo `$10,000.00`. El saldo de la reserva legal se prueba en `$9,999.99`,
`$10,000.00` y `$10,000.01`:

| Saldo previo | Falta para el techo | Beneficio | Dotación | Reserva después | `legal_reserve_reaches_ceiling` |
| ---: | ---: | ---: | ---: | ---: | --- |
| `$9,999.99` | `$0.01` | `$100,000.00` | **$0.01** | `10.000,00` | **`true`** |
| `$10,000.00` | `$0.00` | `$100,000.00` | **$0.00** | `10.000,00` | **`true`** |
| `$10,000.01` | `−$0.01` | `$100,000.00` | **$0.00** (suelo) | `10.000,01` | **`true`** |
| `$0.00` | `$10,000.00` | `$100,000.00` | **$10,000.00** | `10.000,00` | **`true`** (caso de ADR 030 §3.3.1) |
| `$9,999.99` | `$0.01` | `$0.00` | **$0.00** | `9.999,99` | **`false`** |
| `$10,000.01` | `−$0.01` | `$0.00` | **$0.00** | `10.000,01` | **`true`** |

```catala
#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Minus_One_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Minus_One_Cent:
  # Techo 10.000,00, saldo 9.999,99: falta un céntimo, el 10 % del beneficio lo cubre y la reserva
  # queda justo en el techo. Antes de la dotación no lo alcanzaba; después sí (ADR 030 §3.3.1).
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $9,999.99
  definition result.profit_of_the_year equals $100,000.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $0.01
  assertion result.legal_reserve_reaches_ceiling = true

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Reached_Exactly:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Reached_Exactly:
  # El saldo ya está en el 20 %: no falta nada y la dotación es $0.00.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $10,000.00
  definition result.profit_of_the_year equals $100,000.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = true

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Plus_One_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Plus_One_Cent:
  # Saldo por encima del techo: lo que falta es -$0.01 y la dotación se acota en $0.00.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $10,000.01
  definition result.profit_of_the_year equals $100,000.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = true

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Endowment_Closes_Ceiling:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Endowment_Closes_Ceiling:
  # Caso discriminante de ADR 030 §3.3.1: capital 50.000,00, saldo 0,00 y beneficio 100.000,00;
  # el 10 % (10.000,00) es justo lo que falta, la dotación es el techo entero y la reserva de después
  # alcanza el 20 %. Con la lectura «saldo de antes» el booleano sería false.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $100,000.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $10,000.00
  assertion result.legal_reserve_reaches_ceiling = true

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Minus_One_Cent_No_Profit:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Minus_One_Cent_No_Profit:
  # Sin beneficio y con un céntimo por dotar, la dotación es $0.00 y el techo no se alcanza.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $9,999.99
  definition result.profit_of_the_year equals $0.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = false

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Plus_One_Cent_No_Profit:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Plus_One_Cent_No_Profit:
  # El saldo supera el techo en un céntimo: no hay dotación y el límite está alcanzado.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $10,000.01
  definition result.profit_of_the_year equals $0.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = true
```

### 2.5 Los signos: beneficio negativo y reserva legal negativa

Con beneficio `-$1,000.00` el 10 % es `-$100.00`: no hay cifra que destinar y la dotación es `$0.00`
(`ADR 030` §1.5: el Oracle retira el esperado negativo). Con saldo `-$500.00` y capital `$50,000.00`,
lo que falta es `10.000,00 + 500,00 = $10,500.00`, de modo que el 10 % del beneficio (`$10,000.00`)
manda y la reserva sigue sin llegar al techo (`−500,00 + 10.000,00 = 9.500,00 < 10.000,00`).

```catala
#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Negative_Profit:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Negative_Profit:
  # Beneficio de -$1.000,00: 10 % = -$100,00; no hay cifra que destinar y la dotación es $0.00.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals -$1,000.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = false

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Negative_Reserve_Balance:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Negative_Reserve_Balance:
  # Saldo -$500,00: falta 10.500,00; el 10 % del beneficio son 10.000,00 y aún no llega al techo.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals -$500.00
  definition result.profit_of_the_year equals $100,000.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $10,000.00
  assertion result.legal_reserve_reaches_ceiling = false
```

## 3. `LscLegalReserveAvailability` — art. 274.2: la reserva legal como último recurso

Capital `$50,000.00` → techo `$10,000.00` y umbral exacto `10.000` (misma aritmética que §1.1). El
déficit de otras reservas es `pérdidas − disponibles` acotado en `$0` (§1.5), el importe que las demás
reservas deben cubrir es la propia cifra de pérdidas con su signo y la reserva legal se aplica al
déficit sin pasar de su saldo, en los dos tramos (§1.6).

### 3.1 El déficit de otras reservas, el importe exigido y el importe aplicable

| Disponibles | Pérdidas | Déficit | `available_reserves_required` | Saldo legal | `legal_reserve_usable_for_losses` |
| ---: | ---: | ---: | ---: | ---: | ---: |
| `$0.00` | `$0.00` | `$0.00` | **$0.00** | `$0.00` | **$0.00** |
| `$0.00` | `$0.01` | `$0.01` | **$0.01** | `$0.00` | **$0.00** |
| `$5,000.00` | `$5,000.00` | `$0.00` | **$5,000.00** | `$5,000.00` | **$0.00** |
| `$4,999.99` | `$5,000.00` | `$0.01` | **$5,000.00** | `$5,000.00` | **$0.01** |
| `$2,000.00` | `$5,000.00` | `$3,000.00` | **$5,000.00** | `$5,000.00` | **$3,000.00** |
| `$0.00` | `$5,000.00` | `$5,000.00` | **$5,000.00** | `$2,000.00` | **$2,000.00** |
| `$2,000.00` | `$5,000.00` | `$3,000.00` | **$5,000.00** | `$2,000.00` | **$2,000.00** |
| `-$500.00` | `$1,000.00` | `$1,500.00` | **$1,000.00** (signo del dato) | `$3,000.00` | **$1,500.00** |
| `$0.00` | `-$1,000.00` | `$0.00` | **-$1,000.00** (signo del dato) | `$3,000.00` | **$0.00** |
| `$0.00` | `$1,000.00` | `$1,000.00` | **$1,000.00** | `-$500.00` | **$0.00** |
| `$0.00` | `$1,000.00` | `$1,000.00` | **$1,000.00** | `$0.00` | **$0.00** |

```catala
#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Nothing_To_Offset:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Nothing_To_Offset:
  # Umbral $0: sin pérdidas no hay nada que compensar y la reserva legal no se toca.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $0.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $0.00
  assertion result.legal_reserve_usable_for_losses = $0.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Losses_One_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Losses_One_Cent:
  # Un céntimo de pérdidas y ninguna otra reserva: el importe exigido es $0.01, pero no hay saldo
  # legal que aplicar.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $0.01
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $0.01
  assertion result.legal_reserve_usable_for_losses = $0.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Other_Reserves_Sufficient:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Other_Reserves_Sufficient:
  # 5.000,00 disponibles para 5.000,00 de pérdidas: «otras reservas suficientes» (art. 274.2), el
  # déficit es $0.00 y la reserva legal no aporta nada; el importe exigido sigue siendo 5.000,00.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $5,000.00
  definition result.available_reserves equals $5,000.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $5,000.00
  assertion result.legal_reserve_usable_for_losses = $0.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Shortfall_One_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Shortfall_One_Cent:
  # 4.999,99 disponibles para 5.000,00: falta un céntimo y lo cubre la reserva legal.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $5,000.00
  definition result.available_reserves equals $4,999.99
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $5,000.00
  assertion result.legal_reserve_usable_for_losses = $0.01

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Shortfall_Below_Balance:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Shortfall_Below_Balance:
  # 2.000,00 disponibles para 5.000,00: déficit 3.000,00, que cabe en el saldo legal.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $5,000.00
  definition result.available_reserves equals $2,000.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $5,000.00
  assertion result.legal_reserve_usable_for_losses = $3,000.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Shortfall_Above_Balance:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Shortfall_Above_Balance:
  # Sin otras reservas y 5.000,00 de pérdidas, la reserva legal solo aporta su saldo: 2.000,00.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $2,000.00
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $5,000.00
  assertion result.legal_reserve_usable_for_losses = $2,000.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Usable_Limited_By_Balance:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Usable_Limited_By_Balance:
  # Déficit 3.000,00 con saldo legal 2.000,00: la reserva legal aporta 2.000,00 y no 3.000,00.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $2,000.00
  definition result.available_reserves equals $2,000.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $5,000.00
  assertion result.legal_reserve_usable_for_losses = $2,000.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Negative_Available_Reserves:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Negative_Available_Reserves:
  # Disponibles de -$500,00: el déficit es 1.000,00 + 500,00 = $1.500,00 (ADR 023 §2), pero el
  # importe que la ley exige que cubran es la cifra de pérdidas, 1.000,00, no el déficit.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $3,000.00
  definition result.available_reserves equals -$500.00
  definition result.losses_to_be_offset equals $1,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $1,000.00
  assertion result.legal_reserve_usable_for_losses = $1,500.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Negative_Losses:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Negative_Losses:
  # Pérdidas de -$1.000,00 no son una pérdida a compensar: el déficit se acota en $0.00 y nada se
  # aplica, pero la cifra que las demás reservas deben cubrir conserva el signo del dato (ADR 030
  # §3.3.3 y ADR 003 §4.1).
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $3,000.00
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals -$1,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = -$1,000.00
  assertion result.legal_reserve_usable_for_losses = $0.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Negative_Reserve_Balance:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Negative_Reserve_Balance:
  # Saldo legal de -$500,00: está dentro del límite, pero no hay saldo que aplicar.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals -$500.00
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $1,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $1,000.00
  assertion result.legal_reserve_usable_for_losses = $0.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Reserve_Zero_With_Losses:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Reserve_Zero_With_Losses:
  # Reserva legal a $0.00 con 1.000,00 de pérdidas: el art. 274.2 no puede dar lo que no hay.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $1,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $1,000.00
  assertion result.legal_reserve_usable_for_losses = $0.00
```

### 3.2 La frontera del 20 % en el apartado 2, y el importe aplicable en los dos tramos

Capital `$50,000.00` → techo `$10,000.00` y umbral exacto `10.000`; capital `$12,345.67` → techo
`$2,469.13` publicado y umbral exacto `2,469134`; capital `$0.03` → umbral exacto `0,006` y techo
`$0.01` publicado.

| Capital | Techo publicado | Saldo legal | `legal_reserve_within_ceiling` | `legal_reserve_usable_for_losses` |
| ---: | ---: | ---: | --- | ---: |
| `$50,000.00` | `$10,000.00` | `$9,999.99` | **`true`** | **$5,000.00** |
| `$50,000.00` | `$10,000.00` | `$10,000.00` | **`true`** («no supere» incluye la igualdad) | **$5,000.00** |
| `$50,000.00` | `$10,000.00` | `$10,000.01` | **`false`** | **$5,000.00** (tramo de arriba, §1.6) |
| `$12,345.67` | `$2,469.13` | `$2,469.13` | **`true`** (`2.469,13 ≤ 2,469134`) | **$1,000.00** |
| `$12,345.67` | `$2,469.13` | `$2,469.14` | **`false`** | **$1,000.00** |
| `$0.00` | `$0.00` | `$0.00` | **`true`** | **$0.00** |
| `$0.00` | `$0.00` | `$0.01` | **`false`** | **$0.01** |
| `$0.03` | `$0.01` | `$0.01` | **`false`** (`0,01 > 0,006`: el umbral es la fracción, no el importe) | **$0.01** |

La última fila es la que distingue las dos lecturas: comparando contra el techo publicado (`$0.01`) el
saldo estaría dentro del límite, y contra la fracción exacta (`0,006`) no lo está. El ADR 030 §3.2
manda la fracción, así que el booleano es `false`.

```catala
#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Minus_One_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Minus_One_Cent:
  # Saldo 9.999,99 < umbral exacto 10.000: dentro del límite, y la reserva legal cubre las 5.000,00
  # de pérdidas que nadie más cubre, sin pasar de su saldo.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $9,999.99
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $5,000.00
  assertion result.legal_reserve_usable_for_losses = $5,000.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Reached_Exactly:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Reached_Exactly:
  # Saldo = techo = 10.000,00: «mientras no supere el límite» sigue cumpliéndose.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $10,000.00
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $5,000.00
  assertion result.legal_reserve_usable_for_losses = $5,000.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Plus_One_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Plus_One_Cent:
  # Saldo 10.000,01 > umbral 10.000: fuera del límite del apartado 2. La restricción ya no opera y
  # la reserva se aplica como cualquier otra: min(10.000,01; 5.000,00) = $5.000,00 (ADR 030 §3.3.2).
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $10,000.01
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = false
  assertion result.available_reserves_required = $5,000.00
  assertion result.legal_reserve_usable_for_losses = $5,000.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Rounded_Reached:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Rounded_Reached:
  # Techo de 12.345,67 x 0,20 = 2.469,134 -> $2,469.13 publicado; el saldo igual al importe publicado
  # sigue por debajo del umbral exacto, así que está dentro del límite.
  definition result.share_capital equals $12,345.67
  definition result.legal_reserve_balance equals $2,469.13
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $1,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $1,000.00
  assertion result.legal_reserve_usable_for_losses = $1,000.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Rounded_Exceeded:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Rounded_Exceeded:
  # Un céntimo por encima del techo publicado ($2,469.14 frente a 2,469134): fuera del límite.
  definition result.share_capital equals $12,345.67
  definition result.legal_reserve_balance equals $2,469.14
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $1,000.00
  assertion result.legal_reserve_within_ceiling = false
  assertion result.available_reserves_required = $1,000.00
  assertion result.legal_reserve_usable_for_losses = $1,000.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Zero_Capital_Zero_Reserve:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Zero_Capital_Zero_Reserve:
  # Capital $0.00: umbral 0 y saldo $0.00; no lo supera.
  definition result.share_capital equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $1,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $1,000.00
  assertion result.legal_reserve_usable_for_losses = $0.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Zero_Capital_One_Cent_Reserve:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Zero_Capital_One_Cent_Reserve:
  # Capital $0.00 y saldo $0.01: el único céntimo de reserva supera el umbral de 0; fuera del límite,
  # el importe aplicable es el céntimo entero.
  definition result.share_capital equals $0.00
  definition result.legal_reserve_balance equals $0.01
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $1,000.00
  assertion result.legal_reserve_within_ceiling = false
  assertion result.available_reserves_required = $1,000.00
  assertion result.legal_reserve_usable_for_losses = $0.01

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Three_Cents_Ceiling_Exceeded:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Three_Cents_Ceiling_Exceeded:
  # 0,03 x 0,20 = 0,006: el techo publicado es $0.01 pero el umbral exacto es 0,006, y un céntimo de
  # saldo lo supera (0,01 > 0,006). Comparado contra el importe publicado estaría dentro.
  definition result.share_capital equals $0.03
  definition result.legal_reserve_balance equals $0.01
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $1,000.00
  assertion result.legal_reserve_within_ceiling = false
  assertion result.available_reserves_required = $1,000.00
  assertion result.legal_reserve_usable_for_losses = $0.01
```

## 4. `LscLegalReserveAfterCapitalReduction` — art. 326: el 10 % del capital nuevo

El importe requerido es `0,10 × nuevo capital`, calculado sobre la cifra **ya reducida** y publicado en
`money` con un solo redondeo; la condición se decide en `decimal` contra la fracción exacta (§1.1 y
§1.7) y se cumple con el valor exacto («alcance» = «igual o superior», ADR 003 §1.1).

| Nuevo capital | 10 % exacto | Requerido publicado | Saldo legal | `legal_reserve_condition_met` |
| ---: | ---: | ---: | ---: | --- |
| `$100,000.00` | `10.000` | **$10,000.00** | `$9,999.99` | **`false`** |
| `$100,000.00` | `10.000` | **$10,000.00** | `$10,000.00` | **`true`** |
| `$100,000.00` | `10.000` | **$10,000.00** | `$10,000.01` | **`true`** |
| `$12,345.67` | `1.234,567` | **$1,234.57** | `$1,234.56` | **`false`** |
| `$12,345.67` | `1.234,567` | **$1,234.57** | `$1,234.57` | **`true`** |
| `$1,000,000.05` | `100.000,005` | **$100,000.01** | `$100,000.00` | **`false`** |
| `$250,000.00` | `25.000` | **$25,000.00** | `$25,000.00` | **`true`** |
| `$250,000.00` | `25.000` | **$25,000.00** | `-$1,000.00` | **`false`** |
| `$0.00` | `0` | **$0.00** | `$0.00` | **`true`** |
| `$0.01` | `0,001` | **$0.00** | `$0.00` | **`false`** (0 < 0,001) |
| `$0.02` | `0,002` | **$0.00** | `$0.00` | **`false`** (0 < 0,002) |
| `$0.05` | `0,005` | **$0.01** | `$0.00` | **`false`** |
| `$0.05` | `0,005` | **$0.01** | `$0.01` | **`true`** |

```catala
#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Below_Ten_Percent:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Below_Ten_Percent:
  # 100.000,00 x 0,10 = 10.000,00; un céntimo menos no alcanza el 10 % del nuevo capital.
  definition result.new_share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $9,999.99
  assertion result.legal_reserve_required_after_reduction = $10,000.00
  assertion result.legal_reserve_condition_met = false

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_At_Ten_Percent:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_At_Ten_Percent:
  # «alcance el diez por ciento»: 10.000,00 iguales al requerido cumplen la condición del art. 326.
  definition result.new_share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $10,000.00
  assertion result.legal_reserve_required_after_reduction = $10,000.00
  assertion result.legal_reserve_condition_met = true

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Above_Ten_Percent:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Above_Ten_Percent:
  # Un céntimo por encima del 10 %: la condición también se cumple.
  definition result.new_share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $10,000.01
  assertion result.legal_reserve_required_after_reduction = $10,000.00
  assertion result.legal_reserve_condition_met = true

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Required_Rounds_Up_Below:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Required_Rounds_Up_Below:
  # 12.345,67 x 0,10 = 1.234,567 -> $1,234.57; 1.234,56 no llega ni al importe ni al umbral.
  definition result.new_share_capital equals $12,345.67
  definition result.legal_reserve_balance equals $1,234.56
  assertion result.legal_reserve_required_after_reduction = $1,234.57
  assertion result.legal_reserve_condition_met = false

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Required_Rounds_Up_At:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Required_Rounds_Up_At:
  # El importe redondeado $1,234.57 supera el umbral exacto 1.234,567 y cumple.
  definition result.new_share_capital equals $12,345.67
  definition result.legal_reserve_balance equals $1,234.57
  assertion result.legal_reserve_required_after_reduction = $1,234.57
  assertion result.legal_reserve_condition_met = true

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Million_Half_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Million_Half_Cent:
  # 1.000.000,05 x 0,10 = 100.000,005 -> $100,000.01 (mitad al alza); 100.000,00 no llega.
  definition result.new_share_capital equals $1,000,000.05
  definition result.legal_reserve_balance equals $100,000.00
  assertion result.legal_reserve_required_after_reduction = $100,000.01
  assertion result.legal_reserve_condition_met = false

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Two_Hundred_Fifty_Thousand_At:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Two_Hundred_Fifty_Thousand_At:
  # 250.000,00 x 0,10 = 25.000 exactos; el saldo igual al requerido cumple.
  definition result.new_share_capital equals $250,000.00
  definition result.legal_reserve_balance equals $25,000.00
  assertion result.legal_reserve_required_after_reduction = $25,000.00
  assertion result.legal_reserve_condition_met = true

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Negative_Reserve_Balance:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Negative_Reserve_Balance:
  # Saldo de -$1.000,00 frente a 25.000,00 requeridos: la condición no se cumple.
  definition result.new_share_capital equals $250,000.00
  definition result.legal_reserve_balance equals -$1,000.00
  assertion result.legal_reserve_required_after_reduction = $25,000.00
  assertion result.legal_reserve_condition_met = false

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Zero_Capital:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Zero_Capital:
  # Umbral $0: capital nuevo $0.00 -> requerido $0.00 y umbral 0; un saldo de $0.00 lo alcanza.
  definition result.new_share_capital equals $0.00
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_required_after_reduction = $0.00
  assertion result.legal_reserve_condition_met = true

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Capital_One_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Capital_One_Cent:
  # 0,01 x 0,10 = 0,001 -> $0.00 publicado, pero el umbral exacto es 0,001 y un saldo de $0.00 no lo
  # alcanza (ADR 030 §3.2).
  definition result.new_share_capital equals $0.01
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_required_after_reduction = $0.00
  assertion result.legal_reserve_condition_met = false

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Capital_Two_Cents:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Capital_Two_Cents:
  # 0,02 x 0,10 = 0,002 -> $0.00 publicado, umbral exacto 0,002; 0 < 0,002 -> no cumple.
  definition result.new_share_capital equals $0.02
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_required_after_reduction = $0.00
  assertion result.legal_reserve_condition_met = false

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Capital_Five_Cents_Below:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Capital_Five_Cents_Below:
  # 0,05 x 0,10 = 0,005 -> $0.01; con saldo $0.00 no se alcanza.
  definition result.new_share_capital equals $0.05
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_required_after_reduction = $0.01
  assertion result.legal_reserve_condition_met = false

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Capital_Five_Cents_At:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Capital_Five_Cents_At:
  # Con un céntimo de reserva legal se supera el umbral exacto 0,005 del 10 % de $0.05.
  definition result.new_share_capital equals $0.05
  definition result.legal_reserve_balance equals $0.01
  assertion result.legal_reserve_required_after_reduction = $0.01
  assertion result.legal_reserve_condition_met = true
```

## 5. Las lecturas que fija el ADR 030 §3, y lo que queda abierto

El intento anterior dejaba tres salidas sin afirmar porque la spec congelada no decía cómo leerlas.
`ADR 030` §3.3 las fija, la recongelación de §8.2 las lleva al comentario de los tres `scope` y este
fichero las afirma en los escenarios discriminantes (§1.4, §1.6 y §3.1). No queda ninguna de las tres
como duda.

### 5.1 `legal_reserve_reaches_ceiling` mira la reserva después de la dotación

Caso discriminante (`ADR 030` §3.3.1): capital `$50,000.00`, saldo `$0.00`, beneficio `$100,000.00` →
dotación `$10,000.00` y `true`. Escenario `Endowment_Closes_Ceiling` de §2.4. Las tablas de §2.3 y §2.4
llevan la columna «reserva después» para que la auditoría *streaming* pueda recalcular las tres
lecturas de un vistazo.

### 5.2 `legal_reserve_usable_for_losses` no depende del tramo del límite

`ADR 030` §3.3.2: `min(max($0, saldo), max($0, pérdidas − otras reservas disponibles))` en los dos
tramos. Con capital `$50,000.00`, saldo `$10,000.01`, sin otras reservas y `$5,000.00` de pérdidas →
`$5,000.00` y `within_ceiling = false` (escenario `Ceiling_Plus_One_Cent` de §3.2). Las otras dos
lecturas que barajaba el intento anterior —`$0.00` y `min(saldo, pérdidas)`— darían `$0.00` y
`$5,000.00`; solo la tercera coincide aquí, y `Zero_Capital_One_Cent_Reserve` (`$0.01` frente a los
`$0.00` de la lectura «no habilito nada») separa las dos primeras.

### 5.3 `available_reserves_required` es el importe que las demás reservas deben cubrir

`ADR 030` §3.3.3: las pérdidas, con su signo, sin suelo; el déficit es el interno
`available_reserves_shortfall`. Este fichero afirma la salida en **todos** los escenarios de §3.1, no
solo cuando las otras reservas son `$0.00`. El caso que separa las dos lecturas es
`Negative_Available_Reserves`: con `-$500.00` disponibles y `$1,000.00` de pérdidas, el importe exigido
es `$1,000.00` y el déficit `$1,500.00`.

### 5.4 La única duda que sobrevive: la discontinuidad del importe publicado

El techo publicado y el umbral exacto discrepan cuando la fracción no es entera en céntimos, y eso
produce un caso que ni el BOE ni el ADR resuelven del todo: capital `$12,345.67`, saldo `$2,469.13` y
beneficio `$100,000.00`. El umbral exacto es `2,469134`, el saldo publicado es `$2,469.13`, «lo que
falta» es `$0.00` y la dotación es `$0.00`, mientras `legal_reserve_reaches_ceiling` es `false`
(`2.469,13 ≥ 2,469134` no se cumple). La misma cifra está **dentro** del límite en el apartado 2
(`2.469,13 ≤ 2,469134`, §3.2), porque «hasta que alcance» es `>=` y «mientras no supere» es `<=`: las
dos lecturas son coherentes entre sí, pero dejan una franja de un céntimo en la que el booleano de
§1.4 dice que la obligación de dotar no ha cesado y la dotación del ejercicio ya vale `$0.00`. Es una
consecuencia de la regla de §1.1, no una contradicción, y se abre como duda de severidad `baja` en el
cierre JSON para que el Auditor la cite como nota. Por eso ningún escenario de §2 afirma a la vez
dotación `$0.00` por techo cerrado y `reaches_ceiling = false` sobre esa franja: se prueba el umbral
con saldos que no caen en ella.

## 6. Cobertura de las fronteras y de las clases de entrada del ticket

Umbrales declarados por el backlog (`boundary_thresholds`: `$0`, `10 %`, `20 %`):

- **`$0`**, probado en `$0` y `$0.01` (el punto inferior sería un importe negativo): capital
  `$0.00`/`$0.01` en §2.1 y §3.2; beneficio `$0.00`/`$0.01` en §2.2; pérdidas `$0.00`/`$0.01` en §3.1;
  saldo legal `$0.00` y nuevo capital `$0.00`/`$0.01` en §4.
- **`10 %`** del art. 274.1: la frontera donde el 10 % del beneficio empata con lo que falta para el
  techo, en los tres literales de beneficio (§2.3), más el tope por el techo. Y el `10 %` del art. 326
  en `$9,999.99` / `$10,000.00` / `$10,000.01` sobre `$100,000.00`, en `$1,234.56` / `$1,234.57` sobre
  `$12,345.67` y en `$0.00` / `$0.01` sobre `$0.05` (§4).
- **`20 %`** del art. 274.1 y del art. 274.2: saldo contra techo en `u − 0.01`, `u` y `u + 0.01`, con el
  techo calculado sobre tres capitales distintos (`$50,000.00`, `$12,345.67` y `$0.03` en §3.2; dos en
  §2.4), incluida la igualdad que el precepto incluye («hasta que esta alcance» / «mientras no supere»)
  y la microescala de `$0.01`, `$0.02` y `$0.03` de capital que decide la comparación en `decimal`.

Clase de entrada declarada (`edge_classes`: `negative_money`): importes negativos literales en
`Negative_Profit` y `Negative_Reserve_Balance` (§2.5), en `Negative_Available_Reserves`,
`Negative_Losses` y `Negative_Reserve_Balance` (§3.1) y en `Negative_Reserve_Balance` (§4), cada uno
con su valor esperado calculado a mano.

Clases no declaradas por este ticket: la interfaz no divide por ninguna base, no recorre listas y no
maneja fechas, de modo que `zero_divisor`, `empty_and_singleton_list` y `boundary_dates` no tienen
entrada que probar en este módulo. Aun así, el capital social a `$0.00` de §2.1, §3.2 y §4 deja el
caso de «campo que se usa como referencia a cero» cubierto por si un cruce posterior lo pide.
