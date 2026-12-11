> Module CastileAndLeon_electric_vehicle_deduction
> Using Fiscal_types

# W2-CL-14 — Deducción para el fomento de la movilidad sostenible: adquisición de vehículo eléctrico

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-14`; artículos: Castilla y León 9.g)). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d8fe8786e3a9c7f1f42925f029cf443f9acbc2d425f01b82747bcf22eaa1865d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileAndLeonElectricVehicleDeduction:
  # Art. 9.g): 15 % de las cantidades destinadas a la adquisición de un vehículo turismo nuevo
  # eléctrico puro, eléctrico con autonomía extendida o híbrido enchufable con autonomía en modo
  # eléctrico de más de 40 kilómetros, con un importe máximo de deducción de 4.000 euros por
  # vehículo.
  input vehicle_acquisition_amount content money
  # Art. 9.g): el valor de adquisición, impuestos incluidos, no puede superar 40.000 euros; el
  # vehículo no puede estar afecto a actividades profesionales o empresariales; la deducción
  # solo se aplica en el período impositivo en que se matricule y el vehículo debe mantenerse
  # en el patrimonio del contribuyente al menos cuatro años desde su adquisición (cuyo
  # incumplimiento obliga a sumar lo deducido, art. 10.3.d).
  input vehicle_value_including_taxes content money
  input vehicle_affected_to_professional_activity content boolean
  input vehicle_registered_in_tax_period content boolean
  input vehicle_held_for_four_years content boolean
  # Art. 9.g), párrafo final: la deducción de la disposición adicional quincuagésima octava de
  # la LIRPF minora el importe máximo de deducción de 4.000 euros de ese vehículo.
  input state_electric_vehicle_deduction content money
  internal maximum_deduction content money
  internal coefficient content decimal
  internal requirements_met content boolean
  output electric_vehicle_deduction content money
```
