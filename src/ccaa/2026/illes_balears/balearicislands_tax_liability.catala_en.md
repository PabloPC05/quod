> Module BalearicIslands_tax_liability
> Using Fiscal_types
> Using BalearicIslands_scale

# W2-IB-15 — Cuota íntegra y cuota líquida autonómica del IRPF: cierre de la comunidad

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-15`; artículos: LIRPF 73, LIRPF 77). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`077b5a7853d6503977980ac418565d3030f0e2b7a57e4ecc8e22c04d7fb1c961`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope BalearicIslandsTaxLiability:
  # Art. 56.3 LIRPF y art. 2 del Decreto Legislativo 1/2014: el mínimo autonómico y el mínimo
  # estatal antes de la modulación; su diferencia es el ajuste del art. 56.3.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % lo resta el art. 67.1.b) a
  # la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del capítulo I del título I del Decreto
  # Legislativo 1/2014 que el contribuyente aplica, cada una con sus límites y con las
  # incompatibilidades resueltas por quien llama. El orden lo fija el texto: las deducciones por
  # nacimiento (art. 6 ter.7) y por adopción (art. 6 quater.6) se aplican en primer lugar.
  input regional_deductions content list of money
  # Art. 6 ter.1 y 6 quater.1: «La aplicación de estas deducciones no puede dar como resultado
  # una cuota líquida negativa». Art. 77.2 LIRPF: la cuota líquida autonómica no puede ser
  # negativa.
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  # [sub-scope de la spec congelada; lo declara el Coder] gross_tax_scope scope BalearicIslands_scale.BalearicIslandsGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```
