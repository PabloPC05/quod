> Module Andalucia_housing_deductions
> Using Fiscal_types

# W2-AN-03 — Deducciones por vivienda habitual: inversión (protegida y jóvenes) y alquiler

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-03`; artículos: Andalucía 9, Andalucía 10). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `9a42a0f14067f8b3914c6cc4b78860a68becdd825a5220539b06dc8f013eb32f`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AndaluciaPrimaryResidenceInvestmentDeduction:
  # Art. 9.1: deducción del 6 % de las cantidades satisfechas en el período impositivo
  # por la adquisición o rehabilitación de la vivienda habitual.
  input housing_investment_amounts content money
  # Art. 9.1.a): la vivienda tiene la calificación de protegida conforme a la normativa
  # de la Comunidad Autónoma de Andalucía.
  input protected_housing content boolean
  # Art. 9.1.b) y art. 61.3.ª LIRPF: «menor de 35 años» a la fecha de devengo. En
  # tributación conjunta basta uno de los cónyuges y en las familias monoparentales el
  # padre o la madre (art. 9.1.b), párrafo segundo): el llamador pasa la fecha de
  # nacimiento de quien cumple el requisito.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 9.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal age_requirement_met content boolean
  internal income_limit_met content boolean
  # Art. 9.3: base máxima de 9.040 euros anuales, que es también el límite máximo de la
  # deducción en la redacción estatal vigente a 31 de diciembre de 2012 (art. 68.1
  # LIRPF, instantánea LIRPF_35_2006_PRE2013).
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output primary_residence_investment_deduction content money

declaration scope AndaluciaPrimaryResidenceRentDeduction:
  # Art. 10.1: deducción del 15 % de las cantidades satisfechas en el período por el
  # alquiler de la vivienda habitual, con un límite máximo de 1.200 euros anuales.
  input rent_deduction_base content money
  # Art. 10.1 y art. 61.3.ª LIRPF: menor de 35 años o mayor de 65 años a la fecha de
  # devengo; en tributación conjunta basta uno de los cónyuges o el padre o la madre de
  # la familia monoparental (art. 10.3): el llamador pasa la fecha de nacimiento de quien
  # cumple el requisito.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 10.1: víctima de violencia doméstica (art. 6) o víctima del terrorismo y
  # personas afectadas (art. 7).
  input victim_of_domestic_violence content boolean
  input victim_of_terrorism_or_affected_person content boolean
  # Art. 10.1.b): el contribuyente identifica al arrendador con su NIF en la
  # autoliquidación (hecho acreditado del llamador, ADR 003 §4.2).
  input landlord_tax_identification_number_provided content boolean
  # Art. 10.2: persona con discapacidad; el límite de la deducción pasa a 1.500 euros
  # anuales.
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  # Art. 10.1.a): suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal subjective_requirement_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output primary_residence_rent_deduction content money
```
