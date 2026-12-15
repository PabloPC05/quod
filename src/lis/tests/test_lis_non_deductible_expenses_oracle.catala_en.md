> Using Lis_non_deductible_expenses

# Tests (Oracle) — W4-IS-03 Gastos no deducibles: relación del art. 15 de la LIS y límite de las indemnizaciones por extinción

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado y de
la `catala-metadata` congelada por el Planner, con la aritmética escrita al lado de cada caso. No
procede de ninguna ejecución y no se ha leído el módulo del Coder ni sus tests (`AGENTS.md` §2 y §5.2):
si un caso falla, el hallazgo es que el módulo o la spec congelada están mal, y se escala con el cierre
JSON del ticket sin ajustar el caso.

Texto fijado (el único admisible):

- `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (BOE-A-2014-12328, commit
  `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`) — art. 15 completo en las líneas 668-736, con el
  párrafo del 1 por ciento de la letra e) en la línea 688 y la letra i) con sus números 1.º y 2.º en
  las líneas 698-706; art. 11.3.1.º en la línea 406.
- `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764, commit
  `688dc2066620c95c604b1d2673bcc8e1b8c5386b`) — art. 17.2.e) LIRPF, citado solo por la remisión de la
  letra i) del art. 15.

Interfaz que se prueba: la `catala-metadata` congelada en `docs/wave4_backlog/sociedades.json`,
huella `f936598d7af2e7cf15611dca89021ebcf9b2f98f1c73c232b9e8759b2ab36968`, con los *scopes*
`LisNonDeductibleExpenses` (entradas `expenses` y `net_turnover_amount`; salidas
`deductible_expenses` y `non_deductible_expenses`) y `LisSeverancePaymentDeduction` (entradas
`severance_payment_for_each_recipient` y `mandatory_employment_statute_amount`; salidas
`deductible_severance_payments` y `non_deductible_severance_payments`).

La huella es la recongelada por `docs/ADR/028-arbitraje-ss-pf-is.md`, cuyas dos decisiones para
este ticket se aplican aquí al pie de la letra: §7.1 saca la letra i) de la enumeración
`LisNonDeductibleExpenseClass` —se modela entera en `LisSeverancePaymentDeduction` y
`LisNonDeductibleExpenses` no la recibe— y §7.2 fija la lectura de la letra l): la disminución es
deducible **hasta el importe integrado** con carácter previo en la base imponible. El límite del 1
por ciento de la letra e) no se toca (§7.3).

Clases de entrada del ticket: `empty_and_singleton_list` y `negative_money` (§6, §7 y §8).

## 0. Texto fijado (cita literal de los pasajes que resuelven los casos)

### Artículo 15 — `sources/lis_27_2014/2026/BOE-A-2014-12328.md:668-736`

```text
###### Artículo 15. Gastos no deducibles.

No tendrán la consideración de gastos fiscalmente deducibles:

a) Los que representen una retribución de los fondos propios.

A los efectos de lo previsto en esta Ley, tendrá la consideración de retribución de fondos propios, la correspondiente a los valores representativos del capital o de los fondos propios de entidades, con independencia de su consideración contable.

Asimismo, tendrán la consideración de retribución de fondos propios la correspondiente a los préstamos participativos otorgados por entidades que formen parte del mismo grupo de sociedades según los criterios establecidos en el artículo 42 del Código de Comercio, con independencia de la residencia y de la obligación de formular cuentas anuales consolidadas.

b) Los derivados de la contabilización del Impuesto sobre Sociedades y del Impuesto Complementario. No tendrán la consideración de ingresos los procedentes de dicha contabilización.

c) Las multas y sanciones penales y administrativas, los recargos del período ejecutivo y el recargo por declaración extemporánea sin requerimiento previo.

d) Las pérdidas del juego.

e) Los donativos y liberalidades.

No se entenderán comprendidos en esta letra e) los gastos por atenciones a clientes o proveedores ni los que con arreglo a los usos y costumbres se efectúen con respecto al personal de la empresa ni los realizados para promocionar, directa o indirectamente, la venta de bienes y prestación de servicios, ni los que se hallen correlacionados con los ingresos.

No obstante, los gastos por atenciones a clientes o proveedores serán deducibles con el límite del 1 por ciento del importe neto de la cifra de negocios del período impositivo.

Tampoco se entenderán comprendidos en esta letra e) las retribuciones a los administradores por el desempeño de funciones de alta dirección, u otras funciones derivadas de un contrato de carácter laboral con la entidad.

f) Los gastos de actuaciones contrarias al ordenamiento jurídico.

g) Los gastos de servicios correspondientes a operaciones realizadas, directa o indirectamente, con personas o entidades residentes en países o territorios calificados como paraísos fiscales, o que se paguen a través de personas o entidades residentes en estos, excepto que el contribuyente pruebe que el gasto devengado responde a una operación o transacción efectivamente realizada.

Las normas sobre transparencia fiscal internacional no se aplicarán en relación con las rentas correspondientes a los gastos calificados como fiscalmente no deducibles.

h) Los gastos financieros devengados en el período impositivo, derivados de deudas con entidades del grupo según los criterios establecidos en el artículo 42 del Código de Comercio, con independencia de la residencia y de la obligación de formular cuentas anuales consolidadas, destinadas a la adquisición, a otras entidades del grupo, de participaciones en el capital o fondos propios de cualquier tipo de entidades, o a la realización de aportaciones en el capital o fondos propios de otras entidades del grupo, salvo que el contribuyente acredite que existen motivos económicos válidos para la realización de dichas operaciones.

i) Los gastos derivados de la extinción de la relación laboral, común o especial, o de la relación mercantil a que se refiere el artículo 17.2.e) de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, o de ambas, aun cuando se satisfagan en varios períodos impositivos, que excedan, para cada perceptor, del mayor de los siguientes importes:

1.º 1 millón de euros.

2.º El importe establecido con carácter obligatorio en el Estatuto de los Trabajadores, en su normativa de desarrollo o, en su caso, en la normativa reguladora de la ejecución de sentencias, sin que pueda considerarse como tal la establecida en virtud de convenio, pacto o contrato. No obstante, en los supuestos de despidos colectivos realizados de conformidad con lo dispuesto en el artículo 51 del Estatuto de los Trabajadores, o producidos por las causas previstas en la letra c) del artículo 52 del citado Estatuto, siempre que, en ambos casos, se deban a causas económicas, técnicas, organizativas, de producción o por fuerza mayor, será el importe establecido con carácter obligatorio en el mencionado Estatuto para el despido improcedente.

A estos efectos, se computarán las cantidades satisfechas por otras entidades que formen parte de un mismo grupo de sociedades en las que concurran las circunstancias previstas en el artículo 42 del Código de Comercio, con independencia de su residencia y de la obligación de formular cuentas anuales consolidadas.

j) **(Derogada)**

k) Las pérdidas por deterioro de los valores representativos de la participación en el capital o en los fondos propios de entidades respecto de la que se de alguna de las siguientes circunstancias:

1.º que, en el período impositivo en que se registre el deterioro, se cumplan los requisitos establecidos en el artículo 21 de esta Ley, o

2.º que, en caso de participación en el capital o en los fondos propios de entidades no residentes en territorio español, en dicho período impositivo no se cumpla el requisito establecido en la letra b) del apartado 1 del artículo 21 de esta Ley.

l) Las disminuciones de valor originadas por aplicación del criterio del valor razonable correspondientes a valores representativos de las participaciones en el capital o en los fondos propios de entidades a que se refiere la letra anterior, que se imputen en la cuenta de pérdidas y ganancias, salvo que, con carácter previo, se haya integrado en la base imponible, en su caso, un incremento de valor correspondiente a valores homogéneos del mismo importe.

m) La deuda tributaria del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, modalidad Actos Jurídicos Documentados, documentos notariales, en los supuestos a que se refiere el párrafo segundo del artículo 29 del Texto refundido de la Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, aprobado por el Real Decreto Legislativo 1/1993, de 24 de septiembre.

n) Los que sean objeto de la deducción establecida en el artículo 38 bis de esta ley, incluidos los correspondientes a la amortización de los activos cuya inversión haya generado el derecho a la mencionada deducción.
```

