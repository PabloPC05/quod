# ADR-045: el contrato del art. 249.4 — el importe no previsto se detrae y la conformidad con la política de retribuciones se acredita

- **Fecha:** 2026-12-15
- **Estado:** Aceptado y aplicado en esta misma rama (`review/lsc-remuneration-20261215`). Enmienda en
  un punto la interfaz que el ADR 030 §5.2.3 dejó congelada para `LscExecutiveDirectorContract`; el
  resto de la lectura por partidas del ADR 030 §5.2 se mantiene.
- **Artículos afectados:** LSC art. 249.3 (`:2619`) y art. 249.4, párrafos primero y último
  (`:2621` y `:2623`).
- **Módulo:** `src/lsc/2026/lsc_director_remuneration.catala_en.md` (`Lsc_director_remuneration`,
  W4-LSC-05).
- **Recongelación:** `docs/wave4_backlog/lsc.json`, ticket `W4-LSC-05`
  (`catala_metadata_sha256` de `68e891aef7c9fde7af54ae68b7aedd02dfd1924f12bc378ea4e4bb536a4324b4` a
  `413ff6531e3cbb6711ba3a876765687c5af7b3e1d7377c08b1f93cb1ed6d8fc2`), `consumes` de
  `LscExecutiveDirectorContract` reescrito (sale `all_concepts_provided_in_contract`, entran
  `unforeseeable_concepts_remuneration` y `contract_conforms_to_remuneration_policy`) y la unión de
  `planner_freeze` (`46615805a2c091e495c550d80fc0f0f375262e706d1021a0c4236b3e1482545e` →
  `1abe22c5ca66b3bf27071fb83038133fbeaef290125ad8177a408cee5737a185`, `frozen_at: 2026-12-15`).
- **Fuentes:**
  - LSC (`legalize-es`) fijada en `sources/MANIFEST.json` como `LSC_1_2010` (`BOE-A-2010-10544`,
    commit `71d07b76177e89a689b272407a8a08ec108cd77c`, SHA-256
    `69aaac37f3610071f461efe320e32fba1531b6ee68a1ec0145dbc00535e8c207`, 734.540 bytes). Todas las
    citas están comprobadas contra `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` y se dan por línea
    (`:NNNN`) y con `grep -c` cuando la duda es si una frase está o no está.
  - `docs/ADR/020-dudas-planner-lsc.md` §7 (el módulo publica importes y hechos, no la calificación
    fiscal) y §9 (del art. 249 solo entran los apartados 3 y 4).
  - `docs/ADR/030-arbitraje-lsc.md` §5.2 (la prohibición del art. 249.4 es por partidas y las dos
    salidas suman el devengado), §5.2.3 (el booleano de conceptos como hecho del llamador que no
    altera el importe: la parte que este ADR enmienda) y §5.3.1 (la conformidad con la política como
    precondición del llamador).
  - `docs/ADR/003-convenciones-de-modelado.md` §3.c.2 (`money` para el importe legal), §4.2 (las
    magnitudes acreditadas por el llamador) y §4.4 (los datos fuera de dominio se publican tal cual).
  - `docs/AUDIT_W4-LSC_2026-12-15.md` §3.1 y §6.1 (las dos citas que no eran el BOE, el `input` inerte
    y el `internal` sin uso).

## 1. La pregunta

El §3.1 del informe de auditoría dejó `W4-LSC-05` excluido con tres defectos localizados:

1. **Dos citas que no son el BOE.** El módulo citaba «será conforme con la política de retribuciones
   aprobada, en su caso, por la junta general» (falta «El contrato deberá») y presentaba entrecomillada
   como texto del art. 249.4 la frase «hasta la cuantía que el contrato prevé».
2. **Un `input` inerte.** `all_concepts_provided_in_contract` no intervenía en ninguna definición y
   `clerk typecheck` avisaba «Unused variable» (`:61`): el llamador podía declarar que el contrato no
   detalla todos los conceptos y percibirse íntegro lo devengado.
3. **La conformidad con la política de retribuciones no tenía entrada ni salida.** Era una
   precondición documentada del llamador y nada más, de modo que un contrato no conforme producía
   exactamente la misma salida que uno conforme.

