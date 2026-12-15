# ADR-055: recongelado de `W4-IS-05` — acreditación del saldo por ejercicio antes de consumirlo

- **Fecha:** 2026-12-15
- **Estado:** **Propuesta.** La motiva la revisión `6357642615` de la PR #59 («No merge: alta/needs_adr
  y puerta roja, correcto conservarlo. La aserción detecta pérdida de céntimos pero no arregla orden
  exigido ADR025. Para ruta Pazos usar una entrada por ejercicio acreditada y bloquear duplicados
  ANTES de consumo; no certificar saldo multientrada hasta recongelado/Oracle nuevo. No aprobar
  prorrata solo porque conserve suma»). El número 055 estaba libre: los ADR del repositorio llegan al
  050 y ningún otro número por encima de él aparece en ninguna rama publicada.
- **Ámbito:** `src/lis/2026/lis_loss_offset.catala_en.md` (`LisLossOffset`, art. 26.1 a 26.4 LIS) y
  los dos ficheros de pruebas del ticket. **Cambia el bloque `catala-metadata` del ticket** —añade una
  enumeración y una salida—, no toca las entradas, el art. 25, ni ningún otro módulo. La propuesta la
  tiene que aceptar el Planner: la congelación es suya (`AGENTS.md` §5.1).
- **Fuentes:**
  - LIS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIS_27_2014`:
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`. Art. 26.1 en las líneas 1478-1490 y art. 26.5 en las
    líneas 1512 y siguientes (la acreditación de las bases pendientes).
  - `docs/ADR/025-arbitraje-sociedades-is04-is05.md` §2.4 y §2.4.3 (orden de imputación y forma del
    saldo), §2.1 (recorte por la base previa) y §2.5 (`offset_limit_applies`).
  - `docs/ADR/003-convenciones-de-modelado.md` §3.d (redondeo único) y §4.1 (suelo de `$0`).
  - `docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §10.8, §16.2 y §17.2 (forma de una salida
    discriminada: estado declarado y cifra opcional, para que un importe suelto no se lea como
    determinado) y §17 (precedente de recongelado pedido desde una rama de corrección).
  - `docs/wave4_backlog/sociedades.json`, ticket `W4-IS-05`: `rounding_notes[2]` («El reparto por años
    de las bases pendientes opera sobre `money` y solo suma y resta: no añade redondeos») y el
    contrato del campo `pending_negative_bases` («saldo pendiente de compensación por ejercicio de
    generación»).

## 1. El defecto que la revisión señaló

La PR #59 sustituyó el reparto a prorrata por elemento por una **resta exacta por ejercicio** —la que
la nota de redondeo congelada describe, «solo suma y resta»— y cerró el `scope` con una `assertion`
de conservación (`suma de los saldos = total pendiente − compensado`) para no publicar una cifra que
no cuadrara cuando el llamador entrega varias entradas del mismo ejercicio.

La revisión acepta el fondo (la duda `alta` con `needs_adr` se conserva, la puerta sigue roja) y
rechaza la forma por dos motivos, los dos verificables:

1. **Una `assertion` que aborta no es un contrato.** Cuando salta, no deja leer ninguna salida y no
   dice qué entrada la provoca; y el repositorio no puede fijarla con un caso de prueba, porque un
   `scope` que aborta no publica nada que aseverar. El patrón del repositorio para lo mismo es una
   salida declarada (`LisGrossTaxStatus` con `gross_tax` opcional, `LisTaxableBaseStatus` con
   `amounts` opcional, `LisAdjustmentsCertification`): un estado que el consumidor tiene que mirar.
2. **Detectar la pérdida de céntimos no arregla el orden.** ADR 025 §2.4.3 fija que, dentro de un
   mismo año, la compensación se imputa «en el orden de la lista»; el módulo reparte a prorrata
   porque Catala 1.3.2 no expone la posición del elemento en `map each … among … to`. Con
   `[$400,000.00; $400,000.00]` y `$400,000.00` compensados el ADR manda `$0.00`/`$400,000.00` y el
   módulo da `$200,000.00`/`$200,000.00`: aquí **no se pierde ningún céntimo y el resultado sigue
   estando mal**, de modo que la aserción de conservación habría dado por buena esa lista.

La ruta Pazos necesita el cálculo ordinario de la sociedad —base determinista para transmisión y
remuneración—, no el cierre de todo el art. 26: lo que falta es que el módulo **declare** el dominio
que no modela, en vez de abortar sobre él.

## 2. Decisión

1. **El contrato del campo manda: una entrada por ejercicio de generación.** `pending_negative_bases`
   ya se documenta así en la metadata congelada, y con ese contrato el saldo es la resta exacta
   `pendiente − compensado del ejercicio`. El módulo **no** reparte nada en ese dominio.
2. **El saldo se acredita antes de consumirlo, con una salida declarada.** La metadata del ticket
   gana una enumeración y una salida, y nada más:

   ```catala-metadata
   declaration enumeration LisPendingBaseDefect:
     -- DuplicatedGenerationYear
     -- NegativePendingAmount

     output pending_base_defect content optional of LisPendingBaseDefect
   ```

   `Absent` es la lista acreditada —una entrada por ejercicio, con importe no negativo—; `Present`
   nombra el defecto. El orden del estado es determinista y está documentado: primero el importe
   negativo (un saldo negativo no es una base pendiente y el suelo de `$0` lo dejaría en cero sin
   decirlo), después el ejercicio duplicado. La definición se calcula **antes** que
   `total_pending_negative_bases`, `applied_loss_offset` y `remaining_negative_bases` en el `scope`.
3. **No se toca el tipo de las salidas de importe.** `applied_loss_offset` sigue siendo `money` y
   `remaining_negative_bases` sigue siendo `list of LisNegativeBaseCarryforward`, con una entrada por
   elemento entregado y en el mismo orden. Es una decisión de compatibilidad, no de comodidad: el
   Oracle del ticket (`test_lis_loss_offset_oracle.catala_en.md`, 35 casos ciegos) asertó esas dos
   salidas con ese tipo, y el rol Coder **no puede** editar el fichero del Oracle ni reescribir sus
   esperados (`AGENTS.md` §2 y §5.2). Cambiar el tipo es la siguiente etapa, no esta.
4. **El importe compensado no depende del reparto.** Con `Present`, `applied_loss_offset` sigue
   siendo legible —es `min(saldo total, min(base previa positiva, techo aplicable))` y no contiene
   ninguna imputación entre elementos—, pero **el saldo por elemento no está acreditado** y ningún
   consumidor puede tomarlo como cifra. Es la misma lectura que `LisLossOffsetLimitNotCertified` en
   `Lis_taxable_base`: el importe viaja, la acreditación viaja aparte y el consumidor exige la
   acreditación.
5. **Se retira la `assertion` de conservación.** Su contenido se conserva como caso de prueba
   (§10 del fichero del Coder: tres entradas del mismo ejercicio aseveran el rechazo) y como duda
   `alta` con `needs_adr` en el cierre del ticket. Ninguna severidad baja.

## 3. Consecuencias

- **Recongelado pendiente.** El bloque `catala-metadata` del módulo deja de ser el congelado
  (`203586b7ed5241dab9b32061f572686908cdbbb8bc2fee4829665ff65777e7a9`) y pasa a
  `73ca2340d4e3d27229f79c925c4243498d8765494f6a717d7c8caa5e448b4b28`. Este ADR es la petición; el
  Planner decide si sustituye el bloque, actualiza `catala_metadata_sha256` del ticket y
  `planner_freeze.catala_metadata_sha256` del fragmento y anota el `refrozen_at` —como ya se hizo el
  2026-12-15 con `W4-IS-07`—, o si prefiere otra forma de acreditación. Hasta entonces
  `docs/wave4_backlog/sociedades.json` **no se toca** desde esta rama: el fragmento sigue siendo
  coherente consigo mismo y la divergencia está declarada aquí, no escondida en un fichero.
- **La puerta de cierres sigue roja, y es lo buscado.** `collect_reports.py --strict` devuelve rc=1
  por la duda `alta`/`needs_adr` del reparto dentro de un mismo ejercicio. Este ADR **no** la cierra:
  la cierra el arbitraje de ADR 025 §2.4.3 con un Oracle nuevo.
- **Nada certifica la prorrata.** El módulo no la declara legal en ningún sitio: la publica solo en el
  dominio que declara no modelado, y la duda del cierre dice que ADR 025 §2.4.3 no la confirma.
  «Conservar la suma» no es criterio de corrección y no se usa como tal.
- **El dominio no modelado queda aislado.** Un consumidor que necesite el saldo multientrada tiene
  que agrupar por año antes de llamar (el propio estado se lo dice) o esperar al arbitraje; el
  cálculo ordinario de la base —una entrada por ejercicio— no depende de esa decisión.

## 4. Lo que este ADR no decide

- No fija el orden de imputación dentro de un mismo ejercicio ni enmienda ADR 025 §2.4.3.
- No convierte `remaining_negative_bases` en `optional of`, ni crea un `scope` de precondición nuevo
  en `src/core/fiscal_types.catala_en.md` (el patrón que la PR #59 echaba en falta y que aquí no se
  inventa).
- No reclasifica importes negativos como error del llamador más allá del estado declarado: el suelo de
  `$0` sigue aplicándose para que un importe fuera de dominio no reste del resto (ADR 003 §4.1).
- No cambia `offset_limit_applies`, los dos tramos del techo ni el art. 26.4.
- No declara nada validado ante la AEAT ni toca `docs/COVERAGE.md`: `W4-IS-05` sigue en `pendiente`.

## 5. Evidencia

La rama `review-fix/is05-saldo-per-exercici-20261215` de la PR #59, sobre `main` `0bc9e916`. Los
comandos y sus resultados van en el cuerpo de la PR y en
`docs/ticket_reports/W4-IS-05__coder.json` (`checks_run`).
