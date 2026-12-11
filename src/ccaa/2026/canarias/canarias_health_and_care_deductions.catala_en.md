> Module Canarias_health_and_care_deductions
> Using Fiscal_types

# W2-CA-17 — Deducciones por gasto de enfermedad, por familiares dependientes con discapacidad y por cuotas de empleados del hogar

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-17`; artículos: Canarias 16 ter, Canarias 16 quater, Canarias 16 quinquies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d5b438711cd0381640ee244fbdd5e525f651d54f443bca81d1f06fb56d9750af`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CanariasIllnessExpenseDeduction:
  # Art. 16 ter.1: el 12 % de los gastos y honorarios profesionales médicos o sanitarios y el
  # 12 % de los gastos en aparatos y complementos que suplan deficiencias físicas.
  input medical_expenses content money
  input medical_devices_expenses content money
  # Art. 16 ter.1, párrafo cuarto: límite anual de 500 euros en tributación individual y 700
  # en conjunta, incrementado en 100 euros en individual si el contribuyente es mayor de 65
  # años o tiene una discapacidad igual o superior al 65 %.
  input taxpayer_completed_age content integer
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input filing_mode content Fiscal_types.FilingMode
  # Art. 16 ter.4: por encima de 46.455 euros en individual o 61.770 en conjunta «el importe
  # de la deducción tendrá un límite anual de 150 euros».
  input general_tax_base content money
  input savings_tax_base content money
  internal income_limit_met content boolean
  internal annual_limit content money
  internal deduction_before_limit content decimal
  output illness_expense_deduction content money

declaration scope CanariasDisabledDependentDeduction:
  # Art. 16 quater.1: 600 euros por cada ascendiente o descendiente con discapacidad igual o
  # superior al 65 % que genere el derecho al mínimo por discapacidad.
  input disabled_dependants_count content integer
  # Art. 16 quater.4: el 20 % de las cuotas a la Seguridad Social de la persona empleada del
  # hogar, con el límite de 500 euros anuales por contribuyente, cuando la persona con
  # discapacidad necesita ayuda de terceras personas y genera el mínimo por ese concepto.
  # El tope es propio de esta deducción y no se comparte con el del art. 16 quinquies.1: las
  # dos son compatibles sobre las mismas cuotas (ADR 006 §3).
  input household_employee_contributions content money
  input disabled_dependant_requires_assistance content boolean
  # Art. 16 quater.2: renta no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal dependants_deduction content decimal
  internal assistance_contributions_deduction content decimal
  output disabled_dependent_deduction content money

declaration scope CanariasHouseholdEmployeeContributionsDeduction:
  # Art. 16 quinquies.1: el 20 % de las cuotas a la Seguridad Social de la persona empleada
  # del hogar, con un máximo de 500 euros anuales con independencia del número de personas
  # contratadas (y, según el Manual de Renta 2025, por contribuyente).
  input household_employee_contributions content money
  # Art. 16 quinquies.2: derecho al mínimo por descendientes con rendimientos del trabajo o
  # de actividades económicas, edad igual o superior a 75 años, o más de 65 años con
  # discapacidad.
  input entitled_to_descendants_allowance content boolean
  input receives_employment_or_business_income content boolean
  input taxpayer_completed_age content integer
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  internal requirements_met content boolean
  internal contributions_deduction content decimal
  output household_employee_contributions_deduction content money
```
