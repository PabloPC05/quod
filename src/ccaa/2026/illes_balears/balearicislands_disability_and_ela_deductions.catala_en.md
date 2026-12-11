> Module BalearicIslands_disability_and_ela_deductions
> Using Fiscal_types

# W2-IB-10 — Deducción por discapacidad del contribuyente y de los miembros de la unidad familiar y por gastos derivados de la ELA

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-10`; artículos: Illes Balears 6, Illes Balears 6 sexties). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `02e20c1d3a06ba3e18703a539b8e0471d3ed389ed5b076e98cf73f6934397aa4`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration BalearicIslandsDisabilityType:
  -- PhysicalOrSensory
  -- Intellectual

declaration structure BalearicIslandsDisabledFamilyMember:
  data disability_type content BalearicIslandsDisabilityType
  data disability_level content Fiscal_types.DisabilityLevel

declaration scope BalearicIslandsDisabilityDeduction:
  # Art. 6.1: «Por cada contribuyente y, en su caso, por cada miembro de la unidad familiar
  # residente en las Illes Balears que tenga la consideración legal de persona con discapacidad
  # física, psíquica o sensorial»: 88 euros por discapacidad física o sensorial del 33 % al 65
  # %, 165 euros por discapacidad física o sensorial del 65 % o más y 165 euros por
  # discapacidad psíquica del 33 % o más. Un elemento por persona, con su naturaleza y grado.
  input disabled_family_members content list of BalearicIslandsDisabledFamilyMember
  # Art. 6.2: si los cónyuges tributan individualmente y tienen derecho al mínimo por
  # descendientes, «cada uno tiene derecho a aplicarse íntegramente la deducción»: no hay
  # prorrateo.
  # Art. 6.3: «la cuantía resultante de la suma de su base imponible total no supere el importe
  # de 33.000 euros en caso de tributación individual y de 52.800 euros en caso de tributación
  # conjunta».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal amount_per_member content list of money
  output disability_deduction content money

declaration scope BalearicIslandsElaExpensesDeduction:
  # Art. 6 sexties.1: «la cuantía correspondiente al cien por cien de los gastos satisfechos
  # durante el ejercicio derivados de la esclerosis lateral amiotrófica del contribuyente, o de
  # los descendientes o de los ascendientes del contribuyente a cargo de este, con un límite
  # máximo de 3.500 euros».
  # Art. 6 sexties.4: no se integran las primas de seguros de salud ni el resto de gastos que no
  # lleven causa de la ELA: el llamador entrega solo los gastos con esa causa.
  input ela_expenses content money
  # Art. 6 sexties.2: «la base imponible total no supere el importe de 84.480 euros en el caso de
  # tributación conjunta y de 52.800 euros en el caso de tributación individual».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # El tope de 3.500 euros es un límite conjunto para todos los contribuyentes que puedan
  # aplicarse el mínimo por descendientes o ascendientes respecto de un mismo sujeto (Manual de
  # la AEAT): el llamador entrega la parte que corresponde a este contribuyente.
  internal income_limit_met content boolean
  internal deductible_expenses content decimal
  output ela_expenses_deduction content money
```
