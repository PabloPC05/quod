> Module Valencia_scale
> Using Fiscal_types
> Using Fiscal_math

# W2-CV-01 — Escala autonómica del IRPF: cuota íntegra de la base general y del ahorro

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-01`; artículos: Valencia 2, LIRPF 74, LIRPF 76). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `38ab05e17613bf16f9a2cd59f55e7bbea60138c8c12605b81da2c27e8aeb9ffc`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaMinimumAllocation:
  # Art. 2.2, segundo inciso: «la cuantía resultante se minorará en el importe derivado de
  # aplicar la misma escala a la parte de la base liquidable general correspondiente al mínimo
  # personal y familiar». Art. 56.2 LIRPF: el mínimo forma parte primero de la base liquidable
  # general y, por el resto, de la del ahorro (el párrafo tercero es el caso de base general cero).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 2 bis: mínimo personal y familiar autonómico del ejercicio.
  input regional_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output regional_minimum_in_general_base content money
  output regional_minimum_in_savings_base content money

declaration scope ValenciaGeneralScale:
  # Art. 2.1: escala del CUERPO del artículo (del 8,8 % al 29,35 %, redacción del art. 18 de la
  # Ley 5/2026). Art. 74.1.1.º LIRPF: se aplican los tipos aprobados por la Comunidad.
  input general_taxable_base content money
  # Art. 2 bis: mínimo personal y familiar total.
  input regional_personal_and_family_allowance content money
  # Art. 74.1.2.º LIRPF: parte de la base liquidable general correspondiente al mínimo.
  input regional_minimum_in_general_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k) y derecho de los
  # hijos a la aplicación del mínimo por descendientes del art. 58.
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal art_75_applies content boolean
  internal scale_base content money
  internal full_scale_gross_tax content money
  internal minimum_scale_gross_tax content money
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output regional_general_gross_tax content money
  output regional_general_average_tax_rate content optional of decimal

declaration scope ValenciaSavingsScale:
  # Art. 76.1.º LIRPF: la Comunidad Valenciana no ha aprobado escala propia para la base
  # liquidable del ahorro, así que la cuota íntegra autonómica del ahorro se obtiene con la
  # escala estatal del art. 76.1.º (0 a 6.000, 9,5 %; hasta 50.000, 10,5 %; hasta 200.000,
  # 11,5 %; hasta 300.000, 13,5 %; en adelante, 15 %), con la minoración del número 2.º.
  input savings_taxable_base content money
  input regional_minimum_in_savings_base content money
  internal art_76_scale content list of Fiscal_math.ScaleBracket
  internal full_scale_gross_tax content money
  internal minimum_scale_gross_tax content money
  output regional_savings_scale content list of Fiscal_math.ScaleBracket
  output regional_savings_gross_tax content money

declaration scope ValenciaGrossTax:
  # Art. 73 LIRPF: la cuota íntegra autonómica es la suma de las cuotas de la base liquidable
  # general y de la del ahorro.
  input general_base_regional_gross_tax content money
  input savings_base_regional_gross_tax content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```
