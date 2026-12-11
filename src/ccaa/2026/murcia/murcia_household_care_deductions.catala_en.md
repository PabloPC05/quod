> Module Murcia_household_care_deductions
> Using Fiscal_types

# W2-MU-12 — Deducción por conciliación: cuidado de descendientes menores y de ascendientes mayores de 65 años

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-12`; artículos: Murcia 1.Once). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7ea9a328d3174d543bd4800cdb605d73f01fc53f3dae5ac2bde32b21cec47f2c`) al implementar el bloque `catala`.

```catala-metadata
declaration scope MurciaChildcareReconciliationDeduction:
  # Art. 1.Once.1: el 20 por 100 «de las cuotas ingresadas por tales cotizaciones con el
  # límite de deducción de 400 euros anuales» del Sistema Especial de Empleados de Hogar,
  # por la contratación de una persona para atender o cuidar a descendientes menores.
  input household_employee_contributions content money
  # Art. 1.Once.2.b): «La cantidad resultante de la suma de la base imponible general y de
  # la base imponible del ahorro no debe superar la cantidad de 34.000 euros, en la unidad
  # familiar». El Manual 2025 lo aplica a las bases de ambos cónyuges o miembros de la
  # pareja (duda D-2), que es la suma que entra.
  input family_unit_tax_bases_sum content money
  # Art. 1.Once.2.a) a d): alta como empleador del hogar familiar, hijo menor de 12 años con
  # derecho al mínimo por descendientes, titular y cónyuge padres de los hijos de la unidad
  # familiar y percepción de rendimientos del trabajo o de actividades económicas.
  input requirements_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output childcare_reconciliation_deduction content money

declaration scope MurciaAscendantCareReconciliationDeduction:
  # Art. 1.Once.3: el 20 por 100 «de las cuotas ingresadas por tales cotizaciones con el
  # límite de deducción de 400 euros anuales» por la contratación de una persona para
  # atender o cuidar a mayores de sesenta y cinco años con derecho al mínimo por
  # ascendientes. El Manual 2025 precisa que solo cuentan «las cotizaciones pagadas a partir
  # del momento en que el ascendiente cumple los 65 años» (duda D-3).
  input household_employee_contributions content money
  # Art. 1.Once.3.b): la suma de las bases imponibles del contribuyente no puede superar
  # 34.000 euros.
  input general_tax_base content money
  input savings_tax_base content money
  # Art. 1.Once.3.a) y c): alta como empleador del hogar familiar y rendimientos del trabajo
  # o de actividades económicas.
  input requirements_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output ascendant_care_reconciliation_deduction content money

declaration scope MurciaHouseholdCareDeductionLimit:
  # Art. 1.Once.4: «Para la aplicación simultánea por un mismo contribuyente de las
  # deducciones previstas en los apartados anteriores se requerirá que se haya contratado a
  # personas distintas para las funciones citadas, con un límite máximo en total en ese caso
  # de 800 euros anuales». Manual 2025: la doble aplicación también procede «por la
  # contratación de una única persona que preste los servicios de cuidado de forma sucesiva,
  # no simultánea».
  input has_contracted_distinct_persons content boolean
  input childcare_reconciliation_deduction content money
  input ascendant_care_reconciliation_deduction content money
  internal combined_deduction content money
  output combined_household_care_deductions content money
```
