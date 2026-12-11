> Using CastileAndLeon_childcare_deductions
> Using Fiscal_types

# Tests de frontera — W2-CL-06. Deducción por cuidado de hijos menores: persona empleada del hogar
# y guarderías (Castilla y León 5.1)

Los umbrales del art. 10.1 se prueban en los dos lados de su frontera con el importe que el texto
legal les da: 18.900 euros en tributación individual y 31.500 euros en conjunta, cada uno en
`u - 0.01`, `u` y `u + 0.01`. «Supere» es `>` (ADR 003 §1.1), así que el importe exacto del techo
conserva el derecho y el céntimo siguiente lo pierde; por eso los dos tests del valor exacto esperan
deducción y el del céntimo de más no. La base que se compara es «la base imponible total, menos el
mínimo personal y familiar» (art. 10.1, con las definiciones de los arts. 10.2.h e i): se prueba con
el mínimo a cero y con el mínimo restando de verdad, y con la base del ahorro sumando a la general.

La edad —«hijos … tuvieran menos de 4 años de edad»— y las demás circunstancias personales
(el alta de los progenitores, el alta de la persona empleada del hogar y la inscripción del centro en
el registro de conciliación) las entrega el llamador ya resueltas en datos booleanos (ADR 003 §4.2):
el `scope` recibe el hecho acreditado y no reconstruye la fecha de nacimiento ni el alta. Cada test
deja escrito en su comentario qué lado del umbral de los cuatro años representa el dato que entrega,
de modo que la frontera queda fijada en el contrato aunque el cómputo de la edad no viva aquí.

Los porcentajes del art. 5.1 son el 30 por 100 de la letra a) y el 100 por 100 de la letra b), y se
prueban con un gasto redondo: 1.000 euros dan 300,00 en la letra a) y 1.000,00 en la letra b), que
distingue el 30 del 100 sin ambigüedad. Los importes fijos de 322 y 1.320 euros se prueban en su
valor exacto, en el céntimo de debajo y en el de encima.

Los importes esperados están calculados a mano desde el texto del art. 5.1, sin ejecutar el módulo.
La letra a) multiplica el gasto prorrateado por el 30 por 100, topa en 322 euros y aplica el tope del
gasto efectivo del párrafo último; la letra b) toma el 100 por 100 del gasto prorrateado, le resta el
incremento estatal del art. 81.2 LIRPF, topa en 1.320 euros ya reducido en ese incremento y aplica el
mismo tope del gasto efectivo; las dos cadenas se convierten a `money` una sola vez (ADR 003 §3.d.1).

Las dos clases de entrada del ticket se cubren así: `negative_money`, con un gasto negativo en las
dos letras —el suelo en `$0` de cada magnitud, ADR 003 §4.1, deja la deducción en 0,00— y con un
incremento estatal y unas ayudas públicas negativas, que no amplían el tope legal ni minoran el
gasto; y `zero_divisor`, con `taxpayers_sharing_deduction` en 0 y en negativo, que el
`Integer.max of (n, 1)` lleva al divisor 1 (ADR 003 §4.4).

## Artículo 5.1.a). Persona empleada del hogar

