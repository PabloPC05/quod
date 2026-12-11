> Using Asturias_childcare_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AS-10 Gastos de descendientes en centros de cero a tres años y cuidado de descendientes hasta 25 años (arts. 14 bis y 14 duodecies)

Los umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$26,000.00` | art. 14 bis.3, tributación individual sin residencia en los concejos | `$25,999.99`, `$26,000.00`, `$26,000.01` |
| `$37,000.00` | art. 14 bis.3, tributación conjunta sin residencia en los concejos | `$36,999.99`, `$37,000.00`, `$37,000.01` |
| `$35,000.00` | art. 14 bis.3 con residencia en los concejos y art. 14 duodecies.2, individual | `$34,999.99`, `$35,000.00`, `$35,000.01` |
| `$45,000.00` | art. 14 bis.3 con residencia en los concejos y art. 14 duodecies.2, conjunta | `$44,999.99`, `$45,000.00`, `$45,000.01` |
| `$500.00` | art. 14 bis.1, «con el límite de 500 euros anuales por cada descendiente» | `$499.99`, `$500.00`, `$500.01` |
| `$1,000.00` | art. 14 bis.2, «con un límite de 1.000 euros anuales» | `$999.99`, `$1,000.00`, `$1,000.01` |

Los dos porcentajes —«el 15 por ciento» del art. 14 bis.1 y «el 30 por ciento» del art. 14 bis.2— se
prueban con el mismo gasto de 1.000,00 euros, de modo que la única diferencia entre los dos casos es
la residencia en los concejos del apartado 2. Las dos edades del ticket no son importes: los «3 años»
del art. 14 bis.4 entran por `qualifying_months`, que es el número de meses en que se cumplen los
requisitos —12 si se cumplen todo el año y el mes del tercer cumpleaños incluido, como precisa el
Manual práctico de Renta 2025—, y los «26 años» del art. 14 duodecies.3 entran por
`descendant_qualifying_months`, contados hasta el mes anterior al vigésimo sexto cumpleaños. Los dos
se prueban en 12, en su mitad y en 0, que es el extremo inferior de la escala de meses.

El tope de 500,00 o 1.000,00 euros es **por descendiente**, así que su frontera superior es
inalcanzable con un solo descendiente —el tope lo impide— y se mide sumando dos: 500,00 + 0,01 y
1.000,00 + 0,01. El `$0` se prueba en `$0.00` y en `$0.01` donde la magnitud es un gasto, una ayuda o
una base imponible.

Las tres clases de entrada del ticket se cubren así: `empty_and_singleton_list`, con las dos listas
vacías y con listas de un solo descendiente en los dos *scope*; `negative_money`, con un gasto
negativo —que el `Decimal.max` deja en `$0` en lugar de restar de los demás descendientes—, con una
ayuda percibida negativa y con bases imponibles negativas, que se conservan con su signo y no retiran
el derecho (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1); y `zero_divisor`, con
`taxpayers_sharing_deduction` a 0 en los dos prorrateos —precondición «entero >= 1» que el módulo
blinda con `Integer.max`—.

Los importes esperados están calculados a mano desde los arts. 14 bis y 14 duodecies, sin ejecutar el
módulo. Cada deducción se compone en `decimal` y se convierte a `money` una sola vez al final (ADR 003
§3.c.1 y §3.d.1), de modo que el 15 % o el 30 % de un gasto con fracción de céntimo se redondea al
céntimo más próximo, medio céntimo al alza.

## Art. 14 bis.1 — el 15 por ciento y el tope de 500 euros por descendiente

```catala
#[test]
declaration scope Test_W2AS10_Art14bis1_Quince_Por_Ciento:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis1_Quince_Por_Ciento:
  # Art. 14 bis.1: 15 por ciento de 1.000,00 euros satisfechos en un centro de cero a tres años, con
  # un descendiente que cumple los requisitos los doce meses, un solo contribuyente con derecho y la
  # base imponible muy por debajo de los 26.000 euros del apartado 3: 150,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis1_Tope_499_99:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis1_Tope_499_99:
  # Frontera inferior del tope del apartado 1: el 15 por ciento de 3.333,27 euros son 499,9905, que
  # se redondea al céntimo más próximo, 499,99. El tope de 500,00 todavía no muerde.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $3,333.27 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis1_Tope_500_00:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis1_Tope_500_00:
  # El tope exacto del apartado 1: el 15 por ciento de 4.000,00 euros son 600,00, que el límite de
  # «500 euros anuales por cada descendiente» deja en 500,00 y no recorta por debajo.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $4,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis1_Tope_500_01_Por_Descendiente:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis1_Tope_500_01_Por_Descendiente:
  # Frontera superior del tope: 500,01 euros no los da un solo descendiente —el tope los impide—,
  # pero sí la suma de dos, el primero agotando su tope (600,00 de 15 por ciento acotados en 500,00) y
  # el segundo aportando 15 por ciento de 0,07 = 0,0105: 500,0105 redondea a 500,01. El tope es por
  # descendiente y no por deducción.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $4,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 };
     Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $0.07 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $500.01
