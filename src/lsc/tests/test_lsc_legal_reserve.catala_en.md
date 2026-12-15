> Using Lsc_legal_reserve

# Tests de frontera — `Lsc_legal_reserve` (W4-LSC-02, arts. 274 y 326 LSC)

## 0. Cobertura

`LscLegalReserveEndowment` (art. 274.1): el diez por ciento del beneficio del ejercicio, el techo del
veinte por ciento del capital social, la dotación acotada por lo que falta para el techo, el suelo de
`$0` con un beneficio del ejercicio negativo y el redondeo único del producto en el céntimo que lo
hace cambiar de lado (`$150,000.04` frente a `$150,000.05`).

`LscLegalReserveAvailability` (art. 274.2): el saldo de la reserva legal en el techo por los dos lados
—el límite se supera «mientras no supere el límite indicado»—, las demás reservas disponibles
suficientes (uso nulo), insuficientes por un céntimo y superadas por un céntimo, la reserva legal menor
que lo que falta, y el importe de pérdidas en `$0` y en `$0.01`.

`LscLegalReserveAfterCapitalReduction` (art. 326): el diez por ciento del nuevo capital, la condición
habilitante del reparto en su frontera por los dos lados y el capital de `$0` y de `$0.01`.

Cada umbral del backlog se prueba en su frontera: `$0` en `$0.00` y en `$0.01`; el veinte por ciento del
capital, con el saldo de la reserva legal en `$19,999.99`, `$20,000.00` y `$20,000.01` sobre un capital de
`$100,000.00`; y el diez por ciento, con el de la dotación en el céntimo que separa dos redondeos y con
el del nuevo capital en `$24,999.99`, `$25,000.00` y `$25,000.01` sobre `$250,000.00`.

Las tres comparaciones contra un porcentaje del capital se deciden en `decimal` (ADR 003 §3.a y
ADR 020 §5), y por eso cada una lleva además los dos casos discriminantes del redondeo: un capital cuyo
porcentaje redondea a la baja con el saldo justo en el importe redondeado —`$12,345.67` al veinte por
ciento y `$12,345.64` al diez por ciento, condición que no se alcanza— y uno cuyo porcentaje redondea al
alza con el saldo justo en el importe redondeado —`$12,345.68` al veinte por ciento y `$12,345.65` al
diez por ciento—. Comparar contra el importe redondeado invertiría los cuatro.

El techo que mide la distancia a la dotación es, además, el importe **alcanzable** más pequeño que ya
cumple el umbral exacto del precepto (ADR 038 §1): cuando el veinte por ciento tiene fracción de céntimo
y redondea a la baja, el importe publicado se queda un céntimo corto y el techo que mide la distancia es
ese importe más un céntimo. Con `$12,345.67` de capital el saldo de `$2,469.13` deja por tanto un céntimo
de dotación y la reserva alcanza el veinte por ciento con él, de modo que la obligación se extingue en un
paso en lugar de quedar en un estado sin salida (dotación `$0.00` con el techo sin alcanzar).

La misma regla en la microescala, donde el porcentaje del capital no llega a un céntimo: `$0.02` al
veinte por ciento deja el techo publicado en `$0.00`, el umbral exacto en `$0.004` y el importe alcanzable
en `$0.01`, de modo que un saldo nulo no alcanza el techo y un céntimo de dotación lo cierra; `$0.03` deja el techo publicado en `$0.01` y el umbral exacto en `$0.006`, de
modo que un saldo de `$0.01` ya supera el límite del art. 274.2; y `$0.05` al diez por ciento deja la
reserva exigida publicada en `$0.01` con el umbral exacto en `$0.005`, que un saldo nulo no alcanza y uno
de `$0.01` sí.

## 1. Art. 274.1 — dotación y techo del veinte por ciento

