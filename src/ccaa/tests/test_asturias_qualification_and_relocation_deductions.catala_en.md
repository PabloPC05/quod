> Using Asturias_qualification_and_relocation_deductions

# Tests de frontera — W2-AS-13. Gastos de formación de trabajos cualificados y traslado del domicilio fiscal

Los tres umbrales del ticket se prueban en `u-0.01`, `u` y `u+0.01`: el tope de 2.000 euros del art. 14
septies.1, el tope de 1.000 euros del art. 14 octies.1 y el 15 por ciento del art. 14 octies.1. Los dos
topes son importes legales enteros: en el primero `u+0.01` no es alcanzable como resultado —el límite
devuelve el importe a 2.000,00— y en el segundo el punto `u` del tope de 1.000 euros tampoco: el 15 por
ciento de un céntimo de gasto son 0,15 céntimos, de modo que ningún gasto de dos decimales da
exactamente 1.000,00 euros y los tres puntos se prueban con los gastos cuyos productos caen justo por
debajo del tope (999,99) y por encima de él (1.000,005 y 1.000,02). Las dos cantidades de gastos se
prueban en `$0` y `$0.01`.

Los importes esperados están calculados a mano desde los arts. 14 septies y 14 octies del texto fijado,
sin ejecutar el módulo. El art. 14 septies deduce el 100 por cien de los gastos con el límite de 2.000
euros; el art. 14 octies, el 15 por ciento de los gastos con el límite de 1.000 euros, o de 2.000 si el
trabajo es especialmente cualificado (art. 14 octies.1, párrafo segundo). La cadena del 15 por ciento se
arrastra en `decimal` y se redondea una sola vez al céntimo al convertirla en `money` (ADR 003 §3.d.1);
toda deducción se acota en `$0` después del tope (ADR 003 §4.1).

La clase de entrada del ticket, `negative_money`, se cubre en los dos `scope` con gastos negativos. Los
requisitos de los arts. 14 septies.1 y 14 octies.1 y los plazos de los apartados 2 no se comparan en el
módulo: viajan en los hechos acreditados `training_requirements_met` y `relocation_period_applies`
(ADR 003 §4.2 y §4.4), y por eso se prueban con las dos ramas del booleano.

## Art. 14 septies: gastos en cero y de un céntimo

```catala
#[test]
declaration scope Test_W2AS13_Gastos_De_Formacion_Cero_Sin_Deduccion:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction
scope Test_W2AS13_Gastos_De_Formacion_Cero_Sin_Deduccion:
  definition result.qualifying_training_expenses equals $0
  definition result.training_requirements_met equals true
  # Sin gastos de formación satisfechos no hay importe que deducir.
  assertion result.training_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS13_Gastos_De_Formacion_De_Un_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction
scope Test_W2AS13_Gastos_De_Formacion_De_Un_Centimo:
  definition result.qualifying_training_expenses equals $0.01
  definition result.training_requirements_met equals true
  # La deducción es el importe de los gastos, no un porcentaje: un céntimo de gasto son un céntimo de
  # deducción.
  assertion result.training_expenses_deduction = $0.01
```

## Art. 14 septies.1: el tope de 2.000 euros

```catala
#[test]
declaration scope Test_W2AS13_Tope_Dos_Mil_U_Menos:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction
scope Test_W2AS13_Tope_Dos_Mil_U_Menos:
  definition result.qualifying_training_expenses equals $1,999.99
  definition result.training_requirements_met equals true
  # u-0.01: 1.999,99 euros de gastos quedan un céntimo por debajo del límite máximo de 2.000 euros y se
  # deducen íntegros.
  assertion result.training_expenses_deduction = $1,999.99
```

