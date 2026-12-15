# Revisión de continuidad de la tanda 6A — LGT deuda y sanciones

Informe de la rama `coverage/next-lgt-next-20261215`, base `origin/main` `657b40b2`. Cierra la
auditoría de `W6-LGT-06` y `W6-SAN-04`, recupera `W6-LGT-07` de las ramas archivadas y revisa de
forma focalizada `W6-SAN-03`, `W6-SAN-05`, `W6-SAN-06` y `W6-SAN-07`. **No es validación AEAT, no
crea ningún módulo nuevo, no mueve la cola ni el scheduler y no toca `docs/PLAN.md`, la Pista G, el
billing ni las protecciones.**

## 1. Qué se cierra y qué no

| Ticket | Módulo | Estado aquí | Evidencia |
| :--- | :--- | :--- | :--- |
| W6-LGT-06 | `Lgt_prescription_computation` | `auditado` | auditoría nueva, 58 tests, contrato ADR 029 §1 |
| W6-LGT-07 | `Lgt_prescription_interruption` | `auditado` | recuperado de `archive/adr029`, contrato ADR 029 §2, 67 tests y cruce ciego |
| W6-SAN-03 | `Lgt_penalty_failure_to_pay` | `auditado` | revisión focalizada, 68 tests, condición negativa literal |
| W6-SAN-04 | `Lgt_penalty_assessment_and_refunds` | `auditado` | auditoría nueva, 72 tests, contrato ADR 029 §4 |
| W6-SAN-05 | `Lgt_penalty_improper_requests_and_offsets` | `auditado` | revisión focalizada, 48 tests |
| W6-SAN-06 | `Lgt_penalty_norm_conflict` | `auditado` | revisión focalizada, 61 tests |
| W6-SAN-07 | `Lgt_penalty_gradation_and_reductions` | `auditado` | revisión focalizada, 95 tests |
| W6-LGT-01 | `Lgt_late_payment_interest` | `pendiente` | sigue siendo un esqueleto sin código Catala |

`W6-LGT-01` no entra en esta rama. El art. 26 se calcula sobre la deuda y su período, y el art.
26.2.b) remite al período ejecutivo del art. 28; ahora que `W6-LGT-07` existe y está auditado, el
contrato que faltaba ya se puede escribir, pero implementarlo exige su propio ciclo de Planner,
Coder, Oracle y Auditor. Queda como siguiente paso, no como cierre de esta revisión.

## 2. Evidencia ejecutada

Todo con `clerk` 1.3.2 del `devShell` del `flake.nix`, builds serializados con
`scripts/clerk_slot.sh` y `LD_LIBRARY_PATH=`. El typecheck y la suite se han ejecutado una sola vez
en la rama; el cruce ciego ejecuta su propio typecheck en un worktree temporal, como manda el
script del §5.13 de `AGENTS.md`.

| Comprobación | Comando | Resultado |
| :--- | :--- | :--- |
| Tipado global | `clerk typecheck` | **RC 0**, 0 `ERROR`, 725 avisos (todos previos), 3 m 37,6 s |
| Suite 6A · intérprete | `clerk test --backend interpret lgt_2026` | **0 fallos / 808 / 100 %**, 112,29 s |
| Suite 6A · OCaml | `clerk test --backend ocaml lgt_2026` | **0 fallos / 808 / 100 %**, 180,74 s |
| Suite 6A · Python | `clerk test --backend python lgt_2026` | **0 fallos / 808 / 100 %**, 199,79 s |
| Suite 6A · C | `clerk test --backend c lgt_2026` | **0 fallos / 808 / 100 %**, 38,20 s |
| Suite 6A · Java | `clerk test --backend java lgt_2026` | **no viable**: no hay JDK en la máquina (`which java` vacío) |
| Cruce ciego LGT07 | `cross_check_wave2.py W6-LGT-07 --coder-branch … --oracle-branch … --base 657b40b2` | **OK**: `problems=[]`, `boundaries=[]`, typecheck 0, Coder 27/27 y Oracle 40/40 en ocaml, python y c, worktree temporal eliminado |
| Texto legal | `python3 scripts/check_legal_text.py` | **OK**, 9 298 párrafos, 6 332 idénticos byte a byte, 28 avisos, 82,74 s |
| Contratos | `python3 scripts/check_contracts.py` | **OK**, 105 `mismatch` y 709 `pending` ya declarados, 28 avisos |
| Fronteras y clases | `python3 scripts/check_boundaries.py` | **OK**, 238/244 con las tres fronteras, 302/302 con sus clases, sin avisos de LGT |
| Cierres | `python3 scripts/collect_reports.py --strict` | **OK**, 793 informes, 0 errores, 0 dudas `alta`, 0 `needs_adr` |
| Puerta de repo | `python3 scripts/check_repo.py` | **OK**, 0 errores y 49 avisos (ver §7) |

