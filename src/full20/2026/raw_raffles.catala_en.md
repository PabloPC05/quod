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
  input game_kind content integer
  input nonprofit content boolean
  input prize_value content money

  output regional_exemption content boolean
  output needs_review content boolean

  definition regional_exemption equals
    nonprofit
    and (game_kind = 1 or game_kind = 2)
    and prize_value <= 3000 €

  definition needs_review equals true

# No se dispone de la normativa estatal necesaria para determinar las exenciones estatales.
```
