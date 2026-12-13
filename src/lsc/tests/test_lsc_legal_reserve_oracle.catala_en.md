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
`db474e4e1e1883a4de7d134e08ca531336d1ac43c20ec9f2cdcfc9d9e83aff6f`. Los tres *scopes* del ticket son
`LscLegalReserveEndowment` (art. 274.1), `LscLegalReserveAvailability` (art. 274.2) y
`LscLegalReserveAfterCapitalReduction` (art. 326), y todos los escenarios de este fichero se declaran
con el prefijo `Test_LscLegalReserve…_Oracle_`.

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

### 1.1 El techo del 20 % del art. 274.1 es un importe legal en `money`

«El veinte por ciento del capital social» es un importe: se calcula como un producto de `money` por el
tipo `decimal` `0.20` y redondea una sola vez al céntimo, mitad al alza (ADR 003 §3.b y §3.d). No hay
cadena de dos operaciones sobre `money` que pudiera redondear dos veces. Los casos de §2.1 fijan esa
aritmética con los cuatro redondeos posibles: `$12,345.67 × 0,20 = 2.469,134` → **$2,469.13**;
`$12,345.68 × 0,20 = 2.469,136` → **$2,469.14**; `$0.02 × 0,20 = 0,004` → **$0.00**;
`$0.03 × 0,20 = 0,006` → **$0.01**.

### 1.2 La dotación es el mínimo entre el 10 % del beneficio y lo que falta para el techo

El art. 274.1 manda destinar «una cifra igual al diez por ciento del beneficio del ejercicio» a la
reserva legal **hasta que esta alcance** el 20 % del capital social. La dotación es, por tanto,
`min(0,10 × beneficio, techo − saldo)`: el 10 % es una cifra de la ley (producto de `money`, ADR 003
§3.b) y lo que falta para el techo es una resta exacta de dos importes legales. El suelo es `$0`
(ADR 003 §4.1): un beneficio negativo no obliga a dotar nada y la pérdida conserva su signo en la
cuenta de resultados del llamador, no en esta salida; y un saldo ya por encima del techo deja «lo que
falta» en negativo, que la dotación no puede devolver (art. 274.1 solo habla de destinar, nunca de
liberar reserva).

### 1.3 «Mientras no supere el límite indicado» es `<=` (art. 274.2)

La tabla de desigualdades del ADR 003 §1.1 es explícita: «no supere U» se modela `<= U`, el valor
exacto queda dentro. Un saldo de reserva legal **igual** al 20 % del capital está, por tanto, dentro
del límite, y uno de un céntimo más está fuera. La frontera se prueba en `u − 0.01`, `u` y `u + 0.01`
en §2.4 y §3.2.

### 1.4 Las otras reservas disponibles y el importe que falta (art. 274.2)

El apartado 2 solo permite aplicar la reserva legal a compensar pérdidas «en el caso de que no existan
otras reservas disponibles suficientes para este fin». De ahí:

- el déficit de otras reservas es `max($0, pérdidas − reservas disponibles)`, y
- la cifra de reservas disponibles que la ley toma como referencia para cubrir las pérdidas es la
  propia cifra de pérdidas **con su signo**: `available_reserves_required` es `losses_to_be_offset`
  tal cual, sin suelo.

El suelo `$0` va donde el precepto lo impone —el déficit interno y el importe aplicable de la reserva
legal, §1.5— y **no** sobre la cifra de referencia: el art. 274.2 no contiene ninguna cláusula de no
negatividad (no dice «no podrá ser negativo», ni «sin que pueda resultar negativa», ni «en todo caso
será cero»), y ADR 003 §4.1 solo manda acotar donde la ley lo dice, de modo que fuera de esos casos
el signo se conserva y se ve (ADR 023 §2). Unas reservas disponibles negativas también conservan su
signo: un saldo negativo no es un saldo disponible y aumenta el déficit en su cuantía, de modo que
unas pérdidas de `$1,000.00` con `-$500.00` disponibles dejan un déficit de `$1,500.00`. Unas pérdidas
negativas no son una pérdida a compensar: el déficit se acota en `$0` y nada se aplica, mientras que
la cifra de referencia conserva el signo del dato (`-$1,000.00`).

### 1.5 La reserva legal que se puede destinar a pérdidas

Dentro del límite, la reserva legal es el último recurso: se aplica solo al déficit que las otras
reservas no cubren y nunca por más de su propio saldo. La salida es
`max($0, min(saldo, déficit))`, y el suelo `$0` recoge el saldo negativo de una reserva legal
ficticia (ADR 023 §2 y ADR 003 §4.1).

