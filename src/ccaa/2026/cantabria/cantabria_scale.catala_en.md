> Module Cantabria_scale
> Using Fiscal_types
> Using Fiscal_math

# W2-CB-01 — Escala autonómica: cuota íntegra de la base general y del ahorro (art. 1 del Decreto Legislativo 62/2008, LIRPF 74 y 76)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-01`; artículos: Cantabria 1, LIRPF 74, LIRPF 76). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 10 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`ac7e7e0e10690e68a2369305aa53a37c6eb322044a2457d3b92d4a0e02510bf9`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope CantabriaMinimumAllocation:
  # Art. 56.2 LIRPF: el mínimo personal y familiar forma parte primero de la base liquidable
  # general y, por el resto, de la base liquidable del ahorro (párrafo tercero cuando no existe
  # base general). Cantabria no ha aprobado importes propios de mínimo: el Decreto Legislativo
  # 62/2008 regula en sus arts. 1 y 2 la escala y las deducciones y no contiene precepto de
  # mínimos, así que el mínimo autonómico es el del art. 56.3 LIRPF sin incremento ni disminución.
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 56.3 LIRPF: mínimo personal y familiar a efectos del gravamen autonómico.
  input regional_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output regional_minimum_in_general_base content money
  output regional_minimum_in_savings_base content money

declaration scope CantabriaGeneralScale:
  # Art. 1 del Decreto Legislativo 62/2008: escala autonómica de la base liquidable general, y
  # art. 74.1.1.º LIRPF: se aplican los tipos aprobados por la Comunidad Autónoma.
  input general_taxable_base content money
  # Art. 56.3 LIRPF: mínimo personal y familiar autonómico total.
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
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output regional_general_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio general autonómico, «se expresará con dos decimales»; se devuelve
  # como fracción en [0, 1] (ADR 003 §3.e.2) y `Absent` si la base liquidable general es cero
  # (ADR 003 §3.e.4).
  output regional_general_average_tax_rate content optional of decimal

declaration scope CantabriaSavingsScale:
  # Art. 76 LIRPF: el tipo de gravamen del ahorro no es competencia autonómica; se aplica la
  # escala del texto estatal fijado, modulada por el mínimo del art. 56.3.
  input savings_taxable_base content money
  # Arts. 56.2 y 76.2.º LIRPF: parte de la base liquidable del ahorro correspondiente al mínimo.
  input regional_minimum_in_savings_base content money
  internal regional_savings_scale_tax content money
  internal regional_savings_minimum_tax content money
  # [sub-scope de la spec congelada; lo declara el Coder] base_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] minimum_scale scope Fiscal_math.ProgressiveScale
  output regional_savings_scale content list of Fiscal_math.ScaleBracket
  output regional_savings_gross_tax content money

declaration scope CantabriaGrossTax:
  # Art. 73 LIRPF: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías
  # resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de
  # esta Ley, a la base liquidable general y del ahorro, respectivamente».
  input general_taxable_base content money
  input savings_taxable_base content money
  input regional_personal_and_family_allowance content money
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # [sub-scope de la spec congelada; lo declara el Coder] minimum_allocation_scope scope CantabriaMinimumAllocation
  # [sub-scope de la spec congelada; lo declara el Coder] general_scale_scope scope CantabriaGeneralScale
  # [sub-scope de la spec congelada; lo declara el Coder] savings_scale_scope scope CantabriaSavingsScale
  internal regional_minimum_in_general_base content money
  internal regional_minimum_in_savings_base content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  # Cuota íntegra autonómica del art. 73 LIRPF: magnitud de referencia de la deducción del
  # art. 2.11.5 (20 % de su importe) y del límite de la del art. 2.11.3.
  output regional_gross_tax content money
```
