> Module Lis_provisions
> Using Fiscal_types

# W4-IS-02 — Provisiones y otros gastos: gastos no deducibles y límite de la provisión por garantías

Texto literal copiado sin modificar de `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (norma
`LIS_27_2014` del `sources/MANIFEST.json`: `BOE-A-2014-12328`, commit
`c6bcc005446b5bcac10ac4994040d0e6d7af09c1`, líneas 618 a 666). Se transcribe el artículo 14
completo del rango fijado, incluidos los apartados 7 y 8, que quedan fuera de los dos `scope`
porque remiten a normativa sectorial que no está en `sources/` (ADR 011 §10 y ADR 023, dudas
del mismo lote).

Decisiones de modelado que la letra del artículo no cierra por sí sola y que se aplican aquí:

1. **La provisión del art. 14.1 no es deducible en el período de la dotación.** El párrafo
   segundo aplaza la deducción al período en que se abonen las prestaciones; el `scope` califica
   el gasto del período y el llamador lo invoca otra vez en el período del pago (art. 14.5 y notas
   del ticket). `PensionPlanContingencyProvision` es, por eso, siempre no deducible aquí.
2. **La retribución a largo plazo del art. 14.2 se deduce por el booleano de los requisitos.** El
   apartado declara no deducibles las retribuciones a largo plazo «mediante sistemas de aportación
   definida o prestación definida» y exceptúa las contribuciones de promotores de planes de
   pensiones, las de planes de previsión social empresarial y las de contingencias análogas con los
   números 1.º a 3.º. Los tres títulos producen la misma consecuencia y el llamador los entrega
   resueltos en `contributions_meet_article_14_2_requirements` (ADR 023 §4), de modo que
   `LongTermEmployeeBenefit` es deducible si y solo si ese booleano es verdadero.
3. **Las cinco clases del art. 14.3 no son deducibles, salvo la excepción de la letra c).** Las
   obligaciones implícitas o tácitas, los costes de cumplimiento de contratos, las
   reestructuraciones, el riesgo de devoluciones de ventas y los pagos en instrumentos de
   patrimonio satisfechos en efectivo son las cinco clases que la enumeración declara no
   deducibles. La excepción de la letra c) —las reestructuraciones que se refieren a obligaciones
   legales o contractuales y no meramente tácitas— entra por
   `restructuring_refers_to_legal_or_contractual_obligations`: con `true` el gasto queda fuera del
   supuesto de hecho del apartado 3 y se califica por la regla general de imputación contable del
   art. 11.3.1.º, que es deducible (ADR 023 §5).
4. **El gasto medioambiental del art. 14.4 exige un plan aceptado por la Administración.** El
   hecho entra como dato del llamador en `environmental_plan_approved_by_tax_administration`.
5. **El pago con instrumentos de patrimonio entregados tiene clase propia (art. 14.6).** El
   apartado 6 declara deducible el gasto «cuando se produzca esta entrega», que no es el devengo
   contable: `EquitySettledShareBasedPaymentExpense` es deducible si
   `equity_instruments_delivered_to_employees`. `CashSettledShareBasedPaymentExpense` se queda con
   el pago satisfecho **en efectivo** del art. 14.3.e), que no tiene excepción y es siempre no
   deducible (ADR 023 §3).
6. **El reparto conserva el signo de la dotación y no se acota en `$0`.** El art. 14 no contiene
   ninguna cláusula de no negatividad y el suelo de ADR 003 §4.1 alcanza a las deducciones en
   cuota, no a los componentes de la base. La parte deducible es la dotación entera, con su signo,
   o `$0.00`, y la no deducible es la resta exacta, de modo que las dos suman la dotación del
   período; una dotación negativa es la reversión que el art. 11.5 manda no integrar en la base
   (ADR 023 §2).
7. **El techo del art. 14.9 es un cociente único entre dos agregados de tres períodos.** El
   porcentaje es `Σ gastos de garantías ÷ Σ ventas con garantías` de los tres períodos y se aplica
   una sola vez a las ventas con garantías vivas. La proporción no se acota en `[0, 1]`, porque el
   precepto no le pone techo y no prorratea ningún importe; el techo se acota en `$0.00` porque es
   un «saldo de la provisión» y un saldo negativo no lo es. Sin ventas con garantías en los tres
   períodos la proporción vale `0 %` y el techo `$0.00` (ADR 023 §1 y §6).
8. **Un solo redondeo.** La proporción y el producto se componen en `decimal` y se convierten a
   `money` una sola vez, en el último paso (ADR 003 §3.c.1 y §3.d); el reparto de los apartados 1 a
   6 no redondea nada.
9. **Quedan fuera del `scope`** los apartados 7 y 8 (cuantías mínimas sectoriales y el 75 por
   ciento del fondo de provisiones técnicas de las sociedades de garantía recíproca) y los párrafos
   segundo y tercero del apartado 9 (mismo cociente para devoluciones de ventas y para entidades de
   nueva creación), por ADR 011 §10 y ADR 023.
10. **La calificación es una distinción de casos sobre la clase, no una cadena de excepciones.** La
    `catala-metadata` congelada resuelve la calificación con un constructor por supuesto del
    artículo, de modo que cada constructor es una regla propia y no hay una definición común donde
    dos ramas puedan concurrir: no nace ningún `Conflict` que silenciar y, por tanto, no hay
    excepción que encadenar (AGENTS.md §1.2 prohíbe la condición negativa que lo silencia, no la
    distinción de casos). Las deducibilidades de los apartados 2, 4 y 6 no se modelan como
    excepción de la no deducibilidad del apartado 1 —que tiene su propia excepción temporal, el
    párrafo segundo—, sino como reglas de clases distintas, que es lo que ADR 023 §3 exige para los
    dos pagos con instrumentos de patrimonio: «no son dos supuestos que puedan concurrir sobre la
    misma definición, sino dos definiciones».

Esta es la `catala-metadata` congelada por el Planner (`docs/wave4_backlog/sociedades.json`, ticket
`W4-IS-02`, huella `1c8721b15caf6584a459d7da42cacfcac700a3dddff2daa69dfddef084b4ec71`). No se
modifica sin pasar por el Planner.

```catala-metadata
declaration enumeration LisProvisionClass:
  # Art. 14.1 a 14.6: clases de gastos por provisiones y otros gastos del art. 14. Los dos pagos
  # basados en instrumentos de patrimonio van separados: satisfecho en efectivo (art. 14.3.e) y
  # satisfecho mediante la entrega de los instrumentos (art. 14.6).
  -- PensionPlanContingencyProvision
  -- LongTermEmployeeBenefit
  -- ImplicitOrTacitObligationProvision
  -- OnerousContractProvision
  -- RestructuringProvision
  -- SalesReturnRiskProvision
  -- CashSettledShareBasedPaymentExpense
  -- EquitySettledShareBasedPaymentExpense
  -- EnvironmentalActionExpense

