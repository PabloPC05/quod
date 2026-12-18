# La puerta `repo-integrity` de Quod CI

El primer job de `.github/workflows/ci.yml` no compila Catala: comprueba la estructura del
repositorio, el texto literal del BOE, las fronteras del backlog, los contratos entre tickets y los
propios comprobadores. Es la puerta de la que cuelgan `catala-verify` y `fuzzing` (`needs`), así que
si no arranca, el resto del workflow no se ejecuta nunca.

## 1. Los cinco comandos del job

Son exactamente los pasos de `repo-integrity`, en ese orden, y no necesitan Nix ni Catala:

```bash
python3 scripts/check_legal_text.py                        # texto literal y ausencia de redacción 2027
python3 scripts/check_boundaries.py                        # fronteras de los umbrales del backlog
python3 scripts/check_contracts.py                         # produces/consumes entre tickets
python3 scripts/check_repo.py                              # estructura, huérfanos y duplicados
python3 -m unittest discover -s scripts/tests -v           # tests de los propios comprobadores
```

`check_repo.py` engancha en su interior las tres primeras para que ningún camino se las salte; la CI
las ejecuta además por separado para que el nombre del paso que falla sea el de la comprobación.

## 2. Reproducir el entorno del job en local

La CI fija `python-version: "3.12"` y `actions/checkout` deja un clon superficial. Las dos cosas se
reproducen sin privilegios:

```bash
# mismo intérprete que la CI
nix shell nixpkgs#python312 --command bash -c 'python3 --version'

# mismo checkout que ve la CI: un solo commit, sin historial ni ficheros ignorados
git clone --depth 1 "file://$PWD" /tmp/quod-ci && cd /tmp/quod-ci
```

Ninguno de los cinco comandos lee el historial de git ni depende de ficheros ignorados (solo
`__pycache__/` lo está), de modo que un clon `--depth 1` sobre un árbol limpio basta como réplica.
Si un comando falla en un árbol de trabajo y no en el clon, la diferencia es el árbol de trabajo.

## 3. Un job que falla no es lo mismo que un job que no arranca

Un run que muere en pocos segundos sin log es casi siempre un problema de plataforma, no de
contenido: los pasos ni se ejecutan, así que no hay salida que leer y `gh run view --log-failed`
responde `log not found`. La anotación del run es la que identifica el motivo:

```bash
gh run view <run_id>            # lista de jobs y ANNOTATIONS; aquí está el motivo real
gh run list --limit 20 --json databaseId,conclusion,event,headBranch,createdAt
```

Caso registrado el 18-12-2026, con `main` en `6a076f2f`: todos los runs de `quod` —`push`,
`pull_request` y `schedule`— fallaban en 3 a 9 segundos con la misma anotación
*«The job was not started because recent account payments have failed or your spending limit needs
to be increased»* (runs `50343622257`, `50267728603`, `50024596109`, `49849597596`; las primeras
muestras fallidas se remontan al 15-12-2026). El repositorio es privado y los repositorios públicos
de la misma cuenta sí ejecutaban workflows con éxito en esas fechas: el bloqueo era de minutos de
Actions en repositorios privados, no del contenido del repositorio. Ningún cambio en
`.github/workflows/ci.yml` ni en `scripts/` podía desbloquearlo; se resuelve en *Settings →
Billing & plans* de la cuenta.

Lo que **no** se hace ante este panorama, por `AGENTS.md` §1 y §«Política de verificación vigente»:
poner `continue-on-error`, retirar pasos, relajar una comprobación o saltarse la puerta con permisos
de administrador. Las puertas se ejecutan en local mientras el bloqueo dure.

## 4. Estado verificado en `main` `6a076f2f` (18-12-2026)

Los cinco comandos, con código de salida 0, en las dos réplicas del entorno del job:

| Réplica | Intérprete | `check_*` | `unittest discover` |
| :--- | :--- | :--- | :--- |
| Árbol de trabajo | Python 3.13.15 | 4/4 en verde | `Ran 983 tests ... OK (skipped=6)` |
| Clon `--depth 1` | Python 3.13.15 | 4/4 en verde | `Ran 983 tests ... OK (skipped=6)` |
| Árbol de trabajo | Python 3.12.14 | 4/4 en verde | `Ran 983 tests ... OK (skipped=6)` |

Es decir: la puerta estaba en verde en el commit que la CI no llegó a evaluar. La diferencia entre
ese verde y el rojo del workflow es la plataforma, y por eso este documento separa las dos
comprobaciones: qué comandos constituyen la puerta y cómo se distingue un fallo de contenido de un
job que no arranca.
