#!/usr/bin/env bash
# Descarga una norma del BOE consolidado (legalize-es) y la fija en sources/ con su commit de
# origen y su SHA-256 anotados en sources/MANIFEST.json.
#
# El texto descargado se copia byte a byte: el script nunca lo transforma.
#
# Uso:
#   scripts/fetch_norm.sh <legalize_path> <local_path> [commit]
#   scripts/fetch_norm.sh --add --id <id> [--boe-id <boe>] [--tax-year <año>]
#                          [--ccaa <ccaa>] [--title <título>] <legalize_path> <local_path> [commit]
#   scripts/fetch_norm.sh --verify
#   scripts/fetch_norm.sh --help
#
# Sin commit explícito se resuelve el SHA del último commit de legalize-es que tocó
# <legalize_path>, de modo que la fijación nunca apunta a una rama móvil.
#
# Una misma ruta de legalize-es puede estar fijada en varios destinos: la redacción vigente de la
# norma y una o más instantáneas históricas (p. ej. sources/lirpf_35_2006/2026/pre2027/). Cada
# destino es una entrada propia del MANIFEST con su id, su commit y su SHA-256; el emparejamiento
# va por `local_path` y solo recurre a `legalize_path` si ningún destino coincide. En las
# instantáneas históricas (campos `snapshot_of` o `historical_of`) el commit es obligatorio: sin
# él el script resolvería el último commit del fichero, que ya es la redacción posterior.
#
# `--add` da de alta la entrada en el MANIFEST antes de descargar, para no editar el JSON a mano
# ni depender de que la entrada exista. Si ya hay una entrada con ese `id` o ese `local_path`, no
# la duplica: la reutiliza y solo rellena los campos que falten.
#
# Idempotente: si el fichero local ya tiene el SHA-256 del commit fijado no se reescribe y el
# MANIFEST conserva sus valores. Cada norma guarda su propio campo `commit`; el campo global
# `pinned_commit` solo se rellena cuando todas las normas coinciden en commit, y si difieren
# queda en null con la explicación en `pinned_commit_note`.
#
# Variables de entorno:
#   LEGALIZE_REPO  repo de origen (por defecto legalize-dev/legalize-es)
set -euo pipefail

LEGALIZE_REPO="${LEGALIZE_REPO:-legalize-dev/legalize-es}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MANIFEST="$ROOT/sources/MANIFEST.json"

uso() {
  cat <<'USO'
Uso:
  scripts/fetch_norm.sh <legalize_path> <local_path> [commit]
  scripts/fetch_norm.sh --add --id <id> [--boe-id <boe>] [--tax-year <año>]
                         [--ccaa <ccaa>] [--title <título>]
                         <legalize_path> <local_path> [commit]
  scripts/fetch_norm.sh --verify

  <legalize_path>  ruta del fichero dentro de legalize-es,
                   p. ej. es/7f/BOE-A-2006-20764.md
  <local_path>     ruta destino relativa a la raíz del repo, dentro de sources/,
                   p. ej. sources/lirpf_35_2006/2026/BOE-A-2006-20764.md
  [commit]         SHA completo (40 hex) del commit de legalize-es. Si se omite se
                   resuelve el último commit que tocó <legalize_path>; es obligatorio
                   en las instantáneas históricas (campos 'snapshot_of' o
                   'historical_of').

  --add            da de alta la entrada en sources/MANIFEST.json antes de descargar.
  --id             identificador de la entrada nueva (obligatorio con --add).
  --boe-id         identificador del BOE de la norma (p. ej. BOE-A-2011-18161).
  --tax-year       ejercicio al que sirve la copia (p. ej. 2026).
  --ccaa           comunidad autónoma, solo en las normas de sources/ccaa/.
  --title          título oficial de la norma, tal cual lo publica el BOE.

  --verify         recomprueba el SHA-256 de todo lo listado en sources/MANIFEST.json
                   y falla si algún fichero no coincide, no existe o está duplicado.
USO
}

