> Using Galicia_care_and_rent_deductions
> Using Fiscal_types

# Tests de frontera — W2-GA-05. Deducción por cuidado de hijos menores y por alquiler de vivienda habitual

Los umbrales en dinero del ticket —22.000, 31.000, 400, 600 y 300 euros— se prueban en `u-0.01`,
`u` y `u+0.01`, y las dos bases de las deducciones en `$0` y `$0.01`. Los tres topes (400, 600 y
300 euros) cortan el resultado por arriba, de modo que su `u+0.01` no es alcanzable como importe
final: se prueba sobre el producto sin tope, que el límite devuelve al importe legal. Los umbrales
que no son importes se prueban como los trata el módulo: el de 35 años y el contrato posterior al
1 de enero de 2003 con fechas de frontera —incluidos el 31 de diciembre y el mismo día del
devengo—, el 33 % de discapacidad con los dos constructores de `Fiscal_types.DisabilityLevel`
distintos de `None`, y «dos o más hijos» con uno, dos y tres hijos. El requisito de los tres años
del art. 5.Cinco entra ya depurado por el llamador (nota 4 del módulo), así que se ejercita con el
contador de hijos en 0 y en 1.

Las dos clases de entrada del ticket se cubren así: `boundary_dates`, con nacimientos y contratos
en fin de mes y con un 29 de febrero; `zero_divisor`, con `taxpayers_sharing_deduction` a 0 en los
dos `scope`, que es la precondición que el ADR 003 §4.4 deja al llamador y el módulo acota con
`Integer.max`.

Los importes esperados están calculados a mano desde los arts. 5.Cinco y 5.Siete del Decreto
Legislativo 1/2011, sin ejecutar el módulo. El prorrateo se contrasta con el caso que distingue
topar antes de repartir de repartir antes de topar.

## Artículo 5.Cinco. Deducción por cuidado de hijos menores


