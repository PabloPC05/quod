> Using Valencia_home_lease_deductions
> Using Fiscal_types

# Tests de frontera — W2-CV-11. Arrendamiento de la vivienda habitual y traslado laboral (art. 4.Uno.n y ñ de la Ley 13/1997)

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

La letra n) tiene un porcentaje y un límite que se mueven juntos —20 por 100 y 800 euros, 25 por 100
y 950 euros, 30 por 100 y 1.100 euros— y la ñ) un 10 por 100 con un tope de 224 euros. Cada uno de
los cuatro importes se prueba en los tres puntos de frontera de `AGENTS.md` §3 como literales de
dinero en los bloques ```catala de este fichero: `$799.99`, `$800.00` y `$800.01`; `$949.99`,
`$950.00` y `$950.01`; `$1,099.99`, `$1,100.00` y `$1,100.01`; y `$223.99`, `$224.00` y `$224.01`. El
céntimo inferior de cada tope se alcanza por la rama del porcentaje —un alquiler de `$3,999.95` da
el 20 por 100 de 799,99— y el céntimo superior no es alcanzable, porque el límite se aplica antes de
la conversión a `money`, así que se fija desde arriba con una cota estricta. El `$0` se prueba en
`$0` y en `$0.01`: el 20 por 100 de `$0.01` son 0,002 y el 10 por 100 son 0,001, que no llegan a un
céntimo de deducción, y ninguna de las dos salidas es negativa.

Los umbrales de porcentaje se prueban además en el punto en que la rama del porcentaje iguala al
límite —20 por 100 de `$4,000.00` son 800,00; 25 por 100 de `$3,800.00` son 950,00; 10 por 100 de
`$2,240.00` son 224,00—, de modo que por debajo manda el porcentaje y por encima el tope. El umbral
del 30 por 100 no tiene un alquiler con dos decimales que dé 1.100,00 exactos, así que su céntimo
inferior se prueba por la rama del porcentaje con `$3,666.63` —1.099,989, que redondea a 1.099,99— y
el tope con un alquiler de `$4,000.00`, que daría 1.200,00 y se queda en 1.100,00.

Los umbrales de edad y de grado de discapacidad son datos que el llamador entrega ya resueltos: la
edad en años cumplidos a la fecha de devengo (ADR 002 y ADR 003 §1.3), que es lo que compara `<= 35`
—«una edad igual o inferior a 35 años», ADR 003 §1.1—, y el grado en la enumeración
`Fiscal_types.DisabilityLevel` y el dato propio `permanent_intellectual_or_mental_disability`. El
33 % se prueba con `Between33And65` y con `None`, y en los dos valores del booleano (ADR 005 §20); el
65 % con `AtLeast65`, donde el booleano no importa; y la frontera de los 35 años con la edad cumplida
34, 35 y 36 y, en la clase `boundary_dates`, con `Fiscal_types.CompletedAge` y fechas de fin de mes y
un 29 de febrero bisiesto.

Las clases de entrada del ticket se cubren al final de cada letra: `negative_money` con un alquiler y
un coeficiente negativos, ambos fuera de dominio, más la cota `> -$0.01` sobre las dos salidas —el
céntimo negativo más próximo a cero que admite `money` con dos decimales, de modo que «> -$0.01» es
exactamente «no es negativo»—; `zero_divisor` con `period_days` y los campos de reparto entre
declarantes a cero; y `boundary_dates` con las fechas de fin de mes y el 29 de febrero bisiesto que
anclan la edad en la fecha de devengo.

## 1. Letra n) — escalón del 20 % y frontera de 800 euros

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Tramo_Sin_Circunstancias_20:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Tramo_Sin_Circunstancias_20:
  # Art. 4.Uno.n): «El 20 %, con el límite de 800 euros». Sin ninguna de las tres circunstancias
  # personales el porcentaje es el 20 por 100 de lo satisfecho y el límite de 800 euros no llega a
  # recortar 1.000 euros de alquiler.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $200.00
  assertion result.primary_residence_lease_deduction > $199.99
  assertion result.primary_residence_lease_deduction < $200.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Limite_800_Centimo_Inferior_799_99:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Limite_800_Centimo_Inferior_799_99:
  # El céntimo inferior del límite de la letra n) por la rama del porcentaje: el 20 por 100 de
  # 3.999,95 euros son 799,99 exactos, que redondean a 799,99 con el único redondeo de la cadena
  # (ADR 003 §3.d.1) y no llegan a tocar el tope de 800 euros.
  definition result.rent_amount equals $3,999.95
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $799.99
  assertion result.primary_residence_lease_deduction < $800.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Limite_800_En_El_Punto_Exacto:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Limite_800_En_El_Punto_Exacto:
  # El punto en que las dos ramas del mínimo se tocan: el 20 por 100 de 4.000,00 euros son 800,00
  # euros, exactamente el límite. Por debajo manda el porcentaje y por encima el límite.
  definition result.rent_amount equals $4,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $800.00
  assertion result.primary_residence_lease_deduction > $799.99
  assertion result.primary_residence_lease_deduction < $800.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Limite_800_Nunca_Supera_800_01:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Limite_800_Nunca_Supera_800_01:
  # El céntimo superior del límite no es alcanzable: el tope de 800 euros se aplica en `decimal`
  # antes de la conversión a `money` y con 5.000 euros de alquiler el 20 por 100 (1.000,00) se queda
  # en 800,00. La cota se fija desde arriba para que un módulo que devolviera el céntimo de más
  # falle el test.
  definition result.rent_amount equals $5,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $800.00
  assertion result.primary_residence_lease_deduction < $800.01
```

