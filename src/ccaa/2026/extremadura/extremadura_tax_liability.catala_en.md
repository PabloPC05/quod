> Module Extremadura_tax_liability

# W2-EX-16 — Cierre de la comunidad: cuota líquida autonómica (art. 77 LIRPF y art. 12.2)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-16`; artículos: LIRPF 73, LIRPF 77, Extremadura 12). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `bf971514540dee9bdfba4cc3b1b8d4de61c7014a23934af9958d067d23fdf2b7`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraTaxLiability:
  # Art. 73 LIRPF: cuota íntegra autonómica de la base liquidable general y de la del ahorro, que
  # publica Extremadura_scale (W2-EX-01) con la escala del art. 1 y la del art. 76 LIRPF.
  input regional_general_gross_tax content money
  input regional_savings_gross_tax content money
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el art. 67.1.b)
  # a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del capítulo I del título I del texto refundido
  # que el contribuyente aplica, cada una ya con sus límites y con las incompatibilidades
  # resueltas por quien llama.
  input regional_deductions content list of money
  internal regional_gross_tax content money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  # Art. 77.2 LIRPF y art. 12.2 del texto refundido: la parte autonómica de la cuota líquida no
  # puede ser negativa.
  output regional_net_tax_liability content money
```
