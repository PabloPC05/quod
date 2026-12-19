# W2-IB-01/02 y W2-LR-01/02 `fuzz`: defecto del arnés, no del cálculo (2026-12-19)

Revisión de los dos escalados que la nota de triaje de la PR #117
(`docs/reports/triage_w5ip_w2lr_20261219.md` §1) dejó como «hallazgos reales del modelo»:

> `W2-IB-01/02:fuzz` y `W2-LR-01/02:fuzz` (cuota íntegra autonómica negativa cuando el mínimo
> supera la base; mínimo negativo con entrada negativa)

**Conclusión: los cuatro fallos son del generador de fuzzing, no del cálculo.** Los `scope` están
bien; lo que no era válido es la entrada. Este informe reproduce los casos, los clasifica y recoge la
corrección del arnés y los casos de contrato que la fijan.

## 1. Reproducción

```
clerk build                                    # deja _target/python con el paquete ccaa_2026
python3 scripts/generate_ccaa_fuzzing.py --ccaa illes_balears --out /tmp/test_ib.py
python3 scripts/generate_ccaa_fuzzing.py --ccaa la_rioja     --out /tmp/test_lr.py
cd /tmp && PYTHONPATH=<repo>/tests/fuzzing QUOD_FUZZ_PROFILE=fast python3 -m pytest test_ib.py test_lr.py -q
```

Contraejemplos encogidos por Hypothesis (céntimos, `Money`):

| Tarea | `scope` | Entrada del contraejemplo | Salida | Invariante que salta |
| :--- | :--- | :--- | :--- | :--- |
| W2-IB-01 | `BalearicIslandsGeneralScale` | base `$0.00`, parte del mínimo `$0.06` | cuota `-$0.01` | `>= 0` |
| W2-IB-01 | `BalearicIslandsSavingsScale` | base del ahorro `$0.00`, mínimo `$0.06` | cuota `-$0.01` | `>= 0` |
| W2-IB-02 | `BalearicIslandsPersonalAndFamilyAllowance` | una cuantía del mínimo `-$500,000.00` | mínimo `-$500,000.00` | `>= 0` |
| W2-LR-01 | `LaRiojaGeneralScale` | base `$0.00`, parte del mínimo `$0.99` | cuota `-$0.08` | `>= 0` |
| W2-LR-01 | `LaRiojaSavingsScale` | base del ahorro `$0.00`, mínimo `$0.06` | cuota `-$0.01` | `>= 0` |
| W2-LR-01 | `LaRiojaGrossTax` | dos cuotas de entrada negativas | suma negativa | `>= 0` |
| W2-LR-02 | `LaRiojaPersonalAndFamilyAllowance` | mínimo estatal `$0.00` y cuantía estatal por discapacidad `$0.01` | `-$0.01` | `>= 0` |
| — | `LaRiojaTaxLiability` | cuota de la base general `-$500,000.00` | cuota negativa | `>= 0` |

## 2. Clasificación: entradas fuera de contrato

Ninguna de esas combinaciones es un dato que un llamador del modelo pueda construir.

1. **La parte del mínimo no es un dato libre.** `regional_minimum_in_general_base` y
   `regional_minimum_in_savings_base` las publica el propio módulo en
   `*MinimumAllocation`, acotadas a `Money.max of $0, base` y a la base misma (art. 56.2 LIRPF). Un
   mínimo mayor que la base que lo acota no existe en la cadena: el reparto lo recorta antes de que
   llegue a la escala. El fuzzing las sorteaba con signo y sin relación con la base.
2. **Las cuantías del mínimo se publican, no se declaran.** `*PersonalAndFamilyAllowance` suma
   cuantías que publican los *scope* de los arts. 57 a 60 (y el art. 31 bis riojano): ninguna es
   negativa. Una cuantía negativa es un error de quien llama.
3. **La cuota de cada base la publica la escala.** `*GrossTax` y las cuotas líquidas reciben
   `general_base_regional_gross_tax` / `regional_general_gross_tax`, que salen de
   `ProgressiveScale` sobre bases no negativas: tampoco son negativas.
4. **ADR 003 §4.4:** «las precondiciones son del llamador y se documentan, no se enmascaran. Un dato
   fuera de dominio […] es un error de quien llama, no un supuesto regulado: el *scope* no lo corrige
   ni inventa un resultado». ADR 003 §4.1 recorta en `$0` **solo** donde la ley lo dice (arts. 20,
   32.2.4.º, 64 y 50) y **solo** las deducciones en cuota; el art. 74.1.2.º no lleva cláusula de no
   negatividad —la lleva el art. 75, que ya está modelada con `Money.max`.

Dos comprobaciones independientes de que el modelo es correcto dentro de su contrato:

- **Los oráculos ya cubren la frontera exacta.** `test_balearicislands_scale_oracle` y
  `test_larioja_scale_oracle` tienen `General_Base_Equals_Minimum`, `General_Base_One_Cent_Below_Minimum`
  y `General_Base_Below_Minimum`, calculados a mano desde el BOE: con el mínimo acotado a la base la
  cuota es `$0.00` al céntimo, nunca negativa.