### 1.6 El art. 326 es el 10 % del capital **nuevo**

Tras la reducción, la condición para repartir dividendos es que la reserva legal «alcance el diez por
ciento del nuevo capital». El importe requerido es `0,10 × nuevo capital` (producto de `money`, ADR
003 §3.b) sobre la cifra ya reducida, no sobre la anterior, y la condición se cumple con el valor
exacto: «alcance» incluye la igualdad (ADR 003 §1.1, «igual o superior a U»).

### 1.7 Lo que este fichero no afirma, y por qué

Dos salidas de la spec congelada admiten más de una lectura y este fichero **no las afirma** en los
casos en que las lecturas discrepan; §5 deja la aritmética de la discrepancia y el cierre JSON la
abre como duda, para que el Planner o un ADR la resuelvan antes de fusionar. Afirmar ahí un valor sería
inventar la regla que el texto no da.

## 2. `LscLegalReserveEndowment` — art. 274.1: techo del 20 % y dotación del 10 %

### 2.1 El techo redondeado al céntimo

Capital social `$12,345.67` → techo `2.469,134` → **$2,469.13**. Capital `$12,345.68` → `2.469,136` →
**$2,469.14**. Capital `$0.02` → `0,004` → **$0.00**. Capital `$0.03` → `0,006` → **$0.01**. Capital
`$0.01` → `0,002` → **$0.00**. Capital `$0.00` → **$0.00**.

```catala
#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Rounds_Down:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Rounds_Down:
  # 12.345,67 x 0,20 = 2.469,134 -> $2,469.13 (mitad al alza, ADR 003 §3.d).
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
  # 12.345,68 x 0,20 = 2.469,136 -> $2,469.14.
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
  # 0,02 x 0,20 = 0,004 -> $0.00.
  definition result.share_capital equals $0.02
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $0.00
  assertion result.legal_reserve_ceiling = $0.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = true

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Rounds_Half_Up:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Rounds_Half_Up:
  # 0,03 x 0,20 = 0,006 -> $0.01.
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
  # 0,01 x 0,20 = 0,002 -> $0.00; con techo $0.00 y saldo $0.00 el límite ya está alcanzado.
  definition result.share_capital equals $0.01
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $0.00
  assertion result.legal_reserve_ceiling = $0.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = true

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Capital_Zero:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Capital_Zero:
  # Umbral $0: capital $0.00 -> techo $0.00; nada que dotar.
  definition result.share_capital equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.profit_of_the_year equals $0.00
  assertion result.legal_reserve_ceiling = $0.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = true
```

### 2.2 El 10 % del beneficio, con el techo lejos

Capital `$50,000.00` → techo `$10,000.00` y saldo `$0.00`, de modo que lo que falta es el techo entero
y manda el 10 % del beneficio: `$0.01 × 0,10 = 0,001` → **$0.00**; `$0.05 × 0,10 = 0,005` →
**$0.01**; `$1.00 × 0,10 = 0,10` → **$0.10**; `$0.00` → **$0.00**.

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
  # 0,01 x 0,10 = 0,001 -> $0.00.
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
  # 0,05 x 0,10 = 0,005 -> $0.01 (mitad al alza).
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
  # 1,00 x 0,10 = 0,10 -> $0.10.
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

| Beneficio | 10 % del beneficio | Falta para el techo | Dotación esperada |
| --- | ---: | ---: | ---: |
| `$59,999.90` | `5.999,99` | `$6,000.00` | **$5,999.99** (manda el 10 %) |
| `$60,000.00` | `6.000,00` | `$6,000.00` | **$6,000.00** (empate) |
| `$60,000.10` | `6.000,01` | `$6,000.00` | **$6,000.00** (manda el techo) |
| `$1,000,000.00` | `100.000,00` | `$6,000.00` | **$6,000.00** (manda el techo) |

```catala
#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ten_Percent_Below_Missing:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ten_Percent_Below_Missing:
  # 59.999,90 x 0,10 = 5.999,99 < 6.000,00 de falta: la dotación es el 10 %.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $4,000.00
  definition result.profit_of_the_year equals $59,999.90
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $5,999.99

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ten_Percent_Equals_Missing:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ten_Percent_Equals_Missing:
  # 60.000,00 x 0,10 = 6.000,00 = falta: el mínimo vale lo mismo por los dos lados.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $4,000.00
  definition result.profit_of_the_year equals $60,000.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $6,000.00

#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ten_Percent_Above_Missing:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ten_Percent_Above_Missing:
  # 60.000,10 x 0,10 = 6.000,01 > 6.000,00 de falta: manda el techo del 20 %.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $4,000.00
  definition result.profit_of_the_year equals $60,000.10
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $6,000.00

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
```

