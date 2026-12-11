> Using Valencia_household_employee_deduction

# Tests de frontera — W2-CV-08. Deducción por contratar personal del Sistema Especial de Empleados del Hogar (art. 4.Uno.i de la Ley 13/1997 de la Comunitat Valenciana)

Los umbrales en dinero del ticket —660, 1.100, 330 y 550 euros— son los tramos del límite de la
deducción y se prueban en `u - 0,01`, `u` y `u + 0,01`: el límite de 660 euros con un menor a cargo,
el de 1.100 con dos o más o con familia monoparental, el de 330 con un ascendiente y el de 550 con dos
o más. En cada frontera se prueba el punto inferior con un límite holgado (el 50 % de las cuotas es lo
que se deduce), el punto exacto, el punto superior con el límite de la letra como tope —el importe no
lo supera— y el punto superior con un límite mayor, para fijar que el importe de 660,01, 1.100,01,
330,01 o 550,01 euros existe y que lo que lo corta es el límite y no el redondeo. Se añade la frontera
de 1.430 euros, que es el máximo del artículo (1.100 + 330, ADR 005 §13), y el `$0` en `$0` y `$0.01`.

Los umbrales de edad —«menor de 5 años» del requisito a) y «mayores de 75 años, o de 65 años» con
discapacidad del mismo requisito— no se comparan en el `scope`: los dos recuentos cuentan solo a las
personas que ya los cumplen y el dato es del llamador (ADR 003 §4.2). Se prueban como rangos de
enteros (ADR 003 §1.2.4) allí donde el recuento cambia de tramo: ninguno, uno, dos y tres menores, y
ninguno, uno, dos y tres ascendientes. El 50 % del párrafo primero tampoco es un importe con céntimos
sino el porcentaje que abre la deducción: se prueba en los dos lados que puede tomar —el 50 % de las
cuotas por debajo del límite y el límite por debajo del 50 % de las cuotas— y en el medio céntimo, que
es donde se ve que la conversión a `money` se hace una sola vez (ADR 003 §3.d.1).

Los importes esperados están calculados a mano desde el texto del artículo: el 50 % de las cuotas
satisfechas, topado por la suma del tramo de descendientes (0, 660 o 1.100 euros) y del tramo de
ascendientes (0, 330 o 550 euros), minorada por el coeficiente del art. 4.Cinco y dividida entre los
contribuyentes con derecho (ADR 005 §12 y §13). Los casos de los arts. 4.Uno.i), 4.Cuatro y 4.Cinco
que el texto deja con datos de hecho —el contrato indefinido, la afiliación al Sistema Especial y la
convivencia— son precondiciones del llamador y no se prueban aquí.

Las clases de entrada del ticket se cubren en la sección 12: `negative_money` con unas cuotas
negativas, que el módulo acota en `$0`, y `zero_divisor` con `taxpayers_sharing_deduction` a 0, que el
módulo blinda con `Integer.max` antes de dividir (ADR 003 §4.4).

---


## 1. Frontera de los 660 euros — un menor a cargo (art. 4.Uno.i, párrafo tercero)

```catala
#[test]
declaration scope Test_W2CV08_Coder_Descendiente_Uno_Frontera_659_99:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Descendiente_Uno_Frontera_659_99:
  # `u - 0,01` del tramo de un menor: el 50 % de 1.319,98 euros son 659,99, por
  # debajo del límite de 660 euros, así que la deducción es el 50 % de las cuotas.
  definition result.household_employee_contributions equals $1,319.98
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $659.99
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Descendiente_Uno_Frontera_660:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Descendiente_Uno_Frontera_660:
  # `u` del tramo: 1.320 euros de cuotas dan 660 euros de deducción, que es
  # exactamente el límite del párrafo tercero.
  definition result.household_employee_contributions equals $1,320.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $660.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Descendiente_Uno_Frontera_660_01_Tope:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Descendiente_Uno_Frontera_660_01_Tope:
  # `u + 0,01` con el límite de la letra: el 50 % de 1.320,02 euros son 660,01,
  # pero el límite de 660 euros corta la deducción: el tope aguanta el céntimo.
  definition result.household_employee_contributions equals $1,320.02
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $660.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Descendiente_Dos_Frontera_660_01:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Descendiente_Dos_Frontera_660_01:
  # `u + 0,01` con un límite mayor: con dos menores el límite es de 1.100 euros y
  # los 660,01 euros del 50 % de las cuotas se deducen enteros, de modo que el
  # importe existe y no es un artefacto del redondeo.
  definition result.household_employee_contributions equals $1,320.02
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $660.01
```