Los 808 casos son el total del target `lgt_2026`: los 741 anteriores más los 67 de `W6-LGT-07`
(27 del Coder y 40 del Oracle). Los cuatro backends dan el mismo recuento al caso, que es lo que
exige la nota de `auditado`. Java queda fuera por entorno, no por una divergencia: sin JDK no hay
backend que ejecutar y no se declara probado lo que no se ha ejecutado.

## 3. Fuentes y vigencia

| Norma | Fichero | SHA-256 | Comprobado |
| :--- | :--- | :--- | :--- |
| LGT 58/2003 | `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` | `c88cd022a6c1670e65682172918f0916fa5a6c3d2292a722367ed4e21cdeebb3` | coincide |
| RGR 939/2005 | `sources/lgt_58_2003/2026/BOE-A-2005-14803.md` | `f3ac80ee270baf8c68f620e9340517457f55fae273bf19520d404f367b869ddc` | coincide |
| RGAT 1065/2007 | `sources/lgt_58_2003/2026/BOE-A-2007-15984.md` | `71236b2cbbcf92bcf5849d8d5606d0780ad485182f94431e9e0ec5cbea6bee94` | coincide |

La instantánea lleva `last_updated: 2027-01-01` y una única modificación con efectos de 2027 en el
cuerpo: la letra f) del art. 65.2. **Ningún artículo de este lote la toca** (arts. 26 y 27; 66 a 68;
191 a 195 y 206 bis), así que no hay redacción 2027 que excluir ni instantánea `pre2027` que usar.
`check_legal_text.py` confirma 6 332 párrafos idénticos byte a byte; el único aviso de condición
negativa en `src/lgt/` sigue siendo `src/lgt/2026/lgt_penalty_failure_to_pay.catala_en.md:320`, y
se ha verificado literal (§6.1).

## 4. La recuperación de `W6-LGT-07`

El artefacto no se ha reescrito: se ha recuperado de `archive/adr029/wave-2c/W6-LGT-07/coder`
(`3ca409f8`, 504 líneas y 23 tests) y de `archive/adr029/wave-2c/W6-LGT-07/oracle` (`d3e8791d`, 36
escenarios). Las dos ramas son anteriores al ADR 029, así que se han aplicado solo los cuatro
puntos que el ADR manda en §2.1, §2.2, §2.3 y §2.6:

1. **El 68.7 suma un día.** `prescription_restart_date` pasa de publicar la fecha de la resolución
   firme a publicar el día siguiente, porque el apartado reinicia el mismo plazo del art. 67
   (`:1404` y `:1406`; ADR 029 §2.1). El 68.6 conserva su `Date.add_round_down` y no suma dos veces.
2. **La fecha se elige por la causa.** El concurso usa `insolvency_conclusion_firm_date` y los demás
   supuestos del párrafo primero usan `firm_resolution_notice_date`; ya no se elige por cuál de las
   dos opcionales venga rellena (ADR 029 §2.6).
3. **El párrafo tercero entra como hecho positivo.** `administrative_court_suspension_agreed`
   excluye el diferimiento solo para el derecho b) (`EnforcePaymentOfLiquidatedDebt`); para el
   derecho a) el booleano es irrelevante (ADR 029 §2.2). No hay condición negativa artificial: el
   hecho se declara en positivo y el módulo lo niega al aplicarlo.
4. **La metadata se pega completa.** La huella vigente es
   `58b60903a75c6ca1d8e4879727f0ba6787d259a1b773a8480fd87e566b2ca8c6`; el bloque del módulo
   reproduce el del fragmento (la huella se calcula sobre el texto con salto final, como
   `scripts/backlog_fragments.py:105-107`).

Los tests crecen de 23 a 27 (Coder) y de 36 a 40 (Oracle). Los cuatro casos nuevos son los del
párrafo tercero: derecho b) con acciones civiles o penales sin suspensión (`2026-04-30 → 2026-05-01`
y `restart_waits_for_firm_resolution = false`), el mismo acto con suspensión y resolución firme
(`2026-09-30 → 2026-10-01` y `true`), concurso sin suspensión (`2026-01-31 → 2026-02-01` y `false`)
y el control cruzado del derecho a) con la misma terna (`2026-09-30 → 2026-10-01` y `true`). Los
valores del Oracle se calcularon desde el BOE, no desde la implementación; los dos escenarios del
derecho b) que ya existían fijan la suspensión en `true` para conservar su lectura diferida.