### 2.4 La frontera del 20 %: el saldo contra el techo

Capital `$50,000.00` → techo `$10,000.00`. El saldo de la reserva legal se prueba en `$9,999.99`,
`$10,000.00` y `$10,000.01`:

| Saldo | Falta para el techo | Beneficio | Dotación esperada | `legal_reserve_reaches_ceiling` |
| ---: | ---: | ---: | ---: | --- |
| `$9,999.99` | `$0.01` | `$100,000.00` | **$0.01** | no se afirma (§5.1) |
| `$10,000.00` | `$0.00` | `$100,000.00` | **$0.00** | **`true`** |
| `$10,000.01` | `−$0.01` | `$100,000.00` | **$0.00** (suelo) | **`true`** |
| `$9,999.99` | `$0.01` | `$0.00` | **$0.00** | **`false`** |
| `$10,000.01` | `−$0.01` | `$0.00` | **$0.00** | **`true`** |

```catala
#[test]
declaration scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Minus_One_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_LscLegalReserveEndowment_Oracle_Ceiling_Minus_One_Cent:
  # Techo 10.000,00, saldo 9.999,99: falta un céntimo y el 10 % del beneficio lo cubre.
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $9,999.99
  definition result.profit_of_the_year equals $100,000.00
  assertion result.legal_reserve_ceiling = $10,000.00
  assertion result.legal_reserve_endowment = $0.01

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

Con beneficio `-$1,000.00` el 10 % es `-$100.00`: no hay cifra que destinar y la dotación es `$0.00`.
Con saldo `-$500.00` y capital `$50,000.00`, lo que falta es `10.000,00 + 500,00 = $10,500.00`, de modo
que el 10 % del beneficio (`$10,000.00`) manda y la reserva sigue sin llegar al techo
(`−500,00 + 10.000,00 = 9.500,00 < 10.000,00`).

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

Capital `$50,000.00` → techo `$10,000.00` (misma aritmética que §1.1). El déficit de otras reservas es
`pérdidas − disponibles` acotado en `$0` arriba (§1.4), y la reserva legal se aplica al déficit sin
pasar de su saldo (§1.5).

### 3.1 El déficit de otras reservas y la suficiencia

| Disponibles | Pérdidas | Déficit | `available_reserves_required` | Saldo legal | `legal_reserve_usable_for_losses` |
| ---: | ---: | ---: | ---: | ---: | ---: |
| `$0.00` | `$0.00` | `$0.00` | **$0.00** | `$0.00` | **$0.00** |
| `$0.00` | `$0.01` | `$0.01` | **$0.01** | `$0.00` | **$0.00** |
| `$5,000.00` | `$5,000.00` | `$0.00` | no se afirma (§5.3) | `$5,000.00` | **$0.00** |
| `$4,999.99` | `$5,000.00` | `$0.01` | no se afirma (§5.3) | `$5,000.00` | **$0.01** |
| `$2,000.00` | `$5,000.00` | `$3,000.00` | no se afirma (§5.3) | `$5,000.00` | **$3,000.00** |
| `$0.00` | `$5,000.00` | `$5,000.00` | **$5,000.00** | `$2,000.00` | **$2,000.00** |
| `$2,000.00` | `$5,000.00` | `$3,000.00` | no se afirma (§5.3) | `$2,000.00` | **$2,000.00** |
| `-$500.00` | `$1,000.00` | `$1,500.00` | no se afirma (§5.3) | `$3,000.00` | **$1,500.00** |
| `$0.00` | `-$1,000.00` | `$0.00` | **-$1,000.00** (signo del dato, §1.4) | `$3,000.00` | **$0.00** |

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
  # Un céntimo de pérdidas y ninguna otra reserva: el déficit es $0.01, pero no hay saldo legal.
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
  # 5.000,00 disponibles para 5.000,00 de pérdidas: «otras reservas suficientes» (art. 274.2).
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $5,000.00
  definition result.available_reserves equals $5,000.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = true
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
  assertion result.legal_reserve_usable_for_losses = $2,000.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Negative_Available_Reserves:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Negative_Available_Reserves:
  # Disponibles de -$500,00: el déficit es 1.000,00 + 500,00 = $1.500,00 (ADR 023 §2).
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $3,000.00
  definition result.available_reserves equals -$500.00
  definition result.losses_to_be_offset equals $1,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.legal_reserve_usable_for_losses = $1,500.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Negative_Losses:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Negative_Losses:
  # Pérdidas de -$1.000,00 no son una pérdida a compensar: el déficit se acota en $0.00 y nada se
  # aplica, pero la cifra de referencia conserva el signo del dato (-$1.000,00; ADR 003 §4.1).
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

### 3.2 La frontera del 20 % en el apartado 2

Capital `$50,000.00` → techo `$10,000.00`; capital `$12,345.67` → techo `$2,469.13`.

| Capital | Techo | Saldo legal | `legal_reserve_within_ceiling` |
| ---: | ---: | ---: | --- |
| `$50,000.00` | `$10,000.00` | `$9,999.99` | **`true`** |
| `$50,000.00` | `$10,000.00` | `$10,000.00` | **`true`** («no supere» incluye la igualdad) |
| `$50,000.00` | `$10,000.00` | `$10,000.01` | **`false`** |
| `$12,345.67` | `$2,469.13` | `$2,469.13` | **`true`** |
| `$12,345.67` | `$2,469.13` | `$2,469.14` | **`false`** |
| `$0.00` | `$0.00` | `$0.00` | **`true`** |
| `$0.00` | `$0.00` | `$0.01` | **`false`** |

```catala
#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Minus_One_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Minus_One_Cent:
  # Saldo 9.999,99 < techo 10.000,00: dentro del límite.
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
  # Saldo 10.000,01 > techo 10.000,00: fuera del límite del apartado 2 (el importe aplicable, §5.2).
  definition result.share_capital equals $50,000.00
  definition result.legal_reserve_balance equals $10,000.01
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = false
  assertion result.available_reserves_required = $5,000.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Rounded_Reached:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Ceiling_Rounded_Reached:
  # Techo de 12.345,67 x 0,20 = 2.469,134 -> $2,469.13; saldo igual al techo redondeado.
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
  # Un céntimo por encima del techo redondeado ($2,469.14 frente a $2,469.13).
  definition result.share_capital equals $12,345.67
  definition result.legal_reserve_balance equals $2,469.14
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $1,000.00
  assertion result.legal_reserve_within_ceiling = false
  assertion result.available_reserves_required = $1,000.00

