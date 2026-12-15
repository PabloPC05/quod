> Module Lis_non_deductible_expenses
> Using Fiscal_types

# W4-IS-03 — Gastos no deducibles: relación del art. 15 y límite de las indemnizaciones por extinción

- Fuentes: `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (LIS, art. 15; `BOE-A-2014-12328`, commit
  `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`) [LIS_27_2014], fijada en `sources/MANIFEST.json`. La letra i)
  remite al art. 17.2.e) de la LIRPF (`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, `BOE-A-2006-20764`,
  commit `688dc2066620c95c604b1d2673bcc8e1b8c5386b`) [LIRPF_35_2006], que solo se cita: la cuantía obligatoria
  del Estatuto entra como `input` y no se transcribe.
- Todo el texto en español de este módulo es copia literal del BOE: no se resume ni se parafrasea
  (`AGENTS.md` §1.1). Las notas `<small>` de consolidación van como viñeta, sin la marca `>` del original, porque
  Catala lee cualquier `>` inicial como directiva de módulo.
- Scopes: `LisNonDeductibleExpenses` (art. 15, letras a) a n) salvo la i), con el límite del 1 por 100 de la letra e),
  párrafo tercero) y `LisSeverancePaymentDeduction` (art. 15.i)).
- Umbrales con test de frontera: `$0` (gasto sin importe y perceptor sin indemnización), `$1,000,000.00` (letra
  i), ordinal 1.º) y el 1 por 100 del importe neto de la cifra de negocios (letra e), párrafo tercero).
- El módulo no reclasifica gastos ni valora pruebas: recibe, por cada gasto del período, su importe, su clase y
  los hechos que el precepto exige, y aplica la letra que corresponda. El contrato de cada campo va al lado de la
  `catala-metadata` (§ 3).

## 1. Gastos no deducibles (art. 15 LIS)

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

- <small>Se modifica la letra b), con efectos para los períodos impositivos iniciados a partir de 1 de enero de 2024, por la disposición final 8.1 de la Ley 7/2024, de 20 de diciembre. [Ref. BOE-A-2024-26694#df-8](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-26694)</small>

- <small>Se deroga la letra j) por la disposición derogatoria única.1 de la Ley 5/2022, de 9 de marzo. [Ref. BOE-A-2022-3712#dd](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-3712)</small>

- <small>Téngase en cuenta que esta letra ya fue derogada por el Real Decreto-ley 4/2021, de 9 de marzo.</small>

- <small>Se deroga la letra j) por la disposición derogatoria única del Real Decreto-ley 4/2021, de 9 de marzo. [Ref. BOE-A-2021-3697#dd](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-3697)</small>

- <small>Esta derogación tendrá efectos para los períodos impositivos que se inicien a partir del 1 de enero de 2020 y que no hayan concluido a la entrada en vigor del citado Real Decreto-ley.</small>

- <small>Se añade la letra n) por la disposición final 6.2 del Real Decreto-ley 26/2020, de 7 de julio, con efectos para los períodos impositivos que se inicien a partir de 1 de enero de 2020 que no hayan concluido a la entrada en vigor de este real decreto-ley. [Ref. BOE-A-2020-7432#df-6](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-7432)</small>

- <small>Se añade la letra m) por la disposición final 1 del Real Decreto-ley 17/2018, de 8 de noviembre, con efectos para los períodos impositivos que se inicien a partir de su entrada en vigor. [Ref. BOE-A-2018-15344](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-15344)</small>

- <small>Se añaden las letras k) y l), con efectos para los periodos impositivos que se inicien a partir del 1 de enero de 2017, por el art. 3.2.3 del Real Decreto-ley 3/2016, de 2 de diciembre [Ref. BOE-A-2016-11475#a3](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-11475).</small>

## 2. Indemnizaciones por extinción de la relación laboral (art. 15.i))

- Se reproduce el bloque de líneas 698 a 706 de `sources/` que fija el ticket, que empieza en la letra h)
  —ya transcrita en § 1, no se altera ni se omite— y termina en la regla de cómputo de las cantidades
  satisfechas por otras entidades del grupo. La letra i) es la única que se convierte en cálculo en el scope
  `LisSeverancePaymentDeduction`.

