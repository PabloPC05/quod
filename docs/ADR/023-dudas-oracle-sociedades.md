# ADR-023: Dudas del Oracle de la Oleada 4B (Impuesto sobre Sociedades, art. 14) — el signo del reparto, la clase del apartado 6 y la excepción de la letra c) del apartado 3

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Planner de la Oleada 4B; cierra las seis dudas con `needs_adr` —tres de severidad `alta`
  y tres medias— que el Oracle escaló en `W4-IS-02`, más las tres dudas, dos medias y una baja, del cierre del
  Coder del mismo ticket)
- **Ámbito:** LIS 27/2014 art. 14, apartados 1 a 6 y 9, con las remisiones al art. 10.3 y a los arts. 11.3.1.º
  y 11.5; enmienda la congelación de `Lis_provisions` (`W4-IS-02`), no la de los otros siete tickets de la
  oleada
- **Fuentes:**
  - LIS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIS_27_2014`: `BOE-A-2014-12328`, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`, SHA-256
    `6c1ea52f09b6b3806f44d1b93253add103d9fa161d2a67f77d51b696bb9e17ba`, 941.607 bytes, consolidado con
    última actualización de 2026-11-21. Todas las citas de este ADR están comprobadas contra ese fichero,
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, y se citan por línea (`:NNNN`).
  - `docs/ADR/003-convenciones-de-modelado.md`: `money` frente a `decimal` y redondeo único (§3), cociente con
    denominador cero (§3.e.4), conservación del signo, suelo de las deducciones y precondiciones del llamador
    (§4).
  - `docs/ADR/011-dudas-planner-sociedades.md`: la congelación de los ocho módulos de la oleada. Este ADR no la
    reabre; la enmienda donde su spec no fijaba un resultado y su alcance (§10) deja fuera del módulo los
    apartados 7 y 8.
  - `docs/wave4_backlog/sociedades.json`: el fragmento congelado, antes y después de este ADR.
  - Informe del Oracle de `W4-IS-02` (`docs/ticket_reports/W4-IS-02__oracle.json` en la rama
    `wave-2c/W4-IS-02/oracle`) y cierre del Coder del mismo ticket, leídos **sin abrir el código del Coder**
    (`src/lis/2026/lis_provisions.catala_en.md` de la rama `wave-2c/W4-IS-02/coder`), como exige `AGENTS.md`
    §5.2: las decisiones de este ADR se leen en el BOE, no en la implementación.

## Contexto y ambigüedad detectada

El Planner congeló `Lis_provisions` con una `catala-metadata` que declara la interfaz de los dos `scope` —la
calificación del gasto del período y el techo del art. 14.9— y un catálogo de siete clases de gasto del art. 14.
El Oracle, que calcula sus casos a mano desde el texto fijado, ha encontrado seis puntos donde dos lecturas de
esa interfaz dan resultados distintos y el BOE no permite descartar una, y ha declarado además que trece de sus
casos divergen de la implementación. Las seis llevan `needs_adr` y tres son de severidad `alta`, así que bloquean
el cierre de la tanda (`collect_reports.py --strict` rechaza una duda con `needs_adr` o de severidad `alta`):

| # | Artículo | Duda | Severidad | Se decide en |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 14.9 | Los trece casos del techo divergen de la implementación y el reparto de tres períodos admite varias lecturas | alta | §1 |
| 2 | 14.1, 14.4 y 14.5 | El reparto del gasto entre parte deducible y no deducible, ¿se acota en `$0` o conserva el signo? El ticket lo resumía como «suelo `$0` en toda deducción y en cada sumando por separado (ADR 003 §4.1)» | alta | §2 |
| 3 | 14.6 | El pago satisfecho mediante entrega de instrumentos no tiene clase propia y su booleano queda colgando de la clase del pago en efectivo | alta | §3 |
| 4 | 14.2 | Un solo booleano para los tres títulos de deducibilidad del apartado, que no exigen lo mismo | media | §4 |
| 5 | 14.3.c | La excepción «si se refieren a obligaciones legales o contractuales y no meramente tácitas» no tiene entrada | media | §5 |
| 6 | 14.9 | El cociente sin denominador, frente a ADR 003 §3.e.4 (`optional` con `Absent`) y a la clase `zero_divisor` del ticket | media | §6 |

