# Aceleración del pipeline (5/5): prompt compacto, BOE incrustado y verificación rápida

- **Fecha:** 2026-12-12
- **Rama:** `feat/pipe-fast-prompts` (sin push ni PR)
- **Alcance:** `scripts/orchestrate_wave2.py` y `scripts/tests/test_orchestrate_wave2.py`. No se toca
  `src/`, `clerk.toml`, `docs/wave2_backlog/` ni `scripts/check_legal_text.py`.

## 1. Qué se midió en la tanda real de 2B y por qué el prompt era el cuello de botella

Cada Coder y cada Oracle de la Oleada 2B tardaba 12–19 min y hacía 101–152 llamadas de herramienta.
La causa no estaba en el trabajo de modelado, sino en lo que el prompt **mandaba hacer antes de
empezar**:

| Lo que el prompt pedía | Coste |
| :--- | :--- |
| «Lee ANTES de escribir nada, enteros: `AGENTS.md`, `docs/PLAN.md`, `docs/GLOSSARY.md`, `docs/CATALA_1X_SPEC.md`, `sources/README.md` y todos los ADR» | 2.978 líneas de documentación (1.949 de `docs/` + `sources/README.md` y 1.029 de `docs/ADR/00*.md`) antes de la primera línea de Catala |
| Abrir la norma autonómica entera para localizar sus artículos | ficheros de 1.483 a 6.963 líneas |
| Cerrar con `check_legal_text.py` entero | 16,8 s medidos en reposo dentro de `check_repo.py` |
| Cuatro o cinco `nix develop` separados | 1,53 s de arranque de devShell cada uno |

## 2. Los tres cambios

### 2.1 `extract_boe_excerpts(root, ticket)`: el texto del BOE viaja resuelto

Resuelve `ticket["source_lines"]` contra `sources/` y lo incrusta en `build_coder_prompt` **y**
`build_oracle_prompt`, en la sección «Texto literal fijado del BOE (listo para copiar byte a byte)»:

- Rangos `ruta:inicio-fin` (1-indexados e inclusivos): se pegan las líneas exactas, sin normalizar
  nada (se conservan sangrías, tabuladores y comillas).
- Etiquetas de redacción 2027 (`nota_2027_excluida` en `W2-CV-01`): **su texto no se lee**. Queda
  solo el aviso `EXCLUIDO (redacción 2027, NO copiar): <ref>`. La comprobación se hace sobre la
  etiqueta, y antes de abrir el fichero, para que ni siquiera se pueda colar por accidente.
- Referencias sin rango (`sources/aux/2012/…pre2013-898f5be7b355.md (art. 68.1)` en `W2-AN-03`) y
  rutas que no existen en el checkout: van a «Lectura opcional», no rompen el prompt.
- Techo de seguridad de **450 líneas** por ticket (`BOE_EXCERPT_LINE_CEILING`). Lo que no cabe se
  cita con su etiqueta, su ruta, su rango y su número de líneas como «lectura selectiva», en lugar
  de truncarse en silencio.

### 2.2 `CHEATSHEET` + `relevant_adr_excerpts(root, ticket, backlog)`

- **Chuleta de 20 líneas** (`CHEATSHEET`, con test que fija el rango 15–20) con las reglas duras:
  `$` nunca `€`; `and`/`or`; `not (…)` con paréntesis; `-- campo: valor` como contrato de cada
  entrada; precedencia de `Money.min`/`Money.max`; `Decimal.truncate`/`integer of` que truncan en
  unidades y no en céntimos (ADR 003 §3.e); `label`/`exception` sin `not cond_B` para silenciar un
  `Conflict`; redondeo único en `decimal` (ADR 003 §3.d); suelo `$0` en toda deducción y en cada
  sumando (ADR 003 §4.1); cuotas de titularidad y fracciones en `[0, 1]` (ADR 003 §3.e.2);
  `Integer.max of (n, 1)` en divisores; límite del tramo inferior en las escalas (ADR 003 §1.2);
  un test por frontera; prohibido `/tmp` fijo.
- **ADR filtrados**: se parte cada `docs/ADR/00*.md` por encabezados de nivel 3 o más y se inyecta
  solo el apartado que nombra el ticket (`W2-CV-06`), o su comunidad **y** uno de sus artículos
  (`Galicia` + `5.Tres`). Si nada lo nombra, se cae a los apartados de su comunidad; si tampoco, el
  prompt lo dice y deja la **lista completa de ADR** como consulta.

Los artículos estatales (`LIRPF 74`, `RIRPF 86.1`) no se usan como aguja: sus convenciones están en
la chuleta y en el ADR 003, y usarlos metía medio ADR en cada ticket.

### 2.3 Verificación rápida del Coder

- Iteración: `clerk test --backend interpret <test_file>`. El intérprete detecta el error de
  sintaxis o de contrato en segundos y no compila los tres backends.
