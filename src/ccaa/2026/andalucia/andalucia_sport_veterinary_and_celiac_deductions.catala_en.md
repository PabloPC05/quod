> Module Andalucia_sport_veterinary_and_celiac_deductions
> Using Fiscal_types

# W2-AN-11 — Deducciones por ejercicio físico, gastos veterinarios y enfermedad celíaca

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-11`; artículos: Andalucía 22 bis, Andalucía 22 ter, Andalucía 22 quater). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `37e27e37f3745be38f3d0164ed30b7d58e7359ffe11ee0ee3b27ef8ca943e4e5`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AndaluciaSportAndPhysicalActivityDeduction:
  # Art. 22 bis.1: 15 % de las cantidades satisfechas en el período en concepto de cuotas
  # de pertenencia o adhesión a gimnasios, centros deportivos, clubes deportivos,
  # federaciones deportivas y secciones deportivas o de recreación deportiva.
  input sport_activity_fees content money
  # Art. 22 bis.2 y 22 bis.3: el importe máximo de la deducción es de 100 euros anuales
  # por contribuyente, que la aplica en función de las cantidades que ha abonado.
  internal coefficient content decimal
  internal maximum_deduction content money
  output sport_and_physical_activity_deduction content money

declaration scope AndaluciaVeterinaryExpensesDeduction:
  # Art. 22 ter.1 y 22 ter.2: 30 % de los gastos veterinarios derivados de la adquisición
  # de animales de compañía o de la tenencia de perros de asistencia, con un importe
  # máximo de 100 euros anuales por contribuyente.
  input veterinary_expenses content money
  # Art. 22 ter.2: los gastos solo son deducibles durante el año siguiente a la fecha de
  # adquisición del animal, durante los tres años siguientes si se adquirió por adopción
  # y durante todo el período de tenencia si es un perro de asistencia.
  input animal_acquisition_or_adoption_date content date
  input animal_adopted content boolean
  input assistance_dog content boolean
  input accrual_date content date
  # Art. 22 ter.5.c): suma de la base imponible general y de la del ahorro del
  # contribuyente.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 22 ter.6: la deducción solo es aplicable a las adquisiciones formalizadas a
  # partir del 1 de enero de 2025, salvo los perros de asistencia.
  internal qualifying_expense_period_met content boolean
  internal income_limit_met content boolean
  internal coefficient content decimal
  internal maximum_deduction content money
  output veterinary_expenses_deduction content money

declaration scope AndaluciaCeliacDiseaseFamilyDeduction:
  # Art. 22 quater.1: 100 euros por cada persona integrante del núcleo familiar que tenga
  # enfermedad celíaca diagnosticada. Art. 22 quater.2: el núcleo familiar son el
  # contribuyente, su cónyuge o pareja y las personas que le den derecho al mínimo por
  # ascendientes o descendientes.
  input celiac_family_members_count content integer
  # Art. 22 quater.3: cuando dos o más contribuyentes tengan derecho por razón de una
  # misma persona, el importe se distribuye por partes iguales.
  input taxpayers_sharing_deduction content integer
  internal amount_per_member content money
  internal sharing_share content decimal
  output celiac_disease_family_deduction content money
```
