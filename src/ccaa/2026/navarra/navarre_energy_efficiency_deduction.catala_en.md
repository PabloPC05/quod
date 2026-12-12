> Module Navarre_energy_efficiency_deduction

# W2-NA-34 — Deducción por obras de mejora de la eficiencia energética de viviendas (disposición adicional sexagésima quinta)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-34`; artículos: CCAA_NAVARRA DA 65). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `8db704ea659f7f6849ed10788d94b1f7a42261e276017b77848e4cca8a2bb3a3`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreEnergyEfficiencyDeduction:
  # Art. 1 de la disposición: 20 % de las cantidades satisfechas, con base máxima de 5.000 euros,
  # si se reduce al menos un 7 % la demanda de calefacción y refrigeración.
  input heating_and_cooling_demand_reduction content decimal
  # Art. 2: 40 % con base máxima de 7.500 euros si se reduce al menos un 30 % el consumo de
  # energía primaria no renovable o se alcanza clase A o B.
  input non_renewable_primary_energy_reduction content decimal
  input energy_rating_a_or_b content boolean
  # Art. 3: 60 % de las obras de rehabilitación energética del edificio, con base máxima de 5.000
  # euros anuales y un límite acumulado de 15.000 euros en cuatro ejercicios.
  input building_rehabilitation_amount content money
  input building_energy_reduction content decimal
  # Común: cantidades satisfechas en el período, certificado expedido antes del 1 de enero de
  # 2027 y vivienda no afecta a actividad económica.
  input amounts_paid_in_period content money
  input certificate_issued_before_2027 content boolean
  input dwelling_affected_to_business_activity content boolean
  input prior_years_deducted_amount content money
  input ownership_share_in_owners_community content decimal
  internal deduction_rate content decimal
  internal basis_cap content decimal
  output energy_efficiency_deduction content money
```
