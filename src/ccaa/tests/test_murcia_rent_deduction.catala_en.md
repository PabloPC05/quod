> Using Murcia_rent_deduction
> Using Fiscal_types

# Tests de frontera — W2-MU-04. Deducción por arrendamiento de vivienda habitual

Los umbrales en dinero del ticket —40.000, 1.800 y 300 euros— se prueban en `u-0.01`, `u` y
`u+0.01`, y la base de la deducción en `$0` y `$0.01`. El tope de 300 euros corta el resultado por
arriba, de modo que su `u+0.01` no es alcanzable como importe final: se prueba sobre el producto sin
tope y el límite lo devuelve al importe legal. Los umbrales que no son importes se prueban como los
trata el módulo: el de 40 años con nacimientos en 39, 40 y 41 años cumplidos a la fecha de devengo
—incluido el aniversario que cae el mismo día del devengo— y el 65 % de discapacidad con los tres
constructores de `Fiscal_types.DisabilityLevel`, para comprobar que el grado entre el 33 % y el 65 %
no abre el requisito.

La clase de entrada `negative_money` del ticket se cubre con una base negativa del llamador, que el
módulo acota en `$0.00` (ADR 003 §4.1). El prorrateo del apartado 4 se contrasta con el caso que
distingue topar antes de repartir de repartir antes de topar, y el divisor cero se fija con
`taxpayers_sharing_deduction` a 0, que es la precondición que el ADR 003 §4.4 deja al llamador y el
módulo acota con `Integer.max`.

Los importes esperados están calculados a mano desde el art. 1.Trece del Decreto Legislativo 1/2010
de la Región de Murcia, sin ejecutar el módulo.

```catala
#[test]
declaration scope Test_W2MU04_Base_Cero:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Base_Cero:
  definition result.rent_amounts equals $0
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # $0 de la base de la deducción: sin cantidades satisfechas el 10 % es 0 y no hay
  # deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU04_Base_Un_Centimo:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Base_Un_Centimo:
  definition result.rent_amounts equals $0.01
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # $0.01 de la base: el 10 % son 0,001 euros y el redondeo único al céntimo deja 0,00.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU04_Tope_Trescientos_U_Menos:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Tope_Trescientos_U_Menos:
  definition result.rent_amounts equals $2,999.90
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del tope de 300 euros: el 10 % de 2.999,90 son 299,99, que aún no alcanza el
  # límite por contrato.
  assertion result.primary_residence_rent_deduction = $299.99
```

