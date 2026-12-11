> Using CastileAndLeon_disability_deduction
> Using Fiscal_types

# Tests de frontera — W2-CL-08. Deducción por discapacidad del contribuyente (art. 6) y límite de renta (art. 10.1)

Los cinco umbrales del ticket son el límite de renta en tributación individual (18.900 euros), el de
tributación conjunta (31.500 euros), las dos edades del art. 6 —«menos de 65 años de edad» e «igual o
superior a 65 años»— y los dos grados de discapacidad, el 33 % y el 65 %. Los tres umbrales en dinero
se prueban en `u-0.01`, `u` y `u+0.01`, y las dos bases del art. 10.1 en `$0` y `$0.01`. Los umbrales
de edad se prueban con fechas de nacimiento de frontera a un devengo fijo, y los de grado con los
tres constructores de `Fiscal_types.DisabilityLevel`, que es como llega el dato: «igual o superior al
65 %» es `AtLeast65`, «igual o superior al 33 %» son `Between33And65` y `AtLeast65`, y `None` no
alcanza ninguno.

Los importes esperados están calculados a mano desde el texto legal, sin ejecutar el módulo: 300
euros de la letra a) —menos de 65 años con grado del 65 % o más, o 65 años o más con grado del 33 %
o más— y 656 euros de la letra b), que sustituye a los 300 cuando el grado del 65 % o más concurre
con 65 años o más. La deducción no se prorratea: el art. 10.3.a) reparte las de los artículos 3 a 5 y
el art. 6 no está entre ellas.

Las dos clases de entrada del ticket se cubren así: `boundary_dates`, con el devengo en fin de mes
(`|2026-12-31|`), con las fechas de nacimiento que sitúan la edad cumplida en 64, 65 y 66 años justo
en ese devengo y con un nacimiento el 29 de febrero de un año bisiesto (`|1964-02-29|`) cuyo
aniversario se recorta al 28 de febrero; `negative_money`, con bases imponibles negativas en
tributación individual y conjunta, que el módulo no recorta (ADR 003 §4.1) y que dejan el límite de
renta holgadamente cumplido.

## Artículo 10.1. Límite de renta en tributación individual

Salvo en los casos que prueban el límite, la base imponible general se deja holgadamente por debajo
del umbral, el mínimo personal y familiar en `$0.00` y el grado en `AtLeast65` con una edad que
supera los 65 años, de modo que el importe esperado es siempre el de la letra b) cuando la deducción
se aplica: 656,00 euros.

```catala
#[test]
declaration scope Test_W2CL08_Coder_01_Limite_Individual_U_Menos:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_01_Limite_Individual_U_Menos:
  # Art. 10.1: «supere la cuantía de 18.900 euros en tributación individual». Un céntimo por debajo
  # del umbral no lo supera y la deducción del art. 6.b) se aplica íntegra.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1960-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $18,899.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_02_Limite_Individual_U:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_02_Limite_Individual_U:
  # Art. 10.1: el importe exactamente igual al umbral todavía no lo supera («supere» es `>`,
  # ADR 003 §1.1) y la deducción se aplica.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1960-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_03_Limite_Individual_U_Mas:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_03_Limite_Individual_U_Mas:
  # Art. 10.1: un céntimo por encima del umbral deja la deducción «sin aplicación» y la salida es el
  # suelo en `$0` de la regla general de la cadena (ADR 003 §4.1).
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1960-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_04_Limite_Individual_Con_Minimo:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_04_Limite_Individual_Con_Minimo:
  # Art. 10.1: el perímetro es «la base imponible total, menos el mínimo personal y familiar». La
  # base imponible total es la suma de la general y la del ahorro (30.000,00 + 2.000,00 = 32.000,00)
  # y, restado el mínimo de 13.100,01, queda en 18.899,99: el umbral no se supera y la deducción del
  # art. 6.b) se aplica. El mismo perímetro en $18,900.00 caería también del lado del derecho.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1960-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $13,100.01
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_05_Limite_Individual_Con_Minimo_U_Mas:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_05_Limite_Individual_Con_Minimo_U_Mas:
  # Art. 10.1: el mismo perímetro con un mínimo personal y familiar dos céntimos menor deja
  # 32.000,00 - 13.099,99 = 18.900,01, que sí supera el umbral: la deducción no se aplica y la salida
  # es 0,00. Es la prueba de que la resta del mínimo se hace antes de comparar.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1960-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $13,099.99
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

## Artículo 10.1. Límite de renta en tributación conjunta

Los casos de este bloque usan 70 años cumplidos y el grado `Between33And65`, que con 65 años o más
alcanza el umbral del 33 % de la letra a) y no el del 65 % de la letra b): el importe esperado es
300,00 euros cuando la deducción se aplica.

```catala
#[test]
declaration scope Test_W2CL08_Coder_06_Limite_Conjunta_U_Menos:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_06_Limite_Conjunta_U_Menos:
  # Art. 10.1: «o 31.500 euros en el caso de tributación conjunta». Un céntimo por debajo con la
  # modalidad `Joint` cumple el límite y la deducción de la letra a) se aplica.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1956-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $31,499.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_07_Limite_Conjunta_U:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_07_Limite_Conjunta_U:
  # Art. 10.1: el umbral de la tributación conjunta en su importe exacto no se supera y la deducción
  # de la letra a) se aplica.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1956-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $31,500.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_08_Limite_Conjunta_U_Mas:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_08_Limite_Conjunta_U_Mas:
  # Art. 10.1: un céntimo por encima del umbral de la tributación conjunta deja la deducción sin
  # efecto aunque el grado y la edad cumplan el art. 6.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1956-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $31,500.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $0.00
