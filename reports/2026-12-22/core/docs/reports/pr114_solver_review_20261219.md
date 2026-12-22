# Revisión y corrección de la PR #114 — `engine/levers.py` y `engine/solver.py` (2026-12-19)

Rama de corrección: `fix/qfix19-pr114`, derivada del head real de la PR
(`feat/wave7-levers-and-solver-20261219`, `d6f9a74e4968f20757d7c0e42de980e8a149f32b`). No se ha
tocado la rama de la PR.

## 1. Qué se ha ejecutado sobre el head

```
pytest tests/engine -q   → 3 failed, 283 passed, 63 skipped
```

Los 3 fallos son de `tests/engine/test_vertical_contract.py` y son **previos** (piden
`_target/python`): la PR ya los declara como fallos que existen en `main` sin backend.

## 2. Revisión, punto por punto de lo pedido

### 2.1 Vínculo certificado-ganador

- El solver no publica ninguna cifra suya: `solve` construye el `OptimizationCertificate` con el
  ganador y llama a `cert_verifier.verify_certificate` con el catálogo de confianza
  (`levers.build_legal_catalog`) y, si se pasan, `coverage` y `golden_registry`.
- El verificador **reevalúa** los dos escenarios con `verifier_evaluator(...)`: compara importe a
  importe contra lo declarado (`TAX_MISMATCH`), el total (`TOTAL_MISMATCH`), el ahorro
  (`SAVING_MISMATCH`) y exige mejora estricta (`NOT_IMPROVING`). El desglose que se publica
  (`VerifiedRecommendation.delta_by_tax_cents`, `baseline_total_cents`, `candidate_total_cents`,
  `saving_cents`) sale de `VerifiedBreakdown`, es decir, de la reevaluación, nunca de la caché del
  solver.
- Si el certificado se rechaza, el resultado es `NoRecommendation` **sin cifras**: comprobado que no
  arrastra `saving_cents`, `candidate_total_cents`, `certificate`, `actions`, `roi` ni `report`.
- Sonda independiente: 150 paisajes aleatorios con **todas** las discontinuidades declaradas como
  `breakpoints_cents` (el contrato del llamador) comparados con fuerza bruta céntimo a céntimo:
  **0 discrepancias** (ni un ganador peor que la fuerza bruta ni un `NoRecommendation` con mejora
  disponible). Con discontinuidades **no** declaradas sí aparece una diferencia de céntimos: es el
  límite declarado (la búsqueda es exacta entre rupturas, no global) y no un defecto, pero conviene
  que el llamador inyecte cada umbral legal en `extra_breakpoints`.

### 2.2 Desglose por impuesto

- `ObjectiveModel` exige un término por cada `tb.Tax` y `_check_breakdown` exige que el evaluador
  devuelva **exactamente** los cuantificados: un impuesto de más o de menos es `SolverError`, nunca
  un cero implícito.
- `affected_out_of_scope` recoge la intersección entre los impuestos que mueve el ganador y los
  `fuera_de_alcance`, y viaja al certificado (probado en la PR).
- `delta_by_tax_cents` sale de la reevaluación del verificador; `report` y `trust_budget` de
  `total_burden`. Comprobado con el caso de un impuesto que sube mientras el total baja: el desglose
  lo muestra y la recomendación sigue siendo válida solo si el neto ahorra.

### 2.3 Dominios

Correcto en `LeverSpec` (enteros de céntimos, `bool`/`float` excluidos, valor neutro dentro del
dominio, rupturas ordenadas y dentro del dominio, coste de caja no negativo y monótono comprobado en
la rejilla, incompatibilidades simétricas, `deadline` con formato, `preconditions` no vacías) y en
`solve` (liquidez `int` no negativo, catálogo validado, `extra_breakpoints` que cita palancas
inexistentes).

**Dos huecos encontrados y corregidos:**

1. **`SolverConfig` aceptaba `bool` y `float`.** `bool` es `int` en Python: `grid_points=True` se
   leía como 1, `polish_radius=False` como 0 y `max_discrete_combinations=True` como 1 sin avisar; y
   `refine_top=2.0` pasaba como 2. En un motor que recorre céntimos, una rejilla o un tope que no sea
   entero no puede colarse. Ahora los seis campos numéricos exigen `type(...) is int`.
2. **`extra_breakpoints` no validaba sus valores.** Solo se comprobaba que la clave fuese una palanca
   del catálogo; una lista, un `float` o un `bool` estallaban después, dentro de `candidates`, con un
   `ValueError` que no decía de dónde venía. Ahora `SolverConfig` exige un mapa palanca → **tupla de
   enteros** con nombre no vacío.

También se cierra un tercer agujero de contrato en `bridge_evaluator`: si `other_taxes` devolvía un
impuesto que el puente ya había cuantificado (el IRPF estatal o autonómico), el `update` lo
**sobrescribía en silencio** y el certificado se construía sobre una cifra que el puente nunca
devolvió. Ahora es `SolverError` con el nombre del impuesto; las claves se normalizan a `tb.Tax`.

### 2.4 Cobertura

- `coverage` y `golden_registry` se pasan tal cual a `verify_certificate`; con `coverage` presente,
  todo módulo Catala citado debe figurar como `validado_aeat` y sus `golden_cases` deben existir en
  el registro real (`COVERAGE_NOT_VALIDATED`, `GOLDEN_EVIDENCE_UNVERIFIED`). Probado por la PR con
  `REAL_COVERAGE` y con una matriz degradada.
- `verification_context_from_repo()` es la vía de producción (matriz real + registro real).
- **Límite que se mantiene y conviene leer**: `coverage=None` (el valor por defecto de `solve`)
  **no** cruza la matriz. Es deliberado —hoy ningún módulo está `validado_aeat`, así que el defecto
  rechazaría todo— pero deja una puerta abierta: un llamador que olvide pasar `coverage` obtiene una
  recomendación verificada sin contraste de cobertura. No se cambia el defecto en esta rama (rompería
  los llamadores y no es una decisión de auditoría); queda escrito aquí y en el informe de la PR.

## 3. Casos añadidos

`tests/engine/test_solver.py`:

- `test_la_configuracion_no_acepta_bool_ni_float_ni_rupturas_que_no_sean_enteros`: ocho variantes
  inválidas (`True`, `False`, `1.0`, `2.0`, lista, `(1.5,)`, `(True,)`, nombre vacío) y una válida.
- `test_otros_impuestos_no_pueden_redefinir_las_cuotas_del_puente`: `other_taxes` devolviendo
  `irpf_estatal` es `SolverError` que nombra el impuesto.

## 4. Verificación tras la corrección

```
pytest tests/engine/test_solver.py tests/engine/test_levers.py -q → 109 passed, 74 subtests passed
pytest tests/engine -q                → 3 failed (previos, sin backend), 285 passed, 63 skipped
python3 scripts/check_repo.py         → OK
```

## 5. Pendiente de decisión (no corregido aquí)

- `coverage` por defecto `None` (§2.4): pasar `verification_context_from_repo()` debería ser
  obligatorio cuando la matriz tenga algún `validado_aeat`.
- `bridge_evaluator` sigue sin prueba de extremo a extremo contra el backend C en este worktree (no
  hay `_target/c`): el adaptador se prueba con un doble del contrato.
- La optimalidad sigue sin atestiguarse: el certificado acredita las cifras del ganador, no que sea el
  óptimo global.
