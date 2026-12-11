> Module Asturias_family_deductions
> Using Fiscal_types

# W2-AS-09 — Familias numerosas y familias monoparentales (arts. 11 y 12)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-09`; artículos: Asturias 11, Asturias 12). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `1e26924c987da5d1eff9b69af10592fdbbfde99aad607c5f3691119547977bac`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration AsturiasLargeFamilyCategory:
  -- General
  -- Special

declaration scope AsturiasLargeFamilyDeduction:
  # Art. 11.1: 1.000 euros para las familias numerosas de categoría general y 2.000 euros
  # para las de categoría especial, con el título expedido por la autoridad competente en
  # materia de servicios sociales a la fecha de devengo. Art. 11.1, párrafo segundo:
  # se equiparan a la categoría general las unidades formadas por uno o dos ascendientes con
  # dos hijos, sean o no comunes, y en ese supuesto solo tiene derecho el contribuyente cuya
  # base imponible no resulte superior a 35.000 euros en individual ni a 45.000 en conjunta.
  # Art. 11.3: prorrateo por partes iguales entre los contribuyentes con derecho que
  # tributen individualmente. El Manual práctico de Renta 2025 precisa que el número de
  # personas con derecho se determina sin tener en cuenta si sus bases imponibles alcanzan
  # o no el límite: el divisor es el número de contribuyentes con derecho, no el de los que
  # pueden aplicarla.
  input large_family_category content AsturiasLargeFamilyCategory
  input two_children_household_without_title content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_required content boolean
  internal income_limit_met content boolean
  internal sharing_share content decimal
  output large_family_deduction content money

declaration scope AsturiasSingleParentFamilyDeduction:
  # Art. 12.1: 500 euros para el contribuyente que tenga a su cargo descendientes y no
  # conviva con cualquier otra persona ajena a ellos, salvo ascendientes que generen el
  # mínimo por ascendientes del art. 59 LIRPF. Art. 12.5: solo tiene derecho el contribuyente
  # cuya base imponible no resulte superior a 45.000 euros, y tampoco quien sume renta del
  # período y anualidades por alimentos exentas por encima de esa cifra. Art. 12.6: no se
  # aplica en custodia compartida. Art. 12.7: se entiende que hay convivencia cuando se ha
  # producido durante al menos 183 días al año.
  input shared_custody content boolean
  input cohabitation_days_with_descendants content integer
  input general_tax_base content money
  input savings_tax_base content money
  input exempt_food_annuities content money
  internal income_limit_met content boolean
  output single_parent_family_deduction content money
```
