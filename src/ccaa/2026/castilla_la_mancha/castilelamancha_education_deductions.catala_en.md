> Module CastileLaMancha_education_deductions
> Using Fiscal_types

# W2-CM-03 — Deducciones por gastos educativos y por gastos de guardería (arts. 3 y 3 bis)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-03`; artículos: Castilla-La Mancha 3, Castilla-La Mancha 3 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7cab0255a49923085276cabbe1fdf02fdba6695c8372afdc9de75ebc09b044ca`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileLaManchaEducationExpensesDeduction:
  # Art. 3.1.a): el 100 por 100 de las cantidades satisfechas en la adquisición de libros de
  # texto editados para las enseñanzas del art. 3.2 de la Ley Orgánica 2/2006.
  input textbook_amounts_paid content money
  # Art. 3.1.b): el 15 por 100 de las cantidades satisfechas por cada una de las actividades
  # de las letras 1.º a 4.º (idiomas extraescolares, refuerzo, acceso a nuevas tecnologías y
  # estudios y residencia fuera del municipio).
  input educational_activity_amounts_paid content money
  # Art. 3.4: solo generan derecho los hijos o descendientes escolarizados que den derecho al
  # mínimo por descendientes del art. 58 LIRPF.
  input children_generating_deduction content integer
  # Art. 3.2: la base de comparación es «la suma de la base imponible general y de la base
  # imponible del ahorro menos el mínimo por descendientes» (casillas [0435], [0460] y [0514]).
  input general_tax_base content money
  input savings_tax_base content money
  input descendants_allowance content money
  # Art. 3.2.a) y b): los tramos dependen de que la declaración sea individual o conjunta.
  input filing_mode content Fiscal_types.FilingMode
  # Art. 3.2.a).2.º y b).2.º: la condición legal de familia numerosa cambia el tramo aplicable.
  input large_family_title content boolean
  # Art. 3.3: las deducciones se minoran en las becas y ayudas de cualquier Administración
  # Pública que cubran la totalidad o parte de esos gastos, y la minoración es global para
  # todos los hijos (Manual de Renta 2025).
  input scholarships_and_grants_received content money
  internal income_after_descendants_allowance content money
  internal per_child_limit content money
  # Art. 3.2, límite conjunto del Manual de Renta 2025: el límite individual se multiplica por
  # el número de hijos con derecho y se aplica a la deducción de todos ellos.
  internal aggregate_limit content money
  internal deduction_coefficient content decimal
  internal gross_deduction content money
  internal net_deduction content money
  output education_expenses_deduction content money

declaration scope CastileLaManchaChildcareDeduction:
  # Art. 3 bis.1: el 30 por 100 de las cantidades satisfechas por la custodia de hijas o hijos
  # menores de 3 años en guarderías o centros de educación infantil autorizados.
  input childcare_expenses_paid content money
  # Art. 3 bis.1: «De las cantidades satisfechas se deben minorar el importe de las becas o
  # ayudas obtenidas de cualquier Administración Pública que cubran todos o parte de los gastos
  # de custodia».
  input childcare_scholarships_received content money
  # Art. 3 bis.1: el máximo es de 500 euros por cada hija o hijo inscrito.
  input children_in_childcare content integer
  # Art. 3 bis.3: en el período impositivo en que la hija o el hijo cumpla los 3 años el límite
  # es de 250 euros.
  input children_reaching_three_years content integer
  # Art. 3 bis.2: el importe se prorratea por partes iguales cuando los hijos convivan con más
  # de un contribuyente con derecho al mínimo por descendientes.
  input taxpayers_sharing_deduction content integer
  # Art. 13.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal net_expenses content money
  internal per_child_limit content money
  internal aggregate_limit content money
  internal sharing_share content decimal
  internal deduction_coefficient content decimal
  internal deduction_before_limit content money
  output childcare_deduction content money
```
