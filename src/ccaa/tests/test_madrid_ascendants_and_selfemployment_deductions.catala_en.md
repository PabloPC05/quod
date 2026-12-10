> Using Madrid_ascendants_and_selfemployment_deductions

# Tests (Coder) — W2-M-08 Deducción por cuidado de ascendientes y para el fomento del autoempleo de jóvenes menores de 35 años (arts. 7 bis y 16)

Los importes del ticket son **cuantías fijas**, no umbrales de comparación: 515,50 euros por
ascendiente (art. 7 bis.1) y 1.031 euros por el alta censal (art. 16). Ninguno se compara con una base,
así que no existe un `u - 0,01` / `u + 0,01` que los haga cambiar de lado y cada test afirma el
importe exacto que resulta del supuesto, como ya fija `test_madrid_birth_and_adoption_deductions` con
las cuantías del art. 4 y del art. 5.

Las fronteras que sí tienen dos lados en este módulo son tres:

- **La edad de 35 años del art. 16**, que se prueba en 34, 35 y 36 años (el punto que cambia de lado
  es `N` = 35, porque «menores de treinta y cinco años» es `taxpayer_age < 35`, ADR 003 §1.1) y en el
  extremo inferior 0.
- **El número de contribuyentes con derecho del art. 7 bis.2**: 1 (regla general del art. 7 bis.1),
  2, 3 y 4, que es donde el prorrateo «por partes iguales» y el redondeo único del ADR 003 §3.c.1
  cambian el céntimo (515,50 / 3 = 171,8333… → 171,83 y 1.031,00 / 3 = 343,6666… → 343,67).
- **El número de ascendientes con derecho**: 0 (frontera inferior, que da `$0`), 1 y 2.

Cubren además la clase de entrada del ticket, `zero_divisor`: `taxpayers_sharing_deduction = 0` está
fuera de contrato (la precondición es un entero ≥ 1) y la excepción del art. 7 bis.2 solo se aplica con
`> 1`, de modo que el cero se queda en la regla general del art. 7 bis.1 y nunca divide. Los dos
contadores se acotan además en su extremo negativo: una cuenta de ascendientes negativa deja el
importe en `$0` en lugar de publicar una deducción negativa que el art. 7 bis.1 no permite.

La frontera de los 65 años del art. 7 bis.1 no se prueba aquí: el título de derecho al mínimo por
ascendientes (edad, discapacidad, convivencia y rentas del art. 59 LIRPF) lo resuelve la Oleada 1 en
`Minimo_personal.AllowanceGeneratingAscendants` y el *scope* recibe ya depurado el número de
ascendientes con derecho (decisión 1 del módulo).

## Artículo 7 bis — deducción por cuidado de ascendientes

### Art. 7 bis.1 — cuantía por ascendiente sin prorrateo

```catala
#[test]
declaration scope Test_W2M08_Art7bis_Zero_Ascendants:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_W2M08_Art7bis_Zero_Ascendants:
  # Frontera inferior del número de ascendientes: sin ascendiente con derecho al mínimo del
  # art. 59 LIRPF no hay cuantía.
  definition result.entitled_ascendants_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ascendants_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M08_Art7bis_One_Ascendant:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_W2M08_Art7bis_One_Ascendant:
  # Art. 7 bis.1: 515,50 euros por un ascendiente, sin prorrateo (un solo contribuyente con
  # derecho, que es la regla general del art. 7 bis.1).
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ascendants_care_deduction = $515.50
```

```catala
#[test]
declaration scope Test_W2M08_Art7bis_Two_Ascendants:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_W2M08_Art7bis_Two_Ascendants:
  # La cuantía es por ascendiente: 2 x 515,50 = 1.031,00 euros.
  definition result.entitled_ascendants_count equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ascendants_care_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_W2M08_Art7bis_Three_Ascendants:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_W2M08_Art7bis_Three_Ascendants:
  # 3 x 515,50 = 1.546,50 euros, sin prorrateo.
  definition result.entitled_ascendants_count equals 3
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ascendants_care_deduction = $1,546.50
```

### Art. 7 bis.2 — prorrateo por partes iguales entre dos o más contribuyentes

```catala
#[test]
declaration scope Test_W2M08_Art7bis_One_Ascendant_Two_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_W2M08_Art7bis_One_Ascendant_Two_Taxpayers:
  # Art. 7 bis.2: «dos o más contribuyentes» prorratean por partes iguales. 515,50 / 2 = 257,75.
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.ascendants_care_deduction = $257.75
```

```catala
#[test]
declaration scope Test_W2M08_Art7bis_One_Ascendant_Three_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_W2M08_Art7bis_One_Ascendant_Three_Taxpayers:
  # 515,50 / 3 = 171,8333… euros: el redondeo al céntimo es único y se hace al final de la
  # cadena en `decimal` (ADR 003 §3.c.1), así que la parte de cada contribuyente es 171,83.
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.ascendants_care_deduction = $171.83
```

```catala
#[test]
declaration scope Test_W2M08_Art7bis_Two_Ascendants_Three_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_W2M08_Art7bis_Two_Ascendants_Three_Taxpayers:
  # 1.031,00 / 3 = 343,6666… euros: el céntimo que sube (343,67) fija que la división no se
  # hace en `money` antes de multiplicar por el número de ascendientes.
  definition result.entitled_ascendants_count equals 2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.ascendants_care_deduction = $343.67
```

