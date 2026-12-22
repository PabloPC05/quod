# ADR-030: Arbitraje de la Oleada 4C (Ley de Sociedades de Capital) — el signo de los sumandos de una base, el suelo `$0` y cinco lecturas que la spec congelada no fijaba

- **Fecha:** 2026-12-13
- **Estado:** Aceptado (el Planner de la Oleada 4C actúa como árbitro; cierra la duda con `needs_adr` de
  `W4-LSC-01` —severidad `alta`—, las de `W4-LSC-03` y `W4-LSC-04` —una por rol, la misma pregunta— y las
  de severidad `alta` de `W4-LSC-05` y `W4-LSC-06`, más el cruce en rojo de `W4-LSC-02`, y con ellas las
  siete dudas menores del mismo lote que dependen de las mismas lecturas)
- **Ámbito:** LSC arts. 4.1, 5, 217.1 a 217.3, 218.1 a 218.3, 219.1 y 219.2, 249.3 y 249.4, 273.1 a 273.3,
  274, 275, 277 y 326. **Enmienda la `catala-metadata` de seis tickets** (`W4-LSC-01` a `W4-LSC-06`) y
  **ninguna interfaz**: no se añade ni se quita un solo `input`, `output` o constructor ni cambia el tipo de
  ningún campo
- **Fuentes:**
  - LSC (`legalize-es`) fijada en `sources/MANIFEST.json` como `LSC_1_2010`:
    `sources/lsc_1_2010/2026/BOE-A-2010-10544.md`. Todas las citas están comprobadas contra ese fichero y se
    dan por línea (`:NNNN`).
  - `docs/ADR/003-convenciones-de-modelado.md`: §3.a (las comparaciones con porcentajes se hacen en
    `decimal`), §3.b (importes legales en `money`), §3.c (un solo redondeo), §4.1 (el suelo `$0` solo donde
    la ley lo dice y la regla de las deducciones en cuota) y §4.4 (las precondiciones son del llamador).
  - `docs/ADR/020-dudas-planner-lsc.md`: la congelación de los ocho módulos; §4 (el art. 4.1 conserva su
    párrafo segundo y su párrafo cuarto), §5 (las fracciones se comparan en `decimal` sin dividir y el umbral
    se publica en `money` con un solo redondeo), §7 (el fragmento publica importes y hechos, no la
    calificación fiscal), §8 («beneficios repartibles» es el máximo distribuible del art. 273.2) y §9 (del
    art. 249 solo entran los apartados 3 y 4; la retribución percibible queda acotada por lo previsto en el
    contrato).
  - `docs/ADR/023-dudas-oracle-sociedades.md` §2 y §2.4: la conservación del signo de un sumando de la base,
    y la procedencia de la frase «suelo `$0` en cada sumando por separado» —la chuleta de
    `scripts/orchestrate_wave2.py`, no el ADR 003—, que ese mismo ADR §7 corrigió.
  - `docs/ADR/025-arbitraje-sociedades-is04-is05.md`: el precedente de método —decidir desde el BOE, leer los
    dos lados del cruce, recongelar solo los comentarios de la spec y no la interfaz, y descontar el artefacto
    del aborto de los backends compilados—.
  - Los ocho cierres `docs/ticket_reports/W4-LSC-NN__{coder,oracle,auditor}.json` de las ramas
    `wave-2c/W4-LSC-NN/<rol>`, leídos **sin abrir el código del Coder** en las tareas que no son de cruce
    (`AGENTS.md` §5.2) y con los dos lados abiertos en las que sí lo son (`AGENTS.md` §5.13): el árbitro no
    es el Oracle y puede leer el módulo y los tests de las dos ramas.
  - El cruce ciego `python3 scripts/cross_check_wave2.py W4-LSC-02 --coder-branch wave-2c/W4-LSC-02/fix1
    --oracle-branch wave-2c/W4-LSC-02/oracle --json`, y el recuento propio del intérprete cuando los
    backends compilados abortan (§3.2).

## Contexto

La Oleada 4C cierra la Ley de Sociedades de Capital con ocho tickets y cuatro roles por ticket. Al llegar la
tanda al árbitro, seis tickets están bloqueados y dos de ellos ya han pasado por tres reintentos. Las causas
son cinco, y las cinco son de la spec o de un ADR, no del BOE:

1. **Una contradicción aparente entre dos ADR** en el mismo punto (`W4-LSC-03`, y de rebote `W4-LSC-04`):
   `ADR 003 §4.1` pide el suelo `$0` «en cada sumando por separado» y `ADR 023 §2` pide que un sumando de la
   base negativo conserve su signo. Las dos reglas se citan en el caso §1.13 del Oracle y dan importes
   distintos ($30,000.00 frente a $80,000.00).
2. **Dos lecturas de un importe legal que la spec no fija**: el suelo de la cuantía máxima del art. 277.b)
   (`W4-LSC-04`), el significado de `available_reserves_required` del art. 273.3 (`W4-LSC-03`) y el sentido de
   `shares_exceeding_agreement` del art. 219 (`W4-LSC-06`).
3. **Dos suelos `$0` que el texto no manda** en `W4-LSC-01`: sobre el sustraendo del párrafo cuarto del
   art. 4.1 y sobre los dos sustraendos del párrafo tercero.
4. **Una prohibición legal que el módulo aplica al total cuando el texto la aplica partida por partida**
   (`W4-LSC-05`, art. 249.4).
5. **Un cruce en rojo por el artefacto del aborto** (`W4-LSC-02`): el informe dice «49 fallidos de 51» y el
   desacuerdo real son tres aserciones.

## 0. Cómo se arbitró y la regla que resuelve el 80 por ciento del lote

### 0.1. El método

El árbitro (i) ha leído el texto fijado de cada artículo implicado; (ii) ha recalculado a mano cada cifra
discutida; (iii) ha leído los cierres de los tres roles y, en las tareas de cruce, los dos ficheros de tests
con su módulo; (iv) ha corrido el cruce ciego donde había un recuento que verificar; y (v) ha decidido con la
frase del precepto delante. Las cifras del arbitraje están en la tabla de §7.

Las partes van **por ticket** (`§1` = `W4-LSC-01`, `§2` = `W4-LSC-03`, `§3` = `W4-LSC-02`, `§4` = `W4-LSC-04`,
`§5` = `W4-LSC-05`, `§6` = `W4-LSC-06`), y `W4-LSC-03` va delante de `W4-LSC-02` porque la regla transversal de
§0.3 se decide sobre su caso: es el único donde los dos ADR se citan a la vez.

### 0.2. La contradicción entre el ADR 003 §4.1 y el ADR 023 §2 no existe: la frase que la crea no está en ninguno de los dos

`ADR 023 §2.4` ya dejó escrito de dónde salía la frase «suelo `$0` en toda deducción y en cada sumando por
separado (ADR 003 §4.1)»: **no está en el fragmento ni en el ADR 003**, es una línea de la chuleta de reglas
duras que los prompts inyectan al Coder y al Oracle (`scripts/orchestrate_wave2.py`, `CHEATSHEET`), escrita
para las deducciones autonómicas **en cuota** de la Oleada 2; leída sobre una base se convierte en lo
contrario de `ADR 003 §4.1`. El ADR 023 §7 la corrigió en el script y hoy la chuleta dice, literalmente:

> «Suelo `$0` en toda deducción **en cuota** y en **cada sumando** por separado (ADR 003 §4.1); un gasto, una
> base o un sumando de la base negativos **conservan su signo** (ADR 023 §2).» (`scripts/orchestrate_wave2.py:659-660`)

El texto de `ADR 003 §4.1` dice lo que dice el ADR 023: «Fuera de esos casos el signo se conserva y se ve»,
enumera los cuatro preceptos de la LIRPF que sí mandan acotar (arts. 20, 32.2.4.º, 50 y 64) y limita el suelo
de las deducciones a «toda deducción en cuota (estatal o autonómica)», precisando que «afecta a la deducción,
no a la base». **No hay contradicción que resolver: hay una cita mal transmitida que este ADR deja cerrada
para la LSC.** Los dos ficheros citados siguen vigentes sin enmienda.

### 0.3. La regla, en tres frases

**Decisión.** Para todo importe de la LSC:

1. **Un sumando (o sustraendo) de una base o de una cadena aritmética conserva su signo.** No se acota antes
   de operar. Acotar un sumando negativo no es una cláusula de no negatividad: es cambiar el resultado de una
   operación que el texto manda hacer con esa cifra.
2. **El suelo `$0` recae sobre el total, y solo cuando el texto lo manda**: porque el precepto lo dice de la
   salida («no podrá ser negativo», «no exceda», «no podrá exceder»), porque publica un **exceso** —un exceso
   negativo es una contradicción en los términos— o porque publica una **obligación de dar** que cesa al
   alcanzar una cifra («hasta que … alcance»).