## 2. Frontera de los 1.100 euros — dos menores o familia monoparental (art. 4.Uno.i, párrafo tercero)

```catala
#[test]
declaration scope Test_W2CV08_Coder_Descendientes_Dos_Frontera_1_099_99:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Descendientes_Dos_Frontera_1_099_99:
  # `u - 0,01` del tramo de dos menores: el 50 % de 2.199,98 euros son 1.099,99.
  definition result.household_employee_contributions equals $2,199.98
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,099.99
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Descendientes_Dos_Frontera_1_100:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Descendientes_Dos_Frontera_1_100:
  # `u` del tramo: 2.200 euros de cuotas dan 1.100 euros, el límite de dos menores.
  definition result.household_employee_contributions equals $2,200.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Descendientes_Dos_Frontera_1_100_01_Tope:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Descendientes_Dos_Frontera_1_100_01_Tope:
  # `u + 0,01` con el límite de la letra: 1.100,01 euros de 50 % quedan topados en
  # los 1.100 euros del tramo.
  definition result.household_employee_contributions equals $2,200.02
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Descendientes_Dos_Un_Ascendiente_Frontera_1_100_01:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Descendientes_Dos_Un_Ascendiente_Frontera_1_100_01:
  # `u + 0,01` con el límite de 1.430 euros: los 1.100,01 euros del 50 % de las
  # cuotas se deducen enteros porque la suma de los dos tramos deja sitio.
  definition result.household_employee_contributions equals $2,200.02
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,100.01
```

## 3. Frontera de los 330 euros — un ascendiente a cargo (art. 4.Uno.i, párrafo cuarto)

```catala
#[test]
declaration scope Test_W2CV08_Coder_Ascendiente_Uno_Frontera_329_99:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Ascendiente_Uno_Frontera_329_99:
  # `u - 0,01` del tramo de un ascendiente: el 50 % de 659,98 euros son 329,99.
  definition result.household_employee_contributions equals $659.98
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $329.99
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Ascendiente_Uno_Frontera_330:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Ascendiente_Uno_Frontera_330:
  # `u` del tramo: 660 euros de cuotas dan 330 euros, que es el límite.
  definition result.household_employee_contributions equals $660.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $330.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Ascendiente_Uno_Frontera_330_01_Tope:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Ascendiente_Uno_Frontera_330_01_Tope:
  # `u + 0,01` con el límite de la letra: 330,01 euros de 50 % quedan en 330.
  definition result.household_employee_contributions equals $660.02
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $330.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Ascendiente_Uno_Un_Menor_Frontera_330_01:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Ascendiente_Uno_Un_Menor_Frontera_330_01:
  # `u + 0,01` con la suma de los dos tramos (660 + 330 = 990): los 330,01 euros se
  # deducen enteros.
  definition result.household_employee_contributions equals $660.02
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $330.01
```

## 4. Frontera de los 550 euros — dos o más ascendientes (art. 4.Uno.i, párrafo cuarto)

```catala
#[test]
declaration scope Test_W2CV08_Coder_Ascendientes_Dos_Frontera_549_99:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Ascendientes_Dos_Frontera_549_99:
  # `u - 0,01` del tramo de dos ascendientes: el 50 % de 1.099,98 euros son 549,99.
  definition result.household_employee_contributions equals $1,099.98
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 2
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $549.99
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Ascendientes_Dos_Frontera_550:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Ascendientes_Dos_Frontera_550:
  # `u` del tramo: 1.100 euros de cuotas dan 550 euros, que es el límite.
  definition result.household_employee_contributions equals $1,100.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 2
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $550.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Ascendientes_Dos_Frontera_550_01_Tope:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Ascendientes_Dos_Frontera_550_01_Tope:
  # `u + 0,01` con el límite de la letra: 550,01 euros de 50 % quedan en 550.
  definition result.household_employee_contributions equals $1,100.02
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 2
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $550.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Ascendientes_Dos_Dos_Menores_Frontera_550_01:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Ascendientes_Dos_Dos_Menores_Frontera_550_01:
  # `u + 0,01` con la suma de los dos tramos (1.100 + 550 = 1.650): los 550,01
  # euros se deducen enteros.
  definition result.household_employee_contributions equals $1,100.02
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 2
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $550.01
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Ascendientes_Tres:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Ascendientes_Tres:
  # `u + 1` del recuento de ascendientes: tres ascendientes siguen dando el tramo de
  # 550 euros, porque el párrafo cuarto solo distingue uno de dos o más.
  definition result.household_employee_contributions equals $1,500.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 3
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $550.00
```