```catala
#[test]
declaration scope Test_W2M08_Art7bis_One_Ascendant_Four_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_W2M08_Art7bis_One_Ascendant_Four_Taxpayers:
  # 515,50 / 4 = 128,875 euros: el medio céntimo se redondea hacia arriba (ADR 003 §3.d.1).
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.ascendants_care_deduction = $128.88
```

### Clase de entrada `zero_divisor` y contadores fuera de contrato

```catala
#[test]
declaration scope Test_W2M08_Art7bis_Sharing_Zero_Divisor:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_W2M08_Art7bis_Sharing_Zero_Divisor:
  # `zero_divisor`: cero contribuyentes con derecho está fuera de contrato (precondición entero
  # ≥ 1) y no divide, porque la excepción del art. 7 bis.2 exige «dos o más» (`> 1`).
  definition result.entitled_ascendants_count equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.ascendants_care_deduction = $515.50
```

```catala
#[test]
declaration scope Test_W2M08_Art7bis_Zero_Ascendants_Two_Taxpayers:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_W2M08_Art7bis_Zero_Ascendants_Two_Taxpayers:
  # El prorrateo se aplica sobre una cuantía nula: 0 / 2 = 0.
  definition result.entitled_ascendants_count equals 0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.ascendants_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M08_Art7bis_Negative_Ascendants:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_W2M08_Art7bis_Negative_Ascendants:
  # Contador negativo (fuera de contrato): se acota a cero y la deducción es `$0`, nunca negativa.
  definition result.entitled_ascendants_count equals -1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ascendants_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M08_Art7bis_Negative_Ascendants_Shared:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridAscendantsCareDeduction
scope Test_W2M08_Art7bis_Negative_Ascendants_Shared:
  # Contador negativo con prorrateo: -2 ascendientes acotados a 0, divididos entre 3 = `$0`.
  definition result.entitled_ascendants_count equals -2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.ascendants_care_deduction = $0.00
```

## Artículo 16 — deducción para el fomento del autoempleo de jóvenes menores de 35 años

### Frontera de la edad: 35 años cumplidos

```catala
#[test]
declaration scope Test_W2M08_Art16_Age_34:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_W2M08_Art16_Age_34:
  # «menores de treinta y cinco años»: con 34 años cumplidos se cumple el supuesto y con los tres
  # requisitos del párrafo segundo la deducción es 1.031 euros.
  definition result.taxpayer_age equals 34
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_W2M08_Art16_Age_35:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_W2M08_Art16_Age_35:
  # Frontera: quien ha cumplido los 35 años queda fuera de «menores de treinta y cinco años»
  # (`taxpayer_age < 35`, ADR 003 §1.1 y §1.3), aunque cumpla los tres requisitos restantes.
  definition result.taxpayer_age equals 35
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M08_Art16_Age_36:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_W2M08_Art16_Age_36:
  # Segundo punto por encima de la frontera: 36 años, sin deducción.
  definition result.taxpayer_age equals 36
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M08_Art16_Age_Zero:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_W2M08_Art16_Age_Zero:
  # Extremo inferior de la edad: 0 años cumplidos cumple «menores de treinta y cinco años».
  definition result.taxpayer_age equals 0
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $1,031.00
```

### Requisitos acumulativos del art. 16

```catala
#[test]
declaration scope Test_W2M08_Art16_Not_First_Registration:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_W2M08_Art16_Not_First_Registration:
  # «causen alta por primera vez»: un alta posterior a la primera no da derecho a la deducción.
  definition result.taxpayer_age equals 30
  definition result.first_census_registration equals false
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M08_Art16_Activity_Not_Mainly_In_Madrid:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_W2M08_Art16_Activity_Not_Mainly_In_Madrid:
  # «la actividad se desarrolle principalmente en el territorio de la Comunidad de Madrid».
  definition result.taxpayer_age equals 30
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals false
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M08_Art16_Registered_Exactly_One_Year:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_W2M08_Art16_Registered_Exactly_One_Year:
  # «se mantenga en el citado censo durante al menos un año desde el alta»: el año completo cumple
  # el requisito y el módulo no recalcula el plazo, lo recibe resuelto (decisión 8).
  definition result.taxpayer_age equals 30
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals true
  assertion result.young_selfemployment_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_W2M08_Art16_Not_Registered_One_Year:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_W2M08_Art16_Not_Registered_One_Year:
  # No mantenerse el año en el censo deja el supuesto fuera del art. 16: sin deducción.
  definition result.taxpayer_age equals 30
  definition result.first_census_registration equals true
  definition result.activity_mainly_in_madrid equals true
  definition result.registered_for_one_year equals false
  assertion result.young_selfemployment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M08_Art16_All_Requirements_Fail:
  output result scope Madrid_ascendants_and_selfemployment_deductions.MadridYoungSelfEmploymentDeduction
scope Test_W2M08_Art16_All_Requirements_Fail:
  # Extremo contrario: ningún requisito del art. 16 se cumple.
  definition result.taxpayer_age equals 40
  definition result.first_census_registration equals false
  definition result.activity_mainly_in_madrid equals false
  definition result.registered_for_one_year equals false
  assertion result.young_selfemployment_deduction = $0.00
```
