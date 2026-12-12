> Using Valencia_home_acquisition_deductions
> Using Fiscal_types

# Tests de frontera — W2-CV-10. Deducciones por adquisición y rehabilitación de la vivienda habitual: jóvenes, personas con discapacidad y ayudas públicas (art. 4.Uno.k, l, m de la Ley 13/1997)

Los cuatro umbrales del ticket se prueban en sus dos lados. La **edad de 35 años** de la letra k) se
prueba en 34, 35 y 36 años cumplidos a la fecha de devengo, porque el dato congelado es un entero de
años: «igual o inferior a 35» incluye el 35 (ADR 003 §1.1) y el 36 lo deja fuera. Los grados de
**65 % y 33 %** de la letra l) no tienen céntimos intermedios —`Fiscal_types.DisabilityLevel` es una
enumeración de tres constructores, así que la granularidad de la frontera es el constructor mismo—:
`AtLeast65` es el 65 %, `Between33And65` el tramo del 33 % al 64 % y `None` la ausencia de grado, y
se prueban los tres. El tramo del 33 % se prueba además con el booleano
`permanent_intellectual_or_mental_disability` en sus dos posiciones: desde el ADR 009 §9 ese tramo
solo devenga con el grado «intelectual o mental reconocido de manera permanente», mientras que el
del 65 % no mira la naturaleza del grado (ADR 005 §19). El **5 %** de las dos letras se prueba en el
céntimo que hace cambiar el
redondeo, igual que en los demás módulos valencianos: `$0.10` compone 0,005 y `money` redondea
alejándose de cero, de modo que da `$0.01`, mientras que `$0.09` compone 0,0045 y da `$0.00`; con
`$1,234.56` la cadena compuesta en `decimal` y una sola conversión a `money` da `$61.73` (ADR 003
§3.d.1). La **cuantía fija de 112 euros** de la letra m) se prueba además en `$111.99`, `$112.00` y
`$112.01` como literales `money`, que es la frontera del importe declarado por el backlog: los tres
dan la misma deducción de `$112.00` porque la cuantía fija no depende de la cuantía de la ayuda. El
**art. 4.Dos** alcanza a la letra m) por su enumeración —«las letras j, k, l, m y o»—, así que la
atestación de incremento del patrimonio se prueba en las dos ramas de la letra, con la cuantía fija
y con el tipo medio (ADR 009 §9). El
`$0` se prueba en `$0.00` y en `$0.01` en las tres letras.

Las clases de entrada declaradas por el ticket son `negative_money` y `zero_divisor`. La primera se
cubre con cantidades satisfechas y con ayudas públicas de `-$1,000.00`: el producto sería negativo y
la salida se acota en `$0`, porque una deducción en cuota es una minoración y su importe nunca es
negativo (ADR 003 §4.1). La segunda se cubre con `imputation_years` a `0`: el divisor se blinda con
`Integer.max of (imputation_years, 1)` y el reparto de los 112 euros queda en un solo ejercicio
(ADR 003 §4.4). El ticket no declara `empty_and_singleton_list` ni `boundary_dates`, y el módulo no
recorre listas ni recibe fechas.

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

## 1. Art. 4.Uno.k) — la edad de 35 años a la fecha de devengo

```catala
#[test]
declaration scope Test_W2CV10_Coder_Joven_34_Anios:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction

scope Test_W2CV10_Coder_Joven_34_Anios:
  # Frontera inferior del umbral de edad: 34 años cumplidos están por debajo de los 35 y la
  # deducción se devenga en su importe completo: 5 % × 20.000,00 = 1.000,00.
  definition result.taxpayer_age equals 34
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Joven_35_Anios_Exactos:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction

scope Test_W2CV10_Coder_Joven_35_Anios_Exactos:
  # El umbral exacto: «edad igual o inferior a 35 años» incluye los 35 cumplidos (ADR 003 §1.1).
  definition result.taxpayer_age equals 35
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Joven_36_Anios:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction

scope Test_W2CV10_Coder_Joven_36_Anios:
  # Frontera superior del umbral de edad: con 36 años cumplidos el contribuyente ya no es «de edad
  # igual o inferior a 35 años» y no hay deducción.
  definition result.taxpayer_age equals 36
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0
```

