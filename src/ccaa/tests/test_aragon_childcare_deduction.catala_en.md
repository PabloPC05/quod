> Using Aragon_childcare_deduction
> Using Fiscal_types

# Tests (Coder) — W2-AR-11. Deducción por gastos de guardería de hijos menores de 3 años (art. 110-17)

Los umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`, cada punto con su
importe literal en los bloques `catala` de abajo:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$35,000.00` | art. 110-17.1.b), «sea inferior a 35.000 euros en declaraciones individuales» | `$34,999.99`, `$35,000.00`, `$35,000.01` |
| `$50,000.00` | art. 110-17.1.b), «e inferior a 50.000 euros en declaraciones conjuntas» | `$49,999.99`, `$50,000.00`, `$50,000.01` |
| `$4,000.00` | art. 110-17.1.b), «siempre que la base imponible del ahorro […] no supere 4.000 euros» | `$3,999.99`, `$4,000.00`, `$4,000.01` |
| `250,00` / `125,00` | arts. 110-17.1 y 110-17.3, tope por hijo con y sin el año en que cumple los 3 | `$249.99`, `$250.00`, `$250.05`; `$124.98`, `$125.00`, `$125.01` |

«Inferior a» es `<` en los dos límites de bases liquidables y «no supere» es `<=` en el de la base
imponible del ahorro (ADR 003 §1.1): el importe exacto de 35.000,00 y de 50.000,00 euros retira la
deducción y el de 4.000,00 euros la conserva. Los dos límites de bases liquidables se miden sobre la
**suma** de la general y la del ahorro, así que sus tres puntos se prueban con la suma repartida
entre las dos entradas y se comprueba además que el umbral de 35.000 no se aplica en conjunta ni el
de 50.000 en individual. El importe `$0` se prueba en `$0.00` y en `$0.01` de gasto.

Los dos límites por hijo (250 y 125 euros) y sus versiones del régimen de fiscalidad diferenciada
(300 y 150 euros, art. 160-2.7) son importes fijos, no fronteras que se puedan cruzar, así que se
prueban por su valor exacto: con 1.667,00 euros de gasto el 15 por 100 (250,05) ya muerde el tope de
250,00 y con 833,34 euros el de 125,00. El 15 por 100 no es un umbral y se comprueba por su efecto.

El «período impositivo en el que el niño cumple los 3 años» (art. 110-17.3) es un hecho que el
llamador resuelve con la edad a la fecha de devengo (art. 61.3.ª LIRPF). Las pruebas de la clase
`boundary_dates` fijan ese paso con las fechas de frontera —31 de diciembre, fin de año y fin de mes,
y el 29 de febrero de 2024, año bisiesto— calculando la edad con
`Fiscal_types.CompletedAge` y alimentando con ella `child_turns_three_in_period`: un niño nacido el
31 de diciembre de 2023 cumple los 3 años el último día del período y entra en el límite de 125
euros, y uno nacido el 1 de enero de 2024 no los cumple hasta el período siguiente.

Las clases de entrada del ticket se cubren así: `empty_and_singleton_list` con la lista vacía
(`$0.00` de deducción) y con listas de uno, dos y tres hijos; `negative_money` con un gasto negativo,
que el suelo en cero deja en `$0.00` en lugar de restar de los demás hijos, y con una base liquidable
general negativa, que se conserva con su signo y no retira el derecho (arts. 48.a y 50.3 LIRPF, ADR
003 §4.1); `zero_divisor` con `taxpayers_sharing_deduction` a 0, por debajo de su precondición
(«entero >= 1»), que el `Integer.max` acota a 1 antes de dividir (ADR 003 §4.4); y `boundary_dates`
en el apartado 17 de este fichero.

Redondeo único al final (ADR 003 §3.d.1 y §4.1): el 15 por 100 del gasto, el tope del hijo y la
parte del prorrateo se componen en `decimal`, los sumandos se agregan en `decimal` y la conversión a
`money` es una sola, la del total, que es el único resultado legal. Dos hijos de 0,10 euros aportan
0,015 + 0,015 = 0,03 euros (redondear cada sumando daría 0,02 + 0,02 = 0,04), y dos hijos con el tope
de 250 euros compartido entre tres aportan 83,333… + 83,333… = 166,666… = 166,67 euros (redondear
cada parte daría 166,66). Todas las cuotas están calculadas a mano desde el art. 110-17 y el
redondeo de `money` de `src/core/fiscal_types.catala_en.md` §4, sin ejecutar el módulo.

