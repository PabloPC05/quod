# ADR-052: Los datos fuera de dominio de la base mínima del grupo 7 se publican con su estado, no se acotan (`W4-SS-07`)

- **Fecha:** 2026-12-15
- **Estado:** Aceptado como **propuesta**, no como cierre. Recoge lo que la revisión `6357642055` de la PR #60
  dejó pendiente: «validar mínimo acreditado positivo si aplicable, días y tramo, no tratar mínimo negativo como
  inexistente ni cero como base legal por defecto. Consumidor SS04 debe desenvolver optional y rechazar.»
  **La fila no pasa a `auditado`**: falta la auditoría independiente del contrato recongelado.
- **Ámbito:** LGSS (RDL 8/2015), art. 308.1.a) regla 4.ª y párrafo segundo. Enmienda **solo** la congelación de
  `W4-SS-07` en `docs/wave4_backlog/cotizaciones.json`. Es sucesor del `ADR 046`, que se conserva tal cual como
  registro de la entrega integrada en `main` (`8a4e6e9a`): esta rama parte de esa entrega y no la modifica.
- **Fuentes:**
  - LGSS fijada en `sources/MANIFEST.json` (`LGSS_8_2015`): `BOE-A-2015-11724`, commit
    `0ad8e3af910bb20bcf78c74380661288b1ebd12b`, texto de `sources/lgss_8_2015/2026/BOE-A-2015-11724.md`. La regla
    4.ª se transcribe literal en el §3 del módulo, con las citas `:5641` (los noventa días) y la remisión a la
    Ley de Presupuestos Generales del Estado.
  - `docs/ADR/003-convenciones-de-modelado.md` §1.2.6 (prohibido inventar cobertura), §3 (redondeo) y §4.1 y
    §4.4 (dónde recae un suelo `$0` y qué es un dato fuera de dominio del llamador).
  - `docs/ADR/016-dudas-planner-cotizaciones.md` §1 y §9 (las tablas y las bases de 2026 entran como parámetros
    del llamador) y `docs/ADR/036-arbitraje-ss07-autonomo-societario.md` §1.5 y §1.6 (lectura del mínimo del
    grupo 7 y de la ausencia de cota).

## 1. Lo que queda prohibido: acotar un dato inválido

La entrega anterior «resolvía» tres datos fuera de dominio acotándolos:

| Dato del llamador | Entrega anterior | Defecto |
| :--- | :--- | :--- |
| `general_regime_group_7_minimum_base <= $0.00` con noventa días o más | `Money.max of $0, mínimo` → cota `$0.00` y estado «sin mínimo» | convierte un dato basura en «no hay cota», indistinguible de no llegar a los noventa días |
| `days_registered_in_special_regime < 0` | se trata como requisito incumplido y la base elegida se publica | un número negativo de días no es un cómputo: no hay requisito que evaluar |
| `chosen_contribution_base < $0.00` | ya corregido por el ADR 046 (`Absent`) | — |

El art. 308.1.a) regla 4.ª no manda acotar nada: manda que la base definitiva no sea inferior a una base mínima
que fija la Ley de Presupuestos. Si esa base mínima no es una base, el módulo no puede fabricar una cotización
válida a partir de ella (ADR 003 §1.2.6 y §4.1).

## 2. El contrato nuevo

```catala
declaration enumeration SsDefinitiveBaseStatus:
  -- BaseDeterminedWithGroup7Minimum
  -- Group7MinimumNotApplicableInsufficientDays
  -- ChosenBaseOutOfDomain
  -- DaysOutOfDomain
  -- Group7MinimumOutOfDomain
```

| Dato del llamador | Estado | `minimum_contribution_base` | `definitive_base` |
| :--- | :--- | :--- | :--- |
| `days < 0` | `DaysOutOfDomain` | `Absent` | `Absent` |
| `chosen < $0.00` | `ChosenBaseOutOfDomain` | `Present` si hay cota, `Absent` si no | `Absent` |
| `days >= 90` y `mínimo <= $0.00` | `Group7MinimumOutOfDomain` | `Absent` | `Absent` |
| `days >= 90` y `mínimo > $0.00` | `BaseDeterminedWithGroup7Minimum` | `Present mínimo` | `Present max(chosen, mínimo)` |
| `0 <= days < 90` | `Group7MinimumNotApplicableInsufficientDays` | `Absent` | `Present chosen` |

`minimum_contribution_base` pasa de `money` a `optional of money`: **no hay cota que publicar** cuando el
requisito de los noventa días no se cumple, y no se publica un `$0.00` que se leería como «base mínima de cero
euros». Es el cambio que la revisión pedía («no tratar … cero como base legal por defecto»).

Con los tres estados de invalidez las cuantías quedan `Absent`: el módulo no sustituye el dato por `$0.00` ni
publica el máximo con una cota que no existe. Los hechos desconocidos se conservan como tales —`Absent`— y no se
convierten en un cero que parecería un reparto determinado.

## 3. El tramo no se certifica aquí

