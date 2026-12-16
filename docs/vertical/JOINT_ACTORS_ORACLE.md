# Oracle ciego de la ejecución conjunta — esperados, derivación y ambigüedades

*Informe del rol 4 (Oracle) de WORK-G. Escribió sus esperados leyendo solo el contrato congelado
[`JOINT_ACTORS_CONTRACT.md`](JOINT_ACTORS_CONTRACT.md) (`sha256`
`aa04cc499ba0697e5deb8d9a100d4ca1d7d8d5af6844e256937fd126d1123f69`), `sources/MANIFEST.json` y
`docs/COVERAGE.md`: no abrió `engine/vertical_joint_actors.py`, ni el registro
[`JOINT_ACTORS.md`](JOINT_ACTORS.md), ni la prueba del Coder. Su prueba está integrada, sin tocar sus
esperados, en `tests/engine/test_vertical_joint_actors_oracle.py`.*

## Resultado del cruce

- **41 de 41 casos en verde** contra la ejecución real (backend Python de `clerk build`), junto a
  los 31 del Coder: `72 passed` en el pase de las dos pruebas de esta tarea. El recuento está tomado
  del árbol de la ronda de correcciones: los 25 casos que tenía el fichero del Coder antes de los
  hallazgos del auditor más los 6 que añaden sus correcciones, y los 41 de este informe. La prueba
  `test_la_evidencia_del_oracle_cuenta_los_casos_que_se_recolectan` vuelve a contar los dos ficheros
  con `pytest --collect-only` —exige colección limpia, sin errores— y falla si esta tabla se queda
  atrás; el verde de la tabla lo acredita el pase ejecutado de la tarea, no el recuento.
- La NVP de la caja derivada a mano coincidió al céntimo con la ejecutada
  (7.773.585 / −8.162.264 / −7.773.585 céntimos), incluido el resto del redondeo único.
- **Dos desviaciones de interfaz detectadas por el Oracle y corregidas en la ejecución**, no en la
  prueba: `ACTORS` tenía que ser la tupla de identificadores del contrato (el detalle de tipo y
  residencia pasó a `ACTOR_DETAILS`) y `MODELLED_EXERCISES` tenía que ser una constante del módulo y
  no solo una función. El contrato congelado no se ha modificado.

# WORK-G — esperados del Oracle ciego (ejecución conjunta por actor y ejercicio)

Ficheros de esta entrega del Oracle (la prueba está ya integrada en `tests/engine/`):

| Fichero | `sha256` |
| :--- | :--- |
| `tests/engine/test_vertical_joint_actors_oracle.py` | `087757a6b303f839647a206ac33a1e281c2280c955b7ede846ab2617478f7a67` |
| `docs/vertical/JOINT_ACTORS_ORACLE.md` (este informe) | el de este fichero en la rama |

## 0. Fuentes leídas (y solo estas)

| Fuente | `sha256` | Para qué |
| :--- | :--- | :--- |
| `docs/vertical/JOINT_ACTORS_CONTRACT.md` | `aa04cc499ba0697e5deb8d9a100d4ca1d7d8d5af6844e256937fd126d1123f69` | contrato congelado, fuente única de la ejecución |
| `sources/MANIFEST.json` | `f4e5d43380acd3cb71d531a65ffdcbb48ed2704a55cf97600c3858d69c86e79a` | derivar `MODELLED_EXERCISES` (§2) |
| `docs/COVERAGE.md` | `59f8df7209145b3f7208b1eaf252246e53a70e4fcd2fe5f78f0d0ecbdd480cdc` | estado de los módulos y del hueco G-04 |
| `docs/vertical/JOINT_SMOKE.md` | (citado, no se copia ninguna cifra a la prueba) | entender el baseline de `main` |

No he abierto `engine/vertical_joint_actors.py`, ni `docs/vertical/JOINT_ACTORS.md`, ni
`tests/engine/test_vertical_joint_actors.py`. No he modificado nada del repositorio, no he ejecutado
`nix`, `clerk` ni `scripts/clerk_slot.sh`, y **no he ejecutado la implementación** ni he compilado
Catala: los esperados están calculados a mano desde el contrato. Solo he usado `python3` del sistema
con la biblioteca estándar (`fractions`, `json`) y he validado la prueba con un *stub* del §7 escrito
por mí en `/tmp/quod-workg-oracle/_selftest/` (no es la implementación: ver §5).

