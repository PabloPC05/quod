# Quod

Quod combina un motor fiscal determinista para la legislación española, escrito en **Catala 1.3.2**, con un optimizador de la carga total en [`engine/`](engine/). El objetivo es revisar y optimizar tributaciones de ejercicios no prescritos y planificar las de ejercicios futuros. Catala calcula con trazabilidad al texto fijado en [`sources/`](sources/). El optimizador usa esos resultados para evaluar opciones y su coste de caja.

## Estado a 2026-12-29

| Área | Estado |
| :--- | :--- |
| IRPF estatal (oleada 1) | 47/47 módulos verificados, 16 en `validado_aeat` y 31 en `auditado`. |
| Capa autonómica y foral (oleada 2) | 366/366 módulos verificados, 20 en `validado_aeat` y 346 en `auditado`. |
| Cobertura global | [La matriz de cobertura](docs/COVERAGE.md) registra 725/725 módulos planificados con implementación en `src/`. Hay 55 en `validado_aeat`, 670 en `auditado` y 0 en `pendiente`. |
| Barrido simbólico | 798/798 *scopes* analizados sobre `6d00fddd`, con 0 conflictos reproducidos. Hubo 106 *scopes* con diagnósticos, condiciones fuera del fragmento decidible o una hipótesis de conflicto. [Resultados del barrido](https://github.com/PabloPC05/quod/blob/f2824b7e/paper/artifact/public_bundle/results/symbolic_scan_unified.json). |
| Optimización | Puente a Catala compilado en C, solver de niveles 1 y 2 y catálogo de ocho palancas para particulares. El cableado integral de las palancas queda en la [hoja de ruta](docs/PLAN.md). |

De los **55 módulos validados al céntimo**, 36 corresponden al IRPF de 2022 a 2025, [13 al IVA de 2026](docs/COVERAGE.md#contraste-adicional-del-modelo-303-de-2026) y 6 al Impuesto sobre Sociedades de 2026. El IRPF 2026 sigue pendiente de contraste oficial. `solve_in_production` exige módulos aplicables en `validado_aeat` y evidencia oficial. El [resumen de cobertura](docs/COVERAGE.md#resumen-global) distingue la cobertura del plan de la cobertura normativa global, que alcanza 1.006 de los 7.259 preceptos computacionales de las 43 normas indexadas (13,9 %).

## Repositorios y ramas

- **Activos.** [`PabloPC05/quod`](https://github.com/PabloPC05/quod) (`main`) contiene el motor y el optimizador. [`PabloPC05/quod-bench`](https://github.com/PabloPC05/quod-bench/tree/f9c7631) (`f9c7631`) contiene la validación reproducible contra Renta WEB Open 2025 y EUROMOD.
- **Ramas de referencia.** [`informes/formalizacion-2026`](https://github.com/PabloPC05/quod/blob/4d0af9e0/docs/ensayos-2026/README.md) (`4d0af9e0`) indexa los ensayos de diciembre. [`paper/quod-2026-artifact`](https://github.com/PabloPC05/quod/pull/122) contiene el preprint reproducible y el protocolo `P40` en la PR #122, abierta.
- **Archivo de solo lectura y respaldo.** [`boe-dsl`](https://github.com/PabloPC05/boe-dsl) y [`quod-loop`](https://github.com/PabloPC05/quod-loop) están archivados en GitHub. `quod-pipeline` se archivó localmente tras detener el servicio. Los 48 tags [`archive/2026-12/*`](https://github.com/PabloPC05/quod/tags) preservan ramas retiradas, entre ellas `lab*/*`, `pilot/*`, `prototype/luna-d20` y `wave-2c/*`. El tag [`pre-limpieza-motor`](https://github.com/PabloPC05/quod/tree/archive/2026-12/pre-limpieza-motor) conserva los backlogs, los cierres íntegros, los informes, la web y los orquestadores retirados el 2026-12-31.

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
pytest tests/golden_aeat/test_quod_bench_official_promotion.py -q
python3 engine/vertical_cli.py summary
python3 engine/vertical_cli.py gate
```

La CLI ejecuta la [ruta vertical de prueba](docs/vertical/README.md), con un caso sintético y un informe de cálculo y evidencia. El flujo de trabajo está en [`AGENTS.md`](AGENTS.md). La reproducción de las puertas de CI y los límites de los pilotos están en la [guía de integridad](docs/CI_REPO_INTEGRITY.md) y el [registro de auditoría](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/AUDIT_2026-12-14.md).
