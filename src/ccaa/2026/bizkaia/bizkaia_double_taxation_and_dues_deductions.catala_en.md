> Module Bizkaia_double_taxation_and_dues_deductions
> Using Fiscal_types

# W2-BI-27 — Deducción por doble imposición internacional y por cuotas a sindicatos y partidos (arts. 92 y 93)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-27`; artículos: Bizkaia 92, Bizkaia 93). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `34f5ec7f3582a0637dade6df945e347e2600ad49f24622eba956551bc859b450`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaDoubleTaxationDeduction:
  # Art. 92.1: la menor de las dos cantidades. Art. 92.2: el 50 % de la cuota íntegra de los
  # rendimientos de trabajo, alternativa e incompatible con el apartado 1.
  input foreign_income content money
  input tax_paid_abroad content money
  input general_average_tax_rate content optional of decimal
  input savings_average_tax_rate content optional of decimal
  input income_taxed_in_the_savings_base content boolean
  input employment_income_gross_tax content money
  input more_than_183_days_abroad content boolean
  input exclusive_functions_abroad content boolean
  input work_abroad_exemption_applied content boolean
  input total_gross_tax content money
  internal foreign_income_average_rate_limit content money
  output double_taxation_deduction content money

declaration scope BizkaiaUnionAndPartyDuesDeduction:
  # Art. 93: 20 % de las cuotas a sindicatos y 20 % de las cuotas y aportaciones a partidos, sin
  # incluir lo deducido como gasto en el art. 22.b).
  input union_dues_paid content money
  input party_dues_and_contributions_paid content money
  input included_in_informative_returns content boolean
  output union_and_party_dues_deduction content money
```
