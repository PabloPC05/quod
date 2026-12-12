> Module Bizkaia_social_security_reductions
> Using Fiscal_types

# W2-BI-13 — Reducciones por aportaciones y contribuciones a sistemas de previsión social (arts. 70, 71 y 72)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-13`; artículos: Bizkaia 70, Bizkaia 71, Bizkaia 72). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `782e38e70878f0e1e26a51f832dc6081b6268185d666064cf647edb7877570d1`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaSocialSecurityReduction:
  # Art. 70.1: aportaciones y contribuciones a sistemas de previsión social, incluidos los
  # sistemas de empleo y los constituidos a favor de personas con discapacidad (art. 72).
  input individual_contributions content money
  input employer_contributions content money
  input self_employed_employment_system_contributions content money
  input spouse_contributions content money
  # Art. 71.3: excesos de ejercicios anteriores pendientes de reducir.
  input prior_years_excess content money
  # Art. 72.1: aportaciones a favor de personas con discapacidad y aportaciones propias.
  input disability_system_contributions_by_third_parties content money
  input disability_system_own_contributions content money
  internal joint_limit_available content money
  output social_security_reduction content money
  output disabled_person_reduction content money
```
