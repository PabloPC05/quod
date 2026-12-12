> Module Bizkaia_social_security_deductions
> Using Fiscal_types

# W2-BI-25 — Deducción por planes de previsión social preferentes y por aportaciones a sistemas de previsión de empleo de autónomos (arts. 91 bis y 91 ter)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-25`; artículos: Bizkaia 91 bis, Bizkaia 91 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `760e2b3b1bae13262f69cd5706c4a410a500dab8c963f9b542e0ec5495641b74`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaPreferenceSocialPlanDeduction:
  # Art. 91 bis: 15 %, 20 % o 25 % según el peso de las aportaciones sobre el salario bruto anual,
  # con el 25 % también cuando el contribuyente es menor de 36 años.
  input contributions_and_employer_contributions content money
  input annual_gross_salary content money
  input taxpayer_age content integer
  output preference_social_plan_deduction content money

declaration scope BizkaiaSelfEmployedEmploymentPlanDeduction:
  # Art. 91 ter: 10 %, o 15 % si el contribuyente es menor de 36 años o aporta a planes de
  # previsión preferentes de una EPSV; base = aportación que redujo la base imponible (art. 71.1.c).
  input contributions_reducing_the_tax_base content money
  input taxpayer_age content integer
  input contribution_to_preference_social_plan content boolean
  output self_employed_employment_plan_deduction content money
```
