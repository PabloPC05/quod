# sources/ — BOE consolidado fijado

Texto literal del BOE consolidado, tal como lo publica
[`legalize-dev/legalize-es`](https://github.com/legalize-dev/legalize-es). Nada de este
directorio se edita a mano: es la copia byte a byte de lo que dice el origen y cualquier
retocado rompe la trazabilidad que exige `AGENTS.md` (§1.1).

## Fijación

Cada norma está atada a un commit de origen concreto y a su SHA-256, anotados en
`MANIFEST.json`. Nunca a una rama móvil.

```bash
# Fijar o refrescar una norma (resuelve el último commit que tocó el fichero)
scripts/fetch_norm.sh <legalize_path> <local_path> [commit]

# Recomprobar que lo descargado sigue coincidiendo con el SHA-256 del MANIFEST
scripts/fetch_norm.sh --verify
```

Ejemplo real de la Oleada 1:

```bash
scripts/fetch_norm.sh es/7f/BOE-A-2006-20764.md sources/lirpf_35_2006/2026/BOE-A-2006-20764.md
scripts/fetch_norm.sh es/34/BOE-A-2007-6820.md sources/lirpf_35_2006/2026/BOE-A-2007-6820.md
```

El script es idempotente: si el fichero local ya tiene el SHA-256 del commit fijado no lo
reescribe y el MANIFEST queda intacto.

Instantánea de una redacción histórica: es una entrada más del MANIFEST, con la misma ruta de
legalize-es que la norma vigente y `commit` obligatorio, porque el script no puede adivinar qué
redacción se busca (sin commit resolvería el último del fichero, que ya es la posterior).

```bash
scripts/fetch_norm.sh es/7f/BOE-A-2006-20764.md \
  sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md \
  dd330ae0614f9cf0baed9f67923437b00efbd706
```

El script empareja la entrada por `local_path` y solo recurre a `legalize_path` si ningún destino
coincide, de modo que una instantánea nunca sobrescribe la entrada de la redacción vigente.

## Por qué `es/7f/…` y no `es/BOE-A-2006-20764.md`

legalize-es reparte las normas en subdirectorios con los dos primeros caracteres del SHA-1
de su identificador (`.legalize.yml`: `{directory}/{id_sha1_2}/{identifier}.md`). El patrón
`es/BOE-A-*.md` del `traer_norma.sh` de `lean-ley-espanola` corresponde al layout anterior y
ya no resuelve: devuelve 404.

## Campos del MANIFEST

| Campo | Significado |
| :--- | :--- |
| `id` | identificador de la entrada (`LIRPF_35_2006`, `RIRPF_439_2007`, `LIRPF_35_2006_PRE2027_A`, …) |
| `legalize_path` | ruta del fichero dentro de legalize-es |
| `local_path` | ruta de la copia en este repo |
| `commit` | SHA de 40 hex del commit de origen del fichero |
| `sha256` / `bytes` | huella y tamaño de la copia local |
| `source_updated_at` | `source_updated_at` del frontmatter (última consolidación en el BOE) |
| `source_effective_date` | `last_updated` del frontmatter: entrada en vigor de la redacción incluida |
| `snapshot_of` | solo en `pre2027/`: `id` de la norma de la que la entrada es una instantánea histórica |
| `use_for` | solo en `pre2027/`: preceptos para los que esa versión es la redacción vigente durante 2026 |
| `reason` | solo en `pre2027/`: por qué ese commit aísla la redacción de 2026 |

`pinned_commit` solo se rellena cuando todas las normas comparten commit. Hoy no ocurre: LIRPF
y RIRPF se fijaron en commits distintos (el último que tocó cada fichero), y sus instantáneas
pre2027 se fijan al commit anterior a la reforma con efectos 2027, así que el commit de origen
vive en el campo `commit` de cada entrada y `pinned_commit` queda en `null`.

## Vigencia: las versiones fijadas incluyen redacciones con efectos 2027-01-01

Comprobado el 2026-12-10 contra el frontmatter y las notas de consolidación del propio texto.
El `main` de legalize-es **ya aplica en el cuerpo** reformas con efectos desde el 1 de enero de
2027, así que estas normas **no son la redacción vigente para el ejercicio 2026** en los
artículos siguientes:

| Norma | Bloques en redacción 2027 | Norma modificadora |
| :--- | :--- | :--- |
| LIRPF | art. 24 (párrafo 1 y 2) | RDL 29/2026, de 6 de octubre (art. 6.3.1); RDL 26/2026, de 29 de septiembre (art. 6.3.1) |
| LIRPF | art. 85 (apartado 1, escala por suma de valores catastrales) | RDL 29/2026 (art. 6.3.2); RDL 26/2026 (art. 6.3.2) |
| LIRPF | art. 101 (apartado 11) | RDL 43/2026, de 24 de noviembre (art. 2.1) |
| LIRPF | disposición adicional 61.ª (20.048,45 → 23.171,89 €) | RDL 38/2026, de 17 de noviembre (art. 5) |
| RIRPF | art. 85 (nuevo apartado 3) | RDL 38/2026 (art. 6) |
| RIRPF | art. 109 (apartado 2) | RDL 43/2026 (art. 2.4) |
| RIRPF | art. 110 (nuevo apartado 5) | RDL 43/2026 (art. 2.5) |
| RIRPF | disposición transitoria 22.ª (nueva, pagos fraccionados 2027) | RDL 43/2026 (art. 2.6) |

Consecuencias para la Oleada 1:

- Los artículos de los arts. 17–20, 48, 50, 57, 63 y 79–81 LIRPF, que son el corte vertical
  del MVP, **no** están afectados por esas reformas.
- Para citar literalmente esos ocho preceptos hay que usar la redacción de `pre2027/`, no la del
  fichero de `2026/`: la de `2026/` es la que entra en vigor el 1 de enero de 2027.

## `pre2027/`: redacción vigente durante 2026 de los preceptos reformados en 2027

Sí existen en legalize-es estados con la redacción de 2026 de estos preceptos: son los commits
**padre inmediato** de la versión fijada en `2026/`. La última consolidación de cada fichero es
justamente la que aplica las reformas con efectos 1 de enero de 2027, así que el commit anterior
tiene el texto vigente durante 2026. Los dos son ficheros completos, sin recortar ni retocar.

| Precepto | Fichero pre2027 | Commit | Reforma con efectos 2027 |
| :--- | :--- | :--- | :--- |
| LIRPF art. 24 | `pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md` | `dd330ae0614f` | art. 6.3.1 RDL 29/2026, de 6 de octubre (la modificación gemela del art. 6.3.1 RDL 26/2026 se dejó sin efecto) |
| LIRPF art. 85 (apartado 1) | ídem | `dd330ae0614f` | art. 6.3.2 RDL 29/2026 (y art. 6.3.2 RDL 26/2026, dejado sin efecto) |
| LIRPF art. 101.11 | ídem | `dd330ae0614f` | art. 2.1 RDL 43/2026, de 24 de noviembre |
| LIRPF DA 61.ª | ídem | `dd330ae0614f` | art. 5 RDL 38/2026, de 17 de noviembre |
| RIRPF art. 85 | `pre2027/BOE-A-2007-6820.pre2027-42269705b9fe.md` | `42269705b9fe` | art. 6 RDL 38/2026 (añade el apartado 3 y numera el antiguo 3 como 4) |
| RIRPF art. 109.2 | ídem | `42269705b9fe` | art. 2.4 RDL 43/2026 |
| RIRPF art. 110.5 | ídem | `42269705b9fe` | art. 2.5 RDL 43/2026 |
| RIRPF DT 22.ª | — (no existe antes) | — | art. 2.6 RDL 43/2026: precepto nuevo, sin redacción de 2026 que aislar |

Los SHA-256 y los `id` de cada entrada están en `MANIFEST.json`: `LIRPF_35_2006_PRE2027_A` (que
declara en `use_for` los cuatro preceptos de la LIRPF) y `RIRPF_439_2007_PRE2027_A` (los tres del
RIRPF con redacción anterior).

Cómo se comprobó, precepto por precepto (2026-12-10):

1. El diff completo entre cada instantánea y su versión fijada en `2026/` no toca nada más. En la
   LIRPF cambian solo los arts. 24, 85 y 101 y la DA 61.ª; en el RIRPF, solo los arts. 85, 109 y
   110, además del alta de la DT 22.ª. Ni el art. 7 LIRPF ni el resto del texto se mueven, así
   que no se pierde ninguna reforma ya vigente en 2026.
2. Dentro de cada precepto la única diferencia es la reforma con efectos 2027: el texto operativo
   de la instantánea es el de 2026 (el 2 % del art. 85, los 20.048,45 € de la DA 61.ª, el 70 %
   del art. 109.2 RIRPF…) y todas las notas que aparecen o desaparecen citan efectos 1 de enero de
   2027. Ninguna línea cambiada cita efectos 2026.
3. La nota del Real Decreto-ley 26/2026 que conservan los arts. 24 y 85 LIRPF está expresamente
   dejada sin efecto por la Resolución de 2 de octubre de 2026: es historia textual publicada en
   2026, no Derecho aplicable.

Ambas comprobaciones son reproducibles con `diff` entre la instantánea y el fichero de `2026/`,
porque las dos versiones están fijadas con su commit y su SHA-256.

## Licencia y atribución

Datos reutilizados del BOE conforme a la Resolución de 27 de junio de 2024. Texto consolidado
de carácter meramente informativo. Atribución: Agencia Estatal Boletín Oficial del Estado
(https://www.boe.es).
