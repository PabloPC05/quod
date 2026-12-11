> Using Cantabria_childcare_deductions
> Using Fiscal_types

# Tests de frontera — W2-CB-03. Deducción por gastos de guardería y su variante en municipios en riesgo de despoblamiento (arts. 2.8 y 2.11.2)

Los importes esperados están calculados a mano desde el texto de los apartados 8 y 11.2, sin
ejecutar el módulo.

El ticket declara tres umbrales —15 %, 30 % y tres años— y dos importes fijos, 300 y 600 euros. Los
dos porcentajes se prueban en el punto en que dejan de ser la rama que manda: con el tope de 300
euros y un único contribuyente que satisface todo el gasto del hijo, el 15 por 100 iguala el tope en
2.000 euros de gasto, y con el tope de 600 euros el 30 por 100 iguala en los mismos 2.000 euros. Al
céntimo, `$1,999.93` da 299,9895 (299,99), `$2,000.00` da 300,00 exactos y `$2,000.01` queda topado en
300,00; para el 30 por 100, `$1,999.97` da 599,991 (599,99), `$2,000.00` da 600,00 y `$2,000.01` queda
topado en 600,00. El céntimo superior de cada tope no es alcanzable —el límite se aplica antes de la
conversión a `money`— y se fija desde arriba con una cota estricta.

El prorrateo del tope se prueba por los dos lados con un gasto propio de 1.000 euros: con un gasto
total del hijo de `$1,999.00` el tope prorrateado es 150,075 y manda el 15 por 100 (150,00); con
`$2,001.00` el tope prorrateado es 149,925 y manda el tope (149,93). La frontera exacta es
`$2,000.00`, donde las dos ramas coinciden.

El `$0` se prueba en `$0` y en `$0.01` en los dos scopes: el 15 por 100 de un céntimo son 0,0015 y el
30 por 100 son 0,003, ambos por debajo del céntimo de deducción, así que la salida redondea a `$0`.

El umbral de los tres años se prueba con la edad cumplida a la fecha de devengo (ADR 002 y ADR 003
§1.3) encadenando `Fiscal_types.CompletedAge`: el módulo no recibe edades —el llamador entrega solo
los hijos con derecho a la deducción y la base ya acotada al período en que son menores de tres
años—, así que el test deriva de la edad el contenido de la lista, y comprueba el día antes y el día
del tercer aniversario, con fin de mes y con un 29 de febrero.

Las clases de entrada del ticket se cubren al final: `empty_and_singleton_list` con la lista vacía y
con listas de un solo hijo; `zero_divisor` con `total_deductible_expense_for_child` a cero en los dos
scopes; y `negative_money` con un gasto propio y un gasto total negativos, fuera de dominio, más la
cota `> -$0.01` sobre las salidas.

## 1. Art. 2.8 — frontera del tope de 300 euros

```catala
#[test]
declaration scope Test_W2CB03_Coder_Guarderia_Tope_300_En_El_Cruce:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Guarderia_Tope_300_En_El_Cruce:
  # Art. 2.8: «se podrá deducir un 15 por ciento ... con un límite de 300 euros anuales por hijo».
  # Con 2.000 euros de gasto el 15 por 100 son 300,00 euros exactamente, el punto en que las dos
  # ramas del mínimo se tocan.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $2,000.00
       -- total_deductible_expense_for_child: $2,000.00
     }]
  assertion result.childcare_deduction = $300.00
  assertion result.childcare_deduction > $299.99
  assertion result.childcare_deduction < $300.01
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Guarderia_Centimo_Inferior_299_99:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Guarderia_Centimo_Inferior_299_99:
  # El céntimo inferior del tope por la rama del porcentaje: 15 por 100 de 1.999,93 euros son
  # 299,9895, que redondean a 299,99 con el único redondeo de la cadena (ADR 003 §3.d.1).
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $1,999.93
       -- total_deductible_expense_for_child: $1,999.93
     }]
  assertion result.childcare_deduction = $299.99
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Guarderia_Nunca_Supera_300_01:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Guarderia_Nunca_Supera_300_01:
  # El céntimo superior no es alcanzable: el tope de 300 euros se aplica en `decimal`, antes de la
  # conversión a `money`, así que un gasto de 2.000,01 euros sigue dando 300,00. La cota se fija
  # desde arriba para que un módulo que devolviera el céntimo de más falle el test.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $2,000.01
       -- total_deductible_expense_for_child: $2,000.01
     }]
  assertion result.childcare_deduction = $300.00
  assertion result.childcare_deduction < $300.01
```

