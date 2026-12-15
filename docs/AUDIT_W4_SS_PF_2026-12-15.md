# Auditoría de la tanda W4-SS / W4-PF — 15 de diciembre de 2026

- **Fecha:** 2026-12-15
- **Base:** `origin/main` `657b40b2` (comprobado con `git rev-list --count origin/main..HEAD` = 0 al abrir
  cada rama de esta tanda)
- **Alcance:** las dos filas que cierra la PR #35 (`W4-PF-02`, `W4-SS-02`) y los tres tickets cuyas
  ramas de Coder y Oracle ya existían en local (`W4-PF-03`, `W4-SS-07`, `W4-PF-06`), más los dos que
  siguen bloqueados (`W4-SS-01`, `W4-SS-03`).
- **Estado que produce:** `W4-SS-07` entra en `main` con su módulo, sus dos ficheros de test y sus
  tres cierres, y **su fila sigue `pendiente`** por una duda `media` que la auditoría pide devolver a
  la rama. `W4-PF-06` **pasa a `auditado`**: código y tests ya estaban en `main`, y esta tanda añade su
  cierre de auditor, con los cuatro backends ejecutados. `W4-PF-03` **no entra**: su cierre de Oracle
  conserva una duda `alta` con `needs_adr` y `collect_reports.py --strict` devuelve 1 con él fusionado.
  Ningún módulo pasa a `validado_aeat`: esta tanda no contrasta contra el Manual Práctico ni contra
  Renta WEB Open.

## 1. Qué significa `auditado` aquí

Se aplican las cuatro condiciones de `docs/AUDIT_W4-LSC_2026-12-15.md` §1: texto literal contra
`sources/`, lógica que sea consecuencia del precepto, tests en los tres backends **sin aserciones que
afirmen una conclusión legal falsa** y ninguna duda `alta` ni con `needs_adr`. A eso se añade lo que
pedía la revisión 6354542664 de la PR #35: los tests de los dos ficheros del ticket, ejecutados en
**interpret, OCaml, Python y C**, no solo en el intérprete.

## 2. PR #35 — `W4-PF-02` y `W4-SS-02` (las dos filas)

La rama de la PR estaba cortada en `f1f4ead0`: su diff contra el `main` de hoy revertía los
`docs/AUDIT_*`, las filas de la Oleada 2/6A y el informe de La Rioja. Se ha **fusionado `origin/main`
`657b40b2`** en la rama (fusión normal, sin `force push`) y el diff queda en **+2/−2 de
`docs/COVERAGE.md`**: `2afb91b8`. Los dos párrafos de cabecera de la Oleada 4A no se tocan en esa PR
—el encargo era «solo 2 filas»— y se corrigen aquí, en la medida en que esta rama sí añade un módulo.

| Ticket | interpret | OCaml | Python | C | `typecheck` |
| :--- | ---: | ---: | ---: | ---: | :--- |
| W4-PF-02 `test_pf_urban_lease_withholding{,_oracle}` | 31/31 | 31/31 | 31/31 | 31/31 | rc 0 |
| W4-SS-02 `test_ss_contribution_quota{,_oracle}` | 58/58 | 58/58 | 58/58 | 58/58 | rc 0 |

Los ocho comandos devuelven 0, con 0 aserciones fallidas. `python3 scripts/check_repo.py` (49 avisos,
los del árbol), `collect_reports.py --strict` (792 informes, 0 dudas `alta`, 0 `needs_adr`) y
`check_contracts.py`: rc 0. `check_legal_text.py --file`: 0 avisos en los dos módulos (17 párrafos y
12 idénticos byte a byte en PF-02; 18 y 11 en SS-02). Huellas de norma recalculadas contra
`sources/MANIFEST.json`: LIRPF `37c43499…`, RIRPF `475b41ff…`, LGSS `c2068c77…`, las tres coinciden.