```catala
#[test]
declaration scope Test_W2AS13_Tope_Dos_Mil_U:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction
scope Test_W2AS13_Tope_Dos_Mil_U:
  definition result.qualifying_training_expenses equals $2,000.00
  definition result.training_requirements_met equals true
  # u: 2.000,00 euros de gastos son exactamente el límite máximo del art. 14 septies.1.
  assertion result.training_expenses_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS13_Tope_Dos_Mil_U_Mas:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction
scope Test_W2AS13_Tope_Dos_Mil_U_Mas:
  definition result.qualifying_training_expenses equals $2,000.01
  definition result.training_requirements_met equals true
  # u+0.01: un céntimo por encima del límite máximo y el tope devuelve el importe a 2.000,00. El punto
  # u+0.01 de un tope no es alcanzable como resultado.
  assertion result.training_expenses_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS13_Tope_Dos_Mil_Muy_Por_Encima:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction
scope Test_W2AS13_Tope_Dos_Mil_Muy_Por_Encima:
  definition result.qualifying_training_expenses equals $3,500.00
  definition result.training_requirements_met equals true
  # Un gasto de 3.500,00 euros no eleva la deducción por encima de los 2.000 euros del apartado 1.
  assertion result.training_expenses_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS13_Gastos_De_Formacion_Integros_Sin_Tope:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction
scope Test_W2AS13_Gastos_De_Formacion_Integros_Sin_Tope:
  definition result.qualifying_training_expenses equals $1,234.56
  definition result.training_requirements_met equals true
  # El art. 14 septies.1 deduce «el importe de los gastos de formación satisfechos» al 100 por cien: bajo
  # el tope, la deducción es el gasto entero y no un porcentaje de él.
  assertion result.training_expenses_deduction = $1,234.56
```

## Art. 14 septies.1, letras a) a c) y apartado 3: requisitos acreditados

```catala
#[test]
declaration scope Test_W2AS13_Requisitos_No_Cumplidos_Bajo_El_Tope:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction
scope Test_W2AS13_Requisitos_No_Cumplidos_Bajo_El_Tope:
  definition result.qualifying_training_expenses equals $1,500.00
  definition result.training_requirements_met equals false
  # «siempre que se cumplan las siguientes condiciones»: sin los requisitos de las letras a) a c) —o sin
  # que el trabajo sea de los del apartado 3— no hay deducción.
  assertion result.training_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS13_Requisitos_No_Cumplidos_Sobre_El_Tope:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction
scope Test_W2AS13_Requisitos_No_Cumplidos_Sobre_El_Tope:
  definition result.qualifying_training_expenses equals $2,500.00
  definition result.training_requirements_met equals false
  # Tampoco el tope habilita la deducción cuando falta el hecho acreditado: el límite acota el importe,
  # no crea el derecho.
  assertion result.training_expenses_deduction = $0.00
```

## Art. 14 septies: gastos negativos y suelo en `$0`

```catala
#[test]
declaration scope Test_W2AS13_Gastos_De_Formacion_Negativos_Suelo_Cero:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction
scope Test_W2AS13_Gastos_De_Formacion_Negativos_Suelo_Cero:
  definition result.qualifying_training_expenses equals -$1,234.56
  definition result.training_requirements_met equals true
  # Una cantidad negativa —dato fuera de dominio del llamador— no puede producir una deducción negativa:
  # el suelo en $0 se aplica después del tope (ADR 003 §4.1). Un `Money.min` sin suelo devolvería
  # -1.234,56 y este caso lo cazaría.
  assertion result.training_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS13_Gastos_De_Formacion_Negativos_De_Un_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction
scope Test_W2AS13_Gastos_De_Formacion_Negativos_De_Un_Centimo:
  definition result.qualifying_training_expenses equals -$0.01
  definition result.training_requirements_met equals true
  # El céntimo negativo tampoco se cuela: el suelo en $0 deja la deducción en cero, no en -0,01.
  assertion result.training_expenses_deduction = $0.00
```

## Art. 14 octies: gastos de traslado en cero y de un céntimo

```catala
#[test]
declaration scope Test_W2AS13_Gastos_De_Traslado_Cero_Sin_Deduccion:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Gastos_De_Traslado_Cero_Sin_Deduccion:
  definition result.relocation_expenses equals $0
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  # Sin gastos de traslado el 15 por ciento es cero.
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS13_Gastos_De_Traslado_De_Un_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Gastos_De_Traslado_De_Un_Centimo:
  definition result.relocation_expenses equals $0.01
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  # El 15 por ciento de un céntimo son 0,0015 euros: no llega al céntimo y la deducción es cero.
  assertion result.relocation_deduction = $0.00
```