```catala
#[test]
declaration scope Test_W2CL06_1_Renta_Individual_Un_Centimo_Por_Debajo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Renta_Individual_Un_Centimo_Por_Debajo:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  # Frontera de los 18.900 euros del art. 10.1, lado que conserva el derecho: 18.899,99 no
  # «supere» el techo.
  definition result.general_tax_base equals $18,899.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  # 30 por 100 de 1.000,00 son 300,00, por debajo del tope de 322 euros.
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Renta_Individual_En_El_Techo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Renta_Individual_En_El_Techo:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  # Frontera exacta de los 18.900 euros: el techo «no podrá ser superior a» conserva el derecho
  # (ADR 003 §1.1).
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Renta_Individual_Un_Centimo_Por_Encima:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Renta_Individual_Un_Centimo_Por_Encima:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  # 18.900,01 «supere» el techo del art. 10.1 y no hay deducción.
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Renta_Conjunta_Un_Centimo_Por_Debajo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Renta_Conjunta_Un_Centimo_Por_Debajo:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  # Frontera de los 31.500 euros de la tributación conjunta, lado que conserva el derecho.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $21,499.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Renta_Conjunta_En_El_Techo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Renta_Conjunta_En_El_Techo:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  # El techo conjunto exacto —base general 20.000 más base del ahorro 11.500— conserva el derecho.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $11,500.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Renta_Conjunta_Un_Centimo_Por_Encima:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Renta_Conjunta_Un_Centimo_Por_Encima:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  # 31.500,01 supera el techo de la tributación conjunta.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $11,500.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Minimo_Personal_Y_Familiar_Resta:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Minimo_Personal_Y_Familiar_Resta:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  # Art. 10.2.h e i): 30.000,00 de base general menos 11.100,00 de mínimo personal y familiar son
  # exactamente los 18.900 euros del techo, así que el derecho se conserva.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $11,100.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Treinta_Por_Ciento:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Treinta_Por_Ciento:
  definition result.household_employee_expenses equals $500.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  # Art. 5.1.a): el 30 por 100 de 500,00 son 150,00 —no 500,00, que sería el 100 por 100 de la
  # letra b)—.
  assertion result.household_employee_childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Tope_322_Un_Centimo_Por_Debajo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Tope_322_Un_Centimo_Por_Debajo:
  definition result.household_employee_expenses equals $1,073.30
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  # 30 por 100 de 1.073,30 son 321,99: un céntimo por debajo del tope de 322 euros.
  assertion result.household_employee_childcare_deduction = $321.99
```

```catala
#[test]
declaration scope Test_W2CL06_1_Tope_322_En_El_Tope:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Tope_322_En_El_Tope:
  definition result.household_employee_expenses equals $1,073.33
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  # 30 por 100 de 1.073,33 son 321,999 y la conversión única a `money` (ADR 003 §3.d.1) los lleva a
  # 322,00, el tope exacto del art. 5.1.a).
  assertion result.household_employee_childcare_deduction = $322.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Tope_322_Un_Centimo_Por_Encima:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Tope_322_Un_Centimo_Por_Encima:
  definition result.household_employee_expenses equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  # 30 por 100 de 2.000,00 son 600,00, muy por encima del tope: la deducción se queda en 322,00.
  assertion result.household_employee_childcare_deduction = $322.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Gasto_Cero:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Gasto_Cero:
  definition result.household_employee_expenses equals $0.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  # Sin cantidades satisfechas no hay base de la deducción: 0,00.
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Gasto_De_Un_Centimo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Gasto_De_Un_Centimo:
  definition result.household_employee_expenses equals $0.01
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  # El 30 por 100 de 0,01 son 0,003 y la conversión única a céntimos los lleva a 0,00: la
  # deducción no tiene importe inferior al céntimo.
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Gasto_Negativo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Gasto_Negativo:
  # Un gasto negativo está fuera del dominio del llamador (ADR 003 §4.4); el suelo en `$0` (ADR 003
  # §4.1) deja la deducción en 0,00 en lugar de devolver un importe negativo.
  definition result.household_employee_expenses equals -$1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Divisor_Cero:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Divisor_Cero:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  # Cero contribuyentes con derecho es un dato fuera de la precondición (art. 10.3.a) exige «más de
  # un contribuyente»): `Integer.max of (n, 1)` blinda el divisor y la deducción es la íntegra.
  definition result.taxpayers_sharing_deduction equals 0
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Divisor_Negativo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Divisor_Negativo:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  # Un número de contribuyentes negativo también está fuera de dominio: el divisor blindado lo lleva
  # a 1 (ADR 003 §4.4) y la fracción de reparto se queda en 1, dentro de [0, 1] (ADR 003 §3.e.2).
  definition result.taxpayers_sharing_deduction equals -2
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Prorrateo_Dos_Contribuyentes:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Prorrateo_Dos_Contribuyentes:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  # Art. 10.3.a): el gasto se prorratea por partes iguales, 500,00 por declarante, y el 30 por 100
  # son 150,00 para cada uno.
  definition result.taxpayers_sharing_deduction equals 2
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Prorrateo_Redondeo_Unico:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Prorrateo_Redondeo_Unico:
  definition result.household_employee_expenses equals $1,234.57
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  # 1.234,57 ÷ 3 = 411,523333… y el 30 por 100 son 123,45700: el reparto y el porcentaje se
  # arrastran en `decimal` y la conversión a `money` es única (ADR 003 §3.d.1).
  definition result.taxpayers_sharing_deduction equals 3
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $123.46
```