h) Los gastos financieros devengados en el período impositivo, derivados de deudas con entidades del grupo según los criterios establecidos en el artículo 42 del Código de Comercio, con independencia de la residencia y de la obligación de formular cuentas anuales consolidadas, destinadas a la adquisición, a otras entidades del grupo, de participaciones en el capital o fondos propios de cualquier tipo de entidades, o a la realización de aportaciones en el capital o fondos propios de otras entidades del grupo, salvo que el contribuyente acredite que existen motivos económicos válidos para la realización de dichas operaciones.

i) Los gastos derivados de la extinción de la relación laboral, común o especial, o de la relación mercantil a que se refiere el artículo 17.2.e) de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, o de ambas, aun cuando se satisfagan en varios períodos impositivos, que excedan, para cada perceptor, del mayor de los siguientes importes:

1.º 1 millón de euros.

2.º El importe establecido con carácter obligatorio en el Estatuto de los Trabajadores, en su normativa de desarrollo o, en su caso, en la normativa reguladora de la ejecución de sentencias, sin que pueda considerarse como tal la establecida en virtud de convenio, pacto o contrato. No obstante, en los supuestos de despidos colectivos realizados de conformidad con lo dispuesto en el artículo 51 del Estatuto de los Trabajadores, o producidos por las causas previstas en la letra c) del artículo 52 del citado Estatuto, siempre que, en ambos casos, se deban a causas económicas, técnicas, organizativas, de producción o por fuerza mayor, será el importe establecido con carácter obligatorio en el mencionado Estatuto para el despido improcedente.

A estos efectos, se computarán las cantidades satisfechas por otras entidades que formen parte de un mismo grupo de sociedades en las que concurran las circunstancias previstas en el artículo 42 del Código de Comercio, con independencia de su residencia y de la obligación de formular cuentas anuales consolidadas.

## 3. Decisiones de modelado

1. **Cada gasto entra con su clase, no se adivina.** `LisExpenseItem` lleva el importe y una clase de
   `LisNonDeductibleExpenseClass` por gasto. El art. 15 no ofrece ningún criterio cuantitativo que permita
   reconocer la letra de un gasto a partir de su importe o de su descripción, así que la calificación formal la
   entrega el llamador y el módulo solo aplica las consecuencias que el texto anuda a cada letra (`AGENTS.md` §4:
   nada que no esté en `sources/` se modela).
2. **Los hechos de prueba son del llamador (ADR 011 §3).** La exigencia de prueba de las letras g) («excepto que
   el contribuyente pruebe que el gasto devengado responde a una operación o transacción efectivamente
   realizada») y h) («salvo que el contribuyente acredite que existen motivos económicos válidos») es un hecho
   probatorio, no un cálculo: entra como `effective_transaction_proven` y `valid_economic_reasons_proven`. Lo
   mismo vale para los hechos de la letra e) y para el incremento previo de valor de la letra l).
3. **Las excepciones de las letras e), g) y h) no son reglas en conflicto.** «No se entenderán comprendidos en
   esta letra e)», «Tampoco se entenderán comprendidos» y los dos «excepto/salvo» delimitan el supuesto de hecho
   de la letra; no hay dos reglas que se contradigan sobre la misma definición, sino un presupuesto que el
   precepto excluye. Por eso no se usan `label`/`exception` aquí —no hay prelación que resolver— ni condiciones
   negativas para silenciar un `Conflict` (`AGENTS.md` §1.2, ADR 003 §4.3).
4. **Letra e) párrafo cuarto: la retribución de alta dirección no es liberalidad (ADR 020 §7).** El hecho
   `is_high_management_director_remuneration` solo surte efecto dentro de la clase `GiftsAndLiberalities`: marca
   la retribución a los administradores por funciones de alta dirección o por contrato laboral, que la letra deja
   fuera de su ámbito. La retribución que sí es de fondos propios entra con la clase `OwnFundsRemuneration` y es
   no deducible por la letra a), con independencia de ese hecho. La calificación de las cifras que publica el
   régimen de la LSC es, por tanto, de este módulo y no de `W4-LSC-05` (`LscDirectorRemunerationMaximum` y
   `LscExecutiveDirectorContract`, que solo publican los importes y los hechos).
