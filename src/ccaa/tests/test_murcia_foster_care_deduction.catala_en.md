> Using Murcia_foster_care_deduction
> Using Fiscal_types

# Tests (Coder) — W2-MU-13 Deducción por acogimiento no remunerado de mayores de 65 años y personas con discapacidad

La cuantía del ticket es un **importe fijo** —600 euros por cada persona acogida (art. 1.Doce.1)—, no
un umbral que se compare con una base: se suma y se prorratea, así que cada test afirma el importe
exacto que resulta del supuesto y no hay `u - 0,01` / `u + 0,01` sobre ella.

Los umbrales que sí existen en el texto son:

- **183 días** de convivencia («durante más de ciento ochenta y tres días al año», art. 1.Doce.1): el
  umbral es un entero, así que la frontera se prueba con `182` (por debajo), `183` (el umbral exacto,
  que **no** da derecho porque la fórmula es «más de») y `184` (por encima), que es el `u-1` / `u` /
  `u+1` de un rango entero (ADR 003 §1.1 y §1.2.4).
- **65 años** de edad («mayor de sesenta y cinco años», art. 1.Doce.1 y 1.Doce.2): «mayor de» es edad
  cumplida `>= 65` (ADR 002 y ADR 003 §1.3), así que la frontera se prueba con `64`, `65` y `66`.
- **33 por 100** de discapacidad («discapacidad igual o superior al 33 por 100», art. 1.Doce.1): la
  frontera llega como `Fiscal_types.DisabilityLevel` (art. 60.3 LIRPF) y sus tres constructores son
  los tres puntos: `None` (por debajo del 33 %), `Between33And65` (el 33 %) y `AtLeast65` (por encima).

Clases de entrada obligatorias del ticket:

- `zero_divisor`: `taxpayers_sharing_deduction = 0` es un valor fuera de contrato (la precondición es
  un entero ≥ 1) y la guarda `Integer.max of (…, 1)` lo convierte en un divisor 1.
- `empty_and_singleton_list`: lista vacía de personas acogidas y listas de un solo elemento.
- `negative_money`: contadores negativos —días de convivencia y contribuyentes— que no producen
  ningún importe negativo; la deducción nunca invierte el signo.

Casos propios de estos apartados: la exclusión del art. 1.Doce.2, que solo alcanza al acogido mayor de
65 años ligado por consanguinidad o afinidad de grado igual o inferior al cuarto —una persona con
discapacidad menor de 65 años ligada por ese parentesco sí genera derecho—, y el prorrateo del
art. 1.Doce.3, que reparte los 600 euros por partes iguales entre los contribuyentes con derecho.

## Art. 1.Doce.1 — umbral de 183 días

```catala
#[test]
declaration scope Test_W2MU13_Coder_Empty_List:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Empty_List:
  # Clase `empty_and_singleton_list`, extremo vacío: sin personas acogidas no hay ninguna
  # cuantía que sumar y la deducción es cero.
  definition result.fostered_persons equals []
  assertion result.unpaid_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_182_Days:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_182_Days:
  # Frontera `u-1` del umbral de 183 días: con 182 días de convivencia no se alcanza el
  # «más de ciento ochenta y tres días» del art. 1.Doce.1 y no hay deducción.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 70
       -- disability_level: None
       -- cohabitation_days: 182
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_183_Days:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_183_Days:
  # Frontera `u` del umbral: el precepto exige «más de» 183 días, de modo que los 183
  # exactos quedan fuera (ADR 003 §1.1) y la deducción es cero.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 70
       -- disability_level: None
       -- cohabitation_days: 183
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_184_Days:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_184_Days:
  # Frontera `u+1` del umbral y clase `empty_and_singleton_list` en su extremo de un solo
  # elemento: 184 días de convivencia dan los 600 euros del art. 1.Doce.1.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 70
       -- disability_level: None
       -- cohabitation_days: 184
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $600.00
```

## Art. 1.Doce.1 — umbral de 65 años