3. **Una obligación expresada como «una cifra al menos igual al N por ciento de X» no se convierte en una
   obligación negativa cuando X es negativo**: el suelo `$0` recae sobre el porcentaje, porque «al menos
   −$200.00» no impone destinar nada y una reserva no se dota con cargo a pérdidas. Es la lectura que ya
   estaba congelada para el 10 por ciento del art. 274.1 en las `rounding_notes` de `W4-LSC-02`.

**Fundamento.** (i) `ADR 003 §4.1` solo autoriza el recorte «donde la ley lo dice» y con cita al lado; (ii)
`ADR 023 §2.2` y §2.4 fijan la conservación del signo con el mismo razonamiento —un componente de una base no
es una deducción en cuota—; y (iii) el motor de Catala redondea cada operación sobre `money` pero no altera el
signo, de modo que acotar un sumando es siempre una decisión de modelado, nunca una consecuencia del tipo.

**Consecuencias.** Esta regla decide §1.2, §1.3, §2.2, §3.2, §4.2 y §6.2 de este ADR —y su excepción del
punto 3, §1.5—, y es la que el Auditor de `W4-LSC-01` y el Oracle de `W4-LSC-03` estaban pidiendo por escrito.
No cambia ninguna interfaz: los suelos que se retiran están **dentro** de definiciones, y los que se quedan ya
estaban justificados.

### 0.4. Ninguna decisión de este ADR cambia la interfaz congelada