Notas de consolidación del BOE sobre el art. 15, copiadas sin el `>` inicial porque en un
`.catala_en.md` un `>` inicial es directiva de módulo (las reproduce el extracto fijado del ticket):

```text
<small>Se modifica la letra b), con efectos para los períodos impositivos iniciados a partir de 1 de enero de 2024, por la disposición final 8.1 de la Ley 7/2024, de 20 de diciembre. [Ref. BOE-A-2024-26694#df-8](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-26694)</small>

<small>Se deroga la letra j) por la disposición derogatoria única.1 de la Ley 5/2022, de 9 de marzo. [Ref. BOE-A-2022-3712#dd](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-3712)</small>

<small>Téngase en cuenta que esta letra ya fue derogada por el Real Decreto-ley 4/2021, de 9 de marzo.</small>

<small>Se deroga la letra j) por la disposición derogatoria única del Real Decreto-ley 4/2021, de 9 de marzo. [Ref. BOE-A-2021-3697#dd](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-3697)</small>

<small>Esta derogación tendrá efectos para los períodos impositivos que se inicien a partir del 1 de enero de 2020 y que no hayan concluido a la entrada en vigor del citado Real Decreto-ley.</small>

<small>Se añade la letra n) por la disposición final 6.2 del Real Decreto-ley 26/2020, de 7 de julio, con efectos para los períodos impositivos que se inicien a partir de 1 de enero de 2020 que no hayan concluido a la entrada en vigor de este real decreto-ley. [Ref. BOE-A-2020-7432#df-6](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-7432)</small>

<small>Se añade la letra m) por la disposición final 1 del Real Decreto-ley 17/2018, de 8 de noviembre, con efectos para los períodos impositivos que se inicien a partir de su entrada en vigor. [Ref. BOE-A-2018-15344](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-15344)</small>

<small>Se añaden las letras k) y l), con efectos para los periodos impositivos que se inicien a partir del 1 de enero de 2017, por el art. 3.2.3 del Real Decreto-ley 3/2016, de 2 de diciembre [Ref. BOE-A-2016-11475#a3](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-11475).</small>
```

## 1. Cómo se deducen los valores esperados

1. **La enumeración congelada es cerrada y tiene doce constructores**, que se corresponden con las
   letras a) a n) del art. 15 sin la letra j), derogada, y sin la letra i), que no es una clase de
   gasto sino un límite por perceptor y vive en `LisSeverancePaymentDeduction` (ADR 028 §7.1):
   `OwnFundsRemuneration` (a), `CorporateIncomeTaxAccounting` (b), `FinesAndPenalties` (c),
   `GamblingLosses` (d), `GiftsAndLiberalities` (e), `ActsContraryToLegalOrder` (f),
   `TaxHavenServices` (g), `IntragroupAcquisitionFinancingExpenses` (h), `EquityImpairmentLosses`
   (k), `FairValueDecreases` (l), `DocumentedLegalActsDuty` (m) y `Article38BisDeductedExpenses`
   (n). Cada letra es una regla de todo o nada, salvo e), g), h) y l), que el texto abre con una
   excepción; la letra i) se prueba aparte, en §8.
2. **El reparto de cada gasto es el del precepto**: lo que la letra declara deducible suma a
   `deductible_expenses` y lo que declara no deducible suma a `non_deductible_expenses`. Por
   construcción, `deductible_expenses + non_deductible_expenses = suma de los `expense_amount`` en
   todos los casos que se asertan, y cada caso deja el cálculo a la vista.
3. **No hay escala ni cuota íntegra en este ticket.** El art. 15 es una relación de gastos y el
   único umbral porcentual es el 1 por ciento de la cifra de negocios del párrafo 3 de la letra e);
   no hay tramos, de modo que la comprobación de la columna «cuota íntegra» del BOE (ADR 003 §1.2)
   es vacía y se deja razonada aquí para que el Auditor no la eche en falta. Lo que sí tiene tramos
   es el umbral del art. 15.i), que se prueba en sus dos lados en §8.
4. **No hay cadena de `label`/`exception` en la spec congelada**: las excepciones de las letras e),
   g), h) y l) entran como hechos del ítem (`is_customary_personnel_expense`,
   `effective_transaction_proven`, `valid_economic_reasons_proven`, `prior_increase_in_taxable_base`)
   y no como condiciones negativas. La única prevalencia que el texto legal ordena —la letra a)
   sobre el párrafo 4 de la letra e)— se prueba en §3.
5. **Los `internal` no son asertables.** `customer_entertainment_limit`,
   `customer_entertainment_deductible_amount`, `deductible_amount_by_item` y
   `deductible_threshold_per_recipient` no son salidas declaradas del *scope* y un test de Catala no
   puede asertarlos ni definirlos; por eso el límite del 1 por ciento, el del millón y el del
   Estatuto se fijan por la salida, con el producto o el máximo escrito al lado.
6. **El suelo `$0` no alcanza a un gasto de la base ni a sus componentes.** El suelo de ADR 003
   §4.1 es el de la deducción **en cuota** y el de cada sumando de esa deducción, y no se extiende a
   una base, a un gasto ni a un sumando suyo (ADR 023 §2.2 y la tabla de ADR 028 §0.2): el importe
   de un gasto **conserva su signo y se ve**. La clase de entrada `negative_money` es obligatoria en
   este ticket, así que un importe negativo es un dato en dominio y no un supuesto fuera de la ley.
   El reparto de cada ítem es el del precepto —`deducible` = lo que la letra declara deducible y
   `no deducible = importe − deducible`—, de modo que las dos salidas suman siempre el importe
   entregado. El `$0.00` que aparece en los casos corregidos como deducible **no es un suelo**: es
   la calificación de la letra, que declara el gasto no deducible en su totalidad.
7. **Redondeo único** (ADR 003 §3.d): el único producto del ticket es el 1 por ciento de la cifra de
   negocios, que se lleva en `decimal` (nunca `money × money`) y se convierte a `money` una sola vez,
   al céntimo más próximo y mitad al alza (§3, casos del límite no exacto). La suma de los
   deducibles es una suma exacta de `money`.

## 2. Las doce clases de la enumeración (art. 15, letras a) a n), sin la j) derogada ni la i))

Un caso por constructor, con un gasto cada uno y ningún hecho que abra una excepción. La cifra de
negocios es siempre `$100,000.00` para que el límite del 1 por ciento sea `$1,000.00` y no interfiera.
La letra i) no tiene caso aquí porque no está en la enumeración: `LisNonDeductibleExpenses` no la
recibe (ADR 028 §7.1) y su límite por perceptor se prueba en `LisSeverancePaymentDeduction` (§8).


