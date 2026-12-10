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

## Por qué `es/7f/…` y no `es/BOE-A-2006-20764.md`

legalize-es reparte las normas en subdirectorios con los dos primeros caracteres del SHA-1
de su identificador (`.legalize.yml`: `{directory}/{id_sha1_2}/{identifier}.md`). El patrón
`es/BOE-A-*.md` del `traer_norma.sh` de `lean-ley-espanola` corresponde al layout anterior y
ya no resuelve: devuelve 404.

## Campos del MANIFEST

| Campo | Significado |
| :--- | :--- |
| `legalize_path` | ruta del fichero dentro de legalize-es |
| `local_path` | ruta de la copia en este repo |
| `commit` | SHA de 40 hex del commit de origen del fichero |
| `sha256` / `bytes` | huella y tamaño de la copia local |
| `source_updated_at` | `source_updated_at` del frontmatter (última consolidación en el BOE) |
| `source_effective_date` | `last_updated` del frontmatter: entrada en vigor de la redacción incluida |

`pinned_commit` solo se rellena cuando todas las normas comparten commit. Hoy no ocurre: LIRPF
y RIRPF se fijaron en commits distintos (el último que tocó cada fichero), así que el commit de
origen vive en el campo `commit` de cada entrada y `pinned_commit` queda en `null`.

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
- Antes de citar literalmente el art. 24, el art. 85, el art. 101 o la DA 61.ª LIRPF (o los
  arts. 85, 109 y 110 y la DT 22.ª RIRPF), hay que comprobar la redacción a 31 de diciembre
  de 2026 en el BOE, porque el texto de `sources/` es posterior.
- No existe en legalize-es un estado que sea la redacción pura de 2026: los commits con
  efectos 2027 están intercalados con reformas ya vigentes en 2026. Fijar un commit anterior
  a la primera reforma con efectos 2027 perdería reformas en vigor durante 2026 (art. 7
  LIRPF, entre otras).

## Licencia y atribución

Datos reutilizados del BOE conforme a la Resolución de 27 de junio de 2024. Texto consolidado
de carácter meramente informativo. Atribución: Agencia Estatal Boletín Oficial del Estado
(https://www.boe.es).
