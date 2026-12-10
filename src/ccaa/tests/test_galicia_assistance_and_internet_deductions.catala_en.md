> Using Galicia_assistance_and_internet_deductions
> Using Fiscal_types

# Tests de frontera — W2-GA-06. Deducción por ayuda de terceras personas a mayores con discapacidad y deducción por nuevas tecnologías

Los umbrales en dinero del ticket —22.000, 31.000, 600 y 100 euros— se prueban en `u-0.01`, `u` y
`u+0.01`, y las dos bases de las deducciones en `$0` y `$0.01`. Los topes de 600 y 100 euros cortan
el resultado por arriba, de modo que su `u+0.01` no es alcanzable como importe final: se prueba
sobre el producto sin tope, que el límite devuelve al importe legal (nota 2 del módulo). Los
umbrales que no son importes se prueban como los trata el módulo: los 65 años con fechas de
nacimiento y de devengo de frontera —el día del aniversario, el día anterior y el 29 de febrero de
un año bisiesto— y el 65 % de discapacidad con los tres constructores de
`Fiscal_types.DisabilityLevel`.

Las dos clases de entrada del ticket se cubren así: `boundary_dates`, con devengos y nacimientos en
fin de mes (`|2026-12-31|`, `|2026-06-30|`) y con un nacimiento el 29 de febrero de un año bisiesto
(`|1964-02-29|`) cuyo aniversario se recorta al 28 de febrero; `zero_divisor`, con las dos bases a
`$0`, que es el importe que el llamador puede aportar a cero en un `scope` sin ningún cociente y que
la frontera tiene que dejar en `$0` sin dividir nada.

Los importes esperados están calculados a mano desde los arts. 5.Seis y 5.Ocho del Decreto
Legislativo 1/2011, sin ejecutar el módulo.

## Artículo 5.Seis. Deducción por ayuda de terceras personas

Los casos que no prueban la edad usan un nacimiento que ya cumple los 65 años en el devengo
(`|1950-06-30|` con devengo `|2026-12-31|`) y la base de la deducción en el importe que agota el tope
—6.000 euros al 10 %—, salvo en los casos que prueban el tope o la base imponible.