## 2. Art. 4.Uno.k) — el límite de base liquidable, el patrimonio y el coeficiente

```catala
#[test]
declaration scope Test_W2CV10_Coder_Joven_Sin_Limite_De_Base:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction

scope Test_W2CV10_Coder_Joven_Sin_Limite_De_Base:
  # Párrafo segundo de la letra: si la suma de las dos bases liquidables supera los límites del
  # párrafo primero del apartado Cuatro, la deducción no se practica aunque se cumpla la edad.
  definition result.taxpayer_age equals 35
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Joven_Sin_Patrimonio_Suficiente:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction

scope Test_W2CV10_Coder_Joven_Sin_Patrimonio_Suficiente:
  # Art. 4.Dos: la letra k) exige que el patrimonio comprobado crezca, al menos, en la cuantía de
  # las inversiones realizadas. Sin esa atestación del llamador no hay deducción.
  definition result.taxpayer_age equals 35
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals false
  assertion result.young_first_home_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Joven_Coeficiente_Medio:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction

scope Test_W2CV10_Coder_Joven_Coeficiente_Medio:
  # Art. 4.Cinco.1: la letra k) es de cuantía fija y el coeficiente multiplica el importe de la
  # deducción (ADR 005 §12), no un límite en euros que la letra no tiene: 5 % × 20.000,00 × 0,5.
  definition result.taxpayer_age equals 35
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $500.00
```

## 3. Art. 4.Uno.k) — el 5 %, el redondeo único y el suelo en `$0`

```catala
#[test]
declaration scope Test_W2CV10_Coder_Joven_Cinco_Por_Ciento_Redondeo_Unico:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction

scope Test_W2CV10_Coder_Joven_Cinco_Por_Ciento_Redondeo_Unico:
  # 5 % × 1.234,56 = 61,728, que redondeado una sola vez al céntimo es 61,73 (ADR 003 §3.d.1).
  definition result.taxpayer_age equals 35
  definition result.acquisition_amount_excluding_interest equals $1,234.56
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $61.73
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Joven_Medio_Centimo_Al_Alza:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction

scope Test_W2CV10_Coder_Joven_Medio_Centimo_Al_Alza:
  # 5 % × 0,10 = 0,005, exactamente medio céntimo: `money` redondea alejándose de cero y da 0,01.
  definition result.taxpayer_age equals 35
  definition result.acquisition_amount_excluding_interest equals $0.10
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Joven_Base_Cero:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction

scope Test_W2CV10_Coder_Joven_Base_Cero:
  # `$0` de cantidades satisfechas: la deducción es `$0`.
  definition result.taxpayer_age equals 35
  definition result.acquisition_amount_excluding_interest equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Joven_Base_Un_Centimo:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction

scope Test_W2CV10_Coder_Joven_Base_Un_Centimo:
  # `$0.01` de cantidades satisfechas: 5 % × 0,01 = 0,0005, que no llega al céntimo y da 0,00.
  definition result.taxpayer_age equals 35
  definition result.acquisition_amount_excluding_interest equals $0.01
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Joven_Cantidades_Negativas:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction

scope Test_W2CV10_Coder_Joven_Cantidades_Negativas:
  # Clase de entrada `negative_money`: con todos los requisitos cumplidos y unas cantidades
  # satisfechas negativas el 5 % sería -50,00 y la deducción se acota en `$0`, porque una deducción
  # en cuota es una minoración y su importe nunca es negativo (ADR 003 §4.1).
  definition result.taxpayer_age equals 35
  definition result.acquisition_amount_excluding_interest equals -$1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0
```

## 4. Art. 4.Uno.l) — los grados de discapacidad del 65 % y del 33 %

