# Red de seguridad de la Oleada 2C (lecciones de la 2B)

<!-- Generado por `python3 scripts/orchestrate_wave2.py safety-net > docs/WAVE2C_SAFETY_NET.md` desde `SAFETY_NET_RULES`; no se edita a mano. -->

Los diez errores recurrentes de la Oleada 2B quedaron registrados en el §4 del
[handoff archivado](archive/HANDOFF_2C.md). En los prompts de `scripts/orchestrate_wave2.py`,
el Planner (común y foral) y el
Auditor reciben las diez; el Coder y el Oracle, solo las que les tocan.

| # | Regla | Roles | Respaldo |
| :--- | :--- | :--- | :--- |
| 1 | Redondeo único | Planner, Coder, Oracle, Auditor | ADR 003 §3.d; ADR 004 §10; ADR 007 §16 y §18 |
| 2 | Primero acotar, después prorratear | Planner, Auditor | ADR 007 §6; ADR 006 §18 |
| 3 | Alcance literal de topes y prorrateos | Planner, Auditor | ADR 005 §21; ADR 007 §18 |
| 4 | Discapacidad «intelectual o mental permanente ≥ 33 %» | Planner, Auditor | ADR 005 §19 y §20 |
| 5 | Fragmento completo al congelar | Planner, Auditor | docs/archive/HANDOFF_2C.md §4.5 |
| 6 | Tests que corren | Planner, Coder, Oracle, Auditor | ADR 007 §17 |
| 7 | Fronteras con sus tres literales | Planner, Coder, Oracle, Auditor | AGENTS.md §2 (Test & Oracle) y §3 |
| 8 | Contratos de sub-scope sin `from_name` | Planner, Auditor | docs/archive/HANDOFF_2C.md §4.8 |
| 9 | `verify-scope` con `--base` | Planner, Auditor | docs/archive/HANDOFF_2C.md §4.9 |
| 10 | Integrar tras fusionar | Planner, Auditor | docs/archive/HANDOFF_2C.md §4.10 |

## 1. Redondeo único

- [ ] Todo intermedio que no sea un importe legal va en `decimal`; se convierte a `money` una sola vez, en el último paso. Un `internal … content money` entre dos operaciones redondea dos veces: el Planner lo congela ya en `decimal` y el Auditor lo rechaza.
- Precedente: W2-CV-20, W2-CM-09, W2-CL-05.
- Respaldo: ADR 003 §3.d; ADR 004 §10; ADR 007 §16 y §18.

## 2. Primero acotar, después prorratear

- [ ] Cuando el texto reparte «la deducción» entre contribuyentes, el tope se aplica antes del reparto. Solo cuando lo que se reparte es «el límite máximo» se prorratea el límite antes de compararlo.
- Precedente: W2-AS-17, W2-IB-11.
- Respaldo: ADR 007 §6; ADR 006 §18.

## 3. Alcance literal de topes y prorrateos

- [ ] Un tope o un prorrateo alcanza exactamente a los preceptos que el artículo enumera, ni uno más ni uno menos: art. 4.Dos de la Comunitat Valenciana, solo q).2, q).3, r) y s); art. 10.3.a) de Castilla y León, arts. 3 a 5 incluido el 4.4. Anota en el ticket la lista enumerada y compruébala contra el texto.
- Precedente: W2-CV-13, W2-CL-05.
- Respaldo: ADR 005 §21; ADR 007 §18.

## 4. Discapacidad «intelectual o mental permanente ≥ 33 %»

- [ ] `DisabilityLevel` no distingue el tipo de discapacidad: cuando el texto exige discapacidad intelectual o mental permanente igual o superior al 33 %, el scope declara un `boolean` propio para esa circunstancia, además del grado.
- Precedente: W2-CV-07, W2-CV-11.
- Respaldo: ADR 005 §19 y §20.

## 5. Fragmento completo al congelar

- [ ] Cada `produces[].scope` tiene que estar declarado en la `catala-metadata` del ticket y cada `zero_divisor_fields` tiene que ser un campo de su interfaz (`input`/`context` de un scope o `data` de una estructura de esa metadata). Lo comprueban `scripts/check_repo.py` y `scripts/wire_wave2.py` (también con `--check`).
- Precedente: W2-IB-11 (`produces` sin scope), W2-LR-14 (`zero_divisor_fields` sin campo).
- Respaldo: docs/archive/HANDOFF_2C.md §4.5.

## 6. Tests que corren

- [ ] Cada caso lleva el atributo exacto `#[test]` dentro de un bloque ```catala```: `##[test]`, `#[Test]` o `# [test]` no ejecutan nada y `clerk test` informa de «0 fallos» sobre cero casos. Lo bloquean `check_repo.py` y `cross_check_wave2.py`.
- Precedente: W2-CB-05, W2-CB-09.
- Respaldo: ADR 007 §17.

## 7. Fronteras con sus tres literales

- [ ] Cada umbral `u` de `boundary_thresholds` lleva tests con los literales `$u-0.01`, `$u` y `$u+0.01` (y `$0` en `$0` y `$0.01`); `scripts/check_boundaries.py` tiene que quedar en verde.
- Precedente: 13 tickets de la línea Luffy entraron sin ellos.
- Respaldo: AGENTS.md §2 (Test & Oracle) y §3.

## 8. Contratos de sub-scope sin `from_name`

- [ ] Un `consumes` con `via: subscope` enlaza el sub-scope entero: va sin `from_name` (o con `from_name: null`), y el sub-scope tiene que estar declarado en la `catala-metadata` del ticket.
- Precedente: W2-CL-15, W2-AN-12, W2-CA-18.
- Respaldo: docs/archive/HANDOFF_2C.md §4.8.

## 9. `verify-scope` con `--base`

- [ ] En una rama que no nace de `main` (integración, rama de otra máquina, rama del Coder en la auditoría *streaming*), `verify-scope` se corre con `--base <commit del que arrancaste>`: con la base por defecto da falsos positivos.
- Precedente: ramas de Luffy contra `main`.
- Respaldo: docs/archive/HANDOFF_2C.md §4.9.

## 10. Integrar tras fusionar

- [ ] Tras fusionar, usa `python3 scripts/integrate_wave2.py <ticket>` para registrar el ticket en `docs/WAVE2_BACKLOG.json` y actualizar su fila de `docs/COVERAGE.md`. Regenera el índice de símbolos con `python3 scripts/generate_symbol_index.py` y la sección de progreso con `python3 scripts/build_coverage.py`.
- Precedente: cola de la 2B (f7375d9).
- Respaldo: docs/archive/HANDOFF_2C.md §4.10.
