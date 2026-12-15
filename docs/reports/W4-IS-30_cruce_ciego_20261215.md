# W4-IS-30 — Cruce ciego de la cuota íntegra del Impuesto sobre Sociedades (art. 30.1 LIS)

Registro de lo ejecutado el 2026-12-15 en el worktree `pazos/is-gross-tax-20261215`, base
`origin/main` `8a4e6e9a8b7fe97c18ac0781c20b7ecdd9e62db0`. Es un **adaptador**: implementar y cruzar no
es auditar. No hay golden AEAT, no hay fuzzing nuevo, no hay auditor independiente y ninguna fila de
`docs/COVERAGE.md` sube de estado.

## 1. Piezas y huellas

| Fichero | `sha256` |
| :--- | :--- |
| `src/lis/2026/lis_gross_tax.catala_en.md` | `2bea872f634c741e67512c1f9901e4539aa48f7412fa18eaf57f3daacd184fcf` |
| `src/lis/tests/test_lis_gross_tax.catala_en.md` | `97829c587226bc12bff1f93ae5beb611e692a07665faddacb72d56081934e8c3` |
| `src/lis/tests/test_lis_gross_tax_oracle.catala_en.md` | `ba5e16faf877a2808e120c74f4e9d12c7ade22ef1aaa89c2fa48b624aab522a3` |

El Oracle (`pazos/is-gross-tax-oracle-20261215`, commit `982cd7bd`) escribió su fichero y su cierre
sin ver el módulo del Coder: recibió la `catala-metadata` congelada, las líneas del texto fijado
(art. 30.1 en 1634-1642, art. 29.1 en 1544-1588 y DT 44.ª.2 en 4916-4928 de
`sources/lis_27_2014/2026/BOE-A-2014-12328.md`) y las clases de borde del ticket. Sus 31 valores
esperados están calculados a mano, con la aritmética escrita junto a cada caso.

## 2. Resultado del cruce

| Backend | Coder (18 casos) | Oracle (31 casos) |
| :--- | :--- | :--- |
| `interpret` | 18/18 | 31/31 |
| `ocaml` | 18/18 | 31/31 |
| `python` | 18/18 | 31/31 |
| `c` | 18/18 | 31/31 |

Comandos, uno por backend y fichero:

```
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk test --backend <interpret|ocaml|python|c> src/lis/tests/test_lis_gross_tax.catala_en.md
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk test --backend <interpret|ocaml|python|c> src/lis/tests/test_lis_gross_tax_oracle.catala_en.md
```

`clerk typecheck` global y `python3 scripts/check_repo.py` en verde (los mismos 59 avisos previos, ninguno
de este módulo). `python3 scripts/check_legal_text.py --file src/lis/2026/lis_gross_tax.catala_en.md` y
`python3 scripts/check_contracts.py` en verde.

## 3. Cero discrepancias y una duda de redondeo que se cruza, no se ajusta

Los 49 casos coinciden en los cuatro backends. La única duda que el Oracle declaró (`media`, sin ADR) es
la conocida de `Fiscal_math` §4: con 90 días de período y base `$20,000.00`, la suma de los tramos ya
redondeados da `$3,953.43` y la suma exacta redondeada al final daría `$3,953.42`. El caso afirma
`$3,953.43` porque es la regla documentada del `scope` de la escala (ADR 003 §3.d y `Fiscal_math` §4.3),
y el cruce devuelve ese valor en los cuatro backends. No se ha ajustado el caso: si un auditor prefiere
el otro modo, es arbitraje suyo y va a ADR.

## 4. Límites reales de esta entrega

- **La cuota líquida no existe.** El art. 30.2 y sus bonificaciones y deducciones no están modelados; el
  adaptador publica solo la cuota íntegra del art. 30.1 y ningún documento la presenta como líquida.
- **El art. 105 no se modela.** La entidad que aplica la reserva de nivelación obtiene
  `Article105AdjustmentNotModeled` y ningún importe, aunque su base del art. 10 esté determinada.
- **La base y el tipo siguen siendo de sus tickets.** `W4-IS-06` está `auditado` y `W4-IS-07` sigue
  `pendiente`: este adaptador no cambia ninguna de las dos filas ni hereda su auditoría.
- **Sin sello.** El cierre de Oracle no es una auditoría; el adaptador queda `pendiente` en
  `docs/COVERAGE.md` hasta que un auditor independiente revise el diff.
- **Sin `Recommendation`.** Nada de este módulo recomienda una opción ni declara nada ante la AEAT.