```catala
#[test]
declaration scope Test_W2CL06_1_Tope_Del_Gasto_Efectivo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Tope_Del_Gasto_Efectivo:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 5.1, párrafo último: 300,00 de deducción más 900,00 de subvenciones superan los 1.000,00
  # del gasto efectivo, así que el tope deja la deducción en los 100,00 que faltan.
  definition result.public_subventions_received equals $900.00
  assertion result.household_employee_childcare_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Tope_Del_Gasto_Efectivo_Agotado:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Tope_Del_Gasto_Efectivo_Agotado:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Las subvenciones ya cubren todo el gasto efectivo: no queda cuantía que deducir y el tope deja
  # la deducción en 0,00, nunca en un importe negativo (ADR 003 §4.1).
  definition result.public_subventions_received equals $2,000.00
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Hijo_Que_Cumple_Cuatro_Anos:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Hijo_Que_Cumple_Cuatro_Anos:
  definition result.household_employee_expenses equals $1,000.00
  # Frontera de los cuatro años del art. 5.1.a) de los requisitos, lado que no computa: el hijo
  # cumple 4 años el día anterior a la fecha de devengo, así que ya no es «menor de 4 años».
  definition result.child_under_four_at_accrual_date equals false
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Progenitores_Sin_Alta:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Progenitores_Sin_Alta:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  # Requisito b) del párrafo cuarto: sin alta en la Seguridad Social o Mutualidad no hay derecho.
  definition result.parents_registered_with_social_security equals false
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Empleada_Sin_Alta:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Empleada_Sin_Alta:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  # Requisito c) del párrafo cuarto: la persona empleada del hogar no está dada de alta en el
  # Sistema Especial de Empleados de Hogar.
  definition result.household_employee_registered_with_social_security equals false
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Ayuda_Analoga_Concedida:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Ayuda_Analoga_Concedida:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  # Art. 10.3.c): si se optó por las ayudas de la Junta de Castilla y León de análoga naturaleza y
  # se concedieron, «no se tendrá derecho a la aplicación de estas deducciones».
  definition result.analogous_public_aid_received equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $0.00
```

## Artículo 5.1.b). Escuelas infantiles, centros y guarderías

```catala
#[test]
declaration scope Test_W2CL06_2_Cien_Por_Ciento:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Cien_Por_Ciento:
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  # Art. 5.1.b): «El 100 por 100 de los gastos satisfechos» sin incremento estatal ni ayudas es el
  # gasto íntegro bajo el tope de 1.320 euros: 1.000,00.
  assertion result.nursery_childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Tope_1320_Un_Centimo_Por_Debajo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Tope_1320_Un_Centimo_Por_Debajo:
  definition result.nursery_expenses equals $1,319.99
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  # Un céntimo por debajo del tope del art. 5.1.b) la deducción es el gasto íntegro.
  assertion result.nursery_childcare_deduction = $1,319.99
```