```catala
#[test]
declaration scope Test_W2GA06_Seis_Tope_Seiscientos_U_Menos:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Tope_Seiscientos_U_Menos:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $5,999.90
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # u-0.01 del tope de 600 euros: el 10 % de 5.999,90 son 599,99, que aún no alcanza el límite.
  assertion result.disabled_senior_assistance_deduction = $599.99
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Tope_Seiscientos_U:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Tope_Seiscientos_U:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # u del tope: el 10 % de 6.000 son exactamente los 600 euros del límite máximo.
  assertion result.disabled_senior_assistance_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Tope_Seiscientos_U_Mas:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Tope_Seiscientos_U_Mas:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.10
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # u+0.01 del tope: el 10 % de 6.000,10 son $600.01 sin tope, y el límite máximo de $600.00 los
  # devuelve al importe legal. El punto u+0.01 de una cuantía fija no es alcanzable como resultado.
  assertion result.disabled_senior_assistance_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Base_Cero:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Base_Cero:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $0
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # Base a 0: el 10 % de nada es nada y el tope no cambia el resultado.
  assertion result.disabled_senior_assistance_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Base_Un_Centimo:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Base_Un_Centimo:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $0.01
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # Un céntimo de base: el 10 % son 0,001 euros, que el único redondeo deja en 0,00.
  assertion result.disabled_senior_assistance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Edad_65_El_Dia_Del_Devengo:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Edad_65_El_Dia_Del_Devengo:
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # u de la edad: «igual o superior a sesenta y cinco años» se cumple el mismo día del
  # aniversario, que además cae en 31 de diciembre (fin de mes).
  assertion result.disabled_senior_assistance_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Edad_64_El_Dia_Anterior:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Edad_64_El_Dia_Anterior:
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # u-1 de la edad: un día antes de cumplir los 65 en el devengo no hay derecho.
  assertion result.disabled_senior_assistance_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Edad_65_Hace_Meses:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Edad_65_Hace_Meses:
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # u+ del lado holgado de la edad: quien ya cumplió los 65 en enero los tiene de sobra en el
  # devengo.
  assertion result.disabled_senior_assistance_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Edad_65_Nacido_En_Anio_Bisiesto:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Edad_65_Nacido_En_Anio_Bisiesto:
  definition result.taxpayer_birth_date equals |1964-02-29|
  definition result.accrual_date equals |2029-02-28|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # Nacido el 29 de febrero: en un año no bisiesto el aniversario se recorta al 28 de febrero
  # (Fiscal_types.CompletedAge, ADR 001), así que el 28 de febrero de 2029 los 65 están cumplidos.
  assertion result.disabled_senior_assistance_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Edad_64_Nacido_En_Anio_Bisiesto:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Edad_64_Nacido_En_Anio_Bisiesto:
  definition result.taxpayer_birth_date equals |1964-02-29|
  definition result.accrual_date equals |2029-02-27|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # El día anterior al aniversario recortado al 28 de febrero los 65 no están cumplidos.
  assertion result.disabled_senior_assistance_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Grado_Entre_Treinta_Y_Tres_Y_Sesenta_Y_Cinco:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Grado_Entre_Treinta_Y_Tres_Y_Sesenta_Y_Cinco:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals Between33And65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # u-1 del grado: un grado del 33 % al 64 % no llega al 65 % que pide el artículo.
  assertion result.disabled_senior_assistance_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Grado_Ninguno:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Grado_Ninguno:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # Sin grado de discapacidad reconocido no concurre el supuesto del párrafo primero.
  assertion result.disabled_senior_assistance_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Sin_Ayuda_Acreditada:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Sin_Ayuda_Acreditada:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # Letra b): sin la necesidad de ayuda de terceras personas no hay deducción.
  assertion result.disabled_senior_assistance_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Usuario_De_Residencia_Publica:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Usuario_De_Residencia_Publica:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals true
  # Letra c): ser usuario de una residencia pública o concertada gallega excluye la deducción.
  assertion result.disabled_senior_assistance_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Base_Imponible_22k_U_Menos_Individual:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Base_Imponible_22k_U_Menos_Individual:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $21,999.99
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # u-0.01 del límite de 22.000 euros en tributación individual.
  assertion result.disabled_senior_assistance_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Base_Imponible_22k_U_Individual:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Base_Imponible_22k_U_Individual:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # u del límite: «no exceda de 22.000 euros» incluye el importe exacto (ADR 003 §1.1).
  assertion result.disabled_senior_assistance_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Base_Imponible_22k_U_Mas_Individual:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Base_Imponible_22k_U_Mas_Individual:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # u+0.01 del límite en tributación individual: un céntimo de más cierra el derecho.
  assertion result.disabled_senior_assistance_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Base_Imponible_22k_Conjunta:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Base_Imponible_22k_Conjunta:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.filing_mode equals Joint
  definition result.public_or_concerted_residence_user equals false
  # En tributación conjunta el límite es 31.000, no 22.000: el importe de 22.000 sigue dentro.
  assertion result.disabled_senior_assistance_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Base_Imponible_31k_U_Menos_Individual:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Base_Imponible_31k_U_Menos_Individual:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $30,999.99
  definition result.filing_mode equals Joint
  definition result.public_or_concerted_residence_user equals false
  # u-0.01 del límite de 31.000 euros en tributación conjunta.
  assertion result.disabled_senior_assistance_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Base_Imponible_31k_U_Conjunta:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Base_Imponible_31k_U_Conjunta:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.00
  definition result.filing_mode equals Joint
  definition result.public_or_concerted_residence_user equals false
  # u del límite de la conjunta: 31.000 euros exactos siguen teniendo derecho.
  assertion result.disabled_senior_assistance_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Base_Imponible_31k_U_Mas_Conjunta:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Base_Imponible_31k_U_Mas_Conjunta:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.01
  definition result.filing_mode equals Joint
  definition result.public_or_concerted_residence_user equals false
  # u+0.01 del límite de la conjunta: un céntimo por encima de 31.000 cierra el derecho.
  assertion result.disabled_senior_assistance_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA06_Seis_Base_Imponible_31k_Individual:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Base_Imponible_31k_Individual:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # La modalidad elige el límite: en individual, 31.000 euros de base exceden los 22.000 que la
  # letra a) permite, aunque ese importe quepa en la conjunta.
  assertion result.disabled_senior_assistance_deduction = $0
```

## Artículo 5.Ocho. Deducción por gastos de nuevas tecnologías

Los casos usan los tres requisitos cumplidos (`contract_subscribed_in_period` y
`line_for_sole_household_use` en `true`, `provider_change_or_previous_lines` en `false`) salvo en el
caso que prueba cada uno.