5. **Letra l): la disminución se deduce hasta el incremento previo integrado en la base (ADR 028 §7.2).** «salvo
   que, con carácter previo, se haya integrado en la base imponible, en su caso, un incremento de valor
   correspondiente a valores homogéneos del mismo importe» admite dos lecturas: exigir la igualdad exacta de
   importes o admitir la deducción hasta el importe ya integrado. El ADR 028 §7.2 fija la segunda —«el importe es
   la magnitud que mide la excepción»—, de modo que el deducible es el mínimo entre la disminución y el
   incremento previo: 200,00 euros integrados frente a 500,00 de disminución dan 200,00 deducibles y 300,00 no
   deducibles.
6. **Letra i): umbral por perceptor en su propio scope, y fuera del enumerado (ADR 028 §7.1).** La letra i) no
   declara no deducible el gasto entero sino «que excedan, para cada perceptor, del mayor de los siguientes
   importes», así que no hay constructor para ella en `LisNonDeductibleExpenseClass`: el reparto es una sola vez,
   en `LisSeverancePaymentDeduction`, porque una indemnización de 250,00 euros con el Estatuto en 33.000,00 es
   deducible entera y una clase que la declarara no deducible al 100 por 100 contaría el mismo euro dos veces. El
   límite es el mayor de 1 millón de euros y la cuantía obligatoria del Estatuto, la entrada es la lista de
   importes satisfechos y el cálculo es por elemento. El ordinal 2.º («el importe establecido con carácter
   obligatorio … sin que pueda considerarse como tal la establecida en virtud de convenio, pacto o contrato», con
   la regla del despido improcedente de los arts. 51 y 52.c) del Estatuto) no se transcribe: llega ya resuelto en
   `mandatory_employment_statute_amount`, porque ni el Estatuto ni su normativa están fijados en `sources/`.
7. **Redondeo único del límite del 1 por 100 (ADR 003 §3.d.1 y §3.a).** El límite es un importe legal: se compone
   en `decimal` (1 por 100 × cifra de negocios) y se convierte a `money` una sola vez, con `$1.00 *`. Su
   comparación con las atenciones es una comparación de `money` con `money`, que es exacta y no desplaza el umbral
   (§3.b): con una cifra de negocios de 10.000,50 euros el 1 por 100 exacto es 100,005 y el límite redondeado
   100,01, de modo que una atención de 100,01 es deducible entera; la atención de 100,02 topa en 100,01.
8. **El límite del 1 por 100 recae sobre la suma de las atenciones, no sobre cada partida.** El párrafo tercero
   habla de «los gastos por atenciones a clientes o proveedores» en plural y de un solo límite. El módulo suma las
   atenciones con su signo y aplica el tope una sola vez al agregado con `Money.min` sobre dos importes legales, sin
   prorratear ni ordenar las partidas: el reparto entre partidas no altera el resultado y el texto no fija ninguno.
   Una atención negativa —la rectificación o la devolución de una atención— resta del agregado, y el tope no se
   recalcula por partida para que el resultado no dependa del orden (decisión 9 y ADR 023 §2.1).
9. **Ningún importe de la base se acota en `$0`: el signo se conserva y se ve.** La parte deducible de un gasto y
   su parte no deducible son componentes de la base imponible del art. 10.3, no deducciones en cuota, y el art. 15
   no contiene ninguna cláusula de no negatividad. `ADR 003 §4.1` acota «solo donde la ley lo dice»; la regla de las
   deducciones de ese mismo apartado se autolimita a «toda deducción **en cuota**» y precisa que «afecta a la
   deducción, no a la base»; y `ADR 028 §0.2` cierra la tabla: base, gasto, rendimiento, cuota y cada sumando suyo
   **no** llevan suelo, y `ADR 023 §2.1` fija el reparto del art. 14 con el mismo criterio («ninguna se acota en
   `$0` por separado»). Por eso ni la parte deducible de cada partida ni la de las atenciones ni la de las
   indemnizaciones ni la salida agregada del `scope` se acotan, y una devolución o una reversión llega al llamador
   con su signo. El ticket declara `negative_money` como clase de entrada obligatoria, así que un importe negativo
   no es un dato fuera de dominio: es un caso que el módulo debe resolver conservando el signo.