## 1. Art. 110-17.1.a) y lista de hijos — los dos extremos del recorrido

```catala
#[test]
declaration scope Test_W2AR11_Lista_Vacia:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Lista_Vacia:
  # Art. 110-17.1.a): ningún descendiente que dé derecho al mínimo por descendientes.
  # -- descendants: [] (lista vacía)
  definition result.descendants equals []
  # -- general_taxable_base: $0.00
  definition result.general_taxable_base equals $0.00
  # -- savings_taxable_base: $0.00
  definition result.savings_taxable_base equals $0.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- filing_mode: Individual
  definition result.filing_mode equals Individual
  # -- differentiated_taxation_regime: false
  definition result.differentiated_taxation_regime equals false
  # Sin hijos no hay sumandos: `Decimal.sum` de una lista vacía es cero y la deducción es $0.00.
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR11_Lista_Un_Hijo_Gasto_Cero:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Lista_Un_Hijo_Gasto_Cero:
  # -- descendants: un solo hijo con gasto de $0.00 (extremo inferior de la base)
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $0.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # El 15 por 100 de 0,00 euros es 0,00: el hijo no aporta sumando.
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR11_Lista_Un_Hijo_Gasto_Un_Centimo:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Lista_Un_Hijo_Gasto_Un_Centimo:
  # -- descendants: un solo hijo con gasto de $0.01
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $0.01
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # El 15 por 100 de 0,01 euros es 0,0015, que redondeado al céntimo es 0,00: la deducción es $0.00
  # y no $0.01.
  assertion result.childcare_deduction = $0.00
```

## 2. Art. 110-17.1 — el 15 por 100 y el tope de 250 euros por hijo

```catala
#[test]
declaration scope Test_W2AR11_Tope_250_u_menos_0_01:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Tope_250_u_menos_0_01:
  # -- custody_expense: $1,666.60 → 15 por 100 = 249,99, un céntimo por debajo del tope
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,666.60
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # 15 % × 1.666,60 = 249,99, que no llega al máximo de 250 euros del apartado 1.
  assertion result.childcare_deduction = $249.99
```

```catala
#[test]
declaration scope Test_W2AR11_Tope_250_u:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Tope_250_u:
  # -- custody_expense: $1,666.67 → 15 por 100 = 250,0005, que el tope deja en 250,00
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,666.67
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # El tope exacto de 250,00 euros es el máximo del apartado 1.
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2AR11_Tope_250_u_mas_0_01:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Tope_250_u_mas_0_01:
  # -- custody_expense: $1,667.00 → 15 por 100 = 250,05, que el tope recorta a 250,00
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,667.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # Un céntimo de gasto por encima del punto en que el 15 por 100 alcanza el tope ya no cambia la
  # deducción: 250,05 se recorta a 250,00 y nunca pasa de ahí.
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2AR11_Porcentaje_15:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Porcentaje_15:
  # -- custody_expense: $1,200.00 → 15 por 100 = 180,00, con el tope sin morder
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
      -- custody_expense: $1,200.00
      -- child_turns_three_in_period: false
      -- taxpayers_sharing_deduction: 1
    }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $180.00
```

## 3. Art. 110-17.3 — el período en el que el niño cumple los 3 años

```catala
#[test]
declaration scope Test_W2AR11_Tope_125_u_menos_0_01:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Tope_125_u_menos_0_01:
  # -- custody_expense: $833.20 → 15 por 100 = 124,98, por debajo del límite reducido
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $833.20
       -- child_turns_three_in_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $124.98
```