## 1. Lo que el contrato fija y he usado

- §2: `EXERCISES = (2026, 2027)`, `BASE_EXERCISE = 2026`, `DISCOUNT_RATE = 6/100`,
  `DISCOUNT_TIMING = "flujo al cierre del ejercicio"`,
  `CHAIN_ORDER = (impuesto_sociedades, irpf_estatal, irpf_autonomico, isd)`.
- §2: perímetro publicado entero — `socio_a → (irpf_estatal, irpf_autonomico, isd)`,
  `sociedad_x → (impuesto_sociedades,)`, `donante_d → (isd,)`.
- §2: `MODELLED_EXERCISES` = `tax_year` de las normas de `sources/MANIFEST.json` ∩ `EXERCISES`.
  En el manifiesto los `tax_year` son `{2012, 2026}` (la instantánea auxiliar de 2012 y las normas
  de 2026); la intersección con `(2026, 2027)` deja **`(2026,)`**. Es el único ejercicio con
  instantánea normativa, y por eso 2027 no se calcula «con la de otro».
- §3: caja declarada, idéntica en los dos ejercicios:
  `socio_a` +4.000.000 céntimos (`salario_bruto`, entra),
  `sociedad_x` −4.200.000 céntimos (`salario_y_cotizacion`, sale),
  `donante_d` −4.000.000 céntimos (`donacion_entregada`, sale).
- §4: `NVP(x) = Σ_e x_e / (1 + 6/100)^(e − 2026)`, aritmética exacta, **un solo redondeo** final a
  céntimos **mitad hacia arriba**; una serie incompleta nunca da número.

## 2. Derivación de cada `NVP(caja)` (paso a paso)

Factores de descuento, con `BASE_EXERCISE = 2026` y `r = 6/100 = 3/50`, `1 + r = 53/50`:

| Ejercicio | `e − 2026` | `(1 + r)^(e−2026)` | Factor `1/(1+r)^(e−2026)` | Decimal |
| :--- | :---: | :--- | :--- | ---: |
| 2026 | 0 | 1 | `1` | 1,0000000000000000 |
| 2027 | 1 | `53/50` | `50/53` | 0,9433962264150944 |

Ningún ejercicio se redondea por separado: se suman fracciones exactas y se redondea **una vez** al
final, como manda §4.

### 2.1 `socio_a` — entra 4.000.000 céntimos en 2026 y en 2027

```
2026: 4.000.000 · 1          =  4.000.000
2027: 4.000.000 · 50/53      =  200.000.000/53 = 3.773.584,9056603773…
suma exacta: 4.000.000 + 200.000.000/53 = 412.000.000/53 = 7.773.584,9056603773… céntimos
redondeo (un solo paso): 412.000.000 = 53 · 7.773.584 + 48 ; 2·48 = 96 ≥ 53 → hacia arriba
NVP(caja) socio_a = 7.773.585 céntimos = 77.735,85 € (entra)   [state: determined]
```

### 2.2 `sociedad_x` — sale 4.200.000 céntimos en 2026 y en 2027

```
2026: −4.200.000 · 1         = −4.200.000
2027: −4.200.000 · 50/53     = −210.000.000/53 = −3.962.264,1509433962…
suma exacta: −(222.600.000 + 210.000.000)/53 = −432.600.000/53 = −8.162.264,1509433962… céntimos
redondeo (un solo paso): 432.600.000 = 53 · 8.162.264 + 8 ; 2·8 = 16 < 53 → se queda en 8.162.264
NVP(caja) sociedad_x = −8.162.264 céntimos = −81.622,64 € (sale)  [state: determined]
```

### 2.3 `donante_d` — sale 4.000.000 céntimos en 2026 y en 2027

```
2026: −4.000.000 · 1         = −4.000.000
2027: −4.000.000 · 50/53     = −200.000.000/53 = −3.773.584,9056603773…
suma exacta: −412.000.000/53 = −7.773.584,9056603773… céntimos
redondeo (un solo paso): resto 48 sobre 53 → hacia arriba en magnitud
NVP(caja) donante_d = −7.773.585 céntimos = −77.735,85 € (sale)   [state: determined]
```

