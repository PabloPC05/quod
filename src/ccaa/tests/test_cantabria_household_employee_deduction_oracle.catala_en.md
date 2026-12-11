> Using Cantabria_household_employee_deduction

# Tests (Oracle) — W2-CB-08 Deducción por ayuda doméstica: cotización al Sistema Especial para Empleados de Hogar (art. 2.14)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), artículo **2.14**, líneas **354-367**. La interfaz que se
prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/cantabria.json`, con
huella `5a201c11025613ac54abe9139765f1e12e0101de7ef9649b38d202573843ccfc`: un solo scope,
`CantabriaHouseholdEmployeeDeduction`, con tres entradas
(`household_employee_social_security_contributions`, `requirements_met`, `prorated_share`), dos
`internal` (`deduction_before_cap`, `deduction_amount`) y una salida
(`household_employee_deduction`).

## 0. Texto literal del artículo (cita del BOE, sin resumir)

### Artículo 2.14 — Deducción por ayuda doméstica (líneas 354-367)

```text
14\. Deducción por ayuda doméstica.

El contribuyente podrá deducirse el 20 % del importe satisfecho en el período impositivo por cuenta del empleador o empleadora a la Seguridad Social correspondiente a la cotización anual de un empleado o empleada del hogar familiar, con un límite de 300 euros, siempre que sus funciones sean desempeñadas en el domicilio que constituya la vivienda habitual del empleador o empleadora, y que conste inscrita en la Tesorería General de la Seguridad Social la afiliación en Cantabria al Sistema Especial del Régimen General de la Seguridad Social de Empleados del Hogar, de la persona empleada.

En el caso de que se opte por declaración individual solo se podrán deducir por una persona empleada, pudiendo prorratearse entre ellos el importe de la deducción.

Para que sea de aplicación la deducción el contribuyente ha de encontrarse en alguno de los tres supuestos siguientes:

a) Que el contribuyente o, en su caso, su cónyuge o pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Cantabria tengan uno o más hijos menores de edad y los dos perciban rentas del trabajo o rendimientos de actividades económicas, o bien sea una familia monoparental con uno o más hijos en la que el progenitor perciba rentas del trabajo o rendimientos de actividades económicas.

b) Que el contribuyente o, en su caso, su cónyuge o pareja inscrita en el Registro de parejas de hecho de la Comunidad Autónoma de Cantabria, sea de edad igual o superior a setenta y cinco años.

