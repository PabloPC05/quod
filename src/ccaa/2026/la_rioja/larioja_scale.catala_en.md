> Module LaRioja_scale
> Using Fiscal_types
> Using Fiscal_math

# W2-LR-01 — Escala autonómica del IRPF: base liquidable general, base del ahorro y cuota íntegra (art. 31)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-01`; artículos: La Rioja 31, LIRPF 74, LIRPF 76). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `bda2d98d2c4d0f72b7ebcfcaea05390f0d327699def76f3ac7b7c314a11826fe`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LaRiojaMinimumAllocation:
  # Art. 31 de la Ley 10/2017 y art. 74.1.2.º LIRPF: la escala autonómica se aplica a la base
  # liquidable general y la cuota resultante se minora en el importe derivado de aplicar la
  # misma escala a la parte de la base liquidable general correspondiente al mínimo personal y
  # familiar (art. 56.2 LIRPF, cuyo párrafo tercero es el caso de base general cero).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 31 bis y arts. 56.3, 57 a 60 LIRPF: mínimo personal y familiar autonómico del ejercicio.
  input regional_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output regional_minimum_in_general_base content money
  output regional_minimum_in_savings_base content money

declaration scope LaRiojaGeneralScale:
  # Art. 31: tabla de ocho filas, del 8 % al 27 % (redacción del art. 1.1 de la Ley 13/2023).
  input general_taxable_base content money
  input regional_personal_and_family_allowance content money
  # Art. 74.1.2.º LIRPF: parte de la base liquidable general correspondiente al mínimo.
  input regional_minimum_in_general_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k LIRPF) y derecho de
  # los hijos a la aplicación del mínimo por descendientes del art. 58.
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal art_75_applies content boolean
  internal scale_base content money
  internal full_scale_gross_tax content money
  internal minimum_scale_gross_tax content money
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output regional_general_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio de gravamen general autonómico, expresado con dos decimales.
  output regional_general_average_tax_rate content optional of decimal

declaration scope LaRiojaSavingsScale:
  # Art. 76.1.º LIRPF: la Ley 10/2017 no ha aprobado escala propia para la base liquidable del
  # ahorro, así que se aplica la estatal del número 1.º con la minoración del número 2.º.
  input savings_taxable_base content money
  input regional_minimum_in_savings_base content money
  internal art_76_scale content list of Fiscal_math.ScaleBracket
  internal full_scale_gross_tax content money
  internal minimum_scale_gross_tax content money
  output regional_savings_scale content list of Fiscal_math.ScaleBracket
  output regional_savings_gross_tax content money

declaration scope LaRiojaGrossTax:
  # Art. 73 LIRPF: la cuota íntegra autonómica es la suma de las cuotas de la base liquidable
  # general y de la del ahorro.
  input general_base_regional_gross_tax content money
  input savings_base_regional_gross_tax content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```
