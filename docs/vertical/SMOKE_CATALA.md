# Smoke sintético de Catala sobre la ruta vertical

Registro de la ejecución que respalda la corrección de la PR #53. **Nada de esto es evidencia
fiscal**: el perfil es sintético, ningún módulo está en `validado_aeat` y esta rama no se fusiona.

## 1. Rama y commits

| Pieza | SHA |
| :--- | :--- |
| `main` de origen sobre el que se construye | `a8471d189579f606676cf858261023f6b9434df8` |
| Cabeza de la PR #53 (`pazos/pazos-vertical-20261215`) que se corrige | `5e81788da785d15c64d08486d6de59e8d62ac32f` |
| Rama de corrección (`pazos/next-vertical-correct-20261215`), cabeza al ejecutar el smoke | `3489ee40` (cruce de las dos anteriores) |
| Revisión que se atiende | comentario `6356627012` de la PR #53 |

La rama es el **cruce** de `main` y de la cabeza de la PR: contiene `main` entero y el trabajo
anterior de la PR, y su único destino es la PR #53 en borrador. No se fusiona en `main` desde aquí
ni se abre rama conjunta con otros pilotos (IS-07 e ISD siguen en sus PR abiertas).

## 2. Dependencias ejecutadas

| Dependencia | Versión / huella |
| :--- | :--- |
| Catala | `1.3.2` (`catala --version`, banner del devShell) |
| clerk | `1.3.2` (`clerk --version`) |
| Python del devShell | `3.14.10` |
| nixpkgs fijado en `flake.lock` | `rev f13cc2263db2091fb4650f8029eb334455cbde33`, `narHash sha256-MUOpxIfAgUwK21CCfOOVW5fUuVQZp0NF0aIqd5iCPYA=` |
| `flake.lock` | `sha256 6a631d2e1655c407d2030f45965b697469cfdef929a6ef70fb9b4ed274ea2816` |

Módulos que el smoke ejecuta, con la huella que cada término `determined` publica en su evidencia
(`Evidence.module_sha256`, leída en tiempo de ejecución del `.catala_en.md`):

| Módulo | `sha256` |
| :--- | :--- |
| `src/lirpf/2026/state_gross_tax.catala_en.md` | `b683248e7261f80a88c1c8debea456efdd2e8c13f0c86728ef2c1436e505f3f1` |
| `src/ccaa/2026/galicia/galicia_tax_liability.catala_en.md` | `54654963be792c9f7164150bd1bfb8fcb582fffd19f3d32da8e8845a2dc6dbca` |
| `src/lirpf/2026/withholdings.catala_en.md` (W1-18) | `187a777906d5402bc96809ca27741c5b585093a65b25de633222047fdcac1802` |
| `src/lirpf/2026/pf_professional_activity_withholding.catala_en.md` (W4-PF-03) | `58e23582988223ce2ed83e41ae1d2808d70749896cc569dc94d8d3a4e6e5447f` |

## 3. Comandos

```bash
# Una vez, ocupando una plaza del límite global de compilación
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk build

LD_LIBRARY_PATH= nix develop --command python3 -m pytest tests/engine -q
LD_LIBRARY_PATH= nix develop --command python3 engine/vertical_cli.py summary
LD_LIBRARY_PATH= nix develop --command python3 engine/vertical_cli.py gate
LD_LIBRARY_PATH= nix develop --command python3 scripts/check_repo.py
```

Resultado del smoke: `pytest tests/engine` → **79 pasan**, 0 fallos (backend Python del build);
`check_repo.py` → **OK** con sus 58 avisos previos, ninguno de esta ruta.

## 4. Qué demuestra y qué no

- **Demuestra** que el cableado del motor reproduce el caso gallego ya transcrito en
  `src/lirpf/tests/test_golden_galicia.catala_en.md` (8.670,45 = 4.405,50 + 4.264,95), que el mínimo
  del art. 37.1.b) muerde y que la retención del art. 95.1 sale de W1-18 → W4-PF-03 con 15 % y 7 %
  de inicio sin que la ruta escriba ningún porcentaje.
- **No demuestra** exactitud fiscal ni cierra cobertura: los módulos siguen en `auditado`, ningún
  término cita un caso de contraste oficial identificable y el caso es sintético.

## 5. Uso de Catala

Catala es la única formalización que se ejecuta aquí; no se usa Lean ni se reimplementa ninguna regla
legal en Python. El motor solo pasa hechos a los *scope* y lee sus salidas.
