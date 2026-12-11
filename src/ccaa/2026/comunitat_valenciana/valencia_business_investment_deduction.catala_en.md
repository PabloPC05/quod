> Module Valencia_business_investment_deduction
> Using Fiscal_types

# W2-CV-20 — Deducción por inversión en acciones o participaciones de entidades nuevas (art. 4.Uno.z)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-20`; artículos: Valencia 4.Uno.z). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `bbbf0a1a9de08ce97b38c3e31a489ed24edc7b0a88a72f84c26ecc57ab65ae5d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaBusinessInvestmentDeduction:
  # Art. 4.Uno.z).1: «podrán deducir en la cuota íntegra autonómica, y con límite de 6.600 euros,
  # el 30 % de las cantidades invertidas durante el ejercicio en la suscripción y desembolso de
  # acciones o participaciones sociales» en las entidades y con los requisitos del precepto.
  input investment_amount content money
  # Art. 4.Uno.z).2: «podrá incrementarse en un 15 % adicional, con límite de 15.000 euros, cuando
  # ... las entidades receptoras de fondos cumplan alguna de las siguientes condiciones»: ser
  # pyme innovadora o estar participada por universidades u organismos de investigación, tener el
  # domicilio fiscal en municipio en riesgo de despoblamiento o ser Empresa Emergente.
  input additional_increment_conditions_met content boolean
  # «del que se excluirá la parte de la adquisición financiada con subvenciones o ayudas públicas»
  # y, en general, la inversión no puede estar subvencionada.
  input public_subsidy_amount content money
  internal deductible_investment content money
  internal base_deduction content decimal
  internal additional_deduction content decimal
  output business_investment_deduction content money
```