## 2. Art. 2.8 — prorrateo del tope entre los contribuyentes con derecho

```catala
#[test]
declaration scope Test_W2CB03_Coder_Guarderia_Prorrateo_Tope_Manda:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Guarderia_Prorrateo_Tope_Manda:
  # «se prorrateará la deducción según los gastos justificados por cada contribuyente, sin que pueda
  # superar conjuntamente la cantidad máxima de deducción»: con 1.000 euros propios sobre un gasto
  # total del hijo de 2.001,00 el tope prorrateado son 149,925 euros y manda el tope (149,93), por
  # debajo del 15 por 100 de 1.000 euros (150,00).
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $1,000.00
       -- total_deductible_expense_for_child: $2,001.00
     }]
  assertion result.childcare_deduction = $149.93
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Guarderia_Prorrateo_Porcentaje_Manda:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Guarderia_Prorrateo_Porcentaje_Manda:
  # El otro lado de la frontera anterior: con un gasto total del hijo de 1.999,00 euros el tope
  # prorrateado son 150,075 euros, por encima del 15 por 100 de 1.000 euros, así que el importe es
  # 150,00 y no el céntimo que añadiría el tope.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $1,000.00
       -- total_deductible_expense_for_child: $1,999.00
     }]
  assertion result.childcare_deduction = $150.00
  assertion result.childcare_deduction < $150.08
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Guarderia_Prorrateo_Mitad_Exacta:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Guarderia_Prorrateo_Mitad_Exacta:
  # La frontera exacta del prorrateo: 1.000 euros propios sobre un gasto total del hijo de 2.000,00
  # euros son la mitad del gasto, de modo que el tope prorrateado vale 150,00 euros y coincide con el
  # 15 por 100 de lo satisfecho. Es el caso del matrimonio en gananciales al 50 por 100.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $1,000.00
       -- total_deductible_expense_for_child: $2,000.00
     }]
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Guarderia_Dos_Hijos_Topes_Separados:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Guarderia_Dos_Hijos_Topes_Separados:
  # «con un límite de 300 euros anuales por hijo»: el tope se aplica a cada elemento de la lista y no
  # al conjunto de los gastos, así que dos hijos con 2.000 euros cada uno dan 300,00 + 300,00. El
  # segundo hijo toca su tope prorrateado por gastos justificados.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $2,000.00
       -- total_deductible_expense_for_child: $2,000.00
     };
     Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $1,200.00
       -- total_deductible_expense_for_child: $2,400.00
     }]
  assertion result.childcare_deduction = $450.00
```

## 3. Art. 2.8 — el cero

```catala
#[test]
declaration scope Test_W2CB03_Coder_Guarderia_Gasto_Cero:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Guarderia_Gasto_Cero:
  # El `$0` en `$0`: sin gasto justificado no hay base y la deducción es `$0`.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $0
       -- total_deductible_expense_for_child: $0
     }]
  assertion result.childcare_deduction = $0
  assertion result.childcare_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Guarderia_Gasto_Un_Centimo:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Guarderia_Gasto_Un_Centimo:
  # El `$0` en `$0.01`: el 15 por 100 de un céntimo son 0,0015 euros, que redondean a `$0` con el
  # único redondeo de la cadena (ADR 003 §3.d.1).
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $0.01
       -- total_deductible_expense_for_child: $0.01
     }]
  assertion result.childcare_deduction = $0
  assertion result.childcare_deduction > -$0.01
```

## 4. Art. 2.11.2 — frontera del tope de 600 euros y del 30 por 100