#[test]
declaration scope Test_LscLegalReserveAvailability_Oracle_Zero_Capital_Zero_Reserve:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_LscLegalReserveAvailability_Oracle_Zero_Capital_Zero_Reserve:
  # Capital $0.00: techo $0.00 y saldo $0.00; no lo supera.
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
  # Capital $0.00 y saldo $0.01: el único céntimo de reserva ya supera el techo de $0.00.
  definition result.share_capital equals $0.00
  definition result.legal_reserve_balance equals $0.01
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $1,000.00
  assertion result.legal_reserve_within_ceiling = false
  assertion result.available_reserves_required = $1,000.00
```

## 4. `LscLegalReserveAfterCapitalReduction` — art. 326: el 10 % del capital nuevo

El importe requerido es `0,10 × nuevo capital`, calculado sobre la cifra **ya reducida**. La condición
se cumple con el valor exacto («alcance» = «igual o superior», ADR 003 §1.1).

| Nuevo capital | 10 % requerido | Saldo legal | `legal_reserve_condition_met` |
| ---: | ---: | ---: | --- |
| `$100,000.00` | **$10,000.00** | `$9,999.99` | **`false`** |
| `$100,000.00` | **$10,000.00** | `$10,000.00` | **`true`** |
| `$100,000.00` | **$10,000.00** | `$10,000.01` | **`true`** |
| `$12,345.67` | **$1,234.57** (`1.234,567` al alza) | `$1,234.56` | **`false`** |
| `$12,345.67` | **$1,234.57** | `$1,234.57` | **`true`** |
| `$1,000,000.05` | **$100,000.01** (`100.000,005` al alza) | `$100,000.00` | **`false`** |
| `$250,000.00` | **$25,000.00** | `$25,000.00` | **`true`** |
| `$250,000.00` | **$25,000.00** | `-$1,000.00` | **`false`** |
| `$0.00` | **$0.00** | `$0.00` | **`true`** |
| `$0.01` | **$0.00** (`0,001`) | `$0.00` | **`true`** |
| `$0.05` | **$0.01** (`0,005` al alza) | `$0.00` | **`false`** |
| `$0.05` | **$0.01** | `$0.01` | **`true`** |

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
  # 12.345,67 x 0,10 = 1.234,567 -> $1,234.57; 1.234,56 no llega.
  definition result.new_share_capital equals $12,345.67
  definition result.legal_reserve_balance equals $1,234.56
  assertion result.legal_reserve_required_after_reduction = $1,234.57
  assertion result.legal_reserve_condition_met = false

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Required_Rounds_Up_At:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Required_Rounds_Up_At:
  # El importe redondeado $1,234.57 sí alcanza el 10 % del capital nuevo.
  definition result.new_share_capital equals $12,345.67
  definition result.legal_reserve_balance equals $1,234.57
  assertion result.legal_reserve_required_after_reduction = $1,234.57
  assertion result.legal_reserve_condition_met = true

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Million_Half_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Million_Half_Cent:
  # 1.000.000,05 x 0,10 = 100.000,005 -> $100,000.01 (mitad al alza).
  definition result.new_share_capital equals $1,000,000.05
  definition result.legal_reserve_balance equals $100,000.00
  assertion result.legal_reserve_required_after_reduction = $100,000.01
  assertion result.legal_reserve_condition_met = false

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Two_Hundred_Fifty_Thousand_At:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Two_Hundred_Fifty_Thousand_At:
  # 250.000,00 x 0,10 = 25.000,00 exactos; el saldo igual al requerido cumple.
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
  # Umbral $0: capital nuevo $0.00 -> requerido $0.00 y un saldo de $0.00 lo alcanza.
  definition result.new_share_capital equals $0.00
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_required_after_reduction = $0.00
  assertion result.legal_reserve_condition_met = true

#[test]
declaration scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Capital_One_Cent:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_LscLegalReserveAfterCapitalReduction_Oracle_Capital_One_Cent:
  # 0,01 x 0,10 = 0,001 -> $0.00; un saldo de $0.00 alcanza un requerido de $0.00.
  definition result.new_share_capital equals $0.01
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_required_after_reduction = $0.00
  assertion result.legal_reserve_condition_met = true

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
  # Con un céntimo de reserva legal se alcanza el 10 % redondeado de $0.05.
  definition result.new_share_capital equals $0.05
  definition result.legal_reserve_balance equals $0.01
  assertion result.legal_reserve_required_after_reduction = $0.01
  assertion result.legal_reserve_condition_met = true
```

