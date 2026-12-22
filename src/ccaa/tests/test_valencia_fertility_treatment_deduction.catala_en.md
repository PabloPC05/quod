> Using Valencia_fertility_treatment_deduction

# Tests de frontera — W2-CV-23. Deducción por tratamientos de fertilidad (art. 4.Uno.ab de la Ley 13/1997 de la Comunitat Valenciana)

Los dos umbrales de edad del ticket —«una edad comprendida entre 40 y 45 años»— son un tramo
cerrado por los dos extremos (ADR 003 §1.2): 40 y 45 años incluidos. Al ser edades enteras, cada
frontera se prueba con el año anterior, el exacto y el siguiente: 39, 40 y 41 para el suelo y 44,
45 y 46 para el techo. El importe es una cuantía fija de 100 euros que no escala con el gasto
(ADR 005 §12), así que se comprueba que un gasto muy superior a 100 euros sigue devengando 100,00
y que un gasto de 0,01 euros ya abre el derecho; el gasto nulo y el negativo no devengan deducción.

Las clases de entrada del ticket se cubren en la última sección: `negative_money` con unas
cantidades satisfechas de `-$1,000.00`, que el módulo no convierte en deducción. El ticket no
declara `zero_divisor`, `empty_and_singleton_list` ni `boundary_dates`, y el `scope` no divide por
ningún dato ni recorre listas ni recibe fechas.

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

## 1. Frontera inferior de la edad — 40 años

```catala
#[test]
declaration scope Test_W2CV23_Coder_Edad_39:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Edad_39:
  # 39 años queda por debajo del tramo «entre 40 y 45 años»: no hay deducción.
  definition result.taxpayer_age equals 39
  definition result.treatment_amount equals $500.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV23_Coder_Edad_40:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Edad_40:
  # El extremo inferior del tramo es inclusivo: con 40 años la deducción es la cuantía fija.
  definition result.taxpayer_age equals 40
  definition result.treatment_amount equals $500.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV23_Coder_Edad_41:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Edad_41:
  # 41 años está dentro del tramo y la deducción se devenga igual.
  definition result.taxpayer_age equals 41
  definition result.treatment_amount equals $500.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

## 2. Frontera superior de la edad — 45 años

```catala
#[test]
declaration scope Test_W2CV23_Coder_Edad_44:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Edad_44:
  # 44 años está dentro del tramo y la deducción se devenga igual.
  definition result.taxpayer_age equals 44
  definition result.treatment_amount equals $500.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV23_Coder_Edad_45:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Edad_45:
  # El extremo superior del tramo también es inclusivo: con 45 años la deducción es la cuantía fija.
  definition result.taxpayer_age equals 45
  definition result.treatment_amount equals $500.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV23_Coder_Edad_46:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Edad_46:
  # 46 años queda por encima del tramo «entre 40 y 45 años»: no hay deducción.
  definition result.taxpayer_age equals 46
  definition result.treatment_amount equals $500.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0
```

## 3. La cuantía fija no escala con el gasto

```catala
#[test]
declaration scope Test_W2CV23_Coder_Gasto_Muy_Superior:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Gasto_Muy_Superior:
  # «100 euros» es una cuantía fija: con 5.000,00 euros satisfechos la deducción sigue siendo 100,00
  # y no el 100 % del gasto (ADR 005 §12).
  definition result.taxpayer_age equals 42
  definition result.treatment_amount equals $5,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV23_Coder_Gasto_Un_Centimo:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Gasto_Un_Centimo:
  # Cualquier cantidad satisfecha abre el derecho: con 0,01 euros la deducción ya es la cuantía fija
  # de 100,00, porque el importe no se recorta al gasto.
  definition result.taxpayer_age equals 42
  definition result.treatment_amount equals $0.01
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV23_Coder_Gasto_Cero:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Gasto_Cero:
  # «Por las cantidades satisfechas … en tratamientos de fertilidad» exige que se hayan satisfecho
  # cantidades: con 0,00 euros no hay hecho que abra la deducción.
  definition result.taxpayer_age equals 42
  definition result.treatment_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0
