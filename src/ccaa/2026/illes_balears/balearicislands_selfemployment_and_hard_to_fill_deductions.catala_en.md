> Module BalearicIslands_selfemployment_and_hard_to_fill_deductions
> Using Fiscal_types

# W2-IB-14 — Deducción para el fomento de la autoocupación y por ocupación de puestos de trabajo de difícil cobertura

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-14`; artículos: Illes Balears 7 bis, Illes Balears 7 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `67d7e4c456b3f2e45e99d55dd8903a1faa795622ae7c81d852524034bc4c252e`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration BalearicIslandsDestinationIsland:
  -- Mallorca
  -- Formentera
  -- OtherIsland

declaration scope BalearicIslandsSelfEmploymentStartupDeduction:
  # Art. 7 bis, párrafo primero: los contribuyentes que «causen alta por primera vez en el
  # Censo de Empresarios, Profesionales y Retenedores ... podrán aplicar una deducción en la
  # cuota íntegra del impuesto sobre la renta de las personas físicas de 1.000 euros».
  # Art. 7 bis, párrafo tercero: «En caso de tributación conjunta, la deducción ... se aplicará
  # íntegramente por cada uno de los miembros de la unidad familiar que, en su caso, generen el
  # derecho en el mismo periodo impositivo»: no hay prorrateo.
  input first_time_census_registration content boolean
  input activity_mainly_in_the_balearic_islands content boolean
  input remains_in_census_at_least_one_year content boolean
  # Art. 7 bis, párrafo cuarto: límite de renta de 33.000 / 52.800 euros.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  output selfemployment_startup_deduction content money

declaration scope BalearicIslandsHardToFillPostDeduction:
  # Art. 7 ter.1: «una deducción en la cuota íntegra autonómica por la cuantía correspondiente
  # al 40 % de los gastos satisfechos durante el ejercicio en concepto de adquisición o
  # construcción o alquiler de la vivienda en las Illes Balears o del transporte aéreo o
  # marítimo interinsular de los contribuyentes» que perciban el complemento de difícil o muy
  # difícil cobertura todo el periodo o más de la mitad; el apartado 2 lo extiende a la Policía
  # Nacional y la Guardia Civil con destino efectivo en las Illes Balears.
  input eligible_expenses content money
  # Art. 7 ter.4: en la adquisición o construcción solo son deducibles «los intereses
  # inherentes a los préstamos con garantía hipotecaria» (el llamador separa el gasto).
  # Art. 7 ter.3: 2.000 euros si la base imponible total no supera 33.000 (individual) o 52.800
  # (conjunta); 1.000 euros si no supera 52.800 (individual) o 84.480 (conjunta). El Manual de la
  # AEAT precisa que «los límites se aplican por declaración».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 7 ter.5: para la Policía Nacional y la Guardia Civil con destino en Mallorca los
  # límites «se reducirán un 30 %» y con destino en Formentera «se incrementarán un 30 %».
  input destination_island content BalearicIslandsDestinationIsland
  # Art. 7 ter.5, párrafo segundo: «En casos de destino en diferentes islas en un mismo periodo
  # impositivo, los límites máximos de la deducción se prorratearán en función de los días de
  # destino en cada una de las islas».
  input days_at_destination content integer
  input period_days content integer
  internal income_limit_met content boolean
  internal island_adjustment_coefficient content decimal
  internal annual_cap content decimal
  internal deduction_amount content decimal
  output hard_to_fill_post_deduction content money
```