```catala
#[test]
declaration scope Test_W2CL06_2_Tope_1320_En_El_Tope:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Tope_1320_En_El_Tope:
  definition result.nursery_expenses equals $1,320.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  # El tope exacto de 1.320 euros del art. 5.1.b).
  assertion result.nursery_childcare_deduction = $1,320.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Tope_1320_Un_Centimo_Por_Encima:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Tope_1320_Un_Centimo_Por_Encima:
  definition result.nursery_expenses equals $1,320.01
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  # Por encima del tope la deducción no crece: 1.320,00.
  assertion result.nursery_childcare_deduction = $1,320.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Renta_Individual_Un_Centimo_Por_Debajo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Renta_Individual_Un_Centimo_Por_Debajo:
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  # Frontera de los 18.900 euros del art. 10.1, lado que conserva el derecho.
  definition result.general_tax_base equals $18,899.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Renta_Individual_En_El_Techo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Renta_Individual_En_El_Techo:
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  # El techo individual exacto conserva el derecho: base general 18.000 más base del ahorro 900.
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $900.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Renta_Individual_Un_Centimo_Por_Encima:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Renta_Individual_Un_Centimo_Por_Encima:
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  # 18.900,01 supera el techo del art. 10.1 y la deducción es 0,00.
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Renta_Conjunta_Un_Centimo_Por_Debajo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Renta_Conjunta_Un_Centimo_Por_Debajo:
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  # Frontera de los 31.500 euros de la tributación conjunta, lado que conserva el derecho.
  definition result.general_tax_base equals $31,499.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Renta_Conjunta_En_El_Techo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Renta_Conjunta_En_El_Techo:
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  # Techo conjunto exacto con el mínimo personal y familiar restando: 42.400,00 − 10.900,00.
  definition result.general_tax_base equals $42,400.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $10,900.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Renta_Conjunta_Un_Centimo_Por_Encima:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Renta_Conjunta_Un_Centimo_Por_Encima:
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  # 42.400,01 − 10.900,00 = 31.500,01 supera el techo de la tributación conjunta.
  definition result.general_tax_base equals $42,400.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $10,900.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Incremento_Estatal_Minora:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Incremento_Estatal_Minora:
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 5.1, párrafo segundo y art. 81.2 LIRPF: el incremento estatal de 300,00 «minorará la
  # cuantía determinada conforme al párrafo anterior», 1.000,00 − 300,00 = 700,00.
  definition result.state_maternity_increment equals $300.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $700.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Incremento_Estatal_Reduce_El_Tope:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Incremento_Estatal_Reduce_El_Tope:
  definition result.nursery_expenses equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # «El límite de 1.320 euros se verá reducido en la cantidad a que el contribuyente tuviera derecho
  # por la deducción estatal»: 1.320,00 − 300,00 = 1.020,00 y el gasto de 2.000,00 no lo supera en
  # la parte que ya está minorada (2.000,00 − 300,00 = 1.700,00), así que la deducción es 1.020,00.
  definition result.state_maternity_increment equals $300.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $1,020.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Incremento_Estatal_Agota_La_Deduccion:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Incremento_Estatal_Agota_La_Deduccion:
  definition result.nursery_expenses equals $400.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 5.1, párrafo segundo: el incremento estatal (800,00) supera el importe determinado conforme
  # al párrafo anterior (400,00) y la deducción se queda en 0,00, nunca en un importe negativo (ADR
  # 003 §4.1).
  definition result.state_maternity_increment equals $800.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Incremento_Estatal_Negativo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Incremento_Estatal_Negativo:
  definition result.nursery_expenses equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Un incremento estatal negativo es un dato fuera de dominio (ADR 003 §4.4): se acota en `$0` y no
  # amplía el tope legal, que se queda en los 1.320 euros del art. 5.1.b).
  definition result.state_maternity_increment equals -$500.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $1,320.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Tope_Del_Gasto_Efectivo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Tope_Del_Gasto_Efectivo:
  definition result.nursery_expenses equals $1,400.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  # Art. 5.1, párrafo último: la deducción del otro progenitor (100,00) y las ayudas públicas
  # (50,00) se suman a la de este declarante contra el gasto efectivo de 1.400,00, de modo que solo
  # quedan 1.250,00 por debajo del tope de 1.320 euros.
  definition result.other_parent_deduction equals $100.00
  definition result.public_aids_received equals $50.00
  assertion result.nursery_childcare_deduction = $1,250.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Tope_Del_Gasto_Efectivo_Agotado:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Tope_Del_Gasto_Efectivo_Agotado:
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  # Las ayudas públicas percibidas por este concepto ya cubren el gasto efectivo: la deducción se
  # queda en 0,00 (ADR 003 §4.1).
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $1,000.00
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Gasto_Cero:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Gasto_Cero:
  definition result.nursery_expenses equals $0.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  # Sin gastos satisfechos la deducción es 0,00.
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Gasto_De_Un_Centimo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Gasto_De_Un_Centimo:
  definition result.nursery_expenses equals $0.01
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  # El 100 por 100 de 0,01 es 0,01: el primer céntimo de gasto ya genera deducción.
  assertion result.nursery_childcare_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CL06_2_Gasto_Negativo:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Gasto_Negativo:
  # Un gasto negativo está fuera del dominio del llamador (ADR 003 §4.4) y el suelo en `$0` deja la
  # deducción en 0,00 (ADR 003 §4.1).
  definition result.nursery_expenses equals -$1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Divisor_Cero:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Divisor_Cero:
  definition result.nursery_expenses equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  # Divisor cero fuera de la precondición del art. 10.3.a): `Integer.max of (n, 1)` lo blinda y el
  # gasto no se reparte, de modo que la deducción se topa en 1.320,00.
  definition result.taxpayers_sharing_deduction equals 0
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $1,320.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Prorrateo_Dos_Contribuyentes:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Prorrateo_Dos_Contribuyentes:
  definition result.nursery_expenses equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  # Art. 10.3.a): el gasto se prorratea por partes iguales —1.000,00 por declarante— y el 100 por
  # 100 de esa parte es 1.000,00.
  definition result.taxpayers_sharing_deduction equals 2
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Hijo_Que_Cumple_Cuatro_Anos:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Hijo_Que_Cumple_Cuatro_Anos:
  definition result.nursery_expenses equals $1,000.00
  # Frontera de los cuatro años del art. 5.1.a) de los requisitos, lado que no computa: el hijo ya
  # tiene cuatro años a la fecha de devengo.
  definition result.child_under_four_at_accrual_date equals false
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Centro_No_Inscrito:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Centro_No_Inscrito:
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  # Art. 5.1.b): el centro tiene que estar «inscrit[o] en el registro de centros para la
  # conciliación de la vida familiar y laboral».
  definition result.nursery_registered_for_work_life_balance equals false
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_2_Ayuda_Analoga_Concedida:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_2_Ayuda_Analoga_Concedida:
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  # Art. 10.3.c): con las ayudas de análoga naturaleza de la Junta concedidas no hay derecho. El
  # «Bono Concilia» no es de análoga naturaleza y no llega como `true` a esta entrada.
  definition result.analogous_public_aid_received equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0.00
  definition result.other_parent_deduction equals $0.00
  definition result.public_aids_received equals $0.00
  assertion result.nursery_childcare_deduction = $0.00
```

## Art. 10.1 — el techo de la conjunta en una sola base imponible

```catala
#[test]
declaration scope Test_W2CL06_1_Renta_Conjunta_Techo_En_Una_Base:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Renta_Conjunta_Techo_En_Una_Base:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  # u del techo de la tributación conjunta del art. 10.1 con el importe entero en la base general:
  # $31,500.00 exactos menos el mínimo $0.00 siguen sin «superar» el límite, así que el 30 % de
  # 1.000,00 son 300,00.
  definition result.general_tax_base equals $31,500.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_1_Renta_Conjunta_Techo_Mas_Un_Centimo_En_Una_Base:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_1_Renta_Conjunta_Techo_Mas_Un_Centimo_En_Una_Base:
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  # u + 0.01 del techo de la conjunta con el importe entero en la base general: $31,500.01 «supere»
  # el límite del art. 10.1 y la deducción es 0,00.
  definition result.general_tax_base equals $31,500.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0.00
  assertion result.household_employee_childcare_deduction = $0.00
```
