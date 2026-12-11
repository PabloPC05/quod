> Module LaRioja_deduction_limits
> Using Fiscal_types

# W2-LR-03 — Límite de base liquidable común a las deducciones por hijos, jóvenes y vivienda (art. 32.3, 32.6 y 32.12)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-03`; artículos: La Rioja 32.3, La Rioja 32.6, La Rioja 32.12). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `376a452400d7e0b98e3197eb28902d0d0713f3fd78c49d2d080cbc8f1c9fd750`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LaRiojaDeductionsIncomeLimits:
  # Art. 32.3, 32.6, 32.9, 32.10, 32.11.4 y 32.12.5 de la Ley 10/2017: «Solo podrán aplicarse
  # esta deducción los contribuyentes cuya base liquidable general sometida a tributación,
  # definida en el artículo 50 de la Ley 35/2006 ..., no exceda de 18.030 euros en tributación
  # individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del
  # ahorro sometida a tributación, definida en el artículo 50 antes mencionado, no supere los
  # 1.800 euros».
  input general_taxable_base content money
  input savings_taxable_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal general_base_limit content money
  output income_limit_met content boolean
```