```catala
#[test]
declaration scope Test_W2CV10_Coder_Discapacidad_Grado_65:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction

scope Test_W2CV10_Coder_Discapacidad_Grado_65:
  # Frontera del 65 %: `AtLeast65` es «un grado de discapacidad igual o superior al 65 %» y la
  # deducción es 5 % × 20.000,00 = 1.000,00.
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Discapacidad_Grado_33:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction

scope Test_W2CV10_Coder_Discapacidad_Grado_33:
  # Frontera del 33 %: `Between33And65` es el tramo del grado intelectual o mental reconocido de
  # manera permanente igual o superior al 33 % y por debajo del 65 %, y también devenga el 5 %.
  definition result.disability_level equals Between33And65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Discapacidad_Sin_Grado:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction

scope Test_W2CV10_Coder_Discapacidad_Sin_Grado:
  # Por debajo de los dos umbrales, `None`: no hay grado reconocido y la letra l) no concede nada.
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Discapacidad_33_Sin_Caracter_Intelectual:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction

scope Test_W2CV10_Coder_Discapacidad_33_Sin_Caracter_Intelectual:
  # Caso de control del ADR 009 §9: el tramo del 33 % solo da derecho si el grado es «intelectual o
  # mental reconocido de manera permanente». Un grado físico del 33 % al 64 % llega con el booleano
  # a *false* y no devenga nada, aunque se cumplan el resto de requisitos.
  definition result.disability_level equals Between33And65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Discapacidad_65_Sin_Caracter_Intelectual:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction

scope Test_W2CV10_Coder_Discapacidad_65_Sin_Caracter_Intelectual:
  # El primer tramo de la letra l) no califica la naturaleza del grado: con `AtLeast65` la deducción
  # se devenga aunque el booleano de la permanencia sea *false* (ADR 009 §9 y ADR 005 §19).
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $1,000.00
```

## 5. Art. 4.Uno.l) — el límite de base liquidable, el patrimonio y el coeficiente

```catala
#[test]
declaration scope Test_W2CV10_Coder_Discapacidad_Sin_Limite_De_Base:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction

scope Test_W2CV10_Coder_Discapacidad_Sin_Limite_De_Base:
  # Párrafo segundo de la letra l): sin el límite de base liquidable no hay deducción aunque el
  # grado sea del 65 %.
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Discapacidad_Sin_Patrimonio_Suficiente:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction

scope Test_W2CV10_Coder_Discapacidad_Sin_Patrimonio_Suficiente:
  # Art. 4.Dos: la letra l) también exige el incremento del patrimonio comprobado.
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals false
  assertion result.disabled_home_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Discapacidad_Coeficiente_Medio:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction

scope Test_W2CV10_Coder_Discapacidad_Coeficiente_Medio:
  # Art. 4.Cinco.1 y ADR 005 §12: el coeficiente multiplica el importe de la deducción de la letra
  # l), que también es de cuantía fija: 5 % × 20.000,00 × 0,5 = 500,00.
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.acquisition_amount_excluding_interest equals $20,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $500.00
```

## 6. Art. 4.Uno.l) — el 5 %, el redondeo único y el suelo en `$0`

