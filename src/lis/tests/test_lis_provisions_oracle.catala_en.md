> Using Lis_provisions

# Tests (Oracle) — W4-IS-02 Provisiones y otros gastos: la calificación del gasto del art. 14 y el techo de la provisión por garantías

Oracle ciego de `W4-IS-02`: cada valor esperado de este fichero está deducido a mano del texto
legal fijado, sin ejecutar el módulo y sin haber leído el código del Coder ni sus tests
(`AGENTS.md` §2 y §5.2). Fuente única: `sources/lis_27_2014/2026/BOE-A-2014-12328.md`
(BOE-A-2014-12328, commit `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`), artículo 14, líneas
618-666.

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`1c8721b15caf6584a459d7da42cacfcac700a3dddff2daa69dfddef084b4ec71`, en la lectura que
`docs/ADR/023-dudas-oracle-sociedades.md` fija para el signo del reparto (§2), la clase del
art. 14.6 (§3), el alcance del booleano del art. 14.2 (§4), la excepción de la letra c) del
apartado 3 (§5) y el cociente sin denominador del art. 14.9 (§6). Los dos *scopes* del ticket son
`LisProvisionDeduction` (art. 14.1 a 14.6) y `LisWarrantyProvisionLimit` (art. 14.9); todos los
escenarios de este fichero se declaran con el prefijo `Test_W4IS02_`.

## 0. Texto fijado que se aplica

```text
###### Artículo 14. Provisiones y otros gastos.

1\. No serán deducibles los gastos por provisiones y fondos internos para la cobertura de contingencias idénticas o análogas a las que son objeto del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por el Real Decreto Legislativo 1/2002, de 29 de noviembre.

Estos gastos serán fiscalmente deducibles en el período impositivo en que se abonen las prestaciones.

2\. No serán deducibles los gastos relativos a retribuciones a largo plazo al personal mediante sistemas de aportación definida o prestación definida. No obstante, serán deducibles las contribuciones de los promotores de planes de pensiones regulados en el Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, así como las realizadas a planes de previsión social empresarial. Dichas contribuciones se imputarán a cada partícipe o asegurado, en la parte correspondiente, salvo las realizadas a planes de pensiones de manera extraordinaria por aplicación del artículo 5.3.c) del citado Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones.
```

```text
Serán igualmente deducibles las contribuciones para la cobertura de contingencias análogas a las de los planes de pensiones, siempre que se cumplan los siguientes requisitos:

1.º Que sean imputadas fiscalmente a las personas a quienes se vinculen las prestaciones.

2.º Que se transmita de forma irrevocable el derecho a la percepción de las prestaciones futuras.

3.º Que se transmita la titularidad y la gestión de los recursos en que consistan dichas contribuciones.

Asimismo, serán deducibles las contribuciones efectuadas por las empresas promotoras previstas en la Directiva 2003/41/CE del Parlamento Europeo y del Consejo, de 3 de junio de 2003, relativa a las actividades y la supervisión de fondos de pensiones de empleo, siempre que se cumplan los requisitos anteriores, y las contingencias cubiertas sean las previstas en el artículo 8.6 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones.

3\. No serán deducibles los siguientes gastos asociados a provisiones:

a) Los derivados de obligaciones implícitas o tácitas.

b) Los concernientes a los costes de cumplimiento de contratos que excedan a los beneficios económicos que se esperan recibir de los mismos.

c) Los derivados de reestructuraciones, excepto si se refieren a obligaciones legales o contractuales y no meramente tácitas.

d) Los relativos al riesgo de devoluciones de ventas.
```

```text
e) Los de personal que se correspondan con pagos basados en instrumentos de patrimonio, utilizados como fórmula de retribución a los empleados, y se satisfagan en efectivo.

4\. Los gastos correspondientes a actuaciones medioambientales serán deducibles cuando se correspondan a un plan formulado por el contribuyente y aceptado por la Administración tributaria. Reglamentariamente se establecerá el procedimiento para la resolución de los planes que se formulen.

5\. Los gastos que, de conformidad con los tres apartados anteriores, no hubieran resultado fiscalmente deducibles, se integrarán en la base imponible del período impositivo en el que se aplique la provisión o se destine el gasto a su finalidad.

6\. Los gastos de personal que se correspondan con pagos basados en instrumentos de patrimonio, utilizados como fórmula de retribución a los empleados, y se satisfagan mediante la entrega de los mismos, serán fiscalmente deducibles cuando se produzca esta entrega.

7\. Los gastos relativos a las provisiones técnicas realizadas por las entidades aseguradoras, serán deducibles hasta el importe de las cuantías mínimas establecidas por las normas aplicables. Con ese mismo límite, el importe de la dotación en el ejercicio a la reserva de estabilización será deducible en la determinación de la base imponible, aun cuando no se haya integrado en la cuenta de pérdidas y ganancias. Cualquier aplicación de dicha reserva se integrará en la base imponible del período impositivo en el que se produzca.

Las correcciones por deterioro de primas o cuotas pendientes de cobro serán incompatibles, para los mismos saldos, con la dotación para la cobertura de posibles insolvencias de deudores.
```

