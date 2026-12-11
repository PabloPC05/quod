> Module Murcia_tax_liability
> Using Fiscal_types
> Using Murcia_scale

# W2-MU-18 — Cuota líquida autonómica: cuota íntegra, deducciones de los arts. 68.2 a 68.5 y deducciones autonómicas

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-18`; artículos: LIRPF 73, LIRPF 77). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`f1ab541bdd5a16762f8a3033dbb8e53731c051bc2dcc542ee6f83136b40b0388`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope MurciaTaxLiability:
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 56.3 LIRPF: el mínimo autonómico de la Región de Murcia es el estatal, porque la
  # Comunidad no ha aprobado incrementos ni disminuciones.
  input state_personal_and_family_allowance content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en
  # los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % lo resta el
  # art. 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del capítulo I del título I del Decreto
  # Legislativo 1/2010 y de su disposición transitoria única que el contribuyente aplica,
  # cada una ya con sus límites y con las incompatibilidades resueltas por quien llama.
  input regional_deductions content list of money
  internal article_68_half_of_deductions content decimal
  internal regional_deductions_total content decimal
  internal total_deductions content decimal
  internal regional_net_tax_liability_before_floor content money
  # [sub-scope de la spec congelada; lo declara el Coder] gross_tax_scope scope Murcia_scale.MurciaGrossTax
  output regional_personal_and_family_allowance content money
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
  # Art. 77.2 LIRPF: «El resultado de las operaciones a que se refiere el apartado anterior
  # no podrá ser negativo».
  output regional_net_tax_liability content money
```
