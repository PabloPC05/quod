> Module Lgt_prescription_periods

# W6-LGT-05 — Plazos de prescripción: los cuatro años del art. 66 y los diez años del art. 66 bis para comprobar bases y deducciones

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_deuda.json`, ticket `W6-LGT-05`; artículos: LGT 66, LGT 66 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `774a886974af69678f0579ed6ed3d4898bd187cf045edbb4d6357b1d350a190c`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration LgtPrescribedRight:
  # Art. 66: los cuatro derechos que prescriben a los cuatro años.
  -- DetermineTaxDebtByAssessment
  -- EnforcePaymentOfLiquidatedDebt
  -- RequestRefunds
  -- ObtainRefunds

declaration scope LgtPrescriptionPeriod:
  # Art. 66: cuatro años para cada uno de los cuatro derechos.
  input prescribed_right content LgtPrescribedRight
  output prescription_years content integer

declaration scope LgtCompensationCheckPeriod:
  # Arts. 66 bis.1 y 66 bis.2: la prescripción del art. 66 no afecta al derecho a comprobar, salvo
  # las bases o cuotas compensadas y las deducciones aplicadas, que prescriben a los diez años desde
  # el día siguiente al del plazo reglamentario de presentación.
  input compensated_bases_or_applied_deductions_to_check content boolean
  input filing_deadline_date content date
  output check_right_prescription_years content integer
  output check_right_prescription_start_date content date
```
