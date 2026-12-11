> Module Asturias_scale
> Using Fiscal_types
> Using Fiscal_math

# W2-AS-01 — Escala autonómica: cuota íntegra de la base general y del ahorro (arts. 2, LIRPF 74 y 76)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-01`; artículos: Asturias 2, LIRPF 74, LIRPF 76). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 10 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`b2e4351041a8d74a211ef20dd6050ae1d3c574108fddc83d42851dd696701598`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope AsturiasMinimumAllocation:
  # Art. 56.2 LIRPF, aplicado al mínimo personal y familiar autonómico modulado por el
  # art. 56.3: el mínimo forma parte primero de la base liquidable general y, por el resto,
  # de la del ahorro (el párrafo tercero es el caso de base general cero).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Arts. 2 bis a 2 quinquies del Decreto Legislativo 2/2014: mínimo personal y familiar
  # autonómico, que es la suma de los cuatro mínimos que publican W2-AS-02, W2-AS-03 y
  # W2-AS-04 con las cuantías de la Ley 3/2025 (efectos 1-1-2026).
  input regional_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output regional_minimum_in_general_base content money
  output regional_minimum_in_savings_base content money

declaration scope AsturiasGeneralScale:
  # Art. 2 del Decreto Legislativo 2/2014: escala autonómica de la base liquidable general,
  # en la redacción del art. único.1 de la Ley 3/2025, de 19 de noviembre (efectos
  # 1-1-2026). Art. 74.1.1.º LIRPF: se aplican los tipos aprobados por la Comunidad.
  input general_taxable_base content money
  # Arts. 2 bis a 2 quinquies: mínimo personal y familiar autonómico total.
  input regional_personal_and_family_allowance content money
  # Art. 74.1.2.º LIRPF: parte de la base liquidable general correspondiente al mínimo.
  input regional_minimum_in_general_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k) y derecho de
  # los hijos al mínimo por descendientes del art. 58.
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal art_75_applies content boolean
  # Art. 75 LIRPF: «incrementado en 1.980 euros anuales».
  internal food_annuities_allowance_increase content money
  internal art_75_minimum_subtraction_base content money
  # [sub-scope de la spec congelada; lo declara el Coder] base_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] minimum_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] food_annuities_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] remaining_general_base_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] art_75_minimum_scale scope Fiscal_math.ProgressiveScale
  # La cuota es la resta de dos importes de escala: dos importes legales ya redondeados al
  # céntimo por `Fiscal_math.ProgressiveScale`, sin cadena en `decimal` (ADR 003 §3.c.2).
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output regional_general_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio de gravamen general autonómico, «se expresará con dos
  # decimales»; se devuelve como fracción en [0, 1] (ADR 003 §3.e.2) y `Absent` si la base
  # liquidable general es cero (ADR 003 §3.e.4).
  output regional_general_average_tax_rate content optional of decimal

declaration scope AsturiasSavingsScale:
  # Art. 76 LIRPF: la escala del ahorro no es competencia autonómica —el art. 2 del
  # Decreto Legislativo 2/2014 solo fija la escala de la base general—; se aplica la del
  # texto estatal fijado, modulada por el mínimo del art. 56.3.
  input savings_taxable_base content money
  # Art. 56.2 y 76.2.º LIRPF: parte de la base liquidable del ahorro correspondiente al
  # mínimo autonómico.
  input regional_minimum_in_savings_base content money
  internal regional_savings_scale_tax content money
  internal regional_savings_minimum_tax content money
  # [sub-scope de la spec congelada; lo declara el Coder] base_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] minimum_scale scope Fiscal_math.ProgressiveScale
  output regional_savings_scale content list of Fiscal_math.ScaleBracket
  output regional_savings_gross_tax content money

declaration scope AsturiasGrossTax:
  # Art. 73 LIRPF: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías
  # resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y
  # 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente».
  input general_taxable_base content money
  input savings_taxable_base content money
  # Arts. 2 bis a 2 quinquies del Decreto Legislativo 2/2014: los cuatro mínimos
  # autonómicos, la misma suma que el art. 56.3 LIRPF hace con los estatales.
  input regional_taxpayer_minimum content money
  input regional_ascendants_minimum content money
  input regional_descendants_minimum content money
  input regional_disability_minimum content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # [sub-scope de la spec congelada; lo declara el Coder] minimum_allocation_scope scope AsturiasMinimumAllocation
  # [sub-scope de la spec congelada; lo declara el Coder] general_scale_scope scope AsturiasGeneralScale
  # [sub-scope de la spec congelada; lo declara el Coder] savings_scale_scope scope AsturiasSavingsScale
  # Parte de cada base que corresponde al mínimo autonómico (art. 56.2), tal como la
  # reparte `AsturiasMinimumAllocation`, para alimentar las dos escalas.
  internal regional_minimum_in_general_base content money
  internal regional_minimum_in_savings_base content money
  output regional_personal_and_family_allowance content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```
