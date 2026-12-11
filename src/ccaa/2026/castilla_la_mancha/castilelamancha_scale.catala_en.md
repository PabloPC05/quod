> Module CastileLaMancha_scale
> Using Fiscal_types
> Using Fiscal_math

# W2-CM-01 — Escala autonómica del art. 13 bis: cuota íntegra de la base general y del ahorro (arts. 73, 74 y 76 LIRPF)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-01`; artículos: Castilla-La Mancha 13 bis, LIRPF 74, LIRPF 76). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 10 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`9ed89ade18893c0fb0f7f47452ff949a5900b968e2bf36f5aa0f74f0684ca65b`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope CastileLaManchaMinimumAllocation:
  # Art. 56.2 LIRPF: el mínimo personal y familiar forma parte primero de la base liquidable
  # general y, por el resto, de la del ahorro (el párrafo tercero es el caso de base general
  # cero).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Arts. 56.3 y 57 a 60 LIRPF: mínimo personal y familiar a efectos del gravamen autonómico.
  # La Ley 8/2013 no regula un mínimo autonómico propio, así que el llamador entrega el mínimo
  # estatal de `Minimo_personal` (W1-11) sin incremento ni disminución del art. 56.3.
  input regional_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output regional_minimum_in_general_base content money
  output regional_minimum_in_savings_base content money

declaration scope CastileLaManchaGeneralScale:
  # Art. 13 bis de la Ley 8/2013: escala autonómica de la base liquidable general (9,50 % a
  # 22,50 %). Art. 74.1.1.º LIRPF: se aplican los tipos aprobados por la Comunidad.
  input general_taxable_base content money
  # Arts. 56.3 y 57 a 60 LIRPF: mínimo personal y familiar autonómico (sin importes propios de
  # Castilla-La Mancha).
  input regional_personal_and_family_allowance content money
  # Art. 74.1.2.º LIRPF: parte de la base liquidable general correspondiente al mínimo.
  input regional_minimum_in_general_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k) y derecho de los
  # hijos al mínimo por descendientes del art. 58.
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
  # La cuota es la resta de dos importes de escala ya redondeados al céntimo por
  # `Fiscal_math.ProgressiveScale`, sin cadena en `decimal` (ADR 003 §3.c.2).
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output regional_general_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio general autonómico «se expresará con dos decimales», como
  # fracción en [0, 1] (ADR 003 §3.e.2) y `Absent` si la base liquidable general es cero
  # (ADR 003 §3.e.4).
  output regional_general_average_tax_rate content optional of decimal

declaration scope CastileLaManchaSavingsScale:
  # Art. 76 LIRPF: la escala del ahorro no es competencia autonómica; se aplica la del texto
  # estatal fijado (9,5 % a 15 %), modulada por el mínimo del art. 56.3.
  input savings_taxable_base content money
  # Arts. 56.2 y 76 LIRPF: parte de la base liquidable del ahorro correspondiente al mínimo
  # autonómico.
  input regional_minimum_in_savings_base content money
  internal regional_savings_scale_tax content money
  internal regional_savings_minimum_tax content money
  # [sub-scope de la spec congelada; lo declara el Coder] base_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] minimum_scale scope Fiscal_math.ProgressiveScale
  output regional_savings_scale content list of Fiscal_math.ScaleBracket
  output regional_savings_gross_tax content money

declaration scope CastileLaManchaGrossTax:
  # Art. 73 LIRPF: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías
  # resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76
  # de esta Ley, a la base liquidable general y del ahorro, respectivamente».
  input general_taxable_base content money
  input savings_taxable_base content money
  # Arts. 56.3 y 57 a 60 LIRPF: mínimo personal y familiar autonómico.
  input regional_personal_and_family_allowance content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # [sub-scope de la spec congelada; lo declara el Coder] minimum_allocation_scope scope CastileLaManchaMinimumAllocation
  # [sub-scope de la spec congelada; lo declara el Coder] general_scale_scope scope CastileLaManchaGeneralScale
  # [sub-scope de la spec congelada; lo declara el Coder] savings_scale_scope scope CastileLaManchaSavingsScale
  # Parte de cada base que corresponde al mínimo autonómico (art. 56.2), tal como la reparte
  # `CastileLaManchaMinimumAllocation`, para alimentar las dos escalas.
  internal regional_minimum_in_general_base content money
  internal regional_minimum_in_savings_base content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```
