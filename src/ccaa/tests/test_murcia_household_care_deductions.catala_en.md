> Using Murcia_household_care_deductions

# Tests (Coder) — W2-MU-12 Deducción por conciliación: cuidado de descendientes menores y de
# ascendientes mayores de 65 años

Umbrales del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`:

- **34.000,00 euros** del art. 1.Once.2.b) y del art. 1.Once.3.b): 33.999,99, 34.000,00 y 34.000,01,
  medidos sobre la suma de las bases imponibles general y del ahorro. «No debe superar» es `<=`
  (ADR 003 §1.1), así que el importe exacto da derecho y el céntimo siguiente lo quita. En el
  apartado 2.b) la suma es la de la unidad familiar y llega compuesta; en el 3.b) es la del
  contribuyente y llega en las dos bases separadas, que el módulo suma —con una de ellas negativa en
  un caso—.
- **400,00 euros** de los arts. 1.Once.1 y 1.Once.3: el tope se lee en la propia deducción, porque el
  precepto no compara ninguna base con el tope sino que recorta el 20 por 100 de las cuotas
  ingresadas. 399,99 euros salen de 1.999,95 de cuotas, 400,00 de 2.000,00 y 400,01 de 2.000,05, que
  el límite deja en 400,00. Se añaden 1.999,98 (399,996, que redondea a 400,00) y 2.001,00 (400,20,
  que el tope recorta), que fijan el efecto del céntimo.
- **800,00 euros** del art. 1.Once.4: 799,99, 800,00 y 800,01 de suma de las dos deducciones, con
  `has_contracted_distinct_persons` a cierto. Como cada deducción ya está acotada en 400 euros, el
  tope conjunto solo se alcanza con importes de entrada fuera de dominio; los casos de 800,01 y de
  900,00 lo fijan y los de 799,99 y 800,00 prueban que el límite exacto no recorta.
- **20 %** de los arts. 1.Once.1 y 1.Once.3: el coeficiente se prueba por su valor exacto en todas
  las fronteras de dinero de arriba.

El `$0` aparece en cada magnitud de dinero en `$0.00` y `$0.01`: cuotas ingresadas de 0,00 y 0,01
—cuyo 20 por 100 es 0,002 y redondea a 0,00— y suma de deducciones de 0,00, 0,01.

Los 12 años y los 65 años no son fronteras ejecutables: la `catala-metadata` congelada no publica
fechas de nacimiento ni meses, y las dos edades llegan resueltas dentro de `requirements_met` (nota 3
y nota 4 del módulo). Los casos de requisitos incumplidos (`requirements_met = false`) fijan el otro
extremo de esas dos clases.

La clase de entrada del ticket es `negative_money`: cuotas ingresadas de -$1.234,56 en los dos
apartados, que la deducción acota en `$0` (ADR 003 §4.1), y una base imponible del ahorro negativa que
se conserva con su signo para comparar con el límite (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1).

Los importes esperados están calculados a mano desde el art. 1.Once, sin ejecutar el módulo.

## Artículo 1.Once.1 y 1.Once.2 — cuidado de descendientes menores

### Frontera de 34.000 euros del apartado 2.b)

```catala
#[test]
declaration scope Test_W2MU12_Descendientes_Limite_Bajo:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction
scope Test_W2MU12_Descendientes_Limite_Bajo:
  # Art. 1.Once.2.b): con 33.999,99 euros de suma de bases en la unidad familiar el límite se cumple
  # y las cuotas de 2.000,00 dan el 20 % = 400,00, que es justo el tope del apartado 1.
  definition result.household_employee_contributions equals $2,000.00
  definition result.family_unit_tax_bases_sum equals $33,999.99
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2MU12_Descendientes_Limite_Exacto:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction
scope Test_W2MU12_Descendientes_Limite_Exacto:
  # Art. 1.Once.2.b): «no debe superar» es `<=` (ADR 003 §1.1), así que 34.000,00 euros exactos de
  # suma de bases dan derecho: 20 % de 1.500,00 = 300,00.
  definition result.household_employee_contributions equals $1,500.00
  definition result.family_unit_tax_bases_sum equals $34,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU12_Descendientes_Limite_Excedido:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction
