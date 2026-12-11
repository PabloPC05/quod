> Module BalearicIslands_landlord_and_occupied_home_deductions
> Using Fiscal_types

# W2-IB-05 — Deducciones del arrendador de vivienda permanente y por gastos de vivienda ocupada ilegalmente o con lanzamiento suspendido

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-05`; artículos: Illes Balears 4 quater, Illes Balears 4 sexties). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `2d09fa4edcb1e34ef0fb63298ac4a96cdf9d8b5a0a957269b9454ccb8222afec`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BalearicIslandsLandlordInsurancePremiumDeduction:
  # Art. 4 quater.1: «el 75 % de los gastos satisfechos ... en concepto de primas de seguros
  # que cubran total o parcialmente el impago de las rentas ..., con un máximo de 440 euros
  # anuales».
  input insurance_premiums_paid content money
  # Art. 4 quater.1, letras a) a c): contrato inicial de un año o más, fianza depositada en el
  # Instituto Balear de la Vivienda y rendimiento declarado como capital inmobiliario.
  input requirements_met content boolean
  # Art. 4 quater.4: «la base imponible total del contribuyente no supere el importe de 84.480
  # euros en el caso de tributación conjunta y de 52.800 euros en el caso de tributación
  # individual».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deductible_expenses content decimal
  output landlord_insurance_premium_deduction content money

declaration scope BalearicIslandsLandlordExpensesDeduction:
  # Art. 4 quater.2: «el 50 % de los gastos satisfechos ... en concepto de primas de seguros de
  # daños, de gastos de conservación y reparación y, si procede, del resto de gastos inherentes
  # a la comunidad de propietarios, de gastos tributarios, de gastos vinculados a la
  # formalización de los contratos de arrendamiento y de gastos para obtener certificados de
  # eficiencia energética ..., con un máximo de 1.500 euros» y de 1.800 cuando se arrienda a la
  # Administración de la comunidad autónoma o a su sector público instrumental.
  input expenses_paid content money
  input rented_to_public_administration content boolean
  # Art. 4 quater.2, letras a) a c): vivienda no arrendada en los dos ejercicios anteriores,
  # renta no superior a 15 euros mensuales por metro cuadrado de superficie útil y gastos
  # satisfechos en el mismo periodo impositivo.
  input requirements_met content boolean
  # Art. 4 quater.4: límite de renta común a los tres apartados.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deductible_expenses content decimal
  output landlord_expenses_deduction content money

declaration scope BalearicIslandsLeaseRenewalDeduction:
  # Art. 4 quater.3: «equivalente al 50 % del rendimiento neto, con un máximo anual de 800
  # euros o la parte proporcional correspondiente al periodo impositivo por vivienda y de 2.000
  # euros por contribuyente», en los casos de renovación temporal de arrendamientos o de
  # nuevos arrendamientos antes de seis meses desde la finalización del anterior sin
  # incremento de renta superior al índice de referencia.
  input net_rental_income content money
  # Días del periodo impositivo del contribuyente, para la «parte proporcional» del tope de 800
  # euros (art. 4 quater.3 y art. 5.1 del Código Civil: 365 días).
  input period_days content integer
  input requirements_met content boolean
  # Art. 4 quater.4: límite de renta común a los tres apartados.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal per_dwelling_cap content decimal
  internal deductible_income content decimal
  output lease_renewal_deduction content money

declaration scope BalearicIslandsIllegallyOccupiedHomeDeduction:
  # Art. 4 sexties.1: «una deducción del 40%, con el límite de 500 euros, de los gastos
  # satisfechos por el contribuyente propietario de un inmueble ocupado ilegalmente o sobre el
  # que se haya suspendido el lanzamiento».
  # Art. 4 sexties.2: IBI, tasa de residuos sólidos urbanos, suministros, gastos ordinarios de
  # comunidad, conservación y mantenimiento y gastos de procedimientos judiciales de
  # recuperación de la posesión; el llamador entrega la parte proporcional al tiempo en que el
  # inmueble estuvo en esa situación (Manual de la AEAT, «gastos ... por los importes
  # proporcionales al tiempo»).
  input deductible_expenses content money
  # Art. 4 sexties.3: «la base imponible total del contribuyente no puede superar el importe de
  # 33.000 euros en el caso de tributación individual, ni el importe de 52.800 euros en el caso
  # de tributación conjunta».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deductible_expenses_share content decimal
  output illegally_occupied_home_deduction content money
```
