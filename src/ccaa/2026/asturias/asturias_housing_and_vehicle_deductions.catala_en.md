> Module Asturias_housing_and_vehicle_deductions
> Using Fiscal_types

# W2-AS-14 — Adquisición o rehabilitación de vivienda habitual por determinados colectivos y vehículos eléctricos (arts. 14 decies y 14 undecies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-14`; artículos: Asturias 14 decies, Asturias 14 undecies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `6e5cbc70d858334dad13afe93ad839651cd7586a3a970857fea3c17aad51d193`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasCollectiveHousingDeduction:
  # Art. 14 decies.1: el 5 por ciento de las cantidades satisfechas en la adquisición o
  # rehabilitación de una vivienda que vaya a constituir la vivienda habitual en concejos en
  # riesgo de despoblamiento o en crisis demográfica, porcentaje que se eleva al 10 por
  # ciento cuando la adquisición o rehabilitación la lleve a cabo un contribuyente de hasta
  # 35 años o un miembro de familia numerosa o monoparental. Art. 14 decies.2: el 5 por
  # ciento para los contribuyentes de hasta 35 años que adquieran o rehabiliten fuera de
  # esos concejos, siempre que el valor de los inmuebles no exceda de 250.000 euros.
  # Art. 14 decies.4: la base máxima es de 10.000 euros. Art. 14 decies.5: base imponible no
  # superior a 35.000 euros en individual ni a 45.000 en conjunta y prorrateo de la base
  # máxima entre los contribuyentes con derecho por los mismos bienes.
  # El Manual práctico de Renta 2025 precisa que la condición de «hasta 35 años» se mantiene
  # durante el año en que el contribuyente cumple los 36: ese hecho entra en
  # `taxpayer_up_to_35_years`, que resuelve el llamador (ADR 007 §10).
  input amounts_paid content money
  input home_value content money
  input residence_in_depopulation_risk_council content boolean
  # Apartados 1 y 2: «contribuyente de hasta 35 años». Fuera de los concejos (apartado 2) es el
  # único que da derecho, al 5 %; dentro (apartado 1) eleva el porcentaje al 10 % (ADR 007 §10).
  input taxpayer_up_to_35_years content boolean
  # Apartados 1, 7 y 8: «miembro de familia numerosa o monoparental». Solo eleva el porcentaje al
  # 10 % dentro de los concejos; fuera de ellos no da derecho (ADR 007 §10).
  input large_or_single_parent_family_member content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal deduction_percentage content decimal
  internal maximum_deduction_base content decimal
  internal deduction_base content decimal
  internal sharing_share content decimal
  output collective_housing_deduction content money

declaration scope AsturiasElectricVehicleDeduction:
  # Art. 14 undecies.1: el 15 por ciento de las cantidades satisfechas en el período por la
  # adquisición de vehículos eléctricos nuevos o kilómetro cero «enchufables» y de pila de
  # combustible, en los ejercicios 2022, 2023, 2024, 2025 y 2026 según la redacción del
  # art. 39.21 de la Ley 5/2025, de 31 de diciembre (efectos 1-1-2026). Art. 14 undecies.2:
  # se prorratea entre los cónyuges en gananciales si el contrato no identifica al comprador.
  # Art. 14 undecies.3: base máxima de 50.000 euros, reducida en el importe de las ayudas
  # públicas percibidas para la adquisición. Art. 14 undecies.5: no se aplica a vehículos
  # afectos a actividades económicas, hecho que acredita el llamador.
  input vehicle_purchase_amount content money
  input public_aid_for_vehicle content money
  input acquisition_within_deduction_period content boolean
  internal maximum_deduction_base content decimal
  internal deduction_base content decimal
  output electric_vehicle_deduction content money
```
