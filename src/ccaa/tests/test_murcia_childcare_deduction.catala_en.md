> Using Murcia_childcare_deduction
> Using Fiscal_types

# Tests (Coder) — W2-MU-06 Deducción por gastos de guardería del primer ciclo de educación infantil

Los umbrales del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$30,000.00` | art. 1.Tres.4, tributación individual | `$29,999.99`, `$30,000.00`, `$30,000.01` |
| `$50,000.00` | art. 1.Tres.4, tributación conjunta | `$49,999.99`, `$50,000.00`, `$50,000.01` |
| `$1,000.00` | art. 1.Tres.3, tope por descendiente | `$999.99`, `$1,000.00`, `$1,000.01` |
| `20 %` | art. 1.Tres.1, porcentaje de deducción | 1.234,56 al 20 % = 246,91; 0,01 al 20 % = 0,00 |

El límite autónomo es `[$0.00, $1,000.00]` y se mide por descendiente: el punto `$1,000.01` no lo
alcanza un solo descendiente —el tope lo impide—, así que se compone con dos, el primero agotando su
tope y el segundo aportando el 20 % de 0,05. El tope del apartado 3 se divide entre los declarantes
con derecho (apartado 5 y duda D-15 de la spec congelada), de modo que con dos declarantes las
fronteras del tope son `$499.99`, `$500.00` y `$500.01`, y ese último tampoco es alcanzable por un
solo descendiente. El `$0` se prueba en `$0.00` y en `$0.01` donde la magnitud es un gasto.

Las tres clases de entrada del ticket se cubren así: `negative_money`, con un gasto negativo —que el
`Money.max` deja en `$0` en lugar de restar de los demás descendientes—, con una beca negativa y con
bases imponibles negativas, que se conservan con su signo y no retiran el derecho (arts. 48.a y 50.3
LIRPF, ADR 003 §4.1); `empty_and_singleton_list`, con la lista vacía y con listas de un solo
descendiente; y `zero_divisor`, con `taxpayers_sharing_deduction` a 0 en el prorrateo del apartado 5,
precondición «entero >= 1» que el módulo blinda con `Integer.max`.

Los importes esperados están calculados a mano desde el art. 1.Tres, sin ejecutar el módulo. Cada
deducción se compone en `decimal` y se convierte a `money` una sola vez al final (ADR 003 §3.c.1 y
§3.d.1), de modo que el 20 % de un gasto con fracción de céntimo redondea al céntimo más próximo.

## Art. 1.Tres.1 — el 20 por 100

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres1_Veinte_Por_Ciento:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres1_Veinte_Por_Ciento:
  # Art. 1.Tres.1: 20 por 100 de 1.234,56 euros satisfechos en una guardería del primer ciclo de
  # educación infantil, sin becas, un solo declarante y base imponible muy por debajo del límite del
  # apartado 4: 246,91 (0,2 × 1.234,56 = 246,912, redondeado al céntimo más próximo).
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,234.56 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $246.91
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres1_Gasto_Cero:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres1_Gasto_Cero:
  # Extremo inferior de la base: un gasto de 0,00 euros no genera deducción, 0,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $0.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres1_Gasto_Un_Centimo:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres1_Gasto_Un_Centimo:
  # Frontera `$0.01`: el 20 por 100 de 0,01 euros es 0,002 y redondea a 0,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $0.01 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres2_Minora_Por_Becas:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres2_Minora_Por_Becas:
  # Art. 1.Tres.2: la base se minora en las becas y ayudas de cualquier Administración Pública:
  # 3.000,00 de gasto menos 1.000,00 de beca son 2.000,00, y el 20 por 100 son 400,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $3,000.00 -- public_scholarship_amount: $1,000.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres2_Beca_Mayor_Que_El_Gasto:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres2_Beca_Mayor_Que_El_Gasto:
  # Art. 1.Tres.2 con la beca por encima del gasto: la base de ese descendiente se acota en 0,00
  # y no resta de los demás (ADR 003 §4.1).
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $500.00 -- public_scholarship_amount: $2,000.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

## Art. 1.Tres.3 — tope de 1.000 euros por descendiente

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres3_Tope_999_99:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres3_Tope_999_99:
  # Frontera inferior del tope del apartado 3: el 20 por 100 de 4.999,95 euros son 999,99 y el
  # tope de 1.000,00 todavía no muerde.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $4,999.95 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $999.99
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres3_Tope_1000_00:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres3_Tope_1000_00:
  # El tope exacto del apartado 3: el 20 por 100 de 5.000,00 euros son 1.000,00 y el límite no
  # recorta por debajo.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres3_Tope_Muerde:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres3_Tope_Muerde:
  # El tope muerde: el 20 por 100 de 6.000,00 euros son 1.200,00 y la deducción se queda en
  # 1.000,00, que es el máximo «por cada uno de los hijos o descendientes».
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $6,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres3_Tope_1000_01_Por_Descendiente:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres3_Tope_1000_01_Por_Descendiente:
  # Frontera superior del tope: 1.000,01 euros no los da un solo descendiente —el tope los impide—
  # pero sí la suma de dos, el primero agotando su tope (20 por 100 de 5.000,00 acotado en 1.000,00)
  # y el segundo aportando el 20 por 100 de 0,05 = 0,01. El tope es por descendiente y no por
  # deducción.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 };
     Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $0.05 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.01
```