```

## Art. 14 bis.2 — el 30 por ciento y el tope de 1.000 euros en los concejos en riesgo de despoblamiento

```catala
#[test]
declaration scope Test_W2AS10_Art14bis2_Treinta_Por_Ciento:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis2_Treinta_Por_Ciento:
  # Art. 14 bis.2: el mismo gasto de 1.000,00 euros del primer caso, con residencia habitual en un
  # concejo en riesgo de despoblamiento o en crisis demográfica: el porcentaje pasa del 15 al 30 por
  # ciento y la deducción de 150,00 a 300,00. El tope de 1.000,00 no muerde.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis2_Tope_999_99:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis2_Tope_999_99:
  # Frontera inferior del tope del apartado 2: el 30 por ciento de 3.333,30 euros son 999,99, por
  # debajo de los 1.000,00 que el precepto fija para los concejos del apartado 2.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $3,333.30 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $999.99
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis2_Tope_1000_00:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis2_Tope_1000_00:
  # El tope exacto del apartado 2: el 30 por ciento de 4.000,00 euros son 1.200,00, que el límite de
  # «1.000 euros anuales» deja en 1.000,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $4,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis2_Tope_1000_01_Por_Descendiente:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis2_Tope_1000_01_Por_Descendiente:
  # Frontera superior del tope del apartado 2: el primer descendiente agota su tope (1.200,00 de 30
  # por ciento acotados en 1.000,00) y el segundo aporta 30 por ciento de 0,03 = 0,009; la suma
  # 1.000,009 redondea a 1.000,01 en la única conversión a `money`.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $4,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 };
     Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $0.03 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.01
```

## Art. 14 bis.3 — el límite de base imponible y su elevación en los concejos del apartado 2

```catala
#[test]
declaration scope Test_W2AS10_Art14bis3_Individual_25999_99:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis3_Individual_25999_99:
  # Art. 14 bis.3: 25.999,99 + 0,00 = 25.999,99 euros, por debajo de los 26.000 del límite individual,
  # así que el derecho se mantiene y la deducción es 15 por ciento de 1.000,00 = 150,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $25,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis3_Individual_26000_00:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis3_Individual_26000_00:
  # «No resulte superior a 26.000 euros» es `<=` (ADR 003 §1.1): 20.000,00 + 6.000,00 = 26.000,00
  # exactos, con la base repartida entre la general y la del ahorro, dan derecho a los 150,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis3_Individual_26000_01:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis3_Individual_26000_01:
  # Un céntimo por encima del límite individual retira la deducción: 26.000,01 euros de base
  # imponible dejan la deducción en 0,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $26,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis3_Conjunta_36999_99:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis3_Conjunta_36999_99:
  # Art. 14 bis.3 en tributación conjunta: 36.999,99 euros, por debajo de los 37.000 del límite, con
  # 150,00 de deducción.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $36,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis3_Conjunta_37000_00:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis3_Conjunta_37000_00:
  # 37.000,00 euros exactos en conjunta dan derecho (ADR 003 §1.1), y la base repartida entre las dos
  # bases imponibles no cambia el resultado: 150,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis3_Conjunta_37000_01:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis3_Conjunta_37000_01:
  # 37.000,01 euros en conjunta superan el límite del art. 14 bis.3: la deducción es 0,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $37,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis3_Concejos_Individual_34999_99:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis3_Concejos_Individual_34999_99:
  # Art. 14 bis.3, párrafo segundo: con residencia en los concejos del apartado 2 el límite individual
  # sube a 35.000 euros. Con 34.999,99 el derecho se mantiene y el 30 por ciento de 1.000,00 son
  # 300,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis3_Concejos_Individual_35000_00:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis3_Concejos_Individual_35000_00:
  # 35.000,00 euros exactos con residencia en los concejos: el límite se cumple y la deducción es
  # 300,00. La misma base sin residencia en los concejos no tendría derecho (26.000 del apartado 3), y
  # esa es la diferencia que discrimina el párrafo segundo.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis3_Concejos_Individual_35000_01:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis3_Concejos_Individual_35000_01:
  # 35.000,01 euros con residencia en los concejos superan su límite individual: deducción 0,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis3_Concejos_Conjunta_44999_99:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis3_Concejos_Conjunta_44999_99:
  # El límite conjunto de los concejos del apartado 2 es de 45.000 euros: con 44.999,99 el derecho se
  # mantiene y la deducción es 300,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis3_Concejos_Conjunta_45000_00:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis3_Concejos_Conjunta_45000_00:
  # 45.000,00 euros exactos en conjunta con residencia en los concejos dan derecho: 300,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis3_Concejos_Conjunta_45000_01:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis3_Concejos_Conjunta_45000_01:
  # 45.000,01 euros en conjunta con residencia en los concejos superan el límite: 0,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

