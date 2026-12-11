# `tests/differential/` — diferencial Lean × Quod

Cruza lo que afirma `PabloPC05/lean-ley-espanola` con lo que calcula el motor de Quod, y separa
las diferencias de **redondeo** de las **discrepancias jurídicas**.

| Fichero | Qué es |
| :--- | :--- |
| `test_lean_differential.py` | Suite pytest del cruce. Clasifica cada comparación en `EXACT_MATCH`, `ROUNDING_DIFF` (≤ 2 céntimos) o `LEGAL_DISCREPANCY` (> 2 céntimos). |
| `../scripts/extract_lean_ir.py` | La herramienta que lee el repositorio Lean y emite la IR y los avisos del Planner. |
| `../../docs/reports/pipe_lean_differential.md` | Métricas reales del cruce y veredicto. |

## Clasificación

| Clase | Criterio | Lectura |
| :--- | :--- | :--- |
| `EXACT_MATCH` | Δ = 0 céntimos | coincidencia al céntimo |
| `ROUNDING_DIFF` | \|Δ\| ≤ 2 céntimos | truncamiento del repositorio frente al redondeo de Quod, o al revés: no es una divergencia jurídica |
| `LEGAL_DISCREPANCY` | \|Δ\| > 2 céntimos | las dos lecturas del precepto no son la misma: se resuelve en un `docs/ADR/` |

El umbral de 2 céntimos es la desviación máxima que la IR mide entre la cuota que publica cada
tabla del repositorio y la que resulta de su propia aritmética
(`desviacion_maxima_centimos`): lo que cuesta arrastrar el truncamiento tramo a tramo.

## Cómo se ejecuta

La suite **se salta entera** (`pytest.skip`) sin clon de Lean o sin `_target/python`, así que el
CI no necesita ninguna de las dos cosas.

```bash
# 1. el clon del repositorio Lean, siempre fuera del árbol de trabajo
LEAN=$(mktemp -d)
git clone --depth 1 https://github.com/PabloPC05/lean-ley-espanola.git "$LEAN/lean-ley-espanola"

# 2. el backend Python de Quod
LD_LIBRARY_PATH= nix develop --command clerk build

# 3. el cruce
QUOD_LEAN_REPO="$LEAN/lean-ley-espanola" python3 -m pytest tests/differential -v
```

`QUOD_LEAN_REPO` tiene que apuntar a la raíz del clon: la suite comprueba que exista
`LeyEspanola/Territorial/` y, si no, se salta con el mensaje correspondiente.

Los *scope* del backend Python se cargan con `tests/fuzzing/_bridge.py`, el mismo puente que usa
el fuzzing: registra los módulos del runtime de Catala dentro de `ccaa_2026` y deja `lirpf_2026`
importables sin duplicar la lógica de carga.

## Qué cubre

1. **Tablas**: la escala autonómica de Galicia y la de Madrid, tramo a tramo (base, anchura y
   tipo), contra el `ProgressiveScale` de Quod.
2. **Cuotas**: la cuota íntegra de las dos escalas en nueve bases que ejercitan todos sus tramos,
   contra la cuota que publica la tabla del repositorio.
3. **Mínimos**: el mínimo del contribuyente por edad (30, 66 y 76 años) y el mínimo por
   descendientes por orden (1 a 4), más el aumento por menor de tres años, en las dos comunidades.
4. **Las dos discrepancias jurídicas conocidas de Galicia**, con sus cifras exactas:
   - `W2-GA-03` · art. 5.Dos: el incremento del 20 % por municipio pequeño en los períodos 1 y 2
     — **360 € en el repositorio frente a 432 € en Quod** (base de 20.000 €, primer hijo,
     municipio de 4.000 habitantes). En el tramo superior la misma divergencia son 300 € frente a
     360 €, y en el período del nacimiento las dos lecturas coinciden.
   - `W2-GA-04` · art. 5.Tres.2.b): familia numerosa de tres hijos — **1.000 € en el repositorio
     frente a 500 € en Quod**, que aplica `docs/ADR/004` §1.
5. **Ninguna otra**: la última prueba recorre las 34 comparaciones y exige que el conjunto de
   `LEGAL_DISCREPANCY` sea exactamente el de las dos conocidas.

## Añadir un caso

Un caso nuevo es una función `quod_*` que llame al *scope* correspondiente de `_bridge` y una
comparación con `Resultado(caso, lean_centimos, quod_centimos)`. Los valores de la parte Lean se
leen de la IR (`escala(...)`, `parametros(...)`), nunca se copian a mano: si el repositorio cambia
una cifra, el cruce lo detecta en la siguiente ejecución.
