> Module LaRioja_tax_liability
> Using Fiscal_types

# W2-LR-16 — Cuota líquida autonómica: mínimo autonómico, deducciones del art. 77 y suelo del art. 32.16 (LIRPF 56.3, 73 y 77)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-16`; artículos: LIRPF 56.3, LIRPF 73, LIRPF 77). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `6d8238003f4dd4aa948d72770b305b4dba6d743fc8e9c37c0fb352e338c4b97a`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LaRiojaTaxLiability:
  # Arts. 73 y 74.1 LIRPF: cuota íntegra autonómica de cada tipo de renta, que calcula
  # LaRioja_scale (W2-LR-01).
  input general_base_regional_gross_tax content money
  input savings_base_regional_gross_tax content money
  # Art. 56.3 LIRPF: mínimo personal y familiar autonómico y estatal, para el ajuste del art. 56.3.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68».
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del art. 32 de la Ley 10/2017 que el contribuyente
  # aplica, cada una ya con sus límites y con las incompatibilidades resueltas por quien llama.
  input regional_deductions content list of money
  # Art. 32.16: la cuota líquida autonómica no puede resultar negativa por las deducciones de los
  # apartados 14 y 15, que llegan ya acotadas por LaRiojaPatronageDeductionsLimit (W2-LR-11).
  input patronage_and_heritage_deductions_total content money
  internal half_of_article_68_2_to_68_5_deductions content decimal
  internal regional_deductions_total content decimal
  internal regional_net_tax_liability_before_floor content decimal
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
  output regional_net_tax_liability content money
```
