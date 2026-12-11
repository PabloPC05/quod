> Module Cantabria_household_employee_deduction
> Using Fiscal_types

# W2-CB-08 — Deducción por ayuda doméstica: cotización al Sistema Especial para Empleados de Hogar (art. 2.14)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-08`; artículos: Cantabria 2.14). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `5a201c11025613ac54abe9139765f1e12e0101de7ef9649b38d202573843ccfc`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaHouseholdEmployeeDeduction:
  # Art. 2.14: «El contribuyente podrá deducirse el 20 % del importe satisfecho en el período
  # impositivo por cuenta del empleador o empleadora a la Seguridad Social correspondiente a la
  # cotización anual de un empleado o empleada del hogar familiar, con un límite de 300 euros».
  input household_employee_social_security_contributions content money
  # Art. 2.14, párrafos a) a c): uno de los tres supuestos del precepto (hijos menores de edad con
  # rentas del trabajo o de actividades económicas de los dos miembros, familia monoparental con
  # rentas del progenitor, o persona del hogar con discapacidad igual o superior al 65 %) y
  # afiliación en Cantabria al Sistema Especial para Empleados de Hogar, acreditados.
  input requirements_met content boolean
  # Art. 2.14 y Manual 2025: «se prorrateará por mitades la suma de los pagos realizados por ambos
  # y el límite de 300 euros anuales». Fracción acotada en [0, 1].
  input prorated_share content decimal
  internal deduction_before_cap content decimal
  internal deduction_amount content decimal
  output household_employee_deduction content money
```
