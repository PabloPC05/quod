> Using Murcia_working_women_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-MU-15 Deducción autonómica para mujeres trabajadoras (Murcia, art. 1.Catorce)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del
módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre
JSON del ticket.

Norma fijada: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (BOE-A-2011-10542, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), artículo **1.Catorce**, líneas **461-480**. La
interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/murcia.json`, con huella
`7190b2bb869763d9849260f288e0c55cb5e4c782a2eabf949e5e5e80b4c19a70`.

## 0. Texto del artículo (cita literal)

```text
Catorce. Deducción autonómica para mujeres trabajadoras.

1\. Las mujeres que realicen una actividad por cuenta propia o ajena por la cual estén dadas de alta en el régimen correspondiente de la Seguridad Social o mutualidad, podrán deducir las siguientes cantidades por cada hijo menor de 18 años o persona dependiente a su cargo:

– 300 euros si se trata del primer hijo.

– 350 euros si se trata del segundo hijo.

– 400 euros si se trata del tercer hijo o sucesivos.

– 400 euros por persona dependiente a su cargo.

2\. Será requisito para la aplicación de la deducción que la cantidad resultante de la suma de la base imponible general y del ahorro no supere la cantidad de 20.000 euros en declaraciones individuales y 40.000 euros en declaraciones conjuntas.

3\. Se considera persona dependiente, a efectos de esta deducción, al ascendiente mayor de 75 años y al ascendiente o descendiente con un grado de discapacidad igual o superior al 65 por 100, cualquiera que sea su edad. Para la aplicación de la deducción será requisito que dicha persona conviva con el contribuyente durante más de ciento ochenta y tres días al año.

4\. El importe de la deducción por hijo a cargo se calculará de forma proporcional al número de días trabajados.

5\. Una misma persona no podrá dar derecho a la aplicación de más de una deducción de las previstas en el apartado 1.
```

## 1. Cómo se derivan los valores esperados

La interfaz congelada entrega, por cada hijo que genera derecho (`entitled_children`, ya filtrado
por el llamador al hijo menor de 18 años del art. 1.Catorce.1), el `birth_order` —el número de
orden del art. 1.Catorce.1 y del Manual 2025— y sus `days_worked` del art. 1.Catorce.4. El
denominador del prorrateo es `days_in_tax_period`, que aporta el llamador (365 en 2026).

Reglas de cálculo que fijan los valores de este fichero:

- **Cuantía por orden de hijo** (art. 1.Catorce.1): `birth_order = 1` → 300,00; `2` → 350,00;
  `≥ 3` → 400,00 («tercer hijo o sucesivos»). Una persona dependiente a cargo → 400,00 cada una.
- **Un solo redondeo por sumando** (ADR 003 §3.d.1 y ADR 006 §7): cada cuantía se multiplica por
  `days_worked ÷ days_in_tax_period` en `decimal` y se convierte a `money` **una vez**, al céntimo
  más próximo. El total es la suma de los sumandos ya redondeados, de modo que no hay un segundo
  redondeo sobre el agregado.
- **El prorrateo alcanza a todas las cuantías del apartado 1**, incluida la de 400,00 por persona
  dependiente a cargo (ADR 006 §7, que desempata con el Manual de Renta 2025). La persona
  dependiente toma el factor de los días trabajados que el llamador acredita para los hijos del
  caso; por eso los casos con persona dependiente usan un único `days_worked` para todos los hijos.
- **Límite de bases del art. 1.Catorce.2**: la suma de las bases imponibles *no puede superar*
  20.000,00 en individual ni 40.000,00 en conjunta. «No supere» incluye la igualdad: en el umbral
  exacto la deducción se aplica. Superado el umbral, la deducción es 0,00: el precepto es un
  requisito de acceso, no un prorrateo del importe.
- **Suelo `$0`** (ADR 003 §4.1): ninguna cuantía ni el total pueden ser negativos.

Los umbrales en años y porcentajes del art. 1.Catorce.3 (18 años, 75 años, 65 %, 183 días) **no
son entradas numéricas** del `scope`: la interfaz congelada los sustituye por la lista de hijos que
ya generan derecho y por `requirements_met`, que el llamador acredita. Se prueban, por tanto, a
través de esas dos entradas (casos 43 y siguientes) y la imposibilidad de probarlos como números
queda recogida como duda abierta en el cierre JSON del ticket.

## 2. Cuantías del apartado 1 según el orden del hijo

Ninguno de estos casos prorratea: `days_worked = days_in_tax_period = 365`, así que el factor es 1
y la cuantía es la íntegra del art. 1.Catorce.1 («300 euros si se trata del primer hijo», etc.).

```catala
#[test]
declaration scope Test_W2MU15_Oracle_No_Children_No_Dependents:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_No_Children_No_Dependents:
  # Clase de entrada `empty_and_singleton_list` (lista vacía) y frontera inferior $0: sin hijos
  # y sin personas dependientes no hay cuantía que aplicar, 0,00.
  definition result.entitled_children equals []
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0.00

