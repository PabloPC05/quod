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
  assertion result.legal_reserve_condition_met = true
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
