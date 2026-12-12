> Module Bizkaia_energy_and_vehicle_deductions
> Using Fiscal_types

# W2-BI-26 — Deducciones por eficiencia energética, vehículos respetuosos y puntos de recarga (arts. 91 quater, 91 quinquies y 91 sexies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-26`; artículos: Bizkaia 91 quater, Bizkaia 91 quinquies, Bizkaia 91 sexies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `386610cfc82d1a485bb77906d731407785f0fb5161373848c0a3c508503576b3`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaEnergyEfficiencyDeduction:
  # Art. 91 quater: 15 % de las cantidades satisfechas, base máxima anual de 20.000 euros,
  # coeficiente de participación en la comunidad y resta de subvenciones exentas.
  input amounts_paid_for_works content money
  input exempt_subsidies content money
  input community_participation_coefficient content decimal
  output energy_efficiency_deduction content money

declaration scope BizkaiaElectricVehicleDeduction:
  # Art. 91 quinquies: 5 % del valor de adquisición, 10 % con achatarramiento, con base máxima
  # de 10.000 euros en L3e, L4e y L5e y de 40.000 en el resto, por una única compra.
  input acquisition_value content money
  input vehicle_scrapped content boolean
  input motorcycle_category content boolean
  input number_of_purchases_in_the_year content integer
  internal vehicle_deduction_base content money
  output electric_vehicle_deduction content money

declaration scope BizkaiaChargingPointDeduction:
  # Art. 91 sexies: 15 por ciento de las cantidades satisfechas, con el límite de 5.000 euros por
  # cada instalación y la resta de subvenciones exentas.
  input amounts_paid_per_installation content list of money
  input exempt_subsidies content money
  output charging_point_deduction content money
```
