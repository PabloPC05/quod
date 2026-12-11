> Module BalearicIslands_home_sustainability_and_mortgage_deductions
> Using Fiscal_types

# W2-IB-03 — Deducción por inversiones de mejora de la sostenibilidad de la vivienda habitual y por el incremento del coste de préstamos hipotecarios a tipo variable

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-03`; artículos: Illes Balears 3, Illes Balears 3 quater). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ca656a410cd3049fc6e44b5f13ca44256ce44b7c149c8fe78bf178c797df76c7`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BalearicIslandsSustainabilityInvestmentDeduction:
  # Art. 3.1: «una deducción del 50% del importe de las inversiones que mejoren la calidad y la
  # sostenibilidad de las viviendas», en el inmueble situado en las Illes Balears que
  # constituya o vaya a constituir la vivienda habitual del contribuyente o de un arrendatario
  # con contrato suscrito con él.
  # Art. 3.2: la base es «el importe realmente satisfecho por el contribuyente», con «un límite
  # máximo de 10.000 euros por periodo impositivo». El llamador entrega el importe ya
  # atribuido a su porcentaje de titularidad (la precisión del Manual de la AEAT, que no está
  # en el texto fijado).
  input investment_amount content money
  # Art. 3.3: «se mejorará como mínimo en un nivel la calificación de la eficiencia
  # energética de la vivienda habitual», con el registro previo y posterior de los
  # certificados: hecho acreditado del llamador (ADR 003 §4.2).
  input energy_rating_improved content boolean
  # Art. 3.4, párrafos segundo y siguientes: cuando el contribuyente es el arrendador, contrato
  # de un año o más, fianza depositada en el Instituto Balear de la Vivienda, rendimiento
  # declarado como capital inmobiliario y coste no repercutido al arrendatario.
  input landlord_requirements_met content boolean
  # Art. 3.4, párrafo primero: «la base imponible total del contribuyente no podrá superar el
  # importe de 33.000 euros en el caso de tributación individual, ni el importe de 52.800
  # euros en el caso de tributación conjunta».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deductible_base content decimal
  output sustainability_investment_deduction content money

declaration scope BalearicIslandsVariableMortgageInterestDeduction:
  # Art. 3 quater.1, párrafo primero: «Para el ejercicio fiscal de 2026, se establece una
  # deducción por el coste de los intereses abonados por los contribuyentes en contratos de
  # préstamos o créditos con garantía hipotecaria y con tipo de interés variable suscritos para
  # financiar la adquisición de vivienda», con el inmueble como vivienda habitual del
  # contribuyente (condición 1.ª, acreditada por el llamador).
  input interest_paid_in_tax_year content money
  input interest_paid_in_previous_year content money
  # Art. 3 quater.1, condición 2.ª: «la diferencia entre los intereses abonados el año 2026 y
  # los intereses abonados el 2025, con el límite máximo de 400 euros por contribuyente».
  # Art. 3 quater.4: el mismo límite de renta de 33.000 / 52.800 euros que el art. 3.4.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 3 quater.3: el incremento del coste se justifica con certificado bancario (hecho del
  # llamador).
  input bank_certificate_available content boolean
  internal income_limit_met content boolean
  internal interest_cost_increase content decimal
  output variable_mortgage_interest_deduction content money
```