La duda 1 no es de la spec: es la comprobación de que el patrón congelado da los trece importes que el Oracle
calcula a mano. La 2 nace de una frase de la chuleta de reglas duras que los prompts inyectan a Coder y Oracle
(§7), no del texto del ticket, que no decía nada del signo: la spec no lo fijaba y el módulo podía leerlo en los
dos sentidos. Las dudas 3, 4, 5 y 6 son huecos de la interfaz congelada.

## Decisiones

### 1. Art. 14.9: la proporción es un cociente único entre dos agregados de tres períodos, no se acota en `[0, 1]` y el techo se acota en `$0.00`

El párrafo primero dice:

> «Los gastos inherentes a los riesgos derivados de garantías de reparación y revisión, serán deducibles hasta el
> importe necesario para determinar un saldo de la provisión no superior al resultado de aplicar a las ventas con
> garantías vivas a la conclusión del período impositivo el porcentaje determinado por la proporción en que se
> hubieran hallado los gastos realizados para hacer frente a las garantías habidas en el período impositivo y en
> los dos anteriores en relación a las ventas con garantías realizadas en dichos períodos impositivos»
> (`:662`).

#### 1.1. Un cociente entre dos agregados, no tres cocientes anuales

**Decisión.** El porcentaje es `Σ gastos de garantías de los tres períodos ÷ Σ ventas con garantías de los tres
períodos`, y el techo del saldo es `ventas con garantías vivas × ese porcentaje`. Es lo que el ticket congeló y
lo que el Oracle aserta.

**Fundamento.** El texto pone en relación «los gastos realizados … habidas en el período impositivo y en los dos
anteriores» con «las ventas con garantías realizadas en dichos períodos impositivos»: dos agregados de tres
períodos cada uno, no tres proporciones anuales. Un cociente anual exigiría prorratear el resultado entre tres
años que el precepto no pondera, y el propio precepto dice «el porcentaje», en singular. El cálculo a mano de
los trece casos confirma que la lectura de tres cocientes anuales no es la única posible y da cifras distintas
(10.000 ÷ 300.000 = 1/30 sobre 1.000.000 son 33.333,33; tres cocientes anuales prorrateados no dan ese número).

**Los trece casos, recalculados a mano desde el texto** (son la referencia del Oracle y de este ADR):

| Ventas vivas | Gastos 3 períodos | Ventas 3 períodos | Proporción | Techo |
| ---: | ---: | ---: | ---: | ---: |
| 1.000.000,00 | 12.000,00 | 400.000,00 | 0,03 | **30.000,00** |
| 1.000.000,00 | 10.000,00 | 300.000,00 | 1/30 | **33.333,33** |
| 1.234,56 | 12.000,00 | 400.000,00 | 0,03 | **37,04** |
| 10,00 | 200,00 | 400.000,00 | 0,0005 | **0,01** |
| 9,98 | 200,00 | 400.000,00 | 0,0005 | **0,00** |
| 10,02 | 200,00 | 400.000,00 | 0,0005 | **0,01** |
| 0,00 | 12.000,00 | 400.000,00 | 0,03 | **0,00** |
| 0,01 | 200.000,00 | 400.000,00 | 0,5 | **0,01** |
| 0,01 | 12.000,00 | 400.000,00 | 0,03 | **0,00** |
| 1.000.000,00 | 0,00 | 400.000,00 | 0 | **0,00** |
| 1.000.000,00 | 40,00 | 400.000,00 | 0,0001 | **100,00** |
| 0,00 | 0,00 | 400.000,00 | 0 | **0,00** |
| 0,00 | 12.000,00 | 400.000,00 | 0,03 | **0,00** |

Los dos casos del medio céntimo son los que discriminan el redondeo: `10,00 × 0,0005 = 0,005` sube a `0,01` y
`9,98 × 0,0005 = 0,004990` baja a `0,00` (ADR 003 §3.d.1, céntimo más próximo con la mitad al alza). La
diferencia del primer par (`33.333,33` frente a `30.000,00`) discrimina el cociente único de una proporción
redondeada antes de aplicarla.

