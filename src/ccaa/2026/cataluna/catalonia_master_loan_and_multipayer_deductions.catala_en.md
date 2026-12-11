> Module Catalonia_master_loan_and_multipayer_deductions
> Using Fiscal_types

# W2-CT-07 — Deducciones sin porcentaje ni base acotada: intereses de préstamos de máster y doctorado y diferencia de cuotas por más de un pagador (arts. 612-5 y 612-10)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cataluna.json`, ticket `W2-CT-07`; artículos: Cataluña 612-5, Cataluña 612-10). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `623105c68690d69e2469710ce95ef91557ef8e2fb1ac4c5d3f41fccc299cd76d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CataloniaMasterLoanInterestDeduction:
  # Art. 612-5.1 del Decreto Legislativo 1/2024: «Los contribuyentes pueden deducir el
  # importe de los intereses pagados en el periodo impositivo correspondiente a los préstamos
  # concedidos a través de la Agencia de Gestión de Ayudas Universitarias e Investigación
  # para la financiación de estudios de máster y de doctorado». Sin tipo ni tope propio.
  input ageur_loan_interest_paid content money
  output master_loan_interest_deduction content money

declaration scope CataloniaMultiplePayersDeduction:
  # Art. 612-10.1: «una deducción por el importe que resulte de restar de la cuota íntegra
  # autonómica la cuota íntegra estatal, siempre que la diferencia sea positiva».
  input regional_gross_tax content money
  input state_gross_tax content money
  # Art. 612-10.2: «no resulta aplicable a los contribuyentes que se hayan acogido o se
  # puedan acoger al procedimiento especial de retenciones regulado en el artículo 89.A) del
  # Reglamento».
  input special_withholding_procedure_applies content boolean
  internal gross_tax_difference content money
  internal deduction_applies content boolean
  output multiple_payers_deduction content money
```