## 5. Fronteras que este fichero no afirma, y por qué

### 5.1 `legal_reserve_reaches_ceiling`: ¿el saldo de antes o el de después de la dotación?

El art. 274.1 dice que se destinará el 10 % «hasta que esta alcance, al menos, el veinte por ciento del
capital social». La metadata congelada publica un booleano `legal_reserve_reaches_ceiling` y **no dice
si se refiere al saldo de la reserva antes de la dotación del ejercicio o al saldo una vez practicada
esa dotación**. Las dos lecturas coinciden en casi todo el dominio:

| Caso | Techo | Saldo | Dotación | Lectura «saldo de antes» | Lectura «saldo de después» |
| --- | ---: | ---: | ---: | --- | --- |
| §2.4 alcanzado | `$10,000.00` | `$10,000.00` | `$0.00` | `true` | `true` |
| §2.4 superado | `$10,000.00` | `$10,000.01` | `$0.00` | `true` | `true` |
| §2.4 sin beneficio | `$10,000.00` | `$9,999.99` | `$0.00` | `false` | `false` |
| §2.5 saldo negativo | `$10,000.00` | `-$500.00` | `$10,000.00` | `false` | `false` |
| **discriminante** | `$10,000.00` | `$0.00` | `$10,000.00` | **`false`** | **`true`** |
| **discriminante** | `$10,000.00` | `$9,999.99` | `$0.01` | **`false`** | **`true`** |
| **discriminante** | `$10,000.00` | `$4,000.00` | `$6,000.00` | **`false`** | **`true`** |

Los casos discriminantes son exactamente los del mínimo de §2.3 y el `u − 0.01` del techo, que es donde
la dotación cierra el hueco: allí, con el saldo de antes, la reserva no ha llegado al techo, y con el
saldo de después, sí. Por eso los escenarios de §2.3 y `Ceiling_Minus_One_Cent` afirman el techo y la
dotación —que no dependen de la lectura— y **no** afirman el booleano. La duda queda abierta en el
cierre JSON (`open_doubts`) para que el Planner o un ADR fijen la lectura; el fichero de tests del
Coder y la auditoría *streaming* deben contrastarla con esta misma tabla.

