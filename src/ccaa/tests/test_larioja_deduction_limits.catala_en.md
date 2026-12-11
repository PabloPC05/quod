> Using LaRioja_deduction_limits
> Using Fiscal_types

# Tests (Coder) — W2-LR-03 Límite de base liquidable común a las deducciones por hijos, jóvenes y vivienda (art. 32.3, 32.6 y 32.12)

Cubre los tres umbrales del párrafo que comparten los arts. 32.3, 32.6 y 32.12.5: **18.030,00
euros** de base liquidable general en tributación individual, **30.050,00 euros** de base liquidable
general en tributación conjunta y **1.800,00 euros** de base liquidable del ahorro. Cada umbral se
prueba en `u - 0,01`, `u` y `u + 0,01`, con el importe literal en la base que corresponde al
umbral, y las dos bases se prueban además en `$0` y `$0.01`.

El párrafo no tiene cuantías ni porcentajes: los tres límites son comparaciones `money` contra
`money` (ADR 003 §3.b) y el único importe compuesto del módulo, el umbral de la base general, es una
constante legal. Los casos cruzan las dos condiciones porque el texto las exige a la vez («siempre
que»): una base general muy por encima del umbral cierra el derecho aunque la del ahorro sea cero, y
una base del ahorro por encima de 1.800,00 lo cierra aunque la general sea negativa.

La clase de entrada del ticket está cubierta:

- `negative_money`: los arts. 48.a y 50.3 LIRPF conservan el signo de las bases liquidables, y ADR
  003 §4.1 no extiende el suelo `$0` a una base, así que un importe negativo está por debajo del
  umbral y cumple esa condición. Se prueba con la base general negativa en las dos modalidades y con
  la base del ahorro negativa, y con una base general negativa acompañada de una base del ahorro por
  encima de 1.800,00 —que sigue retirando el derecho— para fijar que las dos condiciones son
  independientes.

## 1. Art. 32.3, 32.6 y 32.12.5 — 18.030,00 euros de base general en tributación individual

```catala
#[test]
declaration scope Test_LaRiojaDeductionLimits_Individual_One_Cent_Below_18_030:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Individual_One_Cent_Below_18_030:
  # Frontera `u - 0,01`: una base liquidable general de 18.029,99 euros está por debajo de los
  # 18.030 y la deducción cabe.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $18,029.99
  definition result.savings_taxable_base equals $0.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_LaRiojaDeductionLimits_Individual_At_18_030:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Individual_At_18_030:
  # Frontera `u`: «no exceda de 18.030 euros» incluye el importe exacto (ADR 003 §1.1), así que los
  # 18.030,00 euros conservan el derecho.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $18,030.00
  definition result.savings_taxable_base equals $0.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_LaRiojaDeductionLimits_Individual_One_Cent_Above_18_030:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Individual_One_Cent_Above_18_030:
  # Frontera `u + 0,01`: 18.030,01 euros exceden el umbral individual y la deducción no procede.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $18,030.01
  definition result.savings_taxable_base equals $0.00
  assertion result.income_limit_met = false

#[test]
declaration scope Test_LaRiojaDeductionLimits_Individual_At_18_030_With_Savings_At_1_800:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Individual_At_18_030_With_Savings_At_1_800:
  # Las dos fronteras exactas a la vez: 18.030,00 de base general y 1.800,00 de base del ahorro
  # cumplen las dos condiciones, que el texto exige conjuntamente.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $18,030.00
  definition result.savings_taxable_base equals $1,800.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_LaRiojaDeductionLimits_Individual_At_18_030_With_Savings_Above_1_800:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Individual_At_18_030_With_Savings_Above_1_800:
  # El límite general no salva el del ahorro: con 1.800,01 euros de base del ahorro el derecho se
  # pierde aunque la base general esté justo en su umbral.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $18,030.00
  definition result.savings_taxable_base equals $1,800.01
  assertion result.income_limit_met = false
```

## 2. Art. 32.3, 32.6 y 32.12.5 — 30.050,00 euros de base general en tributación conjunta