```catala
#[test]
declaration scope Test_W2CB03_Coder_Despoblacion_Tope_600_En_El_Cruce:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction

scope Test_W2CB03_Coder_Despoblacion_Tope_600_En_El_Cruce:
  # Art. 2.11.2: «se podrá deducir un 30 % en los gastos de guardería ... con un límite de 600 euros
  # anuales por hijo menor de tres años». Con 2.000 euros el 30 por 100 son 600,00 euros exactos: el
  # punto en que las dos ramas del mínimo se tocan.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $2,000.00
       -- total_deductible_expense_for_child: $2,000.00
     }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $600.00
  assertion result.depopulation_childcare_deduction > $599.99
  assertion result.depopulation_childcare_deduction < $600.01
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Despoblacion_Centimo_Inferior_599_99:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction

scope Test_W2CB03_Coder_Despoblacion_Centimo_Inferior_599_99:
  # El céntimo inferior del tope por la rama del porcentaje: 30 por 100 de 1.999,97 euros son
  # 599,991, que redondean a 599,99.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $1,999.97
       -- total_deductible_expense_for_child: $1,999.97
     }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $599.99
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Despoblacion_Nunca_Supera_600_01:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction

scope Test_W2CB03_Coder_Despoblacion_Nunca_Supera_600_01:
  # El céntimo superior del tope de 600 euros tampoco es alcanzable: con 2.000,01 euros el tope
  # prorrateado sigue valiendo 600,00.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $2,000.01
       -- total_deductible_expense_for_child: $2,000.01
     }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $600.00
  assertion result.depopulation_childcare_deduction < $600.01
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Despoblacion_Prorrateo_Tope_Manda:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction

scope Test_W2CB03_Coder_Despoblacion_Prorrateo_Tope_Manda:
  # Prorrateo del tope de 600 euros: con 1.000 euros propios sobre un gasto total del hijo de
  # 2.001,00 el tope prorrateado son 299,85 euros y manda el tope, por debajo del 30 por 100 de
  # 1.000 euros (300,00).
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $1,000.00
       -- total_deductible_expense_for_child: $2,001.00
     }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $299.85
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Despoblacion_Prorrateo_Porcentaje_Manda:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction

scope Test_W2CB03_Coder_Despoblacion_Prorrateo_Porcentaje_Manda:
  # El otro lado: con un gasto total del hijo de 1.999,00 euros el tope prorrateado son 300,15 euros,
  # por encima del 30 por 100 de 1.000 euros, así que manda el porcentaje (300,00).
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $1,000.00
       -- total_deductible_expense_for_child: $1,999.00
     }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $300.00
  assertion result.depopulation_childcare_deduction < $300.16
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Despoblacion_Gasto_Cero:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction

scope Test_W2CB03_Coder_Despoblacion_Gasto_Cero:
  # El `$0` en `$0` en el apartado 11.2.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $0
       -- total_deductible_expense_for_child: $0
     }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $0
  assertion result.depopulation_childcare_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Despoblacion_Gasto_Un_Centimo:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction

scope Test_W2CB03_Coder_Despoblacion_Gasto_Un_Centimo:
  # El `$0` en `$0.01`: el 30 por 100 de un céntimo son 0,003 euros, que redondean a `$0`.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $0.01
       -- total_deductible_expense_for_child: $0.01
     }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $0
  assertion result.depopulation_childcare_deduction > -$0.01
```

## 5. Art. 2.11.2 — residencia habitual fuera de los municipios en riesgo de despoblamiento

```catala
#[test]
declaration scope Test_W2CB03_Coder_Despoblacion_Sin_Residencia_No_Deduce:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction

scope Test_W2CB03_Coder_Despoblacion_Sin_Residencia_No_Deduce:
  # Art. 2.11.2: la deducción del 30 por 100 exige que «la vivienda habitual del contribuyente se
  # encuentre situada en municipios afectados por riesgo de despoblamiento». Fuera de ellos este
  # apartado no concede nada, aunque el gasto sea muy superior al tope.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $5,000.00
       -- total_deductible_expense_for_child: $5,000.00
     }]
  definition result.residence_in_depopulation_municipality equals false
  assertion result.depopulation_childcare_deduction = $0
  assertion result.depopulation_childcare_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Despoblacion_Incompatible_No_Anula_El_Apartado_8:
  output depopulation scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
  output general scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Despoblacion_Incompatible_No_Anula_El_Apartado_8:
  # Art. 2.11.2, párrafo segundo: «Esta deducción es incompatible con la aplicación de la deducción
  # por gastos de guardería prevista en el apartado 8 de este artículo». La incompatibilidad la
  # resuelve el llamador con el municipio de residencia habitual: el *scope* del apartado 8 no
  # incorpora ninguna condición negativa sobre la residencia (AGENTS.md §1.2) y sigue devolviendo su
  # 15 por 100 cuando el llamador lo invoca. Con 2.000 euros de gasto, el 8 da 300,00 y el 11.2, sin
  # residencia en esos municipios, cero.
  definition general.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $2,000.00
       -- total_deductible_expense_for_child: $2,000.00
     }]
  definition depopulation.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $2,000.00
       -- total_deductible_expense_for_child: $2,000.00
     }]
  definition depopulation.residence_in_depopulation_municipality equals false
  assertion general.childcare_deduction = $300.00
  assertion depopulation.depopulation_childcare_deduction = $0
```

