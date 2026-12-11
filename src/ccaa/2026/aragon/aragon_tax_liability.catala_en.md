> Module Aragon_tax_liability
> Using Fiscal_types
> Using Aragon_scale

# W2-AR-14 — Cierre de la comunidad: cuota líquida autonómica y ajuste del mínimo personal y familiar

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-14`; artículos: LIRPF 56.3, LIRPF 73, LIRPF 77). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `c5a6f4f0d30f88d28f169f0e45a011aa342d00dfc72a4af4f36c95423006bd9e`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AragonTaxLiability:
  # Art. 73 LIRPF: cuotas íntegras autonómicas de las bases general y del ahorro, calculadas en
  # W2-AR-01 sobre la escala del art. 110-1.
  input general_base_regional_gross_tax content money
  input savings_base_regional_gross_tax content money
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 por ciento ya lo resta el
  # art. 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del capítulo I del título I del Decreto
  # Legislativo 1/2005 que el contribuyente aplica, cada una con sus límites y con las
  # incompatibilidades ya resueltas por quien llama.
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  # Art. 56.3 LIRPF: Aragón no aprueba importes propios de mínimo personal y familiar, así que el
  # ajuste autonómico es $0 y el mínimo aplicable a las dos capas es el estatal.
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```
