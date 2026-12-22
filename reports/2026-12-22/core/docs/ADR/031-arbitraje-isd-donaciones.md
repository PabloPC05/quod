# ADR-031: Arbitraje de la Oleada 5 (ISD, donaciones) — el importe de la presunción del art. 4, el importe afectado del art. 17, el parentesco del art. 20.6, la tarifa del art. 21 y el suelo de la base gallega del art. 8.Dos.2

- **Fecha:** 2026-12-13
- **Estado:** Aceptado (el Planner de la Oleada 5B actúa como árbitro de las cinco escaladas del
  Auditor: **catorce** hallazgos en total, **seis** con `needs_adr: true` y **cinco** de severidad
  `alta`, repartidos así —`W5-ISD-02`, tres (una `alta` con `needs_adr`, una `media` y una `baja`);
  `W5-ISD-03`, dos (las dos `alta`, una con `needs_adr`); `W5-ISD-04`, una (`alta` con `needs_adr`,
  la que obliga a añadir un puerto a la spec congelada); `W5-ISD-05`, cuatro (una `alta` sin
  `needs_adr` que bloquea igual, dos `media` —una con `needs_adr`— y una `baja`); y `W5-ISD-GA-01`,
  cuatro (una `alta` y una `media`, las dos con `needs_adr`, y dos `bajas`)—)
- **Ámbito:** ISD (Ley 29/1987) arts. 4, 5, 9.1.b), 16, 17, 20.1, 20.5, 20.6, 20.7, 21 y 22, y art.
  8, apartados Uno y Dos, del Decreto Legislativo 1/2011 de Galicia. Enmienda la congelación de
  `Isd_donation_taxpayer` (`W5-ISD-02`), `Isd_donation_taxable_base` (`W5-ISD-03`),
  `Isd_donation_reductions` (`W5-ISD-04`), `Isd_state_tariff_and_tax` (`W5-ISD-05`) y
  `Galicia_isd_donation_reduction_rules` (`W5-ISD-GA-01`); **no** toca la de los otros seis
  tickets del fragmento