```catala
#[test]
declaration scope Test_W2CV10_Coder_Discapacidad_Cinco_Por_Ciento_Redondeo_Unico:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction

scope Test_W2CV10_Coder_Discapacidad_Cinco_Por_Ciento_Redondeo_Unico:
  # 5 % × 1.234,56 = 61,728, redondeado una sola vez al céntimo: 61,73 (ADR 003 §3.d.1).
  definition result.disability_level equals Between33And65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.acquisition_amount_excluding_interest equals $1,234.56
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $61.73
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Discapacidad_Medio_Centimo_Al_Alza:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction

scope Test_W2CV10_Coder_Discapacidad_Medio_Centimo_Al_Alza:
  # 5 % × 0,10 = 0,005, medio céntimo exacto: `money` redondea alejándose de cero y da 0,01.
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.acquisition_amount_excluding_interest equals $0.10
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Discapacidad_Base_Cero:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction

scope Test_W2CV10_Coder_Discapacidad_Base_Cero:
  # `$0` de cantidades satisfechas: la deducción es `$0`.
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.acquisition_amount_excluding_interest equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Discapacidad_Base_Un_Centimo:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction

scope Test_W2CV10_Coder_Discapacidad_Base_Un_Centimo:
  # `$0.01` de cantidades satisfechas: 5 % × 0,01 = 0,0005, que no llega al céntimo y da 0,00.
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.acquisition_amount_excluding_interest equals $0.01
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Discapacidad_Cantidades_Negativas:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction

scope Test_W2CV10_Coder_Discapacidad_Cantidades_Negativas:
  # Clase de entrada `negative_money`: con grado del 65 % y cantidades negativas, el 5 % sería
  # -50,00 y la deducción se acota en `$0` (ADR 003 §4.1).
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.acquisition_amount_excluding_interest equals -$1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0
```

## 7. Art. 4.Uno.m) — la cuantía fija de 112 euros y su frontera

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Cuantia_Fija_111_99:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Cuantia_Fija_111_99:
  # Frontera inferior de la cuantía fija: con una ayuda de 111,99 euros la deducción sigue siendo
  # 112,00, porque la cuantía no depende de la cuantía de la ayuda (decisión 10).
  definition result.public_aid_amount equals $111.99
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Present content 0.10
  definition result.imputation_years equals 1
  definition result.wealth_increase_covers_investment equals true
  assertion result.public_aid_home_deduction = $112.00
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Cuantia_Fija_112_00:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Cuantia_Fija_112_00:
  # La cuantía fija exacta del primer guion: «112 euros por cada contribuyente».
  definition result.public_aid_amount equals $112.00
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Present content 0.10
  definition result.imputation_years equals 1
  definition result.wealth_increase_covers_investment equals true
  assertion result.public_aid_home_deduction = $112.00
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Cuantia_Fija_112_01:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Cuantia_Fija_112_01:
  # Frontera superior de la cuantía fija: 112,01 euros de ayuda tampoco mueven la deducción, que
  # sigue siendo 112,00.
  definition result.public_aid_amount equals $112.01
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Present content 0.10
  definition result.imputation_years equals 1
  definition result.wealth_increase_covers_investment equals true
  assertion result.public_aid_home_deduction = $112.00
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Cuantia_Fija_Prorrateo_Dos_Anios:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Cuantia_Fija_Prorrateo_Dos_Anios:
  # El prorrateo entre los ejercicios de imputación: 112,00 ÷ 2 = 56,00.
  definition result.public_aid_amount equals $10,000.00
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Absent
  definition result.imputation_years equals 2
  definition result.wealth_increase_covers_investment equals true
  assertion result.public_aid_home_deduction = $56.00
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Cuantia_Fija_Prorrateo_Tres_Anios:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Cuantia_Fija_Prorrateo_Tres_Anios:
  # 112,00 ÷ 3 = 37,3333…, que redondeado una sola vez al céntimo es 37,33 (ADR 003 §3.d.2).
  definition result.public_aid_amount equals $10,000.00
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Absent
  definition result.imputation_years equals 3
  definition result.wealth_increase_covers_investment equals true
  assertion result.public_aid_home_deduction = $37.33
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Divisor_Cero:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Divisor_Cero:
  # Clase de entrada `zero_divisor`: `imputation_years` a 0 rompería la división, así que el divisor
  # se acota con `Integer.max of (imputation_years, 1)` y el reparto queda en un solo ejercicio
  # (ADR 003 §4.4).
  definition result.public_aid_amount equals $10,000.00
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Absent
  definition result.imputation_years equals 0
  definition result.wealth_increase_covers_investment equals true
  assertion result.public_aid_home_deduction = $112.00