- Puerta de cierre: **una sola** invocación de `nix develop` con
  `clerk typecheck && clerk test --backend interpret <test_file>`, después
  `check_legal_text.py --file <target_file>` (con la nota de fallback de una línea mientras no esté
  fusionado Pipe 3/4) y por último
  `check_repo.py --skip-legal-text --skip-symbol-index --skip-wave2-closures && check_contracts.py && verify-scope <ticket> --role coder`.
- El Coder no corre `--backend ocaml|python|c`: `cross_check_wave2.py` ejecuta los tres backends
  compilados al cruzar su rama con la del Oracle.

## 3. Cifras medidas de los prompts

Generados sobre el backlog real de este checkout (`python3 scripts/orchestrate_wave2.py
prompt-coder|prompt-oracle <ticket>`), tamaño en caracteres y en líneas:

| Ticket | Coder antes | Coder ahora | Oracle antes | Oracle ahora | Líneas de BOE incrustadas | Apartados de ADR |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `W2-AN-03` | 7.823 car / 125 lin | 20.891 car / 247 lin | 7.187 car / 110 lin | 20.154 car | 68 (3 bloques + 1 lectura opcional) | 1 (`ADR 005 §3 Andalucía`) |
| `W2-CT-03` | 5.836 car / 89 lin | 9.602 car / 142 lin | 5.237 car / 75 lin | 8.876 car | 13 (1 bloque) | 1 (`ADR 005 §11 Cataluña`) |
| `W2-CV-01` | 7.983 car / 124 lin | 23.717 car / 307 lin | 7.329 car / 107 lin | 22.993 car | 92 (5 bloques) + 1 excluida | 6 (`ADR 005 §12–§16`, por comunidad) |
| `W2-AN-01` | — | 23.226 car / 317 lin | — | 22.517 car | 102 (5 bloques) | 3 (`ADR 005 §1–§3`, por comunidad) |
| `W2-GA-04` | 6.612 car / 102 lin | 12.726 car / 173 lin | 5.986 car / 87 lin | 12.010 car | 24 (2 bloques) | 1 (`ADR 004 §1`) |
| `W2-CV-06` | 8.142 car / 123 lin | 16.039 car / 213 lin | 7.550 car / 108 lin | 15.275 car | 40 (2 bloques) | 1 (`ADR 005 §12 Comunitat Valenciana`) |

El prompt crece porque **absorbe la lectura**: lo que antes eran 2.978 líneas de documentación
obligatoria más la norma entera, ahora son 20 líneas de chuleta, entre 13 y 102 líneas de BOE
exactas y entre 1 y 13 líneas de los apartados de ADR que citan el ticket.

Los dos filtrados que pedía la Oleada 2B, comprobados sobre el repo real:

| Ticket | Artículos | Apartado recibido | Por qué |
| :--- | :--- | :--- | :--- |
| `W2-CV-06` | `Valencia 4.Uno.e`, `Valencia 4.Uno.f` | `docs/ADR/005…md §12 (Comunitat Valenciana)` — «la minoración por renta se aplica al límite, no al resultado» | El título del apartado nombra `W2-CV-06`. |
| `W2-GA-04` | `Galicia 5.Tres`, `Galicia 5.Cuatro` | `docs/ADR/004…md §1` — «se incrementará en 250 euros adicionales por cada hijo/a» | El apartado dice «Galicia» y `art. 5.Tres.2.b)`. |

Y el filtro **no** arrastra apartados ajenos: `W2-GA-04` solo recibe apartados del ADR 004 (el
apartado de Extremadura del ADR 007 no entra, porque el número de artículo solo vale acompañado de
su comunidad: el `5.Cuatro` extremeño no es el gallego), y `W2-CV-06` no recibe el §13.

## 4. Cifras medidas de la verificación

`/usr/bin/time` y devShell ya compilado, comandos tal cual los pide el prompt. **Aviso:** estas
cifras de reloj se tomaron con la máquina razonablemente libre; después el mismo host quedó
sobresaturado (load 20,7 sobre 6 cores, CPU PSI *some* al 90 %, con 15 worktrees corriendo
`clerk typecheck` a la vez) y en ese estado cualquier tiempo de reloj deja de ser comparable. Los
números absolutos son indicativos: lo que sostiene la decisión son las tres cifras estructurales de
la última columna.

| Paso | Antes | Ahora |
| :--- | ---: | ---: |
| Sesiones de `nix develop` en la puerta | 5 (7,65 s solo de arranque) | **1** |
| `clerk typecheck` | 51,18 s | 51,18 s (una vez, dentro de esa sesión) |
| `clerk test` | 13,57 s (proyecto entero, 5.144 tests) | 0,73 s (`--backend interpret` del fichero del ticket) |
| `check_legal_text.py` | 16,78 s (repo entero) | 0,3 s con `--file` (cifra de Pipe 3/4; hoy el flag no existe y el fallback medido son 16,78 s) |
| `check_repo.py` | 17,67 s (sin skips) | 0,85 s (`--skip-legal-text --skip-symbol-index --skip-wave2-closures`) |
| `check_contracts.py` + `verify-scope` | 0,34 s | 0,34 s |
| **Total de la puerta** | **≈ 90,4 s** | **≈ 54,9 s** con `--file` (≈ 71,4 s con el fallback de hoy) |