- **Fuentes:**
  - ISD (`legalize-es`) fijada en `sources/MANIFEST.json` como `ISD_29_1987`:
    `BOE-A-1987-28141`, commit `ecc4d995586c21893790b4a1b83594d88cdb9b58`, SHA-256
    `a25403afc576154f946eab21aafb8e82fd8030db477348a05034fa3ef370c2af`, 189.830 bytes. Todas las
    citas están comprobadas contra `sources/isd_29_1987/2026/BOE-A-1987-28141.md` y se dan por
    línea (`:NNNN`).
  - Galicia (`CCAA_GALICIA`) fijada en el mismo `MANIFEST.json` como `BOE-A-2011-18161`, commit
    `0cf377100bb14930bea220ecc7128940ffb15f5a`, SHA-256
    `d2a2c3753bc64c70008ab255b94021e42ac40ed934efca47a6aaf03e4c9504c3`, 397.961 bytes. Las citas
    del art. 8 se dan por línea de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md`.
  - `docs/ADR/003-convenciones-de-modelado.md` §3 (`money` frente a `decimal`, redondeo único) y §4
    (cuándo se acota a `$0`, precondiciones del llamador y conservación del signo).
  - `docs/ADR/012-dudas-planner-isd-donaciones.md` (§4 sujeto pasivo y presunciones, §5 base
    imponible, §7 reducciones estatales de la donación, §9 capa de Galicia): la congelación que este
    ADR enmienda en cinco puntos.
  - `docs/ADR/023-dudas-oracle-sociedades.md` §2: el precedente de método sobre el suelo `$0` —un
    sumando de base conserva su signo y el suelo alcanza a toda deducción **en cuota**, no a la base—
    y §2.4, que localiza la frase equívoca en la chuleta de `scripts/orchestrate_wave2.py`.
  - `docs/ADR/025-arbitraje-sociedades-is04-is05.md`: el precedente de forma —pregunta, decisión con
    cita literal, quién tenía razón, indicaciones separadas por rol— y el de recongelar solo los
    tickets afectados.
  - Los cinco cierres del Auditor (`docs/ticket_reports/<ticket>__auditor.json` en las ramas
    `wave-2c/W5-ISD-02/auditor`, `…/W5-ISD-03/auditor`, `…/W5-ISD-04/auditor`, `…/W5-ISD-05/auditor`
    y `…/W5-ISD-GA-01/auditor`) y los textos completos de las escaladas en
    `_target/wave_state_escalations/<ticket>__auditor.err` (solo lectura). El árbitro sí lee los dos
    lados —`AGENTS.md` §5.13 limita al Oracle, no al árbitro— y ha abierto el módulo y los dos
    ficheros de tests de cada ticket en el estado fusionado de `main`. Las indicaciones al Oracle de
    este ADR no citan ni describen el código ni los tests del Coder: solo llevan spec, BOE y casos
    calculados a mano.

## Contexto

La tanda `W5-A` del ISD de donaciones se fusionó en `main` y el Auditor ha devuelto cinco tickets.
Dos de los catorce hallazgos —las dos dudas de `W5-ISD-GA-01`— comparten una misma raíz que ya se
cerró dos veces en las oleadas anteriores: **la spec congelada no dice si un resultado intermedio se
acota en `$0`**, y cada rol leyó una cosa distinta. Los otros doce son huecos de interfaz de tres
clases:

1. **Un campo con dos significados posibles** (`non_deductible_debt_amount`, `presumed_taxable_base`,
   `obligation_to_pay_tax`): cada rol leyó uno distinto y ninguno de los dos está escrito en la spec.
2. **Un puerto que falta** (`donee_relationship_within_allowed_degrees` en el art. 20.6): el Coder no
   podía añadirlo y la omisión hace que el 95 por ciento se conceda a cualquier donatario, con
   propagación fuera del ISD por el art. 33.3.c) LIRPF.
3. **Un cableado del fragmento** (`IsdMultiplierCoefficient.gross_tax`) y **un texto legal no
   literal** en el fichero del Oracle (`art. 22.3.c)`).

Ninguna de las cinco escaladas llega con un «N fallidos de M» del cruce ciego: son hallazgos de
auditoría de texto, no de aritmética; el único de recuento de casos es el de §2.2. Por eso este ADR no
necesita el aparato de §2.6 del ADR 025: cada duda se decide contra el BOE y se cierra con las
indicaciones al rol que tiene que actuar.

## §1. La regla transversal del suelo `$0`, aplicada de una vez

**La pregunta, dos veces.** `W5-ISD-GA-01` (dudas 1 y 2, `alta` y `media`, las dos con `needs_adr`)
pregunta si la base del art. 8.Dos.2 puede resultar negativa —`galicia_isd_donation_reduction_rules.catala_en.md:212-213`
publica `Money.max of $0, (reduction_base_before_floor)`— y advierte de que las dos minoraciones de
la misma resta **no** se acotan, mientras que el módulo estatal de la misma tanda acota cada una por
separado con el argumento contrario (`isd_donation_taxable_base.catala_en.md:238-250` y `:265-268`:
«una carga o una deuda negativa no puede aumentar el valor neto»). Dos *scopes* que restan los
mismos dos importes legales tratan el mismo dato de forma opuesta.

**Lo que el texto dice, y lo que no dice.** Ni el art. 9.1.b) ni el art. 16 ni el art. 17 del ISD ni
el art. 8.Dos.2 gallego contienen una cláusula de no negatividad. El art. 9.1.b) ordena una
minoración:

> «b) En las donaciones y demás transmisiones lucrativas ''inter vivos'' equiparables, el valor neto
> de los bienes y derechos adquiridos, entendiéndose como tal el valor de los bienes y derechos
> minorado por las cargas y deudas que fueren deducibles.» (`:198`)

El art. 8.Dos.2 gallego ordena la misma resta sobre los mismos dos importes legales:

> «2. El porcentaje de reducción se aplicará sobre el resultado de deducir del valor del bien o
> derecho el importe de las cargas y gravámenes que contempla el artículo 12 de la Ley 29/1987, de 18
> de diciembre, así como la parte proporcional del importe de las deudas que sean deducibles de
> acuerdo con el artículo 17 de la misma ley, siempre que estos últimos se hubieran tenido en cuenta
> en la fijación de la base imponible individual del causahabiente.» (`:970`)

Comparemos con los cuatro preceptos que sí lo dicen, según ADR 003 §4.1: «el saldo resultante no
podrá ser negativo» (art. 20 LIRPF), «sin que pueda resultar negativa como consecuencia de tal
minoración» (art. 64 LIRPF) y sus dos parientes. Aquí no hay ninguna de esas frases.

**Decisión: la regla del proyecto sobre el suelo `$0` es una y se aplica igual a los dos módulos.**

1. **Un sumando de la base conserva su signo.** Las cargas y las deudas deducibles de los arts. 16 y
   17 —y sus equivalentes gallegas del art. 8.Dos.2— son sumandos de la base: entran y salen con el
   signo que el llamador acredita, sin `Money.max` por sumando (ADR 023 §2). Un importe negativo es
   un dato fuera de dominio y el *scope* no lo corrige ni lo esconde (ADR 003 §4.4).
2. **La base de cálculo conserva su signo.** Ni la base imponible del art. 9.1.b) ni la base de la
   reducción del art. 8.Dos.2 se acotan en `$0`. Ya lo dijo ADR 012 §5.6 para el art. 9.1.b) —«acotar
   donde la ley no lo manda oculta que las cargas superan el valor»— y la misma razón vale para la
   misma resta en el texto gallego: son dos implementaciones del mismo mandato legal y no pueden
   divergir.
3. **El suelo `$0` alcanza a toda deducción en cuota y a los importes que el texto declara no
   negativos**, y a nada más. La regla de las deducciones de la Oleada 2 de ADR 003 §4.1 se limita a
   «toda deducción **en cuota** (estatal o autonómica)» y precisa que «afecta a la deducción, no a la
   base»; la chuleta de `scripts/orchestrate_wave2.py` ya se corrigió en ese sentido (ADR 023 §2.4) y
   sigue siendo la que induce el error: el fichero del Oracle gallego razona, en su §2, «el ADR 003
   §4.1 manda suelo `$0` en toda deducción» sin la palabra «cuota».

**Quién tenía razón.** El **Auditor de `W5-ISD-GA-01`**, en la duda 1, y el **Coder y el Oracle de
`W5-ISD-GA-01`**, en la duda 2: la base no se acota, las minoraciones tampoco, y el que se aparta de
la regla es el módulo estatal `W5-ISD-03`, que acota cada minoración en `:240`, `:249` y otra vez en
`:268`. La corrección va en los dos sentidos y por eso hay trabajo para los dos roles en los dos
tickets.

**Lo que este ADR no reabre.** Los suelos de los **importes de las reducciones** ya calculados
—`IsdFamilyBusinessDonationReduction.family_business_reduction` y su gemelo del 20.7, redondeados con
`Money.max of $0, (valor * 95%)`— y el de `IsdDonationTaxableBaseReductions.taxable_base` no son
sumandos ni bases de cálculo: son la minoración de la base liquidable y la base liquidable misma, y
el art. 20.5 y la estructura del tributo no admiten una base liquidable negativa. Se quedan como
están, con su razón escrita, como excepción interpretativa documentada del ADR 003 §4.1. Tampoco se
tocan los suelos del art. 22.2 (`excess_amount`, `preexisting_wealth_difference`) ni el de
`tax_liability`, que son «el exceso» y una minoración en cuota.

## Parte 1 — `W5-ISD-02` (`Isd_donation_taxpayer`, arts. 4 y 5)

### 1.1. La presunción del art. 4.1 no cuantifica la base: `presumed_taxable_base` es `Absent` (duda 1, `alta`, `needs_adr`)

**La pregunta.** `presumed_taxable_base` se dispara con `presumption_of_lucrative_transmission`, que
incluye la presunción del art. 4.1, y en ese caso publica
`Present content transferred_assets_and_rights_value`
(`src/isd/2026/isd_donation_taxpayer.catala_en.md:190-193`). ¿Es el valor del art. 9.1.b) —y entonces
el módulo lo cita— o esa rama devuelve `Absent`?

**El texto, que distingue los dos apartados.**

> «1. Se presumirá la existencia de una transmisión lucrativa cuando de los registros fiscales o de
> los datos que obren en la Administración resultare la disminución del patrimonio de una persona y
> simultáneamente o con posterioridad, pero siempre dentro del plazo de prescripción del artículo 25,
> el incremento patrimonial correspondiente en el cónyuge, descendientes, herederos o legatarios.»
> (`:136`)

> «2. En las adquisiciones a título oneroso realizadas por los ascendientes como representantes de
> los descendientes menores de edad, se presumirá la existencia de una transmisión lucrativa a favor
> de éstos **por el valor de los bienes o derechos transmitidos**, a menos que se pruebe la previa
> existencia de bienes o medios suficientes del menor para realizarla y su aplicación a este fin.»
> (`:138`)

**Decisión.** `presumed_taxable_base` publica **solo el importe que el art. 4 cuantifica**, que es el
del apartado 2. Con la presunción del art. 4.1 la salida es **`Absent`**, y la base imponible de la
transmisión presumida se determina como en cualquier otra donación: por el art. 9.1.b) en
`IsdDonationTaxableBase` (`W5-ISD-03`). El booleano `presumption_of_lucrative_transmission` sigue
diciendo que la presunción existe; los dos datos son independientes y así el llamador distingue los
tres estados (sin presunción, presunción del 4.1 sin importe, presunción del 4.2 con importe).

**Fundamento.** (i) El apartado 1 presume «la existencia de una transmisión lucrativa» y **no fija
importe**; el apartado 2 presume lo mismo «**por el valor de los bienes o derechos transmitidos**».
La cláusula de cuantificación está en uno y no en el otro, y la diferencia está en el texto, no en la
interpretación. (ii) El importe que el módulo recibe —`transferred_assets_and_rights_value`, poblado
desde `IsdDonationAssetValue.asset_value`— es el valor del art. 9.2 y 9.3, **antes** de las cargas y
deudas del art. 9.1.b); aplicarlo a la presunción del 4.1 sería cuantificar la base imponible de una
transmisión con la magnitud anterior a su minoración. (iii) ADR 003 §4.2 prohíbe inventar cifras: la
base del 4.1 no es un dato que el precepto entregue, y el módulo no puede fabricarla por analogía con
el apartado siguiente. (iv) ADR 012 §4.1 ya definió `presumed_taxable_base` como «el "valor de los
bienes o derechos transmitidos" **del art. 4.2**»: era la spec la que se quedó corta, y la
implementación la desbordó.

**Alternativas descartadas.** Cuantificar el 4.1 con el valor del 4.2 (lo que hace el módulo): es la
magnitud equivocada en cuanto haya cargas o deudas deducibles y es una cifra que ningún precepto del
art. 4 fija. Añadir una segunda entrada con la base del art. 9.1.b): duplica en dos *scopes* la misma
magnitud y obliga a relanzar los dos roles por un dato que `W5-ISD-03` ya publica.

**Quién tenía razón.** El **Auditor**. El Oracle no asevera la base en el caso del art. 4.1 y deja
escrito que «el único importe que el art. 4 cuantifica es el del apartado 2», así que su lectura es
la correcta; lo que falta en su fichero es la aserción explícita de `Absent`.

### 1.2. `obligation_to_pay_tax` publica el requisito del art. 5.b) sobre una entrega ya calificada (duda 2, `media`, sin `needs_adr`)

**La pregunta.** `obligation_to_pay_tax equals recipient_is_physical_person`
(`:179`) afirma la obligación de pago en el vértice del art. 4.2 rebatido, donde la adquisición es
onerosa y el propio módulo publica `presumption_of_lucrative_transmission = false`. El Auditor pide
que el Planner acote el contrato antes de que el llamador lo encadene a la cuota.

**El texto.**

> «b) En las donaciones y demás transmisiones lucrativas «inter vivos» equiparables, el donatario o
> el favorecido por ellas.» (`:152`)

**Decisión.** `obligation_to_pay_tax` es la condición del art. 5.b) **una vez calificada la entrega
como donación o transmisión lucrativa «inter vivos» equiparable**: publica el requisito de la letra
—que el perceptor sea persona física— y no reclasifica la entrega, que es del llamador (ADR 012 §1 y
§2, con `W5-ISD-01`). El vértice del art. 4.2 rebatido no es un supuesto regulado de este *scope*:
es un caso en que el llamador no debe invocarlo, porque no hay título lucrativo. Se documenta en el
comentario del campo y no se añade entrada.

**Fundamento.** El art. 5.b) **nombra el sujeto pasivo de un título ya calificado** y no contiene
ningún hecho que permita comprobar la existencia de la donación: no hay registro, forma ni prueba que
el módulo pueda recibir sin duplicar la calificación de `W5-ISD-01`. Convertir la salida en la
negación de la presunción rebatida sería además un error material: la inmensa mayoría de las
donaciones no se presumen, se declaran, y `presumption_of_lucrative_transmission` vale falso en
ellas. Un dato fuera de dominio es del llamador (ADR 003 §4.4) y su contrato se escribe, no se
enmascara.

**Quién tenía razón.** Los **dos**, y ninguno de los dos tenía que corregir nada: comparten la
fórmula. Lo que faltaba era el contrato escrito, y eso es del Planner.

### 1.3. Indicaciones al Coder (`W5-ISD-02`)

1. Introducir en `src/isd/2026/isd_donation_taxpayer.catala_en.md` el bloque `catala-metadata` del
   fragmento recongelado (§Consecuencias).
2. Corregir `presumed_taxable_base`: la rama `Present content …` queda reservada a la presunción del
   art. 4.2; con la del art. 4.1 la salida es `Absent`. El comentario del `definition` pasa a citar
   el `:136` y el `:138` y a explicar por qué el importe no se traslada del 2 al 1.
3. Dejar `obligation_to_pay_tax` con la fórmula actual y añadir al comentario la precondición del
   llamador: el *scope* se invoca sobre una entrega ya calificada como lucrativa.
4. **No** tocar `taxpayer_kind`, `presumption_of_lucrative_transmission`,
   `presumption_duly_communicated` ni los contratos de las cinco entradas del art. 4.
5. Si el fichero de tests del Coder tiene un caso del art. 4.1 que fija la base en un importe, pasa a
   fijar `Absent`; si no lo tiene, añadirlo: es el vértice que el Auditor señaló.

### 1.4. Indicaciones al Oracle (`W5-ISD-02`)

Solo spec, BOE y cálculo a mano. El art. 4 distingue dos presunciones y **solo la del apartado 2
cuantifica** (`:136` frente a `:138`); el único importe que el art. 4 fija es «el valor de los bienes
o derechos transmitidos», y el de la presunción del apartado 1 se determina por el art. 9.1.b)
(`:198`), que es otra magnitud.

1. En el caso que ya tiene con la presunción del art. 4.1 cumplida y sin presunción del 4.2, añadir
   la aserción de `presumed_taxable_base = Absent`, que hoy no está. Es la expectativa independiente
   que el cierre del Auditor echaba en falta, y se deduce de `:136` sin mirar ninguna
   implementación.
2. No cambiar ninguna aserción de `obligation_to_pay_tax`: el art. 5.b) se refiere al donatario o al
   favorecido de una transmisión lucrativa, y la salida es el requisito de la letra, que ya está
   aseverado donde corresponde y deliberadamente no aseverado en el vértice rebatido.
3. Mantener la frontera del importe: `$0.00`, `$0.01` y el negativo del valor transmitido en la rama
   del art. 4.2, con el signo conservado (`:138` no acota) y con `Absent` —no `$0.00`— cuando no hay
   importe que publicar.

### 1.5. Indicaciones al Auditor (`W5-ISD-02`)

Comprobar que la rama del art. 4.1 no publica ningún `money` y que la del 4.2 sigue publicando el
valor transmitido, incluido el negativo; y que el comentario de `obligation_to_pay_tax` dice la
precondición, sin que el fichero de tests del Coder asevere la salida en el vértice rebatido.

## Parte 2 — `W5-ISD-03` (`Isd_donation_taxable_base`, arts. 9, 16 y 17)

### 2.1. `non_deductible_debt_amount` es el importe afectado por el párrafo segundo, no el importe no deducible (duda 1, `alta`, `needs_adr`)

**La pregunta.** `non_deductible_debt_amount` se calcula como
`Money.max of $0, (debts_amount - deductible_debts)` (`:257-258`) sin mirar si la deuda está
garantizada, y el comentario de `:255-256` lo extiende expresamente «también cuando la deuda no está
garantizada». ¿Es «el importe afectado por el párrafo segundo» o «el importe no deducible»?

**El texto.**

> «Del valor de los bienes donados o adquiridos por otro título lucrativo «inter vivos» equiparable,
> sólo serán deducibles las deudas que estuviesen garantizadas con derechos reales que recaigan sobre
> los mismos bienes transmitidos, en el caso de que el adquirente haya asumido fehacientemente **la
> obligación de pagar la deuda garantizada**.» (`:292`)

> «**Si no asumiese fehacientemente esta obligación** no será deducible el importe de la deuda, sin
> perjuicio del derecho del adquirente a la devolución de la porción de la cuota tributaria
> correspondiente a dicho importe, si acreditase fehacientemente el pago de la deuda por su cuenta
> dentro del plazo de prescripción del impuesto. Reglamentariamente se regulará la forma de practicar
> la devolución.» (`:294`)

**Decisión.** `non_deductible_debt_amount` es **el importe afectado por el párrafo segundo**: el de la
deuda cuando está garantizada con derechos reales sobre los bienes transmitidos y el adquirente **no**
la ha asumido, y `$0.00` en cualquier otro caso. Es lo que la `catala-metadata` congelada ya
declaraba («el scope publica el importe afectado»), y no es «el importe no deducible».

**Fundamento.** La hipótesis del párrafo segundo es «Si no asumiese fehacientemente **esta**
obligación», y «esta obligación» es la única que el párrafo primero nombra: «la obligación de pagar la
deuda **garantizada**». El párrafo primero exige dos cosas a la vez —garantía con derecho real sobre
los mismos bienes y asunción fehaciente— y el segundo regula el incumplimiento de la segunda, no del
conjunto: si la deuda no está garantizada, no hay «deuda garantizada» cuya obligación se pueda asumir
y el párrafo segundo no se aplica. Además el derecho de devolución que el párrafo segundo concede
tiene sentido económico solo en ese caso: el adquirente no dedujo la deuda, pagó el impuesto sobre el
valor bruto y, si acredita haber pagado la deuda de su bolsillo, recupera la porción de cuota
correspondiente. Con la deuda sin garantía no hay nada que el párrafo primero hubiera podido deducir y
la devolución que la salida describe no existe. ADR 012 §5.4 dejó escrito que el *scope* «publica
`non_deductible_debt_amount` y no inventa la devolución», pero no cerró el significado del importe, y
esa es la duda que este ADR resuelve.

**Quién tenía razón.** El **Auditor**, en las dos mitades del hallazgo: la implementación extiende el
párrafo segundo a un supuesto que no es el suyo y, con ello, el módulo que liquide devolvería una
porción de cuota que el art. 17 no concede.

### 2.2. La identidad `deductible + no deducible = deuda` no es del BOE, y con ella no se deduce ningún esperado (duda 2, `alta`, sin `needs_adr`)

**La pregunta.** Las expectativas del fichero del Oracle en los casos de deuda no garantizada salen de
una identidad del modelo —«de modo que `deductible_debts + non_deductible_debt_amount = debts_amount`
en todos los casos»—, que el art. 17 no formula en ningún sitio: con ella,
`Test_W5ISD03_Debts_Not_Secured_Not_Deductible` espera `$5,000.00` con la deuda asumida pero sin
derecho real y `Test_W5ISD03_Debts_Neither_Secured_Nor_Assumed` atribuye el importe al párrafo
primero, que no reconoce devolución.

**Decisión.** La identidad se retira del fichero. Deducidos del texto, los dos esperados son
**`$0.00`**: en el primer caso falta la garantía real que el párrafo primero exige; en el segundo
faltan las dos cosas, y el párrafo segundo no abre devolución a una deuda que nunca fue deducible.
El único caso con importe afectado es deuda garantizada y no asumida, y allí el esperado sigue siendo
el importe de la deuda (`:294`).

**Fundamento.** Que dos salidas sumen una entrada es una propiedad del modelo, no del precepto: el
art. 17 no reparte la deuda entre una parte deducible y otra afectada, sino que condiciona la
deducción y, **solo en el supuesto del párrafo segundo**, abre un derecho de devolución. Un caso
deducido de una identidad deja de ser una comprobación independiente: es la misma especulación
repetida en dos ficheros.

**Quién tenía razón.** El **Auditor**, y en contra del Coder también: la implementación devuelve el
importe de la deuda en los dos casos (§2.1). Los dos roles tienen que corregir.

### 2.3. Las dos minoraciones conservan su signo (§1)

Se aplica la regla transversal: `deductible_charges` (`:238-241`), `deductible_debts` (`:247-250`) y
las dos acotaciones de `net_value` (`:268`) pierden el `Money.max of $0`. Ni el art. 16 (`:286`) ni el
art. 17 (`:292`) declaran que la minoración no pueda ser negativa, y una carga o una deuda negativa es
un dato fuera de dominio del llamador. Es la corrección que deja los dos módulos de la tanda con la
misma regla para el mismo dato (§1 de este ADR).

### 2.4. Indicaciones al Coder (`W5-ISD-03`)

1. Pegar el bloque `catala-metadata` recongelado.
2. `non_deductible_debt_amount`: `$0.00` salvo en el caso de deuda garantizada y no asumida, donde es
   el importe de la deuda. El comentario cita el `:292` y el `:294` y dice que «esta obligación» es la
   del párrafo primero.
3. Quitar los **cuatro** `Money.max of $0` de las minoraciones (`:240`, `:249` y las dos de `:268`) y
   reescribir los comentarios: el signo se conserva porque el texto no manda lo contrario y un
   importe negativo es un dato fuera de dominio (ADR 003 §4.1 y §4.4, ADR 023 §2).
4. `taxable_base` sigue siendo `net_value`, sin suelo: no cambia.
5. Revisar en el fichero de tests del Coder los dos casos de deuda sin derecho real
   (`Test_Art17_Deuda_Sin_Derecho_Real` y `Test_Art17_Deuda_Sin_Garantia_Ni_Asuncion`), que hoy fijan
   el importe de la deuda en `non_deductible_debt_amount`: el esperado es `$0.00` en los dos. Y añadir
   el caso de carga negativa **con** los requisitos del art. 12 cumplidos, que hoy no existe y es la
   clase de entrada `negative_money` del ticket aplicada a esta salida.

### 2.5. Indicaciones al Oracle (`W5-ISD-03`)

Solo spec, BOE y cálculo a mano. El art. 17 tiene dos párrafos encadenados: el primero exige garantía
real sobre los mismos bienes transmitidos **y** asunción fehaciente de la obligación de pagar la
deuda garantizada (`:292`); el segundo regula el caso de no asumir «esta obligación», es decir la de
la deuda garantizada, y abre el derecho a la devolución de la porción de cuota de dicho importe
(`:294`). Ni el art. 16 (`:286`) ni el art. 17 acotan ningún importe en cero.

1. **Retirar la identidad** «`deductible_debts + non_deductible_debt_amount = debts_amount`» del
   texto del fichero: no es del precepto y es la que ha producido los dos esperados erróneos.
2. En los dos casos de deuda **sin derecho real** —asumida y no asumida— el esperado de
   `non_deductible_debt_amount` es **`$0.00`**: sin la garantía del párrafo primero no hay deuda
   garantizada, no hay obligación que asumir y no hay importe afectado. En el caso de deuda
   garantizada y no asumida el esperado sigue siendo el importe de la deuda.
3. En el caso de deuda **sin derecho real y asumida** el esperado de `deductible_debts` es `$0.00` y
   no hay ninguna otra salida con importe: el párrafo primero exige las dos condiciones a la vez.
4. Añadir un caso de **carga negativa con los requisitos del art. 12 cumplidos**: el art. 16 ordena
   deducir «el importe» y no acota, así que `deductible_charges` es negativo y la base del art. 9.1.b)
   sube. Es la clase de entrada `negative_money` del ticket, y sirve igual para la deuda deducible.

### 2.6. Indicaciones al Auditor (`W5-ISD-03`)

Vigilar los tres puntos: que el comentario del campo diga «importe afectado» y nombre las dos
condiciones, que no quede ningún `Money.max of $0` en las minoraciones (ni en el *scope* de importes
ni en `net_value`) y que ningún test del Oracle vuelva a deducir un esperado de una suma de salidas.

## Parte 3 — `W5-ISD-04` (`Isd_donation_reductions`, art. 20.6)

### 3.1. El 95 por ciento se concede «en favor del cónyuge, descendientes o adoptados»: falta el puerto y hay que recongelar (duda 1, `alta`, `needs_adr`)

**La pregunta.** La `catala-metadata` congelada no declara entrada de parentesco en
`IsdFamilyBusinessDonationReduction`, y `conditions_met` (`:162-166`) solo conjunta la exención del
Impuesto sobre el Patrimonio, la edad o la incapacidad, el cese y el mantenimiento. Consecuencia: con
las demás condiciones en verdadero, `family_business_reduction_applies` publica `true` y la reducción
del 95 por ciento en una donación a quien no es cónyuge, descendiente ni adoptado, y ese booleano es
el que ADR 012 §2 encadena como `assets_covered_by_article_20_6` para la ganancia del donante del
art. 33.3.c) LIRPF.

**El texto.**

> «6. En los casos de transmisión de participaciones "ínter vivos", **en favor del cónyuge,
> descendientes o adoptados**, de una empresa individual, un negocio profesional o de participaciones
> en entidades del donante a los que sea de aplicación la exención regulada en el apartado octavo del
> artículo 4 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, se aplicará una
> reducción en la base imponible para determinar la liquidable del 95 por 100 del valor de
> adquisición, siempre que concurran las condiciones siguientes:» (`:366`)

Compárese con el apartado 7, que sí lo modela:

> «7. La misma reducción en la base imponible regulada en el apartado anterior y con las condiciones
> señaladas en sus letras a) y c) se aplicará, en caso de donación, **a favor del cónyuge,
> descendientes o adoptados**, de los bienes comprendidos en los apartados uno, dos y tres del
> artículo 4 de la Ley 19/1991 […]» (`:382`)

**Decisión.** El parentesco del donatario es el **primer elemento del supuesto** del art. 20.6 y no una
condición de las letras a) a c) ni una presunción: se declara con una entrada booleana nueva,
`donee_relationship_within_allowed_degrees`, **con el mismo nombre que la del art. 20.7**, y entra en
`conditions_met` junto a las demás. Es el único caso de esta escalada en que la decisión exige cambiar
la interfaz congelada, y por eso el recongelado es real (§Consecuencias).

**Fundamento.** (i) La cláusula está en la oración principal del precepto, no en la enumeración de
condiciones, y el apartado 7 la repite palabra por palabra: el legislador quiso el mismo círculo de
donatarios en los dos apartados. (ii) Modelar la condición sin puerto es imposible: la composición
familiar no se deduce de ningún dato del *scope* ni de una presunción legal, y ADR 003 §4.2 prohíbe
inventarla. (iii) El error no se queda en el ISD: ADR 012 §2 encadena esta salida como
`assets_covered_by_article_20_6`, de modo que un falso positivo exime además la ganancia del donante
del art. 33.3.c) LIRPF. (iv) La simetría con el 20.7 impide que el mismo hecho se nombre de dos
maneras y que la duplicación de un puerto acabe en dos nombres distintos para el mismo concepto
(`docs/GLOSSARY.md`).

**Quién tenía razón.** El **Auditor**, y el defecto es del **Planner**: el Coder no podía añadir una
entrada (AGENTS.md §5.1 y §5.8) y ningún test de los dos ficheros cubre el caso `false`.

### 3.2. Indicaciones al Coder (`W5-ISD-04`)

1. Pegar el bloque `catala-metadata` recongelado: el *scope* `IsdFamilyBusinessDonationReduction`
   gana `input donee_relationship_within_allowed_degrees content boolean`, declarado **antes** de
   `donated_business_acquisition_value`, con el comentario del precepto que trae el bloque.
2. Incorporarlo a `conditions_met` con `and`, sin `label` ni `exception`: no es una excepción de nada y
   las condiciones del apartado concurren copulativamente.
3. Corregir el comentario de `conditions_met` («las cuatro condiciones del apartado»): el parentesco
   es del supuesto y las condiciones son las de las letras a) a c), más la exención del art. 4.8 de la
   Ley 19/1991 que el 20.6 exige en su oración principal.
4. Añadir al fichero de tests del Coder un caso con `donee_relationship_within_allowed_degrees = false`
   y las demás condiciones en verdadero: `family_business_reduction_applies` es `false` y la reducción
   `$0.00`.
5. `IsdHistoricalHeritageDonationReduction`, `IsdDonationTaxableBaseReductions` y los suelos de los
   dos importes de reducción **no** cambian (§1).

### 3.3. Indicaciones al Oracle (`W5-ISD-04`)

Solo spec, BOE y cálculo a mano. El art. 20.6 tiene dos partes: el supuesto —«transmisión de
participaciones "ínter vivos", **en favor del cónyuge, descendientes o adoptados**, de una empresa
individual, un negocio profesional o de participaciones en entidades del donante» a los que se aplique
la exención del art. 4.8 de la Ley 19/1991— y las condiciones de las letras a), b) y c) (`:366` a
`:380`), que concurren copulativamente. El art. 20.7 usa la misma fórmula de parentesco (`:382`).

1. Añadir un caso con todas las condiciones de las letras a) a c) en verdadero y
   `donee_relationship_within_allowed_degrees = false`: `family_business_reduction_applies` es
   `false` y `family_business_reduction` es `$0.00`. No hace falta ningún otro cambio de cifras: el
   95 por ciento del valor de adquisición de los casos que ya tiene con parentesco acreditado no se
   mueve.
2. Mantener el suelo `$0.00` del importe de la reducción y no confundirlo con la base de cálculo: el
   primero es la minoración de la base liquidable; la segunda, cuando exista en un *scope* de
   reducción autonómica, conserva su signo.
3. En los casos del art. 20.7, el parentesco se sigue acreditando con su propia entrada; los dos
   apartados comparten nombre de campo y no comparten *scope*.

### 3.4. Indicaciones al Auditor (`W5-ISD-04`)

Comprobar que el puerto nuevo está en el bloque `catala-metadata` del módulo con el nombre exacto del
fragmento, que `conditions_met` lo incluye con `and` y que el caso `false` está en los dos ficheros de
tests. Y que el comentario ya no dice que el apartado tenga cuatro condiciones sin nombrar el
parentesco.

## Parte 4 — `W5-ISD-05` (`Isd_state_tariff_and_tax`, arts. 21 y 22)

### 4.1. El art. 22.3.c) del fichero del Oracle no es literal: «herede» por «hereda» (duda 1, `alta`, sin `needs_adr`)

**La pregunta.** `src/isd/tests/test_isd_state_tariff_and_tax_oracle.catala_en.md:100` reproduce el
art. 22.3.c) como «el cónyuge que **herede** perciba», mientras que el texto fijado dice «el cónyuge
que **hereda** perciba» (`:513`). El bloque se presenta como «Texto fijado, copiado literalmente de
`sources/`».

**El texto.**

> «c) En el patrimonio preexistente se incluirá el valor de los bienes y derechos que el cónyuge que
> hereda perciba como consecuencia de la disolución de la sociedad conyugal.» (`:513`)

**Decisión.** Manda el texto fijado: el fichero del Oracle se corrige a «hereda». No hay nada que
interpretar ni cifra que cambie; es una divergencia de literalidad (AGENTS.md §1.1) en un fichero que
declara copiar el BOE.

**Fundamento.** El bloque del fichero del Oracle es la fuente con la que el propio Oracle calcula los
esperados del art. 22.3: si la transcripción se separa del precepto, la expectativa deja de estar
anclada en `sources/`. `check_legal_text.py` no lo detecta porque solo indexa ficheros con `> Module`
(los 350 módulos) y no los ficheros de test; el módulo, en cambio, lo copia bien
(`isd_state_tariff_and_tax.catala_en.md:144`), lo que confirma que es una errata de transcripción y no
una lectura distinta.

**Quién tenía razón.** El **Auditor**: la corrección es una palabra y va en el fichero del Oracle.

### 4.2. El art. 21.2 abre la tarifa estatal con **tres** condiciones, y la segunda se expresa con el tercer booleano (duda 2, `media`, sin `needs_adr`)

**La pregunta.** El módulo (`:284-289`) reúne cinco hechos y ninguno representa «o si aquélla no
hubiese asumido competencias normativas en materia de Impuesto sobre Sucesiones y Donaciones», que sí
figura en el párrafo copiado en `:117`; además el módulo (`:169`) y el fichero del Oracle (`:1137` y
`:2026`) afirman que el artículo abre la tarifa estatal «en dos supuestos» o «con dos condiciones»,
cuando el texto enumera tres.

**El texto.**

> «2. Si la Comunidad Autónoma no hubiese aprobado la escala a que se refiere el apartado anterior o
> si aquélla **no hubiese asumido competencias normativas** en materia de Impuesto sobre Sucesiones y
> Donaciones o no resultase aplicable a los sujetos pasivos la normativa propia de la Comunidad, la
> base liquidable será gravada a los tipos que se indican en la siguiente escala:» (`:430`)

**Decisión.** La condición se subsume en la tercera y se documenta la subsunción: una Comunidad que no
ha asumido competencias normativas sobre el ISD no tiene «normativa propia de la Comunidad» que
resulte aplicable, de modo que `regional_regulation_applicable = false` la expresa. **No se añade
entrada.** La prosa de los dos lados se corrige para decir tres condiciones, con la segunda subsumida
en la tercera, en lugar de dos.

**Fundamento.** (i) La equivalencia es material y no una comodidad: el supuesto de la segunda
condición y el de la tercera se refieren al mismo hecho jurídico —que rija la normativa autonómica—
visto desde su causa y desde su efecto. (ii) Añadir un booleano para un hecho que ya está expresado
por otro deja dos puertas para el mismo dato y admite la combinación incoherente «no ha asumido
competencias pero su normativa es aplicable». (iii) La regla de cierre del fragmento prefiere menos
entradas y más contrato escrito (ADR 012 §6 y §9). (iv) Lo que sí es un defecto es la cuenta: el
texto enumera tres supuestos y afirmar dos es una lectura incorrecta del precepto, aunque el
resultado numérico no cambie.

**Quién tenía razón.** El **Auditor**, en la cuenta de supuestos y en la falta de contrato escrito; y
los dos roles tienen que corregir su prosa, no sus cifras.

### 4.3. `IsdMultiplierCoefficient.gross_tax` no puede estar cableado siempre a la tarifa estatal (duda 3, `media`, `needs_adr`)

**La pregunta.** (1) Con la escala autonómica vigente, `gross_tax` publica `$0.00` (`:319-320`) y la
spec congelada cablea `IsdMultiplierCoefficient.gross_tax` a esa salida, de modo que en un territorio
con escala propia y sin coeficientes propios —combinación que los dos booleanos de la spec permiten—
`tax_liability` sería `$0.00` y desaparecería el impuesto. (2) `multiplier_coefficient`,
`tax_with_multiplier` y `tax_liability` se publican con la tabla estatal aunque la Comunidad haya
aprobado la suya. Pide decisión del Planner.

**El texto.**

> «1. La cuota tributaria por este impuesto se obtendrá aplicando a la cuota íntegra el coeficiente
> multiplicador en función de la cuantía de los tramos del patrimonio preexistentes que, conforme a lo
> previsto en la Ley 21/2001 […] hayan sido aprobados por la Comunidad Autónoma y del grupo, según el
> grado de parentesco, señalado en el artículo 20.» (`:488`)

> «2. Si la Comunidad Autónoma no hubiese aprobado el coeficiente o la cuantía de los tramos a que se
> refiere el apartado anterior, o no resultase aplicable a los sujetos pasivos la normativa propia de
> la Comunidad, se aplicará el que corresponda de los que se indican a continuación […]» (`:490`)

Y la cuota íntegra a la que se aplica el coeficiente es la del art. 21, que el art. 21.1 toma de la
escala autonómica y el art. 21.2 sustituye por la estatal solo en los supuestos de §4.2 (`:428` y
`:430`).

**Decisión.** Tres piezas, y ninguna añade ni quita puertos del código:

1. **`gross_tax` sigue valiendo `$0.00` cuando la tarifa estatal no rige.** Es la magnitud de la
   tarifa estatal, y cuando la Comunidad ha aprobado la suya el Estado no liquida cuota íntegra
   ninguna. `$0.00` no es un centinela de «no aplicable» —no hay magnitud ausente, hay una cuota
   estatal nula—, y por eso no se convierte en `optional`. El contrato se escribe: **el llamador toma
   la cuota íntegra aplicable del módulo de tarifa de la Comunidad**, que en esta oleada es
   `Galicia_isd_tariff` (y en Madrid, su módulo correspondiente).
2. **El cableado del fragmento se corrige**: `IsdMultiplierCoefficient.gross_tax` deja de declarar
   `from: W5-ISD-05` y pasa a ser un dato del llamador con su contrato escrito y `status: "pending"`
   (es un hueco de interfaz declarado a propósito). La cadena gallega ya hace lo correcto —el
   coeficiente autonómico de `W5-ISD-GA-06` recibe `Galicia_isd_tariff.gross_tax`—, así que el
   cableado solo faltaba donde el caso no existe todavía: un territorio con escala propia y
   coeficientes estatales.
3. **`multiplier_coefficient`, `tax_with_multiplier` y `tax_liability` siguen publicando las
   magnitudes de la tabla estatal**, y `excess_reduction` sigue valiendo `$0.00` cuando la Comunidad
   ha aprobado sus coeficientes: el coeficiente aplicable lo publica el módulo autonómico. Se
   documenta, no se cambia la aritmética.

**Fundamento.** (i) Un *scope* publica las magnitudes de su propio régimen: la tarifa estatal no
inventa la cuota de la escala autonómica que no le corresponde aplicar. (ii) El error que el Auditor
señala no está en el módulo sino en el **fragmento**, que declaraba un cableado incondicional para un
dato que depende de hechos que el llamador ya tiene. (iii) No se añade la salida
`state_tariff_applies`: es derivable de los cinco hechos que el llamador aporta, ningún test de los
dos ficheros la aseveraría hoy y añadirla obligaría a relanzar los dos roles por un dato que no
interviene en ninguna cifra; es la misma razón por la que ADR 025 §1.3 dejó los requisitos
cualitativos en el llamador. (iv) El fragmento no tiene ningún territorio con escala propia y
coeficientes estatales (Galicia y Madrid traen los suyos: ADR 012 §9 y ADR 021 §8), de modo que el
caso que se cierra es el del contrato, no el de una cifra.

**Quién tenía razón.** El **Auditor** contra el **Planner**: el módulo está bien y el cableado
congelado estaba mal. Ni el Coder ni el Oracle tienen que cambiar una cifra por esta duda.

### 4.4. Indicaciones al Coder (`W5-ISD-05`)

1. Pegar el bloque `catala-metadata` recongelado y corregir la prosa de la sección 3 del módulo: el
   art. 21.2 abre la tarifa estatal en **tres** condiciones, y la de «no haber asumido competencias
   normativas» se declara con `regional_regulation_applicable` en falso (`:169` y siguientes).
2. No cambiar la aritmética: `state_tariff_applies`, `state_scale` y `gross_tax` (`:280-320`) siguen
   como están, y `$0.00` sigue siendo el valor con la tarifa autonómica viva. El comentario pasa a
   decir qué significa ese cero y de dónde toma el llamador la cuota íntegra aplicable.
3. No cambiar `IsdMultiplierCoefficient`: `applicable_coefficient`, `tax_with_multiplier`,
   `excess_reduction` y `tax_liability` conservan su fórmula.
4. Dejar en el fichero de tests del Coder el caso de coeficientes autonómicos vigentes **tal cual**:
   no hay ninguna cifra nueva que esperar.
5. No tocar el texto legal del módulo: el `:144` ya es literal.

### 4.5. Indicaciones al Oracle (`W5-ISD-05`)

Solo spec, BOE y cálculo a mano. Dos correcciones de texto y ningún cambio de cifras.

1. **Literalidad.** El art. 22.3.c) dice «el cónyuge que **hereda** perciba» (`:513`), no «herede»:
   corregir la palabra en el bloque que reproduce el precepto y revisar de una pasada las demás
   transcripciones del fichero, porque es el único sitio del repo donde el texto del BOE no pasa por
   `check_legal_text.py`.
2. **Cuenta de supuestos.** El art. 21.2 enumera tres condiciones —escala no aprobada, competencias
   normativas no asumidas y normativa propia no aplicable— (`:430`) y el art. 21.3 añade tres
   supuestos propios (`:452`). El fichero dice «dos condiciones» en dos sitios; la segunda de las tres
   se declara con el booleano de la tercera, porque una Comunidad sin competencias no tiene normativa
   propia aplicable. El art. 22.2 sí abre la tabla con dos condiciones alternativas (`:490`).
3. **Cuota íntegra de la tabla estatal.** Cuando la Comunidad ha aprobado la suya, la cuota íntegra
   que se grava es la autonómica: al aseverar los casos del coeficiente se parte del importe que se
   entrega como cuota íntegra, sea estatal o autonómico, y no se espera `$0.00` de la tarifa estatal
   como si fuera una cuota nula. Los casos del art. 22.2 que ya tiene no cambian de cifra: el
   coeficiente y la cuota que aseveran son los de la tabla estatal cuando la tabla estatal rige.
4. **La regla del exceso del art. 22.2, párrafo final, solo opera con la tabla estatal viva** (`:490`
   y siguientes): con coeficientes autonómicos, la reducción del exceso es `$0.00`.

### 4.6. Indicaciones al Auditor (`W5-ISD-05`)

Comprobar que las tres citas del art. 21.2 y del 22.3.c) son literales contra `sources/` y que en el
módulo no queda ninguna afirmación «en dos supuestos» referida al art. 21.2. Y vigilar, como cuestión
de método, que el hueco de `check_legal_text.py` con los ficheros de test sigue abierto: mientras lo
esté, la literalidad de los bloques del Oracle se audita a mano.

## Parte 5 — `W5-ISD-GA-01` (`Galicia_isd_donation_reduction_rules`, art. 8)

### 5.1. La base del art. 8.Dos.2 no se acota en `$0` (duda 1, `alta`, `needs_adr`)

**La pregunta.** `reduction_base` publica `Money.max of $0, (reduction_base_before_floor)` sobre la
resta de `:204-206`, mientras el BOE ordena deducir sin declarar nada sobre el signo del resultado.

**El texto.** El art. 8.Dos.2 está citado en §1 (`:970`). No contiene ninguna cláusula de no
negatividad, y sus dos minoraciones son los mismos dos importes legales que el art. 9.1.b) estatal
resta para la base imponible.

**Decisión.** `reduction_base` **conserva el signo**: se publica la resta tal cual, sin `Money.max`, y
la `catala-metadata` pierde el `internal reduction_base_before_floor`, que se queda sin objeto. Un
resultado negativo es un dato fuera de dominio del llamador y se documenta como tal (ADR 003 §4.4).

**Fundamento.** Es la regla de §1 aplicada al pie de la letra: (i) el precepto no declara la no
negatividad; (ii) ADR 003 §4.1 acota solo donde la ley lo dice; (iii) ADR 012 §5.6 ya rechazó ese
recorte para la misma resta en el art. 9.1.b) —«acotar donde la ley no lo manda oculta que las cargas
superan el valor»—, y el texto gallego remite a los mismos arts. 12 y 17 de la Ley 29/1987; (iv) el
argumento del fichero del Oracle —«una base liquidable negativa no existe en la Ley 29/1987»— confunde
la base de cálculo de la reducción con la base liquidable del tributo: la primera no es una magnitud
que la ley publique como resultado, es el operando de un porcentaje. (v) Que el recorte se aplique
«una sola vez, al final de la resta» y no a cada sumando es la mitad correcta de la lectura: la otra
mitad —que la resta tampoco se acota— la fija este ADR.

**Quién tenía razón.** El **Auditor**. El Coder implementó lo que la spec decía y el Oracle dedujo sus
esperados de la misma lectura; los dos tienen que rehacer los casos que fijan el recorte.

### 5.2. Las dos minoraciones del apartado no se acotan, y esa es la regla general (duda 2, `media`, `needs_adr`)

**La pregunta.** `:204-206` resta `charges_and_encumbrances_amount` y
`proportional_deductible_debts_amount` sin `Money.max`, y los esperados lo fijan: cargas de
`-$500.00` dan base `$10,500.00` y deudas de `-$2,000.00` dan `$12,000.00`. El módulo hermano de la
tanda acota cada minoración por separado con el argumento contrario.

**Decisión.** La convención del módulo gallego es la correcta y pasa a ser la general (§1): una carga
o una deuda negativa es un dato fuera de dominio del llamador, se propaga con su signo y no se corrige
en el *scope*. El módulo estatal `W5-ISD-03` se alinea (§2.3).

**Fundamento.** (i) Ni el art. 8.Dos.2 ni los arts. 12 y 17 de la Ley 29/1987 dicen nada del signo de
los operandos. (ii) «Deducir un importe negativo es sumarlo» es aritmética, no interpretación, y el
llamador que la produce se equivoca (ADR 003 §4.4). (iii) El suelo `$0` sin cita es exactamente lo que
ADR 023 §2 desautorizó: «acotar falsea», y las únicas excepciones admitidas son las que el propio ADR
003 §4.1 documenta una por una.

**Quién tenía razón.** El **Coder y el Oracle de `W5-ISD-GA-01`**, que ya lo hacen así. El **Coder de
`W5-ISD-03`** es el que tiene que cambiar.

### 5.3. La incompatibilidad del 8.Uno alcanza a las leyes especiales, y hay que decirlo en la prosa (duda 3, `baja`)

**La pregunta.** La incompatibilidad alcanza también a «las consideradas en leyes especiales en
relación con este impuesto siempre que hubiesen sido establecidas en consideración a la naturaleza del
bien objeto de aquellas», pero el nombre del campo (`state_reduction_based_on_asset_nature`) y la nota
2 del módulo hablan solo de la reducción estatal de la Ley 29/1987.

**El texto.**

> «Las reducciones contempladas en este artículo son propias de la comunidad autónoma, siendo
> incompatibles, para una misma adquisición, entre sí y con la aplicación de las reducciones reguladas
> en la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones, **o con las
> consideradas en leyes especiales en relación con este impuesto** siempre que hubiesen sido
> establecidas en consideración a la naturaleza del bien objeto de aquellas.» (`:964`)

**Decisión.** El booleano cubre las dos familias —estatales y de leyes especiales— porque el precepto
las enuncia juntas bajo la misma condición («siempre que hubiesen sido establecidas en consideración a
la naturaleza del bien»), y la `catala-metadata` congelada ya cita la frase entera. **No se cambia el
nombre ni se añade entrada**: se amplía la nota del módulo para nombrar las leyes especiales y se
deja dicho que el llamador las incluye en la misma acreditación. El fichero del Oracle ya lo declara
expresamente.

**Quién tenía razón.** El **Auditor**, y la corrección es de prosa; el Coder la aplica.

### 5.4. Indicaciones al Coder (`W5-ISD-GA-01`)

1. Pegar el bloque `catala-metadata` recongelado: desaparece `internal reduction_base_before_floor` y
   el comentario de `reduction_base` fija el signo.
2. `reduction_base` pasa a ser la resta directa de `:204-206`, sin `Money.max` y sin el `internal`
   intermedio. El comentario cita el `:970` y el ADR 012 §5.6.
3. Reescribir el párrafo «Artículo 8.Dos.2. Base sobre la que se aplica el porcentaje» del módulo:
   hoy afirma que el suelo «lo manda la propia expresión "sobre el resultado de deducir"», y no lo
   manda.
4. Ampliar la nota 2 (la de la incompatibilidad) para nombrar también «las consideradas en leyes
   especiales en relación con este impuesto» (`:964`), sin cambiar el nombre del campo.
5. En el fichero de tests del Coder, los dos casos que hoy esperan `$0.00` con la resta negativa
   pasan a esperar el importe negativo (`-$0.01` y el que corresponda).

### 5.5. Indicaciones al Oracle (`W5-ISD-GA-01`)

Solo spec, BOE y cálculo a mano. El art. 8.Dos.2 manda aplicar el porcentaje «sobre el resultado de
deducir del valor del bien o derecho el importe de las cargas y gravámenes que contempla el artículo
12 de la Ley 29/1987 […] así como la parte proporcional del importe de las deudas que sean deducibles
de acuerdo con el artículo 17» (`:970`). No dice que el resultado no pueda ser negativo, y el art.
9.1.b) de la Ley 29/1987, que ordena la misma resta, tampoco (`sources/isd_29_1987/2026/BOE-A-1987-28141.md:198`).

1. Sin suelo: los cinco casos que hoy esperan `$0.00` con la resta negativa pasan a esperar el
   resultado exacto de la resta, céntimo a céntimo. Con los operandos que el fichero ya usa:
   `$1,000.00 − $1,000.01 − $0.00 = -$0.01`; `$1,000.00 − $2,500.00 − $0.00 = -$1,500.00`;
   `$50,000.00 − $30,000.00 − $20,000.01 = -$0.01`; `-$1,234.56 − $0.00 − $0.00 = -$1,234.56`;
   `-$0.01 − $0.00 − $0.00 = -$0.01`.
2. Retirar del texto del fichero la frase «el ADR 003 §4.1 manda suelo `$0` en toda deducción»: la
   regla de las deducciones alcanza a las deducciones **en cuota**, y esta es una base de cálculo.
   Retirar también la justificación del «punto de frontera inferior»: el umbral `$0` se prueba en
   `$0.00` y en `$0.01` (como ya hace `scripts/check_boundaries.py`) y el lado negativo se prueba con
   el resultado de la resta.
3. Los casos de cargas y deudas negativas se quedan como están: deducir un importe negativo lo suma,
   y la base sube.
4. No cambiar la puerta de la incompatibilidad del 8.Uno: su condición es la naturaleza del bien y
   alcanza a las reducciones estatales y a las de leyes especiales.

### 5.6. Indicaciones al Auditor (`W5-ISD-GA-01`)

Comprobar que no queda ningún `Money.max` en el módulo, que ni la prosa del módulo ni la del fichero
del Oracle vuelven a citar el ADR 003 §4.1 como fuente de un suelo de base, y que los cinco esperados
negativos son exactos al céntimo.

## Hallazgos de este lote que no se arbitran aquí

- **`W5-ISD-05` duda 4** y **`W5-ISD-GA-01` duda 4** (`bajas`): las filas `pendiente` de
  `docs/COVERAGE.md` y el encabezado de su sección son el paso manual del Integrador al cerrar la
  tanda, no un defecto de los ficheros del ticket. Este ADR no toca `docs/COVERAGE.md` ni regenera
  `docs/SYMBOLS_INDEX.md`.
- **La puerta de literalidad de los ficheros de test.** `check_legal_text.py` solo indexa ficheros con
  `> Module` y no los `test_*_oracle.catala_en.md`, que es por donde se coló el «herede» de §4.1. Se
  anota como deuda de herramientas para el Integrador; este ADR no modifica `scripts/`.
- **El art. 29 del ISD, el art. 23 bis y el art. 23** siguen fuera del alcance como los dejó ADR 012
  §5.5, §6 y §7. La regla del art. 20.6 del parentesco no reabre el 20.1 ni el 20.5.

## Consecuencias

1. **Recongelación real de cinco tickets.** `docs/wave5_backlog/isd_donaciones.json` actualiza la
   `catala_metadata` de cinco tickets, sus cinco huellas y la unión de los once en `planner_freeze`.
   `frozen_at` pasa a `2026-12-13`.

   | Objeto | Huella anterior | Huella nueva |
   | :--- | :--- | :--- |
   | `W5-ISD-02` (`Isd_donation_taxpayer`) | `ba6689ea9e62464eef158b1e6c9ebf205024eb314801d6a760c86d7936cb20ba` | `6e2fd256ca7de9114f600460b762567481837c54b3972ab56c2aa8877ad8a2c0` |
   | `W5-ISD-03` (`Isd_donation_taxable_base`) | `450a6a729683a65edc43a3b70e8f0025c9054c345124b4ca3d599050da30e116` | `027afff18bdef58a8b6c9d77e03068f8fd1268cb3156b1cbf9fff4cc76f318be` |
   | `W5-ISD-04` (`Isd_donation_reductions`) | `440116518ce3dd42b151c099df580e8bbde3ed7c43ae3f32d41ac94e11122b34` | `0f94ab2c065df5f3809afdc33bd841ff1228e223955645ff29b3970325c262d0` |
   | `W5-ISD-05` (`Isd_state_tariff_and_tax`) | `af8e352715fb84997a6ab7d472c68b971dbfcdc3d5d90d218961f3076aa4e394` | `1af42d8c253becd8dd1edff7bc0d871bdec21eb60c4a6537dfa39a0e8ac851b9` |
   | `W5-ISD-GA-01` (`Galicia_isd_donation_reduction_rules`) | `0d7f379bed754d6dc2d04b273b048a877c5acc84dc6d19a7f5a7b68dee14a971` | `e2ab10fc4cd444990d2b14829f6c2335f033c32b8840eba221d136103ce6fed3` |
   | `planner_freeze.catala_metadata` (unión de los once) | `97dba0f7963e978285513dcc421084ed964e98ad4b3a570e542169cd7a58e89b` | `a6c9be5c4fb0dbce8fb116ccb6b201581ccd447ca2803dad8faa436d4a0e91e5` |

   Los otros seis tickets del fragmento (`W5-ISD-01` y `W5-ISD-GA-02` a `GA-06`) no cambian: ni su
   interfaz ni su huella se tocan. La huella de `W5-ISD-01` que imprime el script de recongelado es la
   suya de siempre, y por eso no figura en la tabla.

2. **Un puerto nuevo y un cableado corregido, y nada más.** El único cambio de interfaz es la entrada
   `donee_relationship_within_allowed_degrees` de `IsdFamilyBusinessDonationReduction` (§3.1), que
   entra además en `consumes` con `status: "pending"` hasta que el Coder la escriba en el módulo. El
   cableado de `IsdMultiplierCoefficient.gross_tax` deja de apuntar a `IsdStateTariff.gross_tax` y pasa
   a ser dato del llamador con su contrato escrito (§4.3). De `GaliciaIsdDonationReductionRules`
   desaparece el `internal reduction_base_before_floor` (§5.1), que no es un puerto: `produces` y
   `consumes` de ese ticket no cambian. Ningún tipo cambia de `money` a `decimal` ni al revés, no se
   añade ninguna variante de enumeración y no se renombra ningún puerto.

3. **La metadata nueva tipa, y el módulo con ella también.** Las dos comprobaciones se han hecho con
   Catala 1.3.2, desde la raíz del repo, con ficheros temporales fuera del repo (`/tmp/p031/`) y
   `LD_LIBRARY_PATH= nix develop --command catala typecheck -I …`:

   - **El bloque congelado, aislado** (`/tmp/p031/tc/<Módulo>_scratch.catala_en.md`: `> Module
     <Módulo>_scratch`, `> Using Fiscal_types`, `> Using Fiscal_math` en el del art. 21 y en el de la
     unión, y el bloque dentro de una valla ```` ```catala-metadata ````): los cinco bloques y la
     unión de los once terminan en «Typechecking successful!», con los únicos avisos de variables
     «declared but never defined», que son los esperables en un bloque sin código. La unión se
     comprueba con `-I src/isd/2026 -I src/ccaa/2026/galicia`, que es donde viven los módulos que sus
     subscopes citan.
   - **El módulo entero con la metadata nueva pegada** (`/tmp/p031/full/`, la copia de cada
     `target_file` con su valla `catala-metadata` sustituida): `Isd_donation_taxpayer`,
     `Isd_donation_taxable_base`, `Isd_donation_reductions` e `Isd_state_tariff_and_tax` terminan en
     «Typechecking successful!» con el código que hoy está en `main`, de modo que la metadata nueva no
     rompe ninguna definición. `Galicia_isd_donation_reduction_rules` da **un** error, y es el que
     tiene que cerrar el Coder: `"reduction_base_before_floor": unknown identifier for a variable of
     scope GaliciaIsdDonationReductionRules`, porque el `internal` sale de la spec (§5.1) y su
     `definition` sigue en el fichero.
   - **El verde no es vacío:** la misma comprobación con un tipo inventado (`content moneda_inventada`
     en lugar de `content money` en `reduction_base`) falla con «Unknown built-in type».