Sobre el contrato, con la precisión que faltaba: el texto congelado de PF-02 acaba en salto de línea y
el bloque de la valla no, así que la igualdad byte a byte se comprueba contra
`catala_metadata.rstrip("\n")` —la convención con la que `scripts/wire_wave2.py` escribe el
esqueleto—; la huella declarada `8b8093d0…` es la del texto congelado. En SS-02 coinciden las dos,
`9d00fc76…`.

Límite: `auditado` aquí no es contraste con la AEAT. Estos dos módulos no tienen caso en
`tests/golden_aeat/` ni casilla del Manual.

## 3. `W4-SS-07` — recuperado, cruzado y auditado; la fila espera una línea

Es el único ticket que esta rama integra, y **entra con la fila `pendiente`**: la auditoría lo declara
apto pero pide devolver a la rama una duda `media` antes de cerrarlo (AGENTS.md §5.7).

| Pieza | Origen | Estado |
| :--- | :--- | :--- |
| Código y tests del Coder | `t3/coder-ss07-control-presunciones` `4fee8959` | fusionado |
| Tests del Oracle | `t3/oracle-w4-ss-07` `c8e14216` | fusionado |
| Cierre del Coder y del Oracle | las mismas ramas | en `main` con la rama |
| Cierre del Auditor | `docs/ticket_reports/W4-SS-07__auditor.json` | añadido en esta rama |

Base común de las dos ramas: `81591076`, ancestro de `origin/main` `657b40b2`. La `catala-metadata`
del módulo es byte a byte la congelada por ADR 036, con su huella
`530b299f80e342ec6d7c3ed605d011693e350b6b810ec433b535d0b7473beb0d`; la del fichero del Oracle se
queda en la del esqueleto de `main` porque el Oracle no toca el módulo, y el cruce fusiona la del
Coder.

Cruce ciego (`scripts/cross_check_wave2.py W4-SS-07 --base origin/main`, worktree temporal borrado
al terminar):

| Comprobación | Resultado |
| :--- | :--- |
| `clerk typecheck` global | rc 0, «Typechecking successful!» |
| Test del Coder, `ocaml` / `python` / `c` | 52/52, 52/52, 52/52 |
| Test del Oracle, `ocaml` / `python` / `c` | 61/61, 61/61, 61/61 |
| `problems`, `contract_problems`, `boundaries.problems` | vacíos los tres |
| `collect_reports.py --strict` con el cierre del Auditor | rc 0 (792 informes, 0 `alta`, 0 `needs_adr`) |

La auditoría ciega (rol separado, sin acceso al historial del Coder) concluye **apto** y deja tres
dudas, ninguna `alta` ni con `needs_adr`:

1. **`media` — la cota del grupo 7 acota una base negativa.**
   `definitive_base_floored_at_group_7 = Money.max of chosen_contribution_base, minimum_contribution_base`
   (`src/lgss/2026/ss_autonomo_societario.catala_en.md:222-223`): sin cota aplicable,
   `minimum_contribution_base` vale `$0` y el `Money.max` convierte una base elegida de −$1.234,56 en
   `$0.00`, contra el comentario del propio módulo («la base definitiva se queda en la elegida», `:192`)
   y contra ADR 036 §1.6 y ADR 028 §0.2. El test del Coder consagra ese resultado
   (`test_ss_autonomo_societario.catala_en.md:707-714`). Es inerte en el dominio legal —una base
   negativa es un dato fuera de dominio del llamador— pero es una contradicción entre código,
   comentario y ADR, y por eso **la fila no pasa a `auditado`**. Reparación exacta: o el esperado del
   test se alinea con el comentario, o el Planner escribe el blindaje como convención en un ADR. Es un
   cambio de una línea en el Coder y no se hace aquí: el encargo prohíbe reescribir Coder y Oracle.
2. `baja` — los comentarios del Oracle afirman una acotación `[0, 1]` de la participación que el
   módulo no hace; los dos esperados valen igual con y sin acotación.