c) Que forme parte del hogar familiar una persona que tenga reconocido un grado de discapacidad física, psíquica o sensorial igual o superior al 65 % de acuerdo con el baremo a que se refiere el artículo 367 del texto refundido de la Ley General de la Seguridad Social, aprobado por Real Decreto Legislativo 8/2015, de 30 de octubre. En este caso el empleador podrá ser la propia persona con discapacidad o un familiar con el que conviva, que sea ascendiente, descendiente, cónyuge o hermano.
```

## 1. Regla que este fichero deduce a mano del texto del BOE

### 1.1 El importe deducible

«El contribuyente podrá deducirse el **20 % del importe satisfecho** en el período impositivo […]
correspondiente a la cotización anual de un empleado o empleada del hogar familiar, **con un límite de
300 euros**». Son dos operaciones sobre una sola magnitud: un porcentaje y un tope. No hay escala, no
hay mínimo personal, no hay prorrateo por días.

Llamando `C` a `household_employee_social_security_contributions` y `s` a `prorated_share`:

```
deducción = max($0.00, min(300,00, 0,20 × C) × s)
```

El «20 %» es `0.20` en `decimal` y el tope «300 euros» es un importe legal en `money` (ADR 003 §3.b:
los topes se expresan con `Money.min` sobre `money`). La cadena `0,20 × C × s` se arrastra en `decimal`
y se convierte a `money` **una sola vez** (ADR 003 §3.d.1 y §3.c.1): dos redondeos intermedios moverían
el resultado un céntimo (§8 lo prueba con un caso discriminante).

### 1.2 «con un límite de 300 euros»: es un tope del importe, no del porcentaje

El límite se aplica al resultado del porcentaje, y muerde a partir de la cotización en la que
`0,20 × C = 300,00`, es decir `C = 1.500,00` exactos. Por debajo de esa cotización el importe es el 20 %
puro; por encima, la deducción se queda en los 300 euros. La frontera se prueba en §3 con
`C = 1.499,99`, `C = 1.500,00` y `C = 1.500,01`.

Observación aritmética que el redondeo final no altera: `0,20 × 1.499,99 = 299,998`, que es menor que
el tope pero se redondea a `300,00`. El caso se incluye justamente para fijar que el tope no se compara
después de redondear: el importe legal es `299,998` y su expresión al céntimo, `300,00`.

### 1.3 El prorrateo: las dos lecturas del texto dan el mismo número

El párrafo segundo dice «**pudiendo prorratearse entre ellos el importe de la deducción**», y la nota
del Planner (Manual 2025, epígrafe «Por ayuda doméstica») lo desarrolla como «se prorrateará por mitades
la suma de los pagos realizados por ambos **y el límite de 300 euros anuales**». Las dos lecturas son
aritméticamente la misma cuando la fracción es la misma en los dos factores, porque para `0 ≤ s`:

```
s × min(300, 0,20 × C) = min(300 × s, 0,20 × C × s)
```

De ahí que esta discrepancia aparente **no** sea una contradicción entre la spec y el BOE: no hay
ningún caso en el que prorratear antes del tope y prorratear después den resultados distintos. Lo que sí
se distingue, y es lo que se prueba en §4, es si la fracción multiplica o no; un módulo que ignore
`prorated_share` devolvería `300,00` donde el texto manda `150,00`.

Cuando un solo cónyuge es empleador, el contrato del Planner fija `prorated_share = 1` (nota del
backlog). Los valores de `s` **fuera de `[0, 1]` no se prueban aquí**: la metadata congelada los declara
fuera de dominio («Fracción acotada en `[0, 1]`») y las notas del Planner los llaman precondición del
llamador, que es la regla de ADR 003 §4.4 («las precondiciones son del llamador y se documentan, no se
enmascaran»). Queda anotado como duda en el cierre JSON (§9.2), porque un módulo que acote a `[0, 1]` y
otro que no lo haga darían resultados distintos ante una entrada fuera de dominio.

### 1.4 Los tres supuestos del precepto y la afiliación

El párrafo «Para que sea de aplicación la deducción el contribuyente ha de encontrarse en alguno de los
tres supuestos siguientes» más la condición de afiliación en Cantabria al Sistema Especial del primer
párrafo están condensados en la entrada booleana `requirements_met`: la spec los recibe **acreditados**
por el llamador y el módulo no los recalcula (ADR 003 §4.2: «nada que no esté en `sources/` se modela:
entra como `input`»). Por eso el único borde observable de las letras a), b) y c) es el booleano, que se
prueba en sus dos valores (§5), y los umbrales de 75 años y del 65 % no son calculables desde esta
interfaz (§9.1).

### 1.5 «solo se podrán deducir por una persona empleada»

Igual que el punto anterior: el número de personas empleadas no es una entrada del scope. La cotización
que llega es la de la única persona empleada del hogar; un llamador con dos empleadas está fuera de
dominio. No hay, por tanto, ningún caso de lista vacía ni de un solo elemento que probar: la metadata
congelada no declara entradas de tipo lista.

### 1.6 Contrato de las entradas, tal como las entrega el llamador

```
-- household_employee_social_security_contributions: cotización anual a la Seguridad Social por
   cuenta del empleador, «correspondiente a la cotización anual de un empleado o empleada del hogar
   familiar» (art. 2.14, párrafo primero). Importe no negativo; un valor negativo deja la deducción en
   $0.00 (ADR 003 §4.1, regla de las deducciones en cuota).
-- requirements_met: uno de los tres supuestos de las letras a), b) y c) del art. 2.14, más la
   afiliación en Cantabria al Sistema Especial del Régimen General de Empleados del Hogar inscrita en
   la Tesorería General de la Seguridad Social, acreditados por el llamador.
-- prorated_share: fracción de reparto de la deducción entre los cónyuges o parejas de hecho
   («pudiendo prorratearse entre ellos el importe de la deducción», párrafo segundo); vale 1 cuando un
   solo cónyuge es empleador. En [0, 1]; los valores fuera de ese intervalo son precondición del
   llamador y no se prueban (ADR 003 §4.4).