```catala
#[test]
declaration scope Test_W2AR11_Tope_125_u:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Tope_125_u:
  # -- custody_expense: $833.34 → 15 por 100 = 125,001, que el límite deja en 125,00
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $833.34
       -- child_turns_three_in_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # El límite del apartado 3 sustituye al del apartado 1: el hijo aporta 125,00 euros y no 250,00.
  assertion result.childcare_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2AR11_Tope_125_u_mas_0_01:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Tope_125_u_mas_0_01:
  # -- custody_expense: $2,000.00 → 15 por 100 = 300,00, recortado por el límite del apartado 3
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2AR11_Tope_125_Sin_Cumplir_Tres_Anios:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Tope_125_Sin_Cumplir_Tres_Anios:
  # -- custody_expense: $2,000.00 → 15 por 100 = 300,00, con el límite ordinario de 250,00
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $250.00
```

## 4. Art. 160-2.7 — el 20 por 100 de los límites con el régimen de fiscalidad diferenciada

```catala
#[test]
declaration scope Test_W2AR11_Fiscalidad_Diferenciada_Tope_300:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Fiscalidad_Diferenciada_Tope_300:
  # -- custody_expense: $2,000.00 → 15 por 100 = 300,00, que es el límite 250 × 1,2
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AR11_Fiscalidad_Diferenciada_Porcentaje:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Fiscalidad_Diferenciada_Porcentaje:
  # -- custody_expense: $1,667.00 → 15 por 100 = 250,05, sin llegar al límite de 300
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,667.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  # El art. 160-2.7 incrementa los límites, no el 15 por 100.
  assertion result.childcare_deduction = $250.05
```

```catala
#[test]
declaration scope Test_W2AR11_Fiscalidad_Diferenciada_Tope_150:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Fiscalidad_Diferenciada_Tope_150:
  # -- custody_expense: $2,000.00 → 15 por 100 = 300,00, recortado a 150 (125 × 1,2)
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR11_Fiscalidad_Diferenciada_Porcentaje_150:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Fiscalidad_Diferenciada_Porcentaje_150:
  # -- custody_expense: $900.00 → 15 por 100 = 135,00, por debajo del límite de 150
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $900.00
       -- child_turns_three_in_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $135.00
```

## 5. Art. 110-17.2 — prorrateo por partes iguales y divisor acotado

```catala
#[test]
declaration scope Test_W2AR11_Prorrateo_Dos_Contribuyentes:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Prorrateo_Dos_Contribuyentes:
  # -- custody_expense: $2,000.00 → 15 por 100 = 300,00 acotado en 250,00 y dividido entre 2
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 2
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # El tope se agota por hijo y entre los dos progenitores: 250,00 ÷ 2 = 125,00.
  assertion result.childcare_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2AR11_Prorrateo_Tres_Contribuyentes:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Prorrateo_Tres_Contribuyentes:
  # -- custody_expense: $2,000.00 → 250,00 ÷ 3 = 83,333…, que redondeado es 83,33
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 3
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $83.33
```

```catala
#[test]
declaration scope Test_W2AR11_Prorrateo_Siete_Contribuyentes:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Prorrateo_Siete_Contribuyentes:
  # -- custody_expense: $2,000.00 → 250,00 ÷ 7 = 35,714…, que redondeado es 35,71
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 7
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $35.71
```

```catala
#[test]
declaration scope Test_W2AR11_Divisor_Cero:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Divisor_Cero:
  # -- taxpayers_sharing_deduction: 0 (por debajo de la precondición «entero >= 1»)
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 0
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # Un dato fuera de contrato no llega al denominador: `Integer.max of (0, 1)` deja el divisor en 1
  # y el hijo aporta los 250,00 euros completos (ADR 003 §4.4).
  assertion result.childcare_deduction = $250.00
```

## 6. Redondeo único al final

```catala
#[test]
declaration scope Test_W2AR11_Redondeo_Unico_Al_Final:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Redondeo_Unico_Al_Final:
  # -- custody_expense: $0.10 y $0.10 → 15 por 100 = 0,015 cada uno, que sumados son 0,03
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $0.10
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     };
     Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $0.10
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # Los dos sumandos se arrastran en `decimal` y se redondean una sola vez al cerrar la suma:
  # 0,015 + 0,015 = 0,03. Redondear cada sumando daría 0,02 + 0,02 = 0,04 (ADR 003 §3.d.1).
  assertion result.childcare_deduction = $0.03
```

