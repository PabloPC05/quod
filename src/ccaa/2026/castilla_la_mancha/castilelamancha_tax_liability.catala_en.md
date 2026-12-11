> Module CastileLaMancha_tax_liability
> Using Fiscal_types
> Using CastileLaMancha_scale

# W2-CM-14 — Cierre de la comunidad: ajuste del mínimo del art. 56.3 y cuota líquida autonómica del art. 77 (LIRPF)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-14`; artículos: LIRPF 73, LIRPF 77). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`adf0bfede80c0758f1069cde5159af86e86a0a289af3e9b8871c0548c401d85e`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope CastileLaManchaTaxLiability:
  # Arts. 56.3 y 57 a 60 LIRPF: mínimo personal y familiar a efectos autonómicos y mínimo estatal.
  # La Ley 8/2013 no aprueba importes propios, así que el llamador entrega el mismo importe en
  # las dos entradas y el ajuste del art. 56.3 resulta $0.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el art. 67.1.b)
  # a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas de los arts. 1 a 12 nonies que el contribuyente
  # aplica, cada una ya con sus límites y con la elección entre las incompatibles del art. 13.3
  # resuelta por quien llama (ADR 004 §2).
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  # [sub-scope de la spec congelada; lo declara el Coder] gross_tax_scope scope CastileLaMancha_scale.CastileLaManchaGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```