declaration scope LisProvisionDeduction:
  # Art. 14.1 a 14.6: deducibilidad de los gastos por provisiones y de los pagos con instrumentos
  # de patrimonio. `contributions_meet_article_14_2_requirements` es verdadero si concurre
  # cualquiera de los títulos del art. 14.2: contribución de promotor de plan de pensiones o a
  # plan de previsión social empresarial, o contingencia análoga con los requisitos 1.º a 3.º.
  # `restructuring_refers_to_legal_or_contractual_obligations` es la excepción del art. 14.3.c).
  # El reparto entre la parte deducible y la no deducible conserva el signo de la dotación: el
  # art. 14 no acota ningún importe a cero (ADR 023 §2).
  input provision_expense_amount content money
  input provision_class content LisProvisionClass
  input contributions_meet_article_14_2_requirements content boolean
  input environmental_plan_approved_by_tax_administration content boolean
  input equity_instruments_delivered_to_employees content boolean
  input restructuring_refers_to_legal_or_contractual_obligations content boolean
  internal provision_is_deductible content boolean
  output deductible_provision_expense content money
  output non_deductible_provision_expense content money

declaration scope LisWarrantyProvisionLimit:
  # Art. 14.9: gastos inherentes a los riesgos derivados de garantías de reparación y revisión.
  input live_sales_with_warranty content money
  input warranty_expenses_in_period_and_previous_two content money
  input sales_with_warranty_in_period_and_previous_two content money
  internal warranty_expense_ratio content decimal
  output maximum_warranty_provision_balance content money
