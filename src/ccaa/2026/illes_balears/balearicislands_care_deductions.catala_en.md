> Module BalearicIslands_care_deductions
> Using Fiscal_types

# W2-IB-11 — Deducción por conciliación de descendientes o acogidos menores de seis años y por gastos de mayores de 65 años o personas con discapacidad

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-11`; artículos: Illes Balears 6 bis, Illes Balears 6 quinquies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `8451c749f87489fefb4c5e877930139c1638bd9b7ddc0ed8c24bc28e994bf8b4`) al implementar el bloque `catala`.

```catala-metadata
declaration structure BalearicIslandsCareRecipient:
  data care_expenses content money
  data taxpayers_sharing_deduction content integer

declaration scope BalearicIslandsElderlyOrDisabledCareDeduction:
  # Art. 6 quinquies.1: «la cuantía correspondiente al 40 %, con un límite de 660 euros, de los
  # gastos satisfechos durante el ejercicio por razón de la prestación de los servicios
  # siguientes al contribuyente o a cada uno de los ascendientes del contribuyente mayores en
  # ambos casos de 65 años»: estancias en residencias o centros de día, custodia, comedor y
  # actividades en centros de día y contratación laboral de una persona para cuidar.
  input care_expenses content money
  # El tope de 660 euros es «por cada persona que genere el derecho a la aplicación de la
  # deducción» (Manual de la AEAT) y se aplica por persona de la lista.
  input care_recipients content list of BalearicIslandsCareRecipient
  # Art. 6 quinquies.2.a): límite de renta de 33.000 / 52.800 euros.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deduction_per_recipient content list of decimal
  output elderly_or_disabled_care_deduction content money
```