Ni un campo nuevo, ni una variante de enumeración, ni un cambio de `money` a `decimal`. La razón es
verificable y no una preferencia: `scripts/check_contracts.py` comprueba los `consumes`/`produces` de cada
ticket contra el bloque ```` ```catala-metadata ```` del módulo que ya vive en `src/`, de modo que una
interfaz nueva en el fragmento dejaría el repositorio en rojo hasta que el Coder escribiera el campo, y
`AGENTS.md` §5.8 impide al Planner tocar `src/`. **Lo único que cambia en la spec son comentarios**, que es
justo lo que `check_repo.py` no compara con `src/` (ADR 025 §5). El recongelado es real —cambia el SHA-256 de
cada ticket y el de la unión— y está en §8.

## Parte 1 — `W4-LSC-01` (auditor): la «diferencia» del art. 4.1 y el suelo del sustraendo

### 1.1. La pregunta

El Auditor rechaza el ticket con tres dudas, la primera de severidad `alta` y con `needs_adr`. El módulo
publica `partners_solidary_liability_amount` como `$3,000.00 − (Money.max of $0, share_capital)`: acota el
**sustraendo** en `$0` antes de restarlo. Con un capital suscrito de `−$1,000.00` devuelve `$3,000.00`; la
resta del texto da `$4,000.00`. El test del Coder fija `$3,000.00` como valor asentado y el Oracle deja el
caso sin afirmar y pide ADR.

### 1.2. Decisión: la diferencia se toma literal, con el signo del capital suscrito

> «En caso de liquidación, voluntaria o forzosa, si el patrimonio de la sociedad fuera insuficiente para
> atender el pago de las obligaciones sociales, **los socios responderán solidariamente de la diferencia entre
> el importe de tres mil euros y la cifra del capital suscrito**.» (`:171`)

**Decisión.** `partners_solidary_liability_amount = $3,000.00 − share_capital` cuando concurren las dos
condiciones (`rules_apply` y `equity_insufficient_to_meet_social_obligations`) y `$0` en otro caso. El suelo
`$0` recae sobre **el resultado**, no sobre el sustraendo: con capital suscrito `−$1,000.00` la diferencia es
`$4,000.00`, y con `−$500.00`, `$3,500.00`.

**Fundamento.** (i) El precepto nombra dos cifras y una resta, sin cláusula de no negatividad: «el importe de
tres mil euros» y «la cifra del capital suscrito». (ii) `ADR 003 §4.1` prohíbe acotar fuera de los supuestos
que enumera, y el art. 4.1 no está entre ellos; la cita que el propio módulo lleva en el comentario del
`scope` («la resta exacta de dos importes legales, acotada en `$0`») describe el suelo sobre el resultado y no
autoriza el del sustraendo. (iii) El suelo sobre el resultado es inocuo pero legítimo: con `rules_apply`
—capital estrictamente menor que `$3,000.00`— la diferencia es siempre positiva, así que no recorta nada y
solo documenta que la deuda no puede ser negativa.

**Quién tenía razón.** **El Auditor y el Oracle**, que coinciden en la cifra literal (`$4,000.00` en su caso
de `−$1,000.00`); el Coder debe corregir la definición y el esperado de su test
`Test_Lsc_Sub_Minimum_Capital_Rules_Responsabilidad_Capital_Negativo`.

**Lo que este ADR no hace.** No declara fuera de dominio el capital negativo: `ADR 003 §4.4` dice que un dato
fuera de dominio no se corrige ni se enmascara, y acotar el sustraendo es exactamente enmascararlo. Quien
llame con un capital que el art. 5 prohíbe recibe la cifra que la aritmética del precepto produce.

### 1.3. Segunda duda del Auditor: la distancia al umbral del párrafo tercero

El módulo calcula `reserve_amount_missing_from_threshold` como
`$3,000.00 − max($0, capital) − max($0, saldo de la reserva)`. La letra del texto:

> «Deberá destinarse a la reserva legal una cifra al menos igual al 20 por ciento del beneficio **hasta que
> dicha reserva junto con el capital social alcance el importe de tres mil euros**.» (`:169`)

**Decisión.** La distancia es `$3,000.00 − share_capital − legal_reserve_balance`, **con el signo de los dos
sustraendos**, y el suelo `$0` recae sobre el resultado —la obligación cesa al alcanzar la cifra, que es lo
que el «hasta que … alcance» manda—. Con capital `−$500.00` y reserva `−$100.00` la distancia es `$3,600.00`
y no `$3,000.00`.

**Quién tenía razón.** **El Auditor**. Ningún test discrimina hoy la diferencia (el único caso con las dos
entradas negativas espera `$200.00`, que es el 20 por ciento del beneficio y gana el mínimo en las dos
lecturas), y el propio Oracle escribe la fórmula sin los dos acotados: módulo y Oracle divergen en un dato que
nadie prueba, que es la peor clase de divergencia.

### 1.4. Tercera duda del Auditor: la «letra c)» del art. 4.1 no existe

El texto consolidado publica los cuatro párrafos del art. 4.1 (`:165`, `:167`, `:169`, `:171`) **sin letras**;
el módulo y el `threshold_articles` congelado citan una «letra c)» que no se puede comprobar contra
`sources/`. La decisión de fondo del `ADR 020 §4` es correcta y no cambia; lo que se corrige es la cita.

**Decisión.** Donde el fragmento y el módulo dicen «letra c)» se lee **«párrafo cuarto»** (la responsabilidad
solidaria) y donde dicen «la letra» a secas, **«párrafo tercero»** (la reserva del 20 por ciento). El Planner
corrige el `threshold_articles` del fragmento en este commit; el Coder corrige los comentarios del módulo y
el Oracle su nota de cabecera.

### 1.5. Segunda duda del Oracle (no del Auditor): el signo del 20 por ciento con beneficio negativo

El Oracle espera `−$200.00` de dotación con un beneficio de `−$1,000.00`; el módulo publica `$0.00`.

**Decisión.** `$0.00`. «Una cifra al menos igual al 20 por ciento del beneficio» no es una obligación de
destinar un importe negativo: con un resultado negativo la cota inferior es «al menos `−$200.00`», que
cualquier importe no negativo satisface, y una reserva no se dota con cargo a pérdidas. Es la misma lectura
que las `rounding_notes` de `W4-LSC-02` ya fijan para el 10 por ciento del art. 274.1, y la del §0.3.3.

**Quién tenía razón.** **El Coder**; el Oracle retira el esperado negativo.

#### Indicaciones al Coder

1. `partners_solidary_liability_amount`: quita el acotado del sustraendo y deja
   `Money.max of $0, (sub_minimum_capital_threshold - share_capital)`. Sin otro cambio.
2. `reserve_amount_missing_from_threshold`: quita los dos acotados internos y deja
   `Money.max of $0, (sub_minimum_capital_threshold - share_capital - legal_reserve_balance)`. Paréntesis en
   el segundo argumento de `Money.max` (chuleta).
3. `mandatory_reserve_endowment`: se queda como está —el suelo sobre el 20 por ciento es correcto (§1.5)—.
4. Sustituye «letra c)» por «párrafo cuarto» y «la letra» por «párrafo tercero» en los comentarios del módulo,
   y ajusta el comentario de `partners_solidary_liability_amount`, que hoy describe un acotado que el código
   no aplica.
5. Cambia el esperado de `Test_Lsc_Sub_Minimum_Capital_Rules_Responsabilidad_Capital_Negativo` a `$3,500.00`
   (capital `−$500.00`) o a `$4,000.00` (capital `−$1,000.00`), según el caso que ya tenga; y añade un caso
   con los dos sustraendos negativos en el párrafo tercero (capital `−$500.00`, reserva `−$100.00`,
   beneficio `$1,000.00` → distancia `$3,600.00`, dotación `$200.00`).
6. Pega en el bloque `catala-metadata` de su módulo la spec nueva de §8.1 —comentarios— **sin** cambiar
   ningún campo, y comprueba que su huella es la del fragmento.

#### Indicaciones al Oracle

1. El caso del capital suscrito negativo se calcula a mano desde `:171`: `$3,000.00 − (−$1,000.00) =
   $4,000.00`. **Afírmalo**; hoy dejas el caso sin aserto y el hueco lo llena el módulo.
2. Añade el caso `$3,000.00 − (−$500.00) = $3,500.00` para cruzar las dos magnitudes negativas del párrafo.
3. En el párrafo tercero, el umbral se calcula con **los dos** sumandos: saldo de la reserva **y** capital,
   con su signo. Un caso con capital `$2,000.00`, reserva `$999.99` y beneficio `$100.00` da distancia
   `$0.01` y dotación `$0.01`; con reserva `$1,000.00` da dotación `$0.00`.
4. La dotación del 20 por ciento con beneficio negativo es `$0.00` (§1.5): corrige el esperado negativo.
5. Corrige la cita de cabecera: el art. 4.1 tiene cuatro párrafos **sin letras**; no hay «letra c)».

#### Indicaciones al Auditor

1. La duda `alta` se cierra en §1.2 y la `media` en §1.3: en adelante, un `Money.max of $0,` **dentro** de una
   resta es un hallazgo salvo que el comentario cite el precepto que lo manda; el suelo legítimo envuelve el
   resultado entero.
2. La duda de la «letra c)» se cierra con el Planner (§1.4): no la reabras como hallazgo del Coder, pero
   comprueba que la cita del módulo ya dice «párrafo tercero» y «párrafo cuarto».
3. No rechaces por capital negativo: es un dato del llamador que el módulo no corrige (`ADR 003 §4.4`).

## Parte 2 — `W4-LSC-03` (coder y oracle): el signo de un sumando de la base

### 2.1. La pregunta

Los dos cierres —el del Coder y el del Oracle— llevan la misma duda con `needs_adr`, y es la que bloquea la
tanda. La especifica el Oracle así: «el ADR 003 §4.1 pide suelo `$0` … en cada sumando por separado y el ADR
023 §2 pide que un sumando de la base negativo conserve su signo». Con el ejercicio en pérdidas y reservas de
libre disposición positivas las dos lecturas dan importes distintos en §1.13: `$30,000.00` (`$80,000.00 −
$50,000.00`, signo conservado y suelo en el total) o `$80,000.00` (suelo aplicado al sumando negativo).

### 2.2. Decisión: §1.13 reparte `$30,000.00`, y no hay contradicción que resolver

> «1. La junta general resolverá sobre la **aplicación del resultado del ejercicio** de acuerdo con el
> balance aprobado.» (`:3127`)
>
> «2. Una vez cubiertas las atenciones previstas por la ley o los estatutos, sólo podrán repartirse
> dividendos **con cargo al beneficio del ejercicio, o a reservas de libre disposición**, si el valor del
> patrimonio neto no es o, a consecuencia del reparto, no resulta ser inferior al capital social.» (`:3129`)

**Decisión.** La base del reparto es `beneficio del ejercicio − dotación de la reserva legal + reservas de
libre disposición`, **sumando cada término con su signo**, y el suelo `$0` recae sobre el total y sobre la
salida publicada. Un resultado negativo resta: la pérdida del ejercicio se carga contra las reservas antes de
repartir, que es lo que manda el apartado 1 («aplicación del resultado»). Con `−$50,000.00` de resultado y
`$80,000.00` de reservas la base es `$30,000.00`, y el patrimonio neto tras el reparto, `$170,000.00`.

**Fundamento.** (i) El §0.2: la frase que crea la contradicción no está en el `ADR 003` y el `ADR 023 §7` ya
la retiró de la chuleta; la regla vigente es la del `ADR 023 §2`. (ii) Las dos fuentes del reparto que el
precepto nombra son «el beneficio del ejercicio» y «las reservas de libre disposición»: si el beneficio es
negativo no es una fuente, y el apartado 1 impide volatilizarlo, de modo que resta. (iii) Acotar el sumando
en `$0` deja repartir íntegras unas reservas que la pérdida se ha comido, que es un reparto contra el
patrimonio neto del párrafo primero. Todo lo demás del fichero (§1.15 y §1.16, reservas negativas que restan
y total acotado) ya aplicaba esta misma regla.

**Quién tenía razón.** **Los dos**, y por eso no hay nada que corregir en las cifras: la revisión 2 del Oracle
ya reparte `$30,000.00`, y el Coder ya resta el beneficio negativo. La divergencia que el informe del Oracle
atribuía a este eje era su propio error de la revisión 1, ya corregido. Lo que faltaba era la frase que fija
la prevalencia, y está en §0.2 y en la spec de §8.3.

### 2.3. Segunda duda del Oracle: `available_reserves_required` del art. 273.3 es el importe exigido, no el déficit

> «3. Se prohíbe igualmente toda distribución de beneficios a menos que **el importe de las reservas
> disponibles sea, como mínimo, igual al importe de los gastos de investigación y desarrollo** que figuren en
> el activo del balance.» (`:3133`)

**Decisión.** `available_reserves_required` es **el importe que las reservas deben alcanzar**: el saldo de
gastos de investigación y desarrollo del activo, con su signo. No es el déficit (`max(gastos − reservas, 0)`,
que ya tiene su propio hueco conceptual y no está en la interfaz). La condición es
`available_reserves >= available_reserves_required`, con `>=` porque el texto admite la igualdad («como
mínimo, igual»). Con `$80,000.00` de reservas y `$50,000.00` de gastos el importe exigido es `$50,000.00` y
no `$0.00`.

**Quién tenía razón.** **El Coder**; el Oracle ya asevera `$50,000.00` donde lo afirma y su propio §2.1 separa
las dos lecturas (`$50,000.00` frente a `$0.00`), así que puede afirmarlo también en los siete escenarios que
hoy deja sin aserto.

### 2.4. Tercera duda del Oracle: los beneficios imputados directamente al patrimonio neto y la holgura

> «A estos efectos, los beneficios imputados directamente al patrimonio neto no podrán ser objeto de
> distribución, **directa ni indirecta**.» (`:3129`)

**Decisión.** La holgura sobre el capital es el **menor de los dos límites** que el precepto impone:
`patrimonio neto − capital` (no repartir por debajo del capital) y `patrimonio neto − beneficios imputados
directamente al patrimonio neto − capital` (no repartirlos ni directa ni indirectamente). Se publica acotada
en `$0` porque es un tope, no un importe negativo. Con `$150,000.00` de patrimonio neto, `$100,000.00` de
capital y `$30,000.00` imputados, la holgura es `$20,000.00`.

**Fundamento.** Los dos límites son literales y la conjunción se resuelve con el mínimo. La forma
`patrimonio neto − capital − max($0, imputados)` que hoy calcula el módulo **es** ese mínimo cuando los
imputados son positivos, y cuando son negativos (una pérdida imputada a patrimonio neto) deja la holgura en
`patrimonio neto − capital`, que es el límite vinculante de los dos; no es un suelo inventado sobre un
sumando. El Coder puede escribirla como el mínimo explícito de los dos límites si le resulta más legible, sin
cambiar ninguna cifra.

**Quién tenía razón.** **El Coder**, y el Oracle puede afirmar §1.8 con `$20,000.00` y §1.9 con
`$100,000.00`.

#### Indicaciones al Coder

1. No cambies ninguna cifra de §1.13: `$30,000.00` y patrimonio neto resultante `$170,000.00` son correctos.
2. Añade al comentario de la base la frase del §2.2 (sumandos con su signo, suelo en el total) y cita
   `ADR 030 §0.3`; y en `net_assets_room_for_distribution`, cita los dos límites del inciso final del
   párrafo primero (§2.4) en lugar de describir el acotado como una cláusula de no negatividad.
3. `available_reserves_required` no cambia: documenta en su comentario que es **el importe exigido** (el
   saldo de gastos de I+D) y no el déficit.
4. Pega la spec nueva de §8.3 sin cambiar ningún campo.

#### Indicaciones al Oracle

1. El caso del ejercicio en pérdidas con reservas de libre disposición positivas se calcula a mano: la pérdida
   del ejercicio se aplica al resultado (art. 273.1) y **resta** de la base; solo el total se acota en `$0`.
   `$80,000.00` de reservas y `−$50,000.00` de resultado dan `$30,000.00`. Afírmalo.
2. Afirma `available_reserves_required` en todos los escenarios: es el saldo de gastos de investigación y
   desarrollo del activo, no el déficit. Con `$80,000.00` de reservas y `$50,000.00` de gastos, `$50,000.00`
   y distribución permitida.
3. Afirma la holgura del patrimonio neto: es el menor de `patrimonio neto − capital` y
   `patrimonio neto − beneficios imputados − capital`, acotado en `$0`.
4. Corrige en tu prosa la referencia a «suelo `$0` en cada sumando»: no es un ADR, es una línea de chuleta ya
   corregida (§0.2). La cita correcta es `ADR 003 §4.1` con `ADR 023 §2`.

#### Indicaciones al Auditor

1. La duda de signo no es un hallazgo del Coder: la base se suma con el signo de cada término y el suelo `$0`
   recae sobre el total (§2.2). Si ves un `Money.max of $0,` **dentro** de una suma de la base, es hallazgo; si
   envuelve el total o la salida, no lo es.
2. `available_reserves_required` del art. 273.3 es el importe exigido y no el déficit (§2.3): una salida con el
   saldo de gastos de I+D es correcta aunque no coincida con lo que falta para cubrirlo.
3. La holgura del patrimonio neto se calcula con los dos límites del inciso final del párrafo primero (§2.4); el
   `max($0, imputados)` interno no es una cláusula de no negatividad inventada, es el mínimo de los dos.
4. `net_assets_after_distribution` no se acota al capital: es un cálculo, no un límite (`ADR 020 §2`).

## Parte 3 — `W4-LSC-02` (fix1): «49 fallidos de 51», y las tres aserciones que sí fallan

### 3.1. La pregunta

La rama `fix1` del Coder aplica el hallazgo `alta` del Auditor —comparar en `decimal` los tres umbrales
porcentuales del capital— y el cruce contra el Oracle informa de **49 fallidos de 51 en los tres backends**.
¿Es un desacuerdo masivo, o el artefacto que este repositorio ya documentó dos veces?

### 3.2. Decisión: son tres aserciones, y tienen razón el Coder y el Auditor

**Decisión.** Las tres comparaciones que el precepto hace contra un porcentaje del capital se deciden en
`decimal` contra la fracción exacta, y el importe legal se publica en `money` con un solo redondeo. Es
exactamente lo que ya está escrito en `ADR 003 §3.a` («Toda condición del tipo «X supera el N % de Y» … se
evalúa en `decimal`, convirtiendo los dos importes con `decimal of`. Razón: `money * decimal` redondea a
céntimos **antes** de comparar y desplaza el umbral hasta un céntimo») y en `ADR 020 §5` (la comparación en
`decimal` multiplicando y nunca dividiendo, con el umbral publicado aparte en `money`).

El recuento, leído del cierre del Coder: **2 pasados y 49 fallidos** en cada backend compilado y **48 pasados
y 3 fallidos** con `clerk test --backend interpret`, sobre los **51 `#[test]`** que el árbitro ha contado en el
fichero del Oracle. Los clásicos `ocaml`, `python` y `c` abortan el fichero en la primera aserción fallida y
cuentan como fallidos los escenarios que no llegan a ejecutarse: es el mismo artefacto que documentan el
`ADR 025 §2.6` («18 fallidos» que eran 5) y el Oracle de `W4-IS-05`, y la prueba está en los propios números
—2 pasados, uno de ellos el primer escenario, y 49 «fallidos» de golpe—.