scope Test_W2MU12_Descendientes_Limite_Excedido:
  # Art. 1.Once.2.b): un céntimo por encima del umbral, 34.000,01 euros, deja la deducción en 0,00
  # aunque los requisitos de las letras a) a d) se cumplan y las cuotas sean de 2.000,00.
  definition result.household_employee_contributions equals $2,000.00
  definition result.family_unit_tax_bases_sum equals $34,000.01
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Descendientes_Bases_Negativas:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction
scope Test_W2MU12_Descendientes_Bases_Negativas:
  # Art. 1.Once.2.b) y arts. 48.a y 50.3 LIRPF: la suma de bases negativas se conserva con su signo
  # (ADR 003 §4.1) y el límite se cumple, así que la deducción es el 20 % de 2.000,00 = 400,00.
  definition result.household_employee_contributions equals $2,000.00
  definition result.family_unit_tax_bases_sum equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2MU12_Descendientes_Requisitos_No:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction
scope Test_W2MU12_Descendientes_Requisitos_No:
  # Art. 1.Once.2.a) a d): sin el alta como empleador del hogar familiar, sin hijo menor de 12 años
  # con derecho al mínimo por descendientes o sin rendimientos del trabajo o de actividades
  # económicas no hay deducción, aunque el límite de bases se cumpla holgadamente.
  definition result.household_employee_contributions equals $2,000.00
  definition result.family_unit_tax_bases_sum equals $20,000.00
  definition result.requirements_met equals false
  assertion result.childcare_reconciliation_deduction = $0.00
```

### Frontera de 400 euros del apartado 1

```catala
#[test]
declaration scope Test_W2MU12_Descendientes_Tope_Bajo:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction
scope Test_W2MU12_Descendientes_Tope_Bajo:
  # Art. 1.Once.1: 20 % de 1.999,95 = 399,99, un céntimo por debajo del tope, que no la recorta.
  definition result.household_employee_contributions equals $1,999.95
  definition result.family_unit_tax_bases_sum equals $20,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $399.99
```

```catala
#[test]
declaration scope Test_W2MU12_Descendientes_Tope_Exacto:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction
scope Test_W2MU12_Descendientes_Tope_Exacto:
  # Art. 1.Once.1: 20 % de 2.000,00 = 400,00, el límite exacto del precepto.
  definition result.household_employee_contributions equals $2,000.00
  definition result.family_unit_tax_bases_sum equals $20,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2MU12_Descendientes_Tope_Excedido:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction
scope Test_W2MU12_Descendientes_Tope_Excedido:
  # Art. 1.Once.1: 20 % de 2.000,05 = 400,01, que el límite de 400 euros anuales deja en 400,00.
  definition result.household_employee_contributions equals $2,000.05
  definition result.family_unit_tax_bases_sum equals $20,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2MU12_Descendientes_Redondeo_Al_Centimo:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction
scope Test_W2MU12_Descendientes_Redondeo_Al_Centimo:
  # Art. 1.Once.1 y ADR 003 §3.c.1 y §3.d.1: 20 % de 1.999,98 = 399,996, que redondea al céntimo más
  # próximo (400,00) en la única conversión a `money` de la cadena.
  definition result.household_employee_contributions equals $1,999.98
  definition result.family_unit_tax_bases_sum equals $20,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2MU12_Descendientes_Tope_Muy_Excedido:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction
scope Test_W2MU12_Descendientes_Tope_Muy_Excedido:
  # Art. 1.Once.1: con 2.001,00 euros de cuotas el 20 % son 400,20 y el tope anual los recorta a
  # 400,00: el límite no se prorratea por meses ni por persona empleada.
  definition result.household_employee_contributions equals $2,001.00
  definition result.family_unit_tax_bases_sum equals $20,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $400.00
```

### Suelo de `$0` y cuotas negativas

```catala
#[test]
declaration scope Test_W2MU12_Descendientes_Cuotas_Cero:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction
scope Test_W2MU12_Descendientes_Cuotas_Cero:
  # Art. 1.Once.1: sin cuotas ingresadas no hay base de la deducción: 20 % de 0,00 = 0,00.
  definition result.household_employee_contributions equals $0.00
  definition result.family_unit_tax_bases_sum equals $20,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Descendientes_Cuotas_Un_Centimo:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction
