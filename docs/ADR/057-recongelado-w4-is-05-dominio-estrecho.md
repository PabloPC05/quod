# ADR-057: recongelado de `W4-IS-05` — dominio estrecho por ejercicio acreditado y bloque de cuantías opcional

- **Fecha:** 2026-12-15
- **Estado:** **Aceptado por el Planner como recongelado del contrato.** Lo motiva la revisión
  `6360049927` de la PR #59 («No fusionar: guardas ahora detectan duplicado/negativo pero importes
  siguen consumibles y divergencia de metadata. Autorizo recongelado de dominio estrecho por
  ejercicio acreditado, resultado discriminado con bloque de cuantías optional, fuera de dominio
  `Absent`; no declarar resuelta prorrata legal, preservar duda y contraejemplo como fragmento
  bloqueado con trazabilidad. Nuevo Oracle ciego; no reutilizar esperados inválidos»). **No valida
  nada ante la AEAT**, **no cierra la duda D-14** y **no convierte `W4-IS-05` en un ticket auditado**:
  la fila de `docs/COVERAGE.md` sigue en `pendiente`.
- **Revisiones:** r1, `203586b7…` (congelación del Planner, 2026-12-12); r2, `73ca2340…` (ADR 055,
  estado declarado con las cifras todavía consumibles); **r3**, esta, que sustituye las dos salidas
  de importe por un bloque opcional y deja fuera de dominio la lista multientrada.
- **Ámbito:** `src/lis/2026/lis_loss_offset.catala_en.md` (`LisLossOffset`, arts. 26.1 a 26.4 LIS),
  sus dos ficheros de pruebas y el fragmento `docs/wave4_backlog/sociedades.json` (ticket `W4-IS-05`
  y `planner_freeze`). **No toca** `src/lis/2026/lis_taxable_base.catala_en.md` (W4-IS-07 r7), ni
  `src/lis/2026/lis_non_deductible_expense_reversal.catala_en.md` (W4-IS-11), ni `engine/`, ni el
  art. 25, ni la cuota íntegra.
- **Fuentes:**
  - LIS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIS_27_2014`:
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`, art. 26.1 en las líneas 1478-1490, art. 26.2 en la
    1492, art. 26.3 en la 1494, art. 26.4 en las 1496-1510 y art. 26.5 en la 1512.
  - `docs/ADR/025-arbitraje-sociedades-is04-is05.md` §2.1 (recorte por la base previa), §2.2 (quitas
    y esperas), §2.3 (entidades de nueva creación), §2.4 y **§2.4.3** (orden de imputación dentro de
    un mismo ejercicio, que este ADR **no** arbitra) y §2.5 (`offset_limit_applies`).
  - `docs/ADR/003-convenciones-de-modelado.md` §3.d (redondeo único), §3.e.2 (proporción acotada) y
    §4.1 (suelo de `$0`).
  - `docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §10.8, §17.2 y §17 (precedente de salida
    discriminada con bloque opcional y de recongelado pedido desde una rama de corrección).
  - `docs/wave4_backlog/sociedades.json`, ticket `W4-IS-05`: contrato del campo
    `pending_negative_bases` («saldo pendiente de compensación por ejercicio de generación») y
    `rounding_notes[2]` («El reparto por años de las bases pendientes opera sobre `money` y solo suma
    y resta: no añade redondeos»).

## 1. El defecto que la revisión señaló

La r2 (ADR 055) sustituyó la prorrata por una resta exacta y añadió el estado
`pending_base_defect: optional of LisPendingBaseDefect`, pero dejó las tres salidas de importe
(`offset_limit_applies`, `applied_loss_offset`, `remaining_negative_bases`) publicadas en el mismo
`scope`. El estado **acompañaba** a las cifras en vez de condicionarlas: un consumidor que leyera
`applied_loss_offset` sin mirar `pending_base_defect` obtenía una cifra que el propio módulo declaraba
no acreditada, y con `Present` las tres salidas seguían leyéndose sin error. Además, la metadata del
módulo divergía de la congelada, y esa divergencia no era un contrato sino una petición en un ADR.

La revisión acepta el fondo —dominio estrecho, sin prorrata certificada, duda intacta— y pide dos
cosas: que las cifras dejen de ser consumibles fuera de dominio y que el recongelado lo haga el
Planner, no la rama del Coder.

## 2. Decisión: el resultado se discrimina y el bloque de cuantías es opcional

La `catala-metadata` recongelada (huella
`81cc838343ef1f4a47a0548d41b29c97a5e3df845bc6c2d8c1e6899c73cf4ee7`) sustituye las tres salidas por
una estructura y una salida opcional, y añade la acreditación del dominio como `internal`:

```catala-metadata
declaration structure LisLossOffsetAmounts:
  data offset_limit_applies content boolean
  data applied_loss_offset content money
  data remaining_negative_bases content list of LisNegativeBaseCarryforward

