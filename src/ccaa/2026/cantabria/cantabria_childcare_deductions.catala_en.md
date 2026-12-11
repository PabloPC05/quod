> Module Cantabria_childcare_deductions
> Using Fiscal_types

# W2-CB-03 — Deducción por gastos de guardería y su variante en municipios en riesgo de despoblamiento (arts. 2.8 y 2.11.2)

Dos deducciones de la cuota íntegra autonómica de Cantabria sobre el mismo gasto —los gastos de
guardería de los hijos o adoptados menores de tres años— con dos tipos y dos topes: el 15 por 100
con un límite de 300 euros anuales por hijo del apartado 8 del art. 2, y el 30 por 100 con un límite
de 600 euros anuales por hijo del apartado 11.2 del mismo artículo, reservado a quien tiene su
vivienda habitual en un municipio afectado por riesgo de despoblamiento. El apartado 11.2 declara su
incompatibilidad con el apartado 8; como la residencia habitual es un dato del llamador, cada
*scope* recibe su propio indicador y ninguno anula al otro (ver la nota de modelado del cierre del
ticket).

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (norma
`BOCT-c-2008-90028`, commit `b0a707d5bcda0b0fbd8c44276ecee5cce047b603`): líneas 234 a 239 para el
apartado 8 y líneas 270 a 273 para el apartado 11.2.

La `catala-metadata` está congelada por el Planner (`docs/wave2_backlog/cantabria.json`, ticket
`W2-CB-03`, huella `dafa51332e2577edab988c92e9d46c96d2169edac48e2be45bd60c5980b8fbfc`) y se
reproduce completa y sin cambios.

```catala-metadata
declaration structure CantabriaChildcareExpense:
  # Art. 2.8 y 2.11.2: gastos de guardería de un hijo menor de tres años. Se entrega un elemento
  # por hijo porque el límite de 300 (600) euros anuales es por hijo y se reparte entre los
  # contribuyentes con derecho en proporción a lo satisfecho por cada uno.
  data deductible_expense content money
  # Gasto total del mismo hijo entre todos los contribuyentes con derecho. Precondición del
  # llamador: > 0 cuando el elemento existe, porque es el divisor del prorrateo.
  data total_deductible_expense_for_child content money

declaration scope CantabriaChildcareDeduction:
  # Art. 2.8: «El contribuyente se podrá deducir un 15 por ciento en los gastos de guardería de
  # los hijos biológicos o adoptados con un límite de 300 euros anuales por hijo menor de tres
  # años. En caso de tributación individual, se prorrateará la deducción según los gastos
  # justificados por cada contribuyente, sin que pueda superar conjuntamente la cantidad máxima
  # de deducción».
  input children content list of CantabriaChildcareExpense
  # Art. 2.8, párrafo segundo: la base son las cantidades justificadas con factura y satisfechas
  # por medios distintos del efectivo. El Manual 2025 añade que, si el hijo cumple tres años
  # durante el ejercicio, la deducción alcanza hasta el día del cumpleaños y se prorratea el mes
  # en que se produce: esa acotación de la base la aplica el llamador.
  internal rate_and_shared_cap content decimal
  internal deduction_amount content decimal
  output childcare_deduction content money

declaration scope CantabriaDepopulationChildcareDeduction:
  # Art. 2.11.2: «Si la vivienda habitual del contribuyente se encuentra situada en municipios
  # afectados por riesgo de despoblamiento, se podrá deducir un 30 % en los gastos de guardería
  # de los hijos o adoptados con un límite de 600 euros anuales por hijo menor de tres años».
  input children content list of CantabriaChildcareExpense
  # Art. 2.11.2 y Manual 2025: sobre la base del art. 2.11, con prorrateo entre los
  # contribuyentes con derecho «sin que supere conjuntamente la cantidad máxima de deducción
  # (600 euros anuales), salvo el caso de matrimonio en gananciales que podrán deducirse al 50
  # por 100 cada uno».
  input residence_in_depopulation_municipality content boolean
  internal rate_and_shared_cap content decimal
  internal deduction_amount content decimal
  output depopulation_childcare_deduction content money
```

## Artículo 2.8 — deducción por gastos de guardería

8\. Deducción por gastos de guardería.

El contribuyente se podrá deducir un 15 por ciento en los gastos de guardería de los hijos biológicos o adoptados con un límite de 300 euros anuales por hijo menor de tres años. En caso de tributación individual, se prorrateará la deducción según los gastos justificados por cada contribuyente, sin que pueda superar conjuntamente la cantidad máxima de deducción.

La base de esta deducción estará constituida por las cantidades justificadas con factura y satisfechas mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que presten los servicios. En ningún caso darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

## Artículo 2.11.2 — deducción por gastos de guardería en municipios en riesgo de despoblamiento