```

## 2. El 20 por ciento del art. 2.14 — el céntimo de la base

Fracción de reparto fija en `1` (un solo empleador) y `requirements_met = true`: lo único que se mueve
es el porcentaje. La cotización se elige para que el tercer decimal del producto quede a un lado y al
otro del medio céntimo.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Rate_Exact_200_00:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Rate_Exact_200_00:
  # Cotización redonda: 20 % × 1.000,00 = 200,00 exactos → $200.00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Rate_One_Cent_Base:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Rate_One_Cent_Base:
  # Un céntimo más de cotización: 20 % × 1.000,01 = 200,002 → el tercer decimal no
  # llega al medio céntimo → $200.00. El céntimo de la base no se pierde en la
  # cadena (ADR 003 §3.d: un solo redondeo, al final).
  definition result.household_employee_social_security_contributions equals $1,000.01
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Rate_Third_Decimal_Down:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Rate_Third_Decimal_Down:
  # 20 % × 1.000,02 = 200,004 → cuarto decimal por debajo del medio céntimo →
  # $200.00 y no $200.01.
  definition result.household_employee_social_security_contributions equals $1,000.02
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Rate_Third_Decimal_Up:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Rate_Third_Decimal_Up:
  # 20 % × 1.000,03 = 200,006 → tercer decimal 6, por encima del medio céntimo →
  # $200.01. Es el caso que separa redondear de truncar: truncado daría $200.00.
  definition result.household_employee_social_security_contributions equals $1,000.03
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $200.01
```

## 3. El tope de 300 euros — frontera en la cotización

El tope muerde cuando `0,20 × C` supera `300,00`, es decir a partir de `C = 1.500,00`. La frontera se
prueba en `u − 0,01 = 1.499,99`, `u = 1.500,00` y `u + 0,01 = 1.500,01`, más dos cotizaciones muy por
encima del tope y una por debajo que ya roza los 300 euros sin llegar.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Cap_Under_1499_90:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Cap_Under_1499_90:
  # Muy por debajo de la frontera del tope: 20 % × 1.499,90 = 299,98, que no llega
  # a 300,00 → $299.98. La deducción es el 20 % puro, no el tope.
  definition result.household_employee_social_security_contributions equals $1,499.90
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $299.98
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Cap_Under_1499_97:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Cap_Under_1499_97:
  # 20 % × 1.499,97 = 299,994 → redondeo al céntimo más próximo → $299.99. Tres
  # céntimos por debajo de la frontera del tope y el importe ya no es 300,00.
  definition result.household_employee_social_security_contributions equals $1,499.97
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $299.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Cap_Under_1499_99:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Cap_Under_1499_99:
  # u − 0,01 de la frontera del tope: 20 % × 1.499,99 = 299,998, que es MENOR que
  # el límite de 300,00 pero se redondea al céntimo más próximo → $300.00. El tope
  # se compara en decimal, sobre 299,998, no sobre el importe ya redondeado; el
  # resultado coincide con el tope, y por eso el caso siguiente hace falta para
  # separar «tope» de «acercarse al tope».
  definition result.household_employee_social_security_contributions equals $1,499.99
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Cap_At_1500_00:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Cap_At_1500_00:
  # u de la frontera: 20 % × 1.500,00 = 300,00, exactamente el límite legal
  # («con un límite de 300 euros», que es un máximo, `<=`) → $300.00. Ni 299,99 ni
  # 300,01: el valor exacto pertenece al tope.
  definition result.household_employee_social_security_contributions equals $1,500.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Cap_Over_1500_01:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Cap_Over_1500_01:
  # u + 0,01: 20 % × 1.500,01 = 300,002, ya por encima del límite → el tope lo
  # recorta a $300.00 (no $300.00 por redondeo, sino por límite legal).
  definition result.household_employee_social_security_contributions equals $1,500.01
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Cap_Far_Above_3000:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Cap_Far_Above_3000:
  # Cotización del doble de la frontera: 20 % × 3.000,00 = 600,00 → tope → $300.00.
  # Un módulo que aplicara el 20 % sin tope devolvería $600.00.
  definition result.household_employee_social_security_contributions equals $3,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Cap_Far_Above_100000:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Cap_Far_Above_100000:
  # Cotización muy alta: 20 % × 100.000,00 = 20.000,00 → tope → $300.00. Fija que
  # el tope es constante y no un porcentaje de la cotización.
  definition result.household_employee_social_security_contributions equals $100,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $300.00
