> Module LaRioja_transitional_home_deductions
> Using Fiscal_types

# W2-LR-14 — Deducciones transitorias por rehabilitación y por adquisición o construcción de vivienda habitual (DT 1.ª a y b, DT 2.ª)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-14`; artículos: La Rioja DT 1.ª a), La Rioja DT 1.ª b), La Rioja DT 2.ª). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `1fca360c90504e0b3461ecb415de1673fac2ccd6c01054ccd29662fa8c6e523c`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LaRiojaTransitionalRehabilitationDeduction:
  # Disposición transitoria primera a) de la Ley 10/2017: «Los jóvenes ... podrán deducir el 5 %
  # de las cantidades satisfechas en el ejercicio en la rehabilitación de aquella vivienda que,
  # radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia
  # habitual»; «Los jóvenes ... cuya base liquidable general ... no exceda de 18.030 euros en
  # tributación individual o de 30.050 euros en tributación conjunta ... podrán aplicar un
  # porcentaje de deducción del 7 %»; «El resto de contribuyentes ... podrán deducirse el 2 %».
  # «los diferentes porcentajes son incompatibles entre sí» (Manual de Renta 2025): se resuelven
  # con `label`/`exception` en este scope.
  input amounts_satisfied content money
  input taxpayer_birth_date content date
  input accrual_date content date
  input filing_mode content Fiscal_types.FilingMode
  # Disposición transitoria segunda 2: «La base máxima anual ... vendrá constituida por el importe
  # resultante de minorar la cantidad de 9.040 euros en aquellas cantidades que constituyan para
  # el contribuyente la base de la deducción por inversión en vivienda habitual contemplada en la
  # disposición transitoria decimoctava de la Ley 35/2006 ...».
  input state_home_investment_deduction_base content money
  # El 7 % exige el límite de base liquidable de la letra común (W2-LR-03).
  input income_limit_met content boolean
  internal young_taxpayer content boolean
  internal maximum_base content money
  internal deduction_base content money
  internal applicable_rate content decimal
  output transitional_rehabilitation_deduction content money
  # Base consumida, que la disposición transitoria segunda 3 descuenta de la base conjunta de la
  # deducción por obras de adecuación para personas con discapacidad (W2-LR-15).
  output transitional_rehabilitation_deduction_base content money

declaration scope LaRiojaTransitionalAcquisitionDeduction:
  # Disposición transitoria primera b): «Los jóvenes ... podrán deducir el 3 % de las cantidades
  # satisfechas en el ejercicio en la adquisición de aquella vivienda que, radicando en la
  # Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual»;
  # «Los jóvenes ... cuya base liquidable general ... no exceda de 18.030 euros en tributación
  # individual o de 30.050 euros en tributación conjunta ... podrán aplicar un porcentaje de
  # deducción del 5 %».
  input amounts_satisfied content money
  input taxpayer_birth_date content date
  input accrual_date content date
  # Disposición transitoria segunda 2: la misma base máxima de 9.040 euros minorada en la base
  # estatal de la disposición transitoria decimoctava de la Ley 35/2006.
  input state_home_investment_deduction_base content money
  input income_limit_met content boolean
  internal young_taxpayer content boolean
  internal maximum_base content money
  internal deduction_base content money
  internal applicable_rate content decimal
  output transitional_acquisition_deduction content money
```