Comprobaciones cruzadas de la aritmética (también en la prueba): `sociedad_x = −(4.200.000 +
3.962.264)`, `socio_a = 4.000.000 + 3.773.585` y `donante_d = −socio_a`.

`NVP(caja)` es `determined` en los tres casos porque §3 declara la caja de **todos** los ejercicios
del horizonte; `NVP(carga)` **no** puede ser `determined` (§4: faltan cuotas del horizonte).

## 3. Ningún otro importe se puede calcular con lo que da el contrato

El contrato **no** fija las cuotas de 2026 de cada actor: solo dice (§6) que los términos de 2026
del socio, la sociedad y el ISD **coinciden con su alternativa de referencia del baseline** (Δ = 0).
Por eso la prueba comprueba Δ = 0, `joint_cents == baseline_cents` y la alternativa del mapa
(`A` para `irpf_estatal`/`irpf_autonomico`/`impuesto_sociedades`, `B` para `isd`), pero **no** afirma
ninguna cifra de carga: copiarla del registro del baseline sería inventar un esperado. Las únicas
cifras de carga que aparecen en el material que sí podía leer (`docs/vertical/JOINT_SMOKE.md`, que
documenta el baseline de `main`) son 2.375.000 céntimos de IS en A, 398.350 de `irpf_estatal`,
384.215 de `irpf_autonomico` y 200.000 de ISD en B; no las he usado como esperado, solo como
contexto, para no cerrar el cruce con una cifra que no viene del contrato congelado.

## 4. Comprobaciones escritas (32 funciones, 41 casos con parametrización)

Todas en `test_vertical_joint_actors_oracle.py`, con `pytestmark = pytest.mark.synthetic_non_decisional`
y usando solo la interfaz del §7 (`joint.build()`, `j.runs/cash/npv/burden/deltas/baseline/perimeter`,
`j.ordering_allowed`, `j.as_json()`, las constantes del módulo y `render_markdown`). Los accesos a los
campos de `Term` y a `perimeter.complete` / `npv.series` pasan por ayudantes que aceptan tanto
atributo como clave de `as_json()` / forma de método, porque el §7 no fija la forma (ver A-6).

### Constantes e inventario (6 funciones)

| Comprobación | Qué fija |
| :--- | :--- |
| `test_constants_exercises` | `EXERCISES == (2026, 2027)` y `BASE_EXERCISE == 2026` (§2) |
| `test_constants_discount` | `DISCOUNT_RATE == 6/100` y `DISCOUNT_TIMING` literal (§2) |
| `test_constants_chain_order_literal` | `CHAIN_ORDER` literal y distinto del alfabético (§2) |
| `test_constants_perimeter_literal` | los tres actores y `JOINT_PERIMETER` literal (§2) |
| `test_runs_cover_the_actor_exercise_grid` | 6 ejecuciones, una por `(actor, ejercicio)` (§1/§3) |
| `test_each_run_publishes_the_term_fields_of_the_contract` | perímetro entero por actor, sin duplicados, y los campos `tax/actor/exercise/state/amount_cents/reason/blocked_by/evidence` (§5.3, §7) |

### (a) `NVP(caja)` por actor — 3 funciones / 5 casos

| Comprobación | Qué fija |
| :--- | :--- |
| `test_nvp_caja_is_derived_from_contract_sections_3_and_4[socio_a, sociedad_x, donante_d]` | una única NVP de `caja` por actor; `determined`; **7.773.585**, **−8.162.264**, **−7.773.585** céntimos, exactos al céntimo; la suma exacta y el redondeo se recalculan con `Fraction` dentro de la prueba (§4) |
| `test_nvp_caja_keeps_the_sign_of_the_cash_series` | el signo de §3 se conserva; `donante_d = −socio_a`; comprobación cruzada por sumandos |
| `test_nvp_carga_is_never_determined` | ninguna `NVP(carga)` es `determined` ni lleva importe (§4) |

### (b) Caja neta por actor y ejercicio — 2 funciones / 7 casos