```

## 4. El prorrateo del párrafo segundo — fracción de reparto

«Pudiendo prorratearse entre ellos el importe de la deducción»: la fracción multiplica el importe ya
acotado (o, lo que es lo mismo, la cotización y el tope, §1.3). Se prueban los dos extremos del
intervalo (`0` y `1`) y las fracciones que reparten la deducción entre dos (mitad) y entre cuatro
(cuarto).

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Share_Half_No_Cap:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Share_Half_No_Cap:
  # Mitad, sin que muerda el tope: 20 % × 1.000,00 = 200,00; × 0,5 = 100,00 →
  # $100.00. Un módulo que ignorase la fracción devolvería $200.00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 0.5
  assertion result.household_employee_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Share_Half_Cap_Bites:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Share_Half_Cap_Bites:
  # Mitad con el tope mordiendo: 20 % × 3.000,00 = 600,00 → tope 300,00; × 0,5 =
  # 150,00 → $150.00. Prueba que la mitad recae sobre el importe YA acotado: la
  # lectura alternativa (mitad de la cotización y mitad del tope, 20 % × 1.500,00 =
  # 300,00 acotado a 150,00) da el mismo $150.00, como demuestra §1.3.
  definition result.household_employee_social_security_contributions equals $3,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 0.5
  assertion result.household_employee_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Share_Quarter:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Share_Quarter:
  # Un cuarto con el tope mordiendo: 20 % × 2.000,00 = 400,00 → tope 300,00; × 0,25
  # = 75,00 → $75.00.
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 0.25
  assertion result.household_employee_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Share_Tenth:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Share_Tenth:
  # Un décimo: 20 % × 1.000,00 = 200,00; × 0,1 = 20,00 → $20.00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 0.1
  assertion result.household_employee_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Share_One:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Share_One:
  # Extremo superior: fracción 1 (un solo cónyuge empleador) → la deducción no se
  # reparte. 20 % × 3.000,00 = 600,00 → tope → $300.00, el máximo legal.
  definition result.household_employee_social_security_contributions equals $3,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Share_Zero:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Share_Zero:
  # Extremo inferior: fracción 0 (la deducción se atribuye íntegra al otro
  # cónyuge). 20 % × 1.000,00 = 200,00; × 0 = 0,00 → $0.00. La cotización existe,
  # de modo que el $0.00 solo puede venir de la fracción.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 0.0
  assertion result.household_employee_deduction = $0.00
```

## 5. Los tres supuestos del precepto (`requirements_met`), en sus dos valores

El texto exige «encontrarse en alguno de los tres supuestos» y la afiliación en Cantabria; la spec
congelada los recibe como hecho acreditado. El borde observable es el booleano: con la misma cotización,
`false` da `$0.00` y `true` da el importe de §3 y §4.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Requirements_False_With_Cap:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Requirements_False_With_Cap:
  # Misma cotización que el caso de la frontera del tope (1.500,00) pero sin
  # ninguno de los tres supuestos del art. 2.14: la deducción no nace → $0.00, y
  # no $300.00.
  definition result.household_employee_social_security_contributions equals $1,500.00
  definition result.requirements_met equals false
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Requirements_False_Share_Half:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Requirements_False_Share_Half:
  # Sin supuesto acreditado y con reparto por mitades: $0.00. Descarta que la
  # fracción se aplique a una deducción que el precepto no concede.
  definition result.household_employee_social_security_contributions equals $3,000.00
  definition result.requirements_met equals false
  definition result.prorated_share equals 0.5
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Requirements_True_Under_Cap:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Requirements_True_Under_Cap:
  # El otro valor del booleano con una cotización pequeña: 20 % × 500,00 = 100,00
  # → $100.00. El contraste con el caso anterior aísla el efecto de la entrada.
  definition result.household_employee_social_security_contributions equals $500.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $100.00
```

## 6. Clase de entrada `negative_money` y suelo de `$0`

La ley llama «importe satisfecho» a la cotización, que no puede ser negativa; un importe negativo es
una entrada fuera de dominio que no puede producir una deducción negativa: es una minoración de cuota y
«su importe nunca es negativo», con acotación a `$0` (ADR 003 §4.1, regla de las deducciones de la
Oleada 2). Se prueban el negativo más pequeño posible y un negativo grande, con y sin reparto.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Negative_One_Cent:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Negative_One_Cent:
  # Importe negativo literal por el céntimo más pequeño: 20 % × (−0,01) = −0,002
  # → el suelo de $0 lo deja en $0.00. Nunca −$0.00 ni −$0.01.
  definition result.household_employee_social_security_contributions equals -$0.01
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Negative_Thousand:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Negative_Thousand:
  # Importe negativo grande: 20 % × (−1.000,00) = −200,00 → suelo de $0 →
  # $0.00. Un módulo sin suelo devolvería −$200.00.
  definition result.household_employee_social_security_contributions equals -$1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Negative_Thousand_Share_Half:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Negative_Thousand_Share_Half:
  # Negativo con reparto por mitades: 20 % × (−1.000,00) = −200,00; × 0,5 =
  # −100,00 → suelo de $0 → $0.00. Acotar antes o después de la fracción coincide,
  # que es lo que el caso exige.
  definition result.household_employee_social_security_contributions equals -$1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 0.5
  assertion result.household_employee_deduction = $0.00
```