```catala
#[test]
declaration scope Test_W2AR11_Redondeo_Unico_Tercios:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Redondeo_Unico_Tercios:
  # -- custody_expense: $2,000.00 y $2,000.00, cada uno con el tope de 250,00 compartido entre 3
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 3
     };
     Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 3
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # Dos sumandos no exactos: 250,00 ÷ 3 = 83,333… dos veces suman 166,666…, que redondeado al
  # céntimo es 166,67 y no los 166,66 de redondear cada parte (ADR 003 §3.d.1).
  assertion result.childcare_deduction = $166.67
```

```catala
#[test]
declaration scope Test_W2AR11_Tope_Por_Hijo:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Tope_Por_Hijo:
  # -- custody_expense: $2,000.00 (tope de 250,00) y $1,000.00 (15 por 100 = 150,00)
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     };
     Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # El tope es por hijo y no por declaración: 250,00 + 150,00 = 400,00, no 250,00.
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AR11_Suma_De_Topes_Distintos:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Suma_De_Topes_Distintos:
  # -- custody_expense: 2.000,00 (tope 250,00, compartido entre 2 → 125,00) y 1.000,00 (tope 125,00
  #    del apartado 3 → 125,00), un hijo en cada límite
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 2
     };
     Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # Cada hijo lleva su propio límite y su propio divisor: 250,00 ÷ 2 + 125,00 ÷ 1 = 250,00.
  assertion result.childcare_deduction = $250.00
```

## 7. Art. 110-17.1.b) — el límite de 35.000 euros en declaración individual

```catala
#[test]
declaration scope Test_W2AR11_Individual_u_menos_0_01:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Individual_u_menos_0_01:
  # -- custody_expense: $1,000.00 → 15 por 100 = 150,00
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  # -- general_taxable_base: $15,000.00 y -- savings_taxable_base: $19,999.99 → suma 34.999,99
  definition result.general_taxable_base equals $15,000.00
  definition result.savings_taxable_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # «Inferior a 35.000 euros»: 34.999,99 entra y la deducción completa procede.
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR11_Individual_u:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Individual_u:
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  # -- general_taxable_base: $15,000.00 y -- savings_taxable_base: $20,000.00 → suma 35.000,00
  definition result.general_taxable_base equals $15,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # El importe exacto del umbral no es «inferior a 35.000 euros»: no hay deducción.
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR11_Individual_u_mas_0_01:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Individual_u_mas_0_01:
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  # -- general_taxable_base: $15,000.00 y -- savings_taxable_base: $20,000.01 → suma 35.000,01
  definition result.general_taxable_base equals $15,000.00
  definition result.savings_taxable_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR11_Individual_Umbral_Conjunta_No_Aplica:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Individual_Umbral_Conjunta_No_Aplica:
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  # -- general_taxable_base: $30,000.00 y -- savings_taxable_base: $19,999.99 → suma 49.999,99
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # Los 50.000 euros son el umbral de la declaración conjunta: en individual la suma ya supera los
  # 35.000 y la deducción es $0.00.
  assertion result.childcare_deduction = $0.00
```

## 8. Art. 110-17.1.b) — el límite de 50.000 euros en declaración conjunta

```catala
#[test]
declaration scope Test_W2AR11_Conjunta_u_menos_0_01:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Conjunta_u_menos_0_01:
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  # -- general_taxable_base: $30,000.00 y -- savings_taxable_base: $19,999.99 → suma 49.999,99
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR11_Conjunta_u:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Conjunta_u:
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  # -- general_taxable_base: $30,000.00 y -- savings_taxable_base: $20,000.00 → suma 50.000,00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  # El importe exacto de 50.000 euros no es «inferior a 50.000 euros»: no hay deducción.
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR11_Conjunta_u_mas_0_01:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Conjunta_u_mas_0_01:
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  # -- general_taxable_base: $30,000.00 y -- savings_taxable_base: $20,000.01 → suma 50.000,01
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR11_Conjunta_Umbral_Individual_No_Aplica:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Conjunta_Umbral_Individual_No_Aplica:
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  # -- general_taxable_base: $20,000.00 y -- savings_taxable_base: $15,000.00 → suma 35.000,00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  # En conjunta el umbral es 50.000, así que una suma de 35.000,00 sí es inferior y la deducción
  # procede: el límite de 35.000 es solo de la declaración individual.
  assertion result.childcare_deduction = $150.00
```