```catala
#[test]
declaration scope Test_W2GA05_Cinco_Hijos_De_Tres_Anios_Cero:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Hijos_De_Tres_Anios_Cero:
  definition result.childcare_deduction_base equals $1,000
  definition result.children_aged_three_or_less equals 0
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u-1 del contador de hijos de la letra a): sin ningún hijo de tres años o menos no concurre
  # el requisito y no hay deducción.
  assertion result.childcare_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Hijos_De_Tres_Anios_Uno:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Hijos_De_Tres_Anios_Uno:
  definition result.childcare_deduction_base equals $1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u del contador de la letra a): un hijo de tres años o menos abre el derecho. 30 % de 1.000
  # = 300, por debajo del tope de 400.
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Tope_Cuatrocientos_U_Menos:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Tope_Cuatrocientos_U_Menos:
  definition result.childcare_deduction_base equals $1,333.30
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del tope de 400 euros: el 30 % de 1.333,30 son 399,99, que aún no alcanza el tope.
  assertion result.childcare_deduction = $399.99
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Tope_Cuatrocientos_U:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Tope_Cuatrocientos_U:
  definition result.childcare_deduction_base equals $1,333.33
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u del tope de 400 euros: el 30 % de 1.333,33 son 399,999 y el redondeo único de la
  # conversión a `money` deja exactamente el tope.
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Tope_Cuatrocientos_U_Mas:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Tope_Cuatrocientos_U_Mas:
  definition result.childcare_deduction_base equals $1,333.37
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del tope de 400 euros: el producto sin tope sería $400.01 y el tope lo devuelve a
  # 400,00. El resultado no puede pasar el límite legal, así que el punto superior del umbral se
  # prueba sobre el importe sin tope.
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Tope_Cuatrocientos_Base_Alta:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Tope_Cuatrocientos_Base_Alta:
  definition result.childcare_deduction_base equals $2,500
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # El tope de 400 euros con un hijo muerde: el 30 % de 2.500 son 750.
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Dos_Hijos_Tope_Seiscientos_U_Menos:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Dos_Hijos_Tope_Seiscientos_U_Menos:
  definition result.childcare_deduction_base equals $1,999.96
  definition result.children_aged_three_or_less equals 2
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del tope de 600 euros con dos hijos: el 30 % de 1.999,96 son 599,988.
  assertion result.childcare_deduction = $599.99
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Dos_Hijos_Tope_Seiscientos_U:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Dos_Hijos_Tope_Seiscientos_U:
  definition result.childcare_deduction_base equals $2,000
  definition result.children_aged_three_or_less equals 2
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u del tope de 600 euros: dos o más hijos elevan el límite y el 30 % de 2.000 son 600.
  assertion result.childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Dos_Hijos_Tope_Seiscientos_U_Mas:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Dos_Hijos_Tope_Seiscientos_U_Mas:
  definition result.childcare_deduction_base equals $2,000.03
  definition result.children_aged_three_or_less equals 2
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del tope de 600 euros: el producto sin tope sería $600.01 y el tope lo devuelve a
  # 600,00.
  assertion result.childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Base_Imponible_Individual_U_Menos:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Base_Imponible_Individual_U_Menos:
  definition result.childcare_deduction_base equals $1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $21,999.99
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del límite de base imponible en tributación individual (art. 5.Cinco.d).
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Base_Imponible_Individual_U:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Base_Imponible_Individual_U:
  definition result.childcare_deduction_base equals $1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u del límite de base imponible individual: «no exceda 22.000 euros» deja dentro el importe
  # exacto (ADR 003 §1.1).
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Base_Imponible_Individual_U_Mas:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Base_Imponible_Individual_U_Mas:
  definition result.childcare_deduction_base equals $1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del límite de base imponible individual: un céntimo de más y la letra d) no se cumple.
  assertion result.childcare_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Base_Imponible_Conjunta_U_Menos:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Base_Imponible_Conjunta_U_Menos:
  definition result.childcare_deduction_base equals $1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $30,999.99
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del límite de 31.000 euros en tributación conjunta.
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Base_Imponible_Conjunta_U:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Base_Imponible_Conjunta_U:
  definition result.childcare_deduction_base equals $1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # u del límite de base imponible en tributación conjunta.
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Base_Imponible_Conjunta_U_Mas:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Base_Imponible_Conjunta_U_Mas:
  definition result.childcare_deduction_base equals $1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del límite de 31.000 euros: por encima no hay deducción ni en conjunta.
  assertion result.childcare_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Base_Imponible_Conjunta_Sobre_El_Limite_Individual:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Base_Imponible_Conjunta_Sobre_El_Limite_Individual:
  definition result.childcare_deduction_base equals $1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # Los dos límites de la letra d) son distintos: 22.000,01 euros quedan fuera en individual
  # (arriba) y dentro en conjunta.
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Sin_Alta_De_Ambos_Progenitores:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Sin_Alta_De_Ambos_Progenitores:
  definition result.childcare_deduction_base equals $1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals false
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Letra b): si uno de los progenitores no está de alta, no hay deducción.
  assertion result.childcare_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Sin_Alta_De_La_Empleada_Del_Hogar:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Sin_Alta_De_La_Empleada_Del_Hogar:
  definition result.childcare_deduction_base equals $1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals false
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Letra c): los gastos de una persona empleada del hogar sin alta en la Seguridad Social no
  # deducen.
  assertion result.childcare_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Base_De_La_Deduccion_Cero:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Base_De_La_Deduccion_Cero:
  definition result.childcare_deduction_base equals $0
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Punto inferior de la base: sin cantidades satisfechas el 30 % es $0.
  assertion result.childcare_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Base_De_La_Deduccion_Un_Centimo:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Base_De_La_Deduccion_Un_Centimo:
  definition result.childcare_deduction_base equals $0.01
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Un céntimo de base: el 30 % son 0,003 y el redondeo a céntimos deja $0.
  assertion result.childcare_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Prorrateo_Dos_Contribuyentes:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Prorrateo_Dos_Contribuyentes:
  definition result.childcare_deduction_base equals $1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  # Art. 5.Cinco, párrafo final: 300 euros entre dos contribuyentes con derecho.
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Prorrateo_Con_El_Tope_Mordiendo:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Prorrateo_Con_El_Tope_Mordiendo:
  definition result.childcare_deduction_base equals $2,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  # El tope se aplica al importe total antes del prorrateo: 600 euros de porcentaje se cortan en
  # 400 y se reparten en 200 por contribuyente. Aplicar la mitad al porcentaje y topar después
  # daría 300 (nota 2 del módulo).
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Prorrateo_Tres_Contribuyentes:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Prorrateo_Tres_Contribuyentes:
  definition result.childcare_deduction_base equals $2,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  # Reparto entre tres: los 400 euros del tope son 133,333… y el único redondeo de la cadena
  # da 133,33 (ADR 003 §3.d.1).
  assertion result.childcare_deduction = $133.33
```

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Divisor_Cero:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Divisor_Cero:
  definition result.childcare_deduction_base equals $1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  # Clase de entrada `zero_divisor`: el número de contribuyentes con derecho es precondición del
  # llamador (ADR 003 §4.4) y el divisor se acota a 1, así que la deducción no se reparte.
  assertion result.childcare_deduction = $300.00
