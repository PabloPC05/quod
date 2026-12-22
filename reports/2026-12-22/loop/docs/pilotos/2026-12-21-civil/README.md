# Piloto autónomo del 21 de diciembre de 2026

El supervisor integró dos unidades T1 del Código Civil en la rama aislada [pilot/civil de Quod](https://github.com/PabloPC05/quod/tree/6019f690ea467a4f352e9b12fe3f47a1d088c68a). Las dos quedaron en `PARTIAL`, con trabajo residual pendiente. El plan terminó sin bloqueos y sin obligaciones formalizadas por completo.

| Unidad | Alcance | Casos | Commit en Quod |
| --- | --- | ---: | --- |
| Artículo 240 | Umbral con años ya cumplidos | 4 | [0331721](https://github.com/PabloPC05/quod/commit/03317218ccedd6157958e2d43a1ef8ae42179ce1) |
| Artículo 241 | Edad, consentimiento y forma, bajo el supuesto de minoría de edad | 6 | [6019f69](https://github.com/PabloPC05/quod/commit/6019f690ea467a4f352e9b12fe3f47a1d088c68a) |

## Ejecución

Se usaron [quod-loop f4abd1e](https://github.com/PabloPC05/quod-loop/commit/f4abd1e2fbc13fc7f1ce60b5117d27278b3c140f), [Quod 7ffefd8](https://github.com/PabloPC05/quod/commit/7ffefd836c1e19c59944b636eb8dba124a77768b) y Catala 1.3.2. El [plan y las pruebas](https://github.com/PabloPC05/quod/commit/d68d2afde9cd01680d550f005b0f640c04347e95) se fijaron antes de la primera redacción.

En esta ejecución se preparó la cola fuera del CLI con `syncCorpus` y `maxArticlesPerUnit: 1`. Esa llamada leyó 5.771 obligaciones y creó 5.437 unidades antes de arrancar el supervisor. Por eso el primer evento de `live.jsonl` registra cero unidades nuevas. El plan solo autorizaba los dos artículos de la tabla.

Cada unidad pasó sus seis comprobaciones al primer intento en una sesión independiente de Luna. No hubo intervención manual ni se activó la reparación automática. Al reiniciar el supervisor sobre la misma cola se mantuvieron los dos intentos y el mismo commit final. El resultado solo acredita este alcance técnico parcial.

## Evidencias

- [Informe inicial](verified-live.json) y [registro de ejecución](live.jsonl).
- [Informe tras el reinicio](verified-replay.json) y [registro del reinicio](replay.jsonl).
- Cada entrada de `verified` identifica un [manifiesto](manifests/) por su huella SHA-256. Su campo `gate_ref` identifica el [registro de comprobaciones](gates/). Las huellas se calculan sobre JSON canónico con claves ordenadas, sin espacios y en UTF-8.

## Repetición desde una cola vacía

Usa el CLI corregido y un checkout de herramientas de Quod con la API 1.1 en el entorno de Catala. Ejecuta desde la raíz de quod-loop. El ejemplo parte del commit del plan previo a las integraciones y crea una rama local en un clon temporal. La variable `TOOLS` apunta al checkout de herramientas.

```sh
set -eu
TOOLS="$(cd tmp/quod-phase1a && pwd)"
PILOT="$(mktemp -d)"
git clone --no-checkout --single-branch --branch pilot/civil git@github.com:PabloPC05/quod.git "$PILOT/data"
git -C "$PILOT/data" checkout --detach d68d2afde9cd01680d550f005b0f640c04347e95
git -C "$PILOT/data" branch -f pilot/civil HEAD
git -C "$PILOT/data" remote remove origin
mkdir "$PILOT/drafts"
node src/cli.ts init --db "$PILOT/queue.sqlite" --tools-root "$TOOLS" --data-root "$PILOT/data" --json
```

Para inspeccionar la agrupación sin escribir unidades ni abrir sesiones de Luna, usa la vista previa.

```sh
node src/cli.ts sync-corpus --db "$PILOT/queue.sqlite" --tools-root "$TOOLS" --data-root "$PILOT/data" \
  --target-ref refs/heads/pilot/civil --scopes estatal --tax-year 2026 --max-articles-per-unit 1 --dry-run --json
```

En un piloto autorizado, ejecuta el supervisor desde la cola inicializada. Repite el mismo comando para comprobar el reinicio.

```sh
node src/cli.ts run --luna --watch --drain --sync --scopes estatal --tax-year 2026 \
  --max-articles-per-unit 1 --max-units 1 --poll-seconds 2 --db "$PILOT/queue.sqlite" \
  --tools-root "$TOOLS" --data-root "$PILOT/data" --draft-root "$PILOT/drafts" \
  --target-ref refs/heads/pilot/civil --json
```

Las dos unidades explícitas conservan su identidad también con el límite predeterminado de tres. El total de unidades nuevas depende de los cierres heredados que comunique la versión de la API. Las huellas y los tiempos publicados corresponden a la ejecución histórica.