```catala
#[test]
declaration scope Test_LaRiojaDeductionLimits_Joint_One_Cent_Below_30_050:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Joint_One_Cent_Below_30_050:
  # Frontera `u - 0,01`: 30.049,99 euros están por debajo del umbral conjunto.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $30,049.99
  definition result.savings_taxable_base equals $0.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_LaRiojaDeductionLimits_Joint_At_30_050:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Joint_At_30_050:
  # Frontera `u`: «no exceda de … 30.050 euros en tributación conjunta» incluye el importe exacto.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $30,050.00
  definition result.savings_taxable_base equals $0.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_LaRiojaDeductionLimits_Joint_One_Cent_Above_30_050:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Joint_One_Cent_Above_30_050:
  # Frontera `u + 0,01`: 30.050,01 euros exceden el umbral conjunto y el derecho se pierde.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $30,050.01
  definition result.savings_taxable_base equals $0.00
  assertion result.income_limit_met = false

#[test]
declaration scope Test_LaRiojaDeductionLimits_Joint_Threshold_Is_Not_The_Individual_One:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Joint_Threshold_Is_Not_The_Individual_One:
  # El importe de 18.030,01 euros es el céntimo que retira el derecho en individual y sigue dentro
  # del umbral en conjunta: el umbral se elige por la modalidad que entrega el llamador.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $18,030.01
  definition result.savings_taxable_base equals $0.00
  assertion result.income_limit_met = true
```

## 3. Art. 32.3, 32.6 y 32.12.5 — 1.800,00 euros de base liquidable del ahorro

```catala
#[test]
declaration scope Test_LaRiojaDeductionLimits_Savings_One_Cent_Below_1_800:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Savings_One_Cent_Below_1_800:
  # Frontera `u - 0,01` del límite del ahorro: 1.799,99 euros no superan los 1.800.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,799.99
  assertion result.income_limit_met = true

#[test]
declaration scope Test_LaRiojaDeductionLimits_Savings_At_1_800_Individual:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Savings_At_1_800_Individual:
  # Frontera `u`: «no supere los 1.800 euros» incluye el importe exacto en tributación individual.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,800.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_LaRiojaDeductionLimits_Savings_One_Cent_Above_1_800:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Savings_One_Cent_Above_1_800:
  # Frontera `u + 0,01`: 1.800,01 euros de base del ahorro superan el límite y el derecho se pierde
  # aunque la base general sea cero.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,800.01
  assertion result.income_limit_met = false

#[test]
declaration scope Test_LaRiojaDeductionLimits_Savings_At_1_800_Joint:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Savings_At_1_800_Joint:
  # El límite del ahorro no depende de la modalidad: 1.800,00 euros caben también en conjunta.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,800.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_LaRiojaDeductionLimits_Savings_One_Cent_Above_1_800_Joint:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Savings_One_Cent_Above_1_800_Joint:
  # 1.800,01 euros de base del ahorro retiran el derecho igualmente en tributación conjunta.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,800.01
  assertion result.income_limit_met = false
```

## 4. Suelo: las dos bases en `$0` y en `$0.01`

```catala
#[test]
declaration scope Test_LaRiojaDeductionLimits_Zero_Bases:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Zero_Bases:
  # El suelo `$0` de las dos bases: sin base liquidable alguna las dos condiciones se cumplen.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_LaRiojaDeductionLimits_One_Cent_Bases:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_One_Cent_Bases:
  # El punto siguiente al suelo: un céntimo en cada base sigue por debajo de los tres umbrales.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $0.01
  assertion result.income_limit_met = true
```

## 5. Clase `negative_money` — bases liquidables con signo (arts. 48.a y 50.3 LIRPF)

```catala
#[test]
declaration scope Test_LaRiojaDeductionLimits_Negative_General_Base_Individual:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Negative_General_Base_Individual:
  # Una base liquidable general de −1.000,00 euros se conserva con su signo (ADR 003 §4.1 no pone
  # suelo a una base) y está por debajo del umbral individual.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_LaRiojaDeductionLimits_Negative_General_Base_Joint:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Negative_General_Base_Joint:
  # La misma base negativa en conjunta, con la base del ahorro justo en su umbral exacto.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $1,800.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_LaRiojaDeductionLimits_Negative_Savings_Base:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Negative_Savings_Base:
  # Una base del ahorro negativa de −1.800,00 euros tampoco supera los 1.800.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals -$1,800.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_LaRiojaDeductionLimits_Negative_General_Base_With_Savings_Above_Limit:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_LaRiojaDeductionLimits_Negative_General_Base_With_Savings_Above_Limit:
  # Las dos condiciones son independientes: una base general negativa no rescata una base del ahorro
  # de 1.800,01 euros.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $1,800.01
  assertion result.income_limit_met = false
```