#[test]
declaration scope Test_W2MU15_Oracle_First_Child_Full_Year:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_First_Child_Full_Year:
  # Clase `empty_and_singleton_list` (lista de un solo elemento). Un primer hijo con los 365 días
  # del período: 300,00 × 365 ÷ 365 = 300,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_Second_Child_Full_Year:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Second_Child_Full_Year:
  # «350 euros si se trata del segundo hijo»: 350,00 × 365 ÷ 365 = 350,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $350.00

#[test]
declaration scope Test_W2MU15_Oracle_Third_Child_Full_Year:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Third_Child_Full_Year:
  # «400 euros si se trata del tercer hijo o sucesivos», en su límite inferior (tercer hijo):
  # 400,00 × 365 ÷ 365 = 400,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 3 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $400.00

#[test]
declaration scope Test_W2MU15_Oracle_Fifth_Child_Still_400:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Fifth_Child_Still_400:
  # «o sucesivos»: el quinto hijo sigue en la cuantía de 400,00, no escala.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 10 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $400.00

#[test]
declaration scope Test_W2MU15_Oracle_Three_Children_Orders_One_Two_Three:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Three_Children_Orders_One_Two_Three:
  # Tres hijos: 300,00 + 350,00 + 400,00 = 1.050,00 (coincide con el caso de control del ADR 006 §7
  # en su frontera superior de días).
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 3 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $1,050.00

#[test]
declaration scope Test_W2MU15_Oracle_Three_Children_Plus_Dependent:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Three_Children_Plus_Dependent:
  # Tres hijos y una persona dependiente a cargo: 300,00 + 350,00 + 400,00 + 400,00 = 1.450,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 3 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $1,450.00

#[test]
declaration scope Test_W2MU15_Oracle_Two_Dependents:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Two_Dependents:
  # «400 euros por persona dependiente a su cargo», sin tope de número: 1.050,00 + 2 × 400,00 =
  # 1.850,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 3 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 2
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $1,850.00
```

## 3. Prorrateo del apartado 4 (ADR 006 §7)

El factor es `days_worked ÷ days_in_tax_period` en `decimal` y se redondea una sola vez por
sumando. El caso de control del ADR 006 §7 es el caso 9: primer hijo y segundo hijo con 182 días
y una persona dependiente a cargo, sobre 365 días del período.

Cálculo a mano del caso de control: 182 ÷ 365 = 0,498630136986…;

- 300,00 × 0,4986301369… = 149,589041… → **149,59**
- 350,00 × 0,4986301369… = 174,520547… → **174,52**
- 400,00 × 0,4986301369… = 199,452054… → **199,45**
- total 149,59 + 174,52 + 199,45 = **523,56** (sin prorratear la persona dependiente serían
  324,11 + 400,00 = 724,11, y sin prorratear nada 1.050,00).

Con `days_worked = 0` la deducción es 0,00 y con `days_worked = days_in_tax_period` es la cuantía
íntegra: las dos fronteras del factor.

```catala
#[test]
declaration scope Test_W2MU15_Oracle_ADR006_Control_182_Days:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_ADR006_Control_182_Days:
  # Caso de control del ADR 006 §7: 149,59 + 174,52 + 199,45 = 523,56.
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

