> Module Ip_liquidable_base

# W5-IP-16 — Base liquidable: mínimo exento estatal de 700.000 euros y mínimo aprobado por la Comunidad Autónoma

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/ip_itsgf.json`, ticket `W5-IP-16`; artículos: IP 28). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `283b408de68d8b45f20657ed928169d619a025f063954e8ca1fa33d4efa8e96d`) al implementar el bloque `catala`.

```catala-metadata
# Art. 28 de la Ley 19/1991: base liquidable del Impuesto sobre el Patrimonio. El mínimo exento es el
# que apruebe la Comunidad Autónoma y, si no lo aprueba, 700.000 euros; el mínimo del apartado dos
# se aplica también a los no residentes y a los sujetos por obligación real.
declaration scope IpExemptMinimum:
  # Art. 28.uno LIP: «la base imponible se reducirá, en concepto de mínimo exento, en el importe que
  # haya sido aprobado por la Comunidad Autónoma».
  input regional_minimum_approved content boolean
  input regional_minimum_amount content money
  # Art. 28.tres LIP: el mínimo del apartado dos se aplica a los no residentes por obligación
  # personal y a los sujetos por obligación real.
  input taxes_under_real_obligation content boolean
  output exempt_minimum content money
  output statutory_minimum_applied content boolean

declaration scope IpLiquidableBase:
  # Art. 28.dos LIP: si la Comunidad Autónoma no ha regulado el mínimo, «la base imponible se
  # reducirá en 700.000 euros».
  input taxable_base content money
  input exempt_minimum content money
  output liquidable_base content money
```