3. `baja` — el contrato fecha la participación del art. 305.2.b) «a la fecha de devengo del Impuesto
   sobre Sociedades», referencia que el texto solo da en el art. 308.1.c).

## 4. `W4-PF-03` — auditado y **NO apto**; no entra

| Pieza | Origen | Estado |
| :--- | :--- | :--- |
| Código y tests del Coder | `wave-2c/W4-PF-03/coder` `aa5d5344` | **no se integra** |
| Tests del Oracle | `wave-2c/W4-PF-03/oracle` `d633c335` | **no se integra** |

La ejecución está en verde: cruce ciego con `typecheck` rc 0, **21/21** en los tres backends para el
fichero del Coder y **20/20** para el del Oracle, `contract_problems` y `boundaries.problems` vacíos,
y la `catala-metadata` del módulo byte a byte igual a la congelada (`03eaecf5…`). El modelo, el
redondeo único y la literalidad del art. 95.1 también pasan la revisión (26 líneas legales idénticas
byte a byte; `check_legal_text.py --file`: 0 avisos).

Lo que impide integrarlo es documental, y una parte bloquea la puerta de la tanda:

1. **Bloqueante.** `docs/ticket_reports/W4-PF-03__oracle.json` conserva `open_doubts[0]` con
   `severity: "alta"` y `needs_adr: true`, premisa que ADR 028 §5.1 ya resolvió. Con ese cierre
   fusionado, `python3 scripts/collect_reports.py --strict` devuelve **1** («alta 1, 1 exigen ADR,
   1 errores») y AGENTS.md §5.6 impide el cierre. Comprobado en esta tanda, no deducido.
2. `media` — el contrato de `withholding_rate` dice que el tipo puede ser «0,076 y 0,028» cuando el
   párrafo final reduce el 19 y el 7 por ciento (`pf_professional_activity_withholding.catala_en.md:117-120`),
   y el fichero del Coder repite el 0,076 en su cabecera y en dos casos (`:11-14`, `:221`, `:230`,
   `:249`). Para `ProfessionalActivity` el art. 95.1 da 15 y 7 por ciento
   (`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md:2997`, `:3003-3011`) y `Withholdings.FixedWithholdings`
   publica 0,06 o 0,028: el 0,076 es 0,19 × 0,40, el tipo de otras clases. Origen: el paréntesis de
   `docs/ADR/028-arbitraje-ss-pf-is.md:557`.
3. `baja` — el fichero del Oracle cita como huella congelada `f5fed69e…`, anterior a la segunda
   congelación (la vigente es `03eaecf5…`).
4. `baja` — el fichero del Oracle cita `pre2027/BOE-A-2006-20764.pre2027-42269705b9fe.md`, que no
   existe: `42269705b9fe` es el sufijo de la instantánea del RIRPF. La de la LIRPF es
   `…-dd330ae0614f.md` (`f6d1505b…`).

Ninguna de las cuatro es una duda legal nueva ni exige ADR: son un cierre caduco y dos citas. Mientras
no se reescriban en las ramas del Coder y del Oracle —cosa que este encargo prohíbe—, el ticket queda
**bloqueado y documentado**, y la fila sigue `pendiente`.

## 5. `W4-PF-06` — cerrado: auditoría nueva y cuatro backends

`wave-2c/W4-PF-06/coder` `94cee516` y `wave-2c/W4-PF-06/oracle` `8326cd69` ya estaban fusionados en
`main` con sus dos cierres; faltaba el de auditoría. Esta tanda lo produce y ejecuta la evidencia que
el cierre del Coder no tenía: su `checks_run` solo corría `interpret`.