```

## Artículo 6. Edad de 65 años

El devengo es el 31 de diciembre de 2026 en todos los casos y la frontera se sitúa con la fecha de
nacimiento: quien nace el 31 de diciembre de 1961 cumple los 65 ese mismo 31 de diciembre, quien nace
el 31 de diciembre de 1962 se queda en 64 y quien nace el 30 de diciembre de 1960 ya tiene 66. Todos
con grado `AtLeast65`, de modo que la letra a) da 300 euros por debajo de los 65 y la letra b) 656 a
partir de esa edad.

```catala
#[test]
declaration scope Test_W2CL08_Coder_09_Edad_U_Menos_64:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_09_Edad_U_Menos_64:
  # Art. 6.a), primera hipótesis: con «menos de 65 años de edad» y grado del 65 % o más la deducción
  # es de 300 euros. Nacido el 31-12-1962, el devengo del 31-12-2026 le da 64 años cumplidos.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1962-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_10_Edad_U_65:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_10_Edad_U_65:
  # Art. 6.b): el día del aniversario ya se tienen 65 años («igual o superior a 65 años», ADR 002 y
  # ADR 003 §1.3) y con grado `AtLeast65` la cuantía es la de 656 euros, no la de 300 de la letra
  # a). Nacido el 31-12-1961, cumple 65 el mismo 31-12-2026.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_11_Edad_U_Mas_66:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_11_Edad_U_Mas_66:
  # Art. 6.b): con 66 años cumplidos y grado del 65 % o más la cuantía sigue siendo la de 656 euros;
  # no hay escalón adicional por encima de los 65 en el art. 6.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1960-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_12_Edad_Nacido_29_Febrero:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_12_Edad_Nacido_29_Febrero:
  # Frontera de `Fiscal_types.CompletedAge`: quien nace el 29 de febrero de 1964 cumple el 28 de
  # febrero en los años no bisiestos (ADR 003 §2.2), así que al devengo del 31-12-2026 tiene 62 años
  # y la deducción es la de la letra a), 300 euros, con grado del 65 % o más.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1964-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

## Artículo 6. Grados de discapacidad del 33 % y del 65 %

El grado entra ya determinado por el llamador contra el baremo del art. 10.2.c), así que su frontera
se prueba con los tres constructores de `Fiscal_types.DisabilityLevel`. La edad de 70 años cumplidos
sirve para los dos umbrales: con ella el 33 % basta para la letra a) y el 65 % decide además entre
300 y 656 euros.