El árbitro no ha podido reproducir el cruce en esta máquina: `cross_check_wave2.py` quedó esperando una plaza
de `clerk` detrás de los demás agentes y no llegó a ejecutar los tests. Lo que sí ha hecho es **recalcular a
mano las tres aserciones** que el cierre declara en rojo —son las tres de la microescala, `:153`, `:179` y
`:844` del fichero del Oracle— y en las tres el Coder tiene razón:

| Caso | Capital | Porcentaje exacto | Importe publicado | Lectura literal |
| :--- | ---: | ---: | ---: | :--- |
| techo del art. 274.1 con capital de dos céntimos | `$0.02` | `$0.004` | `$0.00` | un saldo de `$0.00` **no** alcanza el techo |
| techo del art. 274.1 con capital de un céntimo | `$0.01` | `$0.002` | `$0.00` | un saldo de `$0.00` **no** alcanza el techo |
| art. 326 con capital de un céntimo | `$0.01` | `$0.001` | `$0.00` | un saldo de `$0.00` **no** cumple la condición |

**Fundamento.** El texto no dice que la reserva deba alcanzar un **importe en céntimos**: dice que alcance
«el veinte por ciento del capital social» (`:3149`) y «el diez por ciento del nuevo capital» (`:3547`). El
importe publicado es una comodidad del llamador —el importe legal, con su único redondeo—, no el umbral. Con
un capital de dos céntimos el veinte por ciento es `$0.004`, y ningún saldo expresado en céntimos lo alcanza:
la obligación de dotar no cesa, que es la consecuencia jurídica correcta de un capital por debajo del mínimo
legal del art. 4.1 (`$1.00`) y, por tanto, de un supuesto que solo un dato fuera de dominio puede producir.
Publicar el techo en `$0.00` y comparar contra `$0.00` haría que la reserva «alcanzara» el veinte por ciento
con saldo nulo, que es lo contrario de lo que dice el precepto.

**Quién tenía razón.** **El Coder y el Auditor**; el módulo no cambia. **El Oracle corrige tres
aserciones** a `false`. Y el recuento del informe no es de fiar: el número de fallidos de un backend
compilado no mide divergencias.

### 3.3. Las tres lecturas que el Oracle dejó sin afirmar

1. **`legal_reserve_reaches_ceiling` mira la reserva después de la dotación del ejercicio.** El precepto
   ordena destinar «hasta que esta alcance» el veinte por ciento (`:3149`): la pregunta es si con la dotación
   del ejercicio ya se ha llegado. Quien necesite el estado previo compara `legal_reserve_balance` con
   `legal_reserve_ceiling`, que son dos salidas del mismo *scope*. Caso discriminante: capital `$50,000.00`,
   saldo `$0.00`, beneficio `$100,000.00` → dotación `$10,000.00` y `true`.
2. **`legal_reserve_usable_for_losses` no depende de que el saldo esté por debajo del techo.** El art. 274.2
   restringe el destino de la reserva legal «mientras no supere el límite indicado» (`:3151`); el importe
   aplicable a compensar pérdidas es `min(max($0, saldo), max($0, pérdidas − otras reservas disponibles))` en
   los dos tramos —por debajo del techo, porque es el último recurso; por encima, porque la restricción ya no
   opera y la reserva se aplica como cualquier otra—, y el booleano `legal_reserve_within_ceiling` es el que
   publica en qué tramo está. Caso: capital `$50,000.00`, saldo `$10,000.01`, sin otras reservas, `$5,000.00`
   de pérdidas → `$5,000.00` y `within_ceiling = false`.
3. **`available_reserves_required` es el importe que las demás reservas deben cubrir**: las pérdidas, con su
   signo (el art. 274.2 no tiene cláusula de no negatividad y el `ADR 023 §2` conserva el signo). El déficit
   es el `internal available_reserves_shortfall`, que ya está en la interfaz.

### 3.4. El `internal reserve_ceiling` de `LscLegalReserveAvailability` no se retira

Con la comparación en `decimal` ninguna salida lo consume y `clerk typecheck` emite «Unused variable … does
not contribute to computing any of scope … outputs», sin dejar de dar «Typechecking successful!». **Se queda
declarado**: es el importe legal del techo, el llamador lo necesita en el contrato del art. 274.2 y retirarlo
cambiaría la interfaz congelada (§0.4). Un aviso de `typecheck` por un `internal` no consumido no es un
defecto de cálculo y no bloquea nada.

#### Indicaciones al Coder

1. El módulo de §3.2 está bien: **no toques las tres comparaciones**. Si el aviso de `internal` sin consumir
   te incomoda, no lo silencies cableándolo a una salida: eso reintroduciría la comparación en `money`.
2. Documenta en los comentarios las tres lecturas de §3.3 (después de la dotación; usable en los dos tramos;
   `available_reserves_required` es el importe exigido) y cita `ADR 030 §3.3` y `ADR 020 §5`.
3. Pega la spec nueva de §8.2 sin cambiar ningún campo.

#### Indicaciones al Oracle

1. Corrige a `false` las tres aserciones de la microescala: capital `$0.02` con saldo `$0.00` no alcanza el
   veinte por ciento (`$0.004`); capital `$0.01` con saldo `$0.00` tampoco (`$0.002`); y el art. 326 con
   capital `$0.01` y saldo `$0.00` no cumple (`$0.001`). El umbral es la **fracción exacta** del capital, no
   el importe en `money` que se publica.
2. Afirma `legal_reserve_reaches_ceiling` en los escenarios discriminantes, con la reserva **después** de la
   dotación del ejercicio.
3. Afirma `legal_reserve_usable_for_losses` en los dos tramos del art. 274.2 y `available_reserves_required`
   como el importe que las demás reservas deben cubrir (las pérdidas con su signo).
4. No midas el cruce por el número de fallidos de un backend compilado: aborta en la primera aserción.

#### Indicaciones al Auditor

1. El hallazgo `alta` está confirmado por el BOE y por `ADR 003 §3.a`; las tres aserciones que quedan en rojo
   son del Oracle y se corrigen en el lado del Oracle (§3.2). No devuelvas el ticket al Coder por ellas.
2. `internal` sin consumir y aviso de `typecheck` no es un hallazgo: es consecuencia de la congelación
   (§3.4). Si vuelve a aparecer, cítalo como nota, no como rechazo.