```catala
#[test]
declaration scope Test_Dotacion_Completa_Hasta_El_Techo:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Dotacion_Completa_Hasta_El_Techo:
  definition result.profit_of_the_year equals $200,000.00
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_endowment = $20,000.00
  assertion result.legal_reserve_ceiling = $20,000.00
  assertion result.legal_reserve_reaches_ceiling = true
```
```catala
#[test]
declaration scope Test_Saldo_Un_Centimo_Bajo_El_Techo:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Saldo_Un_Centimo_Bajo_El_Techo:
  definition result.profit_of_the_year equals $200,000.00
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $19,999.99
  assertion result.legal_reserve_endowment = $0.01
  assertion result.legal_reserve_ceiling = $20,000.00
  assertion result.legal_reserve_reaches_ceiling = true
```
```catala
#[test]
declaration scope Test_Saldo_En_El_Techo:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Saldo_En_El_Techo:
  definition result.profit_of_the_year equals $200,000.00
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $20,000.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_ceiling = $20,000.00
  assertion result.legal_reserve_reaches_ceiling = true
```
```catala
#[test]
declaration scope Test_Saldo_Un_Centimo_Sobre_El_Techo:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Saldo_Un_Centimo_Sobre_El_Techo:
  definition result.profit_of_the_year equals $200,000.00
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $20,000.01
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_ceiling = $20,000.00
  assertion result.legal_reserve_reaches_ceiling = true
```
```catala
#[test]
declaration scope Test_Dotacion_Acotada_Por_El_Hueco:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Dotacion_Acotada_Por_El_Hueco:
  definition result.profit_of_the_year equals $200,000.00
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $19,990.00
  assertion result.legal_reserve_endowment = $10.00
  assertion result.legal_reserve_reaches_ceiling = true
```
```catala
#[test]
declaration scope Test_Dotacion_No_Llega_Al_Techo:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Dotacion_No_Llega_Al_Techo:
  definition result.profit_of_the_year equals $10,000.00
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_endowment = $1,000.00
  assertion result.legal_reserve_ceiling = $20,000.00
  assertion result.legal_reserve_reaches_ceiling = false
```
```catala
#[test]
declaration scope Test_Beneficio_Cero:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Beneficio_Cero:
  definition result.profit_of_the_year equals $0.00
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = false
```
```catala
#[test]
declaration scope Test_Beneficio_Un_Centimo:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Beneficio_Un_Centimo:
  definition result.profit_of_the_year equals $0.01
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = false
```
```catala
#[test]
declaration scope Test_Beneficio_Negativo:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Beneficio_Negativo:
  definition result.profit_of_the_year equals -$10,000.00
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_ceiling = $20,000.00
  assertion result.legal_reserve_reaches_ceiling = false
```
```catala
#[test]
declaration scope Test_Diez_Por_Ciento_Redondeo_A_La_Baja:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Diez_Por_Ciento_Redondeo_A_La_Baja:
  definition result.profit_of_the_year equals $150,000.04
  definition result.share_capital equals $1,000,000.00
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_endowment = $15,000.00
  assertion result.legal_reserve_reaches_ceiling = false
```
```catala
#[test]
declaration scope Test_Diez_Por_Ciento_Redondeo_A_La_Alza:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Diez_Por_Ciento_Redondeo_A_La_Alza:
  definition result.profit_of_the_year equals $150,000.05
  definition result.share_capital equals $1,000,000.00
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_endowment = $15,000.01
  assertion result.legal_reserve_reaches_ceiling = false
```
```catala
#[test]
declaration scope Test_Techo_Redondeo_A_La_Baja_Saldo_En_El_Importe_Redondeado:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Techo_Redondeo_A_La_Baja_Saldo_En_El_Importe_Redondeado:
  # 20 % de $12,345.67 = $2,469.134 exacto; el importe publicado redondea a la baja, $2,469.13. Un
  # saldo igual a ese importe todavía no ha llegado al veinte por ciento del capital —la comparación
  # va en `decimal` y no contra el importe redondeado (ADR 003 §3.a y ADR 020 §5)—, así que queda un
  # céntimo que dotar: el techo que mide la distancia es el importe alcanzable, $2,469.14 (ADR 038
  # §1). Con la dotación de un céntimo la reserva alcanza el umbral exacto y la obligación se
  # extingue, en lugar de quedar en dotación `$0.00` con el techo sin alcanzar para siempre.
  definition result.profit_of_the_year equals $200,000.00
  definition result.share_capital equals $12,345.67
  definition result.legal_reserve_balance equals $2,469.13
  assertion result.legal_reserve_ceiling = $2,469.13
  assertion result.legal_reserve_endowment = $0.01
  assertion result.legal_reserve_reaches_ceiling = true
```
```catala
#[test]
declaration scope Test_Techo_Redondeo_A_La_Baja_Progreso_En_Dos_Centimos:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Techo_Redondeo_A_La_Baja_Progreso_En_Dos_Centimos:
  # La misma frontera un céntimo más abajo: con el saldo en $2,469.12 faltan $0,014 para el umbral
  # exacto de $2,469.134, y el importe alcanzable más pequeño que lo cumple es $2,469.14. La dotación
  # es de dos céntimos y un solo ejercicio la cierra. Con el techo monetario —$0,01 de distancia— la
  # reserva se quedaría en $2,469.13 sin alcanzar el veinte por ciento, y en el ejercicio siguiente la
  # misma entrada volvería a dar una distancia nula: el estado no tendría salida (ADR 038 §1).
  definition result.profit_of_the_year equals $200,000.00
  definition result.share_capital equals $12,345.67
  definition result.legal_reserve_balance equals $2,469.12
  assertion result.legal_reserve_ceiling = $2,469.13
  assertion result.legal_reserve_endowment = $0.02
  assertion result.legal_reserve_reaches_ceiling = true
```
```catala
#[test]
declaration scope Test_Techo_Redondeo_A_La_Baja_Diez_Por_Ciento_Bajo_El_Centimo:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Techo_Redondeo_A_La_Baja_Diez_Por_Ciento_Bajo_El_Centimo:
  # El otro extremo del mismo estado, y el único que el ADR 038 §1 deja abierto: el diez por ciento
  # del beneficio es inferior a un céntimo ($0,001 de $0,01), de modo que no hay importe que dotar y
  # la reserva sigue sin alcanzar el techo. No es un estado sin salida —lo extingue un beneficio del
  # ejercicio mayor, que es una entrada del llamador—, a diferencia de la distancia al techo, que se
  # mide con el saldo y el capital y no cambia sola.
  definition result.profit_of_the_year equals $0.01
  definition result.share_capital equals $12,345.67
  definition result.legal_reserve_balance equals $2,469.13
  assertion result.legal_reserve_ceiling = $2,469.13
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = false
```
```catala
#[test]
declaration scope Test_Techo_Redondeo_A_La_Alza_Saldo_En_El_Importe_Redondeado:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Techo_Redondeo_A_La_Alza_Saldo_En_El_Importe_Redondeado:
  # 20 % de $12,345.68 = $2,469.136 exacto; el importe publicado redondea al alza, $2,469.14. Un
  # saldo de $2,469.14 sí alcanza el veinte por ciento exacto del capital, y el saldo ya está en el
  # importe legal publicado, de modo que no queda dotación que hacer.
  definition result.profit_of_the_year equals $200,000.00
  definition result.share_capital equals $12,345.68
  definition result.legal_reserve_balance equals $2,469.14
  assertion result.legal_reserve_ceiling = $2,469.14
  assertion result.legal_reserve_endowment = $0.00
  assertion result.legal_reserve_reaches_ceiling = true
```
```catala
#[test]
declaration scope Test_Techo_Microscopico_Redondeo_A_La_Baja:
  output result scope Lsc_legal_reserve.LscLegalReserveEndowment

scope Test_Techo_Microscopico_Redondeo_A_La_Baja:
  # 20 % de $0.02 = $0.004 exacto; el importe publicado redondea a la baja, $0.00. Con el saldo en
  # $0.00 la reserva legal no alcanza el veinte por ciento exacto aunque el importe legal del techo
  # sea nulo —la comparación va en `decimal` y no contra el importe redondeado (ADR 003 §3.a)—, y el
  # importe alcanzable más pequeño que sí lo cumple es un céntimo (ADR 038 §1). Un capital por debajo
  # del mínimo del art. 4.1 es un dato fuera de dominio del llamador; el caso se conserva como
  # frontera de la regla de redondeo, no como escenario de una sociedad real.
  definition result.profit_of_the_year equals $200,000.00
  definition result.share_capital equals $0.02
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_ceiling = $0.00
  assertion result.legal_reserve_endowment = $0.01
  assertion result.legal_reserve_reaches_ceiling = true
```

