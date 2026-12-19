> Module Ip_filing_obligation

# W5-IP-20 — Autoliquidación y obligación de declarar: cuota a ingresar o patrimonio superior a 2.000.000 de euros

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/ip_itsgf.json`, ticket `W5-IP-20`; artículos: IP 36, IP 37). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `f959047caf39bac49f3b4292f4d086bef3386c3e1a472e3edb8648bcbb23359e`) al implementar el bloque `catala`.

```catala-metadata
# Arts. 36 y 37 de la Ley 19/1991: autoliquidación y personas obligadas a presentar declaración. Hay
# obligación si la cuota tributaria resulta a ingresar o si el valor de los bienes y derechos supera
# 2.000.000 de euros.
declaration scope IpFilingObligation:
  # Art. 37 LIP: la cuota tributaria, «determinada de acuerdo con las normas reguladoras del Impuesto
  # y una vez aplicadas las deducciones o bonificaciones que procedieren».
  input net_gross_tax content money
  input deductions_and_bonuses_amount content money
  # Art. 37 LIP: «o cuando, no dándose esta circunstancia, el valor de sus bienes o derechos [...]
  # resulte superior a 2.000.000 euros».
  input assets_and_rights_value content money
  output filing_obligation content boolean
  output tax_due content money
```
