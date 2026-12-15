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

## 10. `W4-PF-03` recuperado (segunda pasada, rama `review/pf03-recovery-20261215`)

El ticket se dio por bloqueado en §4 por un cierre caduco, no por un defecto del modelo. Esta pasada
recupera las dos ramas tal como estaban (`wave-2c/W4-PF-03/coder` `aa5d5344` y `…/oracle` `d633c335`) y
repara lo que impedía integrarlo.

### 10.1. El tipo de las actividades profesionales era el de otra clase de renta

El contrato de `withholding_rate` decía que W1-18 entrega «0,076 y 0,028» para una actividad
profesional en Ceuta y Melilla, y el fichero del Coder repetía el `0.076` en su cabecera y en dos casos.
Para `ProfessionalActivity`, el art. 95.1 da el 15 por ciento en el párrafo primero (`:2997`) y el 7 por
ciento en el párrafo cuarto (`:3003-3011`), y la reducción del 60 por ciento del párrafo final (`:3013`)
los deja en **0,06** y **0,028**. El 0,076 es 0,19 × 0,40: el 19 por ciento de otras clases de renta de
`Withholdings.FixedWithholdings` (W1-18), que publica justo eso para `ProfessionalActivity` —`if
professional_seven_percent_rate_applies then 7% else 15%` (`src/lirpf/2026/withholdings.catala_en.md:527-528`)
y `statutory_rate * 40%` (`:574-576`)—. Corregido el contrato del módulo con la línea del BOE de cada
porcentaje, la cabecera del test del Coder y sus dos casos de Ceuta y Melilla, con las aserciones
recalculadas a mano: 1.000,00 × 0,028 = 28,00 (el tramo de inicio prevalece) y 1.000,00 × 0,06 = 60,00
(fuera del tramo, el tipo de W1-18 se consume tal cual).

### 10.2. Cierre del Oracle y citas

- La duda `alta` con `needs_adr: true` sobre la base negativa **desaparece**: su premisa la resolvió
  ADR 028 §5.1, el módulo publica `withholding_base = gross_income_paid` con su signo y los dos esperados
  del Oracle (−$185,18 al 15 por ciento y −$86,42 al 7 por ciento de inicio) son los que el ADR manda.
- Huella congelada: de `f5fed69e…` a la vigente `03eaecf5…`, que es la del texto congelado con su salto
  de línea final; el bloque de la valla del módulo es byte a byte ese texto con `rstrip("\n")` (§2).
- Instantánea: `pre2027/BOE-A-2006-20764.pre2027-42269705b9fe.md` no existe —ese sufijo es el del RIRPF—
  y pasa a `pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md`, comprobado con `ls` sobre el directorio.

### 10.3. Ejecuciones

| Puerta | Resultado real |
| :--- | :--- |
| `clerk typecheck` | `Typechecking successful!`, rc 0 |
| `clerk test --backend interpret` (2 ficheros) | 41/41 (21 + 20), rc 0 |
| `clerk test --backend ocaml` | 41/41, rc 0 |
| `clerk test --backend python` | 41/41, rc 0 |
| `clerk test --backend c` | 41/41, rc 0 |
| `check_legal_text.py --file` | 0 avisos (28 párrafos revisados, 22 idénticos byte a byte); los 23 párrafos legales del módulo son idénticos byte a byte a las dos instantáneas citadas |
| `check_contracts.py`, `check_boundaries.py`, `check_repo.py` | rc 0 |
| `collect_reports.py --strict` | rc 0 |

Límite: `auditado` no es `validado_aeat`. El Modelo 111 se aprueba por Orden, fuera de `sources/`, y no
hay casilla del Manual Práctico ni caso de `tests/golden_aeat/` que recorra este módulo: no hay contraste
con la AEAT ni conformidad declarada.