11.2 Deducción por gastos de guardería. Si la vivienda habitual del contribuyente se encuentra situada en municipios afectados por riesgo de despoblamiento, se podrá deducir un 30 % en los gastos de guardería de los hijos o adoptados con un límite de 600 euros anuales por hijo menor de tres años.

Esta deducción es incompatible con la aplicación de la deducción por gastos de guardería prevista en el apartado 8 de este artículo.

## Modelado

El tope de 300 euros del apartado 8 (600 en el 11.2) es anual y **por hijo**, y el precepto manda
prorratear la deducción «según los gastos justificados por cada contribuyente, sin que pueda superar
conjuntamente la cantidad máxima de deducción». Por eso la entrada es una lista con un elemento por
hijo, cada uno con el gasto propio del contribuyente y el gasto total del mismo hijo entre todos los
contribuyentes con derecho: la parte del tope que corresponde a este contribuyente por un hijo es
`tope × gasto propio / gasto total del hijo`, y el mínimo contra el porcentaje legal se toma contra
ese tope ya prorrateado. Es la misma cuenta que resulta de prorratear el tope del conjunto
(`min(15 % × gasto total, 300) × gasto propio / gasto total`), porque ambos factores se componen en
`decimal`.

El tipo, el tope prorrateado y la suma de los hijos se arrastran en `decimal` y la conversión a
`money` es única, al final (ADR 003 §3.d.1); cada sumando lleva su suelo en cero (ADR 003 §4.1). El
divisor del prorrateo es el gasto total del hijo, que el llamador garantiza positivo (ADR 003 §4.4):
con el divisor a cero el término del reparto `300 / gasto total del hijo` diverge, el mínimo del
precepto se queda en el tipo y la deducción no se anula, porque la precondición del llamador se
documenta y no se enmascara con un resultado que la letra no concede (ADR 003 §4.4).

La `catala-metadata` congelada declara `rate_and_shared_cap` como un `decimal` del *scope*, es decir,
como un escalar. El único factor de la cadena que es común a todos los hijos es el tipo legal (15 % o
30 %), porque la parte del tope que corresponde a este contribuyente se calcula hijo a hijo sobre el
gasto total de ese hijo; ese escalar es lo que guarda la variable y la composición con el tope vive
en `deduction_amount`. La duda queda abierta en el cierre del ticket.

El llamador entrega la base ya acotada a las cantidades satisfechas por medios distintos del efectivo
—párrafo segundo del apartado 8 y párrafo cuarto del apartado 11— y, cuando el hijo cumple tres años
durante el ejercicio, ya prorrateada la parte del ejercicio en que es menor de tres años (Manual
2025). La edad no entra en el módulo: la lista solo lleva hijos con derecho a la deducción.

```catala
scope CantabriaChildcareDeduction:
  # Art. 2.8, párrafos primero y segundo, y ADR 003 §3.d.1: el 15 por 100 y el tope de 300 euros
  # por hijo se componen hijo a hijo en `decimal`, y la lista se suma también en `decimal`, con un
  # único redondeo al convertir a `money`.
  #   - «con un límite de 300 euros anuales por hijo»: el tope es por hijo, de modo que cada
  #     elemento de `children` lleva su gasto propio y el gasto total del mismo hijo entre todos
  #     los contribuyentes con derecho.
  #   - «se prorrateará la deducción según los gastos justificados por cada contribuyente, sin que
  #     pueda superar conjuntamente la cantidad máxima de deducción»: lo que se reparte es el tope,
  #     en proporción a lo satisfecho por cada uno, así que la parte del tope de este contribuyente
  #     por un hijo es `300 × gasto propio / gasto total del hijo` y el mínimo del precepto se toma
  #     contra ese tope ya prorrateado.
  #   - El divisor es el gasto total del hijo, que el llamador garantiza positivo (ADR 003 §4.4).
  #     Con el divisor a cero el cociente del reparto no existe y el mínimo del precepto se queda en
  #     el 15 por 100: el tope es una cota y una cota no puede convertir en cero una deducción que el
  #     párrafo primero concede sobre un gasto justificado. El suelo en cero de cada sumando cubre un
  #     gasto o un total negativo, que sí producen un importe negativo: una deducción en cuota no es
  #     negativa (ADR 003 §4.1).
  # Art. 2.8 y ADR 003 §3.e.2: la fracción del precepto es el 15 por 100, común a todos los hijos y
  # en [0, 1]. El tope compartido no cabe en un escalar del scope —lo que se reparte es el tope de
  # cada hijo, en proporción al gasto total de ese hijo, y por eso la entrada lleva un elemento por
  # hijo (sección de modelado)—, así que la composición con el tipo vive en el mínimo por hijo de
  # `deduction_amount`.
  definition rate_and_shared_cap equals 15%

  # Art. 2.8, párrafo primero: el mínimo entre el 15 por 100 de lo satisfecho y el tope de 300 euros
  # ya prorrateado, hijo a hijo, y la suma de los hijos en `decimal`. Con el gasto total del hijo a
  # `$0` el término del reparto no tiene cociente y el mínimo se queda en el 15 por 100, que es el
  # límite de `min(15 %; 300 / 0)` y la única regla positiva del precepto.
  definition deduction_amount equals
    Decimal.sum of
      (map each child among children to
         (Decimal.max of 0.0,
            (if child.total_deductible_expense_for_child = $0 then
               (rate_and_shared_cap * (decimal of child.deductible_expense))
             else
               (Decimal.min of
                  ((rate_and_shared_cap * (decimal of child.deductible_expense)),
                   ((300.00 * (decimal of child.deductible_expense))
                    / (decimal of child.total_deductible_expense_for_child)))))))

  # Art. 2.8 y ADR 003 §3.d.1: la suma ya está en `decimal`, así que la conversión a `money` es
  # única. El suelo en cero cubre un gasto fuera de dominio y garantiza que la deducción no reste de
  # la cuota (ADR 003 §4.1). Sin elementos en la lista la suma es cero sin una regla aparte.
  definition childcare_deduction equals
    $1.00 * (Decimal.max of 0.0, deduction_amount)
```