```text
8\. Serán deducibles los gastos relativos al fondo de provisiones técnicas efectuados por las sociedades de garantía recíproca, con cargo a su cuenta de pérdidas y ganancias, hasta que el mencionado fondo alcance la cuantía mínima obligatoria a que se refiere el artículo 9 de la Ley 1/1994, de 11 de marzo, sobre Régimen Jurídico de las Sociedades de Garantía Recíproca. Las dotaciones que excedan las cuantías obligatorias serán deducibles en un 75 por ciento.

No se integrarán en la base imponible las subvenciones otorgadas por las Administraciones públicas a las sociedades de garantía recíproca ni las rentas que se deriven de dichas subvenciones, siempre que unas y otras se destinen al fondo de provisiones técnicas. Lo previsto en este apartado también se aplicará a las sociedades de reafianzamiento en cuanto a las actividades que de acuerdo con lo previsto en el artículo 11 de la Ley sobre Régimen Jurídico de las Sociedades de Garantía Recíproca, han de integrar necesariamente su objeto social.
```

El apartado 9, que gobierna el segundo *scope*, no tiene rango fijado en el ticket; se toma de
`sources/lis_27_2014/2026/BOE-A-2014-12328.md:662`, que se cita aquí como lectura y no se copia
porque su letra ya está transcrita en §2.0.

## 1. `LisProvisionDeduction`: la calificación del gasto del período

El `scope` publica un reparto de la dotación del período: `deductible_provision_expense` es la
dotación **entera, con su signo**, cuando el gasto es deducible y `$0.00` cuando no lo es, y
`non_deductible_provision_expense` es `dotación − deducible` (ADR 023 §2.1). Las dos salidas suman
siempre la dotación y **ninguna se acota en `$0` por separado**: el art. 14 no contiene ninguna
cláusula de no negatividad, y una dotación negativa es una reversión que el art. 11.5 manda no
integrar en la base (`:422`).

### 1.1 Las nueve clases y la regla que las califica

| Constructor de `LisProvisionClass` | Precepto | Regla deducida del texto | Entrada que la decide |
| :--- | :--- | :--- | :--- |
| `PensionPlanContingencyProvision` | 14.1, `:620` | «No serán deducibles los gastos por provisiones y fondos internos para la cobertura de contingencias idénticas o análogas a las que son objeto del Texto Refundido…». No deducible **sin excepción en el período de la dotación**: la única excepción del apartado es temporal («en el período impositivo en que se abonen las prestaciones», `:622`) y el `scope` califica el gasto del período | ninguna |
| `LongTermEmployeeBenefit` | 14.2, `:624` y `:626` | Regla: «No serán deducibles los gastos relativos a retribuciones a largo plazo al personal mediante sistemas de aportación definida o prestación definida». Excepción: «No obstante, serán deducibles las contribuciones de los promotores… así como las realizadas a planes de previsión social empresarial» y «Serán igualmente deducibles las contribuciones para la cobertura de contingencias análogas», con los números 1.º a 3.º | `contributions_meet_article_14_2_requirements` |
| `ImplicitOrTacitObligationProvision` | 14.3.a), `:638` | «Los derivados de obligaciones implícitas o tácitas»: no deducible, sin excepción | ninguna |
| `OnerousContractProvision` | 14.3.b), `:640` | «Los concernientes a los costes de cumplimiento de contratos que excedan a los beneficios económicos que se esperan recibir»: no deducible, sin excepción | ninguna |
| `RestructuringProvision` | 14.3.c), `:642` | «Los derivados de reestructuraciones, **excepto si se refieren a obligaciones legales o contractuales y no meramente tácitas**»: la excepción saca el gasto del apartado 3 y lo deja en la regla general (ADR 023 §5) | `restructuring_refers_to_legal_or_contractual_obligations` |
| `SalesReturnRiskProvision` | 14.3.d), `:644` | «Los relativos al riesgo de devoluciones de ventas»: no deducible, sin excepción | ninguna |
| `CashSettledShareBasedPaymentExpense` | 14.3.e), `:646` | «Los de personal que se correspondan con pagos basados en instrumentos de patrimonio… **y se satisfagan en efectivo**»: no deducible en toda circunstancia, porque el apartado 3.e) no tiene excepción (ADR 023 §3) | ninguna |
| `EquitySettledShareBasedPaymentExpense` | 14.6, `:652` | «… y se satisfagan mediante la entrega de los mismos, serán fiscalmente deducibles **cuando se produzca esta entrega**»: deducible en el período de la entrega, no antes | `equity_instruments_delivered_to_employees` |
| `EnvironmentalActionExpense` | 14.4, `:648` | «serán deducibles **cuando** se correspondan a un plan formulado por el contribuyente y aceptado por la Administración tributaria» | `environmental_plan_approved_by_tax_administration` |

El booleano del art. 14.2 se lee como lo fija ADR 023 §4: vale `true` si concurre **cualquiera** de
los títulos del apartado (contribución de promotor de plan de pensiones, aportación a plan de
previsión social empresarial, o contingencia análoga con los números 1.º a 3.º) y `false` si no
concurre ninguno. Pertenece a la clase del apartado 2, `LongTermEmployeeBenefit`, que es la única
que el glosario del ticket (`docs/glossary_proposals/W4-IS.md`, § `W4-IS-02`) asigna al art. 14.2;
la clase del apartado 1 es `PensionPlanContingencyProvision` y la regla de no deducibilidad de
`:620` no admite excepción en el período de la dotación.