```

## Artículo 14. Provisiones y otros gastos.

###### Artículo 14. Provisiones y otros gastos.

1\. No serán deducibles los gastos por provisiones y fondos internos para la cobertura de contingencias idénticas o análogas a las que son objeto del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por el Real Decreto Legislativo 1/2002, de 29 de noviembre.

Estos gastos serán fiscalmente deducibles en el período impositivo en que se abonen las prestaciones.

2\. No serán deducibles los gastos relativos a retribuciones a largo plazo al personal mediante sistemas de aportación definida o prestación definida. No obstante, serán deducibles las contribuciones de los promotores de planes de pensiones regulados en el Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, así como las realizadas a planes de previsión social empresarial. Dichas contribuciones se imputarán a cada partícipe o asegurado, en la parte correspondiente, salvo las realizadas a planes de pensiones de manera extraordinaria por aplicación del artículo 5.3.c) del citado Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones.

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

e) Los de personal que se correspondan con pagos basados en instrumentos de patrimonio, utilizados como fórmula de retribución a los empleados, y se satisfagan en efectivo.

4\. Los gastos correspondientes a actuaciones medioambientales serán deducibles cuando se correspondan a un plan formulado por el contribuyente y aceptado por la Administración tributaria. Reglamentariamente se establecerá el procedimiento para la resolución de los planes que se formulen.

5\. Los gastos que, de conformidad con los tres apartados anteriores, no hubieran resultado fiscalmente deducibles, se integrarán en la base imponible del período impositivo en el que se aplique la provisión o se destine el gasto a su finalidad.

6\. Los gastos de personal que se correspondan con pagos basados en instrumentos de patrimonio, utilizados como fórmula de retribución a los empleados, y se satisfagan mediante la entrega de los mismos, serán fiscalmente deducibles cuando se produzca esta entrega.

7\. Los gastos relativos a las provisiones técnicas realizadas por las entidades aseguradoras, serán deducibles hasta el importe de las cuantías mínimas establecidas por las normas aplicables. Con ese mismo límite, el importe de la dotación en el ejercicio a la reserva de estabilización será deducible en la determinación de la base imponible, aun cuando no se haya integrado en la cuenta de pérdidas y ganancias. Cualquier aplicación de dicha reserva se integrará en la base imponible del período impositivo en el que se produzca.

Las correcciones por deterioro de primas o cuotas pendientes de cobro serán incompatibles, para los mismos saldos, con la dotación para la cobertura de posibles insolvencias de deudores.

8\. Serán deducibles los gastos relativos al fondo de provisiones técnicas efectuados por las sociedades de garantía recíproca, con cargo a su cuenta de pérdidas y ganancias, hasta que el mencionado fondo alcance la cuantía mínima obligatoria a que se refiere el artículo 9 de la Ley 1/1994, de 11 de marzo, sobre Régimen Jurídico de las Sociedades de Garantía Recíproca. Las dotaciones que excedan las cuantías obligatorias serán deducibles en un 75 por ciento.

No se integrarán en la base imponible las subvenciones otorgadas por las Administraciones públicas a las sociedades de garantía recíproca ni las rentas que se deriven de dichas subvenciones, siempre que unas y otras se destinen al fondo de provisiones técnicas. Lo previsto en este apartado también se aplicará a las sociedades de reafianzamiento en cuanto a las actividades que de acuerdo con lo previsto en el artículo 11 de la Ley sobre Régimen Jurídico de las Sociedades de Garantía Recíproca, han de integrar necesariamente su objeto social.

9\. Los gastos inherentes a los riesgos derivados de garantías de reparación y revisión, serán deducibles hasta el importe necesario para determinar un saldo de la provisión no superior al resultado de aplicar a las ventas con garantías vivas a la conclusión del período impositivo el porcentaje determinado por la proporción en que se hubieran hallado los gastos realizados para hacer frente a las garantías habidas en el período impositivo y en los dos anteriores en relación a las ventas con garantías realizadas en dichos períodos impositivos.

Lo dispuesto en el párrafo anterior también se aplicará a las dotaciones para la cobertura de gastos accesorios por devoluciones de ventas.

Las entidades de nueva creación también podrán deducir las dotaciones a que hace referencia el párrafo primero, mediante la fijación del porcentaje referido en este respecto de los gastos y ventas realizados en los períodos impositivos que hubieren transcurrido.

## Artículo 14.1 a 14.6 — calificación del gasto del período

La calificación es una sola decisión sobre la clase de gasto que entrega el llamador: cada
constructor de la enumeración nombra un supuesto del artículo y su deducibilidad es la que el
precepto le atribuye, sin condiciones negativas añadidas (AGENTS.md §1.2). Los dos hechos que el
texto exige para deducir —los requisitos del art. 14.2, el plan medioambiental aceptado del art.
14.4, la entrega de los instrumentos del art. 14.6 y la obligación legal o contractual de la letra
c) del art. 14.3— entran del llamador, porque no están en `sources/` (ADR 003 §4.2).

```catala
scope LisProvisionDeduction:
  # Contrato del llamador (art. 10.3 y art. 14): dotación del período imputada a la cuenta de
  # pérdidas y ganancias. Una dotación negativa es una reversión y llega con su signo.
  # -- provision_expense_amount: importe de la dotación del período, en euros.
  # Contrato del llamador (art. 14.1 a 14.6): el supuesto del artículo al que responde el gasto.
  # -- provision_class: clase del gasto del período.
  # Contrato del llamador (art. 14.2 y ADR 023 §4): verdadero si concurre cualquiera de los
  # títulos de deducibilidad del apartado —contribución de promotor de plan de pensiones, aportación
  # a plan de previsión social empresarial o contingencia análoga con los números 1.º a 3.º—.
  # -- contributions_meet_article_14_2_requirements: requisitos del art. 14.2 resueltos.
  # Contrato del llamador (art. 14.4): plan formulado por el contribuyente y aceptado por la
  # Administración tributaria.
  # -- environmental_plan_approved_by_tax_administration: aceptación del plan.
  # Contrato del llamador (art. 14.6): la entrega de los instrumentos, que es el hecho del que el
  # precepto hace depender la deducción.
  # -- equity_instruments_delivered_to_employees: los instrumentos se han entregado.
  # Contrato del llamador (art. 14.3.c): obligaciones legales o contractuales y no meramente tácitas.
  # -- restructuring_refers_to_legal_or_contractual_obligations: excepción de la letra c).

  # Art. 14.1 a 14.6: la calificación del gasto del período, clase a clase. El art. 14.1 aplaza la
  # deducción de la provisión al período en que se abonen las prestaciones, así que en el período de
  # la dotación no es deducible (nota 1). El art. 14.2 exceptúa las contribuciones de promotores, las
  # de planes de previsión social empresarial y las de contingencias análogas con los requisitos, que
  # el llamador resume en un solo booleano (nota 2 y ADR 023 §4). El art. 14.3 declara no deducibles
  # sus cinco letras, con la excepción de la letra c) (nota 3 y ADR 023 §5). El art. 14.4 exige el
  # plan aceptado (nota 4) y el art. 14.6 la entrega de los instrumentos (nota 5 y ADR 023 §3).
  definition provision_is_deductible equals
    match provision_class with pattern
    -- PensionPlanContingencyProvision: false
    -- LongTermEmployeeBenefit: contributions_meet_article_14_2_requirements
    -- ImplicitOrTacitObligationProvision: false
    -- OnerousContractProvision: false
    -- RestructuringProvision: restructuring_refers_to_legal_or_contractual_obligations
    -- SalesReturnRiskProvision: false
    -- CashSettledShareBasedPaymentExpense: false
    -- EquitySettledShareBasedPaymentExpense: equity_instruments_delivered_to_employees
    -- EnvironmentalActionExpense: environmental_plan_approved_by_tax_administration

  # Art. 14.1 a 14.6: la parte deducible es la dotación entera, con su signo, cuando el gasto es
  # deducible, y `$0.00` cuando no lo es. No se acota en `$0`: el artículo no contiene ninguna
  # cláusula de no negatividad y el suelo de ADR 003 §4.1 alcanza a las deducciones en cuota, no a
  # los componentes de la base (nota 6 y ADR 023 §2).
  definition deductible_provision_expense equals
    if provision_is_deductible then provision_expense_amount else $0.00

  # Art. 14.5: lo que no resultó deducible se integra en la base del período en que se aplique la
  # provisión o se destine el gasto a su finalidad. Es la resta exacta, sin redondeo ni suelo, para
  # que las dos salidas sumen la dotación del período y la reversión llegue con su signo (nota 6 y
  # ADR 023 §2).
  definition non_deductible_provision_expense equals
    provision_expense_amount - deductible_provision_expense