| Comprobación | Qué fija |
| :--- | :--- |
| `test_cash_net_per_actor_and_exercise[3 actores × 2 ejercicios]` | `net_cents()` = +4.000.000 / −4.200.000 / −4.000.000 céntimos, con su signo (§3) |
| `test_cash_is_the_same_operation_in_both_exercises` | la caja no cambia entre 2026 y 2027: misma operación (§3) |

### (c) Términos fiscales de 2027 — 2 funciones / 4 casos

| Comprobación | Qué fija |
| :--- | :--- |
| `test_2027_tax_terms_are_unavailable_without_amount[socio_a, sociedad_x, donante_d]` | los 3 + 1 + 1 términos de 2027 son `unavailable`, sin importe, con `blocked_by` que nombra `sources/MANIFEST.json` y `G-04`, y con motivo (§5.1) |
| `test_2027_does_not_reuse_the_2026_chain` | 2027 no hereda ninguna cifra de 2026 (§5.1) |

### (d) `isd` del donante en 2026 — 2 funciones

| Comprobación | Qué fija |
| :--- | :--- |
| `test_isd_of_the_donor_in_2026_is_not_applicable_without_amount` | `not_applicable`, `amount_cents is None`, con motivo (§5.2) |
| `test_the_not_applicable_reason_names_the_excluding_fact` | el motivo nombra el hecho (art. 5.b ISD: «adquirente» / «sujeto pasivo»); redacción no congelada, ver A-5 |

### (e) Perímetro parcial, sin total, subtotal de `determined` — 4 funciones

| Comprobación | Qué fija |
| :--- | :--- |
| `test_perimeter_is_declared_partial` | `perimeter.complete` es `False` y `outside` no está vacío (§5.4) |
| `test_no_total_is_published_while_the_perimeter_is_partial` | `total_cents is None` en los 6 pares y `blockers` no vacío; también en el JSON (§5.4) |
| `test_subtotal_sums_only_determined_terms` | `subtotal_cents` = suma de los `amount_cents` de los términos `determined` del actor en el ejercicio; con cero `determined` acepta `0` o `None` (A-2) (§5.4) |
| `test_absent_states_never_carry_an_amount` | `determined` lleva cifra; `unavailable` y `not_applicable` no; estados solo los tres de §5 (§5.3) |

### (f) Sin orden y sin recomendación — 3 funciones

| Comprobación | Qué fija |
| :--- | :--- |
| `test_ordering_is_never_allowed` | `ordering_allowed is False`, también en el JSON (§5.5) |
| `test_no_recommendation_key_anywhere` | ninguna clave `recommendation` en todo el árbol de `as_json()`, a cualquier profundidad (§5.5) |
| `test_as_json_publishes_exactly_the_frozen_keys` | las 20 claves del §7, ni una más ni una menos |

### (g) Orden de los términos — 3 funciones

| Comprobación | Qué fija |
| :--- | :--- |
| `test_terms_of_each_actor_follow_chain_order` | los términos de cada ejecución van en `CHAIN_ORDER` (§5.6) |
| `test_the_expected_order_is_not_alphabetical` | el esperado de `socio_a` es `(irpf_estatal, irpf_autonomico, isd)`, que no es el alfabético; `sociedad_x` y `donante_d` tienen un solo término y no discriminan (§5.6) |
| `test_json_terms_keep_chain_order` | el JSON tampoco reordena (§5.6) |

### (h) Δ de 2026 contra el baseline — 4 funciones

| Comprobación | Qué fija |
| :--- | :--- |
| `test_deltas_2026_are_zero_for_comparable_terms` | los 4 Δ comparables de 2026 (`socio_a`×3 y `sociedad_x`×1) son `determined`, con `delta_cents == 0`, `joint_cents == baseline_cents` y la alternativa del mapa de §6 (§6) |
| `test_deltas_of_the_donor_are_unavailable` | los Δ de `donante_d` son `unavailable`, sin cifra y con motivo (§6) |
| `test_deltas_2027_are_unavailable` | los Δ de 2027 son `unavailable`, sin cifra y con motivo (§6) |
| `test_every_delta_points_at_a_published_joint_term` | cada Δ tiene término conjunto publicado y su impuesto está en el mapa de §6 |