## Art. 14 octies.1: el 15 por ciento de los gastos

```catala
#[test]
declaration scope Test_W2AS13_Quince_Por_Ciento_Redondo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Quince_Por_Ciento_Redondo:
  definition result.relocation_expenses equals $1,000.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  # 15 por ciento de 1.000,00 euros = 150,00 euros, por debajo de los dos topes posibles.
  assertion result.relocation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS13_Quince_Por_Ciento_Con_Fraccion_De_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Quince_Por_Ciento_Con_Fraccion_De_Centimo:
  definition result.relocation_expenses equals $123.45
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  # 15 por ciento de 123,45 euros = 18,5175 euros: la cadena va en `decimal` y se convierte a `money` una
  # sola vez, de modo que el céntimo es 18,52 (ADR 003 §3.d.1).
  assertion result.relocation_deduction = $18.52
```

```catala
#[test]
declaration scope Test_W2AS13_Quince_Por_Ciento_Con_Fraccion_Baja:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Quince_Por_Ciento_Con_Fraccion_Baja:
  definition result.relocation_expenses equals $1,234.56
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  # 15 por ciento de 1.234,56 euros = 185,184 euros, que redondeado una sola vez al céntimo son 185,18.
  assertion result.relocation_deduction = $185.18
```

## Art. 14 octies.1: el tope de 1.000 euros, sin trabajos especialmente cualificados

```catala
#[test]
declaration scope Test_W2AS13_Tope_Mil_U_Menos:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Tope_Mil_U_Menos:
  definition result.relocation_expenses equals $6,666.60
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  # u-0.01: 15 por ciento de 6.666,60 euros = 999,99 euros, un céntimo por debajo del límite de 1.000
  # euros del apartado 1.
  assertion result.relocation_deduction = $999.99
```

```catala
#[test]
declaration scope Test_W2AS13_Tope_Mil_U:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Tope_Mil_U:
  definition result.relocation_expenses equals $6,666.70
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  # u: 15 por ciento de 6.666,70 euros = 1.000,005 euros. Es el primer gasto cuyo producto alcanza el
  # límite de 1.000 euros de un solo contribuyente y el tope lo devuelve a 1.000,00.
  assertion result.relocation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS13_Tope_Mil_U_Mas:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Tope_Mil_U_Mas:
  definition result.relocation_expenses equals $6,666.80
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  # u+0.01: 15 por ciento de 6.666,80 euros = 1.000,02 euros sin tope; el límite del apartado 1 los
  # devuelve a 1.000,00. El punto u+0.01 de un tope no es alcanzable como resultado.
  assertion result.relocation_deduction < $1,000.01
  assertion result.relocation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS13_Tope_Mil_Muy_Por_Encima:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Tope_Mil_Muy_Por_Encima:
  definition result.relocation_expenses equals $10,000.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  # 15 por ciento de 10.000,00 euros = 1.500,00 euros, acotados en los 1.000 euros del apartado 1.
  assertion result.relocation_deduction = $1,000.00
```

## Art. 14 octies.1, párrafo segundo: el tope de 2.000 euros con trabajos especialmente cualificados

```catala
#[test]
declaration scope Test_W2AS13_Tope_Dos_Mil_Traslado_Cualificado:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Tope_Dos_Mil_Traslado_Cualificado:
  definition result.relocation_expenses equals $10,000.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  # El mismo gasto que el caso anterior con trabajo especialmente cualificado: 15 por ciento de 10.000,00
  # euros = 1.500,00 euros, que caben bajo el límite de 2.000 euros del párrafo segundo. Es el caso que
  # discrimina los dos topes.
  assertion result.relocation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2AS13_Tope_Mil_No_Aplica_Al_Cualificado:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Tope_Mil_No_Aplica_Al_Cualificado:
  definition result.relocation_expenses equals $6,667.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  # 15 por ciento de 6.667,00 euros = 1.000,05 euros: con trabajo especialmente cualificado el límite es
  # de 2.000 euros y la deducción no se queda en los 1.000,00 que daría el tope general.
  assertion result.relocation_deduction = $1,000.05
```