El planteamiento de la reparación exigía decidir el contrato, no retocar la prosa: la interfaz de
`LscExecutiveDirectorContract` está congelada y su recongelación es lo que este ADR arbitra.

## 2. El texto, verificado

> «3. Cuando un miembro del consejo de administración sea nombrado consejero delegado o se le atribuyan
> funciones ejecutivas en virtud de otro título, será necesario que se celebre un contrato entre este y
> la sociedad que deberá ser aprobado previamente por el consejo de administración con el voto
> favorable de las dos terceras partes de sus miembros.» (art. 249.3, `:2619`)

> «4. En el contrato se detallarán todos los conceptos por los que pueda obtener una retribución por el
> desempeño de funciones ejecutivas, incluyendo, en su caso, la eventual indemnización por cese
> anticipado en dichas funciones y las cantidades a abonar por la sociedad en concepto de primas de
> seguro o de contribución a sistemas de ahorro. El consejero no podrá percibir retribución alguna por
> el desempeño de funciones ejecutivas cuyas cantidades o conceptos no estén previstos en ese
> contrato.» (art. 249.4, `:2621`)

> «El contrato deberá ser conforme con la política de retribuciones aprobada, en su caso, por la junta
> general.» (art. 249.4, párrafo último, `:2623`)

**Comprobación de las citas.** `grep -c "hasta la cuantía que el contrato prevé"` sobre el texto fijado
devuelve **0**: la frase no está en el BOE y no puede ir entrecomillada ni atribuida al precepto. Las
dos frases que sí están se citan por su línea: «cuyas cantidades o conceptos no estén previstos en ese
contrato» en `:2621` y «El contrato deberá ser conforme con la política de retribuciones aprobada, en
su caso, por la junta general» en `:2623`, con el verbo «deberá» y el sujeto «El contrato» que la cita
anterior perdía.

## 3. Decisión

### 3.1. Lo que se percibe es lo devengado por los conceptos previstos, sin el importe de los no previstos

El pronombre «cuyas» delimita la prohibición a la retribución afectada: el precepto no dice «el
consejero no podrá percibir retribución alguna» a secas, dice «retribución alguna … cuyas cantidades o
conceptos no estén previstos». La lectura por partidas del ADR 030 §5.2 se mantiene: lo que el
contrato prevé se percibe y lo que no, no. Lo que cambia es **cómo llega el hecho**: el párrafo primero
manda detallar «todos los conceptos» y el segundo prohíbe percibir lo que no esté previsto, así que el
dato que el módulo necesita no es un booleano sino **el importe devengado por los conceptos no
previstos**.

`unforeseeable_concepts_remuneration` (`content money`) es ese importe, aportado por el llamador. El
módulo no clasifica conceptos ni reparte el devengado: no tiene la lista de conceptos del art. 217.2
aplicada al contrato ejecutivo y fabricarla sería modelar un reparto que el texto no impone.

### 3.2. La base percibible

```
payable_executive_remuneration =
  if contract_approved_by_the_board and contract_conforms_to_remuneration_policy then
    Money.min of (executive_functions_remuneration − unforeseeable_concepts_remuneration),
                 amount_provided_in_contract
  else $0

non_contractual_remuneration = executive_functions_remuneration − payable_executive_remuneration
```

Cada pieza, con su apoyo:

| Pieza | Por qué |
| :--- | :--- |
| `contract_approved_by_the_board` como condición | Art. 249.3: «será necesario que se celebre un contrato … que deberá ser aprobado previamente por el consejo». Sin esa aprobación no hay «ese contrato» al que el párrafo cuarto remite (ADR 030 §5.2). |
| la resta de `unforeseeable_concepts_remuneration` | Art. 249.4: «no podrá percibir retribución alguna … cuyas cantidades o conceptos no estén previstos» (`:2621`). El importe no previsto se detrae aunque la cuantía global del contrato sea mayor que lo devengado: la prohibición es por partidas. |
| el techo `amount_provided_in_contract` | Art. 249.4: la retribución ejecutiva se detalla en el contrato; lo que excede de lo detallado no está previsto. Es la lectura del ADR 030 §5.2 y el techo que el llamador acredita. |
| la resta exacta de `non_contractual_remuneration` | Art. 249.4 con ADR 030 §5.2: las dos salidas suman el devengado y ninguna se acota por separado, de modo que un devengo negativo se publica con su signo (ADR 023 §2). |
| la condición de conformidad | Art. 249.4, párrafo último (`:2623`), según el §3.3. |