## 2. Letra n) — escalón del 25 % y frontera de 950 euros

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Tramo_Una_Circunstancia_25:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Tramo_Una_Circunstancia_25:
  # «El 25 %, con el límite de 950 euros, si el arrendatario reúne una de las siguientes
  # condiciones»: con la edad de 35 años cumplidos —«igual o inferior a 35 años»— el porcentaje es
  # el 25 por 100 y el límite de 950 euros no recorta 1.000 euros de alquiler.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Limite_950_Centimo_Inferior_949_99:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Limite_950_Centimo_Inferior_949_99:
  # El céntimo inferior del límite del escalón del 25 por 100 por la rama del porcentaje: el 25 por
  # 100 de 3.799,96 euros son 949,99 exactos.
  definition result.rent_amount equals $3,799.96
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $949.99
  assertion result.primary_residence_lease_deduction < $950.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Limite_950_En_El_Punto_Exacto:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Limite_950_En_El_Punto_Exacto:
  # El 25 por 100 de 3.800,00 euros son 950,00 euros, exactamente el límite del escalón. Por debajo
  # manda el porcentaje y por encima el límite.
  definition result.rent_amount equals $3,800.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $950.00
  assertion result.primary_residence_lease_deduction > $949.99
  assertion result.primary_residence_lease_deduction < $950.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Limite_950_Nunca_Supera_950_01:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Limite_950_Nunca_Supera_950_01:
  # El céntimo superior del límite de 950 euros no es alcanzable: 4.000 euros de alquiler al 25 por
  # 100 darían 1.000,00 y el tope los deja en 950,00.
  definition result.rent_amount equals $4,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $950.00
  assertion result.primary_residence_lease_deduction < $950.01
```

## 3. Letra n) — escalón del 30 % y frontera de 1.100 euros

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Tramo_Dos_Circunstancias_30:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Tramo_Dos_Circunstancias_30:
  # «o del 30 %, con el límite de 1.100 euros, si reúne dos o más»: la edad de 35 años y un grado
  # de discapacidad del 65 % son dos circunstancias y llevan el porcentaje al 30 por 100.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Limite_1100_Centimo_Inferior_1099_99:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Limite_1100_Centimo_Inferior_1099_99:
  # El céntimo inferior del límite del escalón del 30 por 100 por la rama del porcentaje: el 30 por
  # 100 de 3.666,63 euros son 1.099,989, que redondean a 1.099,99 con el único redondeo de la
  # cadena.
  definition result.rent_amount equals $3,666.63
  definition result.taxpayer_age equals 35
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $1,099.99
  assertion result.primary_residence_lease_deduction < $1,100.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Limite_1100_Alcanzado_Por_El_Tope:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Limite_1100_Alcanzado_Por_El_Tope:
  # El límite de 1.100 euros del escalón del 30 por 100: no hay un alquiler con dos decimales cuyo
  # 30 por 100 dé 1.100,00 exactos, así que el punto se alcanza por el tope —el 30 por 100 de
  # 4.000,00 euros son 1.200,00 y el límite los deja en 1.100,00— y su céntimo superior se acota
  # desde arriba.
  definition result.rent_amount equals $4,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $1,100.00
  assertion result.primary_residence_lease_deduction > $1,099.99
  assertion result.primary_residence_lease_deduction < $1,100.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Limite_1100_Nunca_Supera_1100_01:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Limite_1100_Nunca_Supera_1100_01:
  # El céntimo superior del límite de 1.100 euros no es alcanzable: 9.000 euros de alquiler al 30
  # por 100 darían 2.700,00 y el tope los deja en 1.100,00.
  definition result.rent_amount equals $9,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $1,100.00
  assertion result.primary_residence_lease_deduction < $1,100.01
```

