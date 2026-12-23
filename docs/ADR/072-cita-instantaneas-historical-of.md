# ADR 072 — Cita de instantáneas `historical_of` en módulos de otro ejercicio

## Contexto

La ley autonómica aragonesa (arts. 110-7.2 y 110-10.2) y la andaluza remiten al art. 68.1 de la
LIRPF «en la redacción vigente a 31 de diciembre de 2012». Esa redacción está fijada en
`sources/aux/2012/BOE-A-2006-20764.pre2013-898f5be7b355.md` con la entrada
`LIRPF_35_2006_PRE2013` del `MANIFEST`, que la declara `historical_of: LIRPF_35_2006` y
`use_for: LIRPF art. 68.1 (redacción vigente a 31-12-2012)`.

`scripts/check_legal_text.py` rechazaba cualquier cita a una fuente con `tax_year` distinto al del
módulo (`W2-AN-03`, `W2-AR-06`, `W2-MU-*`), aunque la instantánea sea precisamente histórica y su
MANIFEST declare su finalidad. Los módulos citaban la fuente fijada y el texto literal era correcto.

## Decisión

`_year_mismatch_errors` excluye las normas que el `MANIFEST` declara `historical_of`, porque son
redacciones de otro ejercicio fijadas deliberadamente para las remisiones legales. La exclusión
no afecta a las instantáneas `snapshot_of` (pre2027) ni a las normas anuales: citar en un módulo de
2026 la fuente de 2025 sigue siendo error, y hay tests para ambos casos.

## Consecuencias

- `W2-AN-03`, `W2-AR-06`, `W2-MU-03` y los demás módulos con remisión histórica pasan
  `check_legal_text.py` sin debilitar la puerta: el texto legal sigue comparándose byte a byte
  contra las fuentes fijadas.
- La puerta distingue la cita histórica del cruce accidental de ejercicios anuales.
