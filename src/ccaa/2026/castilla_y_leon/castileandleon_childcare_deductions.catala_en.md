> Module CastileAndLeon_childcare_deductions
> Using Fiscal_types

# W2-CL-06 — Deducción por cuidado de hijos menores: persona empleada del hogar y guarderías

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-06`; artículos: Castilla y León 5.1). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7f17ff81b92352f34b89856e052bf74568adb65ba1b7aa81da1c791cd71d912c`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileAndLeonHouseholdEmployeeChildcareDeduction:
  # Art. 5.1.a): 30 % de las cantidades satisfechas en el período impositivo a la persona
  # empleada del hogar, con el límite máximo de 322 euros.
  input household_employee_expenses content money
  # Art. 5.1, requisitos: hijos menores de cuatro años a la fecha de devengo a los que sea de
  # aplicación el mínimo por descendiente, alta de los progenitores en el régimen
  # correspondiente de la Seguridad Social o Mutualidad y alta de la persona empleada del
  # hogar en el Sistema Especial de Empleados de Hogar. Son hechos acreditados del llamador
  # (art. 10.4).
  input child_under_four_at_accrual_date content boolean
  input parents_registered_with_social_security content boolean
  input household_employee_registered_with_social_security content boolean
  # Art. 10.3.c): no hay derecho a la deducción si se optó por las ayudas de la Junta de
  # Castilla y León de análoga naturaleza y se concedieron. El «Bono Concilia» y las ayudas
  # por reducción de jornada y excedencia no son de naturaleza análoga (Manual de Renta 2025)
  # y no activan esta entrada.
  input analogous_public_aid_received content boolean
  # Art. 10.1: la deducción no se aplica si la base imponible total (general más ahorro,
  # art. 10.2.h) menos el mínimo personal y familiar estatal (art. 10.2.i) supera 18.900
  # euros en tributación individual o 31.500 euros en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 10.3.a) y Manual de Renta 2025: las cantidades satisfechas se prorratean por partes
  # iguales entre los contribuyentes con derecho, respetando en todo caso el límite máximo.
  input taxpayers_sharing_deduction content integer
  # Art. 5.1, párrafo final: la deducción más las subvenciones públicas percibidas por este
  # concepto no puede superar el gasto efectivo del mismo.
  input public_subventions_received content money
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal sharing_share content decimal
  internal prorated_expenses content decimal
  internal maximum_deduction content money
  internal deduction_before_global_cap content money
  internal global_expense_cap content money
  output household_employee_childcare_deduction content money

declaration scope CastileAndLeonNurseryChildcareDeduction:
  # Art. 5.1.b): 100 % de los gastos de preinscripción y matrícula, asistencia en horario
  # general y ampliado y alimentación, producidos por meses completos, en escuelas
  # infantiles, centros y guarderías infantiles de la Comunidad inscritas en el registro de
  # centros para la conciliación de la vida familiar y laboral, con el límite máximo de 1.320
  # euros.
  input nursery_expenses content money
  input child_under_four_at_accrual_date content boolean
  input parents_registered_with_social_security content boolean
  input nursery_registered_for_work_life_balance content boolean
  # Art. 10.3.c): misma salvedad que en la letra a); el «Bono Concilia» es compatible.
  input analogous_public_aid_received content boolean
  # Art. 10.1: límite de renta de la base imponible total menos el mínimo personal y
  # familiar.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 10.3.a) y Manual de Renta 2025: prorrateo de las cantidades satisfechas.
  input taxpayers_sharing_deduction content integer
  # Art. 5.1, párrafo final: el incremento de la deducción estatal por maternidad del
  # art. 81.2 LIRPF minora esta deducción y reduce en la misma cuantía el límite de 1.320
  # euros; la deducción del otro progenitor por el mismo hijo y las ayudas públicas
  # percibidas por este concepto entran en el tope del gasto efectivo.
  input state_maternity_increment content money
  input other_parent_deduction content money
  input public_aids_received content money
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal sharing_share content decimal
  internal prorated_expenses content decimal
  internal maximum_deduction content money
  internal deduction_before_global_cap content money
  internal global_expense_cap content money
  output nursery_childcare_deduction content money
```
