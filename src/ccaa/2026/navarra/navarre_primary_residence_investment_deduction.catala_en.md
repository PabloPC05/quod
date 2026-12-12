> Module Navarre_primary_residence_investment_deduction

# W2-NA-35 — Deducción por inversión en vivienda habitual: régimen transitorio y vivienda protegida (disposición transitoria decimoquinta y disposiciones adicionales trigésima tercera y trigésima quinta)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-35`; artículos: CCAA_NAVARRA DT 15, CCAA_NAVARRA DA 33, CCAA_NAVARRA DA 35). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a84c67b70625dc70d82a924feea8aa085e769869a2d73508f0a2948997503723`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarrePrimaryResidenceInvestmentDeduction:
  # Disposición transitoria decimoquinta.1: cantidades satisfechas por la adquisición,
  # rehabilitación, ampliación o construcción de la vivienda habitual, o por las obras de
  # adecuación, iniciadas o abonadas antes del 1 de enero de 2013.
  input amounts_paid_in_period content money
  input acquisition_or_works_before_2013 content boolean
  # Disposición transitoria decimoquinta.2: base máxima de 7.000 euros en individual y de 15.000
  # euros en conjunta.
  input joint_filing content boolean
  # Disposiciones adicionales trigésima tercera y trigésima quinta: cinco puntos más (20 %, 23 % y
  # 35 %) para viviendas de precio libre limitado y de protección oficial, solo los diez primeros
  # períodos.
  input price_limited_or_protected_housing content boolean
  input periods_since_first_payment content integer
  input financial_entity_financed_amount content money
  internal deduction_rate content decimal
  internal basis_cap content decimal
  output primary_residence_investment_deduction content money
```