## 4. Letra n) — las tres circunstancias personales del párrafo tercero

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Edad_34_Anios_Cumplidos:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Edad_34_Anios_Cumplidos:
  # El lado inferior de la frontera de los 35 años: con 34 años cumplidos la condición se cumple y
  # el escalón es el del 25 por 100.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 34
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Edad_35_Anios_Cumplidos:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Edad_35_Anios_Cumplidos:
  # El punto exacto del umbral de edad: «una edad igual o inferior a 35 años» es `<= 35` y 35
  # cumplidos entran dentro de la condición y del escalón del 25 por 100.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Edad_36_Anios_Cumplidos_No_Cuenta:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Edad_36_Anios_Cumplidos_No_Cuenta:
  # El lado superior de la frontera: 36 años cumplidos quedan fuera de «igual o inferior a 35 años»
  # y el escalón vuelve al 20 por 100 y 800 euros.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Discapacidad_33_Between33And65:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Discapacidad_33_Between33And65:
  # «un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior
  # al 33 %»: el nivel `Between33And65` es el grado reconocido del 33 por 100 y supera la condición,
  # de modo que con la edad fuera del umbral el escalón es el del 25 por 100.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals Between33And65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Discapacidad_ADR005_20_Intelectual_Permanente_250:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Discapacidad_ADR005_20_Intelectual_Permanente_250:
  # Caso de control del ADR 005 §20, lado que sí cuenta: alquiler de 1.000,00 euros, 40 años, sin
  # violencia de género, período completo, un declarante y coeficiente 1. Con el grado del 33 %
  # (`Between33And65`) y el reconocimiento intelectual o mental permanente a *true* la circunstancia
  # se cumple, el escalón es el del 25 por 100 con el límite de 950 euros y el 25 por 100 de
  # 1.000,00 son 250,00, por debajo del tope.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals Between33And65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $250.00
  assertion result.primary_residence_lease_deduction > $249.99
  assertion result.primary_residence_lease_deduction < $250.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Discapacidad_ADR005_20_Grado_Fisico_200:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Discapacidad_ADR005_20_Grado_Fisico_200:
  # Caso de control del ADR 005 §20, lado que no cuenta: el mismo supuesto con el reconocimiento
  # intelectual o mental permanente a *false*. Un grado del 33 % que no es intelectual ni mental
  # permanente no es la circunstancia que pide el párrafo tercero, así que el escalón se queda en el
  # 20 por 100 con el límite de 800 euros y el 20 por 100 de 1.000,00 son 200,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals Between33And65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $200.00
  assertion result.primary_residence_lease_deduction > $199.99
  assertion result.primary_residence_lease_deduction < $200.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Discapacidad_65_AtLeast65:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Discapacidad_65_AtLeast65:
  # «un grado de discapacidad igual o superior al 65 %»: el nivel `AtLeast65` cumple la condición por
  # sí solo y con la edad fuera del umbral deja el escalón del 25 por 100.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Discapacidad_None_No_Cuenta:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Discapacidad_None_No_Cuenta:
  # Sin grado reconocido (`None`) la condición de discapacidad no se cumple y, sin las otras dos, el
  # escalón sigue en el 20 por 100.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Violencia_De_Genero_Cuenta:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Violencia_De_Genero_Cuenta:
  # «Tener la consideración de víctima de violencia de género» es la tercera circunstancia y, sola,
  # lleva el escalón al 25 por 100.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Dos_Circunstancias_Sin_Edad:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Dos_Circunstancias_Sin_Edad:
  # La otra pareja del escalón alto: discapacidad del 33 por 100 y condición de víctima de violencia
  # de género son dos circunstancias y llevan el porcentaje al 30 por 100.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals Between33And65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $300.00