## Art. 14 bis.4 — el prorrateo por meses del período en que el menor cumple los tres años

```catala
#[test]
declaration scope Test_W2AS10_Art14bis4_Seis_Meses:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis4_Seis_Meses:
  # Art. 14 bis.4: el menor cumple los tres años a mitad del período y solo seis meses cumplen los
  # requisitos. La deducción y su límite se prorratean: 15 por ciento de 1.000,00 = 150,00, por 6/12 =
  # 75,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 6 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis4_Mes_Del_Cumpleanos:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis4_Mes_Del_Cumpleanos:
  # El Manual práctico de Renta 2025 precisa que el mes en que el menor cumple los tres años computa:
  # con cuatro meses —enero a abril, con el cumpleaños en abril— la deducción es 150,00 × 4/12 = 50,00,
  # y no 150,00 × 3/12 = 37,50.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 4 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis4_Meses_Cero:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis4_Meses_Cero:
  # Ningún mes con derecho en el período: la deducción es 0,00 aunque el gasto sea de 1.000,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 0 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis4_Tope_Prorrateado_Por_Meses:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis4_Tope_Prorrateado_Por_Meses:
  # El apartado 4 prorratea «la deducción y el límite a la misma», los dos a la vez: con residencia en
  # los concejos, el 30 por ciento de 4.000,00 son 1.200,00, el tope de 1.000,00 lo deja en 1.000,00 y
  # seis meses lo prorratean a 500,00. Si el cociente de meses se aplicara solo al gasto antes del
  # tope, el resultado sería 600,00; si se aplicara solo al tope, 250,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $4,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 6 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $500.00
```

## Art. 14 bis.5 — la minoración por las ayudas del Principado

