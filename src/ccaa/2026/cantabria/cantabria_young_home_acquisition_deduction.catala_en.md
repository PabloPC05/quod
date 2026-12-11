> Module Cantabria_young_home_acquisition_deduction
> Using Fiscal_types

# W2-CB-10 — Deducciones por adquisición o rehabilitación de vivienda habitual y por depósitos en cuentas para menores de 36 años (art. 2.19)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-10`; artículos: Cantabria 2.19). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `faf14d42d7ab4304d0178521d411b264f6e5e2723d4440efbbb160ed52c11a56`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaYoungHomeAcquisitionDeduction:
  # Art. 2.19.1: «Los contribuyentes menores de treinta y seis años a fecha de devengo del
  # impuesto podrán deducir el 15 % de las cantidades satisfechas en el periodo de que se trate
  # por la adquisición o rehabilitación de la vivienda habitual situada en el territorio de la
  # Comunidad Autónoma de Cantabria [...] La base máxima de esta deducción será de 9.000 euros
  # anuales».
  input acquisition_or_rehabilitation_expenses_paid content money
  input taxpayer_birth_date content date
  # Art. 2.19.1: la edad se mide «a fecha de devengo del impuesto» (art. 61.3.ª LIRPF).
  input accrual_date content date
  # Art. 2.19.1, párrafo final: «Que la base liquidable del periodo, después de las reducciones
  # por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a
  # 31.485 euros en tributación conjunta».
  input taxpayer_income_minus_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal requirements_met content boolean
  internal deduction_before_cap content decimal
  output young_home_acquisition_deduction content money

declaration scope CantabriaYoungHomeDepositDeduction:
  # Art. 2.19.2: «podrán deducir el 15 % de las cantidades que se depositen en cuentas en
  # entidades de crédito que hayan firmado convenio con el Gobierno de la Comunidad Autónoma de
  # Cantabria, siempre que las cantidades que hayan generado el derecho a la deducción se destinen,
  # a la adquisición o rehabilitación de la vivienda habitual. La base máxima de esta deducción
  # será de 6.000 euros anuales».
  input deposits_in_qualifying_accounts content money
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 2.19.2, párrafos quinto y sexto: mismo requisito de base liquidable que el apartado 1, con
  # el límite de diez años desde el devengo para destinar el depósito y la prohibición de deducir
  # dos veces las mismas cantidades, que son del llamador.
  input taxpayer_income_minus_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal requirements_met content boolean
  internal deduction_before_cap content decimal
  output young_home_deposit_deduction content money
```