10. **Las dos salidas suman el gasto del llamador.** `deductible_expenses + non_deductible_expenses` es el total
    de los importes entregados, y lo mismo en el scope de las indemnizaciones. La partida no deducible conserva el
    signo del importe de entrada (ADR 023 §2.1: el suelo en `$0` es de la deducción en cuota, no del gasto), de
    modo que ninguna partida se pierde ni se cuenta dos veces.
11. **«Deducible» aquí significa «no excluido por el art. 15».** Los requisitos generales de deducibilidad —la
    inscripción contable del art. 11.3.1.º, que el Planner asigna a `LisAccountingImputation` (`W4-IS-07`, ADR
    011 §3), y la correlación con los ingresos de la letra e)— no se comprueban aquí: la letra e) solo aporta el
    hecho `is_correlated_with_income`.
12. **Letras fuera del cálculo.** El art. 15.j) está derogado (dos veces, por el Real Decreto-ley 4/2021 y por la
    Ley 5/2022) y por eso no hay constructor para ella. Las letras k) y l) remiten a los requisitos del art. 21,
    que llegan como hechos de la clase; la letra m) recibe la deuda tributaria del ITPAJD ya determinada, y la
    letra n) remite al art. 38 bis, cuyo cálculo es de otro ticket: la clase solo califica el gasto.
13. **El suelo del límite del 1 por 100 es del techo, no del gasto.** Con una cifra de negocios negativa el 1 por
    100 es negativo, y un techo negativo no es un techo: dejaría a las atenciones con un deducible negativo mayor
    que su importe, que el párrafo tercero no autoriza (una minoración no puede exceder de lo minorado). El módulo
    acota el **límite** en `$0` y no el gasto, de modo que con cifra de negocios negativa no hay atención deducible
    y la partida completa se queda en lo no deducible. Esta acotación no la manda ningún precepto: es una lectura
    del módulo y queda abierta, con su alternativa —arrastrar el techo con su signo—, en la propuesta de ADR 039 §2
    y en la duda del cierre del ticket.
14. **El suelo del `prior_increase_in_taxable_base` es del importe integrado, no de la disminución.** La letra l)
    nombra dos magnitudes: la disminución de valor del período y el incremento de valor «que con carácter previo se
    haya integrado en la base imponible». ADR 028 §7.2 fija la deducción como `min(mayor(0, disminución),
    mayor(0, incremento previo))`: el suelo del incremento previo se queda —un incremento negativo sería una
    disminución ya integrada, que no ampara nada— y el de la disminución se retira por la decisión 9, porque es el
    importe de un gasto de la base. La **reversión** de la disminución —su importe negativo— no es una
    disminución de valor: la gobierna el art. 11.5, que no está entre los artículos congelados de este ticket y
    cuyo contrato está bloqueado en `W4-IS-11` (propuesta de ADR 039 §1 y §3). Por eso la letra l) se ejercita
    solo con disminuciones positivas, ningún caso entrega un importe negativo de esa clase y aquí no se asevera
    reparto alguno de una reversión.

## 4. El `scope` del ticket

La `catala-metadata` congelada por el Planner para `docs/wave4_backlog/sociedades.json` (ticket `W4-IS-03`,
huella `f936598d7af2e7cf15611dca89021ebcf9b2f98f1c73c232b9e8759b2ab36968`) se reproduce aquí completa y sin
cambios:

