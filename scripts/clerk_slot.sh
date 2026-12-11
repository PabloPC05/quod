#!/bin/sh
# Ejecuta un comando (normalmente `clerk …` o una sesión `bash -c '… clerk …'`) ocupando una de las
# QUOD_CLERK_SLOTS plazas (2 por defecto) de compilación de la máquina.
#
# Motivo: en `dev-machine` (6 vCPU) 15 worktrees corriendo `clerk typecheck` a la vez dieron load 20,7
# y PSI de CPU del 89,6 %. Los agentes DeepSeek pueden pensar en paralelo, pero nunca deben compilar
# más de dos a la vez. Las plazas son ficheros de bloqueo compartidos por todos los worktrees
# (`flock`), así que el límite vale para la máquina entera, no para un repositorio.
#
# Uso:  scripts/clerk_slot.sh clerk typecheck
#       LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk typecheck && …'
set -u
if [ $# -eq 0 ]; then
  echo "clerk_slot.sh: falta el comando que ejecutar" >&2
  exit 2
fi
if ! command -v flock >/dev/null 2>&1; then
  for candidate in /run/current-system/sw/bin /usr/bin /bin; do
    if [ -x "$candidate/flock" ]; then PATH="$PATH:$candidate"; export PATH; break; fi
  done
fi
if ! command -v flock >/dev/null 2>&1; then
  # Sin `flock` el bucle de abajo esperaría para siempre: se falla en el acto.
  echo "clerk_slot.sh: no hay \`flock\` en PATH (util-linux)" >&2
  exit 127
fi
slots=${QUOD_CLERK_SLOTS:-2}
dir=${QUOD_CLERK_LOCK_DIR:-${XDG_RUNTIME_DIR:-/tmp}/quod-clerk-slots}
mkdir -p "$dir"
waited=0
while :; do
  i=1
  while [ "$i" -le "$slots" ]; do
    exec 9>>"$dir/slot.$i"
    if flock -n 9; then
      [ "$waited" -gt 0 ] && echo "clerk_slot.sh: plaza $i libre tras ${waited} s de espera" >&2
      "$@"
      exit $?
    fi
    exec 9>&-
    i=$((i + 1))
  done
  sleep 2
  waited=$((waited + 2))
done