### 1.2 Fronteras del umbral `$0` y del importe `$0.01`

El ticket declara el umbral `$0` (§ `threshold_articles`: «art. 14.5 y 14.9 (importe aplicado a su
finalidad y saldo de la provisión)»). En el reparto de este `scope` el umbral se prueba en `$0.00`
y en `$0.01`, y el importe negativo en `-$0.01` y en `-$1,234.56`, que es la clase `negative_money`
del ticket:

| Caso | Dotación | Clase | Deducible | No deducible | Cálculo a mano |
| :--- | ---: | :--- | ---: | ---: | :--- |
| `Ded_Zero_Environmental_Approved` | `$0.00` | medioambiental con plan aceptado | `$0.00` | `$0.00` | `0,00 − 0,00` |
| `Ded_Zero_Sales_Return_Risk` | `$0.00` | riesgo de devoluciones | `$0.00` | `$0.00` | `0,00 − 0,00` |
| `Ded_One_Cent_Environmental_Approved` | `$0.01` | medioambiental con plan aceptado | `$0.01` | `$0.00` | la dotación entera es deducible |
| `Ded_One_Cent_Sales_Return_Risk` | `$0.01` | riesgo de devoluciones | `$0.00` | `$0.01` | `0,00 / 0,01` |
| `Ded_Negative_123456_Environmental_Approved` | `-$1,234.56` | medioambiental con plan aceptado | `-$1,234.56` | `$0.00` | la dotación entera conserva su signo |
| `Ded_Negative_123456_Sales_Return_Risk` | `-$1,234.56` | riesgo de devoluciones | `$0.00` | `-$1,234.56` | `0,00 / −1.234,56` |
| `Ded_Negative_One_Cent_Environmental_Approved` | `-$0.01` | medioambiental con plan aceptado | `-$0.01` | `$0.00` | ADR 023 §2.1, literal |
| `Ded_Negative_One_Cent_Sales_Return_Risk` | `-$0.01` | riesgo de devoluciones | `$0.00` | `-$0.01` | ADR 023 §2.1, literal |

### 1.3 Las nueve clases, una por escenario, con la dotación de `$12,000.00`

| Caso | Clase | Booleanos | Deducible | No deducible | Cálculo a mano |
| :--- | :--- | :--- | ---: | ---: | :--- |
| `Ded_Pension_Plan_Contingency_12000_Contributions` | `PensionPlanContingencyProvision` | `contributions = true` | `$0.00` | `$12,000.00` | 14.1 no admite excepción en el período de la dotación |
| `Ded_Pension_Plan_Contingency_12000_No_Contributions` | `PensionPlanContingencyProvision` | `contributions = false` | `$0.00` | `$12,000.00` | ídem |
| `Ded_Long_Term_Benefit_12000_No_Requirements` | `LongTermEmployeeBenefit` | `contributions = false` | `$0.00` | `$12,000.00` | 14.2, primera frase |
| `Ded_Long_Term_Benefit_12000_Requirements` | `LongTermEmployeeBenefit` | `contributions = true` | `$12,000.00` | `$0.00` | 14.2, «No obstante, serán deducibles» |
| `Ded_Implicit_Or_Tacit_12000` | `ImplicitOrTacitObligationProvision` | — | `$0.00` | `$12,000.00` | 14.3.a) |
| `Ded_Onerous_Contract_12000` | `OnerousContractProvision` | — | `$0.00` | `$12,000.00` | 14.3.b) |
| `Ded_Restructuring_12000_Legal_Or_Contractual` | `RestructuringProvision` | `legal = true` | `$12,000.00` | `$0.00` | 14.3.c), «excepto si…» (ADR 023 §5) |
| `Ded_Restructuring_12000_Tacit_Only` | `RestructuringProvision` | `legal = false` | `$0.00` | `$12,000.00` | 14.3.c), supuesto general |
| `Ded_Sales_Return_Risk_12000` | `SalesReturnRiskProvision` | — | `$0.00` | `$12,000.00` | 14.3.d) |
| `Ded_Cash_Settled_12000_Even_If_Delivered` | `CashSettledShareBasedPaymentExpense` | `delivered = true` | `$0.00` | `$12,000.00` | 14.3.e): la entrega de instrumentos es un hecho de la clase del 14.6, no de esta |
| `Ded_Equity_Settled_12000_Not_Delivered` | `EquitySettledShareBasedPaymentExpense` | `delivered = false` | `$0.00` | `$12,000.00` | 14.6, «cuando se produzca esta entrega»: todavía no |
| `Ded_Equity_Settled_12000_Delivered` | `EquitySettledShareBasedPaymentExpense` | `delivered = true` | `$12,000.00` | `$0.00` | 14.6, entrega producida |
| `Ded_Environmental_12000_Not_Approved` | `EnvironmentalActionExpense` | `approved = false` | `$0.00` | `$12,000.00` | 14.4, sin plan aceptado |
| `Ded_Environmental_12000_Approved` | `EnvironmentalActionExpense` | `approved = true` | `$12,000.00` | `$0.00` | 14.4, con plan aceptado |