#### 1.2. Un solo redondeo, en `decimal` y al final

**Decisión.** La proporción y el producto se componen en `decimal` y se convierten a `money` una sola vez, en el
último paso (ADR 003 §3.c.1 y §3.d.1). Un `internal … content money` entre dos operaciones redondearía dos veces
y es lo que `W2-CV-20` y las divergencias D-3a y D-3b ya rechazaron.

**Fundamento.** La magnitud legal del art. 14.9 es un único resultado: el saldo máximo de la provisión. El
producto intermedio no lo nombra el precepto, así que no es un «importe legal» en el sentido de ADR 003 §3.c.2 y
no se redondea.

#### 1.3. La proporción no se acota en `[0, 1]` y el techo sí se acota en `$0.00`

**Decisión.** `warranty_expense_ratio` se aplica tal cual sale del cociente, aunque supere el 100 por ciento, y
`maximum_warranty_provision_balance` se acota en `$0.00` (`Money.max of $0, (…)`, ADR 003 §3.b).

**Fundamento de lo primero.** ADR 003 §3.e.2 acota en `[0, 1]` las «cuotas de titularidad, porcentajes y
fracciones que prorratean», es decir, las que reparten un importe entre varios sujetos o varios elementos. La
proporción del art. 14.9 no reparte nada: relaciona dos agregados independientes que el llamador entrega, y el
precepto no le pone techo. Si los gastos de garantías de los tres períodos superan a las ventas con garantías de
esos períodos, el texto no dice que la proporción valga el 100 por ciento; dice que el porcentaje es el que
resulta de la proporción. Acotarlo en 1 sería una decisión del módulo sobre un número que la ley manda calcular.

**Fundamento de lo segundo.** El resultado del art. 14.9 es un «saldo de la provisión»: un importe que se compara
con el saldo contable, no una minoración de la base. Un saldo de provisión negativo no es un saldo —una provisión
no puede ser un activo por esa vía— y el precepto no lo contempla. Con gastos de garantías negativos en los tres
períodos (una reversión, que es un dato del llamador), el cociente sale negativo y el techo se acota en `$0.00`,
que es el umbral `$0` del ticket. Es la frontera `negative_money` que el ticket declara.

#### 1.4. La divergencia de los trece casos es del módulo, no del patrón

**Decisión.** No cambia nada en la spec: los trece valores de §1.1 son los que el módulo debe publicar. Si la
verificación ciega devolvió dieciséis fallos —los tres casos del §2.7 y los trece del art. 14.9, según el propio
informe del Oracle—, el hallazgo es del Coder y lo dirime la auditoría *streaming* al juntar las dos ramas, que
es donde el `cruce ciego` ejecuta los dos ficheros (AGENTS.md §5.7 y §5.13). El Planner no ajusta el patrón a la
salida de una implementación.

**Fundamento.** El cálculo a mano desde `:662` no deja margen en los tres casos que el Oracle cita como
incompatibles: `1.000.000 × (12.000 ÷ 400.000) = 30.000,00` exactos, `1.000.000 × (10.000 ÷ 300.000) =
33.333,3333… → 33.333,33` y `10,00 × 0,0005 = 0,005 → 0,01`. Cualquier otra cifra del módulo en esos tres casos
sale de un cociente redondeado antes de aplicarlo, de un producto encadenado sobre `money` o de una proporción
anual.

### 2. El reparto del art. 14 conserva el signo: la parte deducible es la dotación entera o `$0.00`, y la no deducible es la resta exacta

El apartado 1 dice: «No serán deducibles los gastos por provisiones y fondos internos para la cobertura de
contingencias idénticas o análogas a las que son objeto del Texto Refundido de la Ley de Regulación de los Planes
y Fondos de Pensiones» (`:620`), y el apartado 5: «Los gastos que, de conformidad con los tres apartados
anteriores, no hubieran resultado fiscalmente deducibles, se integrarán en la base imponible del período
impositivo en el que se aplique la provisión o se destine el gasto a su finalidad» (`:650`). El apartado 4 declara
deducibles los gastos medioambientales con plan aceptado (`:648`).

