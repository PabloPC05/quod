> Module CastileAndLeon_entrepreneurship_deduction
> Using Fiscal_types

# W2-CL-11 — Deducción para el fomento del emprendimiento: inversión en acciones y participaciones

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-11`; artículos: Castilla y León 8). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `647c53899a05db86fdfcd48dfd047372e074b126e4ac1c071438f06a3fe472bf`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileAndLeonEntrepreneurshipDeduction:
  # Art. 8.1: 20 % de las cantidades invertidas durante el ejercicio en la adquisición de
  # acciones o participaciones como consecuencia de acuerdos de constitución de sociedades o
  # de ampliación del capital en sociedades anónimas, limitadas o laborales que destinen la
  # financiación a proyectos de inversión realizados en Castilla y León.
  input investment_amount content money
  # Art. 8.2: adquisiciones por importe mínimo del 0,5 % y máximo del 45 % del capital de la
  # sociedad, mantenidas en el patrimonio del adquirente al menos tres años. El cumplimiento
  # posterior se acredita por el llamador; su incumplimiento obliga a sumar lo deducido a la
  # cuota líquida autonómica (art. 10.3.d).
  input acquired_capital_percentage content decimal
  input holding_period_years content integer
  # Art. 8.3: inversión máxima computable del proyecto = 100.000 euros por cada incremento de
  # una persona/año en la plantilla global, 50.000 euros por cada contrato con trabajadores
  # autónomos económicamente dependientes y 50.000 euros por cada alta de familiar colaborador.
  input payroll_increment_person_years content decimal
  input dependent_self_employed_contracts content integer
  input family_collaborator_registrations content integer
  # Art. 8.4: también las sociedades cuyo único objeto social sea la aportación de capital a
  # sociedades anónimas, limitadas o laborales con domicilio social y fiscal en Castilla y
  # León, con las condiciones de sus letras a) y b).
  input holding_company_requirements_met content boolean
  # Art. 8.5: certificación expedida por la entidad cuyas acciones o participaciones se hayan
  # adquirido (hecho acreditado del llamador, art. 10.4).
  input entity_certificate_provided content boolean
  internal maximum_computable_investment content money
  internal deductible_investment content money
  internal maximum_deduction content money
  internal coefficient content decimal
  internal requirements_met content boolean
  output entrepreneurship_deduction content money
```