El **cruce ciego** del §5.13 se ha ejecutado con dos ramas temporales creadas desde `657b40b2` (una
con el módulo y el test del Coder, otra con el test del Oracle), `--base 657b40b2` y los tres
backends del script: `ok=true`, `problems=[]`, `boundaries.problems=[]`, typecheck en verde,
Coder 27/27 y Oracle 40/40 en OCaml, Python y C, y worktree temporal eliminado. Las ramas
temporales se han borrado después; el registro queda en el cierre del Auditor.

El Auditor de `W6-LGT-07` cierra **`auditado`** con tres dudas `baja` y ninguna `alta` ni
`needs_adr`: una cita del módulo que dice «art. 66.6» donde el art. 66 no tiene apartado 6
(`src/lgt/2026/lgt_prescription_interruption.catala_en.md:384`), una nota de consolidación que la
cabecera dice omitir y sí transcribe, y la lectura amplia de `ActDuringClaimOrAppeal` para la
«resolución» del 68.3.b). Ninguna cambia un resultado.

## 5. LGT06 y SAN04: las dos auditorías que faltaban

Los dos módulos tenían Coder y Oracle cerrados y ningún cierre de Auditor. La auditoría se ha hecho
sobre el diff, las fuentes fijadas y el contrato recongelado por el ADR 029.

| Comprobación | W6-LGT-06 | W6-SAN-04 |
| :--- | :--- | :--- |
| Texto literal | 11/11 líneas del art. 67 idénticas | 34/34 líneas de los arts. 192 y 193 idénticas |
| Contrato | huella `c5a50789…` = backlog y ADR 029 | huella `d77ce6a1…` = backlog y ADR 029 |
| Cálculo | el devengo no suma día; las otras siete sí | exclusión del art. 27 en positivo; base sin suelo y con signo; sin producto ni división |
| Tests | 58 (21 + 37), 0 divergencias al recalcular | 72 (35 + 37), 0 divergencias al recalcular |
| Fronteras | `boundary_dates` | `$2,999.99`/`$3,000.00`/`$3,000.01`, 10 % y 50 %, `negative_money`, `zero_divisor` |
| Cierre | nuevo, posterior al módulo | nuevo, posterior al módulo |

Dudas que quedan abiertas, ninguna `alta` y ninguna `needs_adr`:

- **LGT06, `media`:** la rama `Absent` de las cuatro fechas opcionales se resuelve con
  `filing_deadline_date` porque Catala 1.3.2 exige un valor en las dos ramas del `match` y no tiene
  expresión de error en una `definition`. Está documentada en la cabecera, en el comentario del
  scope y en el contrato, y ningún caso la ejercita; cerrarla exige recongelar la metadata.
- **SAN04, cuatro `baja`:** la zona de incidencia superior al 50 % sin medios fraudulentos publica
  `Minor` porque la escala es total y no hay valor «sin clase»; el art. 192.1 solo tipifica tributos
  no autoliquidados y el contrato no recibe ese hecho; una cita de `AGENTS.md` §1.3 que corresponde
  al ADR 019 §7.5; y un salto de línea final de más en el bloque `catala-metadata`, que hace que su
  hash propio sea `a9ead8f3…` y solo reproduzca el congelado `d77ce6a1…` sin ese salto.

## 6. La revisión focalizada de las cuatro sanciones

### 6.1. `W6-SAN-03`: la condición negativa es el BOE

`src/lgt/2026/lgt_penalty_failure_to_pay.catala_en.md:317-323` aplica el apartado 6 del art. 191
como `exception` de la muy grave y niega el hecho del párrafo segundo:

```
under condition
  self_regularisation_without_article_27_four_requirements
    and not (prior_requirement_for_same_concepts_and_periods)
consequence equals Minor
```

El párrafo segundo dice, literalmente, que «Lo previsto en este apartado **no será aplicable cuando**
la autoliquidación presentada incluya ingresos correspondientes a conceptos y períodos impositivos
respecto a los que se hubiera notificado previamente un requerimiento de la Administración
tributaria» (`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3864`). El hecho entra como booleano
positivo del llamador y la negación es la del precepto; el módulo no declara `Conflict` ni
condiciones solapadas que silenciar. **Es literal, no un atajo.**

Quedan dos reservas `media` que no bloquean el cierre pero que el Integrador debe leer:

1. El test del Coder
   `src/lgt/tests/test_lgt_penalty_failure_to_pay.catala_en.md:336` fija una incidencia del 50,01 %
   sin medios fraudulentos y espera `Minor`, cuando el art. 191.2.b) excluye la leve por encima del
   10 % y el 191.3.b) solo alcanza hasta el 50 %. Es la misma laguna que el ADR 029 §4.2 resolvió
   para el art. 192; el Oracle ya se abstiene. No cambia ninguna salida del módulo dentro del
   dominio, pero el caso no debería aseverar clase.