```catala
#[test]
declaration scope Test_Oracle_W4IS03_Class_OwnFundsRemuneration:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Class_OwnFundsRemuneration:
  # Art. 15.a): «Los que representen una retribución de los fondos propios».
  # Ningún hecho del ítem abre una excepción: el gasto es no deducible en su totalidad.
  # $10,000.00 no deducible; el deducible es $0.00 por calificación, no por suelo.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $10,000.00
        -- expense_class: OwnFundsRemuneration
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Class_CorporateIncomeTaxAccounting:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Class_CorporateIncomeTaxAccounting:
  # Art. 15.b): «Los derivados de la contabilización del Impuesto sobre Sociedades».
  # Ningún hecho del ítem abre una excepción: el gasto es no deducible en su totalidad.
  # $25,000.00 no deducible; el deducible es $0.00 por calificación, no por suelo.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $25,000.00
        -- expense_class: CorporateIncomeTaxAccounting
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $25,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Class_FinesAndPenalties:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Class_FinesAndPenalties:
  # Art. 15.c): «Las multas y sanciones penales y administrativas».
  # Ningún hecho del ítem abre una excepción: el gasto es no deducible en su totalidad.
  # $1,500.00 no deducible; el deducible es $0.00 por calificación, no por suelo.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $1,500.00
        -- expense_class: FinesAndPenalties
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Class_GamblingLosses:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Class_GamblingLosses:
  # Art. 15.d): «Las pérdidas del juego».
  # Ningún hecho del ítem abre una excepción: el gasto es no deducible en su totalidad.
  # $750.00 no deducible; el deducible es $0.00 por calificación, no por suelo.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $750.00
        -- expense_class: GamblingLosses
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Class_GiftsAndLiberalities:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Class_GiftsAndLiberalities:
  # Art. 15.e): «Los donativos y liberalidades», sin ninguno de los hechos de los párrafos 2 y 4.
  # Ningún hecho del ítem abre una excepción: el gasto es no deducible en su totalidad.
  # $2,000.00 no deducible; el deducible es $0.00 por calificación, no por suelo.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $2,000.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Class_ActsContraryToLegalOrder:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Class_ActsContraryToLegalOrder:
  # Art. 15.f): «Los gastos de actuaciones contrarias al ordenamiento jurídico».
  # Ningún hecho del ítem abre una excepción: el gasto es no deducible en su totalidad.
  # $3,300.00 no deducible; el deducible es $0.00 por calificación, no por suelo.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $3,300.00
        -- expense_class: ActsContraryToLegalOrder
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $3,300.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Class_TaxHavenServices:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Class_TaxHavenServices:
  # Art. 15.g): servicios con residentes en paraísos fiscales sin probar la operación efectiva.
  # Ningún hecho del ítem abre una excepción: el gasto es no deducible en su totalidad.
  # $4,400.00 no deducible; el deducible es $0.00 por calificación, no por suelo.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $4,400.00
        -- expense_class: TaxHavenServices
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $4,400.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Class_IntragroupAcquisitionFinancingExpenses:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Class_IntragroupAcquisitionFinancingExpenses:
  # Art. 15.h): gastos financieros intragrupo de adquisición, sin acreditar motivos económicos.
  # Ningún hecho del ítem abre una excepción: el gasto es no deducible en su totalidad.
  # $5,500.00 no deducible; el deducible es $0.00 por calificación, no por suelo.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $5,500.00
        -- expense_class: IntragroupAcquisitionFinancingExpenses
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $5,500.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Class_EquityImpairmentLosses:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Class_EquityImpairmentLosses:
  # Art. 15.k): «Las pérdidas por deterioro de los valores representativos de la participación».
  # Ningún hecho del ítem abre una excepción: el gasto es no deducible en su totalidad.
  # $6,600.00 no deducible; el deducible es $0.00 por calificación, no por suelo.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $6,600.00
        -- expense_class: EquityImpairmentLosses
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $6,600.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Class_FairValueDecreases:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Class_FairValueDecreases:
  # Art. 15.l): disminución de valor razonable sin incremento previo integrado en la base.
  # Ningún hecho del ítem abre una excepción: el gasto es no deducible en su totalidad.
  # $7,700.00 no deducible; el deducible es $0.00 por calificación, no por suelo.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $7,700.00
        -- expense_class: FairValueDecreases
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $7,700.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Class_DocumentedLegalActsDuty:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Class_DocumentedLegalActsDuty:
  # Art. 15.m): deuda tributaria del ITPAJD, modalidad Actos Jurídicos Documentados.
  # Ningún hecho del ítem abre una excepción: el gasto es no deducible en su totalidad.
  # $8,800.00 no deducible; el deducible es $0.00 por calificación, no por suelo.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $8,800.00
        -- expense_class: DocumentedLegalActsDuty
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $8,800.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Class_Article38BisDeductedExpenses:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Class_Article38BisDeductedExpenses:
  # Art. 15.n): gastos objeto de la deducción del art. 38 bis.
  # Ningún hecho del ítem abre una excepción: el gasto es no deducible en su totalidad.
  # $9,900.00 no deducible; el deducible es $0.00 por calificación, no por suelo.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $9,900.00
        -- expense_class: Article38BisDeductedExpenses
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $9,900.00
```

## 3. Art. 15.e): donativos y liberalidades, sus excepciones y el límite del 1 por ciento