## Parte 4 — `W4-LSC-04` (coder y oracle): la cuantía máxima del art. 277.b) no tiene suelo

### 4.1. La pregunta

Los dos cierres llevan la misma duda con `needs_adr`: la spec congelada no dice si la cuantía máxima del
art. 277.b) se acota en `$0` cuando las deducciones superan los resultados obtenidos. Los casos 10 y 25 del
Oracle ya fijan la lectura con el signo conservado (`−$100.00` de máximo y `$100.00` de exceso con una
cantidad de `$0.00`), pero si el criterio fuera el suelo habría que tocar la spec y no los tests.

### 4.2. Decisión: se publica con su signo, y el suelo recae solo sobre el exceso

> «b) La cantidad a distribuir **no podrá exceder de la cuantía** de los resultados obtenidos desde el fin del
> último ejercicio, **deducidas** las pérdidas procedentes de ejercicios anteriores y las cantidades con las
> que deban dotarse las reservas obligatorias por ley o por disposición estatutaria, así como la estimación
> del impuesto a pagar sobre dichos resultados.» (`:3177`)

**Decisión.** `interim_dividend_maximum = resultados desde el cierre − (pérdidas anteriores + dotaciones
obligatorias + estimación del impuesto)`, **sin suelo**, con cada deducción y el resultado con su signo. El
suelo `$0` recae solo sobre `interim_dividend_excess`, que es la magnitud que el precepto nombra como
prohibición («no podrá exceder»). Con `$1,000.00` de resultados, `$600.00` de pérdidas, `$300.00` de
dotaciones y `$200.00` de impuesto, el máximo es `−$100.00`; una cantidad a cuenta de `$0.00` excede en
`$100.00` y la distribución no es admisible.

**Fundamento.** (i) El precepto es una resta de importes legales y no contiene cláusula de no negatividad; el
`ADR 003 §4.1` prohíbe acotar fuera de los supuestos que enumera. (ii) Acotar el máximo en `$0` haría
admisible un reparto de `$0.00` en un ejercicio en el que las cargas ya consumieron el resultado, y
convertiría un límite prohibitivo en un permiso. (iii) Que el máximo sea negativo es información que el
llamador necesita: dice cuánto falta, no cuánto sobra.

**Quién tenía razón.** **Los dos**: el Coder ya publica el signo y el Oracle ya lo asevera en los casos 10 y
25. Lo que faltaba era la spec, y por eso el recongelado de §8.4 solo añade el comentario.

### 4.3. Las tres dudas menores del mismo lote

1. **Una cuantía máxima negativa hace inadmisible incluso un reparto de `$0.00`.** Es correcto y literal:
   ninguna cantidad puede exceder una cuantía negativa, y el exceso es `$0.00 − (−$100.00) = $100.00` (§4.2).
   El texto no regula el caso, pero la aritmética del precepto sí lo decide; no hace falta spec nueva.
2. **`mandatory_reserve_endowment` es la suma de la reserva legal del art. 274.1 y las estatutarias.** El
   art. 277.b) dice «las reservas obligatorias por ley **o** por disposición estatutaria»: la entrada del
   llamador agrupa las dos. Se fija en el comentario de la spec (§8.4) para que ningún llamador omita la
   legal.
3. **`agreed_by_general_meeting_or_directors` funde los dos órganos y `sufficient_liquidity_statement` no
   publica el mandato de la memoria.** «Dicho estado se incluirá posteriormente en la memoria» (`:3175`) es
   un trámite documental posterior que no cambia ningún importe ni admite un campo en la interfaz congelada:
   se documenta como precondición del llamador (`ADR 003 §4.4`) y no se añade campo.

#### Indicaciones al Coder

1. No cambies la aritmética: el máximo con su signo y el suelo solo en el exceso es correcto.
2. Documenta en el comentario del máximo que no se acota (§4.2) y que `mandatory_reserve_endowment` es la
   suma de la legal y las estatutarias; cita `ADR 030 §4`.
3. Pega la spec nueva de §8.4 sin cambiar ningún campo.

#### Indicaciones al Oracle

1. Afirma el máximo negativo en todos los escenarios de deducciones que superan los resultados: con
   `$1,000.00` de resultados, `$600.00` de pérdidas, `$300.00` de dotaciones y `$200.00` de impuesto, el
   máximo es `−$100.00`; con una cantidad a cuenta de `$0.00`, el exceso es `$100.00` y la distribución no es
   admisible.
2. Añade los dos casos de frontera del máximo negativo: cantidad `−$100.00` (exceso `$0.00`, admisible) y
   cantidad `−$99.99` (exceso `$0.01`, inadmisible), que es el céntimo que separa «no exceder» de exceder.
3. Trata `mandatory_reserve_endowment` como la suma de la reserva legal y las estatutarias, y prueba un caso
   en que solo con la legal el reparto sería admisible y con las dos no.

#### Indicaciones al Auditor

1. La cuantía máxima del art. 277.b) **no** lleva suelo `$0` (§4.2): un importe negativo no es un hallazgo, es
   la resta literal del precepto y el llamador lo necesita para saber cuánto falta. El suelo que sí es
   obligatorio envuelve `interim_dividend_excess`.
2. Que un reparto de `$0.00` resulte inadmisible con un máximo negativo es la consecuencia aritmética del «no
   podrá exceder» y no una cobertura inventada (§4.3.1).
3. El estado contable de liquidez y la estimación del impuesto son hechos y datos del llamador: no se
   verifican contra un saldo de tesorería ni se recalculan con la LIS.

## Parte 5 — `W4-LSC-05` (auditor): el art. 249.4 prohíbe por partidas, no por el total

### 5.1. La pregunta

El Auditor rechaza con una duda `alta` y `needs_adr`: con `all_concepts_provided_in_contract = false` el
módulo publica `payable_executive_remuneration = $0` y declara no contractual todo lo devengado. La nota 7 del
propio módulo describe la lectura opuesta («deja fuera del contrato la retribución correspondiente a los
conceptos ausentes») justo antes de concluir que lo percibible es `$0`.

### 5.2. Decisión: lo que el contrato prevé se percibe; lo que no, no

> «3. Cuando un miembro del consejo de administración sea nombrado consejero delegado o se le atribuyan
> funciones ejecutivas en virtud de otro título, **será necesario que se celebre un contrato** entre este y la
> sociedad **que deberá ser aprobado previamente por el consejo de administración** con el voto favorable de
> las dos terceras partes de sus miembros.» (`:2619`)
>
> «4. En el contrato se detallarán todos los conceptos por los que pueda obtener una retribución por el
> desempeño de funciones ejecutivas, incluyendo, en su caso, la eventual indemnización por cese anticipado en
> dichas funciones y las cantidades a abonar por la sociedad en concepto de primas de seguro o de contribución
> a sistemas de ahorro. **El consejero no podrá percibir retribución alguna por el desempeño de funciones
> ejecutivas cuyas cantidades o conceptos no estén previstos en ese contrato.**» (`:2621`)

**Decisión.** El art. 249.4 es una prohibición **por partidas**: no se percibe la retribución *cuya cantidad o
concepto* no esté en el contrato, y sí se percibe la que sí está. Con la interfaz congelada, que solo aporta
el devengado total y la cuantía que el contrato prevé:

1. **Sin contrato aprobado por el consejo** (`contract_approved_by_the_board = false`): no hay «ese contrato»
   al que el párrafo cuarto remite, de modo que no hay nada previsto y lo percibible es `$0.00`. Es la
   lectura de `ADR 020 §9` y coincide con el art. 249.3 («será necesario que se celebre un contrato … aprobado
   previamente por el consejo»).
2. **Con contrato aprobado**: lo percibible es **lo devengado hasta la cuantía que el contrato prevé**,
   `min(devengado, cuantía prevista)`, con su signo; lo no contractual es el resto, `devengado −
   percibible`, de modo que **las dos salidas suman siempre el devengado**.
3. **`all_concepts_provided_in_contract` es un hecho del llamador** que califica el motivo: `true` cuando el
   contrato detalla todos los conceptos devengados; `false` cuando falta al menos uno, y entonces el importe
   de lo no previsto **ya está** fuera de la cuantía contractual, porque la cuantía prevista es la que el
   contrato detalla para los conceptos que cubre. El *scope* no lo lee para publicar un importe distinto: con
   este contrato de datos no hay cifra adicional que deducir de él, y no hay que inventarla.

**Fundamento.** (i) El pronombre relativo «cuyas» delimita la prohibición a la retribución afectada: el texto
no dice «el consejero no podrá percibir retribución alguna» a secas, dice «retribución alguna … cuyas
cantidades o conceptos no estén previstos». (ii) El párrafo primero del mismo apartado ordena que el contrato
detalle **todos** los conceptos, pero no sanciona con la nulidad del contrato su incumplimiento: la sanción es
la del párrafo segundo, partida por partida. (iii) El `ADR 020 §9` congeló la salida como «la retribución
percibible, acotada por lo previsto en el contrato», que es una acotación, no un interruptor.