2. La exclusión del art. 191.1 («salvo que se regularice con arreglo al artículo 27 o proceda la
   aplicación del párrafo b) del apartado 1 del artículo 161», `:3818`) no tiene campo y se documenta
   como precondición. Es la asimetría de contrato frente a `W6-SAN-04`, que el ADR 029 §4.1
   recongeló por la misma cláusula del art. 192.1; si se aplica el mismo criterio, `W6-SAN-03`
   necesita recongelado. Hoy los tres roles la tratan igual.

### 6.2. `W6-SAN-05`, `W6-SAN-06` y `W6-SAN-07`

- **W6-SAN-05:** 48 tests, texto literal de los arts. 194 y 195, dos condiciones negativas que son
  el texto («sin que las devoluciones se hayan obtenido» y «siempre que … no proceda imponer …
  sanción»), base sin producto ni suelo y fronteras del `$300.00` y de los porcentajes. Una duda
  `baja` sobre las salidas no opcionales cuando `infringement_exists = false`.
- **W6-SAN-06:** 61 tests, arts. 15 y 206 bis literales, sin ninguna condición `not`, con la errata
  del BOE transcrita tal cual. Una duda `media`: la rama sin tipo publica `Serious` y el porcentaje
  aunque la base sea `$0`; la spec no fija esos valores y el Coder y el Oracle dicen cosas distintas
  en esa rama. No cambia ningún importe.
- **W6-SAN-07:** 95 tests, arts. 187 y 188 literales; los dos productos sobre `money` (reducción por
  conformidad y 40 % de pronto pago) son dos importes legales que el texto nombra y la lectura está
  congelada en el ADR 019 §1 y §11.1, con un caso de redondeo único. Una duda `baja` documental: el
  extracto del Oracle del art. 188 salta del apartado 1 al 3 sin marca de elisión; y una formal: el
  cierre del Auditor cita líneas de `sources/` y del test, no del módulo.

## 7. Límites de esta revisión

- **No hay AEAT.** Ningún fichero de `tests/golden_aeat/` recorre un módulo de LGT y no hay perfil de
  fuzzing sobre él, así que el techo de estos tickets es `auditado`. `validado_aeat` no se toca.
- **Cuatro backends, no cinco.** Java no se ha podido ejecutar por falta de JDK.
- **CI bloqueado por facturación.** Las puertas se han corrido en local; ninguna se declara verde en
  GitHub Actions porque no hay ejecución de GitHub Actions.
- **La duda `media` de `W6-SAN-02` se mantiene:** `LgtInfringementClass` se declara pero ningún
  scope la publica, de modo que `unitary_classification` es una salida constante. No se ha
  inventado un campo para rellenarla.
- **La omisión documental del art. 27.2 se mantiene:** el párrafo que prohíbe impedir la comprobación
  (`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:566`) no está transcrito ni declarado fuera de
  alcance; el `source_lines` congelado del ticket fija 554-564. No se extrapola a otros tickets ni
  se usa como argumento de cierre.
- **No se ha tocado el código de las guardas del scheduler ni su estado operativo**, ni la cola, ni
  `docs/PLAN.md`, ni la Pista G, ni el billing, ni las protecciones. Esta rama solo cambia los tres
  ficheros de `W6-LGT-07`, sus dos cierres, los dos cierres de auditoría nuevos, este informe y las
  filas de la Oleada 6A de `docs/COVERAGE.md`.
- **`W6-LGT-01` no se implementa** en esta rama: queda como siguiente paso, ahora con el contrato del
  art. 68 disponible.

## 8. Siguientes pasos

1. **`W6-LGT-01`**: escribir la spec del art. 26 sobre la deuda y el período del art. 28, con el
   reinicio del art. 68.7 ya auditado, y pasar su ciclo completo.
2. **`W6-SAN-03`**: decidir si se corrige el caso del 50,01 % sin medios fraudulentos (que no
   asevere clase) y si la exclusión del art. 191.1 merece el mismo recongelado que el art. 192.1.
3. **`W6-SAN-06`**: decidir si la rama sin tipo tiene valores canónicos de clase y porcentaje
   (recongelado) o se queda como está.
4. **`W6-SAN-07`**: completar el extracto del Oracle del art. 188 y citar el módulo en el cierre del
   Auditor.
5. **CI**: cuando se desbloquee la facturación, repetir las puertas en GitHub Actions; hasta
   entonces, este informe no declara ningún check verde en la nube.