```

## 5. Letra n) — el coeficiente del art. 4.Cinco minora el límite, no el resultado

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Coeficiente_Minora_El_Limite:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Coeficiente_Minora_El_Limite:
  # Caso de control del ADR 005 §12: con coeficiente 0,5 el límite del escalón del 20 por 100 pasa
  # de 800 a 400 euros y el 20 por 100 de 1.000 euros (200,00) sigue mandando. Si el coeficiente
  # minorara el resultado del mínimo, la deducción sería 100,00 y no 200,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Coeficiente_Minora_El_Tope:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Coeficiente_Minora_El_Tope:
  # La otra cara del mismo precepto: cuando el límite es el que topa, el coeficiente lo ha minorado
  # antes, de modo que 800 × 0,5 son 400,00 y no los 800,00 del límite íntegro.
  definition result.rent_amount equals $5,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Coeficiente_Minora_El_Tope_Del_Escalon_Alto:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Coeficiente_Minora_El_Tope_Del_Escalon_Alto:
  # El coeficiente minora el límite del escalón que corresponda: con dos circunstancias el límite
  # es 1.100 euros y con coeficiente 0,5 queda en 550,00, no en 1.100,00.
  definition result.rent_amount equals $9,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $550.00
```

## 6. Letra n) — prorrateo por días, reparto entre declarantes y redondeo único

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Prorrateo_Por_Dias:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Prorrateo_Por_Dias:
  # «El límite de esta deducción se prorrateará por el número de días en que permanezca vigente el
  # arrendamiento dentro del periodo impositivo»: 800 × 182 / 365 son 398,9041…, que redondean a
  # 398,90 al convertir a `money` una sola vez. Es el límite el que topa, porque el 20 por 100 de
  # 5.000 euros son 1.000,00.
  definition result.rent_amount equals $5,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $398.90
  assertion result.primary_residence_lease_deduction > $398.89
  assertion result.primary_residence_lease_deduction < $398.91
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Dos_Declarantes_Por_La_Misma_Vivienda:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Dos_Declarantes_Por_La_Misma_Vivienda:
  # «Cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta
  # deducción por una misma vivienda, el límite se prorrateará entre ellos por partes iguales»: el
  # límite de 800 euros se reparte en 400,00 y es él quien topa.
  definition result.rent_amount equals $5,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Redondeo_Unico_Dias_Coeficiente_Y_Reparto:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Redondeo_Unico_Dias_Coeficiente_Y_Reparto:
  # ADR 003 §3.d.1 y §3.e.1: la cadena entera —800 × 0,5 × 182 / 365 / 2 = 99,7260273…— se arrastra
  # en `decimal` y se convierte a `money` una sola vez, con el redondeo al céntimo más próximo, así
  # que da 99,73. Un truncamiento daría 99,72 y la cota inferior del test lo distingue.
  definition result.rent_amount equals $5,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $99.73
  assertion result.primary_residence_lease_deduction > $99.72