**Quién tenía razón.** **El Auditor.** El Coder corrige la definición y los dos esperados de su fichero; el
Oracle corrige su caso del concepto no previsto.

**Ejemplos calculados a mano** (los tres primeros son los que cambian):

| Devengado | Cuantía prevista | Contrato aprobado | Conceptos | Percibible | No contractual |
| ---: | ---: | :---: | :---: | ---: | ---: |
| `$120,000.00` | `$100,000.00` | sí | no todos | `$100,000.00` | `$20,000.00` |
| `$120,000.00` | `$120,000.00` | sí | todos | `$120,000.00` | `$0.00` |
| `$120,000.00` | `$120,000.00` | no | todos | `$0.00` | `$120,000.00` |
| `−$2,000.00` | `$0.00` | sí | todos | `−$2,000.00` | `$0.00` |

### 5.3. Las otras cuatro dudas del cierre del Auditor

1. **La conformidad con la política de retribuciones** (`:2623`) no es un importe ni un hecho que la interfaz
   pueda publicar: se documenta como precondición del llamador. No cambia ninguna cifra.
2. **La indemnización por cese del art. 217.2.f)** exige que el cese «no estuviese motivado por el
   incumplimiento de las funciones de administrador» (`:2291`). La enumeración congelada no tiene variante
   para la salvedad: el llamador no clasifica como `SeveranceIndemnities` una indemnización de un cese
   incumplidor. Se escribe en el contrato de la entrada y en el comentario de la spec; no se añade variante.
3. **El signo del devengado negativo**: las dos salidas suman el devengado y **ninguna se acota por
   separado** —`payable` conserva el signo y `non_contractual` es la resta exacta—. Un devengo negativo es un
   dato fuera de dominio que se publica tal cual (`ADR 003 §4.4`), no una retribución no contractual. El
   Oracle puede afirmar `payable = −$2,000.00` con cuantía prevista `$0.00`.
4. **Las notas de consolidación del art. 217** citadas en el fichero del Oracle van alteradas (sin el enlace
   del BOE). Se restauran byte a byte desde `:2299-2301`: `check_legal_text.py` no lo abre, pero una nota
   presentada como texto fijado no puede ir recortada.

#### Indicaciones al Coder

1. `payable_executive_remuneration` pasa a ser: si el contrato no está aprobado por el consejo, `$0.00`; si
   lo está, `Money.min of executive_functions_remuneration, amount_provided_in_contract`.
2. `non_contractual_remuneration` es `executive_functions_remuneration - payable_executive_remuneration`, con
   el signo del devengado; el `internal non_contractual_amount` puede quedar como el exceso acotado en `$0`
   de la cuantía prevista, pero la salida debe ser la resta exacta que hace sumar el par.
3. Corrige la nota 7, que hoy describe la lectura parcial y luego la contradice, y documenta
   `all_concepts_provided_in_contract` como hecho del llamador que califica el motivo y no altera el importe
   (§5.2.3). Si el `typecheck` se queja de un `input` no consumido, no lo cablees a una salida: los `input`
   son el contrato del llamador y no tienen por qué entrar en una definición.
4. Ajusta los dos esperados de su fichero que hoy fijan el `$0` con concepto ausente y el devengo negativo
   con el par sumando.
5. Pega la spec nueva de §8.5 sin cambiar ningún campo.

#### Indicaciones al Oracle

1. El caso del concepto no previsto se calcula a mano desde `:2621`: la prohibición alcanza a la retribución
   *cuya cantidad o concepto* no esté en el contrato, no a todo el devengado. Con devengado `$120,000.00` y
   cuantía prevista `$100,000.00`, lo percibible es `$100,000.00` y lo no contractual `$20,000.00`.
2. Añade el caso con el devengado dentro de la cuantía prevista y un concepto ausente **declarado por el
   llamador con la cuantía coherente** (`$120,000.00` de devengado y `$100,000.00` de cuantía prevista): la
   parte prevista se percibe.
3. Sin contrato aprobado, `$0.00` y todo lo devengado no contractual (art. 249.3): ya lo tienes, se mantiene.
4. Con devengo negativo y cuantía prevista `$0.00`, afirma las **dos** salidas: percibible `−$2,000.00` y no
   contractual `$0.00`. El par suma el devengado (art. 249.4 con `ADR 023 §2`).
5. Restaura byte a byte las dos notas de consolidación del art. 217 desde `:2299-2301`, con su enlace.

#### Indicaciones al Auditor

1. La duda `alta` se cierra en §5.2: la prohibición del art. 249.4 es por partidas y el módulo no puede
   anular lo que el contrato sí prevé.
2. Un `input` booleano que no entra en ninguna definición no es un hallazgo si su comentario dice qué hecho
   del llamador califica (§5.2.3): la interfaz está congelada y el Planner no la cambia sin recongelar (§0.4).
3. Las notas de consolidación alteradas del fichero del Oracle son de severidad `baja` y van al Oracle, no al
   Coder.

## Parte 6 — `W4-LSC-06` (auditor): el exceso del art. 219 se mide contra el máximo acordado

### 6.1. La pregunta

El Auditor rechaza con una duda `alta` y `needs_adr`: cuando el sistema no es aplicable, el módulo publica
`shares_exceeding_agreement = Integer.max of (shares_assigned_in_the_year, 0)`, es decir, **todas** las
acciones asignadas exceden del acuerdo y el máximo acordado se descarta. Con previsión estatutaria ausente,
acuerdo presente, máximo de 1.000 acciones y 50 asignadas, publica 50 en vez de 0.

### 6.2. Decisión: el exceso es aritmético y la aplicabilidad se publica aparte

> «1. En la sociedad anónima, cuando el sistema de remuneración de los administradores incluya la entrega de
> acciones o de opciones sobre acciones, o retribuciones referenciadas al valor de las acciones **deberá
> preverse expresamente en los estatutos sociales y su aplicación requerirá un acuerdo de la junta general**
> de accionistas.» (`:2315`)
>
> «2. El acuerdo de la junta general de accionistas deberá incluir **el número máximo de acciones que se
> podrán asignar en cada ejercicio** a este sistema de remuneración, […]» (`:2317`)

**Decisión.** `shares_exceeding_agreement` es el **exceso aritmético sobre `maximum_shares_agreed`**, acotado
en `0`: `Integer.max of (shares_assigned_in_the_year − maximum_shares_agreed, 0)`, en los dos regímenes. La
falta de previsión estatutaria o de acuerdo **no inventa un exceso**: se publica en
`share_based_remuneration_applicable`, que es la salida que el ticket declara para ese hecho.

**Fundamento.** (i) El art. 219 no dice qué ocurre si se aplica el sistema sin previsión estatutaria: no
declara no contractuales las acciones asignadas ni anula el acuerdo. `ADR 003 §1.2.6` (cobertura inventada)
lo impide: una consecuencia que el texto no prevé no se puede deducir de su silencio. (ii) El único número
que el precepto nombra es el máximo acordado (`:2317`), y el exceso se mide contra él por definición. (iii) La
in aplicabilidad es un hecho con salida propia: si además el módulo contara como exceso todo lo asignado,
publicaría dos veces el mismo hecho con dos cifras incompatibles.

**Quién tenía razón.** **El Auditor.** El Coder corrige la definición y los dos esperados de su fichero; el
Oracle añade el caso que hoy no discrimina (todos sus escenarios de sistema no aplicable llevan cero acciones
asignadas).

**Casos calculados a mano:**

| Máximo acordado | Asignadas | Aplicable | Exceso |
| ---: | ---: | :---: | ---: |
| 1.000 | 50 | no (sin previsión estatutaria) | **0** |
| 1.000 | 1.200 | sí | **200** |
| 1.000 | 100 | no (sin acuerdo) | **0** |
| 0 | 10 | sí | 10 |
| 1.000 | 1.000 | sí | 0 |

### 6.3. La duda menor: dónde recae el suelo `$0` en la cadena del art. 218.3

El Auditor señala que la prosa del Oracle describe el paso 3 como
`profit_available_for_sharing = max($0, distributable_profit − reservas − dividendo)` mientras el remanente
conserva el signo y el suelo recae sobre la participación. La frase del precepto:

> «3. En la sociedad anónima, la participación solo podrá ser detraída de los beneficios líquidos y después
> de estar cubiertas las atenciones de la reserva legal y de la estatutaria y de haberse reconocido a los
> accionistas un dividendo del cuatro por ciento del valor nominal de las acciones o el tipo más alto que los
> estatutos hayan establecido.» (`:2309`)

**Decisión.** El remanente (`beneficios líquidos` menos las dos atenciones y el dividendo preferente) se
publica **con su signo** —es un importe que la ley nombra (`ADR 003 §3.c.2`) y no tiene cláusula de no
negatividad—, y el suelo `$0` recae sobre la **detracción**, que es lo que el precepto prohíbe que sea
negativa: no se detrae una participación negativa. Ningún valor esperado cambia; se corrige la prosa.

#### Indicaciones al Coder