```

## Artículo 5.Siete. Deducción por alquiler de vivienda habitual


```catala
#[test]
declaration scope Test_W2GA05_Siete_Edad_Treinta_Y_Cuatro:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Edad_Treinta_Y_Cuatro:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u-1 del umbral de 35 años del art. 5.Siete.a).
  assertion result.primary_residence_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Edad_Treinta_Y_Cinco:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Edad_Treinta_Y_Cinco:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u del umbral de edad: «igual o inferior a 35 años» incluye los 35 cumplidos (ADR 003 §1.1).
  assertion result.primary_residence_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Edad_Treinta_Y_Cinco_Cumple_El_Ultimo_Dia:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Edad_Treinta_Y_Cinco_Cumple_El_Ultimo_Dia:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Fecha de frontera: quien cumple 35 años el mismo día del devengo ya los tiene cumplidos
  # (art. 61.3.ª LIRPF y ADR 003 §1.3).
  assertion result.primary_residence_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Edad_Treinta_Y_Seis:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Edad_Treinta_Y_Seis:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u+1 del umbral de edad, con nacimiento en fin de mes: 36 años quedan fuera.
  assertion result.primary_residence_rent_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Edad_Nacido_El_Veintinueve_De_Febrero:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Edad_Nacido_El_Veintinueve_De_Febrero:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Fecha de frontera de `CompletedAge`: el aniversario del 29 de febrero se recorta al 28 en los
  # años no bisiestos y a la fecha de devengo la edad cumplida es 34.
  assertion result.primary_residence_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Contrato_El_Mismo_Uno_De_Enero_De_Dos_Mil_Tres:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Contrato_El_Mismo_Uno_De_Enero_De_Dos_Mil_Tres:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2003-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 5.Siete.b): el contrato tiene que ser «posterior al 1 de enero de 2003», así que el mismo
  # 1 de enero no vale (ADR 003 §1.1: «posterior a» es `>`).
  assertion result.primary_residence_rent_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Contrato_El_Dos_De_Enero_De_Dos_Mil_Tres:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Contrato_El_Dos_De_Enero_De_Dos_Mil_Tres:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2003-01-02|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u+1 día del umbral de la letra b): el día siguiente al límite ya cumple.
  assertion result.primary_residence_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Contrato_El_Treinta_Y_Uno_De_Diciembre_De_Dos_Mil_Dos:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Contrato_El_Treinta_Y_Uno_De_Diciembre_De_Dos_Mil_Dos:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2002-12-31|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u-1 día del umbral de la letra b), con fecha de fin de año.
  assertion result.primary_residence_rent_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Base_Imponible_U_Menos:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Base_Imponible_U_Menos:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $21,999.99
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del límite de base imponible del art. 5.Siete.d).
  assertion result.primary_residence_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Base_Imponible_U:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Base_Imponible_U:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $22,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u del límite de base imponible: «no sea superior a 22.000 euros» incluye el importe exacto
  # (ADR 003 §1.1).
  assertion result.primary_residence_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Base_Imponible_U_Mas:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Base_Imponible_U_Mas:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $22,000.01
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del límite de base imponible: un céntimo de más y no hay deducción. La letra d) no
  # distingue modalidad de tributación (nota 6 del módulo).
  assertion result.primary_residence_rent_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Sin_Deposito_De_La_Fianza:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Sin_Deposito_De_La_Fianza:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals false
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Letra c): sin el depósito de la fianza ni la copia compulsada de la denuncia no hay deducción.
  assertion result.primary_residence_rent_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Tope_Trescientos_U_Menos:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Tope_Trescientos_U_Menos:
  definition result.rent_deduction_base equals $2,999.90
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del tope de 300 euros por contrato de arrendamiento sin hijos menores de edad.
  assertion result.primary_residence_rent_deduction = $299.99
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Tope_Trescientos_U:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Tope_Trescientos_U:
  definition result.rent_deduction_base equals $3,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u del tope de 300 euros: el 10 % de 3.000 son exactamente 300.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Tope_Trescientos_U_Mas:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Tope_Trescientos_U_Mas:
  definition result.rent_deduction_base equals $3,000.10
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del tope de 300 euros: el producto sin tope sería $300.01 y el tope lo devuelve a
  # 300,00. Los topes de los dos artículos cortan por arriba, así que el punto superior del umbral
  # solo se alcanza sin tope.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Tope_Trescientos_Base_Alta:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Tope_Trescientos_Base_Alta:
  definition result.rent_deduction_base equals $4,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # El tope de 300 euros muerde: el 10 % de 4.000 son 400.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Un_Hijo_Menor_No_Eleva_El_Tope:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Un_Hijo_Menor_No_Eleva_El_Tope:
  definition result.rent_deduction_base equals $3,000
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # «Dos o más hijos menores de edad» con un solo hijo se queda en el 10 % y el tope de 300.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Dos_Hijos_Menores_Tope_Seiscientos_U_Menos:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Dos_Hijos_Menores_Tope_Seiscientos_U_Menos:
  definition result.rent_deduction_base equals $2,999.95
  definition result.minor_children_count equals 2
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del tope de 600 euros (20 % con dos o más hijos menores de edad): el 20 % de 2.999,95
  # son 599,99.
  assertion result.primary_residence_rent_deduction = $599.99
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Dos_Hijos_Menores_Tope_Seiscientos_U:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Dos_Hijos_Menores_Tope_Seiscientos_U:
  definition result.rent_deduction_base equals $3,000
  definition result.minor_children_count equals 2
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u del tope de 600 euros con dos hijos menores de edad: el 20 % de 3.000 son 600.
  assertion result.primary_residence_rent_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Dos_Hijos_Menores_Tope_Seiscientos_U_Mas:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Dos_Hijos_Menores_Tope_Seiscientos_U_Mas:
  definition result.rent_deduction_base equals $3,000.05
  definition result.minor_children_count equals 2
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del tope de 600 euros: el producto sin tope sería $600.01 y el tope lo devuelve a
  # 600,00.
  assertion result.primary_residence_rent_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Discapacidad_Entre_Treinta_Y_Tres_Y_Sesenta_Y_Cinco:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Discapacidad_Entre_Treinta_Y_Tres_Y_Sesenta_Y_Cinco:
  definition result.rent_deduction_base equals $1,500
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals Between33And65
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Párrafo quinto: el 33 % de discapacidad duplica las cuantías. Sin discapacidad el 10 % de
  # 1.500 son 150; duplicado, 300.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Discapacidad_Igual_O_Superior_Al_Sesenta_Y_Cinco:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Discapacidad_Igual_O_Superior_Al_Sesenta_Y_Cinco:
  definition result.rent_deduction_base equals $1,500
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals AtLeast65
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # El umbral del 33 % se cumple con los dos grados de `DisabilityLevel` distintos de `None`: el
  # resultado es el mismo que con el tramo intermedio.
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Discapacidad_Con_Dos_Hijos_Menores:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Discapacidad_Con_Dos_Hijos_Menores:
  definition result.rent_deduction_base equals $3,000
  definition result.minor_children_count equals 2
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals Between33And65
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Duplicación de las dos cuantías a la vez: 20 % de 3.000 son 600 y el tope de 600 se duplica a
  # 1.200, así que el resultado es el doble del de arriba.
  assertion result.primary_residence_rent_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Prorrateo_Dos_Contribuyentes:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Prorrateo_Dos_Contribuyentes:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  # Párrafo sexto: 100 euros entre dos contribuyentes con derecho.
  assertion result.primary_residence_rent_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Prorrateo_Con_El_Tope_Mordiendo:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Prorrateo_Con_El_Tope_Mordiendo:
  definition result.rent_deduction_base equals $3,500
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  # El tope de 300 euros por contrato se aplica al importe total y después se reparte: 150 por
  # contribuyente. Repartir antes y topar después daría 175 (nota 2 del módulo).
  assertion result.primary_residence_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Divisor_Cero:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Divisor_Cero:
  definition result.rent_deduction_base equals $1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  # Clase de entrada `zero_divisor`: el número de contribuyentes con derecho se acota a 1 y la
  # deducción no se reparte (ADR 003 §4.4).
  assertion result.primary_residence_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Base_De_La_Deduccion_Cero:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Base_De_La_Deduccion_Cero:
  definition result.rent_deduction_base equals $0
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Punto inferior de la base: sin cantidades satisfechas el 10 % es $0.
  assertion result.primary_residence_rent_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA05_Siete_Base_De_La_Deduccion_Un_Centimo:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Base_De_La_Deduccion_Un_Centimo:
  definition result.rent_deduction_base equals $0.01
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Un céntimo de base: el 10 % son 0,001 y el redondeo a céntimos deja $0.
  assertion result.primary_residence_rent_deduction = $0
