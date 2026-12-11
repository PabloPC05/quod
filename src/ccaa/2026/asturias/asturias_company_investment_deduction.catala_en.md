> Module Asturias_company_investment_deduction
> Using Fiscal_types

# W2-AS-19 — Inversión en acciones y participaciones de nuevas entidades o de reciente creación (art. 14 octodecies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-19`; artículos: Asturias 14 octodecies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `f48cbadc64065973f00ad1e7bbac5d9f895d003b786a16f4f2efe16d6cbecf82`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasCompanyInvestmentDeduction:
  # Art. 14 octodecies.1: 30 por ciento de las cantidades invertidas durante el ejercicio en
  # la adquisición de acciones y participaciones sociales como consecuencia de acuerdos de
  # constitución de sociedades o de ampliación de capital en sociedades anónimas, de
  # responsabilidad limitada y cooperativas, incluidas las sociedades laborales.
  # Art. 14 octodecies.2: el límite de deducción es de 6.000 euros anuales; el Manual
  # práctico de Renta 2025 precisa que en tributación conjunta se aplica a las inversiones de
  # cada uno de los miembros de la unidad familiar que cumplan los requisitos, de modo que no
  # hay prorrateo. Art. 14 octodecies.3: los requisitos de la letra a) —no superar el 40 por
  # ciento del capital—, de la letra b) —mantener la participación tres años— y de la letra
  # c) —domicilio, tamaño, actividad económica y plantilla de la entidad— los acredita el
  # llamador en `company_investment_requirements_met`.
  input investment_amount content money
  input company_investment_requirements_met content boolean
  output company_investment_deduction content money
```