```catala
#[test]
declaration scope Test_W2GA06_Ocho_Tope_Cien_U_Menos:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_W2GA06_Ocho_Tope_Cien_U_Menos:
  definition result.internet_deduction_base equals $333.30
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  # u-0.01 del tope de 100 euros: el 30 % de 333,30 son 99,99, por debajo del límite.
  assertion result.high_speed_internet_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2GA06_Ocho_Tope_Cien_U:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_W2GA06_Ocho_Tope_Cien_U:
  definition result.internet_deduction_base equals $333.33
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  # u del tope: el 30 % de 333,33 son 99,999 euros, que el único redondeo lleva a los 100 del
  # límite máximo.
  assertion result.high_speed_internet_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2GA06_Ocho_Tope_Cien_U_Mas:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_W2GA06_Ocho_Tope_Cien_U_Mas:
  definition result.internet_deduction_base equals $333.35
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  # u+0.01 del tope: el 30 % de 333,35 son $100.01 sin tope (100,005 euros al céntimo), y el límite
  # máximo de $100.00 los devuelve al importe legal. El punto u+0.01 de una cuantía fija no es
  # alcanzable como resultado.
  assertion result.high_speed_internet_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2GA06_Ocho_Base_Cero:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_W2GA06_Ocho_Base_Cero:
  definition result.internet_deduction_base equals $0
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  # Base a 0: el 30 % de nada es nada.
  assertion result.high_speed_internet_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA06_Ocho_Base_Un_Centimo:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_W2GA06_Ocho_Base_Un_Centimo:
  definition result.internet_deduction_base equals $0.01
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  # Un céntimo de base: el 30 % son 0,003 euros, que el único redondeo deja en 0,00.
  assertion result.high_speed_internet_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA06_Ocho_Contrato_De_Otro_Ejercicio:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_W2GA06_Ocho_Contrato_De_Otro_Ejercicio:
  definition result.internet_deduction_base equals $500.00
  definition result.contract_subscribed_in_period equals false
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  # Letra a): el contrato tiene que suscribirse en el ejercicio en que se aplica la deducción.
  assertion result.high_speed_internet_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA06_Ocho_Linea_Afecta_A_Actividad:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_W2GA06_Ocho_Linea_Afecta_A_Actividad:
  definition result.internet_deduction_base equals $500.00
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals false
  definition result.provider_change_or_previous_lines equals false
  # Letra b): la línea tiene que estar destinada al uso exclusivo del hogar y no vincularse a una
  # actividad empresarial o profesional.
  assertion result.high_speed_internet_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA06_Ocho_Cambio_De_Compania:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_W2GA06_Ocho_Cambio_De_Compania:
  definition result.internet_deduction_base equals $500.00
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals true
  # Letra c): el simple cambio de compañía con contrato anterior en otro ejercicio —o el
  # mantenimiento de otras líneas anteriores— excluye la deducción.
  assertion result.high_speed_internet_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA06_Ocho_Varios_Contratos_Un_Solo_Limite:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_W2GA06_Ocho_Varios_Contratos_Un_Solo_Limite:
  definition result.internet_deduction_base equals $2,000.00
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  # Letra d): el límite de 100 euros es único para todas las cantidades del ejercicio, así que el
  # 30 % de 2.000 euros (600) se corta en 100 y no se aplica contrato a contrato.
  assertion result.high_speed_internet_deduction = $100.00
```

## Saneamiento de la tanda 2B (ADR 003 §4.1) — la base negativa no genera deducción negativa

Los dos artículos cuentan un gasto satisfecho a un tercero y un tope positivo; una base negativa es un
dato fuera de dominio del llamador (ADR 003 §4.4) que no puede ni producir una deducción negativa ni
vencer al tope legal. La cadena `Decimal.min of (tope, base × coeficiente)` se acota por abajo con
`Decimal.max of (0.0, …)`, de modo que el importe que llega a la cuota líquida autonómica nunca es
negativo.

```catala
#[test]
declaration scope Test_W2GA06_Seis_Base_Negativa:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Base_Negativa:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals -$1,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # 10 % de (-1.000) son -100,00: sin el suelo, la deducción restaría 100 euros de la cuota.
  assertion result.disabled_senior_assistance_deduction = $0.00

#[test]
declaration scope Test_W2GA06_Seis_Base_Negativa_Mayor_Que_El_Tope:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_W2GA06_Seis_Base_Negativa_Mayor_Que_El_Tope:
  definition result.taxpayer_birth_date equals |1950-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals -$6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  # El 10 % de (-6.000) son -600,00, el mismo importe que el tope con el signo cambiado:
  # el mínimo sigue siendo negativo y la deducción es 0,00.
  assertion result.disabled_senior_assistance_deduction = $0.00

#[test]
declaration scope Test_W2GA06_Ocho_Base_Negativa:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_W2GA06_Ocho_Base_Negativa:
  definition result.internet_deduction_base equals -$500.00
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  # 30 % de (-500) son -150,00: sin el suelo, la deducción restaría 150 euros de la cuota.
  assertion result.high_speed_internet_deduction = $0.00

#[test]
declaration scope Test_W2GA06_Ocho_Base_Negativa_Casi_El_Tope:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_W2GA06_Ocho_Base_Negativa_Casi_El_Tope:
  definition result.internet_deduction_base equals -$333.33
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  # El 30 % de (-333,33) son -99,999, que redondeado al céntimo es -100,00, el importe del
  # tope con el signo cambiado; la deducción es 0,00.
  assertion result.high_speed_internet_deduction = $0.00
```