El párrafo 2 enumera los gastos que «no se entenderán comprendidos» en la letra —los usos y
costumbres con el personal, los de promoción de ventas y los correlacionados con los ingresos, que
son deducibles enteros— y el
párrafo 3 añade, para las atenciones a clientes o proveedores, un límite del 1 por ciento del
importe neto de la cifra de negocios. El párrafo 4 saca de la letra las retribuciones de alta
dirección. Todos esos hechos son campos de `LisExpenseItem` y la cifra de negocios es la
entrada `net_turnover_amount`; el límite es del conjunto del período, no de cada factura.

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Gifts_Customary_Personnel_Expense:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Gifts_Customary_Personnel_Expense:
  # Art. 15.e) párrafo 2: «ni los que con arreglo a los usos y costumbres se efectúen con respecto
  # al personal de la empresa» no se entienden comprendidos en la letra e): $500.00 deducibles
  # íntegros y nada no deducible.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $500.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: true
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $500.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Gifts_Sales_Promotion:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Gifts_Sales_Promotion:
  # Art. 15.e) párrafo 2: «ni los realizados para promocionar, directa o indirectamente, la venta
  # de bienes y prestación de servicios»: $750.00 deducibles, $0.00 no deducibles.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $750.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: true
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $750.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Gifts_Correlated_With_Income:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Gifts_Correlated_With_Income:
  # Art. 15.e) párrafo 2: «ni los que se hallen correlacionados con los ingresos»:
  # $1,234.56 deducibles íntegros, sin pasar por el límite del 1 por ciento.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $1,234.56
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: true
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,234.56
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Gifts_High_Management_Director_Remuneration:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Gifts_High_Management_Director_Remuneration:
  # Art. 15.e) párrafo 4: «Tampoco se entenderán comprendidos en esta letra e) las retribuciones a
  # los administradores por el desempeño de funciones de alta dirección»: $80,000.00 deducibles.
  # ADR 020 §7: la calificación la decide el llamador con el hecho y la clase; aquí la clase es e).
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $80,000.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: true
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $80,000.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Entertainment_Limit_Minus_0_01:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Entertainment_Limit_Minus_0_01:
  # Art. 15.e) párrafo 3: «serán deducibles con el límite del 1 por ciento del importe neto de la
  # cifra de negocios del período impositivo». Cifra de negocios $100,000.00 -> límite 1 % =
  # $1,000.00 exactos. Atención a clientes de $999.99 (límite - 0,01): deducible $999.99, nada
  # queda fuera del límite.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $999.99
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $999.99
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Entertainment_Limit_Exactly:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Entertainment_Limit_Exactly:
  # Cifra de negocios $100,000.00 -> límite $1,000.00. Atención de $1,000.00, justo el límite:
  # deducible $1,000.00 y $0.00 no deducible (el límite es del tramo inferior: el gasto igual al
  # límite cabe entero).
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $1,000.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,000.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Entertainment_Limit_Plus_0_01:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Entertainment_Limit_Plus_0_01:
  # Cifra de negocios $100,000.00 -> límite $1,000.00. Atención de $1,000.01 (límite + 0,01):
  # deducible $1,000.00 y el céntimo que excede, $0.01, no deducible.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $1,000.01
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,000.00
  assertion result.non_deductible_expenses = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Entertainment_One_Cent_Below_Zero_Floor:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Entertainment_One_Cent_Below_Zero_Floor:
  # Frontera de $0: atención de $0.01 con límite $1,000.00 -> deducible $0.01, no deducible $0.00.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $0.01
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.01
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Entertainment_Zero_Amount:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Entertainment_Zero_Amount:
  # Frontera de $0: atención de $0.00 -> deducible $0.00 y no deducible $0.00.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $0.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Entertainment_Far_Above_The_Limit:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Entertainment_Far_Above_The_Limit:
  # Cifra de negocios $100,000.00 -> límite $1,000.00. Atención de $5,000.00: deducible $1,000.00
  # (el límite) y $4,000.00 no deducibles (5.000,00 - 1.000,00).
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $5,000.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,000.00
  assertion result.non_deductible_expenses = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Entertainment_Two_Items_Share_One_Limit:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Entertainment_Two_Items_Share_One_Limit:
  # El límite es del conjunto del período (párrafo 3: «los gastos por atenciones ... serán deducibles
  # con el límite del 1 por ciento»), no de cada factura. Dos atenciones de $800.00 con límite
  # $1,000.00: deducible $1,000.00 y $600.00 no deducibles (1.600,00 - 1.000,00).
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $800.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 };
       Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $800.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,000.00
  assertion result.non_deductible_expenses = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Entertainment_Zero_Turnover_Gives_Zero_Limit:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Entertainment_Zero_Turnover_Gives_Zero_Limit:
  # Cifra de negocios $0.00 -> límite 1 % = $0.00: la atención de $1,000.00 no es deducible en nada.
  # El 1 por ciento se calcula sobre una cifra de negocios nula sin dividir por cero.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $1,000.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $0.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Entertainment_Limit_Rounded_Half_Up:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Entertainment_Limit_Rounded_Half_Up:
  # Redondeo único al céntimo más próximo, mitad al alza (ADR 003 §3.d): cifra de negocios
  # $12,345.50 -> 1 % = 123,4550 -> límite $123.46 (123,4550 redondeado al alza en el medio
  # céntimo; truncar daría $123.45). Atención de $1,000.00: deducible $123.46 y $876.54 no
  # deducibles (1.000,00 - 123,46).
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $1,000.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $12,345.50
  assertion result.deductible_expenses = $123.46
  assertion result.non_deductible_expenses = $876.54
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Entertainment_Limit_From_An_Uneven_Turnover:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Entertainment_Limit_From_An_Uneven_Turnover:
  # Cifra de negocios $123,456.78 -> 1 % = 1.234,5678 -> límite $1,234.57. Atención de $2,000.00:
  # deducible $1,234.57 y $765.43 no deducibles (2.000,00 - 1.234,57).
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $2,000.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $123,456.78
  assertion result.deductible_expenses = $1,234.57
  assertion result.non_deductible_expenses = $765.43
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Own_Funds_Remuneration_Is_Not_Rescued_By_The_Director_Flag:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Own_Funds_Remuneration_Is_Not_Rescued_By_The_Director_Flag:
  # Art. 15.a) frente al párrafo 4 de la letra e): la retribución de fondos propios no es deducible
  # «con independencia de su consideración contable», y el párrafo 4 solo exceptúa de la letra e)
  # las funciones de alta dirección. Clase a) con el hecho de alta dirección a true: sigue no
  # deducible (ADR 020 §7: la alta dirección no rescata una retribución de fondos propios).
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $90,000.00
        -- expense_class: OwnFundsRemuneration
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: true
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $90,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Mixed_Period_Sums_Per_Item:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Mixed_Period_Sums_Per_Item:
  # Un período con tres gastos heterogéneos: multa $300.00 (no deducible entera), atención a un
  # cliente $1,500.00 (límite $1,000.00 -> $1,000.00 dentro y $500.00 fuera) y un gasto
  # correlacionado con los ingresos $200.00 (deducible entero). Deducible 1.000,00 + 200,00 =
  # $1,200.00; no deducible 300,00 + 500,00 = $800.00; la suma 1.200,00 + 800,00 = 2.000,00.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $300.00
        -- expense_class: FinesAndPenalties
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 };
       Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $1,500.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 };
       Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $200.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: true
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,200.00
  assertion result.non_deductible_expenses = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Entertainment_Mixed_Signs_Below_The_Aggregate_Limit:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Entertainment_Mixed_Signs_Below_The_Aggregate_Limit:
  # El párrafo 3 de la letra e) topa «los gastos por atenciones a clientes o proveedores», es decir
  # la suma de la partida, y no cada factura por separado. Cifra de negocios $100,000.00 -> límite
  # $1,000.00. Dos atenciones, una positiva de $1,400.00 y una negativa de -$500.00 (la reversión de
  # una atención del período): suma = 1.400,00 - 500,00 = $900.00, que cabe entera bajo el límite,
  # así que deducible $900.00 y no deducible 900,00 - 900,00 = $0.00. Si el tope se aplicara por
  # partida saldría deducible 1.000,00 - 500,00 = $500.00 y no deducible $400.00, que es lo que este
  # caso descarta. Conservación: 900,00 + 0,00 = 900,00.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $1,400.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 };
       Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: -$500.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $900.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Entertainment_Mixed_Signs_Above_The_Aggregate_Limit:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Entertainment_Mixed_Signs_Above_The_Aggregate_Limit:
  # Mismo límite de $1,000.00 (cifra de negocios $100,000.00) con la suma por encima: atención de
  # $1,500.00 y reversión de -$300.00 -> suma = 1.500,00 - 300,00 = $1,200.00. El tope recae sobre
  # la suma: deducible $1,000.00 y no deducible 1.200,00 - 1.000,00 = $200.00. Por partida saldría
  # deducible 1.000,00 - 300,00 = $700.00 y no deducible $500.00, que es la lectura descartada.
  # Conservación: 1.000,00 + 200,00 = 1.200,00.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $1,500.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 };
       Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: -$300.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,000.00
  assertion result.non_deductible_expenses = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Gifts_Entertainment_And_Correlated_Both_True:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Gifts_Entertainment_And_Correlated_Both_True:
  # Art. 15.e) párrafos 2 y 3 a la vez: la atención a clientes no está comprendida en la letra e) y
  # además se halla correlacionada con los ingresos. Las dos lecturas caben —excepción plena del
  # párrafo 2 o límite del 1 por ciento del párrafo 3— y la spec congelada no fija precedencia; el
  # caso deja la entrada montada y no aserta, porque elegir sería inventar la regla (duda del cierre).
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $1,500.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: true
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
```

## 4. Art. 15.g) y 15.h): las dos excepciones de prueba

«excepto que el contribuyente pruebe que el gasto devengado responde a una operación o
transacción efectivamente realizada» (letra g) y «salvo que el contribuyente acredite que
existen motivos económicos válidos» (letra h) son hechos del llamador (ADR 011 §3), no
cálculo: el módulo no valora la prueba, solo la recibe. Cada hecho vale para su letra y para
ninguna otra.

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Tax_Haven_Effective_Transaction_Proven:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Tax_Haven_Effective_Transaction_Proven:
  # Art. 15.g): la no deducibilidad cede «excepto que el contribuyente pruebe que el gasto devengado
  # responde a una operación o transacción efectivamente realizada»: $3,000.00 deducibles enteros.
  # La prueba es un hecho del llamador (ADR 011 §3); el módulo no la valora.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $3,000.00
        -- expense_class: TaxHavenServices
        -- effective_transaction_proven: true
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $3,000.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Tax_Haven_Effective_Transaction_Not_Proven:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Tax_Haven_Effective_Transaction_Not_Proven:
  # Art. 15.g) sin prueba: el céntimo de la frontera de $0, $0.01, es no deducible en su totalidad.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $0.01
        -- expense_class: TaxHavenServices
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Tax_Haven_Negative_Amount_With_The_Proof:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Tax_Haven_Negative_Amount_With_The_Proof:
  # Reversión con la prueba de la letra g): -$2,500.00 de servicios a través de un paraíso fiscal
  # con «effective_transaction_proven» a true. La no deducibilidad cede y el gasto queda deducible
  # entero con su signo (ADR 023 §2 y ADR 028 §0.2: la deducción de un gasto no se acota en $0.00):
  # deducible -$2,500.00 y no deducible -2.500,00 - (-2.500,00) = $0.00. Conservación:
  # -2.500,00 + 0,00 = -2.500,00, el importe entregado.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: -$2,500.00
        -- expense_class: TaxHavenServices
        -- effective_transaction_proven: true
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = -$2,500.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Intragroup_Financing_Valid_Economic_Reasons_Proven:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Intragroup_Financing_Valid_Economic_Reasons_Proven:
  # Art. 15.h): «salvo que el contribuyente acredite que existen motivos económicos válidos para la
  # realización de dichas operaciones»: $45,678.90 deducibles enteros.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $45,678.90
        -- expense_class: IntragroupAcquisitionFinancingExpenses
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: true
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $45,678.90
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Intragroup_Financing_Valid_Economic_Reasons_Not_Proven:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Intragroup_Financing_Valid_Economic_Reasons_Not_Proven:
  # Art. 15.h) sin acreditación de motivos económicos válidos: $45,678.90 no deducibles.
  # El deducible es $0.00 porque la letra declara el gasto no deducible en su totalidad, no por un
  # suelo aplicado al gasto (ADR 023 §2).
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $45,678.90
        -- expense_class: IntragroupAcquisitionFinancingExpenses
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $45,678.90
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Intragroup_Negative_Amount_With_Valid_Economic_Reasons:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Intragroup_Negative_Amount_With_Valid_Economic_Reasons:
  # Reversión con motivos económicos válidos de la letra h): -$7,500.00 de gastos financieros
  # intragrupo con «valid_economic_reasons_proven» a true. La excepción de la letra h) deja el gasto
  # deducible entero y el signo se conserva (ADR 023 §2 y ADR 028 §0.2): deducible -$7,500.00 y no
  # deducible -7.500,00 - (-7.500,00) = $0.00. Conservación: -7.500,00 + 0,00 = -7.500,00.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: -$7,500.00
        -- expense_class: IntragroupAcquisitionFinancingExpenses
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: true
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = -$7,500.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Proof_Flags_Do_Not_Cross_Classes:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Proof_Flags_Do_Not_Cross_Classes:
  # Los dos hechos de prueba son de su letra y de ninguna otra: una multa con las dos pruebas a true
  # sigue siendo no deducible por el art. 15.c). Multa $2,000.00 con effective_transaction_proven y
  # valid_economic_reasons_proven: deducible $0.00 y $2,000.00 no deducibles.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $2,000.00
        -- expense_class: FinesAndPenalties
        -- effective_transaction_proven: true
        -- valid_economic_reasons_proven: true
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $2,000.00
```

