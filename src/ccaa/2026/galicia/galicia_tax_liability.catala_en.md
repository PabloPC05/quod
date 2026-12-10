> Module Galicia_tax_liability
> Using Galicia_scale

# W2-GA-15 — Cierre de la comunidad: ajuste del mínimo del art. 56.3 y cuota líquida autonómica del art. 77

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-15`; artículos: LIRPF 56.3, LIRPF 73, LIRPF 77, Galicia 4 bis, LIRPF 56.2). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder pega la
`catala-metadata` congelada **completa y sin cambios** (huella `0515174b57ffea27de7fca40e675d880d8067de2416a72b0fabbcdf5c0580730`) al escribir
el bloque `catala` que alimenta esos sub-scopes. La interfaz pública (`input`/`output`) ya está
expuesta para que el Oracle pueda escribir sus tests en paralelo.

```catala-metadata
declaration scope GaliciaTaxLiability:
  # Art. 56.3 LIRPF y art. 4 bis del Decreto Legislativo 1/2011: el mínimo autonómico y
  # el mínimo estatal antes de la modulación. Su diferencia es el ajuste del art. 56.3.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas
  # en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta
  # el art. 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del art. 5 del Decreto Legislativo
  # 1/2011 que el contribuyente aplica, cada una ya con sus límites y resueltas por quien
  # llama las incompatibilidades del propio art. 5.
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  # [sub-scope de la spec congelada; lo declara el Coder] gross_tax_scope scope Galicia_scale.GaliciaGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```