## 6. El umbral de los tres años

```catala
#[test]
declaration scope Test_W2CB03_Coder_Edad_Dos_Anos_Deduce:
  output age scope Fiscal_types.CompletedAge
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Edad_Dos_Anos_Deduce:
  # El día antes del tercer aniversario: el hijo nace el 15 de junio de 2023 y la fecha de devengo es
  # el 14 de junio de 2026, así que tiene dos años cumplidos y «menor de tres años» se cumple. El
  # módulo recibe el gasto ya acotado y solo los hijos con derecho.
  definition age.birth_date equals |2023-06-15|
  definition age.reference_date equals |2026-06-14|
  definition result.children equals
    (if age.completed_age < 3 then
       [Cantabria_childcare_deductions.CantabriaChildcareExpense {
          -- deductible_expense: $2,000.00
          -- total_deductible_expense_for_child: $2,000.00
        }]
     else [])
  assertion age.completed_age = 2
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Edad_Tres_Anos_No_Deduce:
  output age scope Fiscal_types.CompletedAge
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Edad_Tres_Anos_No_Deduce:
  # El día del tercer aniversario: con la misma fecha de nacimiento y devengo el 15 de junio de 2026
  # el hijo cumple tres años y sale del supuesto «menor de tres años»; el llamador no lo entrega y la
  # deducción es `$0`.
  definition age.birth_date equals |2023-06-15|
  definition age.reference_date equals |2026-06-15|
  definition result.children equals
    (if age.completed_age < 3 then
       [Cantabria_childcare_deductions.CantabriaChildcareExpense {
          -- deductible_expense: $2,000.00
          -- total_deductible_expense_for_child: $2,000.00
        }]
     else [])
  assertion age.completed_age = 3
  assertion result.childcare_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Edad_29_Febrero_Fin_De_Mes:
  output age scope Fiscal_types.CompletedAge
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction

scope Test_W2CB03_Coder_Edad_29_Febrero_Fin_De_Mes:
  # `boundary_dates`: un hijo nacido el 29 de febrero de 2024 cumple años el 28 de febrero en los
  # años no bisiestos (ADR 003 §2.2). Devenido el 28 de febrero de 2027 cumple tres años y sale; el
  # 27 de febrero de 2027 todavía tiene dos. Se comprueba el lado que dedica del apartado 11.2 con el
  # tope de 600 euros.
  definition age.birth_date equals |2024-02-29|
  definition age.reference_date equals |2027-02-27|
  definition result.children equals
    (if age.completed_age < 3 then
       [Cantabria_childcare_deductions.CantabriaChildcareExpense {
          -- deductible_expense: $2,000.00
          -- total_deductible_expense_for_child: $2,000.00
        }]
     else [])
  definition result.residence_in_depopulation_municipality equals true
  assertion age.completed_age = 2
  assertion result.depopulation_childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Edad_29_Febrero_Cumple_Tres:
  output age scope Fiscal_types.CompletedAge
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction

scope Test_W2CB03_Coder_Edad_29_Febrero_Cumple_Tres:
  # El 28 de febrero de 2027, aniversario recortado al último día del mes, el hijo nacido el 29 de
  # febrero de 2024 cumple tres años y ya no hay deducción del apartado 11.2.
  definition age.birth_date equals |2024-02-29|
  definition age.reference_date equals |2027-02-28|
  definition result.children equals
    (if age.completed_age < 3 then
       [Cantabria_childcare_deductions.CantabriaChildcareExpense {
          -- deductible_expense: $2,000.00
          -- total_deductible_expense_for_child: $2,000.00
        }]
     else [])
  definition result.residence_in_depopulation_municipality equals true
  assertion age.completed_age = 3
  assertion result.depopulation_childcare_deduction = $0
```