#[test]
declaration scope Test_W2MU15_Oracle_Zero_Days_Worked:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Zero_Days_Worked:
  # Frontera inferior del factor y clase de entrada `zero_divisor`: días trabajados a 0 y, por
  # tanto, factor 0 ÷ 365 = 0. La deducción por ese hijo es 0,00 y el total también.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 0 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0.00

#[test]
declaration scope Test_W2MU15_Oracle_Zero_Period_Days:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Zero_Period_Days:
  # Clase de entrada `zero_divisor` sobre el denominador del prorrateo: el número de días del
  # período a 0 no puede producir una división por cero (ADR 003 §3.e) ni una deducción positiva
  # —no hay período que prorratear y los días trabajados son 0—, así que el resultado es 0,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 0 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 0 }]
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0.00

#[test]
declaration scope Test_W2MU15_Oracle_One_Day_First_Child:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_One_Day_First_Child:
  # Un solo día trabajado: 300,00 × 1 ÷ 365 = 0,821917… → 0,82. La cuantía más pequeña del
  # primer hijo, en el extremo de un solo día del año.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 1 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0.82

#[test]
declaration scope Test_W2MU15_Oracle_One_Day_Second_Child:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_One_Day_Second_Child:
  # 350,00 × 1 ÷ 365 = 0,958904… → 0,96.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 1 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0.96

#[test]
declaration scope Test_W2MU15_Oracle_One_Day_Third_Child:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_One_Day_Third_Child:
  # 400,00 × 1 ÷ 365 = 1,095890… → 1,10.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 3 -- days_worked: 1 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $1.10

#[test]
declaration scope Test_W2MU15_Oracle_Three_Hundred_Sixty_Four_Of_365:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Three_Hundred_Sixty_Four_Of_365:
  # 364 días de 365, un día menos que el período completo, que es la única forma de acercarse a
  # los 300,00 desde abajo con días enteros: 300,00 × 364 ÷ 365 = 299,178082… → 299,18.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 364 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $299.18

#[test]
declaration scope Test_W2MU15_Oracle_Second_Child_364_of_365:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Second_Child_364_of_365:
  # 350,00 × 364 ÷ 365 = 349,041095… → 349,04.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 364 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $349.04

#[test]
declaration scope Test_W2MU15_Oracle_Third_Child_364_of_365:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Third_Child_364_of_365:
  # 400,00 × 364 ÷ 365 = 398,904109… → 398,90.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 3 -- days_worked: 364 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $398.90

#[test]
declaration scope Test_W2MU15_Oracle_Second_Child_One_Hundred_Days:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Second_Child_One_Hundred_Days:
  # 350,00 × 100 ÷ 365 = 95,890410… → 95,89.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 100 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $95.89

#[test]
declaration scope Test_W2MU15_Oracle_Third_Child_Two_Hundred_Days:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Third_Child_Two_Hundred_Days:
  # 400,00 × 200 ÷ 365 = 219,178082… → 219,18.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 3 -- days_worked: 200 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $219.18

#[test]
declaration scope Test_W2MU15_Oracle_Third_Child_Plus_Dependent_199_Days:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Third_Child_Plus_Dependent_199_Days:
  # Prórroga del art. 1.Catorce.4 a la persona dependiente a cargo (ADR 006 §7): tercer hijo
  # 400,00 × 199 ÷ 365 = 218,082191… → 218,08; persona dependiente 400,00 × 199 ÷ 365 = 218,08;
  # total 436,16 (con dos redondeos independientes sobre el mismo factor, no uno sobre la suma).
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 3 -- days_worked: 199 }]
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $436.16