```catala
#[test]
declaration scope Test_W2AS10_Art14bis5_Ayuda_Minora:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis5_Ayuda_Minora:
  # Art. 14 bis.5: la deducción de 150,00 se minora en los 50,00 de ayudas del Principado asociadas
  # al mismo cuidado: 100,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $50.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis5_Ayuda_Mayor_Que_La_Deduccion:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis5_Ayuda_Mayor_Que_La_Deduccion:
  # Una ayuda de 200,00 euros sobre una deducción de 150,00 deja el sumando en 0,00: la deducción en
  # cuota no puede ser negativa (ADR 003 §4.1).
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $200.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis5_Ayuda_Sobre_La_Deduccion_Ya_Limitada:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis5_Ayuda_Sobre_La_Deduccion_Ya_Limitada:
  # El Manual práctico de Renta 2025 precisa que la minoración del apartado 5 va sobre la deducción ya
  # limitada: 15 por ciento de 4.000,00 = 600,00, acotado en el tope de 500,00, menos 100,00 de ayudas
  # = 400,00. Restar la ayuda antes del tope daría 500,00, así que el caso discrimina el orden.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $4,000.00 -- regional_aid_for_same_care: $100.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis5_Ayuda_Solo_En_Su_Descendiente:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis5_Ayuda_Solo_En_Su_Descendiente:
  # La minoración es «por cada descendiente»: las 300,00 de ayuda del primero dejan su sumando en
  # 0,00 y no tocan el segundo, que aporta sus 150,00. La deducción es 150,00 y no 0,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $300.00 -- qualifying_months: 12 };
     Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

## Art. 14 bis.6 — el prorrateo por partes iguales

```catala
#[test]
declaration scope Test_W2AS10_Art14bis6_Dos_Contribuyentes:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis6_Dos_Contribuyentes:
  # Art. 14 bis.6: dos contribuyentes con derecho sobre el mismo menor se reparten la deducción de
  # 150,00 por partes iguales: 75,00 cada uno.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis6_Tres_Contribuyentes_Suma_Exacta:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis6_Tres_Contribuyentes_Suma_Exacta:
  # Tres contribuyentes con derecho: 150,00 / 3 = 50,00 exactos, de modo que la deducción se reparte
  # entera y sin céntimos perdidos.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.childcare_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis6_Acotar_Antes_De_Prorratear:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis6_Acotar_Antes_De_Prorratear:
  # Lo que se reparte es la deducción ya acotada en su tope, no la base de gasto por cabeza: 15 por
  # ciento de 4.000,00 = 600,00, acotado en 500,00, repartido entre dos = 250,00. Prorratear el gasto
  # antes del tope daría 300,00 a cada uno y 600,00 de deducción total, por encima del límite legal
  # del apartado 1 (ADR 007 §6, misma composición en el art. 14 de esta ley).
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $4,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis6_Dos_Descendientes_Dos_Contribuyentes:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis6_Dos_Descendientes_Dos_Contribuyentes:
  # Dos descendientes con 150,00 cada uno y dos contribuyentes con derecho: 300,00 / 2 = 150,00. El
  # tope del apartado 1 es por descendiente, así que los dos sumandos se calculan enteros antes de
  # repartir (ADR 004 §8, misma cuestión en el art. 15.1 de Andalucía).
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 };
     Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $150.00
```

## Clases de entrada del ticket — art. 14 bis

```catala
#[test]
declaration scope Test_W2AS10_Art14bis_Lista_Vacia:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis_Lista_Vacia:
  # `empty_and_singleton_list`, extremo inferior: sin descendientes que den derecho a la deducción la
  # suma de la lista vacía es 0,00, también con el límite de renta cumplido.
  definition result.childcare_expenses equals []
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis_Gasto_Negativo:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis_Gasto_Negativo:
  # `negative_money`: un gasto negativo es una entrada fuera de dominio que el `Decimal.max` deja en
  # 0,00, de modo que no resta de la deducción del otro descendiente: 0,00 + 150,00 = 150,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: -$1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 };
     Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis_Gasto_Cero_Y_Un_Centimo:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis_Gasto_Cero_Y_Un_Centimo:
  # El `$0` del apartado 1 en `$0` y en `$0.01`: un gasto de 0,00 euros da 0,00 de deducción y uno de
  # 0,01 euros da 15 por ciento de un céntimo, 0,0015, que redondea a 0,00. La deducción de un solo
  # descendiente con gasto irrelevante es 0,00 en los dos casos.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $0.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 };
     Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $0.01 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis_Base_Imponible_Negativa:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis_Base_Imponible_Negativa:
  # `negative_money`: una base imponible general negativa se conserva con su signo (arts. 48.a y 50.3
  # LIRPF, ADR 003 §4.1): −1.000,00 + 0,00 = −1.000,00 no supera los 26.000 euros del apartado 3, así
  # que el derecho se mantiene y la deducción es 150,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14bis_Divisor_Cero:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction

