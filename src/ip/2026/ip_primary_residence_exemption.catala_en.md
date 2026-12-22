> Module Ip_primary_residence_exemption

Nueve. La vivienda habitual del contribuyente, según se define en el artículo 68.1.3.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, hasta un importe máximo de 300.000 euros.

```catala-metadata
# Art. 4.9 de la Ley 19/1991: exención de la vivienda habitual «hasta un importe máximo de 300.000
# euros». El concepto de vivienda habitual se remite al art. 68.1.3.º de la Ley 35/2006 y entra
# como hecho del llamador; el límite es un tope por sujeto pasivo.
declaration scope IpPrimaryResidenceExemption:
  # Art. 4.9 LIP: valor de la vivienda habitual, determinado conforme al art. 10.
  input primary_residence_value content money
  # Art. 4.9 LIP: la vivienda habitual «según se define en el artículo 68.1.3.º de la Ley 35/2006,
  # de 28 de noviembre». La calificación es un hecho del llamador.
  input qualifies_as_primary_residence content boolean
  output exempt_value content money
  output taxable_value content money

```

```catala
scope IpPrimaryResidenceExemption:
  definition exempt_value equals
    if qualifies_as_primary_residence
    then Money.min of ($300,000.00, Money.max of ($0, primary_residence_value))
    else $0
  definition taxable_value equals primary_residence_value - exempt_value
```