#### 2.1. Qué se congela

**Decisión.** `deductible_provision_expense` es **la dotación entera, con su signo**, cuando el gasto es
deducible, y `$0.00` cuando no lo es; `non_deductible_provision_expense` es `dotación − deducible`, de modo que
las dos salidas suman exactamente la dotación del período y **ninguna se acota en `$0` por separado**. Con una
dotación de `-$1.234,56` en una clase deducible el par es `-1.234,56 / 0,00`; en una clase no deducible,
`0,00 / -1.234,56`; con `-$0,01`, `-0,01 / 0,00` y `0,00 / -0,01`.

#### 2.2. El artículo no acota ningún importe a cero

**Fundamento.** El art. 14 no contiene ninguna cláusula de no negatividad: no dice «no podrá ser negativo», ni
«sin que pueda resultar negativa», ni «en todo caso será cero». ADR 003 §4.1 manda acotar **solo donde la ley lo
dice** y enumera los preceptos que lo dicen (arts. 20, 32.2.4.º, 64 y 50 LIRPF), cada uno con su frase. El suelo
que ese mismo apartado añade para las deducciones está limitado por su propio texto a «toda deducción en cuota
(estatal o autonómica)», que es una minoración de la cuota, y precisa que «afecta a la deducción, no a la base».
La parte deducible de un gasto por provisiones y su parte no deducible son **componentes de la base imponible**
(art. 10.3, `:396`: la base «se calculará, corrigiendo, mediante la aplicación de los preceptos establecidos en
esta Ley, el resultado contable»), y el art. 14.5 integra la no deducible en la base «en el período impositivo en
el que se aplique la provisión o se destine el gasto a su finalidad». No son deducciones en cuota.

#### 2.3. Acotar falsea, y hay una norma que lo impide

**Fundamento.** El art. 11.5 dice: «No se integrará en la base imponible la reversión de gastos que no hayan sido
fiscalmente deducibles» (`:422`). Una dotación negativa es, en la práctica, la reversión de una provisión del
período o la reversión de los gastos de garantías; el llamador necesita **verla con su signo** para aplicar el
art. 11.5, y el art. 14.5 para decidir en qué período integra la parte que en su día no fue deducible. Si el
reparto acotara en `$0`, una reversión de un gasto no deducible llegaría al llamador como `$0,00` y la base
registraría una integración que el art. 11.5 prohíbe; si acotara solo la salida no deducible, el par dejaría de
sumar la dotación y el llamador perdería la magnitud de la reversión. Además, el art. 14.4 declara deducible un
gasto negativo sin excepción alguna, y una clase deducible con dotación negativa es un gasto que minora la base.

#### 2.4. De dónde venía la frase que el Oracle cita

La frase «suelo `$0` en toda deducción y en cada sumando por separado (ADR 003 §4.1)» no está en el fragmento ni
en el ADR 003: es una línea de la chuleta de reglas duras que los prompts inyectan al Coder y al Oracle
(`scripts/orchestrate_wave2.py`, `CHEATSHEET`). Se ha escrito para las deducciones autonómicas en cuota de la
Oleada 2, donde es correcta, y leída sobre una base se convierte en lo contrario de ADR 003 §4.1. La línea pasa a
decir «toda deducción **en cuota** y en cada sumando por separado» y a advertir de que un gasto, una base o un
sumando de la base negativos conservan su signo (§7).

### 3. Art. 14.6: el pago satisfecho mediante entrega de instrumentos tiene clase propia

El apartado 3.e) declara no deducibles «los de personal que se correspondan con pagos basados en instrumentos de
patrimonio, utilizados como fórmula de retribución a los empleados, y se satisfagan en efectivo» (`:646`), y el
apartado 6: «Los gastos de personal que se correspondan con pagos basados en instrumentos de patrimonio,
utilizados como fórmula de retribución a los empleados, y se satisfagan mediante la entrega de los mismos, serán
fiscalmente deducibles cuando se produzca esta entrega» (`:652`).