```catala-metadata
declaration enumeration LisNonDeductibleExpenseClass:
  # Art. 15, letras a) a n) salvo la i): gastos que no tienen la consideración de fiscalmente
  # deducibles. La letra i) no declara un gasto íntegramente no deducible, sino el exceso sobre
  # el mayor del millón de euros y del importe obligatorio del Estatuto, y se modela en
  # `LisSeverancePaymentDeduction` (ADR 028 §7.1).
  -- OwnFundsRemuneration
  -- CorporateIncomeTaxAccounting
  -- FinesAndPenalties
  -- GamblingLosses
  -- GiftsAndLiberalities
  -- ActsContraryToLegalOrder
  -- TaxHavenServices
  -- IntragroupAcquisitionFinancingExpenses
  -- EquityImpairmentLosses
  -- FairValueDecreases
  -- DocumentedLegalActsDuty
  -- Article38BisDeductedExpenses

declaration structure LisExpenseItem:
  # Art. 15: un gasto del período con los hechos que el precepto exige para calificarlo.
  data expense_amount content money
  data expense_class content LisNonDeductibleExpenseClass
  data effective_transaction_proven content boolean
  data valid_economic_reasons_proven content boolean
  data is_customer_or_supplier_entertainment content boolean
  data is_customary_personnel_expense content boolean
  data is_sales_promotion_expense content boolean
  data is_correlated_with_income content boolean
  data is_high_management_director_remuneration content boolean
  # Art. 15.l): incremento de valor de valores homogéneos integrado con carácter previo en la
  # base imponible; la disminución es deducible hasta ese importe (ADR 028 §7.2).
  data prior_increase_in_taxable_base content money

declaration scope LisNonDeductibleExpenses:
  # Art. 15: calificación de los gastos del período y límite del 1 por ciento de la cifra de
  # negocios para las atenciones a clientes o proveedores.
  input expenses content list of LisExpenseItem
  input net_turnover_amount content money
  internal customer_entertainment_limit content money
  internal customer_entertainment_deductible_amount content money
  internal deductible_amount_by_item content list of money
  output deductible_expenses content money
  output non_deductible_expenses content money

declaration scope LisSeverancePaymentDeduction:
  # Art. 15.i): límite del mayor de 1 millón de euros y del importe obligatorio del Estatuto.
  input severance_payment_for_each_recipient content list of money
  input mandatory_employment_statute_amount content money
  internal deductible_threshold_per_recipient content money
  output deductible_severance_payments content money
  output non_deductible_severance_payments content money
```

Contrato de las entradas (`-- campo: valor`), que es lo que el llamador entrega y con qué cita:

- `LisExpenseItem.expense_amount`: el importe del gasto devengado en el período, positivo en el caso normal
  («Los que representen una retribución de los fondos propios», art. 15.a), y ss.).
- `LisExpenseItem.expense_class`: la letra del art. 15 que el llamador imputa al gasto.
- `effective_transaction_proven`: art. 15.g), «excepto que el contribuyente pruebe que el gasto devengado
  responde a una operación o transacción efectivamente realizada».
- `valid_economic_reasons_proven`: art. 15.h), «salvo que el contribuyente acredite que existen motivos
  económicos válidos para la realización de dichas operaciones».
- `is_customer_or_supplier_entertainment`: art. 15.e), párrafo segundo («los gastos por atenciones a clientes o
  proveedores»), sujeto al límite del párrafo tercero.
- `is_customary_personnel_expense`: art. 15.e), párrafo segundo («los que con arreglo a los usos y costumbres se
  efectúen con respecto al personal de la empresa»).
- `is_sales_promotion_expense`: art. 15.e), párrafo segundo («los realizados para promocionar, directa o
  indirectamente, la venta de bienes y prestación de servicios»).
- `is_correlated_with_income`: art. 15.e), párrafo segundo («ni los que se hallen correlacionados con los
  ingresos»).
- `is_high_management_director_remuneration`: art. 15.e), párrafo cuarto («las retribuciones a los administradores
  por el desempeño de funciones de alta dirección, u otras funciones derivadas de un contrato de carácter laboral
  con la entidad»), con la calificación del ADR 020 §7.
- `prior_increase_in_taxable_base`: art. 15.l), «un incremento de valor correspondiente a valores homogéneos del
  mismo importe» ya integrado en la base imponible en un período anterior; la disminución de valor es deducible
  **hasta ese importe**, y el resto no es deducible (ADR 028 §7.2).