**Por qué el suelo `$0` desaparece de la salida.** Con la fórmula anterior, `non_contractual` se
calculaba como `Money.max of $0, (devengado − previsto)` y un `internal non_contractual_amount`
duplicaba esa cifra sin que ninguna salida la leyera (aviso «Unused variable», §6.1 del informe). Aquí
la salida es la resta exacta y el `internal` se retira: el suelo `$0` de la versión anterior solo
evitaba un exceso negativo que, con dos importes legales en `money`, no es un importe sino una
contradicción de los datos del llamador (ADR 003 §4.4), y acotarlo escondía la suma del par.

### 3.3. Un contrato no conforme con la política de retribuciones no sostiene percepción alguna

El párrafo último del art. 249.4 es imperativo —«El contrato **deberá** ser conforme con la política de
retribuciones aprobada, en su caso, por la junta general»— y habla de «El contrato» con artículo
determinado: el mismo «ese contrato» al que el párrafo anterior anuda la percepción. La consecuencia
que se adopta es que un contrato que no es conforme con la política no es el contrato que el precepto
reconoce, y sin él la retribución ejecutiva no queda amparada:

- **Es una condición del mismo contrato, no un requisito separado.** El art. 249.3 exige un contrato
  «aprobado previamente por el consejo» y el párrafo último exige que «sea conforme» con la política;
  los dos son requisitos imperativos del mismo título habilitante. Tratar la conformidad como un dato
  sin consecuencia dejaría el párrafo sin efecto en el único módulo del repositorio que lo transcribe.
- **El llamador acredita la conformidad; el módulo no la computa.** El módulo no lee la política de
  retribuciones —no está en `sources/` y su contenido es un acuerdo social— ni compara el contrato con
  ella. `contract_conforms_to_remuneration_policy` es un hecho acreditado, y con él entra en el cálculo
  lo único que el precepto permite calcular: si la retribución ejecutiva queda amparada o no.
- **Es una lectura, no una cita.** El precepto no dice «si el contrato no fuere conforme no se
  percibirá retribución alguna»: la consecuencia se deduce de que la percepción se anuda a «ese
  contrato» y de que el párrafo es imperativo. La lectura contraria —la no conformidad no afecta a la
  percepción y solo expone al consejo y al consejero a la responsabilidad del acuerdo— es posible y
  queda registrada como riesgo en el §5.1; lo que no es posible es publicar la misma cifra con las dos
  conformidades, que es lo que hacía la interfaz anterior.

### 3.4. Se retiran `all_concepts_provided_in_contract` y el `internal non_contractual_amount`

1. **`all_concepts_provided_in_contract` (booleano) sale de la interfaz.** El ADR 030 §5.2.3 lo
   mantuvo como hecho del llamador «que califica el motivo» sin consecuencia aritmética, y el §6.1 del
   informe comprobó que `clerk typecheck` avisa de él como variable no usada. Este ADR enmienda esa
   parte: el hecho del precepto que sí tiene consecuencia se modela con su importe
   (`unforeseeable_concepts_remuneration`), y dejar además un booleano que no se lee mantiene el
   defecto que la auditoría señaló. Los dos hechos no son equivalentes —el booleano dice si falta algún
   concepto y el importe dice cuánto se devengó por los que faltan— y el que el precepto necesita para
   calcular es el segundo.
2. **`internal non_contractual_amount` sale de la interfaz.** Ninguna salida lo leía (`:62` del aviso) y
   su fórmula (`max($0, devengado − previsto)`) duplicaba la de `non_contractual_remuneration` con otro
   suelo. La salida única es la resta exacta del §3.2.

### 3.5. Casos calculados a mano