```catala
#[test]
declaration scope Test_W2MU13_Coder_Age_64:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Age_64:
  # Frontera `u-1` de la edad: 64 años cumplidos sin discapacidad acreditada no alcanzan el
  # «mayor de sesenta y cinco años» del art. 1.Doce.1 y no hay deducción.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 64
       -- disability_level: None
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_Age_65:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Age_65:
  # Frontera `u` de la edad: «mayor de sesenta y cinco años» es edad cumplida `>= 65`
  # (ADR 002 y ADR 003 §1.3), así que los 65 exactos sí dan los 600 euros.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 65
       -- disability_level: None
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_Age_66:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Age_66:
  # Frontera `u+1` de la edad: 66 años cumplidos dan la cuantía íntegra.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 66
       -- disability_level: None
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $600.00
```

## Art. 1.Doce.1 — umbral del 33 por 100 de discapacidad

```catala
#[test]
declaration scope Test_W2MU13_Coder_Disability_None:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Disability_None:
  # Frontera por debajo del 33 por 100: `None` es el grado inferior al 33 por 100 del
  # art. 60.3 LIRPF y, sin alcanzar los 65 años, no da derecho a la deducción.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 50
       -- disability_level: None
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_Disability_33:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Disability_33:
  # Frontera del 33 por 100 exacto: `Between33And65` es «igual o superior al 33 por 100»
  # y da los 600 euros aunque la persona acogida no llegue a los 65 años.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 50
       -- disability_level: Between33And65
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_Disability_AtLeast65:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Disability_AtLeast65:
  # Frontera por encima del 33 por 100: `AtLeast65` también es «igual o superior al 33 por
  # 100» y da la misma cuantía.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 50
       -- disability_level: AtLeast65
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $600.00
```

## Art. 1.Doce.1 y 2 — ayudas de la Comunidad y parentesco

```catala
#[test]
declaration scope Test_W2MU13_Coder_Regional_Subsidies:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Regional_Subsidies:
  # Art. 1.Doce.1: el acogimiento «no diera lugar a la obtención de ayudas o subvenciones de
  # la Comunidad de Autónoma de la Región de Murcia». Con ayudas percibidas no hay deducción.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 70
       -- disability_level: None
       -- cohabitation_days: 200
       -- received_regional_subsidies: true
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_Kinship_Excludes_Elderly:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Kinship_Excludes_Elderly:
  # Art. 1.Doce.2: «No se podrá practicar la presente deducción en el supuesto de
  # acogimiento de mayores de sesenta y cinco años, cuando el acogido esté ligado al
  # contribuyente por un vínculo de parentesco … de grado igual o inferior al cuarto».
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 70
       -- disability_level: None
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: true
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_Kinship_Keeps_Disabled_Under_65:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Kinship_Keeps_Disabled_Under_65:
  # Art. 1.Doce.2 limita la exclusión al supuesto de acogimiento de mayores de 65 años: una
  # persona con discapacidad del 33 por 100 ligada por parentesco de grado igual o inferior
  # al cuarto sí genera derecho.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 50
       -- disability_level: Between33And65
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: true
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $600.00
```

## Art. 1.Doce.3 — prorrateo por partes iguales