scope Test_W2MU12_Descendientes_Cuotas_Un_Centimo:
  # Art. 1.Once.1 y ADR 003 §3.d.1: 20 % de 0,01 = 0,002, que redondea a 0,00 en la única conversión
  # a `money`.
  definition result.household_employee_contributions equals $0.01
  definition result.family_unit_tax_bases_sum equals $20,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Descendientes_Cuotas_Negativas:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction
scope Test_W2MU12_Descendientes_Cuotas_Negativas:
  # Clase `negative_money` y ADR 003 §4.1: una cuota negativa de -1.234,56 da 20 % = -246,91, y la
  # deducción se acota en `$0` porque una minoración en cuota nunca resta. La base de 20.000,00
  # cumple el límite.
  definition result.household_employee_contributions equals -$1,234.56
  definition result.family_unit_tax_bases_sum equals $20,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $0.00
```

## Artículo 1.Once.3 — cuidado de ascendientes mayores de 65 años

### Frontera de 34.000 euros del apartado 3.b)

```catala
#[test]
declaration scope Test_W2MU12_Ascendientes_Limite_Bajo:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction
scope Test_W2MU12_Ascendientes_Limite_Bajo:
  # Art. 1.Once.3.b): 30.000,00 + 3.999,99 = 33.999,99 euros de suma de bases del contribuyente, un
  # céntimo por debajo del umbral: 20 % de 2.000,00 = 400,00.
  definition result.household_employee_contributions equals $2,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $3,999.99
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2MU12_Ascendientes_Limite_Exacto:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction
scope Test_W2MU12_Ascendientes_Limite_Exacto:
  # Art. 1.Once.3.b): 30.000,00 + 4.000,00 = 34.000,00 euros exactos de suma de bases dan derecho,
  # porque «no debe superar» es `<=` (ADR 003 §1.1).
  definition result.household_employee_contributions equals $1,500.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU12_Ascendientes_Limite_Excedido:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction
scope Test_W2MU12_Ascendientes_Limite_Excedido:
  # Art. 1.Once.3.b): 30.000,00 + 4.000,01 = 34.000,01 euros, un céntimo por encima del umbral, y la
  # deducción queda en 0,00 aunque los requisitos de las letras a) y c) se cumplan.
  definition result.household_employee_contributions equals $2,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $4,000.01
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Ascendientes_Ahorro_Negativo:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction
scope Test_W2MU12_Ascendientes_Ahorro_Negativo:
  # Clase `negative_money` y art. 1.Once.3.b) con arts. 48.a y 50.3 LIRPF: la base del ahorro negativa
  # se conserva con su signo (ADR 003 §4.1) y la suma 35.000,00 + (-1.000,00) = 34.000,00 euros da
  # justo en el umbral: 20 % de 2.000,00 = 400,00.
  definition result.household_employee_contributions equals $2,000.00
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $400.00
```

### Frontera de 400 euros del apartado 3

```catala
#[test]
declaration scope Test_W2MU12_Ascendientes_Tope_Bajo:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction
scope Test_W2MU12_Ascendientes_Tope_Bajo:
  # Art. 1.Once.3: 20 % de 1.999,95 = 399,99, un céntimo por debajo del límite de 400 euros anuales.
  definition result.household_employee_contributions equals $1,999.95
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $399.99
```

```catala
#[test]
declaration scope Test_W2MU12_Ascendientes_Tope_Exacto:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction
scope Test_W2MU12_Ascendientes_Tope_Exacto:
  # Art. 1.Once.3: 20 % de 2.000,00 = 400,00, el límite exacto del apartado 3.
  definition result.household_employee_contributions equals $2,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2MU12_Ascendientes_Tope_Excedido:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction
scope Test_W2MU12_Ascendientes_Tope_Excedido:
  # Art. 1.Once.3: 20 % de 2.000,05 = 400,01, que el límite de 400 euros anuales deja en 400,00.
  definition result.household_employee_contributions equals $2,000.05
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $400.00
```

### Suelo de `$0`, cuotas negativas y requisitos incumplidos

```catala
#[test]
declaration scope Test_W2MU12_Ascendientes_Cuotas_Cero:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction
scope Test_W2MU12_Ascendientes_Cuotas_Cero:
  # Art. 1.Once.3: sin cuotas ingresadas la deducción es 0,00 aunque el ascendiente genere el mínimo
  # por ascendientes y el límite de bases se cumpla.
  definition result.household_employee_contributions equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Ascendientes_Cuotas_Un_Centimo:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction
