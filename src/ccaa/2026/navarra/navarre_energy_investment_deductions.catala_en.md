> Module Navarre_energy_investment_deductions

# W2-NA-33 — Deducciones por renovables, vehículos eléctricos y sistemas de recarga (arts. 62.12, 62.13 y 62.14)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-33`; artículos: CCAA_NAVARRA 62.12, CCAA_NAVARRA 62.13, CCAA_NAVARRA 62.14). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `6b378d04a3243fb46a065918599e52bd28ecdae34423bb986eec726d5de2d2ee`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration NavarreVehicleCategory:
  # Art. 62.13.a), ordinales 1.º a 7.º: categorías de los Reglamentos (UE) 2018/858 y
  # (UE) 168/2013. La letra b) agrupa las categorías a efectos del límite de la base.
  -- PassengerCarM1
  -- LightTruckN1
  -- MopedL1e
  -- TricycleL2e
  -- LightQuadricycleL6e
  -- HeavyQuadricycleL7e
  -- MotorcycleL3eL4eL5e

declaration scope NavarreRenewableEnergyDeduction:
  # Art. 62.12.a): 15 por 100 de la inversión, con incrementos de hasta 15 puntos sin superar
  # nunca el 30 por 100.
  input investment_amount content money
  input installation_for_self_consumption content boolean
  input grid_isolated_installation content boolean
  input mandatory_by_building_code content boolean
  input investment_above_mandatory_minimum content money
  input renewable_share_of_heat_pump content decimal
  input no_greenhouse_gas_emissions content boolean
  input storage_capacity_kwh content decimal
  input microgrid_with_two_renewable_sources content boolean
  input shared_self_consumption_or_energy_community content boolean
  input owners_community_investment content boolean
  input connected_to_hydraulic_heating_system content boolean
  input renewable_hydrogen_use_percentage content decimal
  internal deduction_rate content decimal
  output renewable_energy_deduction content money

declaration scope NavarreElectricVehicleDeduction:
  # Art. 62.13.a): 30 por 100 si es eléctrico y 5 por 100 si es híbrido enchufable; 35 por 100 y
  # 10 por 100 si las rentas no superan 30.000 euros (60.000 en unidad familiar).
  input vehicle_price content money
  input electric_vehicle content boolean
  input plug_in_hybrid_vehicle content boolean
  input vehicle_category content NavarreVehicleCategory
  input taxpayer_income_including_exempt content money
  input family_unit content boolean
  input insurance_indemnity_received content money
  internal deduction_rate content decimal
  internal basis_cap content decimal
  output electric_vehicle_deduction content money

declaration scope NavarreChargingPointDeduction:
  # Art. 62.14.a): 15 por 100 de la inversión, con 2 o 5 puntos más según la potencia.
  input charging_investment_amount content money
  input charging_power_kw content decimal
  internal deduction_rate content decimal
  internal basis_cap content decimal
  output charging_point_deduction content money
```
