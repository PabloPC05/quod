> Module Navarre_energy_and_birth_deductions

# W2-NA-41 — Deducción por el IVPEE y por prestaciones por nacimiento y cuidado de menor (arts. 68 ter y 68 quater)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-41`; artículos: CCAA_NAVARRA 68 ter, CCAA_NAVARRA 68 quater). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `f6ddacd0a0933fa5f478cdfaae6377504a4120ba06d22677c0b255f2c07e9d4a`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreIvpeeDeduction:
  # Art. 68 ter.1: instalaciones de hasta 100 kW por instalación, con el tope de 500 euros por
  # sujeto pasivo.
  input ivpee_quota_paid content money
  input installed_capacity_kw content decimal
  input co_ownership_share content decimal
  internal deductible_amount content decimal
  output ivpee_deduction content money
  output installation_eligible content boolean

declaration scope NavarreBirthAndCareBenefitDeduction:
  # Art. 68 quater.1: 25 por 100 de la prestación hasta 30.000 euros de rentas, con
  # decrecimiento de 10 puntos por cada punto de exceso.
  input birth_and_care_benefit_amount content money
  input taxpayer_income_including_exempt content money
  input maximum_social_security_benefit_per_descendant content money
  input benefit_split_share content decimal
  internal deduction_rate content decimal
  internal base_cap content decimal
  output birth_and_care_deduction content money
  output deduction_percentage content decimal
```
