> Module Asturias_tax_liability
> Using Fiscal_types
> Using Asturias_scale

# W2-AS-20 — Cierre de la comunidad: cuota líquida autonómica y ajuste del mínimo (LIRPF 56.3, 73 y 77)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-20`; artículos: LIRPF 56.3, LIRPF 73, LIRPF 77). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`6cec928d31003dcf4a94f49abe737e16e64cf9d94ec8e6ef9a2e961d434a212c`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope AsturiasTaxLiability:
  # Art. 56.3 LIRPF y arts. 2 bis a 2 quinquies del Decreto Legislativo 2/2014: el mínimo
  # autonómico y el mínimo estatal antes de la modulación; su diferencia es el ajuste del
  # art. 56.3 que consume `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11).
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en
  # los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el
  # art. 67.1.b) a la cuota íntegra estatal (`State_deductions`, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: las deducciones autonómicas del capítulo I del título I del Decreto
  # Legislativo 2/2014 que el contribuyente aplica, cada una ya con sus límites y resueltas
  # por quien llama las incompatibilidades de los arts. 14 bis.7, 14 duodecies.5, 14
  # septies.4 y 14 octies.5.
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content decimal
  internal regional_deductions_total content decimal
  internal regional_net_tax_liability_before_floor content decimal
  # [sub-scope de la spec congelada; lo declara el Coder] gross_tax_scope scope Asturias_scale.AsturiasGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```