```

## 7 bis. Art. 4.Dos — el requisito de patrimonio en la letra m)

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Sin_Patrimonio_Cuantia_Fija:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Sin_Patrimonio_Cuantia_Fija:
  # Art. 4.Dos: la enumeración «j, k, l, m y o» alcanza a la letra m), así que sin la atestación de
  # incremento del patrimonio comprobado los 112 euros del primer guion no se devengan (ADR 009 §9).
  definition result.public_aid_amount equals $10,000.00
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Absent
  definition result.imputation_years equals 1
  definition result.wealth_increase_covers_investment equals false
  assertion result.public_aid_home_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Sin_Patrimonio_Tipo_Medio:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Sin_Patrimonio_Tipo_Medio:
  # El requisito del art. 4.Dos no distingue guiones: con el hecho de la rehabilitación urbana a
  # *true* y el tipo medio presente, sin la atestación de patrimonio la deducción es igualmente `$0`
  # (ADR 009 §9).
  definition result.public_aid_amount equals $1,000.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.10
  definition result.imputation_years equals 1
  definition result.wealth_increase_covers_investment equals false
  assertion result.public_aid_home_deduction = $0
```

## 8. Art. 4.Uno.m) — el tipo medio de gravamen general autonómico sobre la ayuda

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Tipo_Medio:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Tipo_Medio:
  # Segundo guion: en el ámbito de la rehabilitación edificatoria y la regeneración urbana la
  # deducción es el tipo medio de gravamen general autonómico sobre la cuantía de la ayuda:
  # 10 % × 1.000,00 = 100,00.
  definition result.public_aid_amount equals $1,000.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.10
  definition result.imputation_years equals 1
  definition result.wealth_increase_covers_investment equals true
  assertion result.public_aid_home_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Tipo_Medio_Prorrateo_Tres_Anios:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Tipo_Medio_Prorrateo_Tres_Anios:
  # La cadena completa en `decimal`: 10 % × 1.000,00 = 100,00 entre 3 ejercicios = 33,3333…, que
  # redondeado una sola vez al céntimo es 33,33 y no los 33,34 que daría encadenar dos redondeos
  # (ADR 003 §3.d.2).
  definition result.public_aid_amount equals $1,000.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.10
  definition result.imputation_years equals 3
  definition result.wealth_increase_covers_investment equals true
  assertion result.public_aid_home_deduction = $33.33
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Sin_Tipo_Medio:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Sin_Tipo_Medio:
  # Sin cuota íntegra autonómica no hay tipo medio de gravamen que aplicar (ADR 003 §3.e.4): la
  # rama del segundo guion se queda en `$0` porque el dato opcional llega ausente.
  definition result.public_aid_amount equals $1,000.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Absent
  definition result.imputation_years equals 1
  definition result.wealth_increase_covers_investment equals true
  assertion result.public_aid_home_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Negativa_Tipo_Medio:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Negativa_Tipo_Medio:
  # Clase de entrada `negative_money` en la rama del tipo medio: 10 % × -1.000,00 = -100,00, y la
  # deducción se acota en `$0` (ADR 003 §4.1).
  definition result.public_aid_amount equals -$1,000.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.10
  definition result.imputation_years equals 1
  definition result.wealth_increase_covers_investment equals true
  assertion result.public_aid_home_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Cero_Tipo_Medio:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Cero_Tipo_Medio:
  # `$0` de ayuda pública en la rama del tipo medio: la deducción es `$0`.
  definition result.public_aid_amount equals $0.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.10
  definition result.imputation_years equals 1
  definition result.wealth_increase_covers_investment equals true
  assertion result.public_aid_home_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV10_Coder_Ayuda_Un_Centimo_Tipo_Medio:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction

scope Test_W2CV10_Coder_Ayuda_Un_Centimo_Tipo_Medio:
  # `$0.01` de ayuda pública: 10 % × 0,01 = 0,001, que no llega al céntimo y da 0,00.
  definition result.public_aid_amount equals $0.01
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.10
  definition result.imputation_years equals 1
  definition result.wealth_increase_covers_investment equals true
  assertion result.public_aid_home_deduction = $0.00
```