Los casos deducibles de la tabla se repiten con la dotación negativa de §1.2 para probar que el
reparto no acota el signo; los no deducibles, con la dotación de `$12,000.00`, porque el importe
negativo ya está cubierto en las dos filas negativas de §1.2.

```catala
#[test]
declaration scope Test_W4IS02_Ded_Zero_Environmental_Approved:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Zero_Environmental_Approved:
  definition result.provision_expense_amount equals $0.00
  definition result.provision_class equals EnvironmentalActionExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Frontera $0 del ticket: el reparto de una dotación nula es 0,00 / 0,00.
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_W4IS02_Ded_Zero_Sales_Return_Risk:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Zero_Sales_Return_Risk:
  definition result.provision_expense_amount equals $0.00
  definition result.provision_class equals SalesReturnRiskProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.3.d) con dotación nula: 0,00 − 0,00.
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_W4IS02_Ded_One_Cent_Environmental_Approved:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_One_Cent_Environmental_Approved:
  definition result.provision_expense_amount equals $0.01
  definition result.provision_class equals EnvironmentalActionExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Frontera $0.01: el gasto es deducible, así que el reparto es 0,01 / 0,00.
  assertion result.deductible_provision_expense = $0.01
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_W4IS02_Ded_One_Cent_Sales_Return_Risk:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_One_Cent_Sales_Return_Risk:
  definition result.provision_expense_amount equals $0.01
  definition result.provision_class equals SalesReturnRiskProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Frontera $0.01 con gasto no deducible: 0,00 / 0,01.
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $0.01

#[test]
declaration scope Test_W4IS02_Ded_Pension_Plan_Contingency_12000_Contributions:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Pension_Plan_Contingency_12000_Contributions:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals PensionPlanContingencyProvision
  definition result.contributions_meet_article_14_2_requirements equals true
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.1 (:620): no deducible, y el apartado no admite excepción en el período de la
  # dotación —la única es temporal, :622, y el scope califica el gasto del período—: 0,00 / 12.000,00.
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $12,000.00

#[test]
declaration scope Test_W4IS02_Ded_Pension_Plan_Contingency_12000_No_Contributions:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Pension_Plan_Contingency_12000_No_Contributions:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals PensionPlanContingencyProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.1 con el booleano del art. 14.2 en falso: 0,00 / 12.000,00.
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $12,000.00

#[test]
declaration scope Test_W4IS02_Ded_Long_Term_Benefit_12000_No_Requirements:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Long_Term_Benefit_12000_No_Requirements:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals LongTermEmployeeBenefit
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.2, primera frase (:624): la retribución a largo plazo no es deducible: 0,00 / 12.000,00.
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $12,000.00

#[test]
declaration scope Test_W4IS02_Ded_Long_Term_Benefit_12000_Requirements:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Long_Term_Benefit_12000_Requirements:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals LongTermEmployeeBenefit
  definition result.contributions_meet_article_14_2_requirements equals true
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.2, «No obstante, serán deducibles las contribuciones» (:624) y «Serán igualmente
  # deducibles» (:626): la dotación entera es deducible: 12.000,00 / 0,00.
  assertion result.deductible_provision_expense = $12,000.00
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_W4IS02_Ded_Implicit_Or_Tacit_12000:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Implicit_Or_Tacit_12000:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals ImplicitOrTacitObligationProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.3.a) (:638): «los derivados de obligaciones implícitas o tácitas», sin excepción.
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $12,000.00

#[test]
declaration scope Test_W4IS02_Ded_Onerous_Contract_12000:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Onerous_Contract_12000:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals OnerousContractProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.3.b) (:640): costes de cumplimiento de contratos, sin excepción.
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $12,000.00

#[test]
declaration scope Test_W4IS02_Ded_Restructuring_12000_Legal_Or_Contractual:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Restructuring_12000_Legal_Or_Contractual:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals RestructuringProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals true
  # Art. 14.3.c) (:642): «excepto si se refieren a obligaciones legales o contractuales y no
  # meramente tácitas». La excepción saca el gasto del apartado 3 (ADR 023 §5): 12.000,00 / 0,00.
  assertion result.deductible_provision_expense = $12,000.00
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_W4IS02_Ded_Restructuring_12000_Tacit_Only:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Restructuring_12000_Tacit_Only:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals RestructuringProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.3.c) sin la excepción —obligación meramente tácita—: 0,00 / 12.000,00.
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $12,000.00

#[test]
declaration scope Test_W4IS02_Ded_Sales_Return_Risk_12000:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Sales_Return_Risk_12000:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals SalesReturnRiskProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.3.d) (:644): riesgo de devoluciones de ventas, sin excepción.
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $12,000.00

#[test]
declaration scope Test_W4IS02_Ded_Cash_Settled_12000_Even_If_Delivered:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Cash_Settled_12000_Even_If_Delivered:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals CashSettledShareBasedPaymentExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals true
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.3.e) (:646): el pago satisfecho en efectivo es no deducible en toda circunstancia
  # (ADR 023 §3); la entrega de instrumentos es el hecho del art. 14.6, no de esta clase.
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $12,000.00

#[test]
declaration scope Test_W4IS02_Ded_Equity_Settled_12000_Not_Delivered:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Equity_Settled_12000_Not_Delivered:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals EquitySettledShareBasedPaymentExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.6 (:652): «serán fiscalmente deducibles cuando se produzca esta entrega»; todavía no
  # se ha producido: 0,00 / 12.000,00.
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $12,000.00

#[test]
declaration scope Test_W4IS02_Ded_Equity_Settled_12000_Delivered:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Equity_Settled_12000_Delivered:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals EquitySettledShareBasedPaymentExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals true
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.6 con la entrega producida: 12.000,00 / 0,00.
  assertion result.deductible_provision_expense = $12,000.00
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_W4IS02_Ded_Environmental_12000_Not_Approved:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Environmental_12000_Not_Approved:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals EnvironmentalActionExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.4 (:648) sin plan aceptado por la Administración tributaria: 0,00 / 12.000,00.
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = $12,000.00

#[test]
declaration scope Test_W4IS02_Ded_Environmental_12000_Approved:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Environmental_12000_Approved:
  definition result.provision_expense_amount equals $12,000.00
  definition result.provision_class equals EnvironmentalActionExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Art. 14.4 con plan aceptado: 12.000,00 / 0,00.
  assertion result.deductible_provision_expense = $12,000.00
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_W4IS02_Ded_Negative_123456_Environmental_Approved:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Negative_123456_Environmental_Approved:
  definition result.provision_expense_amount equals -$1,234.56
  definition result.provision_class equals EnvironmentalActionExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # Clase negative_money: ADR 023 §2.1, «con una dotación de -1.234,56 en una clase deducible el
  # par es -1.234,56 / 0,00». El art. 14 no acota el reparto en $0.
  assertion result.deductible_provision_expense = -$1,234.56
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_W4IS02_Ded_Negative_123456_Sales_Return_Risk:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Negative_123456_Sales_Return_Risk:
  definition result.provision_expense_amount equals -$1,234.56
  definition result.provision_class equals SalesReturnRiskProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # ADR 023 §2.1, «en una clase no deducible, 0,00 / -1.234,56»: la reversión llega al llamador
  # con su signo para que aplique el art. 11.5 (:422).
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = -$1,234.56

#[test]
declaration scope Test_W4IS02_Ded_Negative_One_Cent_Environmental_Approved:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Negative_One_Cent_Environmental_Approved:
  definition result.provision_expense_amount equals -$0.01
  definition result.provision_class equals EnvironmentalActionExpense
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals true
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # ADR 023 §2.1, «con -0,01, -0,01 / 0,00»: el céntimo negativo conserva su signo.
  assertion result.deductible_provision_expense = -$0.01
  assertion result.non_deductible_provision_expense = $0.00

#[test]
declaration scope Test_W4IS02_Ded_Negative_One_Cent_Sales_Return_Risk:
  output result scope Lis_provisions.LisProvisionDeduction

scope Test_W4IS02_Ded_Negative_One_Cent_Sales_Return_Risk:
  definition result.provision_expense_amount equals -$0.01
  definition result.provision_class equals SalesReturnRiskProvision
  definition result.contributions_meet_article_14_2_requirements equals false
  definition result.environmental_plan_approved_by_tax_administration equals false
  definition result.equity_instruments_delivered_to_employees equals false
  definition result.restructuring_refers_to_legal_or_contractual_obligations equals false
  # ADR 023 §2.1, «0,00 / -0,01».
  assertion result.deductible_provision_expense = $0.00
  assertion result.non_deductible_provision_expense = -$0.01
```