| Comprobación | Resultado |
| :--- | :--- |
| `catala-metadata` del módulo frente a la congelada | byte a byte; SHA-256 `d68b63a9…` = `catala_metadata_sha256` del ticket |
| `check_legal_text.py --file` | 0 avisos, 6 párrafos idénticos byte a byte (arts. 102.1, 102.2, 103.1 y 103.2) |
| Cruce ciego: `clerk typecheck` | rc 0 |
| Test del Coder, `ocaml` / `python` / `c` | 15/15, 15/15, 15/15 |
| Test del Oracle, `ocaml` / `python` / `c` | 30/30, 30/30, 30/30 |
| Test de los dos ficheros en `interpret` | 45/45, rc 0 |
| `collect_reports.py --strict` con el cierre nuevo | rc 0 (793 informes, 0 `alta`, 0 `needs_adr`) |

La auditoría concluye **apto** con cuatro dudas `baja`, ninguna con `needs_adr`: (1) la cabecera del
módulo atribuye el art. 101.4 a una instantánea `pre2027` cuyo `use_for` no lo incluye y etiqueta un
fichero de la LIRPF con el sufijo y el commit del RIRPF —el texto es idéntico, así que no hay
divergencia legal, solo la cita—; (2) la `rounding_notes` del art. 103.2 habla de `money` y el módulo
compone en `decimal` por ADR 028 §6.1, con el mismo resultado; (3) el `check` en `skipped` del cierre
del Oracle; (4) la duda del Oracle sobre el empate de medio céntimo, que ADR 003 §3.d punto 4 ya
resuelve.

Sobre el `skipped`: **no bloquea** la puerta estricta —`collect_reports.py` solo convierte en error los
`check` en `fail`—, pero deja dicho que esa puerta es ciega a un rol que no ejecuta. Aquí el ticket se
sostiene por el cruce ciego, no por el gate. Con esas cuatro dudas `baja` y la ejecución en los cuatro
backends, la fila pasa a `auditado`.

## 6. `W4-SS-01` y `W4-SS-03` — bloqueados, y por qué

**`W4-SS-01`**: dos cierres de auditor **mutuamente excluyentes**, los dos solo en ramas locales.
`wave-2c/W4-SS-01/auditor` `9f05ee49` rechaza con una duda `alta`: el fichero del Oracle
(`wave-2c/W4-SS-01/oracle` `1e05b296`) copia como literal, en
`src/lgss/tests/test_ss_general_regime_contribution_base_oracle.catala_en.md:97`, un texto del art.
19.2 que **no está** en `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:375`; la línea 375 dice «Las
bases de cotización … tendrán como tope máximo … y como tope mínimo las cuantías del salario mínimo
interprofesional vigente en cada momento, incrementadas en un sexto, salvo disposición expresa en
contrario», no «El tope mínimo de cotización de los distintos regímenes … se fijará». El rechazo tiene
razón sobre esa rama. La cita literal sí está en `t3/fix-ss01-oracle-quote` `0e389da3`, que no está
fusionada. El otro cierre, `t3/audit-w4-ss-01` `5e0a70ab`, aprueba con dudas `media` y `baja` (entre
ellas «incrementado» frente a «incrementadas» en un comentario del test del Coder). Hace falta **un
único** cierre tras integrar la corrección de la cita; esta tanda no reescribe ninguno de los dos ni
toca el pool.

**`W4-SS-03`**: su cierre de auditor (`wave-2c/W4-SS-03/auditor` `8444ee36`) trae una duda `alta` con
`needs_adr: true` sobre el párrafo de entidades en atribución de rentas del art. 308.1.c) regla 1.ª,
que el módulo cita pero no modela ni declara fuera de alcance. Bloqueado por ADR del Planner, no por
código.

## 7. `W1-18` — hallazgo de Ceuta y Melilla

La reducción del 60 por ciento se aplica en `src/lirpf/2026/withholdings.catala_en.md:550-560` a ocho
clases de renta, entre ellas las agrícola, forestal y de estimación objetiva, cuyos tipos fija el art.
101.5.b) LIRPF (2 y 1 por ciento) y los arts. 95.4 a 95.6 RIRPF, sin cláusula de reducción en el texto
fijado. El caso, la evidencia y el plan de corrección están en
[`docs/FIX_W1-18_ceuta_melilla_2026-12-15.md`](FIX_W1-18_ceuta_melilla_2026-12-15.md). **No se
modifica aquí**: `W1-18` es de la Oleada 1, está `auditado` y su corrección va en rama y PR propias.