### (i) `MODELLED_EXERCISES` derivado del manifiesto — 1 función

| Comprobación | Qué fija |
| :--- | :--- |
| `test_modelled_exercises_are_derived_from_the_manifest` | lee `sources/MANIFEST.json`, calcula `sorted(tax_year ∩ EXERCISES) == (2026,)` y exige que `joint.MODELLED_EXERCISES` sea exactamente eso, sin 2027 (§2) |

### Extras del §6/§7 (2 funciones)

| Comprobación | Qué fija |
| :--- | :--- |
| `test_baseline_proof_is_the_main_module` | `unchanged_since_main is True`, módulo `engine/vertical_joint_smoke.py` y `module_sha256 == main_module_sha256` (§6) |
| `test_render_markdown_returns_text` | `render_markdown(j)` devuelve texto no vacío (§7) |

## 5. Ambigüedades y huecos del contrato

**A-1. El redondeo «mitad hacia arriba» no se ejercita con estos hechos, y en negativo es ambiguo.**
Las tres sumas exactas tienen parte fraccionaria `48/53 = 0,905660…` y `8/53 = 0,150943…`: no hay
ningún empate a `0,5` céntimos, así que el esperado sale igual con mitad-hacia-arriba, mitad-al-par
o half-even. Además, para un importe negativo «hacia arriba» admite dos lecturas (hacia +∞ o
aumentando la magnitud); aquí tampoco cambia el resultado porque los dos casos negativos no empatan.
En mi derivación uso mitad-hacia-arriba en magnitud. Si el Integrador quiere que el cruce discrimine
la regla, el perfil necesita un hecho con `,5` céntimos exactos (por ejemplo, importes impares).

**A-2. `subtotal_cents` cuando no hay ningún término `determined`.** §5.4 dice que el subtotal suma
solo lo `determined`; con el conjunto vacío la suma es `0`, pero la regla 3 («una ausencia no es un
cero») permite leerlo como `None`. Pasa en el 2027 de los tres actores y en el 2026 del donante. La
prueba acepta las dos lecturas y lo deja anotado; el contrato debería fijar una.

**A-3. `NVP(carga)` del donante.** §4 define `determined`/`unavailable` para la carga, pero no dice
si cada actor publica una `NVP(carga)` ni qué estado tiene una serie cuyas cuotas son
`not_applicable` (el único término del donante en 2026 es `isd` `not_applicable`). La prueba exige
que exista al menos una `NVP(carga)`, que ninguna sea `determined` y que ninguna lleve importe; no
exige cuántas ni con qué estado exacto.

**A-4. Forma de `blocked_by`.** §5.1 solo dice que «nombra» la instantánea y el hueco; no fija si es
`str`, `tuple` o `list`. La prueba aplana el valor y exige que contenga `MANIFEST.json` y `G-04`.

**A-5. Redacción de los motivos.** §5.2 no congela el texto del `not_applicable` del donante («ese
hecho y ese motivo»). La prueba acepta cualquiera de `5.b`, `adquirente` o `sujeto pasivo`; una
redacción distinta haría fallar **solo** esa comprobación, nunca la de estado e importe.

**A-6. Notación del §7 que no fija forma.** `.series("caja"|"carga")`, `.complete(False)` y
`.outside((item, why), ...)` se pueden implementar como atributo o como método, y los campos de
`Term` como atributo o solo como clave de `as_json()`. Mis ayudantes aceptan las dos formas; si la
ejecución publica `series` como método con argumento obligatorio, la prueba no puede adivinarlo.

**A-7. Las cifras de carga de 2026 no son derivables.** §6 solo garantiza Δ = 0 contra el baseline;
el contrato no publica los importes de `irpf_estatal`, `irpf_autonomico`, `impuesto_sociedades` ni
`isd` de 2026. No las compruebo (ver §3). Si el cruce debe cubrirlas, el contrato tendría que
fijarlas o declarar normativo el registro del baseline.

