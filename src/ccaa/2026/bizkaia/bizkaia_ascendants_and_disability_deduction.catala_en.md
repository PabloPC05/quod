> Module Bizkaia_ascendants_and_disability_deduction
> Using Fiscal_types

# W2-BI-19 — Deducción por ascendientes y deducción por discapacidad o dependencia (arts. 81 y 82)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-19`; artículos: Bizkaia 81, Bizkaia 82). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `5d69bd6e21a2b1a7c7ef97748e36c25eb9e5f84c6b84e748000383cdc53c0f38`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration BizkaiaDependencyDegree:
  -- NoDependency
  -- ModerateDependency
  -- SevereDependency
  -- GreatDependency

declaration structure BizkaiaDisabledRelative:
  data dependency_degree content BizkaiaDependencyDegree
  data disability_level content Fiscal_types.DisabilityLevel
  data relation content BizkaiaRelativeRelation
  data coexists_with_taxpayer content boolean
  data income_above_twice_minimum_wage content boolean
  data age content integer

declaration enumeration BizkaiaRelativeRelation:
  -- SpouseOrPartner
  -- Descendant
  -- Ascendant
  -- CollateralUpToFourthDegree
  -- CohabitingPersonOver65

declaration scope BizkaiaAscendantsDeduction:
  input ascendants content list of BizkaiaAscendant
  input minimum_wage content money
  # Art. 81.3: descendientes del mismo grado que comparten al ascendiente.
  input descendants_sharing_the_deduction content integer
  internal deductible_ascendants content list of BizkaiaAscendant
  output ascendants_deduction content money

declaration structure BizkaiaAscendant:
  data coexists_all_year_or_lives_in_a_residence content boolean
  data income_above_minimum_wage content boolean
  data files_own_tax_return content boolean
  data shares_family_unit_with_high_income content boolean

declaration scope BizkaiaDisabilityOrDependencyDeduction:
  # Art. 82: contribuyente y cónyuge o pareja (ap. 1), familiares hasta el cuarto grado con
  # rentas inferiores al doble del salario mínimo (ap. 2) y personas de 65 años o más (ap. 3).
  input disabled_relatives content list of BizkaiaDisabledRelative
  input minimum_wage content money
  input deduction_applied_by_the_disabled_person content boolean
  # Art. 82.4: contribuyentes con los que convive la persona con discapacidad.
  input taxpayers_sharing_the_deduction content integer
  internal deductible_disabled_relatives content list of BizkaiaDisabledRelative
  output disability_or_dependency_deduction content money
```