4. **Notas y redondeos.** Las `notes` de `W5-ISD-03` fijan el significado del importe afectado del
   art. 17; las de `W5-ISD-04`, el parentesco como primer elemento del supuesto del 20.6; las de
   `W5-ISD-05`, las tres condiciones del art. 21.2 y la cuota íntegra que consume el coeficiente; las
   de `W5-ISD-GA-01`, el signo de la base gallega. Los `rounding_notes` de `W5-ISD-02` reescriben el
   sentido de `Absent`, los de `W5-ISD-03` añaden que las minoraciones conservan el signo y los de
   `W5-ISD-GA-01` retiran la mención al `Money.max`.

5. **A quién se relanza.** `W5-ISD-02`: Coder (rama del art. 4.1) y Oracle (aserción de `Absent`).
   `W5-ISD-03`: Coder (importe afectado y los cuatro suelos) y Oracle (dos esperados a `$0.00`,
   retirada de la identidad y un caso de carga negativa). `W5-ISD-04`: Coder (puerto nuevo y caso `false`) y
   Oracle (caso `false`). `W5-ISD-05`: Oracle (una palabra y la cuenta de supuestos) y Coder (prosa de
   las tres condiciones y del cero de `gross_tax`), sin ninguna cifra nueva. `W5-ISD-GA-01`: Coder
   (base sin suelo y nota del 8.Uno) y Oracle (cinco esperados negativos y la prosa).