## 2. `LisWarrantyProvisionLimit`: el techo del art. 14.9

### 2.0 La letra del apartado 9 y la cadena que se deduce

`sources/lis_27_2014/2026/BOE-A-2014-12328.md:662`:

```text
9\. Los gastos inherentes a los riesgos derivados de garantías de reparación y revisión, serán deducibles hasta el importe necesario para determinar un saldo de la provisión no superior al resultado de aplicar a las ventas con garantías vivas a la conclusión del período impositivo el porcentaje determinado por la proporción en que se hubieran hallado los gastos realizados para hacer frente a las garantías habidas en el período impositivo y en los dos anteriores en relación a las ventas con garantías realizadas en dichos períodos impositivos.
```

La cadena que el precepto manda calcular, y que el `scope` publica como un solo importe, es:

1. **Proporción** = (gastos de garantías del período y de los dos anteriores) ÷ (ventas con
   garantías del período y de los dos anteriores). Es **un cociente entre dos agregados** de tres
   períodos, no tres cocientes anuales (ADR 023 §1.1): el texto dice «la proporción» en singular y
   pone en relación dos agregados.
2. **Techo** = ventas con garantías vivas a la conclusión del período × esa proporción.
3. Se compone en `decimal` y se convierte a `money` **una sola vez**, al final, al céntimo más
   próximo con la mitad al alza (ADR 003 §3.d.1; ADR 023 §1.2).