```catala
#[test]
declaration scope Test_W2AS13_Tope_Dos_Mil_Traslado_U_Menos:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Tope_Dos_Mil_Traslado_U_Menos:
  definition result.relocation_expenses equals $13,333.20
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  # u-0.01: 15 por ciento de 13.333,20 euros = 1.999,98 euros, dos céntimos por debajo del límite de
  # 2.000 euros del párrafo segundo.
  assertion result.relocation_deduction = $1,999.98
```

```catala
#[test]
declaration scope Test_W2AS13_Tope_Dos_Mil_Traslado_U:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Tope_Dos_Mil_Traslado_U:
  definition result.relocation_expenses equals $13,333.40
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  # u: 15 por ciento de 13.333,40 euros = 2.000,01 euros; el límite de 2.000 euros los devuelve a
  # 2.000,00. Ningún gasto de dos decimales da exactamente 2.000,00 porque 2.000 / 0,15 no es entero.
  assertion result.relocation_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS13_Tope_Dos_Mil_Traslado_U_Mas:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Tope_Dos_Mil_Traslado_U_Mas:
  definition result.relocation_expenses equals $13,333.60
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  # u+0.01: 15 por ciento de 13.333,60 euros = 2.000,04 euros sin tope y el límite del párrafo segundo
  # los devuelve a 2.000,00.
  assertion result.relocation_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS13_Tope_Dos_Mil_Traslado_Muy_Por_Encima:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Tope_Dos_Mil_Traslado_Muy_Por_Encima:
  definition result.relocation_expenses equals $20,000.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  # 15 por ciento de 20.000,00 euros = 3.000,00 euros, acotados en los 2.000 euros del párrafo segundo.
  assertion result.relocation_deduction = $2,000.00
```

## Art. 14 octies.2: el período del traslado y los tres ejercicios posteriores

```catala
#[test]
declaration scope Test_W2AS13_Dentro_Del_Periodo_Con_Deduccion:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Dentro_Del_Periodo_Con_Deduccion:
  definition result.relocation_expenses equals $6,666.70
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  # Con período aplicable y 6.666,70 euros de gastos la deducción es el tope de 1.000,00: el apartado 2
  # habilita los cuatro ejercicios y el apartado 1 acota el importe (ver los casos del tope).
  assertion result.relocation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS13_Ejercicio_Posterior_Sin_Mantenimiento:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Ejercicio_Posterior_Sin_Mantenimiento:
  definition result.relocation_expenses equals $6,666.70
  definition result.relocation_period_applies equals false
  definition result.highly_qualified_work equals false
  # Fuera del período del traslado y de los tres ejercicios posteriores —o en un ejercicio posterior en
  # el que no se mantienen los trabajos especialmente cualificados que el Manual exige— no hay deducción.
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS13_Fuera_Del_Periodo_Cualificado_Sin_Deduccion:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Fuera_Del_Periodo_Cualificado_Sin_Deduccion:
  definition result.relocation_expenses equals $1,000.00
  definition result.relocation_period_applies equals false
  definition result.highly_qualified_work equals true
  # El tope elevado del párrafo segundo no salva el requisito temporal del apartado 2: sin período
  # aplicable la deducción es cero aunque el trabajo sea especialmente cualificado.
  assertion result.relocation_deduction = $0.00
```

## Art. 14 octies: gastos de traslado negativos y suelo en `$0`

```catala
#[test]
declaration scope Test_W2AS13_Gastos_De_Traslado_Negativos_Suelo_Cero:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Gastos_De_Traslado_Negativos_Suelo_Cero:
  definition result.relocation_expenses equals -$1,234.56
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  # 15 por ciento de -1.234,56 euros = -185,184 euros: una cantidad de gastos negativa no puede producir
  # una deducción negativa y el suelo en $0 se aplica después del tope (ADR 003 §4.1).
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS13_Gastos_De_Traslado_Negativos_Cualificado_Suelo_Cero:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction
scope Test_W2AS13_Gastos_De_Traslado_Negativos_Cualificado_Suelo_Cero:
  definition result.relocation_expenses equals -$1,234.56
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  # El suelo en $0 es independiente del tope que resulte aplicable: con el límite de 2.000 euros el
  # producto negativo tampoco se cuela en la deducción.
  assertion result.relocation_deduction = $0.00
```