## 5. Frontera de los 1.430 euros — suma de los dos tramos (ADR 005 §13)

```catala
#[test]
declaration scope Test_W2CV08_Coder_Suma_Frontera_1_429_99:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Suma_Frontera_1_429_99:
  # `u - 0,01` del límite máximo: el 50 % de 2.859,98 euros son 1.429,99, por debajo
  # de los 1.430 euros que suman el tramo de dos menores y el de un ascendiente.
  definition result.household_employee_contributions equals $2,859.98
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,429.99
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Suma_Frontera_1_430:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Suma_Frontera_1_430:
  # `u` del límite máximo: 2.860 euros de cuotas dan 1.430 euros, que es la suma de
  # 1.100 (dos menores) y 330 (un ascendiente) del ejemplo del Manual de Renta 2025.
  definition result.household_employee_contributions equals $2,860.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,430.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Suma_Frontera_1_430_01_Tope:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Suma_Frontera_1_430_01_Tope:
  # `u + 0,01` del límite máximo: 1.430,01 euros de 50 % quedan topados en los
  # 1.430 euros de la suma de los dos tramos.
  definition result.household_employee_contributions equals $2,860.02
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,430.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Suma_Dos_Menores_Dos_Ascendientes_Frontera_1_430_01:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Suma_Dos_Menores_Dos_Ascendientes_Frontera_1_430_01:
  # `u + 0,01` con un límite mayor (1.100 + 550 = 1.650): los 1.430,01 euros del
  # 50 % se deducen enteros.
  definition result.household_employee_contributions equals $2,860.02
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 2
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,430.01
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Suma_Dos_Menores_Dos_Ascendientes_Entero:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Suma_Dos_Menores_Dos_Ascendientes_Entero:
  # El límite de la suma cuando el 50 % de las cuotas lo supera: 1.100 + 550 = 1.650
  # euros con 4.000 euros de cuotas.
  definition result.household_employee_contributions equals $4,000.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 2
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,650.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Suma_Un_Menor_Un_Ascendiente:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Suma_Un_Menor_Un_Ascendiente:
  # La suma con los dos tramos bajos: 660 + 330 = 990 euros de límite con 2.000 euros
  # de cuotas, que dan 1.000 euros de 50 %.
  definition result.household_employee_contributions equals $2,000.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $990.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Suma_Caso_Control_Manual_Renta_2025:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Suma_Caso_Control_Manual_Renta_2025:
  # Caso de control del ADR 005 §13 y del Manual de Renta 2025 («Límite máximo:
  # 1.430 euros (1.100 por los dos hijos + 330 por ascendiente…)»): dos menores y un
  # ascendiente con 2.541,42 euros de cuotas dan 1.270,71 euros, que es el 50 % de
  # las cuotas y está por debajo del límite de 1.430 euros.
  definition result.household_employee_contributions equals $2,541.42
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,270.71
```

## 6. Requisito a): a quién se tiene a cargo (art. 4.Uno.i, párrafo segundo)

