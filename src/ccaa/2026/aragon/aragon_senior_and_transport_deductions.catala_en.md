> Module Aragon_senior_and_transport_deductions
> Using Fiscal_types

# W2-AR-10 — Deducción para mayores de 70 años y deducción por adquisición de abonos de transporte público

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-10`; artículos: Aragón 110-14, Aragón 110-20). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `70dc0e540abc40c214e540c02b64d8fddaa72870633ac2ac05a30591f9f8cb33`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AragonOver70Deduction:
  # Art. 110-14.1: 75 euros para el contribuyente de 70 o más años con rendimientos integrables
  # en la base imponible general que no procedan exclusivamente del capital.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 110-14.1.a): hecho ya calificado por el llamador (Manual: algún rendimiento del trabajo
  # y/o de actividades económicas; las ganancias patrimoniales no derivadas de transmisión se
  # consideran rentas del capital).
  input obtains_employment_or_business_income content boolean
  # Art. 110-14.1.b): suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal income_limit_met content boolean
  output over_70_deduction content money

declaration scope AragonTransportPassDeduction:
  # Art. 110-20: importe de los gastos de abonos de transporte público unipersonales y nominales,
  # con el límite de 50 euros.
  input transport_pass_expenses content money
  # Art. 110-20, párrafo segundo: la deducción solo se aplica una vez en vigor el reglamento que
  # fije las condiciones de su acceso, control y comprobación. Es un dato del llamador: el
  # Manual de Renta 2025 no la incluye entre las deducciones de Aragón.
  input deduction_in_force content boolean
  internal maximum_deduction content money
  output transport_pass_deduction content money
```
