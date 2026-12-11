> Module Murcia_business_investment_deductions
> Using Fiscal_types

# W2-MU-09 — Deducciones por inversión en entidades nuevas, en el segmento de empresas en expansión y en entidades de economía social

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-09`; artículos: Murcia 1.Seis, Murcia 1.Siete, Murcia 1.Veinticuatro). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ae39876653476a78c597c22c345956662979a9d9f484ba8abd47501b34f07a3e`) al implementar el bloque `catala`.

```catala-metadata
declaration scope MurciaNewEntityInvestmentDeduction:
  # Art. 1.Seis.1: «podrán deducir en la cuota íntegra autonómica, y con un límite de 4.000
  # euros, el 20 % de las cantidades invertidas durante el ejercicio en la adquisición de
  # acciones o participaciones sociales» de entidades nuevas o de reciente creación.
  input investment_amount content money
  # Art. 1.Seis.1.a) a f): participación no superior al 40 por 100, domicilio y actividad en
  # la Región de Murcia, plantilla mínima, escritura pública, mantenimiento de tres años y
  # comunicación previa (hechos acreditados del llamador, ADR 003 §4.2).
  input requirements_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output new_entity_investment_deduction content money

declaration scope MurciaMabInvestmentDeduction:
  # Art. 1.Siete.1: «podrán deducir en la cuota íntegra autonómica, y con un límite de
  # 10.000 euros, el 20 % de las cantidades invertidas durante el ejercicio en la
  # adquisición de acciones» del segmento de empresas en expansión del mercado alternativo
  # bursátil.
  input investment_amount content money
  # Art. 1.Siete.2: participación no superior al 10 por 100, mantenimiento de dos años,
  # domicilio en la Región de Murcia, escritura pública y comunicación previa (hechos
  # acreditados del llamador).
  input requirements_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output mab_investment_deduction content money

declaration scope MurciaSocialEconomyInvestmentDeduction:
  # Art. 1.Veinticuatro.1: «una deducción del 20 por 100 de las cantidades invertidas
  # durante el periodo impositivo en las aportaciones realizadas con la finalidad de ser
  # socio en entidades que formen parte de la economía social. El importe máximo de esta
  # deducción será de 4.000 euros».
  input investment_amount content money
  # Art. 1.Veinticuatro.2 a 5: participación no superior al 40 por 100, entidad de la
  # economía social con domicilio en Murcia, plantilla mínima, escritura pública y
  # mantenimiento de cinco años (hechos acreditados del llamador).
  input requirements_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output social_economy_investment_deduction content money
```