**Decisión.** La enumeración gana un noveno constructor, `EquitySettledShareBasedPaymentExpense`, que nombra el
gasto del art. 14.6; `equity_instruments_delivered_to_employees` es su devengo —la entrega que el precepto exige
para la deducibilidad—, y con el booleano en `false` el gasto del período no es deducible todavía.
`CashSettledShareBasedPaymentExpense` se queda con el pago satisfecho **en efectivo** del art. 14.3.e) y es no
deducible en toda circunstancia, porque el apartado 3.e) no tiene excepción.

**Fundamento.** El apartado 3.e) y el apartado 6 describen **dos gastos distintos**, distinguidos por el medio de
pago: «se satisfagan en efectivo» frente a «se satisfagan mediante la entrega de los mismos». La clase congelada
se llama «satisfecho en efectivo» y no puede volverse deducible por un hecho —la entrega de instrumentos— que
contradice su propio nombre: un mismo gasto no se satisface a la vez en efectivo y en instrumentos, de modo que
la lectura anterior obligaba a afirmar un hecho imposible para obtener la deducibilidad del art. 14.6, y dejaba
al llamador sin forma de declarar el gasto del apartado 6. Tampoco cabía modelar el apartado 6 como excepción
encadenada sobre la clase del 3.e) (AGENTS.md §1.2): no son dos supuestos que puedan concurrir sobre la misma
definición, sino dos definiciones.

**Alternativas descartadas.** (i) Dejar el apartado 6 fuera del `scope` y retirar el booleano: el precepto declara
una deducibilidad calculable y el booleano ya está congelado y en el glosario; retirarlo sería renombrar el
contrato que el Coder está implementando. (ii) Modelar la entrega como condición negativa sobre la clase del
3.e): es el atajo que `AGENTS.md` §1.2 prohíbe.

### 4. Art. 14.2: el booleano de los requisitos cubre todos los títulos del apartado, no solo las contingencias análogas

El apartado 2 dice: «No serán deducibles los gastos relativos a retribuciones a largo plazo al personal mediante
sistemas de aportación definida o prestación definida. No obstante, serán deducibles las contribuciones de los
promotores de planes de pensiones regulados en el Texto Refundido de la Ley de Regulación de los Planes y Fondos
de Pensiones, así como las realizadas a planes de previsión social empresarial» (`:624`), y añade: «Serán
igualmente deducibles las contribuciones para la cobertura de contingencias análogas a las de los planes de
pensiones, siempre que se cumplan los siguientes requisitos» (`:626`), que son los números 1.º a 3.º (`:628-632`),
y «Asimismo, serán deducibles las contribuciones efectuadas por las empresas promotoras previstas en la Directiva
2003/41/CE … siempre que se cumplan los requisitos anteriores, y las contingencias cubiertas sean las previstas
en el artículo 8.6» (`:634`).

**Decisión.** No se añade ningún campo. `contributions_meet_article_14_2_requirements` significa «concurre
alguno de los títulos de deducibilidad del art. 14.2»: una contribución de promotor de plan de pensiones, una
aportación a un plan de previsión social empresarial, o una contribución para contingencias análogas que cumpla
los números 1.º a 3.º. Un `false` significa que no concurre ninguno, no que fallen los requisitos.

**Fundamento.** Los tres títulos producen **la misma consecuencia jurídica** —el gasto es deducible— y solo se
diferencian en lo que el llamador sabe: quién aporta y si la contingencia es análoga. El `scope` publica la
consecuencia, no la traza de por qué; dos booleanos cuyo único efecto sería un `or` con la misma salida
duplicarían un campo del contrato sin cambiar ningún resultado. Los requisitos de los números 1.º a 3.º son
hechos que no están en `sources/` y el llamador los entrega resueltos (ADR 003 §4.2). Un llamador que aporte
`false` con una contribución de promotor entrega un dato fuera de dominio (ADR 003 §4.4), no un supuesto
regulado: el art. 14.2 la declara deducible sin condición.

**Qué se ha hecho en su lugar.** El significado del campo queda escrito en el comentario de la `catala-metadata`
y en las `notes` del ticket, que es donde el Coder y el Oracle lo leen. No se renombra el campo: el ticket está
en implementación y el nombre viaja en el contrato.