## 2. Art. 274.2 — destino de la reserva legal a la compensación de pérdidas

```catala
#[test]
declaration scope Test_Saldo_En_El_Techo_Y_Sin_Otras_Reservas:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_Saldo_En_El_Techo_Y_Sin_Otras_Reservas:
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $20,000.00
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.available_reserves_required = $5,000.00
  assertion result.legal_reserve_usable_for_losses = $5,000.00
```
```catala
#[test]
declaration scope Test_Saldo_Un_Centimo_Bajo_El_Techo_Disponible:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_Saldo_Un_Centimo_Bajo_El_Techo_Disponible:
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $19,999.99
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.legal_reserve_usable_for_losses = $5,000.00
```
```catala
#[test]
declaration scope Test_Saldo_Un_Centimo_Sobre_El_Techo_Disponible:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_Saldo_Un_Centimo_Sobre_El_Techo_Disponible:
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $20,000.01
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = false
  assertion result.legal_reserve_usable_for_losses = $5,000.00
```
```catala
#[test]
declaration scope Test_Otras_Reservas_Exactas:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_Otras_Reservas_Exactas:
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $20,000.00
  definition result.available_reserves equals $5,000.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.available_reserves_required = $5,000.00
  assertion result.legal_reserve_usable_for_losses = $0.00
```
```catala
#[test]
declaration scope Test_Otras_Reservas_Un_Centimo_Cortas:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_Otras_Reservas_Un_Centimo_Cortas:
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $20,000.00
  definition result.available_reserves equals $4,999.99
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_usable_for_losses = $0.01
```
```catala
#[test]
declaration scope Test_Otras_Reservas_Suficientes_Por_Un_Centimo:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_Otras_Reservas_Suficientes_Por_Un_Centimo:
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $20,000.00
  definition result.available_reserves equals $5,000.01
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_usable_for_losses = $0.00
```
```catala
#[test]
declaration scope Test_Reserva_Legal_Menor_Que_Lo_Que_Falta:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_Reserva_Legal_Menor_Que_Lo_Que_Falta:
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $100.00
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.available_reserves_required = $5,000.00
  assertion result.legal_reserve_usable_for_losses = $100.00
```
```catala
#[test]
declaration scope Test_Perdidas_Cero:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_Perdidas_Cero:
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $20,000.00
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $0.00
  assertion result.available_reserves_required = $0.00
  assertion result.legal_reserve_usable_for_losses = $0.00
```
```catala
#[test]
declaration scope Test_Perdidas_Un_Centimo:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_Perdidas_Un_Centimo:
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $20,000.00
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $0.01
  assertion result.available_reserves_required = $0.01
  assertion result.legal_reserve_usable_for_losses = $0.01
```
```catala
#[test]
declaration scope Test_Perdidas_Negativas:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_Perdidas_Negativas:
  definition result.share_capital equals $100,000.00
  definition result.legal_reserve_balance equals $20,000.00
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals -$1,000.00
  assertion result.available_reserves_required = -$1,000.00
  assertion result.legal_reserve_usable_for_losses = $0.00
```
```catala
#[test]
declaration scope Test_Techo_Redondeo_A_La_Alza_Saldo_En_El_Importe_Redondeado_Disponible:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_Techo_Redondeo_A_La_Alza_Saldo_En_El_Importe_Redondeado_Disponible:
  # 20 % de $12,345.68 = $2,469.136 exacto; el importe publicado redondea al alza, $2,469.14. Un
  # saldo igual a ese importe ya ha superado el límite indicado, y la comparación va contra la
  # fracción del capital en `decimal` (ADR 003 §3.a y ADR 020 §5).
  definition result.share_capital equals $12,345.68
  definition result.legal_reserve_balance equals $2,469.14
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = false
  assertion result.available_reserves_required = $5,000.00
  assertion result.legal_reserve_usable_for_losses = $2,469.14
```
```catala
#[test]
declaration scope Test_Techo_Redondeo_A_La_Baja_Saldo_En_El_Importe_Redondeado_Disponible:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_Techo_Redondeo_A_La_Baja_Saldo_En_El_Importe_Redondeado_Disponible:
  # 20 % de $12,345.67 = $2,469.134 exacto; el importe publicado redondea a la baja, $2,469.13. Un
  # saldo igual a ese importe todavía no supera el límite indicado.
  definition result.share_capital equals $12,345.67
  definition result.legal_reserve_balance equals $2,469.13
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = true
  assertion result.legal_reserve_usable_for_losses = $2,469.13
```
```catala
#[test]
declaration scope Test_Techo_Microscopico_Redondeo_A_La_Alza_Disponible:
  output result scope Lsc_legal_reserve.LscLegalReserveAvailability

scope Test_Techo_Microscopico_Redondeo_A_La_Alza_Disponible:
  # 20 % de $0.03 = $0.006 exacto; el importe publicado redondea al alza, $0.01. Un saldo de $0.01
  # iguala ese importe pero ya supera el veinte por ciento exacto del capital, así que la reserva
  # legal queda fuera del límite indicado del art. 274.2 (ADR 003 §3.a).
  definition result.share_capital equals $0.03
  definition result.legal_reserve_balance equals $0.01
  definition result.available_reserves equals $0.00
  definition result.losses_to_be_offset equals $5,000.00
  assertion result.legal_reserve_within_ceiling = false
  assertion result.available_reserves_required = $5,000.00
  assertion result.legal_reserve_usable_for_losses = $0.01
```