fallo() {
  printf 'fetch_norm: %s\n' "$*" >&2
  exit 1
}

sha256_de() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | cut -d' ' -f1
  elif command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$1" | cut -d' ' -f1
  else
    fallo "no encuentro sha256sum ni shasum en el sistema"
  fi
}

exigir_json_manifest() {
  [ -f "$MANIFEST" ] || fallo "no existe $MANIFEST"
  python3 -c 'import json,sys; json.load(open(sys.argv[1], encoding="utf-8"))' "$MANIFEST" \
    || fallo "$MANIFEST no es JSON válido"
}

# SHA del último commit que tocó la ruta indicada. gh primero; API pública con curl si no hay gh.
resolver_commit() {
  local ruta="$1" sha=""
  if command -v gh >/dev/null 2>&1; then
    sha="$(gh api "repos/$LEGALIZE_REPO/commits?path=$ruta&per_page=1" --jq '.[0].sha' 2>/dev/null || true)"
  else
    sha="$(curl -sfL --retry 3 --retry-delay 2 \
        -H 'Accept: application/vnd.github+json' \
        "https://api.github.com/repos/$LEGALIZE_REPO/commits?path=$ruta&per_page=1" \
      | python3 -c 'import json,sys; print(json.load(sys.stdin)[0]["sha"])' 2>/dev/null || true)"
  fi
  [[ "$sha" =~ ^[0-9a-f]{40}$ ]] || fallo "no pude resolver el último commit de $ruta en $LEGALIZE_REPO"
  printf '%s' "$sha"
}

# Vuelca en MANIFEST.json los datos de la norma recién fijada. Solo reescribe si algo cambia,
# para que repetir el comando deje el repo intacto.
anotar_en_manifest() {
  local legalize_path="$1" local_path="$2" commit="$3" sha="$4" bytes="$5" destino="$6"
  python3 - "$MANIFEST" "$legalize_path" "$local_path" "$commit" "$sha" "$bytes" "$destino" <<'PY'
import json
import re
import sys

manifest_path, legalize_path, local_path, commit, sha, size, destino = sys.argv[1:8]

with open(manifest_path, encoding="utf-8") as fh:
    datos = json.load(fh)

normas = datos.get("norms")
if not isinstance(normas, list):
    sys.exit("fetch_norm: sources/MANIFEST.json no tiene una lista 'norms'")

# El destino manda: si el fichero local es el de esta entrada, se anota en ella. Solo si ningún
# `local_path` coincide se recurre a `legalize_path`, que puede estar compartida por varias
# entradas (la redacción vigente y sus instantáneas históricas).
objetivo = None
for norma in normas:
    if norma.get("local_path") == local_path:
        objetivo = norma
        break
if objetivo is None:
    for norma in normas:
        if norma.get("legalize_path") == legalize_path:
            objetivo = norma
            break
if objetivo is None:
    sys.exit(
        "fetch_norm: ninguna entrada de MANIFEST.json coincide con "
        f"legalize_path={legalize_path!r} ni local_path={local_path!r}"
    )

# Metadatos de vigencia que declara el propio fichero en su frontmatter YAML.
cabecera = {}
with open(destino, encoding="utf-8") as fh:
    primera = fh.readline()
    if primera.strip() == "---":
        for linea in fh:
            if linea.strip() == "---":
                break
            m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):[ \t]*(.*)$", linea.rstrip("\n"))
            if m:
                valor = m.group(2).strip()
                if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in "\"'":
                    valor = valor[1:-1]
                cabecera[m.group(1)] = valor or None

objetivo["legalize_path"] = legalize_path
objetivo["local_path"] = local_path
objetivo["commit"] = commit
objetivo["sha256"] = sha
objetivo["bytes"] = int(size)
objetivo["source_updated_at"] = cabecera.get("source_updated_at")
objetivo["source_effective_date"] = cabecera.get("last_updated")