#[test]
declaration scope Test_W2MU15_Oracle_Mixed_Days_Without_Dependent:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Mixed_Days_Without_Dependent:
  # Cada hijo lleva sus propios días trabajados: el primero con el año completo (300,00) y el
  # segundo sin haber trabajado (350,00 × 0 ÷ 365 = 0,00). Total 300,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 0 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00
```

### 3.1 Año bisiesto: el denominador lo aporta el llamador

El art. 1.Catorce.4 prorratea por días trabajados y el ADR 006 §7 fija el denominador en el número
de días del período impositivo, que aporta el llamador: 366 en un año bisiesto. Las fechas que
cierran ese período y el 29 de febrero que lo hace bisiesto son el fin de un año y el
|2024-02-29| de un año bisiesto, y este módulo no recibe fechas: recibe el entero de días.

```catala
#[test]
declaration scope Test_W2MU15_Oracle_Leap_Year_Full_366:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Leap_Year_Full_366:
  # Período bisiesto completo: 366 días aportados por el llamador y 366 días trabajados dan el
  # factor 1, así que la cuantía es la íntegra: 300,00 × 366 ÷ 366 = 300,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 366 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 366
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_Leap_Year_Half_183_of_366:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Leap_Year_Half_183_of_366:
  # Medio período bisiesto: 300,00 × 183 ÷ 366 = 150,00 exactos (el 29 de febrero incluido en los
  # 183 días trabajados).
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 183 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 366
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $150.00

#[test]
declaration scope Test_W2MU15_Oracle_Leap_Year_Half_Second_Child_And_Dependent:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Leap_Year_Half_Second_Child_And_Dependent:
  # Sobre 366 días: segundo hijo 350,00 × 183 ÷ 366 = 175,00 y persona dependiente
  # 400,00 × 183 ÷ 366 = 200,00; total 375,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 183 }]
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 366
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $375.00
```

## 4. Límite de bases imponibles del apartado 2

La suma de la base general y la del ahorro «no supere» 20.000,00 en individual y 40.000,00 en
conjunta. Fronteras: 19.999,99 (debajo), 20.000,00 (en el umbral, se aplica) y 20.000,01
(encima); y 39.999,99, 40.000,00 y 40.000,01 para la conjunta. En todos los casos hay un primer
hijo con los 365 días del período, de modo que la deducción es 300,00 cuando el límite se cumple
y 0,00 cuando se supera.

Cálculos: 20.000,00 es el umbral y no lo supera; 20.000,01 = 20.000,00 + 0,01 sí lo supera. Las
dos formas de componer el umbral, con la base general sola y repartiéndolo entre general y ahorro,
dan el mismo resultado porque el art. 1.Catorce.2 suma las dos bases.

```catala
#[test]
declaration scope Test_W2MU15_Oracle_Individual_Limit_Below:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Individual_Limit_Below:
  # 19.999,99 < 20.000,00: la frontera inferior del umbral en individual. Deducción íntegra 300,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_Individual_Limit_At_Threshold:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Individual_Limit_At_Threshold:
  # 20.000,00 es el umbral exacto en individual: «no supere» incluye la igualdad, luego 300,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_Individual_Limit_Above:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Individual_Limit_Above:
  # 20.000,01 supera el umbral en un céntimo y deja la deducción en 0,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0.00

#[test]
declaration scope Test_W2MU15_Oracle_Individual_Limit_Split_Below:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Individual_Limit_Split_Below:
  # Suma de las dos bases 12.000,00 + 7.999,99 = 19.999,99: debajo del umbral, 300,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $7,999.99
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_Individual_Limit_Split_At_Threshold:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Individual_Limit_Split_At_Threshold:
  # 12.000,00 + 8.000,00 = 20.000,00 exactos, sobre el umbral pero sin superarlo: 300,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $8,000.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_Individual_Limit_Split_Above:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Individual_Limit_Split_Above:
  # 12.000,00 + 8.000,01 = 20.000,01: un céntimo por encima y la deducción es 0,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $8,000.01
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0.00