```

## 7. Letra n) — la edad cumplida a la fecha de devengo (`boundary_dates`)

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Edad_35_Con_Fechas_Fin_De_Mes:
  output age scope Fiscal_types.CompletedAge
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Edad_35_Con_Fechas_Fin_De_Mes:
  # Clase `boundary_dates`: el contribuyente nace el 31 de diciembre de 1991 y cumple los 35 años el
  # 31 de diciembre de 2026, la fecha de devengo (ADR 003 §2.4), así que la edad cumplida es
  # exactamente el umbral y la condición «igual o inferior a 35 años» se cumple. La fecha de
  # nacimiento y la de referencia son fin de mes, que es donde se rompen los aniversarios.
  definition age.birth_date equals |1991-12-31|
  definition age.reference_date equals |2026-12-31|
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals age.completed_age
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion age.completed_age = 35
  assertion result.primary_residence_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Edad_36_Con_Fechas_Fin_De_Mes:
  output age scope Fiscal_types.CompletedAge
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Edad_36_Con_Fechas_Fin_De_Mes:
  # El otro lado de la misma frontera: nacido el 31 de diciembre de 1990, en la fecha de devengo de
  # 2026 tiene 36 años cumplidos, un año más que el umbral, y el escalón vuelve al 20 por 100.
  definition age.birth_date equals |1990-12-31|
  definition age.reference_date equals |2026-12-31|
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals age.completed_age
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion age.completed_age = 36
  assertion result.primary_residence_lease_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Edad_Con_29_De_Febrero_Bisiesto:
  output age scope Fiscal_types.CompletedAge
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Edad_Con_29_De_Febrero_Bisiesto:
  # Clase `boundary_dates`, extremo del 29 de febrero: nacido el 29 de febrero de 1992 y con
  # referencia el 29 de febrero de 2024 —los dos días bisiestos— la edad cumplida es 32 y la
  # condición se cumple con holgura. Es el día que rompe los cómputos de aniversario (ADR 003,
  # divergencia D-2). El período es bisiesto, 366 días, y el prorrateo del límite se hace sobre esa
  # duración.
  definition age.birth_date equals |1992-02-29|
  definition age.reference_date equals |2024-02-29|
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals age.completed_age
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 366
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion age.completed_age = 32
  assertion result.primary_residence_lease_deduction = $250.00
```

## 8. Letra n) — supuestos sin deducción, `$0`, clases negativas y divisores

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Sin_Derecho_Por_Inversion_En_Vivienda_Habitual:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Sin_Derecho_Por_Inversion_En_Vivienda_Habitual:
  # Requisito 3.º: «Que el contribuyente no tenga derecho por el mismo período impositivo a ninguna
  # deducción por inversión en vivienda habitual». Con derecho a ella no hay deducción por
  # arrendamiento aunque el alquiler y el escalón estén completos.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals true
  assertion result.primary_residence_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Limite_De_Renta_No_Cumplido:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Limite_De_Renta_No_Cumplido:
  # Requisito 4.º, que remite al párrafo primero del apartado cuatro: superados los 30.000 euros en
  # tributación individual —o los 47.000 en conjunta— no hay deducción por arrendamiento.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Alquiler_Cero:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Alquiler_Cero:
  # El `$0` del umbral de dinero: sin cantidades satisfechas no hay deducción y la salida no es
  # negativa.
  definition result.rent_amount equals $0
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0
  assertion result.primary_residence_lease_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Alquiler_De_Un_Centimo:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Alquiler_De_Un_Centimo:
  # `$0.01`: el 20 por 100 de un céntimo son 0,002, que no llegan a un céntimo de deducción y se
  # quedan en `$0` con el único redondeo de la cadena.
  definition result.rent_amount equals $0.01
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Alquiler_Negativo:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Alquiler_Negativo:
  # Clase `negative_money`: un alquiler negativo está fuera de dominio y el porcentaje devuelve un
  # importe negativo; una deducción en cuota nunca es negativa y la salida se acota en `$0`
  # (ADR 003 §4.1).
  definition result.rent_amount equals -$1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0
  assertion result.primary_residence_lease_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Coeficiente_Negativo:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Coeficiente_Negativo:
  # Clase `negative_money`: un coeficiente negativo minora el límite por debajo de cero; el suelo en
  # `$0` de la salida evita una deducción negativa (ADR 003 §4.1).
  definition result.rent_amount equals $5,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0
  assertion result.primary_residence_lease_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Divisor_Dias_Del_Periodo_Cero:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Divisor_Dias_Del_Periodo_Cero:
  # Clase `zero_divisor`: `period_days` vale 0, fuera de la precondición «> 0» del dato congelado.
  # Sin días de período no hay límite que prorratear y el módulo devuelve `$0` en lugar de llevar el
  # cero al denominador (ADR 003 §4.4).
  definition result.rent_amount equals $5,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Sin_Dias_De_Vigencia:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Sin_Dias_De_Vigencia:
  # Clase `zero_divisor` por el extremo inferior del prorrateo: sin días en que el arrendamiento esté
  # vigente y se cumplan las circunstancias no hay límite que aplicar y el importe es `$0`.
  definition result.rent_amount equals $5,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 0
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Arrendamiento_Declarantes_Cero_Acotado_A_Uno:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction

scope Test_W2CV11_Coder_Arrendamiento_Declarantes_Cero_Acotado_A_Uno:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` vale 0, fuera de la precondición del reparto.
  # El divisor se acota a 1 antes de dividir (ADR 003 §4.4) y el límite entero recae sobre el
  # contribuyente en lugar de llevar el cero al denominador.
  definition result.rent_amount equals $5,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $800.00
```

## 9. Letra ñ) — 10 %, frontera de 224 euros y coeficiente

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Diez_Por_Ciento:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Diez_Por_Ciento:
  # Art. 4.Uno.ñ): «el 10 % de las cantidades satisfechas en el periodo impositivo, con el límite de
  # 224 euros». Con 1.000 euros de alquiler el porcentaje son 100,00 euros y el límite no topa.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Limite_224_Centimo_Inferior_223_99:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Limite_224_Centimo_Inferior_223_99:
  # El céntimo inferior del límite de la letra ñ) por la rama del porcentaje: el 10 por 100 de
  # 2.239,90 euros son 223,99 exactos.
  definition result.rent_amount equals $2,239.90
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $223.99
  assertion result.work_relocation_lease_deduction < $224.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Limite_224_En_El_Punto_Exacto:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Limite_224_En_El_Punto_Exacto:
  # El punto en que las dos ramas del mínimo se tocan: el 10 por 100 de 2.240,00 euros son 224,00
  # euros, exactamente el límite. Por debajo manda el porcentaje y por encima el límite.
  definition result.rent_amount equals $2,240.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $224.00
  assertion result.work_relocation_lease_deduction > $223.99
  assertion result.work_relocation_lease_deduction < $224.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Limite_224_Nunca_Supera_224_01:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Limite_224_Nunca_Supera_224_01:
  # El céntimo superior del límite no es alcanzable: 3.000 euros de alquiler al 10 por 100 darían
  # 300,00 y el tope los deja en 224,00.
  definition result.rent_amount equals $3,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $224.00
  assertion result.work_relocation_lease_deduction < $224.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Coeficiente_Minora_El_Limite:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Coeficiente_Minora_El_Limite:
  # ADR 005 §12: con coeficiente 0,5 el límite de 224 euros pasa a 112,00 y el 10 por 100 de 1.000
  # euros (100,00) sigue mandando. Si el coeficiente minorara el resultado, la deducción sería 50,00.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.work_relocation_lease_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Coeficiente_Minora_El_Tope:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Coeficiente_Minora_El_Tope:
  # Cuando el límite es el que topa, el coeficiente ya lo ha minorado: 224 × 0,5 son 112,00 y no los
  # 224,00 del límite íntegro.
  definition result.rent_amount equals $3,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.work_relocation_lease_deduction = $112.00
```

## 10. Letra ñ) — prorrateo por días, reparto entre declarantes y redondeo único

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Prorrateo_Por_Dias:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Prorrateo_Por_Dias:
  # «El límite de esta deducción se prorrateará por el número de días en que permanezca vigente el
  # arrendamiento dentro del periodo impositivo»: 224 × 182 / 365 son 111,6931…, que redondean a
  # 111,69 al convertir a `money` una sola vez. Es el límite el que topa, porque el 10 por 100 de
  # 3.000 euros son 300,00.
  definition result.rent_amount equals $3,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $111.69
  assertion result.work_relocation_lease_deduction > $111.68
  assertion result.work_relocation_lease_deduction < $111.70
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Dos_Declarantes_Por_La_Misma_Vivienda:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Dos_Declarantes_Por_La_Misma_Vivienda:
  # «cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta
  # deducción por una misma vivienda, el límite se prorrateará entre ellos por partes iguales»: el
  # límite de 224 euros se reparte en 112,00 y el 10 por 100 de 3.000 euros (300,00) topa contra él.
  definition result.rent_amount equals $3,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $112.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Redondeo_Unico_Dias_Y_Coeficiente:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Redondeo_Unico_Dias_Y_Coeficiente:
  # ADR 003 §3.d.1 y §3.e.1: la cadena entera —224 × 0,5 × 182 / 365 = 55,8465753…— se arrastra en
  # `decimal` y se convierte a `money` una sola vez, con el redondeo al céntimo más próximo, así que
  # da 55,85. Un truncamiento daría 55,84 y la cota inferior del test lo distingue.
  definition result.rent_amount equals $3,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.work_relocation_lease_deduction = $55.85
  assertion result.work_relocation_lease_deduction > $55.84
```