4. La proporción **no se acota en `[0, 1]`** —el precepto no pone techo y el cociente no reparte
   nada entre sujetos—, pero el techo sí se acota en `$0.00` (`Money.max of $0, (…)`), porque el
   resultado es un «saldo de la provisión» y un saldo negativo no es un saldo (ADR 023 §1.3).
5. **Sin ventas con garantías en los tres períodos** (denominador `$0.00`) la proporción vale
   `0 %` y el techo `$0.00`, sin `optional` (ADR 023 §6). Es el umbral `0 %` del ticket, y su
   consecuencia en dinero es el umbral `$0`.

### 2.1 Los casos, con el cociente y el producto a mano

El umbral `0 %` del ticket se prueba en los dos casos de gastos de garantías `$0.00` y en los dos
de denominador `$0.00`; el umbral `$0` del ticket, en los de ventas vivas `$0.00` y `$0.01`.

| Caso | Ventas vivas | Gastos 3 períodos | Ventas 3 períodos | Proporción | Techo | Cálculo a mano |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `Warranty_Live_1000000_Exp_12000_Sales_400000` | `$1,000,000.00` | `$12,000.00` | `$400,000.00` | `0.03` | `$30,000.00` | `12.000 ÷ 400.000 = 0,03`; `0,03 × 1.000.000 = 30.000,00` |
| `Warranty_Live_1000000_Exp_10000_Sales_300000` | `$1,000,000.00` | `$10,000.00` | `$300,000.00` | `1/30` | `$33,333.33` | `10.000 ÷ 300.000 = 0,0333…`; `1.000.000 ÷ 30 = 33.333,3333…` → `33.333,33` |
| `Warranty_Live_123456_Exp_12000_Sales_400000` | `$1,234.56` | `$12,000.00` | `$400,000.00` | `0.03` | `$37.04` | `1.234,56 × 0,03 = 37,0368` → `37,04` |
| `Warranty_Live_10_Exp_200_Sales_400000` | `$10.00` | `$200.00` | `$400,000.00` | `0.0005` | `$0.01` | `200 ÷ 400.000 = 0,0005`; `10,00 × 0,0005 = 0,005` → mitad al alza → `0,01` |
| `Warranty_Live_998_Exp_200_Sales_400000` | `$9.98` | `$200.00` | `$400,000.00` | `0.0005` | `$0.00` | `9,98 × 0,0005 = 0,004990` → `0,00` |
| `Warranty_Live_1002_Exp_200_Sales_400000` | `$10.02` | `$200.00` | `$400,000.00` | `0.0005` | `$0.01` | `10,02 × 0,0005 = 0,005010` → `0,01` |
| `Warranty_Live_Zero_Exp_12000_Sales_400000` | `$0.00` | `$12,000.00` | `$400,000.00` | `0.03` | `$0.00` | `0,00 × 0,03 = 0,00` |
| `Warranty_Live_One_Cent_Exp_200000_Sales_400000` | `$0.01` | `$200,000.00` | `$400,000.00` | `0.5` | `$0.01` | `200.000 ÷ 400.000 = 0,5`; `0,01 × 0,5 = 0,005` → `0,01` |
| `Warranty_Live_One_Cent_Exp_12000_Sales_400000` | `$0.01` | `$12,000.00` | `$400,000.00` | `0.03` | `$0.00` | `0,01 × 0,03 = 0,0003` → `0,00` |
| `Warranty_Live_1000000_Exp_Zero_Sales_400000` | `$1,000,000.00` | `$0.00` | `$400,000.00` | `0` | `$0.00` | umbral `0 %`: `0 ÷ 400.000 = 0`; `0 × 1.000.000 = 0,00` |
| `Warranty_Live_1000000_Exp_40_Sales_400000` | `$1,000,000.00` | `$40.00` | `$400,000.00` | `0.0001` | `$100.00` | `40 ÷ 400.000 = 0,0001`; `0,0001 × 1.000.000 = 100,00` |
| `Warranty_Live_Zero_Exp_Zero_Sales_400000` | `$0.00` | `$0.00` | `$400,000.00` | `0` | `$0.00` | `0,00 × 0 = 0,00` |
| `Warranty_Live_1000000_Exp_12000_Sales_Zero` | `$1,000,000.00` | `$12,000.00` | `$0.00` | `0` (clase `zero_divisor`) | `$0.00` | sin ventas en los tres períodos no hay porcentaje (ADR 023 §6) |
| `Warranty_Live_One_Cent_Exp_Zero_Sales_Zero` | `$0.01` | `$0.00` | `$0.00` | `0` (clase `zero_divisor`) | `$0.00` | ídem, en el mínimo del umbral `$0` |
| `Warranty_Live_1000000_Exp_Negative_12000_Sales_400000` | `$1,000,000.00` | `-$12,000.00` | `$400,000.00` | `-0.03` | `$0.00` | clase `negative_money`: `-0,03 × 1.000.000 = -30.000,00`, y el saldo se acota en `$0,00` |
| `Warranty_Live_Negative_1000_Exp_12000_Sales_400000` | `-$1,000.00` | `$12,000.00` | `$400,000.00` | `0.03` | `$0.00` | `-1.000,00 × 0,03 = -30,00` → acotado en `$0,00` |
| `Warranty_Live_1000000_Exp_500000_Sales_400000` | `$1,000,000.00` | `$500,000.00` | `$400,000.00` | `1.25` | `$1,250,000.00` | `500.000 ÷ 400.000 = 1,25`: la proporción no se acota en `[0, 1]` (ADR 023 §1.3) |
| `Warranty_Live_1000000_Exp_12000_Sales_Negative_400000` | `$1,000,000.00` | `$12,000.00` | `-$400,000.00` | `-0.03` | `$0.00` | `-0,03 × 1.000.000 = -30.000,00` → acotado en `$0,00` |