## 7. El cero: `$0` en `$0` y en `$0,01`

Sin cotización no hay base de la deducción; con un céntimo, el 20 % es una fracción de céntimo que no
alcanza el medio céntimo.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Zero_Contributions:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Zero_Contributions:
  # $0 en $0: 20 % × 0,00 = 0,00 → $0.00.
  definition result.household_employee_social_security_contributions equals $0.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_One_Cent:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_One_Cent:
  # $0,01: 20 % × 0,01 = 0,002 → no llega al medio céntimo → $0.00. El suelo no
  # actúa aquí; es el redondeo.
  definition result.household_employee_social_security_contributions equals $0.01
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Three_Cents:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Three_Cents:
  # $0,03: 20 % × 0,03 = 0,006 → tercer decimal 6, por encima del medio céntimo →
  # $0.01, el primer importe positivo de la tabla.
  definition result.household_employee_social_security_contributions equals $0.03
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Five_Cents:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Five_Cents:
  # $0,05: 20 % × 0,05 = 0,010 → $0.01 exacto.
  definition result.household_employee_social_security_contributions equals $0.05
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  assertion result.household_employee_deduction = $0.01
```

## 8. Un solo redondeo al céntimo (ADR 003 §3.d) y el empate al medio céntimo

La cadena `0,20 × C × s` va en `decimal` y se convierte a `money` una sola vez. El redondeo de `money`
en Catala 1.3.2 es al céntimo y mitad al alza en valor absoluto
(`src/core/fiscal_types.catala_en.md` §4). Con fracción `0,5` se puede construir el caso que separa las
dos implementaciones: un producto intermedio con tercer decimal y un producto final con medio céntimo
exacto.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Single_Rounding_Half_Share:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Single_Rounding_Half_Share:
  # Caso discriminante del redondeo único: 20 % × 1.000,03 = 200,006; × 0,5 =
  # 100,003 → un solo redondeo → $100.00. Si la cadena redondeara dos veces
  # (200,006 → $200.01 y luego 200,01 × 0,5 = 100,005 → $100.01) el resultado
  # sería $100.01 y este caso fallaría: el céntimo extra es el artefacto que
  # ADR 003 §3.d prohíbe.
  definition result.household_employee_social_security_contributions equals $1,000.03
  definition result.requirements_met equals true
  definition result.prorated_share equals 0.5
  assertion result.household_employee_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB08_Tie_Half_Up_With_Share:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_Oracle_Cantabria_CB08_Tie_Half_Up_With_Share:
  # Empate exacto al medio céntimo: 20 % × 1.000,05 = 200,010; × 0,5 = 100,005 →
  # mitad al alza → $100.01 (no $100.00, que sería el redondeo al par ni el
  # truncamiento). Es el único empate alcanzable con una cotización de dos
  # decimales y fracción 0,5: con s = 1 el producto 0,20 × C nunca tiene tercer
  # decimal 5, y con s = 0,5 el producto es C ÷ 10, cuyo tercer decimal es un 5
  # exacto siempre que los céntimos de C acaben en 5.
  definition result.household_employee_social_security_contributions equals $1,000.05
  definition result.requirements_met equals true
  definition result.prorated_share equals 0.5
  assertion result.household_employee_deduction = $100.01
```

## 9. Lo que esta interfaz congelada no permite probar (y no se inventa)

### 9.1 Los umbrales de 75 años y del 65 %

