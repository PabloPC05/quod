# Quod

Motor fiscal determinista para la legislación española escrito en **Catala 1.x** (programación literaria + *prioritized default logic*), diseñado para trazabilidad artículo por artículo contra el BOE, validación al céntimo frente a la AEAT y optimización fiscal sobre código compilado (Python/C).

## Principios de arquitectura

1. **El BOE es la única fuente de verdad:** los textos legales en `sources/` se fijan a un commit concreto de [`legalize-es`](https://github.com/legalize-dev/legalize-es) con manifiesto de huellas SHA-256 (`sources/MANIFEST.json`).
2. **Cero duplicación de tipos:** los tipos compartidos viven exclusivamente en `src/core/fiscal_types.catala_en.md` y el vocabulario canónico en `docs/GLOSSARY.md`.
3. **Cero módulos huérfanos:** todo archivo `.catala_en.md` en `src/` debe estar registrado en `clerk.toml` y cubierto en `docs/COVERAGE.md`.
4. **Verificación en 4 capas:** tests unitarios de frontera en Catala (`clerk test`), *golden tests* con casillas intermedias de la AEAT (`tests/golden_aeat/`), *fuzzing* de conflictos e invariantes (`tests/fuzzing/`) y auditoría ciega independiente.

## Refuerzo de verificación (14-12-2026)

Catala es la única formalización ejecutable del proyecto. No se requiere Lean. La ampliación de verificación (QuodBench, mutaciones, verificación simbólica, contratos, impacto normativo y trazabilidad) está **en desarrollo**, no validada todavía. Véase [estado y criterios de aceptación](docs/AUDIT_2026-12-14.md). El bloqueo de facturación de GitHub Actions no constituye un fallo de las pruebas; ejecutar las puertas localmente con Nix mientras se resuelve.

## Comandos rápidos

```bash
python3 scripts/check_repo.py   # Comprobaciones estructurales (sin Catala)
clerk typecheck && clerk test && clerk build
pytest tests/
```

## Entorno de desarrollo reproducible (Catala 1.3.2)

El *toolchain* se instala con Nix; no requiere `opam` ni paquetes del sistema:

```bash
nix develop                        # devShell con clerk, catala, ocaml, python3, gcc y gmp
clerk typecheck && clerk test --backend ocaml
clerk test --backend python
clerk test --backend c
clerk build
```

- `flake.nix` + `flake.lock` fijan `nixpkgs`. nixpkgs no empaqueta Catala, así que
  `nix/catala.nix` lo compila desde el tag oficial con versión y hash verificados.
- `nix/ocaml-libdir.nix` compone el directorio de librerías OCaml que `clerk`
  espera (`$(ocamlc -where)`, con `zarith`) para poder compilar los tests del
  backend OCaml.
- Backends cubiertos: `ocaml`, `python` y `c` (los declarados en `clerk.toml`).
  El backend `java` no está incluido en el devShell.
- CI usa exactamente el mismo entorno (`nix develop`), sin pasos de instalación
  propios.