### 5. Art. 14.3.c: la excepción de las reestructuraciones entra con un booleano

La letra c) del apartado 3 dice: «Los derivados de reestructuraciones, excepto si se refieren a obligaciones
legales o contractuales y no meramente tácitas» (`:642`).

**Decisión.** El `scope` gana una entrada
`restructuring_refers_to_legal_or_contractual_obligations content boolean`. Con `true`, el gasto derivado de la
reestructuración queda **fuera** de la lista de gastos asociados a provisiones del art. 14.3 y se califica por la
regla general: es deducible si está imputado contablemente en la cuenta de pérdidas y ganancias (art. 11.3.1.º,
`:406`) y si el resto de los preceptos de la Ley no lo excluyen. Con `false` es la clase no deducible que nombra
`RestructuringProvision`.

**Fundamento.** La letra c) contiene una excepción expresa dentro de la propia enumeración de gastos no
deducibles: la obligación legal o contractual —y no meramente tácita— saca el gasto del supuesto de hecho del
apartado 3. Sin entrada para ese hecho, el módulo declara no deducible un gasto que el precepto exceptúa, y eso
es una divergencia con el texto fijado, no una simplificación: el propio precepto distingue en palabras la
obligación legal o contractual de la tácita, y el Oracle no puede distinguirlas con la spec anterior. El hecho
entra como dato del llamador (ADR 003 §4.2) porque el módulo no puede saber si una reestructuración deriva de un
contrato o de una obligación legal. Es la misma técnica que el art. 14.4 con la aceptación del plan medioambiental.

**Alternativa descartada.** Dejar `RestructuringProvision` siempre no deducible y documentar el hueco: el módulo
seguiría publicando un resultado fiscal opuesto al texto para el supuesto que la letra c) exceptúa, y el Oracle
tendría que asertar una cifra que el BOE no sostiene.

### 6. Art. 14.9 con divisor cero: la proporción vale `0 %` y el techo `$0.00`, sin `optional`

ADR 003 §3.e.4 resuelve el cociente sin denominador con un `optional` y `Absent` en lugar de inventar un `0.0`,
«porque un tipo cero es una afirmación sobre el gravamen que la ley no hace». El ticket declara además
`zero_divisor` sobre `sales_with_warranty_in_period_and_previous_two` y congela `warranty_expense_ratio content
decimal` y `maximum_warranty_provision_balance content money`, sin valor de ausencia.

**Decisión.** No se cambia el tipo de ninguna de las dos: sin ventas con garantías en el período ni en los dos
anteriores, `warranty_expense_ratio` vale `0 %` y `maximum_warranty_provision_balance`, `$0.00`.

**Fundamento.** (i) La regla de §3.e.4 protege el **tipo** que el `scope` publica como afirmación sobre el
gravamen; aquí la proporción es `internal` y no sale del módulo, y la salida es un importe en euros —el saldo
máximo de la provisión—, no un tipo. El umbral `0 %` del ticket es el valor de la proporción interna en la
frontera del divisor, y el valor de la salida es el que el propio ticket declara como umbral `$0`. (ii) El
precepto no permite un techo positivo sin porcentaje: sin ventas con garantías en los tres períodos no hay
«porcentaje determinado por la proporción», y el «importe necesario para determinar un saldo … no superior a» una
cantidad que no existe no puede ser positivo; `$0.00` es la única cifra que el texto sostiene. (iii) Es el mismo
criterio que ADR 022 §1.2 fijó para el reparto del art. 79.dos del IVA con suma de valores de mercado nula
—`$0.00` y no `optional`—: un cociente sin denominador no crea una magnitud legal, y cuando la magnitud que se
publica es un importe, el importe nulo no afirma nada sobre el gravamen. (iv) Si el llamador entrega ventas con
garantías vivas positivas y agregados de tres períodos a cero, ha entregado un conjunto incoherente —unas ventas
vivas que sus propios agregados no recogen—; es la precondición del llamador de ADR 003 §4.4, y el módulo publica
`$0.00` en lugar de inventar una proporción.