scope Test_W2MU12_Ascendientes_Cuotas_Un_Centimo:
  # Art. 1.Once.3 y ADR 003 §3.d.1: 20 % de 0,01 = 0,002, que redondea a 0,00.
  definition result.household_employee_contributions equals $0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Ascendientes_Cuotas_Negativas:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction
scope Test_W2MU12_Ascendientes_Cuotas_Negativas:
  # Clase `negative_money` y ADR 003 §4.1: 20 % de -1.234,56 = -246,91 y la deducción se acota en
  # `$0`, porque una minoración en cuota nunca resta.
  definition result.household_employee_contributions equals -$1,234.56
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Ascendientes_Requisitos_No:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction
scope Test_W2MU12_Ascendientes_Requisitos_No:
  # Art. 1.Once.3.a) y c): sin el alta como empleador del hogar familiar o sin rendimientos del
  # trabajo o de actividades económicas no hay deducción, con el límite de bases holgado.
  definition result.household_employee_contributions equals $2,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals false
  assertion result.ascendant_care_reconciliation_deduction = $0.00
```

## Artículo 1.Once.4 — límite conjunto de 800 euros

### Frontera de 800 euros con personas distintas contratadas

```catala
#[test]
declaration scope Test_W2MU12_Conjunto_Tope_Bajo:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit
scope Test_W2MU12_Conjunto_Tope_Bajo:
  # Art. 1.Once.4: con personas distintas contratadas, 399,99 + 400,00 = 799,99 euros de suma no
  # llegan al tope conjunto de 800 anuales: 799,99.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $399.99
  definition result.ascendant_care_reconciliation_deduction equals $400.00
  assertion result.combined_household_care_deductions = $799.99
```

```catala
#[test]
declaration scope Test_W2MU12_Conjunto_Tope_Exacto:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit
scope Test_W2MU12_Conjunto_Tope_Exacto:
  # Art. 1.Once.4: 400,00 + 400,00 = 800,00 euros, el límite máximo en total exacto: no se recorta.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $400.00
  definition result.ascendant_care_reconciliation_deduction equals $400.00
  assertion result.combined_household_care_deductions = $800.00
```

```catala
#[test]
declaration scope Test_W2MU12_Conjunto_Tope_Excedido:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit
scope Test_W2MU12_Conjunto_Tope_Excedido:
  # Art. 1.Once.4: 400,00 + 400,01 = 800,01 euros, un céntimo por encima del tope conjunto, que los
  # deja en 800,00 porque el precepto lo fija «en ese caso» como límite máximo en total.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $400.00
  definition result.ascendant_care_reconciliation_deduction equals $400.01
  assertion result.combined_household_care_deductions = $800.00
```

```catala
#[test]
declaration scope Test_W2MU12_Conjunto_Tope_Muy_Excedido:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit
scope Test_W2MU12_Conjunto_Tope_Muy_Excedido:
  # Art. 1.Once.4: 500,00 + 400,00 = 900,00 euros de deducciones de entrada (importes fuera de
  # dominio, porque cada apartado acota en 400) y el tope conjunto los recorta a 800,00.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $500.00
  definition result.ascendant_care_reconciliation_deduction equals $400.00
  assertion result.combined_household_care_deductions = $800.00
```

### Aplicación con una única persona (Manual 2025) y suelo de `$0`

```catala
#[test]
declaration scope Test_W2MU12_Conjunto_Una_Sola_Persona:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit
scope Test_W2MU12_Conjunto_Una_Sola_Persona:
  # Art. 1.Once.4 y Manual 2025 (nota 5): con una única persona que preste los servicios «de forma
  # sucesiva, no simultánea» las dos deducciones se aplican sin el tope conjunto, que el precepto
  # reserva a las personas distintas: 400,00 + 400,00 = 800,00.
  definition result.has_contracted_distinct_persons equals false
  definition result.childcare_reconciliation_deduction equals $400.00
  definition result.ascendant_care_reconciliation_deduction equals $400.00
  assertion result.combined_household_care_deductions = $800.00
