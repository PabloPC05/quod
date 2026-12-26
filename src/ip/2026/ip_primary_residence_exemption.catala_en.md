> Module Ip_primary_residence_exemption

# W5-IP-05 — Exención de la vivienda habitual hasta 300.000 euros (art. 4.9)

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (IP_19_1991, ejercicio 2026).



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
  label primary_residence_exemption_art_4_9
  definition exempt_value equals
    if qualifies_as_primary_residence then Money.min of primary_residence_value, $300,000.00 else $0.00
  definition taxable_value equals primary_residence_value - exempt_value
```