#[test]
declaration scope Test_W2MU15_Oracle_Joint_Limit_Below:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Joint_Limit_Below:
  # 39.999,99 < 40.000,00 en declaración conjunta: 300,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_Joint_Limit_At_Threshold:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Joint_Limit_At_Threshold:
  # 40.000,00 exactos en conjunta: el umbral no se supera y la deducción es 300,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_Joint_Limit_Above:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Joint_Limit_Above:
  # 40.000,01 en conjunta: un céntimo por encima, deducción 0,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0.00

#[test]
declaration scope Test_W2MU15_Oracle_Joint_Limit_Split_At_Threshold:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Joint_Limit_Split_At_Threshold:
  # 20.000,00 + 20.000,00 = 40.000,00 en conjunta: 300,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_Joint_Limit_Split_Above:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Joint_Limit_Split_Above:
  # 20.000,00 + 20.000,01 = 40.000,01 en conjunta: deducción 0,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $20,000.01
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0.00

#[test]
declaration scope Test_W2MU15_Oracle_Individual_With_Joint_Only_Amount:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Individual_With_Joint_Only_Amount:
  # 40.000,00 en tributación individual: el límite es 20.000,00, no 40.000,00, y la deducción
  # es 0,00. El modo de declaración elige el umbral, no lo amplía.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $0.00

#[test]
declaration scope Test_W2MU15_Oracle_Joint_With_Individual_Amount:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Joint_With_Individual_Amount:
  # 20.000,00 en conjunta está holgadamente por debajo de 40.000,00: 300,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_Zero_Bases:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Zero_Bases:
  # Frontera $0 de las bases: 0,00 + 0,00 = 0,00, no supera el umbral y la deducción es la
  # íntegra, 300,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_One_Cent_Bases:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_One_Cent_Bases:
  # Frontera $0,01: 0,01 + 0,00 = 0,01 sigue por debajo del umbral y la deducción es 300,00.
  # El umbral en dinero se prueba en $0 y en $0,01, que son los dos puntos bajos de la regla.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_Negative_General_Base:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Negative_General_Base:
  # Clase de entrada `negative_money`: base general negativa. La suma -5.000,00 + 0,00 no supera
  # el umbral del art. 1.Catorce.2, así que la deducción es la íntegra, 300,00, y no se aplica
  # ningún suelo que la recorte a cero.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_Negative_Savings_Base:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Negative_Savings_Base:
  # Clase de entrada `negative_money` en la base del ahorro: 12.000,00 + (-1.000,00) = 11.000,00,
  # muy por debajo de 20.000,00, y la deducción es 300,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 0
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $300.00

#[test]
declaration scope Test_W2MU15_Oracle_Limit_Does_Not_Prorate_Whole_Amount:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Limit_Does_Not_Prorate_Whole_Amount:
  # El umbral del art. 1.Catorce.2 es un requisito de acceso, no un prorrateo: con tres hijos y
  # una persona dependiente y la suma de bases exactamente en 20.000,00 la deducción es la
  # íntegra, 1.050,00 + 400,00 = 1.450,00; con 20.000,01 sería 0,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 3 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $1,450.00
```

## 5. Requisitos del apartado 3 y prohibición de doble deducción del apartado 5

El art. 1.Catorce.3 acota a la persona dependiente (ascendiente mayor de 75 años, o ascendiente o
descendiente con discapacidad de al menos el 65 por 100, que conviva **más de** 183 días al año) y
el art. 1.Catorce.5 impide que una misma persona genere más de una cuantía del apartado 1. Los dos
son hechos que el llamador acredita en `requirements_met`: la interfaz congelada no recibe la edad
de la persona dependiente, ni su grado de discapacidad, ni sus días de convivencia.

```catala
#[test]
declaration scope Test_W2MU15_Oracle_Dependent_Requirements_Not_Met:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Dependent_Requirements_Not_Met:
  # Persona dependiente de la que el llamador no acredita los requisitos del art. 1.Catorce.3
  # (por ejemplo, convivencia de 183 días exactos, que no es «más de ciento ochenta y tres», o
  # una persona que ya genera la cuantía de hijo del apartado 1, art. 1.Catorce.5): su cuantía
  # de 400,00 no se aplica y, sin hijos, la deducción es 0,00.
  definition result.entitled_children equals []
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals false
  assertion result.working_women_deduction = $0.00