## 5. Art. 15.l): disminuciones de valor razonable e incremento previo

La letra l) exceptúa la no deducibilidad cuando con carácter previo se integró en la base
imponible un incremento de valor «correspondiente a valores homogéneos del mismo importe». La
lectura que fija `docs/ADR/028-arbitraje-ss-pf-is.md` §7.2 es la del importe integrado como techo:
la disminución es deducible **hasta** `prior_increase_in_taxable_base` y el exceso sigue no
deducible, que es el contrato escrito al lado del campo en la `catala-metadata` congelada. Con
incremento previo nulo o mayor que la disminución las dos lecturas coinciden, de modo que la
frontera del importe integrado se prueba en `$0.00`, en `$0.01` y con el importe superado por la
disminución.

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Fair_Value_No_Prior_Increase:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Fair_Value_No_Prior_Increase:
  # Art. 15.l): la disminución de valor razonable es no deducible «salvo que, con carácter previo,
  # se haya integrado en la base imponible ... un incremento de valor correspondiente a valores
  # homogéneos del mismo importe». Sin incremento previo ($0.00): $5,000.00 no deducibles.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $5,000.00
        -- expense_class: FairValueDecreases
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Fair_Value_Prior_Increase_Equals_The_Decrease:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Fair_Value_Prior_Increase_Equals_The_Decrease:
  # Art. 15.l) con un incremento previo del mismo importe: $5,000.00 integrados antes y $5,000.00 de
  # disminución -> deducible $5,000.00 y $0.00 no deducible.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $5,000.00
        -- expense_class: FairValueDecreases
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $5,000.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $5,000.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Fair_Value_Prior_Increase_Above_The_Decrease:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Fair_Value_Prior_Increase_Above_The_Decrease:
  # Art. 15.l) con incremento previo superior ($7,500.00) a la disminución ($5,000.00): la
  # disminución cabe entera en lo ya integrado -> deducible $5,000.00, no deducible $0.00.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $5,000.00
        -- expense_class: FairValueDecreases
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $7,500.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $5,000.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Fair_Value_Only_One_Cent_Of_Prior_Increase:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Fair_Value_Only_One_Cent_Of_Prior_Increase:
  # Frontera de $0 del incremento previo: $0.01 integrado antes con una disminución de $5,000.00.
  # «Deducción hasta el importe integrado» (ADR 028 §7.2): deducible $0.01 y no deducible
  # 5.000,00 - 0,01 = $4,999.99.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $5,000.00
        -- expense_class: FairValueDecreases
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.01 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.01
  assertion result.non_deductible_expenses = $4,999.99
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Fair_Value_Prior_Increase_Covers_Only_Its_Amount:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Fair_Value_Prior_Increase_Covers_Only_Its_Amount:
  # Cálculo a mano del arbitraje (ADR 028 §7.2): «deducir hasta el importe integrado». Disminución
  # de valor razonable de $500.00 con $200.00 integrados con carácter previo en la base imponible:
  # deducible $200.00 y no deducible 500,00 - 200,00 = $300.00. El exceso sobre lo integrado sigue
  # el régimen general de la letra l) y se queda fuera de la deducción.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $500.00
        -- expense_class: FairValueDecreases
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $200.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $200.00
  assertion result.non_deductible_expenses = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Fair_Value_Reversal_Conserves_The_Amount:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Fair_Value_Reversal_Conserves_The_Amount:
  # Reversión de una disminución de valor razonable: -$800.00 con $500.00 integrados con carácter
  # previo en la base imponible. De este caso solo se aserta la conservación, que es lo que ADR 023
  # §2.1 fija con independencia de la clase: deducible + no deducible = -800,00 + 0,00 (o el reparto
  # que resulte), es decir, el importe entregado. El reparto deducible/no deducible de una reversión
  # no se aserta porque está abierto: la fórmula de ADR 028 §7.2 (mínimo del mayor de cero de la
  # disminución y del mayor de cero del incremento previo) se escribió para disminuciones positivas
  # y su acotación en $0.00 choca con la regla de ADR 028 §0.2 sobre un gasto negativo. Queda como
  # duda del cierre (§10), no como caso ajustado.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: -$800.00
        -- expense_class: FairValueDecreases
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $500.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion (result.deductible_expenses + result.non_deductible_expenses) = -$800.00
```

## 6. Los dos extremos de la lista de gastos (empty_and_singleton_list)

La entrada `expenses` es una `list of LisExpenseItem`: los dos extremos del recorrido son la
lista vacía y la de un solo elemento.

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Expenses_Empty_List:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Expenses_Empty_List:
  # empty_and_singleton_list: lista vacía. Sin gastos, deducible $0.00 y no deducible $0.00,
  # aunque la cifra de negocios sea positiva (límite $1,000.00 sin consumo).
  definition result.expenses equals
      []
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Expenses_Empty_List_Zero_Turnover:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Expenses_Empty_List_Zero_Turnover:
  # empty_and_singleton_list y frontera de $0 a la vez: lista vacía con cifra de negocios $0.00.
  # El límite nulo no se aplica a ninguna atención y las dos salidas son $0.00.
  definition result.expenses equals
      []
  definition result.net_turnover_amount equals $0.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Expenses_Singleton_List_Non_Deductible:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Expenses_Singleton_List_Non_Deductible:
  # empty_and_singleton_list: lista de un solo elemento con un gasto no deducible de $0.01.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $0.01
        -- expense_class: ActsContraryToLegalOrder
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Expenses_Singleton_List_Deductible:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Expenses_Singleton_List_Deductible:
  # empty_and_singleton_list: lista de un solo elemento con el gasto deducible más pequeño,
  # $0.01 correlacionado con los ingresos: deducible $0.01 y no deducible $0.00.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $0.01
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: true
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.01
  assertion result.non_deductible_expenses = $0.00
```

## 7. Importes negativos (negative_money) en LisNonDeductibleExpenses