### 5.2 `legal_reserve_usable_for_losses` cuando el saldo ya supera el techo

El apartado 2 habla «mientras no supere el límite indicado»: por encima del techo el precepto no
gobierna y la reserva legal deja de estar atrapada. La spec congelada no dice qué importe publica
`legal_reserve_usable_for_losses` en ese tramo y caben tres lecturas, todas defendibles:
`min(saldo, déficit)` (la parte atrapada absorbe el déficit y el exceso es libre, que es lo mismo),
`$0.00` (la reserva ya no está restringida y el precepto no habilita nada) y `min(saldo, pérdidas)`
(la reserva entera es libre y solo la limita el importe de las pérdidas). Con capital `$50,000.00`,
saldo `$10,000.01`, sin otras reservas y `$5,000.00` de pérdidas, las tres lecturas darían
`$5,000.00`, `$0.00` y `$5,000.00`. Por eso los escenarios `Ceiling_Plus_One_Cent`,
`Ceiling_Rounded_Exceeded` y `Zero_Capital_One_Cent_Reserve` afirman `legal_reserve_within_ceiling =
false` y `available_reserves_required`, y no afirman esta salida. Duda abierta en el cierre JSON.

### 5.3 `available_reserves_required`: ¿lo que la ley exige o lo que falta?

El art. 274.2 exige que «no existan otras reservas disponibles suficientes para este fin», de modo que
la cifra que la ley pone como referencia es la de las pérdidas a compensar, **con su signo**
(`losses_to_be_offset`, §1.4). La metadata congelada publica además el interno
`available_reserves_shortfall`, que es lo que falta (`max($0, pérdidas − disponibles)`). Este fichero
afirma `available_reserves_required` solo en los casos en que las otras reservas disponibles son
`$0.00`, donde la única diferencia que queda entre las dos lecturas es el signo de unas pérdidas
negativas: con `-$1,000.00` la referencia es `-$1,000.00` y el déficit `$0.00`, y el fichero afirma la
referencia porque el suelo solo cae donde la ley lo dice (ADR 003 §4.1). En los demás casos se afirma
el déficit a través del importe aplicable de la reserva legal, que no depende de la lectura. Duda
abierta en el cierre JSON.

## 6. Cobertura de las fronteras y de las clases de entrada del ticket

Umbrales declarados por el backlog (`boundary_thresholds`: `$0`, `10 %`, `20 %`):

- **`$0`**, probado en `$0` y `$0.01` (el punto inferior sería un importe negativo): capital
  `$0.00`/`$0.01` en §2.1; beneficio `$0.00`/`$0.01` en §2.2; pérdidas `$0.00`/`$0.01` en §3.1;
  saldo legal `$0.00` y nuevo capital `$0.00`/`$0.01` en §4.
- **`10 %`** del art. 274.1: la frontera donde el 10 % del beneficio empata con lo que falta para el
  techo, en los tres literales de beneficio (§2.3), más el tope por el techo. Y el `10 %` del art. 326
  en `$1,234.56` / `$1,234.57` / con el requerido exacto de `$10,000.00` (§4).
- **`20 %`** del art. 274.1 y del art. 274.2: saldo contra techo en `u − 0.01`, `u` y `u + 0.01`, con el
  techo calculado sobre dos capitales distintos (§2.4 y §3.2), incluida la igualdad que el precepto
  incluye («hasta que esta alcance» / «mientras no supere»).

Clase de entrada declarada (`edge_classes`: `negative_money`): importes negativos literales en
`Negative_Profit` y `Negative_Reserve_Balance` (§2.5), en `Negative_Available_Reserves`,
`Negative_Losses` y `Negative_Reserve_Balance` (§3.1) y en `Negative_Reserve_Balance` (§4), cada uno
con su valor esperado calculado a mano.

Clases no declaradas por este ticket: la interfaz no divide por ninguna base, no recorre listas y no
maneja fechas, de modo que `zero_divisor`, `empty_and_singleton_list` y `boundary_dates` no tienen
entrada que probar en este módulo. Aun así, el capital social a `$0.00` de §2.1, §3.2 y §4 deja el
caso de «campo que se usa como referencia a cero» cubierto por si un cruce posterior lo pide.