El backlog declara tres umbrales de frontera: «20 %», «75 años» y «65 %». Los dos últimos viven en las
letras b) y c) del art. 2.14, y la spec congelada los condensa en `requirements_met`, un hecho
acreditado por el llamador: el scope **no** recibe fecha de nacimiento ni grado de discapacidad. Por eso
aquí no hay `u − 0,01` / `u` / `u + 0,01` que calcular para 75 años ni para el 65 %: un
`definition result.requirements_met equals true` con 74 o con 64,99 % de discapacidad no se puede
expresar. Se prueban sus dos valores observables (§5) y se anota la limitación en el cierre JSON para
que la auditoría sepa que ese borde se cubre por contrato y no por cálculo.

### 9.2 Los valores de `prorated_share` fuera de `[0, 1]`

La metadata congelada dice «Fracción acotada en `[0, 1]`» y las notas del Planner lo enumeran entre las
«precondiciones del llamador»; ADR 003 §4.4 manda documentar la precondición y no enmascararla. Un
módulo que acote a `[0, 1]` y otro que no lo haga darían resultados distintos (con `s = 2`, `$300.00`
frente a `$600.00`), de modo que el caso es ambiguo y **no se asevera**: se abre como duda en el cierre
JSON. Los extremos del intervalo, `0` y `1`, sí se prueban (§4), porque están dentro de dominio en
cualquier lectura.

### 9.3 La escala autonómica

Este ticket no contiene ninguna escala ni ninguna columna «cuota íntegra»: el art. 2.14 es una
deducción con porcentaje y tope. Los tramos de la escala de Cantabria pertenecen a `Cantabria_scale` y
sus límites se prueban allí.

### 9.4 Las listas

La metadata congelada no declara ninguna entrada ni salida de tipo lista: no hay lista vacía ni de un
solo elemento que probar. Tampoco hay divisores en esta cadena (`zero_divisor_fields` está vacío en el
backlog), por lo que la clase `zero_divisor` no aplica; el «cero» de este ticket es el del importe, que
se cubre en §7. La clase `boundary_dates` tampoco aplica: el art. 2.14 no se ancla a ninguna fecha (la
cotización que llega es ya la **anual** del período impositivo).

### 9.5 Una limitación del formato, no del modelo

Un scope de test de Catala solo expone los **outputs** del scope que prueba: los `internal` de la
metadata congelada (`deduction_before_cap` y `deduction_amount`) no se pueden aseverar desde aquí.
Todas las aserciones de este fichero son sobre `household_employee_deduction`, y cada caso elige las
entradas de modo que el valor de la salida identifique unívocamente qué paso del cálculo se ha
aplicado: `299,98` frente a `300,00` distingue el 20 % del tope, y `150,00` frente a `300,00` distingue
el reparto por mitades.

## 10. Cobertura de umbrales y clases de entrada

| Umbral del backlog | Dónde se prueba |
| --- | --- |
| 20 % (porcentaje del art. 2.14) | §2 completa: 1.000,00 → 200,00; 1.000,02 → 200,00; 1.000,03 → 200,01; §8 con fracción 0,5 |
| 300 euros (límite del art. 2.14) | §3: `u − 0,01` = 1.499,99 → 300,00 por redondeo; `u` = 1.500,00 → 300,00; `u + 0,01` = 1.500,01 → 300,00; más 1.499,90 → 299,98, 1.499,97 → 299,99, 3.000,00 y 100.000,00 → 300,00 |
| `prorated_share` en `[0, 1]` | §4: 0 → 0,00; 0,1 → 20,00; 0,25 → 75,00; 0,5 → 100,00 y 150,00; 1 → 300,00 |
| 75 años (art. 2.14.b) | §5, por los dos valores de `requirements_met`; no calculable desde la interfaz congelada (§9.1) |
| 65 % de discapacidad (art. 2.14.c) | §5, por los dos valores de `requirements_met`; no calculable desde la interfaz congelada (§9.1) |

| Clase de entrada | Evidencia |
| --- | --- |
| `negative_money` | §6: −$0,01, −$1.000,00 y −$1.000,00 con fracción 0,5, todos con suelo `$0.00` |
| `zero_divisor` | No aplica: `zero_divisor_fields` vacío en el backlog y ninguna división en la cadena (§9.4) |
| `empty_and_singleton_list` | No aplica: la metadata congelada no declara listas (§9.4) |
| `boundary_dates` | No aplica: el art. 2.14 no se ancla a ninguna fecha ni devenga por días (§9.4) |

Cifras de frontera del importe, además de las del tope: `$0,00` → 0,00, `$0,01` → 0,00, `$0,03` →
0,01 y `$0,05` → 0,01 en §7.