scope Test_W2AS10_Art14bis_Divisor_Cero:
  # `zero_divisor`: `taxpayers_sharing_deduction` es una precondición «entero >= 1» del llamador y el
  # módulo la blinda con `Integer.max of (…, 1)`, de modo que un 0 no divide por cero y la deducción
  # entera es 150,00.
  definition result.childcare_expenses equals
    [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.childcare_deduction = $150.00
```

## Art. 14 duodecies — 600 euros por descendiente y el límite de base imponible

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies_Un_Descendiente:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies_Un_Descendiente:
  # Art. 14 duodecies.1: 600 euros por un descendiente que cumple los requisitos los doce meses del
  # período, con un solo contribuyente con derecho: 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies_Dos_Descendientes:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies_Dos_Descendientes:
  # «600 euros por cada descendiente»: dos descendientes con derecho todo el período dan 1.200,00 y no
  # 600,00.
  definition result.descendant_qualifying_months equals [12; 12]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies3_Cinco_Meses:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies3_Cinco_Meses:
  # Art. 14 duodecies.3: en el período en que el descendiente cumple los veintiséis años solo computan
  # los meses en que se cumplen los requisitos. El Manual práctico de Renta 2025 precisa que computa
  # hasta el mes anterior al del cumpleaños: con cinco meses la deducción es 600,00 × 5/12 = 250,00.
  definition result.descendant_qualifying_months equals [5]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies_Meses_Cero_Y_Un_Mes:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies_Meses_Cero_Y_Un_Mes:
  # El `$0` de la escala de meses en 0 y en 1: ningún mes con derecho deja el sumando en 0,00 y un mes
  # aporta 600,00 / 12 = 50,00.
  definition result.descendant_qualifying_months equals [0; 1]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies2_Individual_34999_99:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies2_Individual_34999_99:
  # Art. 14 duodecies.2: 34.999,99 + 0,00 = 34.999,99 euros, por debajo de los 35.000 del límite
  # individual, así que la deducción es 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies2_Individual_35000_00:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies2_Individual_35000_00:
  # «No resulte superior a 35 000 euros en tributación individual» es `<=` (ADR 003 §1.1): 30.000,00 +
  # 5.000,00 = 35.000,00 exactos, con las dos bases repartidas, dan derecho a los 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies2_Individual_35000_01:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies2_Individual_35000_01:
  # 35.000,01 euros superan el límite individual del art. 14 duodecies.2: la deducción es 0,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies2_Conjunta_44999_99:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies2_Conjunta_44999_99:
  # El límite conjunto es de 45.000 euros: con 44.999,99 el derecho se mantiene y son 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies2_Conjunta_45000_00:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies2_Conjunta_45000_00:
  # 45.000,00 euros exactos en conjunta dan derecho a la deducción de 600,00 (ADR 003 §1.1).
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies2_Conjunta_45000_01:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies2_Conjunta_45000_01:
  # 45.000,01 euros en conjunta superan el límite: la deducción es 0,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies4_Dos_Contribuyentes:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies4_Dos_Contribuyentes:
  # Art. 14 duodecies.4: dos contribuyentes con derecho se reparten los 600,00 por partes iguales:
  # 300,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.descendant_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies4_Tres_Contribuyentes:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies4_Tres_Contribuyentes:
  # Tres contribuyentes con derecho: 600,00 / 3 = 200,00 exactos.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.descendant_care_deduction = $200.00
```

## Clases de entrada del ticket — art. 14 duodecies

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies_Lista_Vacia:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies_Lista_Vacia:
  # `empty_and_singleton_list`, extremo inferior: sin descendientes con derecho la suma de la lista
  # vacía es 0,00, también con el límite de renta cumplido.
  definition result.descendant_qualifying_months equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies_Meses_Negativos:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies_Meses_Negativos:
  # `negative_money`: unos meses negativos son una entrada fuera de dominio que el `Integer.max` deja
  # en 0, de modo que ese descendiente aporta 0,00 y el otro sus 600,00.
  definition result.descendant_qualifying_months equals [-3; 12]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies_Base_Imponible_Negativa:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies_Base_Imponible_Negativa:
  # `negative_money`: una base imponible general de −2.000,00 euros con 1.000,00 de base del ahorro
  # suma −1.000,00, que no supera los 35.000 del art. 14 duodecies.2: la deducción es 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals -$2,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Art14duodecies_Divisor_Cero:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction

scope Test_W2AS10_Art14duodecies_Divisor_Cero:
  # `zero_divisor`: el número de contribuyentes es una precondición «entero >= 1» que el módulo blinda
  # con `Integer.max of (…, 1)`; con 0 la deducción entera es 600,00 y no hay división por cero.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.descendant_care_deduction = $600.00
```