**A-8. Cardinalidad de `deltas` y de `runs`.** §6 dice qué Δ existen por impuesto y §1/§3 implican
una ejecución por `(actor, ejercicio)`, pero el contrato no enumera cuántos elementos tienen
`j.runs` (6) ni `j.deltas`. La prueba exige las 6 ejecuciones y, en los Δ, la presencia de los 4
comparables de 2026 y al menos uno del donante y de 2027; no exige un número exacto de Δ. Si la
ejecución no publica ejecución para un par sin ningún término, `test_runs_cover_the_actor_exercise_grid`
fallaría por esa suposición mía, no por una cifra.

**A-9. El subtotal no distingue «sumar lo determinado» de «sumar todo tratando la ausencia como
cero».** Como §5.3 prohíbe que un término ausente lleve importe, las dos políticas dan el mismo
número. La comprobación de §5.4 es, por tanto, de consistencia (que el subtotal cuadre con los
importes publicados de los `determined`), no una prueba de la intención.

**A-10. `perimeter.complete` y `outside`.** El §7 los muestra con esa notación y `outside` como
pares `(item, why)`; la prueba solo exige que `complete` sea falso y que `outside` no esté vacío, sin
fijar el formato de cada pieza.

## 6. Validación de la prueba sin ejecutar la implementación

Como en esta máquina no hay `pytest` fuera del *dev shell* de nix (que no puedo usar), he validado el
fichero así:

1. `python3 -m py_compile` del fichero de prueba: compila.
2. Un *stub* del §7 escrito **por mí** desde el contrato (`_selftest/vertical_joint_actors.py`), más
   un `pytest` mínimo de sustitución (`_selftest/pytest.py`) y un lanzador
   (`_selftest/run_checks.py`): los 32 tests y sus 41 casos pasan en verde contra el stub.
3. Mutaciones sobre el stub (`_selftest/mutate.py` y dos sueltas): un céntimo de diferencia en
   `NVP(caja)`, orden alfabético, `total_cents` numérico, clave `recommendation`, `ordering_allowed`
   verdadero, 2027 `determined`, Δ del donante a 0, `MODELLED_EXERCISES` con 2027, donante
   `determined`, ausencia con importe `0`, `perimeter.complete` verdadero y `blocked_by` sin `G-04`
   se detectan; el subtotal mal sumado también. Las tres primeras mutaciones de esta lista prueban
   que la prueba no pasa por vacía.

Lo que esta validación **no** demuestra es que los esperados coincidan con la ejecución real: eso es
el cruce, y no lo he hecho.

Ejecución del cruce (la hizo el Integrador, no el Oracle):

```bash
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c \
  'python3 -m pytest tests/engine/test_vertical_joint_actors.py tests/engine/test_vertical_joint_actors_oracle.py -q'
```

Si el marcador `synthetic_non_decisional` no estuviera registrado en `pytest.ini`/`pyproject` con
`--strict-markers`, la colección fallaría antes de ejecutar nada; el `pytestmark` se ha puesto tal
como se pidió.

## 7. Límites de este informe

- Perfil sintético y genérico; ningún dato de personas reales. Nada de esto es asesoramiento fiscal
  ni una declaración: es un cruce de contrato.
- No he leído la implementación ni sus esperados, no he arreglado nada y no comento el diseño de la
  ejecución.
- Los esperados que no se pueden derivar del contrato quedan **sin** calcular y dichos aquí: los
  importes de carga de 2026 (A-7) y las dos formas del subtotal ausente (A-2).


## 8. Resoluciones del Integrador a las ambigüedades (A-1 … A-10)

Se deja el contrato **congelado** tal como el Oracle lo leyó: las resoluciones están en la ejecución,
no en el contrato.

