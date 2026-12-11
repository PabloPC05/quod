> Module CastileLaMancha_assistance_dog_deduction
> Using Fiscal_types

# W2-CM-13 — Deducción por gastos veterinarios y vacunación de perros de asistencia (art. 12 nonies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-13`; artículos: Castilla-La Mancha 12 nonies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `976e70f2d56a3b14079d1f65f4889d3e61598e3c7e21e69188161527d9254548`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileLaManchaAssistanceDogDeduction:
  # Art. 12 nonies.1: el 30 por 100 de las cantidades satisfechas en el período por gastos
  # veterinarios y vacunación derivados de la tenencia de perros de asistencia.
  input veterinary_expenses_paid content money
  # Art. 12 nonies.2: el importe máximo es de 100 euros anuales por contribuyente.
  # Art. 12 nonies.5.d): no se pueden superar los importes previstos en el art. 13.2 (27.000
  # euros en tributación individual y 36.000 en tributación conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal deduction_coefficient content decimal
  output assistance_dog_deduction content money
```
