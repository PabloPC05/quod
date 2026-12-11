> Module Murcia_scale
> Using Fiscal_types
> Using Fiscal_math
> Using State_gross_tax

# W2-MU-01 — Escala autonómica del IRPF: cuota íntegra de la base general y del ahorro

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-01`; artículos: Murcia 2, LIRPF 74, LIRPF 76). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 8 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`51fa1664545c7feeedaa6628f68a31c4dcfce19f0f129bad37de716b78d6fbbc`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope MurciaMinimumAllocation:
  # Art. 56.2 LIRPF: cuando la base liquidable general supera el mínimo personal y
  # familiar, éste forma parte de la base liquidable general; por el resto, de la del
  # ahorro.
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 56.3 LIRPF: el mínimo se ve «incrementados o disminuidos a efectos de cálculo del
  # gravamen autonómico en los importes que [...] hayan sido aprobados por la Comunidad
  # Autónoma». El capítulo I del título I del Decreto Legislativo 1/2010 no aprueba
  # ninguno (arts. 1 y 2: solo deducciones y escala), así que el mínimo que modula el
  # art. 74.1.2.º es el estatal, sin incremento ni disminución (duda D-1).
  input state_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output minimum_in_general_base content money
  output minimum_in_savings_base content money

declaration scope MurciaGeneralScale:
  # Art. 2, párrafo primero: «se aprueba la escala autonómica de tipos de gravamen
  # aplicable a la base liquidable general». La tabla vigente en 2026 es la del cuerpo del
  # art. 2 (Ley 14/2018), no la de la disposición adicional quinta, que fija escalas solo
  # para 2019, 2020, 2021 y 2022.
  input general_taxable_base content money
  # Art. 74.1.2.º LIRPF: parte de la base liquidable general correspondiente al mínimo
  # personal y familiar.
  input minimum_in_general_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k) y derecho de
  # los hijos al mínimo por descendientes del art. 58.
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
  # La cuota es la resta de dos importes de escala ya redondeados al céntimo por
  # `Fiscal_math.ProgressiveScale`, sin cadena en `decimal` (ADR 003 §3.c.2).
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output regional_general_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio de gravamen general autonómico, «expresado con dos
  # decimales», como fracción en [0, 1] (ADR 003 §3.e.2) y `Absent` si la base liquidable
  # general es cero (ADR 003 §3.e.4).
  output regional_general_average_tax_rate content optional of decimal

declaration scope MurciaSavingsScale:
  # Art. 76 LIRPF: la escala del ahorro no es competencia autonómica; su tabla es la del
  # art. 66.1 y la publica `State_gross_tax.StateSavingsScale` (W1-15).
  input savings_taxable_base content money
  # Art. 56.2 y 76.2.º LIRPF: parte de la base liquidable del ahorro correspondiente al
  # mínimo personal y familiar.
  input minimum_in_savings_base content money
  # [sub-scope de la spec congelada; lo declara el Coder] savings_scale_source scope State_gross_tax.StateSavingsScale
  internal regional_savings_minimum_tax content money
  output regional_savings_gross_tax content money

declaration scope MurciaGrossTax:
  # Art. 73 LIRPF: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías
  # resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y
  # 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente».
  input general_taxable_base content money
  input savings_taxable_base content money
  input state_personal_and_family_allowance content money
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal minimum_in_general_base content money
  internal minimum_in_savings_base content money
  # [sub-scope de la spec congelada; lo declara el Coder] general_scale scope MurciaGeneralScale
  # [sub-scope de la spec congelada; lo declara el Coder] savings_scale scope MurciaSavingsScale
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```