| Punto | Qué hace la ejecución | Por qué |
| :--- | :--- | :--- |
| A-1 | «mitad hacia arriba» = hacia arriba **en magnitud**, y se ejercita en una prueba unitaria (`Fraction(5,2) → 3`, `Fraction(-5,2) → -3`), no con estos hechos | con 48/53 y 8/53 ninguna suma empata a 0,5 céntimos: el perfil no discrimina la regla y se dice así |
| A-2 | el subtotal es `0` cuando no hay ningún término `determined`, y la fila lleva su nota: «el 0,00 del subtotal no es una cuota cero» | es la suma de un conjunto vacío; convertirlo en `None` lo confundiría con un hueco |
| A-3 | cada actor publica una `NVP(carga)`, todas `unavailable` y sin importe | la serie es el **total** por ejercicio, y ningún total se publica con el perímetro parcial |
| A-4 | `blocked_by` es una tupla de cadenas y nombra `sources/MANIFEST.json` y `G-04` | es la forma que usa `vertical_states.Term` en el resto de la ruta |
| A-5 | el motivo del donante nombra el art. 5.b) y al adquirente como sujeto pasivo del ISD, y **no** afirma la ausencia de ganancia patrimonial: `sources/` no la acredita, ninguna letra del art. 33.3 LIRPF cubre una entrega de dinero «inter vivos», el art. 33.5.c descarta la pérdida y ADR 012 §2 decide que el donante sí tiene ganancia (arts. 33.1, 34.1.a y 36 LIRPF) | el texto no está congelado y el hecho que excluye el impuesto sí está: el art. 5.b. La ganancia del donante queda fuera del perímetro y declarada en «Límites» |
| A-6 | `series` y `complete` son atributos y `outside` es una tupla de pares `(item, why)` | es la forma que ya publican `states` y `vertical_joint_smoke` |
| A-7 | las cifras de carga de 2026 las fija la prueba del Coder como regresión contra el registro publicado del baseline, no como esperado del Oracle | un esperado copiado de la ejecución no es un esperado independiente |
| A-8 | 6 ejecuciones (3 actores × 2 ejercicios) y 10 Δ: 4 determinados y 6 `unavailable` | el perímetro se publica entero en cada ejercicio y el Δ se emite por término |
| A-9 | el subtotal solo suma los importes publicados de los `determined`; la prueba lo comprueba por cuadre | con la regla 3 (ni `unavailable` ni `not_applicable` llevan importe) las dos políticas coinciden: la comprobación es de consistencia |
| A-10 | `perimeter.complete` es `False` y `outside` publica las siete piezas con su motivo, la primera la instantánea de 2027 | el perímetro no se cierra con una variable, se deriva de la lista de piezas de fuera |

## 9. Divergencia declarada con el contrato congelado (ronda de correcciones)

El contrato [`JOINT_ACTORS_CONTRACT.md`](JOINT_ACTORS_CONTRACT.md) **no se ha tocado** en esta
corrección: los esperados de este informe se derivaron de su texto y su `sha256` se cita en la
cabecera. Pero dos de sus líneas ya no describen lo que la ejecución hace ni lo que la fuente
acredita, y se declaran aquí en vez de enmendarse en silencio —tampoco por el Coder, que no reescribe
la especificación de la que el Oracle ciego sacó sus cifras—:

| Punto del contrato | Qué pasa | Qué haría falta |
| :--- | :--- | :--- |
| §5.2 regla 2, segunda frase: «la donación de dinero no le genera ganancia patrimonial» | `sources/` no lo acredita: ninguna letra del art. 33.3 LIRPF cubre una entrega de dinero «inter vivos», el art. 33.5.c descarta la **pérdida** y ADR 012 §2 y ADR 024 deciden que el donante sí tiene ganancia (arts. 33.1, 34.1.a y 36 LIRPF), salvo en la donación del art. 20.6 ISD. La ejecución ya no afirma esa ausencia: su `not_applicable` se apoya solo en el art. 5.b ISD | enmendar la regla, re-congelar el contrato y re-derivar los esperados del Oracle (no del Coder) con la nueva huella |
| §2, tabla de constantes: no lista `DECLARED_FACT_EXERCISES` | la ejecución publica esa constante y la deriva de las fechas de los hechos (caso del socio, período del IS y devengo de la donación, art. 24.2 ISD); el contrato no la nombra ni fija qué pasa si un ejercicio tiene instantánea pero no hechos | añadirla a la tabla con su regla al re-congelar |

Ninguna de las dos cambia un importe: los seis términos, las seis cajas, las tres NVP de caja, los
subtotales, los totales (ninguno publicado), los diez Δ y las siete piezas del perímetro son los que
el contrato fija. La primera sí cambia una frase publicada, y por eso se retira en la ejecución y queda
aquí escrita como divergencia en vez de resolverse a favor de la comodidad.