```

## Saneamiento de la tanda 2B (ADR 003 §4.1) — la base negativa no genera deducción negativa

Los dos artículos describen un gasto —«las cantidades satisfechas»— y un tope positivo; una base
negativa es un dato fuera de dominio del llamador (ADR 003 §4.4) que no puede ni producir una
deducción negativa ni vencer al tope legal. La cadena `Decimal.min of (tope × parte, base ×
coeficiente × parte)` se acota por abajo con `Decimal.max of (0.0, …)`, de modo que el importe que
llega a la cuota líquida autonómica nunca es negativo.

```catala
#[test]
declaration scope Test_W2GA05_Cinco_Base_Negativa:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Base_Negativa:
  definition result.childcare_deduction_base equals -$1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # 30 % de (-1.000) son -300,00: sin el suelo, la deducción restaría 300 euros de la
  # cuota en lugar de añadir nada.
  assertion result.childcare_deduction = $0.00

#[test]
declaration scope Test_W2GA05_Cinco_Base_Negativa_Dos_Hijos:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Base_Negativa_Dos_Hijos:
  definition result.childcare_deduction_base equals -$2,500
  definition result.children_aged_three_or_less equals 2
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Con dos hijos el tope es 600: una base negativa no puede vencerlo, y la deducción es 0.
  assertion result.childcare_deduction = $0.00