```catala
#[test]
declaration scope Test_W2MU13_Coder_Two_Taxpayers:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Two_Taxpayers:
  # Art. 1.Doce.3: cuando la persona acogida genera el derecho para más de un contribuyente,
  # «el importe de la misma se prorrateará por partes iguales»: 600,00 ÷ 2 = 300,00.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 70
       -- disability_level: None
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 2
     }]
  assertion result.unpaid_foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_Three_Taxpayers:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Three_Taxpayers:
  # Art. 1.Doce.3 con tres contribuyentes con derecho: 600,00 ÷ 3 = 200,00 exactos.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 70
       -- disability_level: None
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 3
     }]
  assertion result.unpaid_foster_care_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_Seven_Taxpayers:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Seven_Taxpayers:
  # Art. 1.Doce.3 con siete contribuyentes: 600,00 ÷ 7 = 85,714285… y la conversión a `money`
  # redondea una sola vez al céntimo más próximo (ADR 003 §3.d): 85,71.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 70
       -- disability_level: None
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 7
     }]
  assertion result.unpaid_foster_care_deduction = $85.71
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_Two_Persons_Same_Share:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Two_Persons_Same_Share:
  # Art. 1.Doce.1 y 3: dos personas acogidas, cada una con dos contribuyentes con derecho.
  # 600,00 ÷ 2 = 300,00 por persona; la deducción suma 600,00.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 70
       -- disability_level: None
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 2
     };
     Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 50
       -- disability_level: AtLeast65
       -- cohabitation_days: 365
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: true
       -- taxpayers_sharing_deduction: 2
     }]
  assertion result.unpaid_foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_Only_Qualifying_Persons_Count:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Only_Qualifying_Persons_Count:
  # Art. 1.Doce.1 y 2: de tres personas acogidas solo una cumple las condiciones —la primera
  # convive 183 días exactos, la tercera percibe ayudas de la Comunidad—, así que la
  # deducción es la cuantía de la que sí tiene derecho.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 70
       -- disability_level: None
       -- cohabitation_days: 183
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     };
     Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 68
       -- disability_level: None
       -- cohabitation_days: 184
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     };
     Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 72
       -- disability_level: None
       -- cohabitation_days: 300
       -- received_regional_subsidies: true
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $600.00
```

## Clase `zero_divisor` y contadores negativos

```catala
#[test]
declaration scope Test_W2MU13_Coder_Zero_Taxpayers:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Zero_Taxpayers:
  # Clase `zero_divisor`: cero contribuyentes está fuera de la precondición (entero ≥ 1) y
  # la guarda `Integer.max of (…, 1)` deja el divisor en 1, de modo que el importe queda
  # entero en lugar de dividir por cero.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 70
       -- disability_level: None
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 0
     }]
  assertion result.unpaid_foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_Negative_Taxpayers:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Negative_Taxpayers:
  # Clase `negative_money`: un número negativo de contribuyentes está fuera de contrato y la
  # guarda `Integer.max of (…, 1)` lo lleva a 1. Se fija además que la deducción no puede
  # salir negativa por el signo del divisor: es $600.00 y en ningún caso -$600.00.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 70
       -- disability_level: None
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: -2
     }]
  assertion result.unpaid_foster_care_deduction = $600.00
  assertion result.unpaid_foster_care_deduction != -$600.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_Negative_Days:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Negative_Days:
  # Clase `negative_money`: un número negativo de días de convivencia es un dato fuera de
  # dominio que el precepto no regula; no alcanza el umbral «más de 183 días» y la persona no
  # genera deducción, sin que el `scope` recorte el contador a cero (ADR 003 §4.4). La
  # deducción no es negativa: es $0.00 y no -$600.00.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: 70
       -- disability_level: None
       -- cohabitation_days: -1
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $0.00
  assertion result.unpaid_foster_care_deduction != -$600.00
```

```catala
#[test]
declaration scope Test_W2MU13_Coder_Negative_Age:
  output result scope Murcia_foster_care_deduction.MurciaUnpaidFosterCareDeduction

scope Test_W2MU13_Coder_Negative_Age:
  # Una edad negativa está fuera de dominio y no alcanza el umbral de 65 años; sin
  # discapacidad acreditada tampoco entra por la otra rama del art. 1.Doce.1, así que no hay
  # deducción y el importe no se vuelve negativo.
  definition result.fostered_persons equals
    [Murcia_foster_care_deduction.MurciaFosterCarePerson {
       -- age: -1
       -- disability_level: None
       -- cohabitation_days: 200
       -- received_regional_subsidies: false
       -- fourth_degree_or_closer_kinship: false
       -- taxpayers_sharing_deduction: 1
     }]
  assertion result.unpaid_foster_care_deduction = $0.00
  assertion result.unpaid_foster_care_deduction != -$600.00
```