**Riesgo asumido.** La lectura (ii) es una interpretación, no texto literal: si la AEAT o una consulta vinculante
fijan que sin ventas en los tres períodos el techo es ilimitado —«hasta el importe necesario» sin porcentaje—,
se enmienda este ADR y el tipo de la salida pasa a `optional of money` con `Absent`, que es la alternativa que
§3.e.4 prefiere cuando la ausencia es la respuesta correcta.

### 7. La chuleta de reglas duras pasa a decir «deducción en cuota»

La línea del `CHEATSHEET` de `scripts/orchestrate_wave2.py` que los prompts inyectan a Coders y Oracles decía
«Suelo `$0` en toda deducción y en **cada sumando** por separado (ADR 003 §4.1)». Esa redacción nació para las
deducciones autonómicas en cuota de la Oleada 2 y leída sobre una base imponible contradice el apartado que cita
(§2.2). **Decisión:** pasa a «Suelo `$0` en toda deducción **en cuota** y en cada sumando por separado (ADR 003
§4.1); un gasto, una base o un sumando de la base negativos conservan su signo (ADR 023 §2)». No es una regla
nueva: es el texto que ADR 003 §4.1 ya fijaba, y el cambio no altera ningún prompt emitido —los que están en
vuelo ya se enviaron— ni el texto de `docs/WAVE2C_SAFETY_NET.md`, que se genera de otra tabla.

## Dudas del mismo lote que este ADR no cambia, y por qué

- **El techo del art. 14.9 cuando la proporción supera el 100 por ciento** (duda `baja` del Coder). Se decide en
  §1.3: la proporción no se acota en `[0, 1]`. La duda queda cerrada, no pendiente.
- **La clase del art. 14.9, párrafo segundo («dotaciones para la cobertura de gastos accesorios por
  devoluciones de ventas») y la del párrafo tercero (entidades de nueva creación)**: siguen fuera del `scope`,
  como documentó ADR 011 §10. El primero es el mismo cociente con otro objeto y el segundo cambia el conjunto de
  períodos del agregado; ninguno añade una magnitud que el ticket no tenga ya, y el segundo depende de la fecha
  de constitución, que no está en el módulo. `SalesReturnRiskProvision` es la clase del art. 14.3.d) —riesgo de
  devoluciones de ventas, expresamente no deducible— y no la del párrafo segundo del art. 14.9, que es un techo y
  no una clase; no hay contradicción entre los dos preceptos.
- **Los apartados 7 y 8** (provisiones técnicas de aseguradoras y fondo de provisiones técnicas de las sociedades
  de garantía recíproca, con su 75 por ciento): fuera del `scope` por ADR 011 §10, porque las «cuantías mínimas
  establecidas por las normas aplicables» remiten a normativa sectorial que no está en `sources/`.
- **El devengo posterior del art. 14.1 (`:622`) y del 14.5 (`:650`)** no se modela en el `scope`: el `scope`
  califica el gasto del período y el llamador lo invoca otra vez en el período en que se abone la prestación o se
  aplique la provisión. Se mantiene como lo congeló ADR 011.

## Consecuencias

1. **Recongelación de un solo ticket.** `docs/wave4_backlog/sociedades.json` actualiza la `catala_metadata` de
   `W4-IS-02` y su huella, que pasa de `566a33498b577ef3ec77d8dd9108eba721e45cbb8ce787edcb6c5c93d18a89d5` a
   `1c8721b15caf6584a459d7da42cacfcac700a3dddff2daa69dfddef084b4ec71`, la unión de los ocho módulos en
   `planner_freeze.catala_metadata` y su SHA-256, que pasa de
   `abd3ffc1d98cfff2f451c6ab13d3530e2f16904dedf6283ecc3aeb57db2e779b` a
   `64dcccf73893f33467c756abe44d2a48199f8457e4871dd2b488c68b46267b61`; `frozen_at` sigue en `2026-12-12`
   porque la recongelación es del mismo día que el ADR 011. Los otros siete tickets no cambian: sus módulos están
   en implementación y ni su interfaz ni su huella se tocan.