```catala
#[test]
declaration scope Test_W2CL08_Coder_13_Grado_33_U_Con_65_Anos:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_13_Grado_33_U_Con_65_Anos:
  # Art. 6.a), segunda hipótesis: con una edad «igual o superior a 65 años» basta un grado «igual o
  # superior al 33 %», que es `Between33And65`. La cuantía es la de 300 euros de la letra a).
  definition result.taxpayer_disability_level equals Between33And65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1956-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_14_Grado_33_U_Menos_Con_65_Anos:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_14_Grado_33_U_Menos_Con_65_Anos:
  # Art. 6: `None` no alcanza ninguno de los dos umbrales de grado y el contribuyente no queda
  # «afectado por un grado de discapacidad»: no hay derecho y la salida es el suelo en `$0`.
  definition result.taxpayer_disability_level equals None
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1956-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_15_Grado_33_U_Menos_Con_64_Anos:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_15_Grado_33_U_Menos_Con_64_Anos:
  # Art. 6.a): por debajo de los 65 años el umbral de grado es el del 65 %, no el del 33 %. Con 64
  # años cumplidos y `Between33And65` no se cumple ninguna de las dos hipótesis de la letra a) y la
  # deducción es 0,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1962-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_16_Grado_65_U_Con_70_Anos:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_16_Grado_65_U_Con_70_Anos:
  # Art. 6.b): con 70 años y grado `AtLeast65` —«igual o superior al 65 %»— la deducción de la letra
  # a) pasa a ser la de 656 euros. Es la frontera del 65 % en el mismo caso de edad que la del 33 %,
  # para que el cambio de cuantía se vea con un solo dato distinto.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1956-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

## Artículo 6. Usuario de residencias públicas o concertadas

```catala
#[test]
declaration scope Test_W2CL08_Coder_17_Usuario_Residencia_Publica:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_17_Usuario_Residencia_Publica:
  # Art. 6, párrafo primero: la deducción es de quien no sea usuario de residencias públicas o
  # concertadas de la Comunidad. El mismo caso de la letra b) —66 años y grado del 65 % o más— vale
  # 656 euros si la respuesta es `false` y 0,00 si es `true`.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals true
  definition result.taxpayer_birth_date equals |1960-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

## Bases imponibles en cero, en un céntimo y negativas

El art. 10.1 no fija un mínimo de base: se compara la base imponible total menos el mínimo personal y
familiar contra el umbral y, por debajo de él, la deducción se aplica. Las bases negativas no se
recortan en `$0` porque la ley no lo manda para una base (ADR 003 §4.1).

```catala
#[test]
declaration scope Test_W2CL08_Coder_18_Bases_Cero:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_18_Bases_Cero:
  # Art. 10.1 en `$0`: las dos bases y el mínimo personal y familiar a cero dejan el perímetro en 0,00,
  # que no supera ninguno de los dos umbrales. La deducción del art. 6.b) se aplica íntegra.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1960-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_19_Base_Un_Centimo:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_19_Base_Un_Centimo:
  # Art. 10.1 en `$0.01`: un céntimo de base imponible general con el mínimo personal y familiar a
  # cero sigue muy por debajo del umbral y la deducción del art. 6.b) se aplica íntegra.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1960-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_20_Minimo_Un_Centimo:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_20_Minimo_Un_Centimo:
  # Art. 10.1 en el otro extremo del `$0.01`: con las dos bases a cero y un mínimo personal y familiar
  # de un céntimo, el perímetro es -0,01. El importe negativo no se recorta y el límite se cumple.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1960-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.01
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_21_Bases_Negativas_Individual:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_21_Bases_Negativas_Individual:
  # Bases imponibles negativas (arts. 48.a y 50.3 LIRPF conservan el signo): -5.000,00 - 1.000,00
  # menos un mínimo de 2.000,00 da -8.000,00, que no supera el umbral del art. 10.1 y deja la
  # deducción del art. 6.b) en 656,00 euros. El módulo no recorta las bases en `$0` (ADR 003 §4.1).
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1960-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_W2CL08_Coder_22_Bases_Negativas_Conjunta:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_W2CL08_Coder_22_Bases_Negativas_Conjunta:
  # Las mismas bases negativas en tributación conjunta: -20.000,00 no supera el umbral de 31.500 euros
  # del art. 10.1 y la deducción de la letra a) —70 años con grado del 33 % o más— se aplica.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1956-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals -$20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $300.00
```
