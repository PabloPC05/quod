# Quod

Motor fiscal determinista para la legislación española escrito en **Catala 1.x** (programación literaria + *prioritized default logic*), diseñado para trazabilidad artículo por artículo contra el BOE, validación al céntimo frente a la AEAT y optimización fiscal sobre código compilado (Python/C).

## Principios de arquitectura

1. **El BOE es la única fuente de verdad:** los textos legales en `sources/` se fijan a un commit concreto de [`legalize-es`](https://github.com/legalize-dev/legalize-es) con manifiesto de huellas SHA-256 (`sources/MANIFEST.json`).
2. **Cero duplicación de tipos:** los tipos compartidos viven exclusivamente en `src/core/fiscal_types.catala_en.md` y el vocabulario canónico en `docs/GLOSSARY.md`.
3. **Cero módulos huérfanos:** todo archivo `.catala_en.md` en `src/` debe estar registrado en `clerk.toml` y cubierto en `docs/COVERAGE.md`.
4. **Verificación en 4 capas:** tests unitarios de frontera en Catala (`clerk test`), *golden tests* con casillas intermedias de la AEAT (`tests/golden_aeat/`), *fuzzing* de conflictos e invariantes (`tests/fuzzing/`) y auditoría ciega independiente.

## Comandos rápidos

```bash
python3 scripts/check_repo.py   # Comprobaciones estructurales (sin Catala)
clerk typecheck && clerk test && clerk build
pytest tests/
```