Un importe negativo no saca el gasto del art. 15: es la reversión de un gasto del período, y el
llamador necesita verla con su signo para aplicar el art. 11.5 y para no perder la magnitud de la
reversión (ADR 023 §2.3, con el mismo razonamiento). El suelo `$0` de ADR 003 §4.1 es el de la
deducción **en cuota** y el de cada sumando suyo, y no alcanza a un gasto de la base ni a sus
componentes (ADR 023 §2.2 y la tabla de ADR 028 §0.2), de modo que aquí el reparto de cada ítem
conserva el signo: `no deducible = importe − deducible`, y las dos salidas suman el importe
entregado. Cuando el deducible sale `$0.00` no es por un suelo, sino porque la letra declara el
gasto no deducible en su totalidad.

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Negative_Non_Deductible_Expense:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Negative_Non_Deductible_Expense:
  # negative_money: multa de -$1,500.00, es decir la reversión de una multa del período. El art.
  # 15.c) declara no deducible el gasto íntegro, así que el deducible es $0.00 por calificación y
  # no por suelo, y la salida no deducible conserva el signo (ADR 003 §4.1 y ADR 023 §2):
  # no deducible = -1.500,00 - 0,00 = -$1,500.00. Conservación: 0,00 + (-1.500,00) = -1.500,00, el
  # importe entregado.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: -$1,500.00
        -- expense_class: FinesAndPenalties
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = -$1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Negative_Own_Funds_Remuneration_One_Cent:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Negative_Own_Funds_Remuneration_One_Cent:
  # negative_money: el negativo más pequeño, -$0.01, en una retribución de fondos propios. Art.
  # 15.a): el gasto es no deducible por calificación, así que el deducible es $0.00, y el importe
  # negativo se ve en la salida no deducible: no deducible = -0,01 - 0,00 = -$0.01. Conservación:
  # 0,00 + (-0,01) = -0,01, el importe entregado.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: -$0.01
        -- expense_class: OwnFundsRemuneration
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $0.00
  assertion result.non_deductible_expenses = -$0.01
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Negative_Entertainment_Keeps_Its_Sign:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Negative_Entertainment_Keeps_Its_Sign:
  # negative_money: atención a clientes de -$500.00 con un límite agregado del 1 por ciento de
  # $1,000.00 (cifra de negocios $100,000.00). La atención negativa es la reversión de una atención
  # del período; el párrafo 3 de la letra e) fija un tope a la suma de las atenciones y no acota en
  # $0.00 la parte deducible de un gasto (ADR 023 §2 y ADR 028 §0.2), de modo que deducible =
  # min(-500,00; 1.000,00) = -$500.00 y no deducible = -500,00 - (-500,00) = $0.00. Conservación:
  # -500,00 + 0,00 = -500,00, el importe entregado.
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: -$500.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = -$500.00
  assertion result.non_deductible_expenses = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Mixed_Classes_And_Signs_Conserve_The_Total:
  output result scope Lis_non_deductible_expenses.LisNonDeductibleExpenses

scope Test_Oracle_W4IS03_Mixed_Classes_And_Signs_Conserve_The_Total:
  # Conservación global del período con seis partidas de cuatro letras y los dos signos. Cifra de
  # negocios $100,000.00 -> límite del 1 por ciento $1,000.00. Cálculo a mano, partida a partida:
  #   c) multa de $300.00          -> deducible $0.00, no deducible $300.00 (no deducible entera).
  #   g) servicios de paraíso de -$1,000.00 sin prueba -> deducible $0.00, no deducible -$1,000.00.
  #   e) atención a clientes de $1,500.00 -> tope $1,000.00: deducible $1,000.00, no deducible $500.00.
  #   a) retribución de fondos propios de -$250.00 -> deducible $0.00, no deducible -$250.00.
  #   e) gasto correlacionado con los ingresos de $200.00 -> deducible $200.00, no deducible $0.00.
  #   f) gasto contrario al ordenamiento de $0.50 -> deducible $0.00, no deducible $0.50.
  # Deducible = 1.000,00 + 200,00 = $1,200.00. No deducible = 300,00 - 1.000,00 + 500,00 - 250,00 +
  # 0,50 = -$449.50. Suma de las dos salidas = 1.200,00 - 449,50 = $750.50, que cierra con la suma de
  # los importes entregados: 300,00 - 1.000,00 + 1.500,00 - 250,00 + 200,00 + 0,50 = $750.50. Las dos
  # salidas conservan el signo de cada partida y no se acotan en $0.00 (ADR 023 §2, ADR 028 §0.2).
  definition result.expenses equals
      [Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $300.00
        -- expense_class: FinesAndPenalties
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 };
       Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: -$1,000.00
        -- expense_class: TaxHavenServices
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 };
       Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $1,500.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: true
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 };
       Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: -$250.00
        -- expense_class: OwnFundsRemuneration
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 };
       Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $200.00
        -- expense_class: GiftsAndLiberalities
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: true
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 };
       Lis_non_deductible_expenses.LisExpenseItem {
        -- expense_amount: $0.50
        -- expense_class: ActsContraryToLegalOrder
        -- effective_transaction_proven: false
        -- valid_economic_reasons_proven: false
        -- is_customer_or_supplier_entertainment: false
        -- is_customary_personnel_expense: false
        -- is_sales_promotion_expense: false
        -- is_correlated_with_income: false
        -- is_high_management_director_remuneration: false
        -- prior_increase_in_taxable_base: $0.00 }]
  definition result.net_turnover_amount equals $100,000.00
  assertion result.deductible_expenses = $1,200.00
  assertion result.non_deductible_expenses = -$449.50
  assertion (result.deductible_expenses + result.non_deductible_expenses) = $750.50