2. **Qué cambia en la interfaz de `W4-IS-02` (`Lis_provisions`):**

   | Declaración | Cambio |
   | :--- | :--- |
   | `LisProvisionClass` | Se añade `EquitySettledShareBasedPaymentExpense` (art. 14.6) junto a `CashSettledShareBasedPaymentExpense` (art. 14.3.e), que queda como el pago satisfecho en efectivo |
   | `LisProvisionDeduction` | Se añade la entrada `restructuring_refers_to_legal_or_contractual_obligations` (`boolean`, art. 14.3.c); comentarios que fijan el significado de `contributions_meet_article_14_2_requirements`, el alcance del booleano de la entrega de instrumentos y la conservación del signo |
   | `LisWarrantyProvisionLimit` | Ninguno de firma: comentario de contrato sobre la proporción y el techo; el techo se acota en `$0.00` y el cociente no se acota en `[0, 1]` |
3. **Notas y redondeos del ticket.** Las `notes` de `W4-IS-02` fijan el signo del reparto, el alcance del
   booleano del art. 14.2, la excepción de la letra c) del apartado 3, la clase del apartado 6 y la lectura del
   art. 14.9; las `rounding_notes` añaden que el reparto no redondea ni acota el signo y que el techo se acota
   en `$0.00` después de convertir a `money`.
4. **La metadata nueva tipa.** El bloque del ticket y la unión de los ocho se han pasado por
   `LD_LIBRARY_PATH= nix develop --command catala typecheck -I src/core` (Catala 1.3.2) desde la raíz del repo,
   como fichero temporal fuera del repo (`/tmp/lis_scratch/`), con `> Module Lis_scratch` (y `Lis_scratch_union`
   para la unión), `> Using Fiscal_types` y, en la unión, `> Using Fiscal_math` —que necesita el ticket de la
   escala—, y el bloque dentro de una valla ```` ```catala-metadata ````. Los dos terminan en «Typechecking
   successful!», con los avisos esperables de un bloque sin cuerpo (`output` declarado y no definido, entradas
   que solo usa el cuerpo). La comprobación es real y no un verde en vacío: el mismo comando con un tipo
   inventado (`content moneda_inventada`) falla con «Unknown built-in type».
5. **El Coder y el Oracle de `W4-IS-02` se relanzan.** El módulo gana un constructor y una entrada, y sus tests
   y los del Oracle necesitan el dato nuevo: los tres casos de `RestructuringProvision` con obligación legal o
   contractual y el caso del pago mediante entrega de instrumentos. El cierre del Planner
   (`docs/ticket_reports/W4-IS-02__planner.json`) lista las seis dudas con su resolución y el apartado que las
   decide, y sustituye al cierre anterior del mismo ticket.
6. **`src/` no se toca desde el Planner.** El esqueleto de `src/lis/2026/lis_provisions.catala_en.md` conserva la
   metadata anterior dentro de su valla y la huella anterior en su prosa hasta que el Coder pegue la nueva;
   `scripts/check_repo.py` no compara esos ficheros con el fragmento, así que la tanda no se rompe por el
   desfase, y la huella nueva es la que viaja en su prompt.
7. **Glosario.** `docs/glossary_proposals/W4-IS.md` añade el constructor nuevo y la entrada nueva, y corrige el
   recuento de constructores de la enumeración (de ocho a nueve).
8. **`sources/` no se toca:** ninguna redacción nueva y ninguna instantánea histórica; `MANIFEST.json` sigue
   igual.
9. **Riesgo asumido.** §1.1, §2.2, §5 y §6 son interpretaciones, no texto literal, y son las que un contribuyente
   discutiría: la lectura del cociente único frente a tres cocientes anuales, la conservación del signo en un
   reparto de gasto, la calificación del gasto por reestructuración exceptuado como deducible por la regla
   general y el valor del techo con divisor cero. Si el Manual práctico del Impuesto sobre Sociedades o una
   consulta vinculante fijan otro criterio, se enmienda este ADR y se recongela `W4-IS-02`. §2.1, §3 y §4 son
   lectura directa del precepto.