#[test]
declaration scope Test_W2MU15_Oracle_Dependent_Requirements_Met:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Dependent_Requirements_Met:
  # Acreditados los requisitos (ascendiente de 76 años que convive 184 días, o descendiente con
  # el 65 por 100 de discapacidad): un primer hijo 300,00 + persona dependiente 400,00 = 700,00.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 1
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $700.00

#[test]
declaration scope Test_W2MU15_Oracle_Many_Children_And_Many_Dependents:
  output result scope Murcia_working_women_deduction.MurciaWorkingWomenDeduction

scope Test_W2MU15_Oracle_Many_Children_And_Many_Dependents:
  # Cinco hijos en conjunta: 300,00 + 350,00 + 400,00 + 400,00 + 400,00 = 1.850,00 y tres personas
  # dependientes 3 × 400,00 = 1.200,00; total 3.050,00. Suma de bases 20.000,00 + 19.999,99 =
  # 39.999,99, por debajo del umbral de 40.000,00 de la declaración conjunta.
  definition result.entitled_children equals [
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 1 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 2 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 3 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 4 -- days_worked: 365 };
              Murcia_working_women_deduction.MurciaWorkingWomanChild { -- birth_order: 5 -- days_worked: 365 }]
  definition result.dependent_persons_count equals 3
  definition result.days_in_tax_period equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $19,999.99
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.working_women_deduction = $3,050.00
```

## 6. Resumen de fronteras y clases de entrada cubiertas

| Frontera del backlog | Puntos probados | Casos |
| --- | --- | --- |
| `$20,000.00` (art. 1.Catorce.2, individual) | `$19,999.99`, `$20,000.00`, `$20,000.01` | casos 25, 26, 27 y 28-30 (reparto entre las dos bases) |
| `$40,000.00` (art. 1.Catorce.2, conjunta) | `$39,999.99`, `$40,000.00`, `$40,000.01` | casos 31, 32, 33 y 34-35 (reparto) |
| `$0` de las cuantías | `$0.00` y la cuantía mínima alcanzable con un día trabajado (`$0.82` del primer hijo) | casos 10, 11, 12 |
| `18 años` (art. 1.Catorce.1) | la lista `entitled_children` llega ya filtrada por el llamador | casos 1-8 (el umbral no es una entrada del `scope`) |
| `75 años`, `65 %`, `183 días` (art. 1.Catorce.3) | `requirements_met` a `true` y a `false` | casos 43 y 44 (y el resto con `true`) |

| Clase de entrada | Evidencia |
| --- | --- |
| `negative_money` | `-$5,000.00` (caso 40) y `-$1,000.00` (caso 41) |
| `zero_divisor` | `-- days_worked: 0` (caso 10) y `definition result.days_in_tax_period equals 0` (caso 11) |
| `empty_and_singleton_list` | `equals []` (casos 1 y 43) y listas de un solo elemento (casos 2-5) |
| `boundary_dates` (no declarada en el backlog de este ticket) | el período se aporta como entero de días: 366 en un año bisiesto, con el día 29 de febrero dentro de los días trabajados (casos 22-24) |

Los tres importes del art. 1.Catorce.1 se alcanzan exactamente en su techo con
`days_worked = days_in_tax_period` (300,00, 350,00 y 400,00) y no admiten un `u + 0,01`: por encima
solo se llega con más días trabajados que días tiene el período, que no es una entrada legal. La
frontera por debajo sí se prueba con el día entero anterior al período completo (299,18, 349,04 y
398,90) y con el prorrateo fino de 1, 100 y 200 días.
