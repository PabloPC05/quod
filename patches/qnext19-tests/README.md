# Parches de reproducción QNEXT19 (`patches/qnext19-tests/`)

Los cinco tickets de la tanda QNEXT19 cuyo módulo **no está en `main`** se reproducen con estos
parches, que son el diff de las ramas `wave-2c/<ticket>/{coder,oracle}` sobre la base `auto/staging`
(`a696b15585`, 2026-12-19 22:22 +0100). Se aplican sobre `auto/staging`, nunca sobre `main`: allí el
módulo no existe y el `> Using` del Oracle no resuelve.

Cada parche trae tres ficheros —el módulo del Coder, su test de frontera y el fichero del Oracle—
porque el cruce de `scripts/cross_check_wave2.py` necesita los dos roles juntos; el Coder solo no
basta para medir el desacuerdo.

| Parche | Módulo | Ficheros |
| :--- | :--- | :--- |
| `W2-BI-08.patch` | `Bizkaia_savings_capital_income` | módulo + test del Coder + test del Oracle |
| `W2-BI-10.patch` | `Bizkaia_capital_gains_exemptions` | módulo + test del Coder + test del Oracle |
| `W2-BI-13.patch` | `Bizkaia_social_security_reductions` | módulo + test del Coder + test del Oracle |
| `W5-IP-04.patch` | `Ip_business_and_shareholding_exemption` | módulo + test del Coder + test del Oracle |
| `W5-IP-08.patch` | `Ip_real_estate_and_business_valuation` | módulo + test del Coder + test del Oracle |

## Cómo se reproduce

```sh
git switch --detach auto/staging                     # a696b15585 o posterior
git apply --check patches/qnext19-tests/W5-IP-04.patch
git apply         patches/qnext19-tests/W5-IP-04.patch
LD_LIBRARY_PATH= nix develop --command \
  scripts/clerk_slot.sh clerk test \
  src/ip/tests/test_ip_business_and_shareholding_exemption_oracle.catala_en.md --backend python
```

## Recuentos observados (2026-12-19, `clerk` 1.3.2, `--backend python`)

| Ticket | Fallidos | Pasados | Total | Coincide con la cola |
| :--- | ---: | ---: | ---: | :--- |
| `W2-BI-08` | 31 | 3 | 34 | sí (`31 fallidos de 34`) |
| `W2-BI-10` | 13 | 19 | 32 | sí (`13 fallidos de 32`) |
| `W2-BI-13` | 5 | 48 | 53 | sí (`5 fallidos de 53`) |
| `W5-IP-04` | 2 | 34 | 36 | sí (`2 fallidos de 36`) |
| `W5-IP-08` | 10 | 20 | 30 | sí (`10 fallidos de 30`) |

Los cinco parches se han aplicado con `git apply --check` sobre un checkout limpio de
`auto/staging` y se ha ejecutado el fichero del Oracle sobre el resultado: los recuentos de la
tabla son los de esa ejecución, no los del estado de la cola.

## Fuzz de la tanda

El fuzz de los seis escalados se reproduce con el arnés de `fix/qfix19-fiscal` (no está en `main`
ni en `auto/staging`: hay que aplicarlo antes). Comandos y resultado en
`docs/reports/qnext19_escalations_20261219.md` §3.

## Lo que estos parches no hacen

- No resuelven el desacuerdo: fijan la entrada para que el cruce se pueda medir. La decisión sobre
  cada caso es del Planner o de un ADR, y está inventariada en el informe.
- No tocan `docs/WAVE2_BACKLOG.json`, `clerk.toml`, la cola ni el cierre JSON de ningún rol.