commits = [n.get("commit") for n in normas]
if commits and all(c == commits[0] for c in commits):
    datos["pinned_commit"] = commits[0]
    datos["pinned_commit_note"] = (
        "Todas las normas comparten commit de origen; cada entrada repite su propio campo 'commit'."
    )
else:
    datos["pinned_commit"] = None
    datos["pinned_commit_note"] = (
        "Cada norma se fija a un commit concreto de legalize-es —el último que tocó su fichero o, "
        "en las instantáneas históricas, el commit cuya redacción se conserva—, y esos commits "
        "difieren, por lo que no hay un commit único: el commit de origen de cada norma está en su "
        "campo 'commit'."
    )

nuevo = json.dumps(datos, indent=2, ensure_ascii=False) + "\n"
with open(manifest_path, encoding="utf-8") as fh:
    actual = fh.read()
if nuevo != actual:
    with open(manifest_path, "w", encoding="utf-8") as fh:
        fh.write(nuevo)
PY
}

# Da de alta una norma nueva en MANIFEST.json (`--add`), con los metadatos que no se pueden
# deducir del fichero descargado. Si la entrada ya existe —por `id` o por `local_path`— no la
# duplica: reutiliza la que hay y solo rellena los campos que estén vacíos.
registrar_en_manifest() {
  local id="$1" boe_id="$2" tax_year="$3" ccaa="$4" title="$5"
  local legalize_path="$6" local_path="$7"
  python3 - "$MANIFEST" "$id" "$boe_id" "$tax_year" "$ccaa" "$title" \
    "$legalize_path" "$local_path" <<'PY'
import json
import sys

(
    manifest_path,
    entry_id,
    boe_id,
    tax_year,
    ccaa,
    title,
    legalize_path,
    local_path,
) = sys.argv[1:9]

with open(manifest_path, encoding="utf-8") as fh:
    datos = json.load(fh)

normas = datos.get("norms")
if not isinstance(normas, list):
    sys.exit("fetch_norm: sources/MANIFEST.json no tiene una lista 'norms'")

metadatos = [
    ("id", entry_id),
    ("boe_id", boe_id),
    ("ccaa", ccaa),
    ("title", title),
    ("tax_year", int(tax_year) if tax_year else None),
    ("legalize_path", legalize_path),
    ("local_path", local_path),
]

objetivo = None
for norma in normas:
    if norma.get("id") == entry_id or norma.get("local_path") == local_path:
        objetivo = norma
        break

alta = "reutilizada"
if objetivo is None:
    objetivo = {}
    normas.append(objetivo)
    alta = "alta"

for clave, valor in metadatos:
    if valor is None or valor == "":
        continue
    if objetivo.get(clave) in (None, ""):
        objetivo[clave] = valor
        continue
    if objetivo[clave] != valor:
        print(
            f"fetch_norm: aviso: la entrada {objetivo.get('id')} ya declaraba "
            f"{clave}={objetivo[clave]!r}; se conserva y se ignora {valor!r}",
            file=sys.stderr,
        )

nuevo = json.dumps(datos, indent=2, ensure_ascii=False) + "\n"
with open(manifest_path, encoding="utf-8") as fh:
    actual = fh.read()
if nuevo != actual:
    with open(manifest_path, "w", encoding="utf-8") as fh:
        fh.write(nuevo)
print(alta)
PY
}

# Indica si el destino es una instantánea histórica (campos 'snapshot_of' o 'historical_of'):
# 'si' o 'no'.
destino_es_instantanea() {
  python3 - "$MANIFEST" "$1" <<'PY'
import json
import sys

manifest_path, local_path = sys.argv[1], sys.argv[2]
with open(manifest_path, encoding="utf-8") as fh:
    datos = json.load(fh)
for norma in datos.get("norms", []):
    if norma.get("local_path") == local_path:
        print("si" if norma.get("snapshot_of") or norma.get("historical_of") else "no")
        break
else:
    print("no")
PY
}