| Devengado | No previsto | Previsto en el contrato | Aprobado | Conforme | Percibible | No contractual |
| ---: | ---: | ---: | :---: | :---: | ---: | ---: |
| `$120,000.00` | `$20,000.00` | `$100,000.00` | sí | sí | `$100,000.00` | `$20,000.00` |
| `$120,000.00` | `$20,000.00` | `$120,000.00` | sí | sí | `$100,000.00` | `$20,000.00` |
| `$120,000.00` | `$0.00` | `$150,000.00` | sí | sí | `$120,000.00` | `$0.00` |
| `$120,000.00` | `$0.00` | `$100,000.00` | sí | sí | `$100,000.00` | `$20,000.00` |
| `$120,000.00` | `$0.00` | `$120,000.00` | sí | **no** | `$0.00` | `$120,000.00` |
| `$120,000.00` | `$0.00` | `$120,000.00` | **no** | sí | `$0.00` | `$120,000.00` |
| `−$2,000.00` | `$0.00` | `$0.00` | sí | sí | `−$2,000.00` | `$0.00` |

Las cinco primeras filas son las que cambian respecto del ADR 030 §5.2: la segunda y la quinta no
existían con la interfaz anterior (la segunda daba `$120,000.00` percibibles y la quinta los mismos
`$120,000.00` que un contrato conforme).

## 4. Aplicación

1. **Módulo.** `LscExecutiveDirectorContract` pasa a los cinco `input` y dos `output` del §3.2; el
   bloque `catala-metadata`, el contrato de las entradas, el comentario de la definición y las notas de
   modelado citan `:2621` y `:2623` por línea y este ADR. Las dos citas que no eran el BOE se
   sustituyen por el texto fijado, y la frase «hasta la cuantía que el contrato prevé» deja de ir
   entrecomillada y se atribuye al ADR donde se lee.
2. **Tests del Coder** (`test_lsc_director_remuneration.catala_en.md`): se recablean las entradas de
   los once casos del contrato; el caso del concepto ausente declara `$20,000.00` de importe no
   previsto con los mismos esperados (`$100,000.00` y `$20,000.00`), el antiguo
   `…_Conceptos_No_Detallados_No_Alteran_El_Importe` se sustituye por el caso discriminante del §3.5
   (cuantía contractual que cubre lo devengado y aun así no se percibe lo no previsto) y se añade el
   caso del contrato no conforme.
3. **Tests del Oracle** (`test_lsc_director_remuneration_oracle.catala_en.md`): mismo recableado, los
   dos casos del concepto no previsto pasan a declarar el importe, se añade el caso de la no
   conformidad y la tabla de la §5 se corrige a la fórmula nueva. Un esperado cambia:
   `…_Concepto_No_Previsto_Devengo_Dentro_De_La_Cuantia` pasa de `$0.00` a `$20,000.00` de retribución
   no contractual porque el caso, que antes declaraba el concepto ausente sin cifra, ahora declara los
   `$20,000.00` devengados por él.
4. **Número de casos:** el fichero del Coder pasa de 19 a 20 `#[test]`; el del Oracle, de 30 a 31.
5. **Importes que no cambian:** ninguno de los casos del art. 217 se toca, y los del contrato conservan
   su cifra salvo el esperado declarado en el punto 3 de este apartado.

## 5. Riesgo asumido

1. **La consecuencia de la no conformidad es una lectura** (§3.3). El precepto no la escribe con esas
   palabras: la deduce de que la percepción se anuda a «ese contrato». Si una consulta vinculante de la
   DGT fijara que la no conformidad solo afecta a la validez del acuerdo retributivo y no a la
   percepción ya devengada, se enmienda este ADR y se recongela el ticket.
2. **El importe no previsto lo cuantifica el llamador** y el módulo no lo comprueba contra el contrato:
   un llamador que declare `$0.00` con conceptos ausentes obtiene lo que la interfaz anterior daba. La
   diferencia es que ahora el dato existe, tiene nombre y su ausencia se ve en el contrato de la
   entrada.
3. **`auditado` no es exactitud fiscal.** Este ADR no acredita nada frente a la AEAT ni sustituye a la
   Wave Gate: no hay contraste con el Manual Práctico ni con Renta WEB Open, y GitHub Actions sigue
   bloqueado por facturación.