La revisión pedía «días y tramo». El tramo de cotización de la RETA tiene suelo y techo, y el contrato congelado
solo recibe el suelo (la base mínima del grupo 7 para las letras b) y e) del art. 305.2). **No se añade la base
máxima ni un hecho de pertenencia**: inventar el rango sería cobertura que el texto no da, y añadir una entrada
exige recongelar el contrato con el Planner, cosa que esta entrega no hace.

Consecuencia, escrita en el módulo y en el ADR: el `scope` no certifica que la base elegida esté dentro del
tramo. La pertenencia la acredita el llamador y **el consumidor tiene que exigirla**; sin esa acreditación la
base no es determinable para él. El consumidor `W4-SS-04` sigue `pendiente` y sin código, así que la obligación
está escrita, no implementada, y este ADR no la da por hecha.

## 4. Recongelación

- `W4-SS-07` (`Ss_autonomo_societario`): `catala_metadata` →
  `96ff8337615b282551a45c01bcf63c3bda315f9c61b489f40947dda31eae51c6`. Cambia la enumeración (dos variantes
  nuevas y una renombrada), aparece `minimum_contribution_base` como `optional of money` y se declaran tres
  `internal` nuevos (`days_out_of_domain`, `group_7_minimum_applicable`, `group_7_minimum_out_of_domain`).
  Ningún `input` cambia de tipo ni de nombre y no se añade ninguna entrada.
- Unión de `planner_freeze`: `5d37151139aeb5ad…b5ceb23` →
  `3fab14cf435053b04d3f662c6036fb249c00ac0f12937508f502c1df663a80ac`; `frozen_at: 2026-12-15`.
- `produces` de `W4-SS-07`: `minimum_contribution_base` pasa a `optional of money`. `definitive_base` y
  `definitive_base_status` no cambian de tipo. Ningún otro ticket declara esas salidas, así que ningún
  `consumes` se toca.
- `docs/SYMBOLS_INDEX.md` se regenera con `scripts/generate_symbol_index.py`.
- **Renumeración al integrar (2026-12-15).** Este ADR nació como `ADR 050` en la rama del `W4-SS-07`,
  pero al consolidarla sobre `main` ese número ya estaba ocupado por
  `docs/ADR/050-cuota-integra-is-art-30.md` (PR #69). Se renumera a `ADR 052`, el primero libre, y se
  actualizan todas sus referencias (este fichero, `docs/COVERAGE.md`, el módulo, sus dos tests y la
  `catala-metadata` congelada de `docs/wave4_backlog/cotizaciones.json`). El texto de la spec no cambia
  —solo el número citado en dos comentarios— y por eso cambian las dos huellas de la recongelación:
  la del ticket, de `6d4acea9…c45c3324` a `96ff8337…eae51c6`, y la de la unión de `planner_freeze`,
  de `9e2377b0…8ee9e9` a `3fab14cf…3a80ac`. Es la misma recongelación con el número corregido, no una
  recongelación nueva.

## 5. Evidencia que se conserva

- **El cierre de auditor anterior no se reescribe**: `docs/ticket_reports/W4-SS-07__auditor.json` describe el
  contrato del ADR 046 y queda como registro de otro rol.
- **Los esperados ciegos de las entradas válidas se conservan**: los casos con noventa días o más y mínimo
  positivo mantienen su importe en `definitive_base` y solo ganan `Present content` en la cota. Cambian, y se
  declaran, los cuatro casos de magnitud inválida (mínimo `$0.00`, mínimo negativo, días negativos y los dos
  datos inválidos a la vez), que pasan de una base determinada a `Absent`.
- **La evidencia histórica del ADR 046 se conserva**: la base elegida negativa sigue fuera de dominio y su
  `$1,380.00` de la cota no se publica como base definitiva.

## 6. Por qué la fila no es `auditado`

Este ADR lo escribe el mismo agente que cambia el contrato: del mismo diff no puede salir un juicio
independiente. La fila de `W4-SS-07` en `docs/COVERAGE.md` sigue `pendiente` y lo que falta está escrito: un
Auditor con el diff y `sources/` delante, sin el razonamiento del Coder, y el cruce de las expectativas ciegas
del contrato nuevo. **Tampoco hay `validado_aeat`**: el Modelo 111 y las bases de cotización se aprueban por
Orden y no hay casilla del Manual Práctico en `tests/golden_aeat/`.

## 7. Límites

1. **Sin entrada para el tramo.** Pedir la base máxima del tramo o un hecho de pertenencia sería un cambio de
   contrato con el Planner; esta entrega no lo hace y lo deja escrito como pendiente.
2. **`general_regime_group_7_minimum_base` sigue siendo un dato del llamador.** El módulo no lo deriva del
   salario mínimo interprofesional ni de la Ley de Presupuestos (ADR 016 §9).
3. **`W4-SS-04` no tiene código.** La obligación de desenvolver el `optional`, rechazar los estados de
   invalidez y exigir la acreditación del tramo está declarada y no verificada por ningún test.
4. **Fuera de este ADR:** `W4-SS-01`, `W4-SS-02`, `W4-SS-03`, los tickets 05 y 06 de la tanda, el pool
   compartido, la cola, el plan, billing y las protecciones.