Los dos casos del medio céntimo (`$10.00` y `$9.98`) son los que discriminan el modo de redondeo:
`0,005` sube a `0,01` y `0,004990` baja a `0,00` (ADR 003 §3.d.1). El par `$30,000.00` /
`$33,333.33` discrimina el cociente único de una proporción redondeada antes de aplicarla
(`0,03 × 1.000.000` da `30.000,00`, mientras que `33.333,33` sale de `1/30` sin redondear).

```catala
#[test]
declaration scope Test_W4IS02_Warranty_Live_1000000_Exp_12000_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_1000000_Exp_12000_Sales_400000:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # 12.000 ÷ 400.000 = 0,03; 0,03 × 1.000.000 = 30.000,00
  assertion result.maximum_warranty_provision_balance = $30,000.00

#[test]
declaration scope Test_W4IS02_Warranty_Live_1000000_Exp_10000_Sales_300000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_1000000_Exp_10000_Sales_300000:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $10,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $300,000.00
  # 10.000 ÷ 300.000 = 1/30; 1.000.000 ÷ 30 = 33.333,3333… → 33.333,33 (un solo redondeo)
  assertion result.maximum_warranty_provision_balance = $33,333.33

#[test]
declaration scope Test_W4IS02_Warranty_Live_123456_Exp_12000_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_123456_Exp_12000_Sales_400000:
  definition result.live_sales_with_warranty equals $1,234.56
  definition result.warranty_expenses_in_period_and_previous_two equals $12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # 12.000 ÷ 400.000 = 0,03; 1.234,56 × 0,03 = 37,0368 → 37,04
  assertion result.maximum_warranty_provision_balance = $37.04

#[test]
declaration scope Test_W4IS02_Warranty_Live_10_Exp_200_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_10_Exp_200_Sales_400000:
  definition result.live_sales_with_warranty equals $10.00
  definition result.warranty_expenses_in_period_and_previous_two equals $200.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # 200 ÷ 400.000 = 0,0005; 10,00 × 0,0005 = 0,005 exacto → mitad al alza → 0,01
  assertion result.maximum_warranty_provision_balance = $0.01

#[test]
declaration scope Test_W4IS02_Warranty_Live_998_Exp_200_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_998_Exp_200_Sales_400000:
  definition result.live_sales_with_warranty equals $9.98
  definition result.warranty_expenses_in_period_and_previous_two equals $200.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # 9,98 × 0,0005 = 0,004990 → 0,00 (no llega al medio céntimo)
  assertion result.maximum_warranty_provision_balance = $0.00

#[test]
declaration scope Test_W4IS02_Warranty_Live_1002_Exp_200_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_1002_Exp_200_Sales_400000:
  definition result.live_sales_with_warranty equals $10.02
  definition result.warranty_expenses_in_period_and_previous_two equals $200.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # 10,02 × 0,0005 = 0,005010 → 0,01
  assertion result.maximum_warranty_provision_balance = $0.01

#[test]
declaration scope Test_W4IS02_Warranty_Live_Zero_Exp_12000_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_Zero_Exp_12000_Sales_400000:
  definition result.live_sales_with_warranty equals $0.00
  definition result.warranty_expenses_in_period_and_previous_two equals $12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # Frontera $0 del ticket: 0,00 × 0,03 = 0,00
  assertion result.maximum_warranty_provision_balance = $0.00

#[test]
declaration scope Test_W4IS02_Warranty_Live_One_Cent_Exp_200000_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_One_Cent_Exp_200000_Sales_400000:
  definition result.live_sales_with_warranty equals $0.01
  definition result.warranty_expenses_in_period_and_previous_two equals $200,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # Frontera $0.01 del ticket: 200.000 ÷ 400.000 = 0,5; 0,01 × 0,5 = 0,005 → 0,01
  assertion result.maximum_warranty_provision_balance = $0.01

#[test]
declaration scope Test_W4IS02_Warranty_Live_One_Cent_Exp_12000_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_One_Cent_Exp_12000_Sales_400000:
  definition result.live_sales_with_warranty equals $0.01
  definition result.warranty_expenses_in_period_and_previous_two equals $12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # Frontera $0.01 con una proporción del 3 %: 0,01 × 0,03 = 0,0003 → 0,00
  assertion result.maximum_warranty_provision_balance = $0.00

#[test]
declaration scope Test_W4IS02_Warranty_Live_1000000_Exp_Zero_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_1000000_Exp_Zero_Sales_400000:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $0.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # Umbral 0 % del ticket: 0 ÷ 400.000 = 0; 0 × 1.000.000 = 0,00
  assertion result.maximum_warranty_provision_balance = $0.00

#[test]
declaration scope Test_W4IS02_Warranty_Live_1000000_Exp_40_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_1000000_Exp_40_Sales_400000:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $40.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # 40 ÷ 400.000 = 0,0001; 0,0001 × 1.000.000 = 100,00
  assertion result.maximum_warranty_provision_balance = $100.00

#[test]
declaration scope Test_W4IS02_Warranty_Live_Zero_Exp_Zero_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_Zero_Exp_Zero_Sales_400000:
  definition result.live_sales_with_warranty equals $0.00
  definition result.warranty_expenses_in_period_and_previous_two equals $0.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # 0 ÷ 400.000 = 0; 0,00 × 0 = 0,00
  assertion result.maximum_warranty_provision_balance = $0.00

#[test]
declaration scope Test_W4IS02_Warranty_Live_1000000_Exp_12000_Sales_Zero:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_1000000_Exp_12000_Sales_Zero:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $0.00
  # Clase zero_divisor: sin ventas con garantías en los tres períodos no hay «porcentaje
  # determinado por la proporción» (ADR 023 §6), así que el techo es 0,00 y no 12.000.000,00.
  assertion result.maximum_warranty_provision_balance = $0.00

#[test]
declaration scope Test_W4IS02_Warranty_Live_One_Cent_Exp_Zero_Sales_Zero:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_One_Cent_Exp_Zero_Sales_Zero:
  definition result.live_sales_with_warranty equals $0.01
  definition result.warranty_expenses_in_period_and_previous_two equals $0.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $0.00
  # Clase zero_divisor en las dos fronteras del umbral $0: divisor 0,00 y ventas vivas 0,01.
  assertion result.maximum_warranty_provision_balance = $0.00

#[test]
declaration scope Test_W4IS02_Warranty_Live_1000000_Exp_Negative_12000_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_1000000_Exp_Negative_12000_Sales_400000:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals -$12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # Clase negative_money: -12.000 ÷ 400.000 = -0,03; -0,03 × 1.000.000 = -30.000,00, y el saldo
  # se acota en $0,00 porque un saldo de provisión negativo no es un saldo (ADR 023 §1.3).
  assertion result.maximum_warranty_provision_balance = $0.00

#[test]
declaration scope Test_W4IS02_Warranty_Live_Negative_1000_Exp_12000_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_Negative_1000_Exp_12000_Sales_400000:
  definition result.live_sales_with_warranty equals -$1,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # Clase negative_money por el otro lado: -1.000,00 × 0,03 = -30,00 → acotado en 0,00.
  assertion result.maximum_warranty_provision_balance = $0.00

#[test]
declaration scope Test_W4IS02_Warranty_Live_1000000_Exp_500000_Sales_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_1000000_Exp_500000_Sales_400000:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $500,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals $400,000.00
  # 500.000 ÷ 400.000 = 1,25 y el precepto no pone techo al porcentaje (ADR 023 §1.3):
  # 1,25 × 1.000.000 = 1.250.000,00
  assertion result.maximum_warranty_provision_balance = $1,250,000.00

#[test]
declaration scope Test_W4IS02_Warranty_Live_1000000_Exp_12000_Sales_Negative_400000:
  output result scope Lis_provisions.LisWarrantyProvisionLimit

scope Test_W4IS02_Warranty_Live_1000000_Exp_12000_Sales_Negative_400000:
  definition result.live_sales_with_warranty equals $1,000,000.00
  definition result.warranty_expenses_in_period_and_previous_two equals $12,000.00
  definition result.sales_with_warranty_in_period_and_previous_two equals -$400,000.00
  # Clase negative_money en el denominador: 12.000 ÷ -400.000 = -0,03; -0,03 × 1.000.000 =
  # -30.000,00 → acotado en 0,00.
  assertion result.maximum_warranty_provision_balance = $0.00
```

## 3. Lo que este fichero NO prueba, y por qué

- **El devengo del art. 14.1 (`:622`) y del 14.5 (`:650`).** El `scope` califica el gasto del
  período de la dotación; el llamador lo vuelve a invocar en el período en que se abone la
  prestación o se aplique la provisión (ADR 023, «Dudas del mismo lote»).
- **Los apartados 7 y 8** (provisiones técnicas de aseguradoras y fondo de provisiones técnicas de
  las sociedades de garantía recíproca, con su 75 por ciento): fuera del `scope` por ADR 011 §10.
- **El párrafo segundo del art. 14.9** («dotaciones para la cobertura de gastos accesorios por
  devoluciones de ventas», `:664`) y el tercero (entidades de nueva creación, `:666`): fuera del
  `scope`; `SalesReturnRiskProvision` es la clase del art. 14.3.d) y no la del párrafo segundo.
- **Escalas y cuota íntegra.** Este ticket no tiene escala ni tramos: los dos *scopes* publican un
  reparto de un gasto y un techo de un saldo.
