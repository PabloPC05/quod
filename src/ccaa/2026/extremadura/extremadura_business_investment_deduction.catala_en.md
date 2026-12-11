> Module Extremadura_business_investment_deduction

# W2-EX-08 — Deducción por inversión en la adquisición de acciones y participaciones sociales

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-08`; artículos: Extremadura 11). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `758a807661a23615cbc567566e4ec492994774c800d1de2686fb61205ba8fed2`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraCompanyInvestmentDeduction:
  # Art. 11.1: 20 % de las cantidades invertidas en el ejercicio en la adquisición de acciones o
  # participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de
  # ampliación de capital. Párrafo segundo: el límite de deducción aplicable será de 4.000 euros
  # anuales.
  input investment_amounts content money
  # Art. 11.2 a) a d): participación no superior al 40 % del capital o de los derechos de voto,
  # mantenimiento durante tres años sin funciones ejecutivas ni de dirección, domicilio social y
  # fiscal y actividad económica en Extremadura con la plantilla exigida y escritura pública.
  input requirements_met content boolean
  internal coefficient content decimal
  internal maximum_deduction content money
  output company_investment_deduction content money
```
