> Module Bizkaia_employment_income
> Using Fiscal_types

# W2-BI-03 — Rendimientos del trabajo: rendimiento íntegro, rentas irregulares y opciones sobre acciones (arts. 19 y 20)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-03`; artículos: Bizkaia 19, Bizkaia 20). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `c04ac6675b106a4911933b0960553707cd80232d05d2fd9057b037d17d22a097`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration BizkaiaEmploymentIncomeKind:
  -- IrregularEmploymentIncome
  -- CapitalFormBenefit
  -- CollectiveInsuranceCapitalForm

declaration structure BizkaiaEmploymentIncomeItem:
  data kind content BizkaiaEmploymentIncomeKind
  data gross_amount content money
  # Art. 19.2.a): período de generación en años, y calificación reglamentaria de irregularidad.
  data generation_period_years content integer
  data notoriously_irregular content boolean
  data periodic_or_recurring content boolean

declaration scope BizkaiaEmploymentGrossIncome:
  # Art. 19.2.b) y 19.2.c): prestaciones en forma de capital. El art. 19.2.b) integra al 70 % la
  # primera prestación de cada contingencia cuando han transcurrido más de dos años desde la
  # primera aportación; el 19.2.c) integra al 60 % si las primas tienen más de dos años.
  input taxpayer_age content integer
  input first_contribution_more_than_two_years_ago content boolean
  input premiums_more_than_two_years_ago content boolean
  input premiums_more_than_five_years_ago content boolean
  input more_than_eight_years_since_first_premium content boolean
  input disability_degree_qualifies content boolean
  # Art. 20.1.b): límite por año de generación de las opciones sobre acciones.
  input regulatory_limit_per_generation_year content money
  input employment_income_items content list of BizkaiaEmploymentIncomeItem
  internal irregular_share content decimal
  output integrating_amount content decimal
  output gross_employment_income content money
  output reduced_integration_excess content money
```