## 8. Límites explícitos

- **Ningún módulo de esta tanda es `validado_aeat`.** No hay caso de `tests/golden_aeat/` ni casilla
  del Manual Práctico que recorra estos módulos, y el Modelo 111 se aprueba por Orden, fuera de
  `sources/`.
- **No hay «verde de CI».** GitHub Actions sigue bloqueado por facturación. Las puertas de este
  documento se ejecutaron en local con `scripts/clerk_slot.sh` (plazas compartidas, builds
  serializados) y con el cruce ciego en worktrees temporales que se borran.
- No se ha hecho `merge` a `main`, ni `force push`, ni se ha tocado el pool, la cola, el scheduler,
  `docs/PLAN.md`, billing ni las protecciones.

## 9. Segunda pasada (2026-12-15)

Rama `review/ss-base-contract-20261215`, cortada de `origin/main` `e5bdd775`. Cierra las dos dudas que
§3 y §6 dejaron abiertas en la tanda de la mañana: la `media` de `W4-SS-07` y el bloqueo de `W4-SS-01`.
No toca el resto de la tanda de RETA: `W4-SS-03` sigue bloqueada por ADR (§6) y `W4-SS-04`, `W4-SS-05`
y `W4-SS-06` siguen siendo esqueleto de `scripts/wire_wave2.py` (solo `catala-metadata`, sin código).

### 9.1. `W4-SS-07` — la base elegida negativa se publica con su signo

La reparación es una línea de la definición y el contrato que la explica:

```catala
definition definitive_base_floored_at_group_7 equals
  if minimum_contribution_base > $0 then
    Money.max of chosen_contribution_base, minimum_contribution_base
  else chosen_contribution_base
```

`Money.max of $0` sustituía una base elegida de −$1.234,56 por `$0.00`, que es un importe que nadie ha
elegido: con la cota inaplicable el módulo no tiene nada que elevar y el precepto no manda ningún suelo
sobre la base elegida. La lectura queda escrita en tres sitios —la prosa del `scope`, el contrato de
`chosen_contribution_base` y el comentario de la definición—: una base de cotización negativa no es una
base, es un dato fuera de dominio del llamador (ADR 003 §4.4) que se publica con su signo, y con cota
aplicable la base definitiva no puede quedar por debajo de la mínima del grupo 7 (art. 308.1.a) regla 4.ª,
ADR 036 §1.6). La `catala-metadata` congelada **no se toca**: sigue byte a byte con huella `530b299f…`.

Los esperados que cambian son los dos casos negativos del Coder —−$1.234,56 sin cota (antes `$0.00`) y
$1.323,00 con cota— y el del Oracle, más un caso nuevo en el fichero del Oracle por el lado que antes no
existía: la misma base negativa sin los noventa días. El recuento del Oracle pasa de 61 a 62 escenarios.

### 9.2. `W4-SS-01` — las dos correcciones ya estaban en `main`; un cierre único

Las dos ramas locales que el encargo mandaba integrar son **contenido idéntico** a `origin/main`
`e5bdd775`, comparadas fichero a fichero del ticket contra el HEAD de esa rama (`41ab27bd`): el módulo, el
test del Oracle y los dos cierres son idénticos byte a byte —`git diff --stat 41ab27bd <rama> -- <esas rutas>`
no devuelve nada— y del test del Coder solo difieren las 2 líneas de «incrementado» → «incrementadas en un
sexto» que esta pasada corrige, porque la rama de arreglo aún traía la forma divergente. A nivel de repositorio
las dos ramas están cortadas de un `main` anterior y su diff completo lista 168 y 175 ficheros, que son los
avances de `main` que las ramas no tienen. Con eso, `git merge --no-ff` de cualquiera de las dos produce un
commit sin cambios (el commit vacío se descartó). La fusión de la PR #40 ya había llevado a `main` la frontera del
sexto en 999,99 / 1.000,00 / 1.000,01 → 1.166,66 / 1.166,67 / 1.166,68 (`1e435274`), la cita del art. 19.2
en la línea 375 del BOE (`964dc503`) y la prueba del céntimo del tope de vacaciones a un día
(`0e389da3`). Se comprueba una a una contra `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:375` y con
`check_legal_text.py --file` (37 párrafos revisados, 26 idénticos byte a byte, 0 avisos).