1. `shares_exceeding_agreement` pasa a ser el exceso aritmético sobre `maximum_shares_agreed`, acotado en
   `0`, en los dos regímenes. El `internal shares_exceeding_agreed_maximum` puede quedar como la definición
   única y la salida aplicarla: no dupliques la fórmula.
2. Cambia los esperados `Test_Share_Based_Remuneration_No_Agreement` (máximo 1.000, 100 asignadas, no
   aplicable → **0**) y `Test_Share_Based_Remuneration_No_Bylaws` (máximo 1.000, 50 asignadas → **0**), y
   deja `Test_Share_Based_Remuneration_Zero_Maximum` en 10 (10 asignadas contra máximo 0).
3. Documenta que el suelo `$0` de la cadena del art. 218.3 recae sobre la detracción y no sobre el remanente,
   y cita `ADR 030 §6.3`.
4. Pega la spec nueva de §8.6 sin cambiar ningún campo.

#### Indicaciones al Oracle

1. El exceso del art. 219 es `max(asignadas − máximo acordado, 0)` aunque el sistema no sea aplicable: la
   falta de previsión estatutaria o de acuerdo se publica en `share_based_remuneration_applicable`.
2. Añade el caso discriminante que hoy falta: máximo acordado de 1.000, 50 asignadas y previsión estatutaria
   ausente → `share_based_remuneration_applicable = false` y `shares_exceeding_agreement = 0`. Y el simétrico
   con acuerdo presente y máximo de 1.000 con 1.200 asignadas → `200`.
3. En la cadena del art. 218.3, el remanente conserva su signo y el suelo `$0` recae sobre la participación
   detraída: corrige la prosa del paso 3, sin mover ningún valor esperado.

#### Indicaciones al Auditor

1. `shares_exceeding_agreement` es el exceso aritmético sobre `maximum_shares_agreed` en los dos regímenes
   (§6.2): un exceso de `0` con el sistema no aplicable **no** es un hallazgo, y contar como exceso todas las
   acciones asignadas sí lo sería (cobertura inventada, `ADR 003 §1.2.6`).
2. La aplicabilidad del art. 219 la publica `share_based_remuneration_applicable`; no exijas que el exceso la
   replique.
3. El suelo `$0` de la cadena del art. 218.3 recae sobre la detracción y no sobre el remanente (§6.3): un
   remanente negativo intermedio es correcto.

## 7. Las cifras del arbitraje

| Tarea | Rol | Pieza en disputa | Lectura que se fija | Quién tenía razón |
| :--- | :--- | :--- | :--- | :--- |
| `W4-LSC-01` | auditor | `partners_solidary_liability_amount` | `$3,000.00 − capital suscrito`, con el signo del capital (`−$1,000.00` → `$4,000.00`) | Auditor y Oracle |
| `W4-LSC-01` | auditor | `reserve_amount_missing_from_threshold` | `$3,000.00 − capital − saldo de la reserva`, con el signo de los dos sustraendos | Auditor |
| `W4-LSC-01` | auditor | cita «letra c)» | El art. 4.1 tiene cuatro párrafos sin letras | Auditor |
| `W4-LSC-01` | oracle | dotación con beneficio negativo | `$0.00` (suelo sobre el porcentaje) | Coder |
| `W4-LSC-01` | — | fronteras del art. 4 y del art. 5 y devengo | Sin cambio (`ADR 001` no se activa) | los dos |
| `W4-LSC-02` | fix1 | comparación de los tres umbrales | `decimal` contra la fracción exacta; importe legal en `money` | Coder y Auditor |
| `W4-LSC-02` | fix1 | recuento del cruce | 3 divergencias reales; 49 «fallidos» son el artefacto del aborto | Coder |
| `W4-LSC-02` | oracle | `reaches_ceiling`, `usable_for_losses`, `available_reserves_required` | después de la dotación; usable en los dos tramos; las pérdidas con su signo | Coder |
| `W4-LSC-03` | coder+oracle | signo del sumando negativo de la base (§1.13) | `$30,000.00`; no hay contradicción entre ADR 003 y ADR 023 | los dos |
| `W4-LSC-03` | oracle | `available_reserves_required` del art. 273.3 | el importe exigido (gastos de I+D), no el déficit | Coder |
| `W4-LSC-03` | oracle | holgura del patrimonio neto | menor de `PN − capital` y `PN − imputados − capital` | Coder |
| `W4-LSC-04` | coder+oracle | suelo de la cuantía máxima del art. 277.b) | sin suelo; `−$100.00` y exceso `$100.00` con cantidad `$0.00` | los dos |
| `W4-LSC-05` | auditor | art. 249.4 con concepto ausente | lo previsto se percibe: `$100,000.00 / $20,000.00` | Auditor |
| `W4-LSC-05` | auditor | par devengado / no contractual | suman el devengado, con su signo | Coder |
| `W4-LSC-06` | auditor | `shares_exceeding_agreement` | `max(asignadas − máximo acordado, 0)` en los dos regímenes | Auditor |
| `W4-LSC-06` | auditor | suelo de la cadena del art. 218.3 | sobre la detracción, no sobre el remanente | Coder |

## 8. Registro de la recongelación

Los seis bloques nuevos están en `docs/wave4_backlog/lsc.json`; el texto de cada uno es el anterior **más las
frases de comentario que citan este ADR**, sin una sola línea de declaración nueva, borrada o cambiada de tipo.
Las huellas son SHA-256 del texto exacto del bloque, como las calcula `scripts/check_repo.py`
(`backlog_fragments.digest`).

### 8.1. `W4-LSC-01` (`Lsc_minimum_capital`)

`06a25c1a88a3ebca39ec4f8edcca1e21ae57bcf6f42531242ded142df49c8079` →
**`0b561ff218a62f263d36014743d707efedf3320561204ab8a5a7d08192565e85`**. Cambia el comentario de
`LscSubMinimumCapitalRules`: «párrafo segundo y letras» pasa a «párrafos segundo a cuarto (el texto consolidado
no los numera con letras)» y se añade que los dos importes legales que se restan conservan su signo y que el
suelo `$0` recae sobre el resultado (§1.2 y §1.3).

### 8.2. `W4-LSC-02` (`Lsc_legal_reserve`)

`db474e4e1e1883a4de7d134e08ca531336d1ac43c20ec9f2cdcfc9d9e83aff6f` →
**`c6b11fad8e666e0bc3d07b8e87559ed824557774dc85118cfa12bd23e8eb2b3e`**. Cambian los comentarios de los tres
`scope`: `legal_reserve_reaches_ceiling` mira la reserva después de la dotación y la comparación se decide en
`decimal` contra la fracción exacta del capital; `available_reserves_required` es el importe que las demás
reservas deben cubrir y `legal_reserve_usable_for_losses` el mínimo del saldo y de lo que falta, en los dos
tramos del límite; la condición del art. 326 también se decide en `decimal` (§3.2 y §3.3).

### 8.3. `W4-LSC-03` (`Lsc_dividend_distribution`)

`ba3a5afc3f09a85cf92c7152e963611119da286ebd4806ba451f3a307099d5d1` →
**`ac582671f3eef07a7487c2428d94fc00f2c5f5c5e60ec8948fba0345fa8219d3`**. Cambian los comentarios de
`LscDividendDistributionLimit` —cada sumando de la base conserva su signo, el suelo `$0` recae sobre el total y
la holgura del patrimonio neto es el menor de los dos límites— y de `LscResearchAndDevelopmentDistributionLimit`
—`available_reserves_required` es el importe que las reservas deben alcanzar, no el déficit— (§2.2 a §2.4).

### 8.4. `W4-LSC-04` (`Lsc_interim_dividend`)

`55b3fc10da2d23664696a571f0a8c837d9270bdc4f227326d7943d41215496fc` →
**`6f312802e09db4023c08972c7d66a26cc072842bc554832644fa00d4a49ad458`**. Cambia el comentario de
`LscInterimDividendMaximum`: la cuantía no se acota en `$0`, se publica con su signo y el suelo recae solo sobre
el exceso, y la cuantía prevista de reservas obligatorias agrupa la legal y las estatutarias (§4.2 y §4.3).

### 8.5. `W4-LSC-05` (`Lsc_director_remuneration`)

`ecc77e5773c6fdbe7b0101bda6107b2fced2ab19249078374239120c06ccccb2` →
**`68e891aef7c9fde7af54ae68b7aedd02dfd1924f12bc378ea4e4bb536a4324b4`**. Cambia el comentario de
`LscExecutiveDirectorContract`: lo percibible es lo devengado hasta la cuantía que el contrato prevé, las dos
salidas suman el devengado, un concepto ausente no anula la parte prevista y sin contrato aprobado no hay
previsión alguna (§5.2).

### 8.6. `W4-LSC-06` (`Lsc_profit_sharing_remuneration`)