## 9. Art. 110-17.1.b) — la base imponible del ahorro no puede superar 4.000 euros

```catala
#[test]
declaration scope Test_W2AR11_Ahorro_u_menos_0_01:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Ahorro_u_menos_0_01:
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  # -- savings_tax_base: $3,999.99 (base imponible del ahorro)
  definition result.savings_tax_base equals $3,999.99
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR11_Ahorro_u:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Ahorro_u:
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  # -- savings_tax_base: $4,000.00 (base imponible del ahorro)
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # «No supere 4.000 euros» es `<=`: el importe exacto conserva la deducción.
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR11_Ahorro_u_mas_0_01:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Ahorro_u_mas_0_01:
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  # -- savings_tax_base: $4,000.01 (base imponible del ahorro)
  definition result.savings_tax_base equals $4,000.01
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR11_Ahorro_En_Conjunta:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Ahorro_En_Conjunta:
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  # -- savings_tax_base: $4,000.01 en declaración conjunta, con la suma de bases dentro del límite
  definition result.savings_tax_base equals $4,000.01
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  # La base imponible del ahorro se exige «sea cual sea la modalidad de declaración».
  assertion result.childcare_deduction = $0.00
```

## 10. Base liquidable del ahorro negativa y base liquidable general negativa

```catala
#[test]
declaration scope Test_W2AR11_General_Negativa:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_General_Negativa:
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  # -- general_taxable_base: -$10,000.00 (base liquidable general negativa, conservada con su signo)
  definition result.general_taxable_base equals -$10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # La suma negativa es inferior a 35.000 euros: el límite se cumple y la deducción procede completa
  # (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1).
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR11_Gasto_Negativo:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Gasto_Negativo:
  # -- custody_expense: -$500.00 (gasto negativo, fuera de contrato)
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: -$500.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     };
     Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # El gasto negativo se acota en 0,00 y no resta de la deducción del otro hijo: 0,00 + 150,00.
  assertion result.childcare_deduction = $150.00
```

## 11. Art. 110-17.3 — el 15 por 100 y el tope del apartado 3 juntos

```catala
#[test]
declaration scope Test_W2AR11_Tres_Anios_Con_Tope_Y_Orden:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Tres_Anios_Con_Tope_Y_Orden:
  # -- custody_expense: $1,000.00 con el niño cumpliendo los 3 años: 15 por 100 = 150,00, que el
  #    límite del apartado 3 recorta a 125,00
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # 15 % × 1.000,00 = 150,00, pero el límite del período en que cumple los 3 años es de 125 euros.
  assertion result.childcare_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2AR11_Tres_Anios_Compartido:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Tres_Anios_Compartido:
  # -- custody_expense: $2,000.00, límite del apartado 3 (125,00) compartido entre dos
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: true
       -- taxpayers_sharing_deduction: 2
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # El tope reducido se aplica antes del prorrateo: 125,00 ÷ 2 = 62,50.
  assertion result.childcare_deduction = $62.50
```

```catala
#[test]
declaration scope Test_W2AR11_Tres_Anios_Diferenciada_Compartido:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Tres_Anios_Diferenciada_Compartido:
  # -- custody_expense: $2,000.00, límite del apartado 3 con el 20 por 100 (150,00) entre tres
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: true
       -- taxpayers_sharing_deduction: 3
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  # 125 × 1,2 = 150,00, dividido entre tres: 50,00 exactos.
  assertion result.childcare_deduction = $50.00
```

## 12. Art. 110-17 con los tres límites de bases en el punto exacto

```catala
#[test]
declaration scope Test_W2AR11_Los_Tres_Limites_En_El_Punto:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Los_Tres_Limites_En_El_Punto:
  # -- custody_expense: $1,000.00 y -- child_turns_three_in_period: false
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  # -- general_taxable_base: $10,000.00 y -- savings_taxable_base: $24,999.99 → suma 34.999,99
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $24,999.99
  # -- savings_tax_base: $4,000.00, justo en su límite
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # Los tres límites se cumplen: el estricto por debajo de 35.000 y el laxo en 4.000 exactos.
  assertion result.childcare_deduction = $150.00
```

## 13. Gasto por debajo del tope con el régimen de fiscalidad diferenciada y dos hijos