**Qué cierre se conserva y por qué.** Uno solo, `docs/ticket_reports/W4-SS-01__auditor.json`, que nace del
apto `t3/audit-w4-ss-01` (`5e0a70ab`), se ha reverificado contra el árbol de hoy y actualiza sus dudas. El
cierre de rechazo `wave-2c/W4-SS-01/auditor` (`9f05ee49`) **no se integra**, y el informe lo dice con nombre
propio: tenía razón sobre la rama vieja —en `wave-2c/W4-SS-01/oracle` (`1e05b296`) el fichero del Oracle
reproducía como texto fijado un párrafo del art. 19.2 que no existe en la línea 375, y su frontera del sexto
era u y u + 0,02 sin u − 0,01—, y sus tres objeciones ya no se sostienen sobre el árbol de hoy. El cierre
único las absorbe y las sustituye. Además se devuelve la forma literal «incrementadas en un sexto» a un
comentario del test del Coder que decía «incrementado» (la única de las 42 citas entre «» de los tres
ficheros que divergía), sin tocar ninguna aritmética. Las cuatro dudas que quedan son `baja`, ninguna con
`needs_adr`.

La fila de `COVERAGE` pasa a `auditado` en las dos entradas, y el párrafo de la Oleada 4A de cotizaciones ya
describía el estado real (cuatro módulos con código, tres esqueletos).

### 9.3. Ejecuciones de esta pasada

Todo en `sspf-r2` con `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh` (plazas compartidas).
Los cuatro ficheros de test de los dos tickets van agrupados en una sola invocación por backend (214/214 en
cada uno: 52 del Coder y 62 del Oracle de `W4-SS-07`, 50 y 50 de `W4-SS-01`).

| Puerta | Resultado real |
| :--- | :--- |
| `clerk typecheck` | `Typechecking successful!`, rc 0 |
| `clerk test --backend interpret` (4 ficheros) | 214/214, 0 fallidas, rc 0 |
| `clerk test --backend ocaml` (4 ficheros) | 214/214, 0 fallidas, rc 0 |
| `clerk test --backend python` (4 ficheros) | 214/214, 0 fallidas, rc 0 |
| `clerk test --backend c` (4 ficheros) | 214/214, 0 fallidas, rc 0 |
| `check_legal_text.py --file` SS-07 / SS-01 | 0 avisos (30 párrafos, 16 idénticos / 37 y 26) |
| `check_contracts.py` | rc 0 |
| `check_boundaries.py` | rc 0, ningún aviso de `W4-SS-01` ni de `W4-SS-07` |
| `check_repo.py` | rc 0, 49 avisos (los del árbol), ningún `ERROR` |
| `collect_reports.py --strict` | rc 0: 794 informes, 0 `alta`, 0 con `needs_adr` |
| `catala-metadata` de SS-07 frente a la congelada | byte a byte, `530b299f…` |

Límite: `auditado` aquí no es contraste con la AEAT. Ninguno de los dos módulos tiene caso en
`tests/golden_aeat/` ni casilla del Manual Práctico, y el Modelo 111 se aprueba por Orden, fuera de
`sources/`. Las cifras de este apartado son de ejecución local; GitHub Actions sigue bloqueado por
facturación, así que no hay «verde de CI» que citar.
