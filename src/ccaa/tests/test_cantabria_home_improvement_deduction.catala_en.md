> Using Cantabria_home_improvement_deduction
> Using Fiscal_types

# Tests de frontera — W2-CB-09. Deducción por obras de mejora en viviendas (art. 2.3)

Los umbrales en dinero del art. 2.3 se prueban en `u-0.01`, `u` y `u+0.01`: el límite anual de
1.000 euros en tributación individual, el de 1.500 en tributación conjunta y los topes
incrementados en 500 euros por cada declarante con un grado de discapacidad igual o superior al
65 % (1.500 en individual con un declarante con el grado, 2.000 y 2.500 en conjunta con uno y con
dos). La base se prueba en `$0` y en `$0.01`, y el incremento de 500 euros en su frontera de cuenta:
cero declarantes con el grado frente a uno, y uno frente a dos.

Los dos umbrales del backlog tienen naturaleza distinta. El 15 % es el tipo aplicable y no un
umbral monetario: se fija en su valor exacto sobre una base redonda y en los dos céntimos que lo
hacen redondear hacia abajo y hacia arriba. El 65 % es el grado que acredita el llamador y no entra
en el cálculo del importe: solo decide quién suma los 500 euros de incremento, así que su frontera
se prueba como cuenta de declarantes acreditados (0 frente a 1 en individual, 1 frente a 2 en
conjunta).

Los importes esperados están calculados a mano desde el párrafo primero y el párrafo cuarto del
art. 2.3, sin ejecutar el módulo. La cadena es `min(15 % × base; tope)` con el tope
`1.000 + 500 × n` en individual —`n` acotado en `[0, 1]`— y `1.500 + 500 × n` en conjunta, con una
sola conversión a `money` y el resultado acotado en `$0` (ADR 003 §3.d.1 y §4.1).

La clase de entrada del ticket se cubre así: `negative_money`, con bases negativas que dejan la
deducción en `$0` (ADR 003 §4.1) y con un contador de declarantes negativo que no resta del límite
anual.

## Base de la deducción y tipo del 15 %

```catala
#[test]
declaration scope Test_W2CB09_Base_Cero:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Base_Cero:
  definition result.qualifying_works_expenses_paid equals $0
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  # Base en `$0`: el 15 % es 0 y la deducción no llega al céntimo.
  assertion result.home_improvement_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB09_Base_Un_Centimo:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Base_Un_Centimo:
  definition result.qualifying_works_expenses_paid equals $0.01
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  # `$0.01` de obras: el 15 % son 0,0015 euros, que la conversión única a `money` redondea a 0,00 (ADR 003 §3.d.1).
  assertion result.home_improvement_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB09_Tipo_Quince_Por_Ciento_Exacto:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Tipo_Quince_Por_Ciento_Exacto:
  definition result.qualifying_works_expenses_paid equals $100.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  # El 15 por 100 de 100 euros son 15 euros exactos, muy por debajo del límite anual.
  assertion result.home_improvement_deduction = $15.00
```
```catala
#[test]
declaration scope Test_W2CB09_Tipo_Redondeo_Hacia_Abajo:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Tipo_Redondeo_Hacia_Abajo:
  definition result.qualifying_works_expenses_paid equals $0.03
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  # El 15 % de 0,03 euros son 0,0045 euros, por debajo del medio céntimo: la conversión única a `money` redondea a 0,00 (ADR 003 §3.d.1 y §3.e.1).
  assertion result.home_improvement_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB09_Tipo_Redondeo_Hacia_Arriba:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Tipo_Redondeo_Hacia_Arriba:
  definition result.qualifying_works_expenses_paid equals $0.10
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  # El 15 % de 0,10 euros son 0,015 euros, medio céntimo exacto, que redondea hacia arriba a 0,02 alejándose de cero (ADR 003 §3.d.1 y §3.e.1).
  assertion result.home_improvement_deduction = $0.02
```

## Límite anual de 1.000 euros en tributación individual

