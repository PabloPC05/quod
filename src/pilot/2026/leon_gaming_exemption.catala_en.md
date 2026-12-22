> Module Leon_gaming_exemption

# LeonGamingExemption

## CCAA_CASTILLA_Y_LEON (BOCL-h-2013-90254)

###### Artículo 36. Exenciones.

Quedan exentos del pago de la tasa los supuestos previstos en la normativa estatal y la celebración de rifas y tómbolas por entidades sin fines lucrativos cuando el valor de los premios ofrecidos no exceda de 3.000 euros.

## Alcance técnico

state_exemption acredita el supuesto estatal independiente. raffle y tombola identifican los juegos. nonprofit califica a la entidad organizadora y prizes es el valor total no negativo de los premios ofrecidos. Determinar la exención. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno.

```catala-metadata
declaration scope LeonGamingExemption:
  input state_exemption content boolean
  input raffle content boolean
  input tombola content boolean
  input nonprofit content boolean
  input prizes content money
  output exempt content boolean
```

```catala
scope LeonGamingExemption:
  definition exempt equals state_exemption or ((raffle or tombola) and nonprofit and (prizes <= $3000.00))
```
