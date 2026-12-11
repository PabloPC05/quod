> Module Extremadura_rural_housing_deductions
> Using Fiscal_types

# W2-EX-09 — Deducciones por adquisición o rehabilitación de vivienda habitual en zonas rurales y por intereses de financiación ajena para jóvenes

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-09`; artículos: Extremadura 11 bis, Extremadura 11 quater). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `36215a4bc4e4b60630f546dd315ef707109422ca93672c927cac0a8f3bd32ee0`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraRuralPrimaryResidenceDeduction:
  # Art. 11 bis.1: 10 % de las cantidades satisfechas en el período impositivo por la adquisición
  # o rehabilitación de la vivienda que constituya o vaya a constituir la residencia habitual,
  # en municipios y entidades locales menores de menos de 3.000 habitantes.
  input housing_acquisition_or_rehabilitation_amounts content money
  # Art. 11 bis.2 y 11 bis.1: la base se minora en las subvenciones recibidas de la Junta de
  # Extremadura por la adquisición o rehabilitación de la vivienda.
  input public_subsidies_received content money
  # Art. 11 bis.1.b): la adquisición o rehabilitación debe haberse producido a partir de la
  # entrada en vigor de la ley de medidas ante el reto demográfico y territorial de Extremadura
  # (1 de enero de 2022, Manual práctico de Renta 2025).
  input acquisition_or_rehabilitation_date content date
  input accrual_date content date
  # Art. 11 bis.1.a): municipios y entidades locales menores con población de derecho inferior a
  # 3.000 habitantes a 31 de diciembre.
  input municipality_population content integer
  # Art. 11 bis.5: comprobación de la situación patrimonial del contribuyente.
  input patrimony_increase_verified content boolean
  internal maximum_total_deduction_base content money
  internal maximum_annual_deduction_base content money
  internal deduction_base content money
  internal coefficient content decimal
  output rural_primary_residence_deduction content money

declaration scope ExtremaduraYoungMortgageInterestDeduction:
  # Art. 11 quater.1: 25 % de los intereses satisfechos en el período impositivo por préstamos
  # hipotecarios obtenidos para financiar la adquisición de la vivienda habitual, con una base de
  # deducción máxima de 1.000 euros anuales.
  input mortgage_interest_paid content money
  # Art. 11 quater.1.b) y art. 61.3.ª LIRPF: menos de 36 años a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 11 quater.1.a) y c): residencia habitual en Extremadura y primera vivienda.
  input residence_in_extremadura content boolean
  input first_housing content boolean
  # Art. 11 quater.1.d) y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  internal article_12_bis_applies content boolean
  internal taxpayer_age content integer
  internal age_requirement_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  internal income_limit_met content boolean
  output young_mortgage_interest_deduction content money
```
