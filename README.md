# Quod

Quod combina un motor fiscal determinista para la legislación española, escrito en **Catala 1.3.2**, con un optimizador de la carga total en [`engine/`](engine/). El objetivo es revisar y optimizar tributaciones de ejercicios no prescritos y planificar las de ejercicios futuros. Catala calcula con trazabilidad al texto fijado en [`sources/`](sources/). El optimizador usa esos resultados para evaluar opciones y su coste de caja.

## Estado a 2026-12-23

| Área | Estado |
| :--- | :--- |
| IRPF estatal | 21/21 módulos planificados del núcleo estatal (LIRPF, RIRPF y Modelo 100) en `auditado`. |
| IRPF autonómico de régimen común | 10/15 CCAA tienen el 100 % de sus módulos IRPF planificados auditados. Con la Comunitat Valenciana, Galicia y Madrid, 13/15 tienen el IRPF completo o casi completo. |
| Cobertura global | 281/455 módulos planificados en `auditado` y 362/455 presentes en `src/`, incluidos los esqueletos que distingue la matriz. [Cobertura normativa](docs/COVERAGE.md). |
| Barrido simbólico | 798/798 *scopes* analizados sobre `6d00fddd`, con 0 conflictos reproducidos. Hubo 106 *scopes* con diagnósticos, condiciones fuera del fragmento decidible o una hipótesis de conflicto. [Resultados del barrido](https://github.com/PabloPC05/quod/blob/f2824b7e/paper/artifact/public_bundle/results/symbolic_scan_unified.json). |
| Optimización | Puente a Catala compilado en C, solver de niveles 1 y 2 y catálogo de ocho palancas para particulares. El cableado integral de las palancas queda en la [hoja de ruta](docs/PLAN.md). |

**`validado_aeat = 0`**. La auditoría y el barrido simbólico acreditan comprobaciones distintas del contraste oficial al céntimo. `solve_in_production` exige módulos aplicables en `validado_aeat` y evidencia oficial. El IRPF 2026 espera Renta WEB Open 2026. Las prioridades inmediatas son contrastar el IRPF 2025 contra Renta WEB Open 2025 con `quod-bench` y cablear el Modelo 303 de IVA 2026.

## Repositorios y ramas

- **Activos.** [`PabloPC05/quod`](https://github.com/PabloPC05/quod) (`main`) contiene el motor y el optimizador. [`PabloPC05/quod-bench`](https://github.com/PabloPC05/quod-bench/tree/f36666db) (`f36666db`) contiene la validación reproducible contra Renta WEB Open 2025 y EUROMOD.
- **Ramas de referencia.** [`informes/formalizacion-2026`](https://github.com/PabloPC05/quod/blob/4d0af9e0/docs/ensayos-2026/README.md) (`4d0af9e0`) indexa los ensayos de diciembre. [`paper/quod-2026-artifact`](https://github.com/PabloPC05/quod/pull/122) contiene el preprint reproducible y el protocolo `P40` en la PR #122, abierta.
- **Archivo de solo lectura y respaldo.** [`boe-dsl`](https://github.com/PabloPC05/boe-dsl) y [`quod-loop`](https://github.com/PabloPC05/quod-loop) están archivados en GitHub. `quod-pipeline` se archivó localmente tras detener el servicio. Los 47 tags [`archive/2026-12/*`](https://github.com/PabloPC05/quod/tags) preservan ramas retiradas, entre ellas `lab*/*`, `pilot/*`, `prototype/luna-d20` y `wave-2c/*`. [Índice del archivo local](docs/archive/README.md).

## Uso y verificación

Desde la raíz, el entorno de Nix fija Catala, Clerk y las dependencias de los backends OCaml, Python y C.

```bash
nix develop
python3 scripts/check_repo.py
python3 scripts/check_contracts.py
python3 scripts/check_boundaries.py
python3 scripts/build_coverage.py --check
python3 -m unittest discover -s scripts/tests
scripts/clerk_slot.sh clerk typecheck
scripts/clerk_slot.sh clerk test --backend ocaml
scripts/clerk_slot.sh clerk test --backend python
scripts/clerk_slot.sh clerk test --backend c
scripts/clerk_slot.sh clerk build
python3 -m pytest tests/engine -q
python3 engine/vertical_cli.py summary
python3 engine/vertical_cli.py gate
```

La CLI ejecuta la [ruta vertical de prueba](docs/vertical/README.md), con un caso sintético y un informe de cálculo y evidencia. El flujo de trabajo está en [`AGENTS.md`](AGENTS.md). La reproducción de las puertas de CI y los límites de los pilotos están en la [guía de integridad](docs/CI_REPO_INTEGRITY.md) y el [registro de auditoría](docs/AUDIT_2026-12-14.md).
