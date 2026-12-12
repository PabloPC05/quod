> Module Pf_urban_lease_withholding

# W4-PF-02 — Retención sobre arrendamientos y subarrendamientos de inmuebles urbanos (Modelos 115 y 180)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/pagos_a_cuenta.json`, ticket `W4-PF-02`; artículos: RIRPF 75.2.a), RIRPF 75.3.g), RIRPF 100). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `65ec7da7f855116fc9e7fb96d43a2c632dbb7488ba8c3080b2d79b9b6227541d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope PfUrbanLeaseWithholding:
  # Art. 100 RIRPF: la retención es el resultado de aplicar el porcentaje del 19 por ciento sobre
  # todos los conceptos que se satisfagan al arrendador, excluido el Impuesto sobre el Valor
  # Añadido. El porcentaje y su reducción del 60 por ciento en Ceuta y Melilla se consumen de
  # Withholdings.FixedWithholdings (W1-18) y no se reconstruyen aquí.
  input lease_consideration_excluding_vat content money
  input withholding_rate content decimal
  # Art. 75.3.g): supuestos en los que no existe obligación de practicar retención.
  input dwelling_leased_by_company_for_its_employees content boolean
  input annual_rent_paid_by_tenant_to_same_landlord content money
  input landlord_activity_under_group_861_with_non_zero_quota content boolean
  internal annual_amount_exclusion_applies content boolean
  internal retention_excluded content boolean
  output withholding_base content money
  output retention_required content boolean
  output withholding_amount content money
```
