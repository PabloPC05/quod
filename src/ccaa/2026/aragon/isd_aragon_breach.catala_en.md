> Module Isd_aragon_breach

# W8-AR-03 · ISD 2026 · Aragón · Pérdida sobrevenida

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1541-1543`

###### Artículo 133-3. Incumplimiento de los requisitos de la reducción a cargo de los adquirentes de los bienes o derechos.

En caso de no cumplirse los requisitos de permanencia de la adquisición o de mantenimiento de la ubicación de la actividad, su dirección y control, o del derecho a la exención en el Impuesto sobre el Patrimonio a que se refieren los artículos 131-3, 131-4, 132-1 y 132-3, o de los requisitos de mantenimiento y permanencia que se establecen en el artículo 20 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, así como de los requisitos de mantenimiento y de las condiciones establecidas en los artículos 131-6, 131-8, 131-10 y 132-8, deberá pagarse la parte de cuota dejada de ingresar a consecuencia de la reducción practicada y los correspondientes intereses de demora. A estos efectos, deberá presentarse la autoliquidación en el plazo de un mes desde el día siguiente al de la fecha en que tenga lugar el incumplimiento.


```catala-metadata
declaration scope AragonIsdBreach:
  input breach_date content date
  input unpaid_tax content money
  input late_interest content money
  input covered_breach content boolean
  output amended_return_due content boolean
  output amendment_deadline content date
  output amount_due content money
```

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

scope AragonIsdBreach:
  # Los plazos especiales de creación y empleo no forman parte del art. 133-3.
  definition amended_return_due equals covered_breach
  definition amendment_deadline equals Date.add_round_down of (breach_date + 1 day), 1 month
  definition amount_due equals
    if amended_return_due then money of ((positive of unpaid_tax) + (positive of late_interest))
    else $0
```