Lo que no depende de la carga del host: **1 sesión de `nix develop` en vez de 5**, **un fichero de
test en vez de los 5.144 del proyecto**, y **el texto legal por fichero en vez del repo entero**.

Eso es un −39 % medido en reposo y, sobre todo, **una sola sesión de `nix develop` en vez de cinco**.
Los 2 min 22 s y los 58 s de la tanda real se midieron con la máquina cargada de agentes en paralelo;
en reposo los mismos pasos dan 90 s y 16,8 s. Lo que viaja no es la cifra absoluta sino la estructura:
una sesión, el test de un fichero y el texto legal por fichero en lugar del repo entero.

## 5. Garantías jurídicas que no se han perdido

- El texto legal se sigue copiando **byte a byte**, y ahora el extracto viene ya resuelto y se
  compara con `sources/` en los tests (no en un comentario): `ExtractoDelRepoRealTest` verifica que
  lo incrustado es exactamente `sources/…[inicio-1:fin]` para `W2-AN-03`, `W2-CT-03` y `W2-CV-01`,
  en el prompt del Coder y en el del Oracle.
- **Ninguna redacción de 2027 se pega como vigente.** `W2-CV-01` lleva su aviso de exclusión y el
  test comprueba que el `29,25 %` de la nota de 2027 no aparece en el prompt mientras que el
  `29,35 %` de la escala de 2026 sí.
- El Oracle sigue siendo ciego: no recibe el fichero del Coder ni sus tests, y su puerta sigue
  siendo `clerk typecheck` en verde.
- La `catala-metadata` congelada, su huella, los `scopes`, los umbrales y el contrato de archivos por
  rol siguen en el prompt sin cambios.
- Los ADR que importan siguen delante del agente: los que citan el ticket, entran enteros (apartado a
  apartado); los demás quedan en la lista de consulta, y las convenciones transversales del ADR 003
  están en la chuleta con su referencia de sección.

## 6. Pruebas

- `python3 -m unittest discover -s scripts/tests -v`: **337 tests OK** (70 de ellos en
  `scripts/tests/test_orchestrate_wave2.py`, 24 nuevos).
- Tests nuevos: extracción exacta del rango (`W2-AN-01` con sus cinco bloques), referencia sin rango
  de `W2-AN-03`, ruta inexistente, exclusión estricta de `nota_2027_excluida` (`W2-CV-01`), techo de
  450 líneas con aviso de lectura selectiva, texto incrustado sin normalizar, filtrado de ADR
  (`W2-CV-06` → ADR 005 §12, `W2-GA-04` → ADR 004 §1, y negativo: el `5.Cuatro` de Extremadura no
  entra en un ticket gallego), caída al respaldo por comunidad y lista completa de ADR cuando nada
  coincide, la chuleta de 20 líneas y la puerta del Coder en una sola invocación de `nix develop`.
- `python3 scripts/check_repo.py --skip-legal-text --skip-symbol-index --skip-wave2-closures`:
  **falla, y ya fallaba antes**. Los 14 errores son `consumes`/`produces` que no coinciden con la
  `catala-metadata` congelada de los fragmentos de `asturias`, `canarias`, `castilla_y_leon`,
  `extremadura`, `illes_balears` y `murcia`. Comprobado en un worktree temporal sobre `e5695b7`
  (commit anterior a este trabajo): mismo `exit=1` y los mismos 14 errores. No es de este ticket y no
  se toca `docs/wave2_backlog/`; lo arregla el Planner/Integrador de cada comunidad.

## 7. Deuda y riesgos

- **`check_legal_text.py --file` todavía no existe en este checkout** (llega con Pipe 3/4). El prompt
  lleva la nota de fallback de una línea; mientras no se fusione, el paso 2 cuesta 16,8 s y no 0,3 s.
- **`clerk test` sin `--backend` ya usa el intérprete en este repo** (5.144 tests en 13,57 s, sin
  compilar ocaml/python/c). El recorte real de la puerta viene del alcance (un fichero en vez del
  proyecto) y de la sesión única, no de cambiar de backend; `--backend interpret` se pide explícito
  para que no dependa del valor por defecto de `clerk.toml`.
- **El techo de 450 líneas** puede dejar fuera un bloque legítimo en un ticket futuro con artículos
  muy largos. No trunca ni falla: lo cita con su rango y su tamaño, y el agente lo abre si lo
  necesita.
- **El filtro de ADR no es exhaustivo por diseño.** Un apartado que discuta el artículo sin nombrar
  ni el ticket ni la comunidad no entra. Por eso el prompt mantiene la lista completa de ADR y la
  chuleta cubre las convenciones transversales del ADR 003, que es el único que no se filtra por
  comunidad.
- `check_repo.py` en rojo por los 14 errores preexistentes hace que el paso 3 de la puerta del Coder
  falle por motivos ajenos a su ticket: es la primera cosa que conviene arreglar antes de la próxima
  tanda.