```

## 4. Límite de renta del párrafo primero del apartado Cuatro

```catala
#[test]
declaration scope Test_W2CV23_Coder_Sin_Limite_De_Renta:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Sin_Limite_De_Renta:
  # Art. 4.Uno.ab), párrafo segundo: si la suma de la base liquidable general y de la del ahorro
  # supera los límites del párrafo primero del apartado Cuatro, no hay deducción aunque la edad y el
  # gasto cumplan (el dato llega resuelto de W2-CV-03).
  definition result.taxpayer_age equals 42
  definition result.treatment_amount equals $500.00
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0
```

## 5. Coeficiente del art. 4.Cinco — cuantía fija multiplicada y acotada en cero

```catala
#[test]
declaration scope Test_W2CV23_Coder_Coeficiente_Medio:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Coeficiente_Medio:
  # ADR 005 §12: en una deducción de cuantía fija el coeficiente multiplica el importe. Con 0,5 la
  # deducción es 50,00, la mitad de los 100 euros legales.
  definition result.taxpayer_age equals 42
  definition result.treatment_amount equals $500.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.fertility_treatment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV23_Coder_Coeficiente_Cero:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Coeficiente_Cero:
  # Un coeficiente de 0,0 anula el importe legal de 100 euros.
  definition result.taxpayer_age equals 42
  definition result.treatment_amount equals $500.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.fertility_treatment_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV23_Coder_Coeficiente_Negativo:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Coeficiente_Negativo:
  # Un coeficiente negativo es un dato fuera de dominio: el producto sería negativo y la deducción
  # se acota en $0, porque una deducción en cuota nunca es negativa (ADR 003 §4.1).
  definition result.taxpayer_age equals 42
  definition result.treatment_amount equals $500.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.fertility_treatment_deduction = $0
```

## 6. Clase de entrada `negative_money` — cantidades satisfechas negativas

```catala
#[test]
declaration scope Test_W2CV23_Coder_Gasto_Negativo:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction

scope Test_W2CV23_Coder_Gasto_Negativo:
  # Cumplidos la edad y el límite de renta, unas cantidades satisfechas negativas son un dato fuera
  # de dominio y no devengan deducción: la salida se acota en $0 (ADR 003 §4.1).
  definition result.taxpayer_age equals 42
  definition result.treatment_amount equals -$1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0
```


```catala
#[test]
declaration scope Test_W2CV23_Generated_0:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_W2CV23_Generated_0:
  definition result.treatment_amount equals $1
  definition result.taxpayer_age equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.fertility_treatment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV23_Generated_1:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_W2CV23_Generated_1:
  definition result.treatment_amount equals $1
  definition result.taxpayer_age equals 39
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.fertility_treatment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV23_Generated_2:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_W2CV23_Generated_2:
  definition result.treatment_amount equals $1
  definition result.taxpayer_age equals 40
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.fertility_treatment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV23_Generated_3:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_W2CV23_Generated_3:
  definition result.treatment_amount equals $1
  definition result.taxpayer_age equals 41
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.fertility_treatment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV23_Generated_4:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_W2CV23_Generated_4:
  definition result.treatment_amount equals $1
  definition result.taxpayer_age equals 44
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.fertility_treatment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV23_Generated_5:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_W2CV23_Generated_5:
  definition result.treatment_amount equals $1
  definition result.taxpayer_age equals 45
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.fertility_treatment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV23_Generated_6:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_W2CV23_Generated_6:
  definition result.treatment_amount equals $1
  definition result.taxpayer_age equals 46
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.fertility_treatment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV23_Generated_7:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_W2CV23_Generated_7:
  definition result.treatment_amount equals -$0.01
  definition result.taxpayer_age equals 40
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV23_Generated_8:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_W2CV23_Generated_8:
  definition result.treatment_amount equals $0.00
  definition result.taxpayer_age equals 40
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV23_Generated_9:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_W2CV23_Generated_9:
  definition result.treatment_amount equals $0.01
  definition result.taxpayer_age equals 40
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV23_Generated_10:
  output result scope Valencia_fertility_treatment_deduction.ValenciaFertilityTreatmentDeduction
scope Test_W2CV23_Generated_10:
  definition result.treatment_amount equals $1
  definition result.taxpayer_age equals 45
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.fertility_treatment_deduction = $0
```