```catala
#[test]
declaration scope Test_W2CV08_Coder_Sin_Menores_Ni_Ascendientes:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Sin_Menores_Ni_Ascendientes:
  # `u - 1` del recuento de menores y de ascendientes: sin ninguna persona a cargo el
  # requisito a) no se cumple y no hay tramo, por muchas cuotas que se hayan pagado.
  definition result.household_employee_contributions equals $2,000.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Un_Menor:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Un_Menor:
  # `u` del recuento de menores: un menor de cinco años a cargo da el tramo de 660
  # euros y el límite corta el 50 % de 2.000 euros (1.000).
  definition result.household_employee_contributions equals $2,000.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $660.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Frontera_Recuento_Dos_Menores:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Frontera_Recuento_Dos_Menores:
  # `u + 1` del recuento de menores: dos menores dan el tramo de 1.100 euros, que corta
  # el 50 % de 2.500 euros de cuotas (1.250): la deducción es el límite, no la mitad.
  definition result.household_employee_contributions equals $2,500.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Tres_Menores:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Tres_Menores:
  # Tres menores siguen dando el tramo de 1.100 euros: el párrafo tercero distingue
  # uno de dos o más.
  definition result.household_employee_contributions equals $2,500.00
  definition result.dependent_minors_under_five equals 3
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Ascendiente_Uno:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Ascendiente_Uno:
  # Un ascendiente a cargo, sin menores: tramo de 330 euros, que corta el 50 % de
  # 1.000 euros (500).
  definition result.household_employee_contributions equals $1,000.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $330.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Ascendientes_Dos:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Ascendientes_Dos:
  # Dos ascendientes: tramo de 550 euros, que corta el 50 % de 1.500 euros (750).
  definition result.household_employee_contributions equals $1,500.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 2
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $550.00
```

## 7. Familia monoparental (decisión 3 del módulo)

```catala
#[test]
declaration scope Test_W2CV08_Coder_Familia_Monoparental_Un_Menor:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Familia_Monoparental_Un_Menor:
  # Con un menor a cargo, la familia monoparental eleva el tramo de 660 a 1.100
  # euros: el 50 % de 2.500 euros (1.250) queda topado en 1.100.
  definition result.household_employee_contributions equals $2,500.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals true
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Familia_Monoparental_Dos_Menores:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Familia_Monoparental_Dos_Menores:
  # Con dos menores el tramo ya era de 1.100 euros: la familia monoparental no lo
  # sube más.
  definition result.household_employee_contributions equals $2,500.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals true
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Familia_Monoparental_Sin_Personas_A_Cargo:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Familia_Monoparental_Sin_Personas_A_Cargo:
  # La familia monoparental no crea el derecho: sin menores ni ascendientes a cargo
  # el requisito a) no se cumple y la deducción es cero (decisión 3 del módulo).
  definition result.household_employee_contributions equals $2,000.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals true
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Familia_Monoparental_Solo_Ascendiente:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Familia_Monoparental_Solo_Ascendiente:
  # Con un ascendiente y ningún menor la familia monoparental no eleva nada: el
  # límite es el tramo de ascendientes, 330 euros (decisión 3 del módulo).
  definition result.household_employee_contributions equals $1,000.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals true
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $330.00
```

## 8. Coeficiente del art. 4.Cinco (ADR 005 §12)

```catala
#[test]
declaration scope Test_W2CV08_Coder_Coeficiente_Medio:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Coeficiente_Medio:
  # Con coeficiente 0,5 el límite se minora a la mitad: (1.100 + 330) × 0,5 = 715
  # euros, y no 1.430 × 0,5 sobre el resultado de un límite de 1.430 (ADR 005 §12).
  definition result.household_employee_contributions equals $2,000.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $715.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Coeficiente_Minora_El_Limite_No_El_Resultado:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Coeficiente_Minora_El_Limite_No_El_Resultado:
  # El caso que distingue las dos lecturas: con 2.000 euros de cuotas el 50 % son
  # 1.000 euros, así que el coeficiente no cambia nada… salvo si minorase el
  # resultado. Con coeficiente 0,5 sobre el límite la deducción es 715 euros, no
  # 500.
  definition result.household_employee_contributions equals $1,500.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $715.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Coeficiente_Cero:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Coeficiente_Cero:
  # En la parte alta del tramo del art. 4.Cinco el coeficiente llega a 0: no queda
  # deducción aunque haya personas a cargo y cuotas satisfechas.
  definition result.household_employee_contributions equals $2,000.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

## 9. Prorrateo del límite entre contribuyentes (art. 4.Uno.i, párrafo quinto; ADR 005 §13)

```catala
#[test]
declaration scope Test_W2CV08_Coder_Prorrateo_Dos_Contribuyentes:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Prorrateo_Dos_Contribuyentes:
  # Dos contribuyentes con derecho a la deducción: el límite de 660 euros se reparte
  # por partes iguales y cada uno deduce 330 euros.
  definition result.household_employee_contributions equals $2,000.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_deduction = $330.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Prorrateo_Tres_Contribuyentes_Redondeo_Unico:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Prorrateo_Tres_Contribuyentes_Redondeo_Unico:
  # 1.430 entre 3 son 476,666… euros: el redondeo único al céntimo da 476,67 y no
  # los 476,66 de una cadena con el límite ya redondeado (ADR 003 §3.d.1).
  definition result.household_employee_contributions equals $2,000.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.household_employee_deduction = $476.67
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Prorrateo_Dos_Con_Coeficiente:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Prorrateo_Dos_Con_Coeficiente:
  # Coeficiente y prorrateo en la misma cadena `decimal`: (660 + 330) × 0,5 entre 2
  # son 247,50 euros.
  definition result.household_employee_contributions equals $1,000.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_deduction = $247.50
