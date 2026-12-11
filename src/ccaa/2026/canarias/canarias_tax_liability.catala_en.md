> Module Canarias_tax_liability
> Using Fiscal_types
> Using Canarias_scale
> Using Canarias_deduction_limits
> Using Canarias_home_works_deductions

# W2-CA-18 — Cierre de la comunidad: cuota líquida autonómica y modulación del mínimo personal y familiar

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-18`; artículos: LIRPF 56.3, LIRPF 73, LIRPF 77). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 3 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`31317c5bf536c64c3dbcb4b3fb4827379c38a70a575b26d05d8ad17e40e1d7d5`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope CanariasTaxLiability:
  # Art. 56.3 LIRPF y art. 18 quater: mínimo personal y familiar autonómico y mínimo estatal
  # antes de la modulación; su diferencia es el ajuste del art. 56.3.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en
  # los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el art.
  # 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 14 quater: deducciones de los arts. 6, 14, 14 bis y 14 ter, en ese orden, con sus
  # propios límites ya aplicados por sus módulos.
  input housing_deductions content list of money
  # Art. 77.1.b) LIRPF: el resto de deducciones autonómicas del capítulo I del título II que
  # el contribuyente aplica, cada una con sus límites y con las incompatibilidades resueltas
  # por quien llama.
  input other_regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal applied_housing_deductions_total content money
  internal regional_deductions content list of money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  # [sub-scope de la spec congelada; lo declara el Coder] gross_tax_scope scope Canarias_scale.CanariasGrossTax
  # [sub-scope de la spec congelada; lo declara el Coder] housing_cap_scope scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
  # [sub-scope de la spec congelada; lo declara el Coder] total_limit_scope scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
  output regional_net_tax_liability content money
```