## 3. Art. 326 — condición del reparto tras la reducción de capital

```catala
#[test]
declaration scope Test_Nuevo_Capital_Reserva_Un_Centimo_Corta:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_Nuevo_Capital_Reserva_Un_Centimo_Corta:
  definition result.new_share_capital equals $250,000.00
  definition result.legal_reserve_balance equals $24,999.99
  assertion result.legal_reserve_required_after_reduction = $25,000.00
  assertion result.legal_reserve_condition_met = false
```
```catala
#[test]
declaration scope Test_Nuevo_Capital_Reserva_Exacta:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_Nuevo_Capital_Reserva_Exacta:
  definition result.new_share_capital equals $250,000.00
  definition result.legal_reserve_balance equals $25,000.00
  assertion result.legal_reserve_required_after_reduction = $25,000.00
  assertion result.legal_reserve_condition_met = true
```
```catala
#[test]
declaration scope Test_Nuevo_Capital_Reserva_Un_Centimo_Sobra:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_Nuevo_Capital_Reserva_Un_Centimo_Sobra:
  definition result.new_share_capital equals $250,000.00
  definition result.legal_reserve_balance equals $25,000.01
  assertion result.legal_reserve_condition_met = true
```
```catala
#[test]
declaration scope Test_Diez_Por_Ciento_Del_Nuevo_Capital_Redondeo:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_Diez_Por_Ciento_Del_Nuevo_Capital_Redondeo:
  definition result.new_share_capital equals $2,500,000.05
  definition result.legal_reserve_balance equals $250,000.00
  assertion result.legal_reserve_required_after_reduction = $250,000.01
  assertion result.legal_reserve_condition_met = false
```
```catala
#[test]
declaration scope Test_Nuevo_Capital_Cero:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_Nuevo_Capital_Cero:
  definition result.new_share_capital equals $0.00
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_required_after_reduction = $0.00
  assertion result.legal_reserve_condition_met = true
```
```catala
#[test]
declaration scope Test_Nuevo_Capital_Un_Centimo:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_Nuevo_Capital_Un_Centimo:
  definition result.new_share_capital equals $0.01
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_required_after_reduction = $0.00
  assertion result.legal_reserve_condition_met = false
```
```catala
#[test]
declaration scope Test_Nuevo_Capital_Reserva_Insuficiente:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_Nuevo_Capital_Reserva_Insuficiente:
  definition result.new_share_capital equals $1,000,000.00
  definition result.legal_reserve_balance equals $50,000.00
  assertion result.legal_reserve_required_after_reduction = $100,000.00
  assertion result.legal_reserve_condition_met = false
```
```catala
#[test]
declaration scope Test_Diez_Por_Ciento_Redondeo_A_La_Baja_Saldo_En_El_Importe_Redondeado:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_Diez_Por_Ciento_Redondeo_A_La_Baja_Saldo_En_El_Importe_Redondeado:
  # 10 % de $12,345.64 = $1,234.564 exacto; el importe publicado redondea a la baja, $1,234.56. Un
  # saldo igual a ese importe no alcanza el diez por ciento del nuevo capital: la comparación va en
  # `decimal` y no contra el importe redondeado (ADR 003 §3.a y ADR 020 §5).
  definition result.new_share_capital equals $12,345.64
  definition result.legal_reserve_balance equals $1,234.56
  assertion result.legal_reserve_required_after_reduction = $1,234.56
  assertion result.legal_reserve_condition_met = false
```
```catala
#[test]
declaration scope Test_Diez_Por_Ciento_Redondeo_A_La_Alza_Saldo_En_El_Importe_Redondeado:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_Diez_Por_Ciento_Redondeo_A_La_Alza_Saldo_En_El_Importe_Redondeado:
  # 10 % de $12,345.65 = $1,234.565 exacto; el importe publicado redondea al alza, $1,234.57. Un
  # saldo igual a ese importe sí alcanza el diez por ciento exacto del nuevo capital.
  definition result.new_share_capital equals $12,345.65
  definition result.legal_reserve_balance equals $1,234.57
  assertion result.legal_reserve_required_after_reduction = $1,234.57
  assertion result.legal_reserve_condition_met = true
```
```catala
#[test]
declaration scope Test_Nuevo_Capital_Microscopico_Condicion_No_Alcanzada:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_Nuevo_Capital_Microscopico_Condicion_No_Alcanzada:
  # 10 % de $0.05 = $0.005 exacto; el importe publicado redondea al alza, $0.01. Un saldo de $0.00
  # no alcanza el diez por ciento exacto del nuevo capital, de modo que el reparto no queda
  # habilitado aunque el importe legal de la reserva exigida sea de un céntimo (ADR 003 §3.a).
  definition result.new_share_capital equals $0.05
  definition result.legal_reserve_balance equals $0.00
  assertion result.legal_reserve_required_after_reduction = $0.01
  assertion result.legal_reserve_condition_met = false
```
```catala
#[test]
declaration scope Test_Nuevo_Capital_Microscopico_Condicion_Alcanzada:
  output result scope Lsc_legal_reserve.LscLegalReserveAfterCapitalReduction

scope Test_Nuevo_Capital_Microscopico_Condicion_Alcanzada:
  # Con el mismo capital de $0.05, un saldo de $0.01 supera el diez por ciento exacto ($0.005) y la
  # condición del art. 326 se cumple.
  definition result.new_share_capital equals $0.05
  definition result.legal_reserve_balance equals $0.01
  assertion result.legal_reserve_required_after_reduction = $0.01
  assertion result.legal_reserve_condition_met = true
```