```catala
scope CantabriaDepopulationChildcareDeduction:
  # Art. 2.11.2 y ADR 003 §3.d.1: la misma composición del apartado 8 con el 30 por 100 y el tope de
  # 600 euros anuales por hijo, íntegramente en `decimal` —tipo, tope prorrateado en proporción a lo
  # satisfecho por cada contribuyente «sin que supere conjuntamente la cantidad máxima de deducción»
  # y suma de los hijos— con un único redondeo al convertir a `money`.
  #   - El caso de «matrimonio en gananciales que podrán deducirse al 50 por 100 cada uno» que recoge
  #     el contrato de la entrada no necesita una regla propia: si los dos cónyuges satisfacen la
  #     mitad del gasto del hijo, el cociente `gasto propio / gasto total del hijo` ya da 1/2 a cada
  #     uno y el tope se reparte por mitades.
  #   - El divisor positivo es precondición del llamador (ADR 003 §4.4). Con el divisor a cero el
  #     cociente del reparto no existe y el mínimo se queda en el 30 por 100, sin anular la
  #     deducción; cada sumando lleva además su suelo en cero para un gasto o un total negativo
  #     (ADR 003 §4.1).
  # Art. 2.11.2 y ADR 003 §3.e.2: la fracción del precepto es el 30 por 100, común a todos los hijos
  # y en [0, 1]. Como en el apartado 8, el tope compartido se aplica hijo a hijo, en el mínimo de
  # `deduction_amount`, porque la parte del tope de 600 euros que corresponde a este contribuyente
  # depende del gasto total de cada hijo.
  definition rate_and_shared_cap equals 30%

  # Art. 2.11.2: el mínimo entre el 30 por 100 de lo satisfecho y el tope de 600 euros ya prorrateado,
  # hijo a hijo, y la suma de los hijos en `decimal`. Como en el apartado 8, con el gasto total del
  # hijo a `$0` el término del reparto no tiene cociente y el mínimo se queda en el 30 por 100.
  definition deduction_amount equals
    Decimal.sum of
      (map each child among children to
         (Decimal.max of 0.0,
            (if child.total_deductible_expense_for_child = $0 then
               (rate_and_shared_cap * (decimal of child.deductible_expense))
             else
               (Decimal.min of
                  ((rate_and_shared_cap * (decimal of child.deductible_expense)),
                   ((600.00 * (decimal of child.deductible_expense))
                    / (decimal of child.total_deductible_expense_for_child)))))))

  # Art. 2.11.2: la deducción exige que «la vivienda habitual del contribuyente se encuentre situada
  # en municipios afectados por riesgo de despoblamiento»; fuera de esos municipios este apartado no
  # concede nada, sin negar el derecho del apartado 8, que es otro *scope* (AGENTS.md §1.2). Es la
  # regla general del scope y el derecho es la única `exception`, con condición positiva.
  label residence_not_in_depopulation_municipality
  definition depopulation_childcare_deduction equals $0

  # Art. 2.11.2 y ADR 003 §3.d.1: la cadena ya está en `decimal` y la conversión a `money` es única.
  # El suelo en cero garantiza que la deducción no reste de la cuota (ADR 003 §4.1).
  label depopulation_childcare_deduction_art_2_11_2
  exception residence_not_in_depopulation_municipality
  definition depopulation_childcare_deduction
  under condition residence_in_depopulation_municipality
  consequence equals $1.00 * (Decimal.max of 0.0, deduction_amount)
```