```

## 10. Medio céntimo y redondeo único (ADR 003 §3.d.1)

```catala
#[test]
declaration scope Test_W2CV08_Coder_Redondeo_Medio_Centimo_Al_Alza:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Redondeo_Medio_Centimo_Al_Alza:
  # El 50 % de 1.000,01 euros son 500,005: la conversión a `money` redondea alejándose
  # de cero y da 500,01 euros.
  definition result.household_employee_contributions equals $1,000.01
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $500.01
```

## 11. Requisitos b) y de renta (art. 4.Uno.i.b y art. 4.Cuatro)

```catala
#[test]
declaration scope Test_W2CV08_Coder_Sin_Actividad_Por_Cuenta_Propia_O_Ajena:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Sin_Actividad_Por_Cuenta_Propia_O_Ajena:
  # Requisito b): si el contribuyente no desarrolla actividades por cuenta propia o
  # ajena no hay deducción, aunque tenga dos menores y cuotas satisfechas.
  definition result.household_employee_contributions equals $2,000.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Limite_De_Renta_No_Cumplido:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Limite_De_Renta_No_Cumplido:
  # Art. 4.Cuatro al que remite el párrafo sexto de la letra i): por encima de 30.000
  # euros (47.000 en conjunta) no hay deducción. El dato llega de W2-CV-03.
  definition result.household_employee_contributions equals $2,000.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Los_Dos_Requisitos_Incumplidos:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Los_Dos_Requisitos_Incumplidos:
  # Los dos requisitos incumplidos a la vez: las excepciones están encadenadas, de
  # modo que la deducción es $0 sin `Conflict` (AGENTS.md §1.2).
  definition result.household_employee_contributions equals $2,000.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals false
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Requisitos_Cumplidos:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Requisitos_Cumplidos:
  # Las dos ramas cumplidas: el 50 % de 1.200 euros son 600 euros, por debajo del
  # límite de 660.
  definition result.household_employee_contributions equals $1,200.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $600.00
```

## 12. Clases de entrada obligatorias del ticket

```catala
#[test]
declaration scope Test_W2CV08_Coder_Cuotas_Negativas:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Cuotas_Negativas:
  # `negative_money`: unas cuotas satisfechas negativas son un dato fuera de dominio y
  # la deducción se acota en $0, porque una deducción en cuota no puede ser negativa
  # (ADR 003 §4.1).
  definition result.household_employee_contributions equals -$1,000.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Cuotas_Cero:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Cuotas_Cero:
  # `$0` del umbral de las cuotas: sin cuotas satisfechas no hay nada que deducir.
  definition result.household_employee_contributions equals $0.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Cuotas_Un_Centimo:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Cuotas_Un_Centimo:
  # `$0,01` del umbral de las cuotas: el 50 % de un céntimo es medio céntimo y el
  # redondeo único lo lleva a 0,01 euros.
  definition result.household_employee_contributions equals $0.01
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CV08_Coder_Divisor_Cero:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction

scope Test_W2CV08_Coder_Divisor_Cero:
  # `zero_divisor`: con `taxpayers_sharing_deduction` a 0 el límite no se divide,
  # porque el módulo acota el divisor a 1 antes de dividir (ADR 003 §4.4): 660 euros
  # de tramo con 2.000 euros de cuotas quedan en 660.
  definition result.household_employee_contributions equals $2,000.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.household_employee_deduction = $660.00
```