## 7. Clases de entrada del ticket

```catala
#[test]
declaration scope Test_W2CB03_Coder_Guarderia_Lista_Vacia:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Guarderia_Lista_Vacia:
  # Clase `empty_and_singleton_list`, extremo inferior: sin hijos en la lista no hay cantidad que
  # sumar y la deducción es `$0` sin una regla aparte.
  definition result.children equals []
  assertion result.childcare_deduction = $0
  assertion result.childcare_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Despoblacion_Lista_Vacia:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction

scope Test_W2CB03_Coder_Despoblacion_Lista_Vacia:
  # Clase `empty_and_singleton_list` en el apartado 11.2: con residencia en un municipio en riesgo de
  # despoblamiento pero sin hijos, la deducción es `$0`.
  definition result.children equals []
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $0
  assertion result.depopulation_childcare_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Guarderia_Lista_De_Un_Hijo:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Guarderia_Lista_De_Un_Hijo:
  # Clase `empty_and_singleton_list`, extremo superior del recorrido mínimo: un solo hijo que agota
  # el tope de 300 euros.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $4,000.00
       -- total_deductible_expense_for_child: $4,000.00
     }]
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Guarderia_Divisor_Cero:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Guarderia_Divisor_Cero:
  # Clase `zero_divisor`: `total_deductible_expense_for_child` vale 0, fuera de la precondición «> 0»
  # del dato congelado. No se lleva el cero al denominador, pero la deducción tampoco se anula: el
  # término del reparto `300 × gasto / 0` diverge y el mínimo del párrafo primero se queda en el
  # 15 por 100 de los 2.000,00 satisfechos, que es además el tope (ADR 003 §4.4: la precondición se
  # documenta, no se enmascara).
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $2,000.00
       -- total_deductible_expense_for_child: $0
     }]
  assertion result.childcare_deduction = $300.00
  assertion result.childcare_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Despoblacion_Divisor_Cero:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction

scope Test_W2CB03_Coder_Despoblacion_Divisor_Cero:
  # La misma clase `zero_divisor` en el apartado 11.2: el elemento con gasto total cero aporta el
  # 30 por 100 de su gasto sin reparto (0,30 × 2.000,00 = 600,00, que es el tope) y el segundo hijo,
  # con gasto total 2.000,00, su tope prorrateado (600 × 1.000 / 2.000 = 300,00).
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $2,000.00
       -- total_deductible_expense_for_child: $0
     };
     Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $1,000.00
       -- total_deductible_expense_for_child: $2,000.00
     }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Guarderia_Gasto_Negativo:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction

scope Test_W2CB03_Coder_Guarderia_Gasto_Negativo:
  # Clase `negative_money`: un gasto de guardería negativo es un dato fuera de dominio. Una deducción
  # en cuota es una minoración y su importe nunca es negativo (ADR 003 §4.1): el sumando se queda en
  # cero y la deducción total no resta de la cuota. `-$0.01` es el importe negativo más próximo a cero
  # que admite `money` con dos decimales.
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: -$1,234.56
       -- total_deductible_expense_for_child: $1,234.56
     }]
  assertion result.childcare_deduction = $0
  assertion result.childcare_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CB03_Coder_Despoblacion_Total_Negativo:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction

scope Test_W2CB03_Coder_Despoblacion_Total_Negativo:
  # Clase `negative_money` sobre el divisor del prorrateo: un gasto total del hijo negativo está
  # fuera de la precondición del dato y hace negativo el término del reparto (600 × 2.000,00 /
  # −1.000,00), que es el que manda en el mínimo; el suelo en cero lleva la salida a `$0` y la
  # deducción nunca resta de la cuota (ADR 003 §4.1).
  definition result.children equals
    [Cantabria_childcare_deductions.CantabriaChildcareExpense {
       -- deductible_expense: $2,000.00
       -- total_deductible_expense_for_child: -$1,000.00
     }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $0
  assertion result.depopulation_childcare_deduction > -$0.01
```