modo_verify() {
  exigir_json_manifest
  python3 - "$MANIFEST" "$ROOT" <<'PY'
import hashlib
import json
import sys
from pathlib import Path

manifest_path, root = sys.argv[1], Path(sys.argv[2])
with open(manifest_path, encoding="utf-8") as fh:
    datos = json.load(fh)

fallos = []
vistos_local: dict[str, str] = {}
vistos_id: dict[str, str] = {}
for norma in datos.get("norms", []):
    etiqueta = norma.get("id") or norma.get("local_path") or "<sin id>"
    local = norma.get("local_path")
    esperado = norma.get("sha256")
    commit = norma.get("commit")
    # Un `local_path` o un `id` repetido deja dos entradas para el mismo fichero y hace que el
    # emparejamiento del MANIFEST sea ambiguo: es un fallo, no un aviso.
    if local and local in vistos_local:
        fallos.append(f"{etiqueta}: local_path duplicado con {vistos_local[local]} ({local})")
    if norma.get("id") and norma["id"] in vistos_id:
        fallos.append(f"{etiqueta}: id duplicado con {vistos_id[norma['id']]}")
    if local:
        vistos_local.setdefault(local, etiqueta)
    if norma.get("id"):
        vistos_id.setdefault(norma["id"], etiqueta)
    if not local:
        fallos.append(f"{etiqueta}: entrada sin local_path")
        continue
    if not esperado:
        fallos.append(f"{etiqueta}: entrada sin sha256 fijado")
        continue
    if norma.get("source_kind") == "foral_official_pdf":
        # ADR 008: PDF consolidado oficial de la Diputación Foral, sin commit de legalize-es. Se
        # comprueban el PDF y la fecha de la instantánea en lugar del commit.
        original = norma.get("original_path")
        if not original or not norma.get("original_sha256") or not norma.get("retrieved_at"):
            fallos.append(f"{etiqueta}: fuente foral sin original_path, original_sha256 o retrieved_at")
            continue
        ruta_pdf = root / original
        if not ruta_pdf.is_file():
            fallos.append(f"{etiqueta}: falta el PDF {original}")
            continue
        if hashlib.sha256(ruta_pdf.read_bytes()).hexdigest() != norma["original_sha256"]:
            fallos.append(f"{etiqueta}: SHA-256 del PDF no coincide en {original}")
            continue
        commit = f"pdf@{norma['retrieved_at']}".ljust(40)
    elif not commit or len(str(commit)) != 40:
        fallos.append(f"{etiqueta}: commit de origen inválido o ausente ({commit!r})")
        continue
    ruta = root / local
    if not ruta.is_file():
        fallos.append(f"{etiqueta}: falta el fichero {local}")
        continue
    real = hashlib.sha256(ruta.read_bytes()).hexdigest()
    if real != esperado:
        fallos.append(f"{etiqueta}: SHA-256 no coincide en {local}\n  esperado {esperado}\n  real     {real}")
        continue
    print(f"OK  {etiqueta}  {local}  sha256={real[:16]}…  commit={commit[:12]}")

if fallos:
    print("VERIFICACIÓN FALLIDA:", file=sys.stderr)
    for f in fallos:
        print(f"  - {f}", file=sys.stderr)
    sys.exit(1)
print(f"verify OK: {len(datos.get('norms', []))} normas con SHA-256 y commit (o PDF foral) fijados.")
PY
}