```

## Artículo 14.9 — techo del saldo de la provisión por garantías

El apartado pone en relación dos agregados de tres períodos —los gastos de garantías y las ventas
con garantías— y aplica el porcentaje resultante a las ventas con garantías vivas al cierre. El
cociente se compone en `decimal` y se convierte a `money` una sola vez (nota 8 y ADR 003 §3.c.1 y
§3.d). El porcentaje no se acota en `[0, 1]`: el precepto no le pone techo y no prorratea ningún
importe entre sujetos ni elementos (ADR 023 §1.3). Sin ventas con garantías en los tres períodos
no hay porcentaje que aplicar, y el llamador recibe `0 %` y `$0.00` (ADR 023 §6).

```catala
scope LisWarrantyProvisionLimit:
  # Contrato del llamador (art. 14.9): «las ventas con garantías vivas a la conclusión del período
  # impositivo».
  # -- live_sales_with_warranty: ventas con garantías vivas al cierre del período.
  # Contrato del llamador (art. 14.9): «los gastos realizados para hacer frente a las garantías
  # habidas en el período impositivo y en los dos anteriores».
  # -- warranty_expenses_in_period_and_previous_two: agregado de gastos de los tres períodos.
  # Contrato del llamador (art. 14.9): «las ventas con garantías realizadas en dichos períodos
  # impositivos». Es el divisor del cociente.
  # -- sales_with_warranty_in_period_and_previous_two: agregado de ventas de los tres períodos.

  # Art. 14.9: el porcentaje es el cociente entre los dos agregados de tres períodos, no tres
  # cocientes anuales (nota 7 y ADR 023 §1.1). Sin ventas con garantías en los tres períodos no hay
  # porcentaje y vale `0 %` (ADR 023 §6), así que el divisor cero se resuelve con el `if` antes de
  # dividir. No se acota en `[0, 1]` (ADR 023 §1.3).
  definition warranty_expense_ratio equals
    if sales_with_warranty_in_period_and_previous_two <= $0 then 0.0
    else
      (decimal of warranty_expenses_in_period_and_previous_two)
        / (decimal of sales_with_warranty_in_period_and_previous_two)

  # Art. 14.9: «el resultado de aplicar a las ventas con garantías vivas … el porcentaje», es decir,
  # el saldo máximo de la provisión. La cadena se queda en `decimal` y se convierte a `money` una
  # sola vez (nota 8). Se acota en `$0.00` porque es un saldo de la provisión y un saldo negativo no
  # lo es (nota 7 y ADR 023 §1.3).
  definition maximum_warranty_provision_balance equals
    Money.max of $0,
      ($1.00
        * ((decimal of live_sales_with_warranty) * warranty_expense_ratio))
```