```

## 8. `LisSeverancePaymentDeduction` — art. 15.i): el mayor del millón y del Estatuto

El límite es «para cada perceptor» el mayor de «1 millón de euros» y del «importe establecido
con carácter obligatorio en el Estatuto de los Trabajadores», y no cuenta el que proceda de
«convenio, pacto o contrato». El número 2.º llega ya resuelto en
`mandatory_employment_statute_amount` (incluido el del despido improcedente de los arts. 51 y
52.c) del Estatuto), de modo que el umbral es `Money.max of $1,000,000.00,
(mandatory_employment_statute_amount)` y no hay producto ni división que redondear. La frontera
del millón se prueba por los dos lados del máximo: como importe de la indemnización y como
importe obligatorio del Estatuto.

Esta letra está **solo** en este *scope*: ADR 028 §7.1 la saca de `LisNonDeductibleExpenseClass`
porque no declara un gasto íntegramente no deducible sino el exceso sobre el umbral, de modo que
`LisNonDeductibleExpenses` no la recibe y el importe no se resta dos veces al encadenar los dos
*scopes*. Los dos cálculos a mano que el ADR fija como referencia se prueban literalmente: una
indemnización de `$250.00` con el Estatuto en `$33,000.00` es deducible entera (umbral
`$1,000,000.00`), y una de `$1,400,000.00` deja `$1,000,000.00` deducibles y `$400,000.00` no
deducibles.

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Payment_Limit_Minus_0_01:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Payment_Limit_Minus_0_01:
  # Art. 15.i) 1.º: «1 millón de euros»; 2.º: el importe obligatorio del Estatuto. Con un importe
  # del Estatuto de $500,000.00 el umbral es el mayor de los dos, $1,000,000.00. Indemnización de
  # $999,999.99 (umbral - 0,01): deducible entera, no deducible $0.00.
  definition result.severance_payment_for_each_recipient equals
      [$999,999.99]
  definition result.mandatory_employment_statute_amount equals $500,000.00
  assertion result.deductible_severance_payments = $999,999.99
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Payment_Limit_Exactly:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Payment_Limit_Exactly:
  # Umbral $1,000,000.00. Indemnización de $1,000,000.00, justo el umbral: deducible $1,000,000.00
  # y $0.00 no deducible; el límite pertenece al tramo inferior (ADR 003 §1.2).
  definition result.severance_payment_for_each_recipient equals
      [$1,000,000.00]
  definition result.mandatory_employment_statute_amount equals $500,000.00
  assertion result.deductible_severance_payments = $1,000,000.00
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Payment_Limit_Plus_0_01:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Payment_Limit_Plus_0_01:
  # Umbral $1,000,000.00. Indemnización de $1,000,000.01: deducible $1,000,000.00 y el céntimo que
  # pasa del umbral, $0.01, no deducible.
  definition result.severance_payment_for_each_recipient equals
      [$1,000,000.01]
  definition result.mandatory_employment_statute_amount equals $500,000.00
  assertion result.deductible_severance_payments = $1,000,000.00
  assertion result.non_deductible_severance_payments = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Payment_Far_Above_The_Limit:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Payment_Far_Above_The_Limit:
  # Umbral $1,000,000.00. Indemnización de $2,500,000.00: deducible $1,000,000.00 y $1,500,000.00
  # no deducibles (2.500.000,00 - 1.000.000,00).
  definition result.severance_payment_for_each_recipient equals
      [$2,500,000.00]
  definition result.mandatory_employment_statute_amount equals $500,000.00
  assertion result.deductible_severance_payments = $1,000,000.00
  assertion result.non_deductible_severance_payments = $1,500,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_ADR028_Small_Payment_Is_Fully_Deductible:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_ADR028_Small_Payment_Is_Fully_Deductible:
  # Primer cálculo a mano del arbitraje (ADR 028 §7.1): indemnización de $250.00 con el importe
  # obligatorio del Estatuto en $33,000.00. El umbral es el mayor de 1.000.000,00 y 33.000,00 =
  # $1,000,000.00, así que la indemnización es deducible entera: deducible $250.00, no deducible
  # $0.00. Es el caso normal del despido objetivo: manda el millón, no el Estatuto.
  definition result.severance_payment_for_each_recipient equals
      [$250.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  assertion result.deductible_severance_payments = $250.00
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_ADR028_One_Million_Four_Hundred_Thousand:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_ADR028_One_Million_Four_Hundred_Thousand:
  # Segundo cálculo a mano del arbitraje (ADR 028 §7.1): indemnización de $1,400,000.00 con el
  # Estatuto en $33,000.00 -> umbral $1,000,000.00. Deducible $1,000,000.00 y no deducible
  # 1.400.000,00 - 1.000.000,00 = $400,000.00.
  definition result.severance_payment_for_each_recipient equals
      [$1,400,000.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  assertion result.deductible_severance_payments = $1,000,000.00
  assertion result.non_deductible_severance_payments = $400,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Statute_Amount_Minus_0_01:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Statute_Amount_Minus_0_01:
  # La frontera del millón también se prueba por el otro lado del máximo: importe del Estatuto de
  # $999,999.99, que no supera el millón, de modo que el umbral sigue siendo $1,000,000.00.
  # Indemnización de $2,000,000.00 -> deducible $1,000,000.00 y $1,000,000.00 no deducibles.
  definition result.severance_payment_for_each_recipient equals
      [$2,000,000.00]
  definition result.mandatory_employment_statute_amount equals $999,999.99
  assertion result.deductible_severance_payments = $1,000,000.00
  assertion result.non_deductible_severance_payments = $1,000,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Statute_Amount_Exactly_One_Million:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Statute_Amount_Exactly_One_Million:
  # Importe del Estatuto de $1,000,000.00, igual al millón: el mayor de los dos es el mismo
  # ($1,000,000.00) y el `Money.max` no desplaza el umbral. Indemnización de $1,500,000.00 ->
  # deducible $1,000,000.00 y $500,000.00 no deducibles.
  definition result.severance_payment_for_each_recipient equals
      [$1,500,000.00]
  definition result.mandatory_employment_statute_amount equals $1,000,000.00
  assertion result.deductible_severance_payments = $1,000,000.00
  assertion result.non_deductible_severance_payments = $500,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Statute_Amount_Plus_0_01:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Statute_Amount_Plus_0_01:
  # Importe del Estatuto de $1,000,000.01: ahora el umbral es el del Estatuto y no el millón.
  # Indemnización de $1,500,000.00 -> deducible $1,000,000.01 y $499,999.99 no deducibles
  # (1.500.000,00 - 1.000.000,01).
  definition result.severance_payment_for_each_recipient equals
      [$1,500,000.00]
  definition result.mandatory_employment_statute_amount equals $1,000,000.01
  assertion result.deductible_severance_payments = $1,000,000.01
  assertion result.non_deductible_severance_payments = $499,999.99
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Statute_Amount_Above_The_Million:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Statute_Amount_Above_The_Million:
  # El importe obligatorio del Estatuto manda cuando supera el millón: $1,500,000.00. Indemnización
  # de $1,200,000.00: cabe entera en el umbral -> deducible $1,200,000.00, no deducible $0.00.
  definition result.severance_payment_for_each_recipient equals
      [$1,200,000.00]
  definition result.mandatory_employment_statute_amount equals $1,500,000.00
  assertion result.deductible_severance_payments = $1,200,000.00
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Statute_Above_The_Million_Plus_0_01:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Statute_Above_The_Million_Plus_0_01:
  # Umbral del Estatuto $1,500,000.00. Indemnización de $1,500,000.01: deducible $1,500,000.00 y
  # $0.01 no deducible.
  definition result.severance_payment_for_each_recipient equals
      [$1,500,000.01]
  definition result.mandatory_employment_statute_amount equals $1,500,000.00
  assertion result.deductible_severance_payments = $1,500,000.00
  assertion result.non_deductible_severance_payments = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Zero_Statute_Amount:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Zero_Statute_Amount:
  # Importe del Estatuto de $0.00 (perceptor sin importe obligatorio, p. ej. extinción sin causa
  # legal tasada): el umbral es el millón del número 1.º. Indemnización de $500,000.00 -> deducible
  # $500,000.00 y $0.00 no deducible.
  definition result.severance_payment_for_each_recipient equals
      [$500,000.00]
  definition result.mandatory_employment_statute_amount equals $0.00
  assertion result.deductible_severance_payments = $500,000.00
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Two_Recipients_Limit_Per_Recipient:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Two_Recipients_Limit_Per_Recipient:
  # Art. 15.i): el límite es «para cada perceptor», así que se aplica a cada elemento de la lista.
  # Dos perceptores con umbral $1,000,000.00: $2,000,000.00 (deducible 1.000.000,00) y $300,000.00
  # (deducible 300.000,00) -> deducible 1.300.000,00; no deducible 1.000.000,00.
  definition result.severance_payment_for_each_recipient equals
      [$2,000,000.00;
       $300,000.00]
  definition result.mandatory_employment_statute_amount equals $500,000.00
  assertion result.deductible_severance_payments = $1,300,000.00
  assertion result.non_deductible_severance_payments = $1,000,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Recipients_On_Both_Edges_Of_The_Limit:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Recipients_On_Both_Edges_Of_The_Limit:
  # Los tres puntos de la frontera del millón en una sola lista, con umbral $1,000,000.00:
  # $999,999.99, $1,000,000.00 y $1,000,000.01 -> deducible 999.999,99 + 1.000.000,00 +
  # 1.000.000,00 = $2,999,999.99 y no deducible $0.01.
  definition result.severance_payment_for_each_recipient equals
      [$999,999.99;
       $1,000,000.00;
       $1,000,000.01]
  definition result.mandatory_employment_statute_amount equals $500,000.00
  assertion result.deductible_severance_payments = $2,999,999.99
  assertion result.non_deductible_severance_payments = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Mixed_Signs_Above_The_Limit_And_A_Refund:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Mixed_Signs_Above_The_Limit_And_A_Refund:
  # Lista de perceptores con los dos signos: un importe por encima del umbral y una devolución.
  # Estatuto $33,000.00 -> umbral = mayor de 1.000.000,00 y 33.000,00 = $1,000,000.00, por perceptor.
  #   Perceptor 1, $1,400,000.00 -> deducible = min(1.400.000,00; 1.000.000,00) = $1,000,000.00 y no
  #     deducible = 1.400.000,00 - 1.000.000,00 = $400,000.00 (el exceso del art. 15.i)).
  #   Perceptor 2, -$50,000.00 (devolución de una indemnización ya satisfecha) -> deducible =
  #     min(-50.000,00; 1.000.000,00) = -$50,000.00 y no deducible = 0,00.
  # Deducible = 1.000.000,00 - 50.000,00 = $950,000.00. No deducible = $400,000.00. Conservación:
  # 950.000,00 + 400.000,00 = 1.350.000,00 = 1.400.000,00 - 50.000,00, la suma entregada.
  definition result.severance_payment_for_each_recipient equals
      [$1,400,000.00;
       -$50,000.00]
  definition result.mandatory_employment_statute_amount equals $33,000.00
  assertion result.deductible_severance_payments = $950,000.00
  assertion result.non_deductible_severance_payments = $400,000.00
  assertion (result.deductible_severance_payments + result.non_deductible_severance_payments) = $1,350,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Empty_List:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Empty_List:
  # empty_and_singleton_list: lista vacía de perceptores -> las dos salidas en $0.00, sin usar el
  # umbral.
  definition result.severance_payment_for_each_recipient equals
      []
  definition result.mandatory_employment_statute_amount equals $1,000,000.00
  assertion result.deductible_severance_payments = $0.00
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Singleton_Zero_Payment:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Singleton_Zero_Payment:
  # empty_and_singleton_list y frontera de $0: un perceptor con indemnización de $0.00.
  # Deducible $0.00 y no deducible $0.00.
  definition result.severance_payment_for_each_recipient equals
      [$0.00]
  definition result.mandatory_employment_statute_amount equals $1,000,000.00
  assertion result.deductible_severance_payments = $0.00
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Singleton_One_Cent_Payment:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Singleton_One_Cent_Payment:
  # empty_and_singleton_list: un perceptor con $0.01 de indemnización y umbral $1,000,000.00 ->
  # deducible $0.01, no deducible $0.00.
  definition result.severance_payment_for_each_recipient equals
      [$0.01]
  definition result.mandatory_employment_statute_amount equals $1,000,000.00
  assertion result.deductible_severance_payments = $0.01
  assertion result.non_deductible_severance_payments = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IS03_Severance_Negative_Payment:
  output result scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction

scope Test_Oracle_W4IS03_Severance_Negative_Payment:
  # negative_money: indemnización negativa literal (-$1,000.00), es decir la reversión de una
  # indemnización satisfecha en un período anterior («aun cuando se satisfagan en varios períodos
  # impositivos», :700). El art. 15.i) solo declara no deducible el exceso sobre el umbral, y una
  # reversión no excede nada: deducible = min(-1.000,00; 1.000.000,00) = -$1,000.00 y no deducible =
  # -1.000,00 - (-1.000,00) = $0.00. El importe conserva el signo (ADR 023 §2 y ADR 028 §0.2) y las
  # dos salidas suman la indemnización entregada.
  definition result.severance_payment_for_each_recipient equals
      [-$1,000.00]
  definition result.mandatory_employment_statute_amount equals $1,000,000.00
  assertion result.deductible_severance_payments = -$1,000.00
  assertion result.non_deductible_severance_payments = $0.00
```