principal() {
  local alta="no" id="" boe_id="" tax_year="" ccaa="" title=""
  local -a posicionales=()
  while [ "$#" -gt 0 ]; do
    case "$1" in
      --verify) modo_verify; return 0 ;;
      -h|--help) uso; return 0 ;;
      --add) alta="si"; shift ;;
      --id|--boe-id|--tax-year|--ccaa|--title)
        [ "$#" -ge 2 ] || { uso >&2; exit 2; }
        case "$1" in
          --id) id="$2" ;;
          --boe-id) boe_id="$2" ;;
          --tax-year) tax_year="$2" ;;
          --ccaa) ccaa="$2" ;;
          --title) title="$2" ;;
        esac
        shift 2
        ;;
      -*) uso >&2; exit 2 ;;
      *) posicionales+=("$1"); shift ;;
    esac
  done

  if [ "${#posicionales[@]}" -lt 2 ] || [ "${#posicionales[@]}" -gt 3 ]; then
    uso >&2
    exit 2
  fi
  if [ "$alta" = "si" ] && [ -z "$id" ]; then
    fallo "--add necesita --id (identificador de la entrada en el MANIFEST)"
  fi
  if [ "$alta" = "no" ] && [ -n "$boe_id$tax_year$ccaa$title" ]; then
    fallo "--boe-id, --tax-year, --ccaa y --title solo valen junto a --add"
  fi

  local legalize_path="${posicionales[0]}" local_path="${posicionales[1]}"
  local commit="${posicionales[2]:-}"
  [ -n "$legalize_path" ] || fallo "legalize_path vacío"
  case "$local_path" in
    sources/*) ;;
    *) fallo "local_path debe empezar por sources/ (recibido: $local_path)" ;;
  esac
  case "$local_path" in
    *..*) fallo "local_path no puede contener '..'" ;;
  esac

  exigir_json_manifest
  command -v curl >/dev/null 2>&1 || fallo "necesito curl para descargar"

  if [ "$alta" = "si" ]; then
    printf 'Alta en el MANIFEST: %s (%s)\n' "$id" "$(registrar_en_manifest \
      "$id" "$boe_id" "$tax_year" "$ccaa" "$title" "$legalize_path" "$local_path")"
  fi

  if [ -z "$commit" ]; then
    if [ "$(destino_es_instantanea "$local_path")" = "si" ]; then
      fallo "$local_path es una instantánea histórica: indica el commit explícitamente"
    fi
    commit="$(resolver_commit "$legalize_path")"
    printf 'Commit resuelto: %s (último que tocó %s)\n' "$commit" "$legalize_path"
  fi
  [[ "$commit" =~ ^[0-9a-f]{40}$ ]] || fallo "commit inválido: '$commit' (se espera SHA completo de 40 hex, no una rama)"

  local destino="$ROOT/$local_path"
  mkdir -p "$(dirname "$destino")"
  # Se descarga a un temporal en el mismo directorio: si la descarga falla, el destino no queda
  # a medias, y el mv final es atómico.
  local tmp
  tmp="$(mktemp "$destino.XXXXXX")"
  # shellcheck disable=SC2064
  trap "rm -f '$tmp'" EXIT

  local url="https://raw.githubusercontent.com/$LEGALIZE_REPO/$commit/$legalize_path"
  curl -sfL --retry 3 --retry-delay 2 "$url" -o "$tmp" \
    || fallo "no pude descargar $url"
  [ -s "$tmp" ] || fallo "la descarga de $url llegó vacía"
  # mktemp crea con 600; el fichero entra en el repo con los permisos habituales.
  chmod 0644 "$tmp"

  local sha bytes
  sha="$(sha256_de "$tmp")"
  bytes="$(wc -c < "$tmp" | tr -d ' ')"

  if [ -f "$destino" ] && [ "$(sha256_de "$destino")" = "$sha" ]; then
    rm -f "$tmp"; trap - EXIT
    chmod 0644 "$destino"
    printf 'Sin cambios: %s ya está fijado (%s bytes, sha256 %s).\n' "$local_path" "$bytes" "$sha"
  else
    mv "$tmp" "$destino"; trap - EXIT
    printf 'Descargado %s -> %s (%s bytes, sha256 %s).\n' "$legalize_path" "$local_path" "$bytes" "$sha"
  fi

  anotar_en_manifest "$legalize_path" "$local_path" "$commit" "$sha" "$bytes" "$destino"
  printf 'MANIFEST actualizado: %s @ %s\n' "$local_path" "$commit"
}

principal "$@"
