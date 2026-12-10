> Module Galicia_care_and_rent_deductions
> Using Fiscal_types

# W2-GA-05 — Deducción por cuidado de hijos menores y deducción por alquiler de vivienda habitual

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-05`; artículos: Galicia 5.Cinco, Galicia 5.Siete). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `da98485406d42a30059639f00a588ab3b0ec02b596f84f5a7bfc22318637fedf`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope GaliciaChildcareDeduction:
  # Art. 5.Cinco: «el 30 % de las cantidades satisfechas en el período, con el límite
  # máximo de 400 euros, y 600 euros si tienen dos o más hijos».
  input childcare_deduction_base content money
  input children_aged_three_or_less content integer
  # Art. 5.Cinco.b) y c): altas en la Seguridad Social de los progenitores y de la
  # persona empleada del hogar.
  input both_parents_registered_in_social_security content boolean
  input household_employee_registered_in_social_security content boolean
  # Art. 5.Cinco.d): «la base imponible total menos los mínimos personal y familiar para
  # efectos del IRPF no exceda 22.000 euros en tributación individual o 31.000 euros en
  # tributación conjunta».
  input tax_base_minus_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 5.Cinco, párrafo final: prorrateo entre los contribuyentes con derecho.
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction content money
  internal coefficient content decimal
  internal sharing_share content decimal
  output childcare_deduction content money

declaration scope GaliciaPrimaryResidenceRentDeduction:
  # Art. 5.Siete: «el 10 %, con un límite de 300 euros por contrato de arrendamiento, que
  # será del 20 % con un límite de 600 euros si tiene dos o más hijos menores de edad».
  input rent_deduction_base content money
  input minor_children_count content integer
  # Art. 5.Siete.a) y del último párrafo: edad «igual o inferior a 35 años» en la fecha
  # de devengo (en tributación conjunta basta uno de los cónyuges).
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 5.Siete.b): «la fecha del contrato de arrendamiento sea posterior al 1 de enero
  # de 2003».
  input lease_contract_date content date
  # Art. 5.Siete.c): depósito de la fianza en el Instituto Gallego de la Vivienda y Suelo
  # o copia compulsada de la denuncia.
  input deposit_or_denunciation_evidence content boolean
  # Art. 5.Siete.d): «la base imponible del período, antes de la aplicación de las
  # reducciones por mínimo personal o familiar, no sea superior a 22.000 euros».
  input tax_base_before_minimum_reductions content money
  # Art. 5.Siete, párrafo quinto: «Las cuantías [...] se duplicarán en el caso de que el
  # arrendatario tenga reconocido un grado de discapacidad igual o superior al 33 %».
  input tenant_disability_level content Fiscal_types.DisabilityLevel
  input filing_mode content Fiscal_types.FilingMode
  # Art. 5.Siete, párrafo sexto: prorrateo por partes iguales entre dos contribuyentes.
  input taxpayers_sharing_deduction content integer
  internal taxpayer_age content integer
  internal maximum_deduction content money
  # Porcentaje, duplicación por discapacidad y prorrateo en un solo coeficiente `decimal`
  # y un solo producto sobre la base (ADR 003 §3.d.1). Duplicar el resultado y duplicar
  # porcentaje y tope dan el mismo importe.
  internal coefficient content decimal
  internal disability_coefficient content decimal
  internal sharing_share content decimal
  output primary_residence_rent_deduction content money
```