```

```catala
#[test]
declaration scope Test_W2MU12_Conjunto_Una_Sola_Persona_Sin_Tope:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit
scope Test_W2MU12_Conjunto_Una_Sola_Persona_Sin_Tope:
  # Art. 1.Once.4 y Manual 2025 (nota 5): sin la contratación simultánea de personas distintas la
  # regla base no añade un tope que la ley no manda en ese caso, así que 500,00 + 400,00 = 900,00 se
  # devuelven íntegros; con personas distintas el mismo par daría 800,00.
  definition result.has_contracted_distinct_persons equals false
  definition result.childcare_reconciliation_deduction equals $500.00
  definition result.ascendant_care_reconciliation_deduction equals $400.00
  assertion result.combined_household_care_deductions = $900.00
```

```catala
#[test]
declaration scope Test_W2MU12_Conjunto_Una_Sola_Persona_Tope_Excedido:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit
scope Test_W2MU12_Conjunto_Una_Sola_Persona_Tope_Excedido:
  # Art. 1.Once.4 y Manual 2025 (nota 5): el mismo par de 400,00 + 400,01 = 800,01 euros que con
  # personas distintas se recorta a 800,00 se devuelve íntegro cuando la única persona contratada
  # presta los servicios de forma sucesiva, porque el tope conjunto es «en ese caso».
  definition result.has_contracted_distinct_persons equals false
  definition result.childcare_reconciliation_deduction equals $400.00
  definition result.ascendant_care_reconciliation_deduction equals $400.01
  assertion result.combined_household_care_deductions = $800.01
```

```catala
#[test]
declaration scope Test_W2MU12_Conjunto_Una_Deduccion:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit
scope Test_W2MU12_Conjunto_Una_Deduccion:
  # Art. 1.Once.4: si solo se aplica una de las dos deducciones —la otra llega a 0,00— no hay
  # aplicación simultánea y el tope conjunto no recorta: 400,00 + 0,00 = 400,00.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $400.00
  definition result.ascendant_care_reconciliation_deduction equals $0.00
  assertion result.combined_household_care_deductions = $400.00
```

```catala
#[test]
declaration scope Test_W2MU12_Conjunto_Cero:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit
scope Test_W2MU12_Conjunto_Cero:
  # Art. 1.Once.4: sin ninguna de las dos deducciones la suma es 0,00.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $0.00
  definition result.ascendant_care_reconciliation_deduction equals $0.00
  assertion result.combined_household_care_deductions = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Conjunto_Cero_Un_Centimo:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit
scope Test_W2MU12_Conjunto_Cero_Un_Centimo:
  # Art. 1.Once.4: 0,01 + 0,00 = 0,01 euros, por debajo del tope conjunto, que no recorta.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $0.01
  definition result.ascendant_care_reconciliation_deduction equals $0.00
  assertion result.combined_household_care_deductions = $0.01
```

```catala
#[test]
declaration scope Test_W2MU12_Conjunto_Deducciones_Negativas:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit
scope Test_W2MU12_Conjunto_Deducciones_Negativas:
  # Clase `negative_money` y ADR 003 §4.1: -500,00 + (-100,00) = -600,00 y la suma se acota en `$0`,
  # porque la deducción conjunta tampoco puede restar.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals -$500.00
  definition result.ascendant_care_reconciliation_deduction equals -$100.00
  assertion result.combined_household_care_deductions = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Conjunto_Deduccion_Negativa_Y_Positiva:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit
scope Test_W2MU12_Conjunto_Deduccion_Negativa_Y_Positiva:
  # Clase `negative_money` y ADR 003 §4.1: una deducción negativa de -50,00 junto a otra de 400,00
  # da 350,00, que está por debajo del tope conjunto y no se recorta.
  definition result.has_contracted_distinct_persons equals false
  definition result.childcare_reconciliation_deduction equals -$50.00
  definition result.ascendant_care_reconciliation_deduction equals $400.00
  assertion result.combined_household_care_deductions = $350.00
```
