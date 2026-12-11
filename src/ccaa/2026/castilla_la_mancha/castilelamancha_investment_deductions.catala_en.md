> Module CastileLaMancha_investment_deductions
> Using Fiscal_types

# W2-CM-12 — Deducciones por inversión en acciones o participaciones y en entidades de la economía social (arts. 12 sexies y 12 septies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-12`; artículos: Castilla-La Mancha 12 sexies, Castilla-La Mancha 12 septies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `2772721f01aebfaf1389b3feee67093efc16748859bb1fb2c9a21499d9ab102f`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileLaManchaCompanySharesInvestmentDeduction:
  # Art. 12 sexies.1: el 20 por 100 de las cantidades invertidas en la adquisición de acciones o
  # participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de
  # ampliación de capital, con un límite de 4.000 euros anuales (Manual de Renta 2025: «El límite
  # de deducción aplicable es de 4.000 euros anuales por contribuyente»).
  input shares_investment_amounts content money
  # Art. 12 sexies.2: requisitos acreditados: menos del 40 por 100 del capital con el cónyuge y
  # los parientes hasta el tercer grado, mantenimiento de tres años sin funciones ejecutivas,
  # domicilio social y fiscal en Castilla-La Mancha, actividad económica, plantilla mínima en la
  # constitución o incremento en la ampliación y formalización en escritura pública.
  input investment_requirements_met content boolean
  internal maximum_deduction content money
  internal deduction_coefficient content decimal
  output company_shares_investment_deduction content money

declaration scope CastileLaManchaSocialEconomyInvestmentDeduction:
  # Art. 12 septies.1: el 20 por 100 de las aportaciones realizadas con la finalidad de ser socio
  # en entidades de la economía social, con un importe máximo de 4.000 euros.
  input social_economy_investment_amounts content money
  # Art. 12 septies.2.1 a 2.5: requisitos acreditados: participación no superior al 40 por 100 del
  # capital con el cónyuge y parientes hasta el tercer grado, entidad de la economía social de la
  # Ley 5/2011 con domicilio social y fiscal en Castilla-La Mancha, una persona ocupada a jornada
  # completa, escritura pública y mantenimiento de cinco años.
  input investment_requirements_met content boolean
  internal maximum_deduction content money
  internal deduction_coefficient content decimal
  output social_economy_investment_deduction content money
```