#[test]
declaration scope Test_W2GA05_Cinco_Base_Negativa_Prorrateo_Dos:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_W2GA05_Cinco_Base_Negativa_Prorrateo_Dos:
  definition result.childcare_deduction_base equals -$1,000
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  # El prorrateo no cambia el resultado de una base negativa: la parte del tope sigue
  # siendo 200,00 y el producto de la base es negativo, luego la deducción es 0,00.
  assertion result.childcare_deduction = $0.00

#[test]
declaration scope Test_W2GA05_Siete_Base_Negativa:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Base_Negativa:
  definition result.rent_deduction_base equals -$1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # 10 % de (-1.000) son -100,00 y el tope por contrato es 300: la deducción es 0,00.
  assertion result.primary_residence_rent_deduction = $0.00

#[test]
declaration scope Test_W2GA05_Siete_Base_Negativa_Dos_Hijos:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Base_Negativa_Dos_Hijos:
  definition result.rent_deduction_base equals -$5,000
  definition result.minor_children_count equals 2
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Con dos hijos menores el porcentaje es el 20 % y el tope 600; la base negativa da
  # -1.000,00 y la deducción queda en 0,00 sin vencer el tope.
  assertion result.primary_residence_rent_deduction = $0.00

#[test]
declaration scope Test_W2GA05_Siete_Base_Negativa_Discapacidad_Prorrateo_Dos:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_W2GA05_Siete_Base_Negativa_Discapacidad_Prorrateo_Dos:
  definition result.rent_deduction_base equals -$1,000
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-05-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000
  definition result.tenant_disability_level equals Between33And65
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  # La duplicación del 33 % y el prorrateo entre dos tampoco rescatan el signo: 0,00.
  assertion result.primary_residence_rent_deduction = $0.00
```
