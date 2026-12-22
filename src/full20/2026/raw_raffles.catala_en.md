> Module Raw_raffles

# R20-15

###### Artículo 62. Exenciones.

Quedan exentos del pago de la tasa los supuestos previstos en la normativa estatal y la celebración de rifas y tómbolas por entidades sin fines lucrativos cuando el valor de los premios ofrecidos no exceda de 3.000 euros.

```catala-metadata
declaration scope RawRaffles:
  input game_kind content integer
  input nonprofit content boolean
  input prize_value content money
  output regional_exemption content boolean
  output needs_review content boolean

```

```catala
scope RawRaffles:
  definition regional_exemption equals (game_kind = 1 or game_kind = 2) and nonprofit and prize_value <= $3,000.00
  definition needs_review equals not regional_exemption
```
