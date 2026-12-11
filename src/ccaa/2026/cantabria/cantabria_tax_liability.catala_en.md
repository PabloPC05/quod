> Module Cantabria_tax_liability
> Using Fiscal_types
> Using Cantabria_scale

# W2-CB-18 — Cierre de la comunidad: cuota íntegra autonómica del art. 73 y cuota líquida autonómica del art. 77 LIRPF

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-18`; artículos: LIRPF 73, LIRPF 77). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`cbeac71987621e86f3bd16f32c9ad4aa320b9f722e622a87f21b47c416d9363c`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope CantabriaTaxLiability:
  # Art. 56.3 LIRPF: el mínimo personal y familiar se incrementa o disminuye «en los importes que
  # [...] hayan sido aprobados por la Comunidad Autónoma». Cantabria no ha aprobado importes
  # propios, así que el mínimo autonómico coincide con el estatal y el ajuste del art. 56.3 es
  # cero; la salida existe para cerrar la interfaz de `Minimo_personal` (W1-11).
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el art. 67.1.b) a
  # la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones del art. 2 del Decreto Legislativo 62/2008 que el contribuyente
  # aplica, cada una ya con sus límites y con la incompatibilidad resuelta por quien llama.
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  # [sub-scope de la spec congelada; lo declara el Coder] gross_tax_scope scope Cantabria_scale.CantabriaGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```
