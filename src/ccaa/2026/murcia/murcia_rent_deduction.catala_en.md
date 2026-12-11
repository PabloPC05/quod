> Module Murcia_rent_deduction
> Using Fiscal_types

# W2-MU-04 — Deducción autonómica por arrendamiento de vivienda habitual

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-04`; artículos: Murcia 1.Trece, LIRPF 68.1). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `769a936808c7608c935c33f11572dc2e7dc286385088be137291f0f1a366bbb5`) al implementar el bloque `catala`.

```catala-metadata
declaration scope MurciaPrimaryResidenceRentDeduction:
  # Art. 1.Trece.1: deducción del 10 por 100 de «las cantidades no subvencionadas
  # satisfechas en el ejercicio» por el alquiler de la vivienda habitual, con el límite de
  # 300 euros anuales por contrato de arrendamiento.
  input rent_amounts content money
  # Art. 1.Trece.3.1): cuarenta años o menos a la fecha de devengo, familia con la
  # consideración legal de numerosa o discapacidad reconocida igual o superior al 65 por
  # 100. El llamador entrega la fecha de nacimiento de quien cumple el requisito de edad.
  input taxpayer_birth_date content date
  input accrual_date content date
  input large_family_title content boolean
  input disability_level content Fiscal_types.DisabilityLevel
  # Art. 1.Trece.3.4): «la base imponible general menos el mínimo personal y familiar del
  # contribuyente sea inferior a 40.000 euros, siempre que la base imponible del ahorro no
  # supere los 1.800 euros».
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  # Art. 1.Trece.3.5) y 3.6): no ser titular de más del 50 por 100 de otra vivienda y no
  # tener derecho a deducción alguna por inversión en vivienda habitual (hechos acreditados
  # del llamador; el segundo es la incompatibilidad declarada en el fragmento).
  input owns_over_half_of_another_dwelling content boolean
  input entitled_to_home_investment_deduction content boolean
  # Art. 1.Trece.4: «el importe total [...] se prorrateará por partes iguales en la
  # declaración de cada uno de ellos»; el Manual 2025 precisa que el prorrateo no se hace
  # si el otro arrendatario no puede aplicar la deducción (duda D-8).
  input taxpayers_sharing_deduction content integer
  internal taxpayer_age content integer
  internal subjective_requirement_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output primary_residence_rent_deduction content money
```