declaration scope LisLossOffset:
  # … las mismas once entradas y los mismos cuatro internos de límite …
  internal offset_limit_applies content boolean
  internal domain_is_accredited content boolean
  internal applied_loss_offset content money
  internal remaining_negative_bases content list of LisNegativeBaseCarryforward
  output outcome content optional of LisLossOffsetAmounts
```

1. **Dominio acreditado = una base por ejercicio y ninguna cantidad negativa.** El contrato del campo
   es «saldo pendiente de compensación por ejercicio de generación», así que `domain_is_accredited`
   exige dos hechos que la lista permite comprobar sin inventar orden: que ningún `pending_amount` sea
   negativo y que ningún `generation_tax_year` aparezca dos veces. Los dos se comprueban sumando
   incidencias con `Integer.sum` sobre `map each … among … to`; no se usa `List.any` (la biblioteca
   del proyecto no lo ejerce) ni se ordena la lista.
2. **Fuera de dominio no hay cifras.** `outcome` es `Present content (LisLossOffsetAmounts { … })` solo
   con el dominio acreditado, y `Absent` en el resto. No hay `$0.00` de relleno ni importe recortado:
   una ausencia no es una cifra cero, y el consumidor que necesita compensar tiene que agrupar por
   ejercicio antes de llamar. El compromiso de la revisión —«fuera de dominio `Absent`»— queda
   verificado por el tipo, no por una nota.
3. **Sin `assertion` y sin división.** La r2 cerraba con una aserción de conservación que abortaba sin
   dejar leer ninguna salida. Desaparece: el contrato es la salida declarada. Con una entrada por
   ejercicio el saldo es la resta exacta `pendiente − compensado del ejercicio`; la única división que
   quedaba en el módulo (el reparto a prorrata de un mismo año) desaparece del dominio y el caso queda
   como rechazo (§3).
4. **Los importes conservan su naturaleza.** `applied_loss_offset` sigue siendo `money` y
   `remaining_negative_bases` sigue siendo `list of LisNegativeBaseCarryforward` dentro del bloque;
   lo que cambia es que hay que abrir el bloque para leerlos. `offset_limit_applies` viaja con ellos
   porque solo tiene sentido junto a la cifra que explica.
5. **El suelo de `$0` se conserva como límite aritmético.** `total_pending_negative_bases` y el saldo
   de cada ejercicio siguen acotados en `$0` (ADR 003 §4.1); lo que cambia es que un importe negativo
   ya no llega a publicarse: la lista queda fuera de dominio.

## 3. El fragmento explícitamente bloqueado (duda D-14)

**No se declara resuelta la prorrata legal.** El reparto de la compensación entre varias bases del
mismo ejercicio sigue sin arbitraje y se registra como duda `D-14` del fragmento, con severidad
`alta`, `needs_adr: true` y `blocks: ["W4-IS-05"]`:

- Con `[$400,000.00; $400,000.00]` y `$400,000.00` compensados, la imputación por orden de lista da
  `$0.00`/`$400,000.00` y la prorrata por importe `$200,000.00`/`$200,000.00`. **Las dos conservan la
  suma** y solo una puede ser la lectura del texto, que no la expone: conservar la suma no es criterio
  de corrección.
- Con tres entradas de un céntimo del mismo ejercicio y dos céntimos compensados, el saldo por entrada
  no está determinado: la prorrata por importe redondea cada entrada a `$0.00` y el reparto por orden
  concentra el céntimo en la última. El ejemplo queda en el fichero de pruebas del Coder como
  **rechazo**, con su cálculo a la vista, y no se usa como evidencia de ninguna lectura.
- El cierre del ticket conserva la duda `alta`/`needs_adr`. `collect_reports.py --strict` devuelve
  rc=1 por ella y `check_repo.py` arrastra el mismo rojo: **la puerta se queda en rojo a propósito** y
  ninguna severidad se baja para ponerla en verde.

### 3 bis. Dos dudas de contrato que el Oracle escala y este ADR no resuelve

- **Orden de la lista de saldos con una entrada no cronológica.** El contrato dice «en el mismo
  orden» y no distingue el orden de la lista del llamador del orden de aplicación por antigüedad. El
  módulo devuelve el orden de entrada (ADR 025 §2.4.1) y las pruebas usan entradas cronológicas,
  donde las dos lecturas coinciden; probar la antigüedad con una entrada desordenada exige fijar esa
  lectura en el contrato. Queda como duda `baja` en el cierre, no se elige bando aquí.
- **Períodos de más de 365 días.** La proporción se acota en `[0, 1]`, así que un período más largo
  no amplía el millón; el art. 27.1 limita el período a doce meses y el caso es dato fuera de dominio
  del llamador. No se prueba: la cota es defensa aritmética, no lectura del art. 26.2.

## 4. Consumidores: ninguno pierde el bloqueo

- **`Lis_taxable_base` (W4-IS-07 r7) no cambia.** Consume el límite del art. 26.1 por certificación
  (`LisLossOffsetLimitCertification`) y el importe compensado por un `input money` del llamador
  (`prior_period_loss_offset`); no invoca este `scope` ni lee sus salidas. No se toca su módulo, sus
  tests ni su recongelación.
- **La única declaración que cambia es la del ticket `W4-IS-07` en el fragmento**, no su módulo: el
  `consumes` de `prior_period_loss_offset` apuntaba a `LisLossOffset.applied_loss_offset` como output
  suelto y pasa a apuntar a `outcome` con el tipo `optional of LisLossOffsetAmounts`, registrado como
  `mismatch` —la forma del repositorio de declarar un hueco de interfaz— porque el consumidor sigue
  recibiendo `money` y su certificación. Es la comprobación de que ningún consumidor pierde el
  bloqueo: el contrato deja de prometer un importe sin bloque y el llamador tiene que abrirlo.
- **`Lis_gross_tax` y `engine/` no leen `applied_loss_offset` ni `remaining_negative_bases`.**
  `engine/vertical_ports.py` traduce `prior_period_loss_offset_cents` y
  `loss_offset_limit_certified` como hechos del llamador y no importa el `scope`; no se modifica.
- **El único consumidor de las salidas era el Oracle del ticket**, que se reescribe entero y ciego
  (§5). No se reutiliza ningún esperado de la versión anterior: la forma del contrato cambió y los
  esperados viejos ya no son válidos.
- Un consumidor que hoy leyera `applied_loss_offset` deja de compilar: el campo ya no existe en
  `LisLossOffset` y solo se obtiene abriendo `outcome`. El bloqueo es de tipo, que es lo que la
  revisión pedía; no depende de que el consumidor lea una nota.

## 5. Oracle nuevo y separación de roles

- El Oracle del ticket se **reescribe completo** desde la spec congelada y el texto fijado, con las
  cifras calculadas a mano y sin leer la implementación del Coder. Los casos de la versión anterior no
  se adaptan: se sustituyen, como pide la revisión («no reutilizar esperados inválidos»).
- El fichero del Coder se adapta a la nueva forma —una aserción por caso, `Present` o `Absent`— y gana
  las pruebas de rechazo del §10: mismo importe en una entrada (`Present`) y partido en dos del mismo
  ejercicio (`Absent`), ejercicio duplicado junto a un ejercicio válido (rechazo de la lista entera),
  contraejemplo de los céntimos y frontera del importe cero (que **no** es defecto).
- Ninguna expectativa se ajusta para obtener verde. Si el Oracle y el módulo discrepan, se escala con
  el cierre JSON.

## 6. Consecuencias

- **Recongelado aplicado.** El fragmento `docs/wave4_backlog/sociedades.json` sustituye el bloque del
  ticket y el bloque correspondiente dentro de `planner_freeze.catala_metadata`, actualiza las dos
  huellas (`catala_metadata_sha256` del ticket y `catala_metadata_sha256` del fragmento) y anota el
  `refrozen_at` con la nota del cambio. La única entrada de `produces` pasa a ser `outcome`, de tipo
  `optional of LisLossOffsetAmounts`.
- **La duda D-14 queda registrada en el fragmento** con su condición de cierre: arbitraje de ADR 025
  §2.4.3 con Oracle nuevo, o contrato que reduzca la entrada a una base por ejercicio.
- **`W4-IS-05` sigue en `pendiente`.** No hay golden AEAT, ni fuzzing, ni auditoría independiente;
  implementar, recongelar y cruzar no es auditar. `docs/COVERAGE.md` no se toca.
- **Nada se declara ante la AEAT.**

## 7. Lo que este ADR no decide

- No fija el orden de imputación dentro de un mismo ejercicio ni enmienda ADR 025 §2.4.3.
- No aprueba la prorrata por conservar la suma.
- No cambia el art. 26.4, ni el tramo de quitas y esperas, ni el prorrateo del art. 26.2, ni la
  exención del art. 26.3.
- No toca el módulo de la base imponible (W4-IS-07 r7), ni el de la reversión (W4-IS-11), ni `engine/`.
- No cierra ninguna otra duda del fragmento y no modifica severidades.

## 8. Evidencia

Los comandos y sus resultados van en el cuerpo de la PR y en
`docs/ticket_reports/W4-IS-05__coder.json` (`checks_run`). La rama es
`review-fix/is05-dominio-estrecho-20261215`, sobre `main` `0ffa34d9`.