```catala
#[test]
declaration scope Test_W2CB09_Individual_Limite_Menos_Un_Centimo:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Individual_Limite_Menos_Un_Centimo:
  definition result.qualifying_works_expenses_paid equals $6,666.60
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  # El 15 % de 6.666,60 euros son 999,99: un céntimo por debajo del límite, así que no hay tope.
  assertion result.home_improvement_deduction = $999.99
```
```catala
#[test]
declaration scope Test_W2CB09_Individual_Limite_Exacto:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Individual_Limite_Exacto:
  definition result.qualifying_works_expenses_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  # El 15 % de 10.000 euros son 1.500, por encima del límite individual de 1.000 sin discapacidad: la deducción se queda en 1.000,00.
  assertion result.home_improvement_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CB09_Individual_Limite_Mas_Un_Centimo:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Individual_Limite_Mas_Un_Centimo:
  definition result.qualifying_works_expenses_paid equals $6,666.74
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  # El 15 % de 6.666,74 euros son 1.000,01, un céntimo por encima del límite: el tope lo recorta a 1.000,00.
  assertion result.home_improvement_deduction = $1,000.00
```

## Límite de 1.500 euros en individual con un declarante con el grado del 65 %

```catala
#[test]
declaration scope Test_W2CB09_Individual_Con_Discapacidad_Limite_Menos_Un_Centimo:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Individual_Con_Discapacidad_Limite_Menos_Un_Centimo:
  definition result.qualifying_works_expenses_paid equals $9,999.93
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  # Un declarante con el grado del 65 % sube el límite a 1.500: el 15 % de 9.999,93 euros son 1.499,99 y no hay tope.
  assertion result.home_improvement_deduction = $1,499.99
```
```catala
#[test]
declaration scope Test_W2CB09_Individual_Con_Discapacidad_Limite_Exacto:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Individual_Con_Discapacidad_Limite_Exacto:
  definition result.qualifying_works_expenses_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  # El 15 % de 10.000 euros son 1.500 exactos, que es el límite individual incrementado en los 500 euros del párrafo cuarto.
  assertion result.home_improvement_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_W2CB09_Individual_Con_Discapacidad_Limite_Mas_Un_Centimo:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Individual_Con_Discapacidad_Limite_Mas_Un_Centimo:
  definition result.qualifying_works_expenses_paid equals $10,000.07
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  # El 15 % de 10.000,07 euros son 1.500,01: el tope incrementado los recorta a 1.500,00.
  assertion result.home_improvement_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_W2CB09_Individual_Con_Discapacidad_Contador_Dos:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Individual_Con_Discapacidad_Contador_Dos:
  definition result.qualifying_works_expenses_paid equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 2
  # En tributación individual el incremento es disyuntivo —basta el contribuyente con el grado—, así que un contador de 2 no duplica los 500 euros: el límite sigue en 1.500.
  assertion result.home_improvement_deduction = $1,500.00
```

## Límite anual de 1.500 euros en tributación conjunta sin declarantes con el grado

```catala
#[test]
declaration scope Test_W2CB09_Conjunta_Limite_Menos_Un_Centimo:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Conjunta_Limite_Menos_Un_Centimo:
  definition result.qualifying_works_expenses_paid equals $9,999.93
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  # El 15 % de 9.999,93 euros son 1.499,99: un céntimo por debajo del límite conjunto de 1.500.
  assertion result.home_improvement_deduction = $1,499.99
```
```catala
#[test]
declaration scope Test_W2CB09_Conjunta_Limite_Exacto:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Conjunta_Limite_Exacto:
  definition result.qualifying_works_expenses_paid equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  # El 15 % de 10.000 euros son 1.500 exactos, el límite anual de la tributación conjunta.
  assertion result.home_improvement_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_W2CB09_Conjunta_Limite_Mas_Un_Centimo:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Conjunta_Limite_Mas_Un_Centimo:
  definition result.qualifying_works_expenses_paid equals $10,000.07
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  # El 15 % de 10.000,07 euros son 1.500,01, que el límite conjunto recorta a 1.500,00.
  assertion result.home_improvement_deduction = $1,500.00
```

## Incremento de 500 euros en conjunta con un declarante con el grado: límite de 2.000