```catala
#[test]
declaration scope Test_W2AR11_Diferenciada_Dos_Hijos:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Diferenciada_Dos_Hijos:
  # -- custody_expense: $1,000.00 (15 por 100 = 150,00) y $400.00 (60,00), sin agotar los 300,00
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $1,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     };
     Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $400.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $210.00
```

## 14. Sin el límite de renta la deducción es exactamente cero

```catala
#[test]
declaration scope Test_W2AR11_Sin_Limite_De_Renta_Cero:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Sin_Limite_De_Renta_Cero:
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  # -- general_taxable_base: $40,000.00 en individual, muy por encima del límite
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  # La deducción es $0.00 aunque el hijo tenga gasto y el régimen sea el diferenciado: la regla base
  # del importe es cero y la concede la excepción de la letra b).
  assertion result.childcare_deduction = $0.00
```

## 15. Un solo hijo con gasto muy por encima del tope

```catala
#[test]
declaration scope Test_W2AR11_Gasto_Muy_Alto:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction

scope Test_W2AR11_Gasto_Muy_Alto:
  # -- custody_expense: $9,999.99 → 15 por 100 = 1.499,9985, recortado en 250,00
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $9,999.99
       -- child_turns_three_in_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $250.00
```

## 16. Coherencia del límite de 3 años con la fecha de devengo (arts. 110-17.1 y 110-17.3)

```catala
#[test]
declaration scope Test_W2AR11_Edad_Menor_De_Tres_Anios:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
  output child_age content integer

scope Test_W2AR11_Edad_Menor_De_Tres_Anios:
  # Art. 61.3.ª LIRPF: la edad se computa a la fecha de devengo, que es el 31 de diciembre (arts. 12
  # y 13 LIRPF). Un niño nacido el 29 de febrero de 2024 —año bisiesto— tiene 2 años cumplidos el 31
  # de diciembre de 2026 (su aniversario es el 28 de febrero), así que es menor de 3 años y el
  # período no es el del cumplimiento.
  definition child_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: |2024-02-29|
      -- reference_date: |2026-12-31|
    }).completed_age
  # -- custody_expense: $2,000.00 y -- child_turns_three_in_period: child_age = 3, que es falso
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: child_age = 3
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # Menor de 3 años en la fecha de devengo: el tope es el ordinario de 250,00 euros.
  assertion child_age = 2
  assertion result.childcare_deduction = $250.00
```

## 17. Art. 110-17.3 — el período en que el niño cumple los 3 años (clase `boundary_dates`)

```catala
#[test]
declaration scope Test_W2AR11_Cumple_Tres_El_Ultimo_Dia_Del_Periodo:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
  output child_age content integer

scope Test_W2AR11_Cumple_Tres_El_Ultimo_Dia_Del_Periodo:
  # Nacido el 31 de diciembre de 2023: el aniversario cae el 31 de diciembre de 2026, el último día
  # del período impositivo, de modo que el niño cumple los 3 años dentro del período y la edad a la
  # fecha de devengo es 3.
  definition child_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: |2023-12-31|
      -- reference_date: |2026-12-31|
    }).completed_age
  # -- custody_expense: $2,000.00 y -- child_turns_three_in_period: child_age = 3, que es cierto
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: child_age = 3
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  # Un día de diferencia en el nacimiento cambia el límite: 125,00 euros y no 250,00.
  assertion child_age = 3
  assertion result.childcare_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2AR11_Cumple_Tres_En_El_Periodo_Siguiente:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
  output child_age content integer

scope Test_W2AR11_Cumple_Tres_En_El_Periodo_Siguiente:
  # Nacido el 1 de enero de 2024: cumple los 3 años el 1 de enero de 2027, fuera del período, y el
  # 31 de diciembre de 2026 tiene 2 años cumplidos.
  definition child_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: |2024-01-01|
      -- reference_date: |2026-12-31|
    }).completed_age
  # -- custody_expense: $2,000.00 y -- child_turns_three_in_period: child_age = 3, que es falso
  definition result.descendants equals
    [Aragon_childcare_deduction.AragonChildcareExpense {
       -- custody_expense: $2,000.00
       -- child_turns_three_in_period: child_age = 3
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion child_age = 2
  assertion result.childcare_deduction = $250.00
```