## 9. Resumen de fronteras y clases de entrada

| Umbral | Texto | `u − 0,01` | `u` | `u + 0,01` | Escenarios |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `$0` | art. 15.e) párrafo 3, art. 15.l) (incremento previo nulo) y suelo de la deducción **en cuota** y de cada sumando suyo (ADR 003 §4.1, ADR 028 §0.2), que no alcanza a un gasto ni a sus componentes | — (el punto inferior sería negativo, y el negativo se prueba aparte en §7) | `$0.00` de gasto y de atención, `$0.00` de cifra de negocios, `$0.00` de incremento previo | `$0.01` de atención, `$0.01` de gasto no deducible y `$0.01` de incremento previo | §2, §3, §5, §6, §7 |
| `$1,000,000.00` | art. 15.i) 1.º, «1 millón de euros» | `$999,999.99` como indemnización y como importe del Estatuto | `$1,000,000.00` en las dos entradas | `$1,000,000.01` en las dos entradas | §8, veinte casos |
| 1 % | art. 15.e) párrafo 3, límite del 1 por ciento de la cifra de negocios | atención `$999.99` con límite `$1,000.00`; y el céntimo del límite redondeado (`$123.46` frente a `$123.45` si se truncara) | atención `$1,000.00`, igual al límite, cabe entera | atención `$1,000.01` deja `$0.01` fuera | §3, catorce casos |

El tope del 1 por ciento recae sobre la **suma** de las atenciones del período y no sobre cada
partida: con `$1,400.00` y `-$500.00` la suma de `$900.00` cabe entera bajo el límite de `$1,000.00`
(`$900.00` deducibles y `$0.00` no deducibles) y con `$1,500.00` y `-$300.00` la suma de `$1,200.00`
deja `$1,000.00` deducibles y `$200.00` no deducibles (§3); por partida saldrían `$500.00`/`$400.00`
y `$700.00`/`$500.00`, que es la lectura que esos casos descartan.

Además, la letra l) tiene su propia frontera de importe integrado (ADR 028 §7.2): con una
disminución de `$500.00`, el incremento previo de `$200.00` deja `$200.00` deducibles y `$300.00` no
deducibles (§5), y con una disminución de `$5,000.00`, el de `$0.01` deja `$0.01` y `$4,999.99`. La
reversión de la letra l) (`-$800.00`) se aserta solo por conservación (§5), porque su reparto está
abierto.

Clases de entrada declaradas por el ticket y su evidencia:

| Clase | Evidencia |
| :--- | :--- |
| `empty_and_singleton_list` | `[]` en `LisNonDeductibleExpenses` (§6) y en `LisSeverancePaymentDeduction` (§8); listas de un solo elemento `[$0.00]` y `[$0.01]` en §6 y en §8, y `[$250.00]`, `[$999,999.99]`, `[$1,000,000.01]`, `[$1,400,000.00]` y `[$2,500,000.00]` en §8 |
| `negative_money` | `-$1,500.00` (multa), `-$0.01` (fondos propios), `-$500.00` y `-$300.00` (atenciones), `-$250.00` y `-$1,000.00` (lista mixta de §7), `-$2,500.00` (letra g), `-$7,500.00` (letra h), `-$800.00` (letra l) y `-$1,000.00` y `-$50,000.00` (perceptores de §8) |

`zero_divisor` no se declara en el ticket: el único producto del módulo es el 1 por ciento de la
cifra de negocios, que no divide, y el caso de cifra de negocios `$0.00` (§3) prueba que un
denominador nulo no rompe el cálculo.

## 10. Dudas abiertas que estos casos no asertan

Una entrada se deja montada **sin aserción** y otra se aserta **solo por conservación**, porque ni la
spec congelada ni el texto fijado cierran la regla; van al `open_doubts` del cierre JSON
(`docs/ticket_reports/W4-IS-03__oracle.json`), no a un caso ajustado:

1. `is_customer_or_supplier_entertainment` y `is_correlated_with_income` a la vez (§3, caso sin
   aserción): excepción plena del párrafo 2 de la letra e) o límite del párrafo 3.
2. Reparto de una **reversión** de `FairValueDecreases` (§5, asertado solo por conservación): la
   fórmula de ADR 028 §7.2 acota en `$0.00` la disminución y el incremento previo, y esa acotación
   choca con ADR 028 §0.2 sobre un gasto negativo; el importe entregado se conserva en cualquier
   lectura, el reparto no.

Quedan **cerradas** por los ADR vigentes, y sus casos pasan a asertarse con el signo del importe:

- El signo de las dos salidas con importes negativos (§7 y §8). El suelo `$0` de ADR 003 §4.1 es el de
  la deducción **en cuota** y el de cada sumando suyo, y no alcanza a un gasto de la base ni a sus
  componentes (ADR 023 §2.2 y la tabla de ADR 028 §0.2): el importe de un gasto conserva su signo y se
  ve, y `no deducible = importe − deducible`. Los cuatro casos negativos se asertan ahora con las dos
  salidas y con la conservación comprobada al lado.
- La letra i) no está en la enumeración —sale de `LisNonDeductibleExpenses` y vive en
  `LisSeverancePaymentDeduction`, ADR 028 §7.1— y la letra l) deduce hasta el importe integrado, de
  modo que un incremento previo de `$200.00` sobre una disminución de `$500.00` deja `$200.00`
  deducibles y `$300.00` no deducibles (§7.2, §5).