6. **`src/` no se toca desde el Planner.** El esqueleto de cada módulo conserva la `catala-metadata`
   anterior dentro de su valla hasta que el Coder pegue la nueva; `scripts/check_repo.py` no compara
   esos ficheros con el fragmento, así que la tanda no se rompe por el desfase y la huella nueva es la
   que viaja en su prompt.

7. **`sources/` no se toca:** ninguna redacción nueva y ninguna instantánea histórica;
   `sources/MANIFEST.json` sigue igual. La Ley 19/1991 (exención del art. 4.8) y la Ley 58/2003 siguen
   sin fijar, y por eso el art. 20.6 y el plazo del art. 25 dejan el dato en el llamador.

8. **Glosario.** No hay constructores ni tipos nuevos; `docs/glossary_proposals/W5-ISD.md` no cambia.
   El único término nuevo es un nombre de campo, y es el que ya usaba el art. 20.7.

9. **Riesgo asumido.** §1, §2.1, §2.2, §3.1, §4.3 y §5.1 son lecturas y no texto literal, aunque las de
   §2.1 y §3.1 se apoyan en frases del precepto que no admiten la contraria sin contradicción («esta
   obligación» y «en favor del cónyuge, descendientes o adoptados»). La de §4.3 deja en el llamador una
   elección que el fragmento no puede comprobar. Si una consulta vinculante de la DGT o el Manual
   práctico de la AEAT fijan otro criterio —en particular sobre el importe afectado del art. 17 y sobre
   la suma del importe de la deuda no asumida—, se enmienda este ADR y se recongelan los tickets
   afectados.
