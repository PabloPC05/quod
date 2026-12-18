# Quod

Motor fiscal determinista para la legislación española escrito en **Catala 1.x** (programación literaria + *prioritized default logic*), diseñado para trazabilidad artículo por artículo contra el BOE, validación al céntimo frente a la AEAT y optimización fiscal sobre código compilado (Python/C).

## Principios de arquitectura

1. **El BOE es la única fuente de verdad:** los textos legales en `sources/` se fijan a un commit concreto de [`legalize-es`](https://github.com/legalize-dev/legalize-es) con manifiesto de huellas SHA-256 (`sources/MANIFEST.json`).
2. **Cero duplicación de tipos:** los tipos compartidos viven exclusivamente en `src/core/fiscal_types.catala_en.md` y el vocabulario canónico en `docs/GLOSSARY.md`.
3. **Cero módulos huérfanos:** todo archivo `.catala_en.md` en `src/` debe estar registrado en `clerk.toml` y cubierto en `docs/COVERAGE.md`.
4. **Verificación en 4 capas:** tests unitarios de frontera en Catala (`clerk test`), *golden tests* con casillas intermedias de la AEAT (`tests/golden_aeat/`), *fuzzing* de conflictos e invariantes (`tests/fuzzing/`) y auditoría ciega independiente.

## Refuerzo de verificación (14-12-2026)

Catala es la única formalización ejecutable del proyecto. No se requiere Lean. Los seis pilotos de la
tanda de auditoría (contratos ejecutables, trazabilidad, mutaciones, registro normativo, golden
ejecutables y verificación simbólica) están **revisados e integrados, y ninguno validado**: la Wave
Gate 3 sigue pendiente y sus cifras (76 aserciones ejecutadas de 16 casos, 44 casillas sin ejecutar)
no acreditan exactitud fiscal. Estado, límites, comandos reproducibles y defectos abiertos en
[`docs/AUDIT_2026-12-14.md`](docs/AUDIT_2026-12-14.md). El bloqueo de facturación de GitHub Actions
no constituye un fallo de las pruebas: las puertas se ejecutan localmente con Nix, sin desactivar
ningún check obligatorio, mientras siga así.

La segunda pasada de la misma fecha revisó y corrigió las cuatro entregas de seguimiento (código y
Oracle de `W1-07`, barrido reanudable y orden parcial del verificador simbólico). El resultado que
conviene retener: el defecto de `W1-07` que abortaba la estimación objetiva con dos motivos de
exclusión está corregido, sus límites son los transitorios de 2026 (250.000, 125.000 y 250.000
euros) y el barrido completo del motor —776 `scope`, árbol limpio, `main` `969dcfdb`— no publica
**ningún** conflicto reproducido; lo que queda son diagnósticos del compilador, condiciones fuera del
fragmento decidible y un solape de variables internas. Nada de eso es una validación AEAT: la Wave
Gate 3 sigue pendiente. Detalle en [`docs/AUDIT_2026-12-14.md`](docs/AUDIT_2026-12-14.md) §7.

## Comandos rápidos

```bash
python3 scripts/check_legal_text.py   # texto literal del BOE, sin redacción con efectos 2027
python3 scripts/check_boundaries.py   # fronteras de los umbrales del backlog
python3 scripts/check_contracts.py    # produces/consumes entre tickets
python3 scripts/check_repo.py         # Comprobaciones estructurales (sin Catala)
python3 -m unittest discover -s scripts/tests -v
scripts/clerk_slot.sh clerk typecheck && scripts/clerk_slot.sh clerk test --backend ocaml
pytest tests/                    # incluye los pilotos; los que necesitan Catala se saltan sin devShell
```

Los cinco primeros son, en ese orden, el job `repo-integrity` de la CI: la puerta de la que cuelgan
`catala-verify` y `fuzzing`. Su reproducción exacta —Python 3.12 y clon `--depth 1`— y el diagnóstico
de un run que no llega a arrancar están en [`docs/CI_REPO_INTEGRITY.md`](docs/CI_REPO_INTEGRITY.md).

Los pilotos de la tanda de auditoría tienen además sus propios comandos, con el estado esperado de
cada uno, en [`docs/AUDIT_2026-12-14.md`](docs/AUDIT_2026-12-14.md) §4.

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

