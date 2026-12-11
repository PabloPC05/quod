> Module Andalucia_care_deductions
> Using Fiscal_types
> Using Minimo_personal

# W2-AN-08 — Deducciones por asistencia a personas con discapacidad y por ayuda doméstica

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-08`; artículos: Andalucía 18, Andalucía 19). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `bcb1ac3f51650fcf0192cb86c54dd363715ca64951ccb7e085bc5518f57c215a`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AndaluciaDisabledPersonAssistanceDeduction:
  # Arts. 60 y 61 LIRPF y art. 18.1: 100 euros por persona con discapacidad que genere
  # derecho al mínimo por discapacidad de descendientes o ascendientes. Las listas llegan
  # depuradas por Minimo_personal (W1-11).
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  # Art. 18.1, párrafo segundo: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 18.2: reglas de prorrateo, convivencia y demás límites de los arts. 61 y 82
  # LIRPF: número de contribuyentes con derecho.
  input taxpayers_sharing_deduction content integer
  internal disabled_persons_generating_allowance content integer
  internal income_limit_met content boolean
  internal amount_per_disabled_person content money
  internal sharing_share content decimal
  output disabled_person_assistance_deduction content money

declaration scope AndaluciaDependentCareContributionsDeduction:
  # Art. 18.3: 20 % del importe satisfecho a la Seguridad Social en concepto de cuota fija
  # por cuenta del empleador o empleadora, con el límite de 500 euros anuales por
  # contribuyente.
  input social_security_household_employee_contributions content money
  # Art. 18.3: personas con discapacidad que necesitan ayuda de terceras personas y
  # generan derecho al mínimo por gastos de asistencia (art. 60.1, párrafo segundo,
  # LIRPF).
  input disabled_person_requires_third_party_assistance content boolean
  # Art. 18.3, último párrafo: titular del hogar familiar con afiliación en Andalucía al
  # Sistema Especial de Empleados del Hogar (hecho acreditado del llamador).
  input household_family_title_holder_registered_in_andalusia content boolean
  internal coefficient content decimal
  internal maximum_deduction content money
  output dependent_care_contributions_deduction content money

declaration scope AndaluciaHouseholdEmploymentDeduction:
  # Art. 19.1: 20 % del importe satisfecho a la Seguridad Social por la cotización de un
  # empleado o empleada del hogar, con un límite máximo de 500 euros anuales.
  input social_security_household_employee_contributions content money
  # Art. 19.1.a): hijos que den derecho al mínimo por descendientes y rendimientos del
  # trabajo o de actividades económicas del titular y, en su caso, de su cónyuge o pareja
  # (ambos deben percibirlos).
  input children_entitled_to_descendants_allowance content boolean
  input title_holder_work_or_business_income content boolean
  input spouse_or_partner_work_or_business_income content boolean
  # Art. 19.1.b) y art. 61.3.ª LIRPF: edad igual o superior a 75 años del titular o de su
  # cónyuge o pareja a la fecha de devengo.
  input title_holder_birth_date content date
  input spouse_or_partner_birth_date content optional of date
  input accrual_date content date
  # Art. 19.1: titular del hogar familiar con afiliación en Andalucía al Sistema Especial
  # de Empleados del Hogar, y que la vivienda constituya su vivienda habitual.
  input household_family_title_holder_registered_in_andalusia content boolean
  internal title_holder_age content integer
  internal spouse_or_partner_age content optional of integer
  internal work_income_requirement_met content boolean
  internal age_requirement_met content boolean
  internal coefficient content decimal
  internal maximum_deduction content money
  output household_employment_deduction content money
```
