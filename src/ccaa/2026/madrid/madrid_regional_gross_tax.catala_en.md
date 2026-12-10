> Module Madrid_regional_gross_tax
> Using Fiscal_math
> Using State_gross_tax

# W2-M-01 — Escala autonómica, cuota íntegra autonómica general y del ahorro y modulación del mínimo (art. 1 del Decreto Legislativo 1/2010 y arts. 73, 74 y 76 LIRPF)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-01`; artículos: CCAA_MADRID 1, LIRPF 74, LIRPF 76, LIRPF 75). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 10 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder pega la
`catala-metadata` congelada **completa y sin cambios** (huella `25ab5e00f27e7312fac4ce20b9133bf14bba812e235992e4b5e2b1dc2d686257`) al escribir
el bloque `catala` que alimenta esos sub-scopes. La interfaz pública (`input`/`output`) ya está
expuesta para que el Oracle pueda escribir sus tests en paralelo.

```catala-metadata
declaration scope MadridGeneralScale:
  # Art. 74.1.1.º LIRPF: escala autonómica del art. 1 de la norma fijada.
  input general_taxable_base content money
  # Art. 74.1.2.º LIRPF y art. 56.2: parte de la base liquidable general que
  # corresponde al mínimo personal y familiar autonómico.
  input minimum_in_general_base content money
  # Art. 75 LIRPF (anualidades por alimentos a favor de los hijos), espejo autonómico
  # del art. 64 estatal: mismo patrón que `GaliciaGeneralScale` (añadido por el
  # Integrador, Oleada 2A).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal art_75_applies content boolean
  internal food_annuities_allowance_increase content money
  internal art_75_minimum_subtraction_base content money
  # [sub-scope de la spec congelada; lo declara el Coder] base_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] minimum_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] food_annuities_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] remaining_general_base_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] art_75_minimum_scale scope Fiscal_math.ProgressiveScale
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output general_base_regional_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio de gravamen general autonómico, en fracción.
  output general_average_tax_rate content optional of decimal

declaration scope MadridSavingsScale:
  # Art. 76 LIRPF: la escala del ahorro no está cedida; su tabla es la del
  # art. 66.1 y la publica State_gross_tax.StateSavingsScale.
  input savings_taxable_base content money
  input minimum_in_savings_base content money
  # [sub-scope de la spec congelada; lo declara el Coder] savings_scale_source scope State_gross_tax.StateSavingsScale
  # [sub-scope de la spec congelada; lo declara el Coder] base_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] minimum_scale scope Fiscal_math.ProgressiveScale
  internal regional_savings_scale content list of Fiscal_math.ScaleBracket
  output savings_base_regional_gross_tax content money

declaration scope MadridGrossTax:
  # Art. 73 LIRPF: cuota íntegra autonómica = cuota de la base general
  # (art. 74) + cuota de la base del ahorro (art. 76).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 56.3 LIRPF: los cuatro mínimos autonómicos de los arts. 2 a 2 quater.
  input regional_taxpayer_personal_allowance content money
  input regional_descendants_allowance content money
  input regional_ascendants_allowance content money
  input regional_disability_allowance content money
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal minimum_not_in_general_base content money
  # [sub-scope de la spec congelada; lo declara el Coder] general_base_scale scope MadridGeneralScale
  # [sub-scope de la spec congelada; lo declara el Coder] savings_base_scale scope MadridSavingsScale
  output regional_personal_and_family_allowance content money
  output minimum_in_general_base content money
  output minimum_in_savings_base content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```
