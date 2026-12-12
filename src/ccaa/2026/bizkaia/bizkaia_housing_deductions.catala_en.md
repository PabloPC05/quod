> Module Bizkaia_housing_deductions
> Using Fiscal_types

# W2-BI-23 — Deducción por adquisición de vivienda habitual y por rehabilitación protegida (arts. 87 y 87 bis)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-23`; artículos: Bizkaia 87, Bizkaia 87 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `2261bf9bd5dc3269ee3cd3c2e5b9e74690bfc2b0e5b8bd8662fa6961a285cc81`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaHousingAcquisitionDeduction:
  # Art. 87: 18 % (23 % si menor de 36 años) de la inversión y de los intereses, con 1.530
  # (1.955) euros de límite anual, 36.000 de límite global y base liquidable de 68.000.
  # Art. 87.7: el reparto por decisión judicial se aplica a las cantidades invertidas y a los
  # intereses, y cada contribuyente aplica después su porcentaje y su límite íntegro (duda D-15).
  input investment_amount content money
  input interest_amount content money
  input exempt_subsidies content money
  input taxpayer_age content integer
  input acquisition_year content boolean
  input prior_years_deductions content money
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 87.7: proporción de las cantidades invertidas que corresponde a cada contribuyente.
  input judicially_shared_proration_coefficient content decimal
  internal annual_deduction_limit content money
  internal applicable_percentage content decimal
  output housing_acquisition_deduction content money

declaration scope BizkaiaProtectedRehabilitationDeduction:
  # Art. 87 bis: 18 % de las cantidades satisfechas en la rehabilitación de la vivienda
  # arrendada, con el límite de 3.000 euros anuales, solo en los apartados 2 a 5 del art. 32.
  input rehabilitation_amount content money
  input exempt_subsidies content money
  input income_determined_under_article_32_sections_2_to_5 content boolean
  output rehabilitation_deduction content money
```
