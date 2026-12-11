> Using Murcia_working_women_deduction
> Using Fiscal_types

# Tests (Coder) — W2-MU-15 Deducción autonómica para mujeres trabajadoras (art. 1.Catorce del Decreto Legislativo 1/2010 de Murcia)

Los dos umbrales en dinero del ticket se prueban en sus tres puntos: la suma de las bases
imponibles del art. 1.Catorce.2 en `u - 0.01`, `u` y `u + 0.01` para las dos modalidades de
declaración —20.000,00 euros en individual y 40.000,00 en conjunta—, con el límite dentro del
derecho («no supere» es `<=`, ADR 003 §1.1) y un céntimo más fuera. Los otros cuatro umbrales del
backlog no son importes de una comparación del módulo y se cubren con las dos ramas del hecho
acreditado del llamador: 18 años (el llamador incluye en `entitled_children` solo los hijos menores
de 18 años, art. 1.Catorce.1), 75 años, 65 por 100 y 183 días (art. 1.Catorce.3, dentro de
`requirements_met`). El umbral del prorrateo del art. 1.Catorce.4 se prueba en sus dos fronteras:
cero días trabajados y período completo.

Las cuantías legales de 300, 350 y 400 euros se contrastan al céntimo en cada caso, junto con los
400 euros por persona dependiente a cargo, que el ADR 006 §7 prorratea como las demás. Todas las
cifras esperadas están calculadas a mano desde el artículo, sin ejecutar el módulo: el caso de
control del ADR 006 §7 da 149,59 + 174,52 + 199,45 = 523,56 y el de la fracción de céntimo por
sumando, con un solo día trabajado, 0,82 + 0,96 + 1,10 = 2,88.

Las clases de entrada del ticket se cubren así: `negative_money` con bases imponibles negativas
(los dos imports del caso correspondiente); `empty_and_singleton_list` con la lista de hijos vacía
y con una lista de un solo hijo; `zero_divisor` con `days_in_tax_period` a cero, que es el divisor
del prorrateo (el módulo lo protege con `Integer.max` y acota la fracción en `[0, 1]`, ADR 003
§3.e.2).

## 1. Art. 1.Catorce.1 y 4 — cuantías por hijo y por persona dependiente a cargo, con prorrateo

```catala
#[test]
declaration scope Test_W2MU15_Coder_Caso_Control_ADR_006_7:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Caso_Control_ADR_006_7:
  # Caso de control del ADR 006 §7: primer hijo (300,00), segundo hijo (350,00) y una persona
  # dependiente a cargo (400,00), con 182 de los 365 días trabajados. Proporción 182 ÷ 365 =
  # 0,4986301369…: 149,59 + 174,52 + 199,45 = 523,56.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 182 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 182 }]
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $523.56
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Sin_Dias_Trabajados:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Sin_Dias_Trabajados:
  # Frontera inferior del prorrateo del art. 1.Catorce.4: cero días trabajados deja la deducción
  # en 0,00, también la cuantía por persona dependiente a cargo (ADR 006 §7).
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 0 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 0 }]
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Periodo_Completo:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Periodo_Completo:
  # Frontera superior del prorrateo: 365 de 365 días trabajados dan la cuantía íntegra 300,00 +
  # 350,00 + 400,00 = 1.050,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $1,050.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Fraccion_De_Centimo_Por_Sumando:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Fraccion_De_Centimo_Por_Sumando:
  # Un solo día trabajado de 365: 300 ÷ 365 = 0,8219… → 0,82; 350 ÷ 365 = 0,9589… → 0,96;
  # 400 ÷ 365 = 1,0958… → 1,10. Un único redondeo por sumando (ADR 003 §3.d.1); total 2,88.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 1 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 1 }]
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $2.88
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Tercer_Hijo_Y_Sucesivos:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Tercer_Hijo_Y_Sucesivos:
  # Art. 1.Catorce.1: el tercer hijo y los sucesivos valen 400,00 cada uno; con período completo,
  # 300,00 + 350,00 + 400,00 + 400,00 = 1.450,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 3 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 4 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $1,450.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Requisitos_Cumplidos_Persona_Dependiente:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Requisitos_Cumplidos_Persona_Dependiente:
  # Art. 1.Catorce.1 y 3: con el hecho acreditado del llamador (ascendiente mayor de 75 años o
  # grado igual o superior al 65 por 100, con convivencia de más de 183 días), el hijo menor de 18
  # años y la persona dependiente suman 300,00 + 400,00 = 700,00 con período completo.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $700.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Requisitos_No_Cumplidos:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Requisitos_No_Cumplidos:
  # Art. 1.Catorce.3 y 5: sin el hecho acreditado (por ejemplo, convivencia de 183 días o menos, o
  # una misma persona dando derecho a dos cuantías) no hay deducción, aunque las cuantías del
  # apartado 1 y los días trabajados estén completos.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals false
  assertion result.working_women_deduction = $0
```

## 2. Art. 1.Catorce.2 — límite de 20.000 euros en declaración individual

