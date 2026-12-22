> Module Batch_creservecapitalizationfloor

# F300-126

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:3373-3380`

###### Artículo 303. Aumento con cargo a reservas.

1\. Cuando el aumento del capital se haga con cargo a reservas, podrán utilizarse para tal fin las reservas disponibles, las reservas por prima de asunción de participaciones sociales o de emisión de acciones y la reserva legal en su totalidad, si la sociedad fuera de responsabilidad limitada, o en la parte que exceda del diez por ciento del capital ya aumentado, si la sociedad fuera anónima.

2\. A la operación deberá servir de base un balance aprobado por la junta general referido a una fecha comprendida dentro de los seis meses inmediatamente anteriores al acuerdo de aumento del capital, verificado por el auditor de cuentas de la sociedad, o por un auditor nombrado por el Registro Mercantil a solicitud de los administradores, si la sociedad no estuviera obligada a verificación contable.

#### Sección 3.ª La ejecución del acuerdo de aumento

```catala-metadata
declaration scope BatchCReserveCapitalizationFloor:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchCReserveCapitalizationFloor:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.10000000)) else $0
```