- `net_turnover_amount`: art. 15.e), párrafo tercero, «el importe neto de la cifra de negocios del período
  impositivo», determinado con arreglo a los apartados 2 y 3 del art. 101 de la LIS.
- `severance_payment_for_each_recipient`: art. 15.i), las cantidades satisfechas «para cada perceptor», incluidas
  «las cantidades satisfechas por otras entidades que formen parte de un mismo grupo de sociedades» del párrafo
  final de la letra.
- `mandatory_employment_statute_amount`: art. 15.i), ordinal 2.º, «El importe establecido con carácter obligatorio
  en el Estatuto de los Trabajadores, en su normativa de desarrollo o, en su caso, en la normativa reguladora de
  la ejecución de sentencias», con la regla del despido improcedente de los arts. 51 y 52.c) del Estatuto ya
  aplicada. Ni el Estatuto ni su normativa están fijados en `sources/`.

```catala
scope LisNonDeductibleExpenses:
  # Art. 15.e), párrafo tercero: «los gastos por atenciones a clientes o proveedores serán deducibles
  # con el límite del 1 por ciento del importe neto de la cifra de negocios del período impositivo». El
  # 1 por 100 se compone en `decimal` sobre la cifra de negocios y se convierte a `money` una sola vez,
  # que es el único redondeo del límite (ADR 003 §3.d.1). El suelo que lleva aquí es del **techo** y no
  # del gasto: un límite negativo dejaría a las atenciones con un deducible negativo mayor que su
  # importe, que el párrafo no autoriza, así que con una cifra de negocios negativa el límite es `$0` y
  # no hay atención deducible. No es una cita del precepto sino una lectura del módulo (decisión 13), y
  # el importe del gasto no se acota nunca (ADR 023 §2.1 y ADR 028 §0.2).
  definition customer_entertainment_limit equals
    Money.max of $0, ($1.00 * (1% * (decimal of net_turnover_amount)))

  # Art. 15.e), párrafos segundo y tercero: la atención a clientes o proveedores no es liberalidad,
  # pero «serán deducibles con el límite del 1 por ciento» de la cifra de negocios, y el límite recae
  # sobre la suma de las atenciones, no sobre cada partida (decisión 8). Las atenciones se suman con su
  # signo: una rectificación o una devolución de una atención es negativa, resta de las demás y no se
  # acota en `$0`, porque el importe es el de un gasto de la base y su signo se conserva y se ve
  # (ADR 003 §4.1 y ADR 023 §2.1). El tope se aplica con `Money.min` sobre dos importes legales, que
  # compara céntimos exactos sin redondear (ADR 003 §3.b).
  definition customer_entertainment_deductible_amount equals
    Money.min of
      (Money.sum of (map each expense among
          (list of expense among expenses such that
            expense.expense_class = GiftsAndLiberalities
            and expense.is_customer_or_supplier_entertainment)
        to expense.expense_amount)),
      (customer_entertainment_limit)

  # Art. 15, letras a) a n) salvo la i): el importe deducible de cada gasto del período según su clase y los hechos
  # que acompañan al ítem. Las atenciones a clientes o proveedores entran aquí por su importe íntegro y con su
  # signo: el límite del 1 por 100 es del agregado y se aplica una sola vez en `deductible_expenses` (decisión 8).
  # Las cinco excepciones de la letra e) y las dos pruebas de las letras g) y h) son hechos del llamador
  # (decisiones 2 y 3), y la letra l) solo deja deducir hasta el incremento previo ya integrado en la base
  # imponible (decisión 5). Ninguna partida se acota en `$0`: el importe es el de un gasto de la base y su signo se
  # conserva (decisión 9, ADR 003 §4.1, ADR 023 §2.1 y ADR 028 §0.2). La partida de una clase no deducible vale
  # `$0` porque la letra la excluye, no porque se acote su importe.
  definition deductible_amount_by_item equals
    map each expense among expenses to
      if expense.expense_class = GiftsAndLiberalities then
        (if expense.is_customer_or_supplier_entertainment
            or expense.is_customary_personnel_expense
            or expense.is_sales_promotion_expense
            or expense.is_correlated_with_income
            or expense.is_high_management_director_remuneration
         then expense.expense_amount
         else $0)
      else if expense.expense_class = TaxHavenServices then
        (if expense.effective_transaction_proven
         then expense.expense_amount
         else $0)
      else if expense.expense_class = IntragroupAcquisitionFinancingExpenses then
        (if expense.valid_economic_reasons_proven
         then expense.expense_amount
         else $0)
      else if expense.expense_class = FairValueDecreases then
        Money.min of
          expense.expense_amount,
          (Money.max of $0, (expense.prior_increase_in_taxable_base))
      else $0

  # Art. 15: el gasto deducible del período es la suma de los importes deducibles de cada partida
  # menos el exceso de las atenciones a clientes o proveedores sobre el límite del 1 por 100, que
  # recae sobre su suma y no sobre cada partida (decisión 8). La resta es exacta —los tres términos
  # son importes en `money` ya redondeados por la operación que los originó— y no se acota en `$0`:
  # el gasto deducible es un componente de la base del art. 10.3 y su signo se conserva (decisión 9,
  # ADR 003 §4.1 y ADR 028 §0.2).
  definition deductible_expenses equals
    (Money.sum of deductible_amount_by_item)
    - ((Money.sum of (map each expense among
          (list of expense among expenses such that
            expense.expense_class = GiftsAndLiberalities
            and expense.is_customer_or_supplier_entertainment)
        to expense.expense_amount))
       - customer_entertainment_deductible_amount)

  # Art. 15: el resto del gasto del período no es deducible. Es la diferencia entre el total de los
  # importes que entrega el llamador y el deducible, de modo que las dos salidas suman siempre el
  # total y ninguna partida se pierde ni se cuenta dos veces (decisión 10). La partida conserva el
  # signo del gasto de entrada: el suelo en `$0` es de la deducción en cuota, no del gasto
  # (ADR 023 §2.1 y ADR 028 §0.2).
  definition non_deductible_expenses equals
    (Money.sum of (map each expense among expenses to expense.expense_amount))
    - deductible_expenses

scope LisSeverancePaymentDeduction:
  # Art. 15.i), párrafo primero: «que excedan, para cada perceptor, del mayor de los siguientes
  # importes: 1.º 1 millón de euros. 2.º El importe establecido con carácter obligatorio en el
  # Estatuto de los Trabajadores». Es un `Money.max` de dos importes legales, sin producto ni
  # división, así que no hay redondeo que aplicar; el umbral pertenece al importe que lo alcanza
  # —«excedan de» deja fuera el valor exacto (ADR 003 §1.2)— y por eso `Money.min` en el cálculo
  # siguiente admite la indemnización igual al umbral.
  definition deductible_threshold_per_recipient equals
    Money.max of $1,000,000.00, mandatory_employment_statute_amount

  # Art. 15.i): la indemnización deducible de cada perceptor es su importe hasta el umbral, sin
  # pasarlo. La suma de importes en `money` es exacta y cada partida llega con su signo: la
  # indemnización es un gasto de la base, el artículo no contiene ninguna cláusula de no negatividad y
  # el ticket declara `negative_money` como clase de entrada, así que una devolución de la
  # indemnización resta de las demás en lugar de acotarse en `$0` (decisión 9, ADR 023 §2.1 y
  # ADR 028 §0.2).
  definition deductible_severance_payments equals
    Money.sum of (map each payment among severance_payment_for_each_recipient to
      Money.min of payment, deductible_threshold_per_recipient)

  # Art. 15.i): «Los gastos derivados de la extinción de la relación laboral … que excedan, para cada
  # perceptor, del mayor de los siguientes importes» es lo que la letra declara no deducible. La
  # diferencia conserva el signo del importe satisfecho para que las dos salidas sumen lo pagado
  # (decisión 10).
  definition non_deductible_severance_payments equals
    (Money.sum of (map each payment among severance_payment_for_each_recipient to payment))
    - deductible_severance_payments
```
