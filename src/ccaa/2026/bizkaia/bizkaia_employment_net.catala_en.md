> Module Bizkaia_employment_net
> Using Fiscal_types

# W2-BI-04 — Rendimiento neto del trabajo y bonificación del rendimiento del trabajo (arts. 21, 22 y 23)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-04`; artículos: Bizkaia 21, Bizkaia 22, Bizkaia 23). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `56f9bfafa63e22c33086db5f8bf3ccdea9bbaf675bf59411a770f6da91e5992d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaEmploymentNetIncome:
  # Art. 21: neto = íntegro (art. 19) − gastos deducibles (art. 22) − bonificación (art. 23).
  input gross_employment_income content money
  # Art. 22.a): cotizaciones a la Seguridad Social y derechos pasivos.
  input social_security_contributions content money
  # Art. 22.b): aportaciones obligatorias a la organización política, con el límite del 25 por 100
  # de los rendimientos íntegros cuando el puesto sea la principal fuente de renta.
  input mandatory_political_organization_contributions content money
  input public_office_is_main_income_source content boolean
  # Art. 23.2: rentas no procedentes del trabajo computadas en la base imponible.
  input non_employment_income_in_tax_base content money
  # Art. 23.3.a) y b): discapacidad del trabajador activo y estado carencial de movilidad reducida.
  input disability_level content Fiscal_types.DisabilityLevel
  input reduced_mobility content boolean
  internal bonus_base content money
  internal bonus_percentage_increase content decimal
  output net_employment_income content money
  output employment_bonus content money
```
