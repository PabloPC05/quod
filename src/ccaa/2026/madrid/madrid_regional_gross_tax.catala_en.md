> Module Madrid_regional_gross_tax
> Using Fiscal_math
> Using State_gross_tax

# W2-M-01 — Escala autonómica, cuota íntegra autonómica general y del ahorro y modulación del mínimo (art. 1 del Decreto Legislativo 1/2010 y arts. 73, 74 y 76 LIRPF)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-01`; artículos: CCAA_MADRID 1, LIRPF 74, LIRPF 76). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `d07a258fee99194d4e24fff621121e27a30961a4033f36ef8012261bc4b1c302`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope MadridGeneralScale:
  # Art. 74.1.1.º LIRPF: escala autonómica del art. 1 de la norma fijada.
  input general_taxable_base content money
  # Art. 74.1.2.º LIRPF y art. 56.2: parte de la base liquidable general que
  # corresponde al mínimo personal y familiar autonómico.
  input minimum_in_general_base content money
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output general_base_regional_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio de gravamen general autonómico, en fracción.
  output general_average_tax_rate content optional of decimal

declaration scope MadridSavingsScale:
  # Art. 76 LIRPF: la escala del ahorro no está cedida; su tabla es la del
  # art. 66.1 y la publica State_gross_tax.StateSavingsScale.
  input savings_taxable_base content money
  input minimum_in_savings_base content money
  savings_scale_source scope State_gross_tax.StateSavingsScale
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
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
  internal minimum_not_in_general_base content money
  general_base_scale scope MadridGeneralScale
  savings_base_scale scope MadridSavingsScale
  output regional_personal_and_family_allowance content money
  output minimum_in_general_base content money
  output minimum_in_savings_base content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```