```catala
#[test]
declaration scope Test_W2MU04_Tope_Trescientos_U:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Tope_Trescientos_U:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # u del tope: el 10 % de 3.000,00 son exactamente los 300 euros del límite por contrato.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU04_Tope_Trescientos_U_Mas:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Tope_Trescientos_U_Mas:
  definition result.rent_amounts equals $3,000.01
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del tope: el 10 % de 3.000,01 son 300,001 y el límite por contrato devuelve el
  # importe a 300,00, que es el máximo legal.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU04_Frontera_Tope_Trescientos_U_Mas:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Frontera_Tope_Trescientos_U_Mas:
  definition result.rent_amounts equals $3,000.10
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # El 10 % de 3.000,10 son exactamente 300,01 euros, el céntimo siguiente al límite por
  # contrato: el importe no alcanza nunca ese céntimo porque el tope de 300 euros lo deja en
  # el máximo legal.
  assertion result.primary_residence_rent_deduction < $300.01
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU04_Tope_Trescientos_Base_Alta:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Tope_Trescientos_Base_Alta:
  definition result.rent_amounts equals $5,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # El tope corta por arriba: el 10 % de 5.000,00 serían 500,00 y la deducción son 300,00.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU04_Base_General_Cuarenta_Mil_U_Menos:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Base_General_Cuarenta_Mil_U_Menos:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del umbral de 40.000 euros del 3.4): la base imponible general menos el mínimo
  # personal y familiar es 39.999,99, inferior al umbral, y el requisito se cumple.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU04_Base_General_Cuarenta_Mil_U:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Base_General_Cuarenta_Mil_U:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $40,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # u del umbral: «sea inferior a 40.000 euros» excluye el valor exacto, así que con
  # 40.000,00 no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU04_Base_General_Cuarenta_Mil_U_Mas:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Base_General_Cuarenta_Mil_U_Mas:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del umbral: 40.000,01 tampoco es inferior a 40.000 y no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU04_Base_General_Menos_Minimo:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Base_General_Menos_Minimo:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $45,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,000.01
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # El umbral se compara con la base imponible general MENOS el mínimo personal y familiar:
  # 45.000,00 - 5.000,01 = 39.999,99 y el requisito se cumple aunque la base sola supere los
  # 40.000 euros.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU04_Base_General_Menos_Minimo_U:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Base_General_Menos_Minimo_U:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,000.01
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # La misma resta en el valor exacto del umbral: 45.000,01 - 5.000,01 = 40.000,00, que no
  # es inferior a 40.000 y deja la deducción en cero.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU04_Base_Ahorro_Mil_Ochocientos_U_Menos:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Base_Ahorro_Mil_Ochocientos_U_Menos:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $1,799.99
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del umbral de 1.800 euros del 3.4): la base imponible del ahorro no lo supera.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU04_Base_Ahorro_Mil_Ochocientos_U:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Base_Ahorro_Mil_Ochocientos_U:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $1,800
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # u del umbral del ahorro: «no supere los 1.800 euros» incluye el valor exacto.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU04_Base_Ahorro_Mil_Ochocientos_U_Mas:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Base_Ahorro_Mil_Ochocientos_U_Mas:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $1,800.01
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del umbral del ahorro: 1.800,01 sí supera el límite del 3.4) y no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU04_Edad_Cuarenta_U_Menos:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Edad_Cuarenta_U_Menos:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1987-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # u-1 del requisito de edad del 3.1).a): 39 años a la fecha de devengo, dentro de
  # «cuarenta años o menos».
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU04_Edad_Cuarenta_U:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Edad_Cuarenta_U:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # u del requisito de edad: cumple los cuarenta justo el día del devengo, así que el
  # aniversario entra y el requisito se cumple.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU04_Edad_Cuarenta_U_Mas:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Edad_Cuarenta_U_Mas:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1985-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # u+1 del requisito de edad: 41 años a la fecha de devengo, sin familia numerosa ni
  # discapacidad, dejan la deducción en cero.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU04_Familia_Numerosa_Con_Cuarenta_Un_Anios:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Familia_Numerosa_Con_Cuarenta_Un_Anios:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1985-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals true
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # El 3.1) es una disyunción: con 41 años, el título de familia numerosa abre por sí solo
  # el derecho a la deducción.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU04_Discapacidad_Sesenta_Y_Cinco:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Discapacidad_Sesenta_Y_Cinco:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1985-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals AtLeast65
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # «Discapacidad con un grado reconocido igual o superior al 65 %»: el grado reconocido del
  # 65 % o más abre el derecho aunque la edad no lo haga.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU04_Discapacidad_Treinta_Y_Tres:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Discapacidad_Treinta_Y_Tres:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1985-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals Between33And65
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Un grado reconocido entre el 33 % y el 65 % no alcanza el umbral del 3.1).c): con 41
  # años y sin otro título no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU04_Titularidad_Otra_Vivienda:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Titularidad_Otra_Vivienda:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals true
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Requisito 3.5): ser titular de más del 50 % de otra vivienda excluye la deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU04_Incompatibilidad_Inversion_Vivienda:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Incompatibilidad_Inversion_Vivienda:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals true
  definition result.taxpayers_sharing_deduction equals 1
  # Requisito 3.6): tener derecho a alguna deducción por inversión en vivienda habitual en
  # el mismo período impositivo excluye la deducción del art. 1.Trece.
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU04_Prorrateo_Dos_Contribuyentes:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Prorrateo_Dos_Contribuyentes:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 2
  # Apartado 4: el importe total de 300,00 se prorratea por partes iguales entre dos
  # contribuyentes con derecho.
  assertion result.primary_residence_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2MU04_Prorrateo_Tres_Contribuyentes:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Prorrateo_Tres_Contribuyentes:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 3
  # Apartado 4 con tres contribuyentes con derecho: 300,00 / 3 = 100,00.
  assertion result.primary_residence_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2MU04_Prorrateo_Tope_Antes_De_Repartir:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Prorrateo_Tope_Antes_De_Repartir:
  definition result.rent_amounts equals $5,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 2
  # El tope se aplica al importe total antes de repartirlo: el 10 % de 5.000,00 son 500,00,
  # el límite por contrato los deja en 300,00 y cada uno de los dos contribuyentes deduce
  # 150,00 (repartir antes de topar daría 250,00 por cabeza).
  assertion result.primary_residence_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2MU04_Prorrateo_Divisor_Cero:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Prorrateo_Divisor_Cero:
  definition result.rent_amounts equals $3,000
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 0
  # El número de contribuyentes con derecho es precondición del llamador (nota 7): el
  # divisor se acota con Integer.max a 1 y el dato fuera de dominio no divide por cero.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU04_Importe_Negativo:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_W2MU04_Importe_Negativo:
  definition result.rent_amounts equals -$1,000.00
  definition result.taxpayer_birth_date equals |1996-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Una base negativa del llamador no puede producir una deducción negativa: la cadena se
  # acota en 0,00 (ADR 003 §4.1).
  assertion result.primary_residence_rent_deduction = $0.00
```