`9f42eb13f494415d4b9d4d2b6dd9e6c34c777b88fc29f8ca6be83cc928f9609a` →
**`ffaee9e695e02cb017e1030100b61bca7d939251f252bb3a79eab7d42833674f`**. Cambia el comentario de
`LscShareBasedDirectorRemuneration`: el exceso sobre el máximo acordado es aritmético y se acota en `0` sea o no
aplicable el sistema, y la falta de previsión o de acuerdo se publica en `share_based_remuneration_applicable`
(§6.2).

### 8.7. La unión de los ocho en `planner_freeze`

`65d9b2b41fc2f7dfc38a3b61f8b7c33acdbbf5405b5c01c9d0fe6e170966200b` →
**`46615805a2c091e495c550d80fc0f0f375262e706d1021a0c4236b3e1482545e`**. La unión se recompone como la suma
de los ocho bloques en el orden de `planner_freeze.module_order` separados por una línea en blanco —la misma
regla con la que estaba construida—, y `frozen_at` pasa a `2026-12-13`.

**Comprobación.** `python3 scripts/check_repo.py` recalcula las siete huellas y termina en verde, y
`python3 scripts/check_contracts.py` también, porque la interfaz no ha cambiado (§0.4). Los seis bloques
nuevos y la unión de los ocho se han pasado además por `catala typecheck -I src/core` (Catala 1.3.2) como
ficheros temporales fuera del repositorio (`/tmp/p030/tc/`), dentro de una valla ```` ```catala-metadata ```` y
con `> Module`/`> Using Fiscal_types`/`> Using Fiscal_math`: los siete terminan en «Typechecking successful!».
La comprobación no es un verde en vacío: el mismo comando con un tipo inventado (`content moneda_inventada`)
falla con «Unknown built-in type». El `catala typecheck` se ha lanzado desde el checkout principal porque este
worktree no tiene `_build/libcatala` poblado; el `src/core` es el mismo.

## Dudas del mismo lote que este ADR no reabre

- **`W4-LSC-03`, la reserva estatutaria y las atenciones estatutarias** (`ADR 020 §8` y el §1.3 del Oracle):
  la interfaz solo recibe la dotación de la reserva legal y añadir la estatutaria sería un campo nuevo
  (§0.4). Fuera de alcance, ya declarado en `ADR 020 §8`.
- **`W4-LSC-03`, la salvedad estatutaria del art. 275.1** («salvo disposición contraria de los estatutos»,
  `:3155`): laguna de cobertura declarada, ningún valor esperado depende de ella.
- **`W4-LSC-03`, el residuo del reparto entre socios** (duda `baja` del Coder): el cierre del reparto entre
  varios socios no está en el ticket.
- **`W4-LSC-04`, el estado contable del art. 277.a) y su inclusión en la memoria**, y **la estimación del
  impuesto**: hechos del llamador por `ADR 003 §4.2` y `ADR 020 §1`; no hay campo ni cálculo que añadir.
- **`W4-LSC-05`, la proporción razonable y los estándares de mercado del art. 217.4**: un juicio, fuera por
  `ADR 020 §1` y §7.
- **`W4-LSC-06`, el valor de mercado de las acciones del art. 219**: no es un dato de este ticket (`ADR 020
  §7`).
- **`W4-LSC-02`, la dotación con beneficio negativo del 10 por ciento**: ya estaba fijada en `$0.00` por las
  `rounding_notes` del ticket, sin cambio.

## Consecuencias

1. **Recongelación de seis tickets.** `docs/wave4_backlog/lsc.json` actualiza la `catala_metadata` de los seis
   tickets arbitrados y su huella, y la unión de los ocho en `planner_freeze`. **Solo cambian comentarios: no
   se añade ni se retira un `input`, un `output`, un `internal` ni un constructor, y ningún campo cambia de
   tipo.** Los otros dos tickets (`W4-LSC-07` y `W4-LSC-08`, ya cerrados) no se tocan.

   | Ticket | Huella anterior | Huella nueva |
   | :--- | :--- | :--- |
   | `W4-LSC-01` (`Lsc_minimum_capital`) | `06a25c1a88a3ebca39ec4f8edcca1e21ae57bcf6f42531242ded142df49c8079` | `0b561ff218a62f263d36014743d707efedf3320561204ab8a5a7d08192565e85` |
   | `W4-LSC-02` (`Lsc_legal_reserve`) | `db474e4e1e1883a4de7d134e08ca531336d1ac43c20ec9f2cdcfc9d9e83aff6f` | `c6b11fad8e666e0bc3d07b8e87559ed824557774dc85118cfa12bd23e8eb2b3e` |
   | `W4-LSC-03` (`Lsc_dividend_distribution`) | `ba3a5afc3f09a85cf92c7152e963611119da286ebd4806ba451f3a307099d5d1` | `ac582671f3eef07a7487c2428d94fc00f2c5f5c5e60ec8948fba0345fa8219d3` |
   | `W4-LSC-04` (`Lsc_interim_dividend`) | `55b3fc10da2d23664696a571f0a8c837d9270bdc4f227326d7943d41215496fc` | `6f312802e09db4023c08972c7d66a26cc072842bc554832644fa00d4a49ad458` |
   | `W4-LSC-05` (`Lsc_director_remuneration`) | `ecc77e5773c6fdbe7b0101bda6107b2fced2ab19249078374239120c06ccccb2` | `68e891aef7c9fde7af54ae68b7aedd02dfd1924f12bc378ea4e4bb536a4324b4` |
   | `W4-LSC-06` (`Lsc_profit_sharing_remuneration`) | `9f42eb13f494415d4b9d4d2b6dd9e6c34c777b88fc29f8ca6be83cc928f9609a` | `ffaee9e695e02cb017e1030100b61bca7d939251f252bb3a79eab7d42833674f` |
   | `planner_freeze.catala_metadata` (unión de los ocho) | `65d9b2b41fc2f7dfc38a3b61f8b7c33acdbbf5405b5c01c9d0fe6e170966200b` | `46615805a2c091e495c550d80fc0f0f375262e706d1021a0c4236b3e1482545e` |

   `frozen_at` pasa a `2026-12-13`, la fecha de este arbitraje. El detalle de cada recongelación está en §8.

2. **`threshold_articles` de `W4-LSC-01`.** El fragmento sustituye «letra c)» por «párrafo cuarto» y añade la
   cita del párrafo tercero (§1.4). No cambia ninguna huella —no forma parte de la `catala_metadata`— y
   ninguna comprobación lo compara con `sources/`, pero una cita que no se puede verificar es una cita falsa.

3. **`src/` no se toca desde el Planner.** El bloque ```` ```catala-metadata ```` de cada módulo conserva la
   spec anterior hasta que el Coder pegue la nueva; `check_repo.py` no compara esos bloques con el fragmento
   (`ADR 025 §5`) y `check_contracts.py` sigue en verde porque **la interfaz no cambia** (§0.4).

4. **`sources/` no se toca:** ninguna redacción nueva, ninguna instantánea histórica, `MANIFEST.json` igual.
   El `LSC_1_2010` fijado es el que se ha citado línea por línea.

5. **Glosario.** No hay constructores ni términos nuevos: `docs/glossary_proposals/W4-LSC.md` no cambia.

6. **A quién se relanza.**

   | Tarea | Relanzar | Qué corrige |
   | :--- | :--- | :--- |
   | `W4-LSC-01` | Coder | las dos restas del art. 4.1, dos esperados de sus tests y las citas (§1) |
   | `W4-LSC-01` | Oracle | el caso del capital negativo (afirmarlo) y la dotación con pérdidas (§1) |
   | `W4-LSC-02` | Oracle | tres aserciones de la microescala y las tres lecturas de §3.3 |
   | `W4-LSC-03` | Coder | solo comentarios y la spec; **ninguna cifra** |
   | `W4-LSC-03` | Oracle | afirmar lo que ya calcula bien; corregir la cita de la chuleta |
   | `W4-LSC-04` | Coder | comentarios y la spec; **ninguna cifra** |
   | `W4-LSC-04` | Oracle | dos fronteras del máximo negativo |
   | `W4-LSC-05` | Coder | `payable` y `non_contractual`, dos esperados y la nota 7 |
   | `W4-LSC-05` | Oracle | el caso del concepto ausente, el par con signo y las notas del art. 217 |
   | `W4-LSC-06` | Coder | `shares_exceeding_agreement` y dos esperados |
   | `W4-LSC-06` | Oracle | el caso discriminante de la previsión ausente y la prosa del art. 218.3 |

7. **Riesgo asumido.** §1.2, §1.5, §2.2, §3.2, §4.2, §5.2, §6.2 y §6.3 son lecturas y no texto literal,
   aunque §3.2 y §4.2 aplican reglas que ya estaban escritas (`ADR 003 §3.a` para la comparación en `decimal`
   y `ADR 003 §4.1` para el suelo) y §2.2 no admite la contraria sin contradecir el apartado 1 del art. 273. Si
   una consulta vinculante de la DGT fija otro criterio —en particular sobre el alcance de la prohibición del
   art. 249.4 cuando el contrato omite un concepto (§5.2) y sobre si el exceso del art. 219 se mide siempre
   contra el máximo acordado (§6.2)—, se enmienda este ADR y se recongelan los tickets afectados.