```catala
#[test]
declaration scope Test_W2CB09_Conjunta_Un_Declarante_Limite_Menos_Un_Centimo:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Conjunta_Un_Declarante_Limite_Menos_Un_Centimo:
  definition result.qualifying_works_expenses_paid equals $13,333.26
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 1
  # Un declarante con el grado en conjunta sube el límite a 2.000: el 15 % de 13.333,26 euros son 1.999,99 y no hay tope.
  assertion result.home_improvement_deduction = $1,999.99
```
```catala
#[test]
declaration scope Test_W2CB09_Conjunta_Un_Declarante_Limite_Exacto:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Conjunta_Un_Declarante_Limite_Exacto:
  definition result.qualifying_works_expenses_paid equals $13,333.34
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 1
  # El 15 % de 13.333,34 euros son 2.000,00: el límite de 1.500 incrementado en 500 por el declarante con el grado.
  assertion result.home_improvement_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_W2CB09_Conjunta_Un_Declarante_Limite_Mas_Un_Centimo:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Conjunta_Un_Declarante_Limite_Mas_Un_Centimo:
  definition result.qualifying_works_expenses_paid equals $13,333.47
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 1
  # El 15 % de 13.333,47 euros son 2.000,02, que el tope incrementado recorta a 2.000,00.
  assertion result.home_improvement_deduction = $2,000.00
```

## Incremento de 500 euros por cada declarante: límite de 2.500 con dos declarantes

```catala
#[test]
declaration scope Test_W2CB09_Conjunta_Dos_Declarantes_Limite_Menos_Un_Centimo:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Conjunta_Dos_Declarantes_Limite_Menos_Un_Centimo:
  definition result.qualifying_works_expenses_paid equals $16,666.60
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 2
  # Dos declarantes con el grado en conjunta suben el límite a 2.500: el 15 % de 16.666,60 euros son 2.499,99.
  assertion result.home_improvement_deduction = $2,499.99
```
```catala
#[test]
declaration scope Test_W2CB09_Conjunta_Dos_Declarantes_Limite_Exacto:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Conjunta_Dos_Declarantes_Limite_Exacto:
  definition result.qualifying_works_expenses_paid equals $16,666.67
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 2
  # El 15 % de 16.666,67 euros son 2.500,00: 1.500 más 500 por cada uno de los dos declarantes con el grado.
  assertion result.home_improvement_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_W2CB09_Conjunta_Dos_Declarantes_Limite_Mas_Un_Centimo:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Conjunta_Dos_Declarantes_Limite_Mas_Un_Centimo:
  definition result.qualifying_works_expenses_paid equals $16,666.74
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 2
  # El 15 % de 16.666,74 euros son 2.500,01, que el tope de 2.500 recorta.
  assertion result.home_improvement_deduction = $2,500.00
```

## Clases de entrada: dinero negativo y contador negativo

```catala
#[test]
declaration scope Test_W2CB09_Base_Negativa_Individual:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Base_Negativa_Individual:
  definition result.qualifying_works_expenses_paid equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  # Una base negativa —dato fuera de dominio del llamador— daría una deducción de −150,00: el suelo en `$0` la deja en cero (ADR 003 §4.1).
  assertion result.home_improvement_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB09_Base_Negativa_Conjunta:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Base_Negativa_Conjunta:
  definition result.qualifying_works_expenses_paid equals -$0.01
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 2
  # Una base de −0,01 euros da −0,0015, que redondea a −0,00 y el suelo mantiene en cero.
  assertion result.home_improvement_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB09_Contador_Negativo_Acotado_Individual:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Contador_Negativo_Acotado_Individual:
  definition result.qualifying_works_expenses_paid equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals -3
  # Un contador negativo no puede restar del límite: acotado en `[0, 1]` deja el tope individual en 1.000,00.
  assertion result.home_improvement_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CB09_Contador_Negativo_Acotado_Conjunta:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_W2CB09_Contador_Negativo_Acotado_Conjunta:
  definition result.qualifying_works_expenses_paid equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals -1
  # En conjunta el contador se acota por abajo en 0: el tope se queda en los 1.500 euros de la regla general.
  assertion result.home_improvement_deduction = $1,500.00
```
