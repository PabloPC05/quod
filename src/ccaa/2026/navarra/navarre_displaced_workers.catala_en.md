> Module Navarre_displaced_workers

# W2-NA-24 — Régimen especial de personas trabajadoras desplazadas (art. 52 ter)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-24`; artículos: CCAA_NAVARRA 52 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `805c6aeb0eb96c6da534830dbb47b56bc1d4fcb0725aeb13bf24c46039d7c7a6`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreDisplacedWorkersRegime:
  # Art. 52 ter.1: opción durante el período del cambio de residencia y los cinco siguientes.
  input years_since_residence_change content integer
  input years_of_prior_residence_in_spain content integer
  input works_effectively_in_spain content boolean
  input employer_is_resident_in_spain content boolean
  input displaced_abroad_by_employer_within_ten_years content boolean
  # Art. 52 ter.1.d): retribuciones de trabajos en el extranjero que no excedan del 15 % (30 %
  # si asume funciones en otra empresa del grupo fuera de España).
  input foreign_work_compensation content money
  input total_employment_compensation content money
  input assumes_functions_in_group_entity_abroad content boolean
  # Art. 52 ter.2: régimen del cónyuge o pareja estable.
  input spouse_years_of_prior_residence_in_spain content integer
  input spouse_taxable_income content money
  input taxpayer_taxable_income content money
  internal foreign_work_limit content decimal
  output displaced_worker_regime_applies content boolean
  output spouse_regime_applies content boolean
```