- **El defecto es sistémico del arnés, no de estas dos comunidades.** Los mismos tres fallos
  aparecen en las 15 comunidades de la Oleada 2: 43 tests en total (`andalucia` 3, `aragon` 3,
  `asturias` 3, `canarias` 3, `cantabria` 2, `castilla_la_mancha` 2, `castilla_y_leon` 3, `cataluna` 3,
  `comunitat_valenciana` 3, `extremadura` 2, `galicia` 3, `illes_balears` 3, `la_rioja` 5, `madrid` 4,
  `murcia` 3). Un defecto de cálculo no se repite igual en quince leyes distintas; un arnés que
  sortea mal, sí.

## 3. Corrección (en el arnés, nunca en el módulo)

`scripts/generate_ccaa_fuzzing.py` declara ahora el dominio de cada entrada monetaria de los *scope*
de cuota (`_scale`, `_minimum`, `_tax_liability`, `_regional_gross_tax`, `_regional_settlement`) y
sortea dentro de él:

- `money(extra)` — cuotas, mínimos y cuantías del mínimo: `[0, 500.000 €]`.
- `money_up_to(base, extra)` — la parte del mínimo que reparte el art. 56.2: `[0, max(0, base)]`,
  sorteando siempre el `0` y el techo.
- `signed_money(extra)` — bases liquidables (arts. 48.a y 50.3, que conservan el signo), anualidades
  por alimentos y agregados de deducciones, cuyo recorte en `$0` (ADR 003 §4.1) se sigue fuzzeando.
- `*MinimumAllocation` conserva el sorteo con signo: su recorte documentado a la parte positiva de
  cada base es justamente lo que hay que seguir probando.
- `BOUNDED_INPUT_RELATIONS` cubre la única acotación que no se deduce del nombre: en
  `LaRiojaPersonalAndFamilyAllowance` la cuantía estatal por discapacidad de descendientes es un
  sumando del mínimo estatal total y no puede superarlo.

Lo que **no** cambia: ninguna aserción. Los 15 ficheros generados tienen el mismo número de
`assert int(result...) >= 0` antes y después (comprobado comunidad a comunidad: 34, 28, 39, 41, 35,
35, 35, 27, 46, 27, 40, 45, 36, 38, 40). Cada test generado lleva en sus comentarios las
precondiciones que respeta y `--list-contracts` las enumera.

Puerta contra el agujero silencioso: `unclassified_money_inputs()` devuelve los importes monetarios
de un *scope* de cuota que ninguna regla clasifica. Hoy devuelve la lista vacía y el test del
generador falla si un importe nuevo se cuela sin decisión.

## 4. Casos de contrato añadidos

`src/ccaa/tests/test_balearicislands_scale.catala_en.md` §7 y
`src/ccaa/tests/test_larioja_scale.catala_en.md` (última sección), con la aritmética escrita al lado:

| Caso | Entrada | Esperado | Aritmética |
| :--- | :--- | :--- | :--- |
| `Test_W2IB01_Contrato_Minimo_Por_Encima_De_La_Base` | base `$0.00`, mínimo `$0.06` | `-$0.01` | `0,06 × 9 % = 0,0054 → 0,01`; `0,00 − 0,01` |
| `Test_W2IB01_Contrato_Minimo_De_Ahorro_Por_Encima_De_La_Base` | base del ahorro `$0.00`, mínimo `$0.06` | `-$0.01` | `0,06 × 9,5 % = 0,0057 → 0,01` |
| `Test_LR_Contrato_Minimo_Por_Encima_De_La_Base` | base `$0.00`, mínimo `$0.99` | `-$0.08` | `0,99 × 8 % = 0,0792 → 0,08` |
| `Test_LR_Contrato_Minimo_De_Ahorro_Por_Encima_De_La_Base` | base del ahorro `$0.00`, mínimo `$0.06` | `-$0.01` | `0,06 × 9,5 % = 0,0057 → 0,01` |

Fijan el contrato en los dos sentidos: el *scope* publica el signo de un dato fuera de dominio (no
lo corrige) y, si alguien añade un `Money.max of $0` en la rama del art. 74.1.2.º —donde el texto no
lo manda—, estos casos fallan y el cambio hay que justificarlo con el BOE.

## 5. Verificación

- `QUOD_FUZZ_PROFILE=fast` sobre el fichero generado de las 15 comunidades: **0 fallos** (antes 43),
  con el mismo número de aserciones.
- `clerk typecheck` en verde; `clerk test ccaa_2026 --backend python`: 22.315 tests, 100 %.
- `clerk test` de los dos ficheros tocados: 145 tests, 100 %.
- `python3 scripts/check_repo.py` y `python3 scripts/check_contracts.py`: OK.
- `python3 -m unittest discover -s scripts/tests`: el generador, 56 tests OK. (El resto de la suite
  tiene 12 fallos previos y ajenos a este cambio: `test_aeat_evidence_registry` importa un módulo que
  no existe en la rama, y `test_clerk_slot`/`test_wave2c_scheduler` necesitan `flock` y el pool del
  `devShell`, que no están fuera de `nix develop`.)

## 6. Límites declarados

- No se ha tocado ningún módulo Catala: si un `fuzz` vuelve a fallar, ahora es señal de cálculo.
- El perfil `default` (10.000 ejemplos) y `ci` no se han ejecutado aquí: `fast` en las 15 comunidades.
- La auditoría de contratos es por nombre y familia de módulo. Un importe con un nombre nuevo en un
  módulo de cuota hará fallar `unclassified_money_inputs`, no adivinará su dominio.
- Los tres fallos de `tests/engine/test_vertical_contract.py` y los 12 de `scripts/tests` citados son
  previos a esta rama y no dependen de este cambio.