## Art. 1.Tres.4 — límite de base imponible (30.000 individual)

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres4_Individual_29999_99:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres4_Individual_29999_99:
  # Frontera inferior del límite individual: 29.999,99 euros de base imponible general no superan
  # los 30.000,00 y la deducción es el 20 por 100 de 1.000,00 = 200,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres4_Individual_30000_00:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres4_Individual_30000_00:
  # El límite exacto del apartado 4 en individual: «no supere la cantidad de 30.000 euros» es `<=`
  # (ADR 003 §1.1), así que 30.000,00 dan derecho a los 200,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres4_Individual_30000_01:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres4_Individual_30000_01:
  # Frontera superior del límite individual: 30.000,01 euros lo superan por un céntimo y retiran el
  # derecho, 0,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres4_Individual_Suma_Con_Ahorro_30000_01:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres4_Individual_Suma_Con_Ahorro_30000_01:
  # El apartado 4 compara la **suma** de las dos bases: 25.000,00 generales más 5.000,01 del ahorro
  # son 30.000,01 y no hay deducción, aunque la base general sola esté por debajo del límite.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres4_Individual_Conjunta_No_Aplica:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres4_Individual_Conjunta_No_Aplica:
  # El límite depende de la modalidad: 40.000,00 euros en declaración individual superan los
  # 30.000,00 (aunque estén por debajo de los 50.000,00 de la conjunta), 0,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

## Art. 1.Tres.4 — límite de base imponible (50.000 conjunta)

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres4_Conjunta_49999_99:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres4_Conjunta_49999_99:
  # Frontera inferior del límite conjunto: 49.999,99 euros no superan los 50.000,00 y la deducción
  # es el 20 por 100 de 1.000,00 = 200,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $49,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres4_Conjunta_50000_00:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres4_Conjunta_50000_00:
  # El límite exacto del apartado 4 en conjunta: 50.000,00 euros dan derecho a los 200,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres4_Conjunta_50000_01:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres4_Conjunta_50000_01:
  # Frontera superior del límite conjunto: 50.000,01 euros lo superan por un céntimo y retiran el
  # derecho, 0,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $50,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

## Art. 1.Tres.5 — prorrateo entre los declarantes con derecho

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres5_Un_Solo_Declarante:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres5_Un_Solo_Declarante:
  # Sin prorrateo (un solo declarante con derecho) el tope del apartado 3 es el íntegro: el 20 por
  # 100 de 3.000,00 euros son 600,00 y el tope de 1.000,00 no muerde.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $3,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres5_Dos_Declarantes:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres5_Dos_Declarantes:
  # Art. 1.Tres.5: el tope de 1.000,00 euros por descendiente «se prorrateará por partes iguales»,
  # así que con dos declarantes con derecho cada uno aplica 500,00 (Manual 2025, duda D-15): el 20
  # por 100 de 3.000,00 son 600,00, acotados en 500,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $3,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres5_Tope_499_99:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres5_Tope_499_99:
  # Frontera inferior del tope prorrateado entre dos declarantes: el 20 por 100 de 2.499,95 euros
  # son 499,99 y el tope de 500,00 todavía no muerde.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $2,499.95 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres5_Tope_500_00:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres5_Tope_500_00:
  # El tope prorrateado exacto: el 20 por 100 de 2.500,00 euros son 500,00 y el límite no recorta
  # por debajo.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $2,500.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres5_Tope_500_01:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres5_Tope_500_01:
  # Frontera superior del tope prorrateado: el 20 por 100 de 2.500,05 son 500,01 y el tope de
  # 500,00 los deja en 500,00. Es el prorrateo del tope, no del gasto: el importe satisfecho entra
  # ya repartido por el llamador.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $2,500.05 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2MU06_Art1Tres5_Divisor_Cero:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Art1Tres5_Divisor_Cero:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` vale 0, que es un dato fuera de contrato del
  # llamador (entero >= 1); el divisor se acota con `Integer.max` y el tope vuelve a ser el íntegro
  # de 1.000,00: el 20 por 100 de 1.000,00 son 200,00 sin ninguna división por cero.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.childcare_deduction = $200.00
```

## Listas — extremos del recorrido

```catala
#[test]
declaration scope Test_W2MU06_Lista_Vacia:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin descendientes con derecho al mínimo del art. 58 LIRPF la
  # lista está vacía y la deducción es 0,00.
  definition result.descendants equals
    []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU06_Lista_Un_Solo_Descendiente:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Lista_Un_Solo_Descendiente:
  # Clase `empty_and_singleton_list`: una lista de un solo descendiente con un gasto de 1.000,00
  # euros da el 20 por 100, 200,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $200.00
```

## Importes negativos

```catala
#[test]
declaration scope Test_W2MU06_Gasto_Negativo:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Gasto_Negativo:
  # Clase `negative_money`: un gasto negativo es un dato fuera de dominio que no puede producir una
  # deducción negativa; el suelo de cada sumando lo deja en 0,00 (ADR 003 §4.1).
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: -$1,234.56 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU06_Beca_Negativa:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Beca_Negativa:
  # Clase `negative_money`: una beca negativa es un dato fuera de dominio y aumenta la base en lugar
  # de minorarla: 1.000,00 de gasto menos -500,00 de beca son 1.500,00 y el 20 por 100, 300,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: -$500.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU06_Bases_Imponibles_Negativas:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_W2MU06_Bases_Imponibles_Negativas:
  # Clase `negative_money`: la base imponible general negativa se conserva con su signo (arts. 48.a
  # y 50.3 LIRPF, ADR 003 §4.1), la suma baja y el límite del apartado 4 se cumple: 200,00.
  definition result.descendants equals
    [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $200.00
```
