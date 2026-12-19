# Reproducción de los escalados QNEXT19 (`patches/qnext19-tests/`)

Los nueve `oracle`/`fix` y los seis `fuzz` que la cola escaló el 18 y el 19 de diciembre se
reproducen desde esta carpeta sobre una copia aislada de `auto/staging`
(`a696b15585cff7be2bad0545780f8ec2af1a7b83`, 2026-12-19 22:22 +0100).

- `W2-BI-08/10/13` y `W5-IP-04/08`: sus módulos no están en `main`, así que cada ticket trae un
  `.patch` con el módulo del Coder, su test de frontera y el fichero del Oracle.
- `W4-SS-03`, `W4-SS-04` y `W2-LR-11`: se arman con las ramas del Coder del repositorio de
  staging (`wave-2c/<ticket>/{coder,oracle}`), porque su módulo ya está en la copia.
- `W4-SS-07`: **no reproducible**. La rama del Coder y la del Oracle chocan con la copia en el
  módulo y en su test, y las tres congelaciones que hay en juego no son la misma. Queda
  documentado como bloqueo del Planner, no como un recuento de casos.

`reproduce.json` es el manifiesto de la tanda: cómo se arma cada ticket y qué cifras tiene que
dar. `scripts/reproduce_escalations.py` lo ejecuta y devuelve 1 si alguna medida no cuadra.

## Cómo se reproduce (una orden)

```sh
git fetch ssh://dev-machine/home/pablo/actualizar-ramas/quod \
  'refs/heads/wave-2c/*:refs/remotes/dev/wave-2c/*'      # ramas del Coder y del Oracle
nix develop --command python3 scripts/reproduce_escalations.py \
  --manifest patches/qnext19-tests/reproduce.json --all
```

El script crea un `git worktree` temporal por ticket sobre la base del manifiesto, aplica el
parche o fusiona la rama del Coder, ejecuta la puerta de la cola (`--backend python`) y el
intérprete (`--backend interpret`), imprime una fila por ticket y borra el worktree. Con
`--ticket W5-IP-04` hace uno solo, con `--json` da la salida para consumir y con `--keep` deja
los worktrees en `/tmp/quod-reproduce-escalations` para mirarlos.

`nix develop` **no es opcional**: `clerk` solo existe dentro del devShell. Y `clerk build` hace
falta con el target del ticket —`clerk build ccaa_2026` o `clerk build ip_2026`— antes de correr
el fuzz; el `fuzz` de un fichero generado se niega a ejecutarse (falla en la recogida) si falta
el paquete del que importa sus módulos.

## Las dos cifras de cada ticket

El artefacto de Python ejecuta todos los tests de un fichero en un módulo y **el primer `assert`
que falla aborta el resto**: `clerk` cuenta como fallidos los casos que ni siquiera se han
ejecutado. Por eso la cola decía «31 fallidos de 34» donde el número de casos divergentes es 4.
El intérprete de Catala evalúa cada *scope* de test por separado, así que sus fallidos sí son
casos, con nombre y con la línea de la aserción. Las dos cifras se guardan en el manifiesto:

| Ticket | Puerta `python` (lo que vio la cola) | Casos divergentes (`interpret`) |
| :--- | ---: | ---: |
| `W2-BI-08` | 31 fallidos de 34 | 4 |
| `W2-BI-10` | 13 de 32 | 1 |
| `W2-BI-13` | 5 de 53 | 4 |
| `W5-IP-04` | 2 de 36 | 2 |
| `W5-IP-08` | 10 de 30 | 3 |
| `W4-SS-04` | 7 de 51 | 5 |
| `W4-SS-03` | 16 de 50 | 2 |
| `W2-LR-11` | 5 de 54 | 1 |
| `W4-SS-07` | — (no fusiona) | — |

Que la cifra de la puerta cuadre con la de la cola es lo que acredita que el escalado se ha
reproducido; que la del intérprete sea menor es lo que dice cuántos casos hay que decidir.

## Receta manual (si no se quiere el script)

```sh
git switch --detach a696b155                              # copia aislada, nunca `main`
git apply --check patches/qnext19-tests/W5-IP-04.patch
git apply         patches/qnext19-tests/W5-IP-04.patch
nix develop --command bash -c 'LD_LIBRARY_PATH= scripts/clerk_slot.sh clerk test \
  src/ip/tests/test_ip_business_and_shareholding_exemption_oracle.catala_en.md --backend python'
nix develop --command bash -c 'LD_LIBRARY_PATH= scripts/clerk_slot.sh clerk test \
  src/ip/tests/test_ip_business_and_shareholding_exemption_oracle.catala_en.md --backend interpret'
```

Una invocación por backend: `clerk test` no acumula `--backend`, y el intérprete es el que da
los casos con nombre. `-n auto` es del `pytest` del `fuzz`, no de `clerk test`. El script usa una
plaza de `scripts/clerk_slot.sh` por defecto, porque dos compilaciones a la vez por máquina van
sobradas.

## Fuzz de la tanda

Los seis `fuzz` se reproducen con el arnés de `fix/qfix19-fiscal` (`ed32cc7a`, que está en esta
rama y todavía **no** en `main` ni en `auto/staging`):

```sh
cp scripts/generate_ccaa_fuzzing.py <copia>/scripts/       # arnés corregido
cd <copia> && nix develop --command bash -c '
  for pair in illes_balears:BalearicIslands_scale illes_balears:BalearicIslands_minimum \
              la_rioja:LaRioja_scale la_rioja:LaRioja_minimum \
              ip_itsgf:Ip_rights_and_options ip_itsgf:Ip_assessment_regime; do
    python3 scripts/generate_ccaa_fuzzing.py --ccaa "${pair%%:*}" \
      --module "${pair##*:}" --out "/tmp/fuzz_${pair##*:}.py"
  done
  LD_LIBRARY_PATH= scripts/clerk_slot.sh clerk build ccaa_2026 ip_2026
  QUOD_FUZZ_PROFILE=fast PYTHONPATH=tests/fuzzing python3 -m pytest /tmp/fuzz_*.py -q -n 4'
```

Da 4, 5, 4, 2, 1 y 1 tests en verde (`-n 4` en vez de `-n auto` por presión de memoria; el
número de ejemplos no cambia con el paralelismo).

## Lo que estos parches no hacen

- No resuelven el desacuerdo de cálculo: fijan la entrada para poder medirlo. La decisión de
  cada caso es del Planner o de un ADR y está inventariada en
  `docs/reports/qfast19_reintento_20261219.md`.
- No tocan `docs/WAVE2_BACKLOG.json`, `clerk.toml`, la cola ni el cierre JSON de ningún rol.
- No son un ADR ni validan ningún ticket: reproducen un escalado, no lo cierran.