```catala
#[test]
declaration scope Test_W2MU15_Coder_Individual_U_Menos_001:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Individual_U_Menos_001:
  # `u - 0.01` del umbral de 20.000,00 en individual: 19.999,99 euros de suma de bases dan derecho.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Individual_U:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Individual_U:
  # `u` del umbral: 20.000,00 euros exactos de suma de bases siguen dando derecho («no supere» es
  # `<=`, ADR 003 §1.1), con la base general y la del ahorro repartidas.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Individual_U_Mas_001:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Individual_U_Mas_001:
  # `u + 0.01` del umbral: 20.000,01 euros en individual dejan la deducción en cero.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Individual_Frontera_U_Literal:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Individual_Frontera_U_Literal:
  # `u` del umbral con la suma de bases en un solo importe: 20.000,00 euros de base general y
  # 0,00 del ahorro son 20.000,00 exactos, que no superan el límite individual del art.
  # 1.Catorce.2 («no supere» es `<=`, ADR 003 §1.1) y dan los 300,00 euros del primer hijo.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Individual_Frontera_U_Mas_Literal:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Individual_Frontera_U_Mas_Literal:
  # `u + 0.01` del umbral con la suma de bases en un solo importe: 20.000,01 euros de base
  # general y 0,00 del ahorro superan el límite individual y dejan la deducción en cero.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0
```

## 3. Art. 1.Catorce.2 — límite de 40.000 euros en declaración conjunta

```catala
#[test]
declaration scope Test_W2MU15_Coder_Conjunta_U_Menos_001:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Conjunta_U_Menos_001:
  # `u - 0.01` del umbral de 40.000,00 en conjunta: 39.999,99 euros dan derecho.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Conjunta_U:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Conjunta_U:
  # `u` del umbral: 40.000,00 euros exactos en conjunta siguen dando derecho.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Conjunta_U_Mas_001:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Conjunta_U_Mas_001:
  # `u + 0.01` del umbral: 40.000,01 euros en conjunta dejan la deducción en cero.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Conjunta_Por_Encima_Del_Limite_Individual:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Conjunta_Por_Encima_Del_Limite_Individual:
  # La modalidad elige el umbral: 20.000,01 euros, que en individual quitan la deducción, siguen
  # dando derecho en conjunta porque el límite es 40.000,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Conjunta_Frontera_U_Menos_Literal:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Conjunta_Frontera_U_Menos_Literal:
  # `u - 0.01` del umbral de 40.000,00 en conjunta con la suma de bases en un solo importe:
  # 39.999,99 euros de base general y 0,00 del ahorro dan derecho a los 300,00 del primer hijo.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Conjunta_Frontera_U_Literal:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Conjunta_Frontera_U_Literal:
  # `u` del umbral de 40.000,00 en conjunta con la suma de bases en un solo importe: 40.000,00
  # euros de base general y 0,00 del ahorro siguen sin superar el límite del art. 1.Catorce.2.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Conjunta_Frontera_U_Mas_Literal:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Conjunta_Frontera_U_Mas_Literal:
  # `u + 0.01` del umbral de 40.000,00 en conjunta con la suma de bases en un solo importe:
  # 40.000,01 euros de base general y 0,00 del ahorro superan el límite y dejan la deducción en
  # cero.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0
```

## 4. Clases de entrada del ticket

```catala
#[test]
declaration scope Test_W2MU15_Coder_Lista_Vacia_Sin_Personas_Dependientes:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Lista_Vacia_Sin_Personas_Dependientes:
  # `empty_and_singleton_list`, extremo vacío: sin hijos que generen cuantía ni personas
  # dependientes a cargo la deducción es cero.
  definition result.entitled_children equals []
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Lista_Vacia_Con_Persona_Dependiente:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Lista_Vacia_Con_Persona_Dependiente:
  # Lista vacía con una persona dependiente a cargo: la cuantía de 400,00 euros del art.
  # 1.Catorce.1 se aplica íntegra porque la lista vacía no declara días trabajados (decisión 3 de
  # la cabecera del módulo; duda abierta del ticket).
  definition result.entitled_children equals []
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Lista_De_Un_Elemento:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Lista_De_Un_Elemento:
  # `empty_and_singleton_list`, extremo de un solo elemento: un primer hijo con período completo
  # vale 300,00 euros.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Divisor_Cero_Periodo_Sin_Dias_Trabajados:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Divisor_Cero_Periodo_Sin_Dias_Trabajados:
  # `zero_divisor`: el divisor del prorrateo (`days_in_tax_period`) a cero no divide por cero; sin
  # días trabajados la proporción es 0 y la deducción queda en cero.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 0 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 0 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Divisor_Cero_Con_Dias_Declarados:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Divisor_Cero_Con_Dias_Declarados:
  # `zero_divisor`: con el período a cero y días declarados, el denominador protegido da una
  # proporción mayor que 1 que la acotación en `[0, 1]` (ADR 003 §3.e.2) lleva a la cuantía íntegra
  # de 300,00 euros. Es un dato fuera de dominio y no un supuesto regulado (ADR 003 §4.4).
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 182 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Dias_Trabajados_Mayores_Que_El_Periodo:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Dias_Trabajados_Mayores_Que_El_Periodo:
  # Frontera superior de la proporción: 400 días trabajados de un período de 365 dan la cuantía
  # íntegra y nunca más (fracción acotada en `[0, 1]`).
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 400 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Bases_Negativas:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Bases_Negativas:
  # `negative_money`: una base imponible general o del ahorro negativa conserva su signo (ADR 003
  # §4.1) y no impide el límite del art. 1.Catorce.2: la suma queda muy por debajo de 20.000,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Base_Cero:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Base_Cero:
  # `$0` del umbral: sin base imponible el límite se cumple y la deducción es la íntegra.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Base_Cero_Y_Un_Centimo:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Base_Cero_Y_Un_Centimo:
  # `$0.01`: un céntimo de base imponible tampoco supera el límite del art. 1.Catorce.2.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU15_Coder_Contador_De_Personas_Dependientes_Negativo:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Coder_Contador_De_Personas_Dependientes_Negativo:
  # Un contador de personas dependientes negativo es un dato fuera de dominio y no resta cuantía:
  # se acota en cero (ADR 003 §4.1) y solo queda la cuantía del hijo.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals -2
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```