## 11. Letra ñ) — requisitos, `$0`, clases negativas y divisores

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Distancia_49_Km_No_Cumple:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Distancia_49_Km_No_Cumple:
  # Requisito 1.º: «diste más de 50 kilómetros». Con 49 kilómetros la vivienda no está lo bastante
  # lejos y no hay deducción.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 49
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Distancia_50_Km_No_Cumple:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Distancia_50_Km_No_Cumple:
  # El punto exacto del umbral de distancia: «más de 50 kilómetros» es `> 50` (ADR 003 §1.1), así
  # que 50 kilómetros quedan fuera y el requisito no se cumple.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 50
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Distancia_51_Km_Cumple:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Distancia_51_Km_Cumple:
  # El lado superior del umbral: 51 kilómetros ya son «más de 50» y la deducción se practica.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Retribuido_Por_El_Empleador:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Retribuido_Por_El_Empleador:
  # Requisito 2.º: «Que las cantidades satisfechas en concepto de arrendamiento no sean retribuidas
  # por el empleador». Si lo son, no hay deducción aunque la distancia y la renta cumplan.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Limite_De_Renta_No_Cumplido:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Limite_De_Renta_No_Cumplido:
  # Requisito 3.º: superados los 30.000 euros de base liquidable general más ahorro en tributación
  # individual —o los 47.000 en conjunta— no hay deducción por traslado laboral.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Alquiler_Cero:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Alquiler_Cero:
  # El `$0` del umbral de dinero en la letra ñ): sin cantidades satisfechas no hay deducción y la
  # salida no es negativa.
  definition result.rent_amount equals $0
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0
  assertion result.work_relocation_lease_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Alquiler_De_Un_Centimo:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Alquiler_De_Un_Centimo:
  # `$0.01`: el 10 por 100 de un céntimo son 0,001, que no llegan a un céntimo de deducción y se
  # quedan en `$0`.
  definition result.rent_amount equals $0.01
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Alquiler_Negativo:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Alquiler_Negativo:
  # Clase `negative_money`: un alquiler negativo está fuera de dominio y la deducción se acota en
  # `$0`, porque una minoración en cuota no puede ser negativa (ADR 003 §4.1).
  definition result.rent_amount equals -$1,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0
  assertion result.work_relocation_lease_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Coeficiente_Negativo:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Coeficiente_Negativo:
  # Clase `negative_money`: un coeficiente negativo deja el límite por debajo de cero y el suelo en
  # `$0` de la salida evita una deducción negativa.
  definition result.rent_amount equals $3,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.work_relocation_lease_deduction = $0
  assertion result.work_relocation_lease_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Divisor_Dias_Del_Periodo_Cero:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Divisor_Dias_Del_Periodo_Cero:
  # Clase `zero_divisor`: `period_days` vale 0, fuera de la precondición del dato congelado; sin
  # días de período no hay límite que prorratear y el módulo devuelve `$0` (ADR 003 §4.4).
  definition result.rent_amount equals $3,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Sin_Dias_De_Vigencia:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Sin_Dias_De_Vigencia:
  # Clase `zero_divisor` por el extremo inferior del prorrateo: sin días de vigencia no hay límite y
  # el importe es `$0`.
  definition result.rent_amount equals $3,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 0
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV11_Coder_Traslado_Declarantes_Cero_Acotado_A_Uno:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction

scope Test_W2CV11_Coder_Traslado_Declarantes_Cero_Acotado_A_Uno:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` vale 0 y el divisor se acota a 1 antes de
  # dividir (ADR 003 §4.4), de modo que el límite entero de 224 euros recae sobre el contribuyente.
  definition result.rent_amount equals $3,000.00
  definition result.distance_from_previous_residence_km equals 100
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $224.00
```
