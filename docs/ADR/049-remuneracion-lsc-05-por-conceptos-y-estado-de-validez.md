# ADR-049: La retribución ejecutiva del art. 249.4 se mide por conceptos y publica el estado del reparto (`W4-LSC-05`)

- **Fecha:** 2026-12-15
- **Estado:** Aceptado como **propuesta de la segunda pasada**, no como cierre. Recoge las dos objeciones de la
  revisión `6357643619` de la PR #62 —«LSC05 acota datos inválidos y puede publicar retribución válida con
  conceptos negativos o importe no previsto superior al devengado. Eso no es validar: estado invalid/unknown con
  Absent, no convertir a 0 ni fabricar importe»— y la de `6356628769` de la PR #49 sobre la lectura por conceptos.
  **La fila no pasa a `auditado`**: falta la auditoría independiente del contrato recongelado.
- **Ámbito:** LSC (RDL 1/2010), arts. 217.1 a 217.3 y 249.3 y 249.4. Enmienda la congelación de `W4-LSC-05` en
  `docs/wave4_backlog/lsc.json`. La rama consolida además `W4-LSC-06` con el `ADR 048`: son dos recongelaciones
  independientes y este ADR no decide nada del art. 218.3.
- **Fuentes:**
  - LSC fijada en `sources/MANIFEST.json` (`LSC_1_2010`): `BOE-A-2010-10544`, commit
    `71d07b76177e89a689b272407a8a08ec108cd77c`, texto de `sources/lsc_1_2010/2026/BOE-A-2010-10544.md`. Las citas
    se dan por línea: `:2621` («cuyas cantidades o conceptos no estén previstos en ese contrato») y `:2623` («El
    contrato deberá ser conforme con la política de retribuciones aprobada, en su caso, por la junta general»).
  - `docs/ADR/003-convenciones-de-modelado.md` §3 (redondeo único), §4.1 (dónde recae un suelo `$0`) y §4.4
    (datos fuera de dominio del llamador).
  - `docs/ADR/020-dudas-planner-lsc.md` §7 y §9, `docs/ADR/030-arbitraje-lsc.md` §5.2 y
    `docs/ADR/045-remuneracion-ejecutiva-por-conceptos-art249-4.md` (lectura por conceptos).

## 1. La lectura por conceptos se mantiene

El art. 249.4 prohíbe percibir «retribución alguna por el desempeño de funciones ejecutivas cuyas cantidades o
conceptos no estén previstos en ese contrato», y el relativo «cuyas» limita la prohibición a la retribución
afectada. El `scope` recibe el devengado, el importe de los conceptos no previstos y la cuantía del contrato, y lo
percibible es lo devengado por los conceptos previstos dentro de la cuantía contractual. La no contractual es la
resta exacta, de modo que las dos salidas suman el devengado sin perder ninguna partida (ADR 045 §1).

## 2. Un dato fuera de dominio no se acota: se publica su estado

En `main` la entrega anterior tenía dos defectos que la revisión `6356628769` de la PR #49 ya señaló y que esta
entrega cierra: publicaba un devengo negativo con su signo —una retribución percibible negativa— y modelaba el
art. 249.4 con un hecho (`all_concepts_provided_in_contract`) en vez de con el importe de los conceptos no
previstos. La primera revisión de esta rama los corrigió acotando: el devengo negativo y la cuantía contractual
negativa se llevaban a `$0.00` y el importe no previsto se recortaba al devengado. Eso no es validar: es
convertir un dato inválido del llamador en una cifra válida, indistinguible de un reparto realmente determinado, y
publicar `$0.00` como si fuera una retribución acreditada. La revisión `6357643619` lo rechaza y esta es la forma
que lo cierra: estado y `Absent`.

El contrato recongelado publica el hecho y no la corrección:

```catala
declaration enumeration LscExecutiveRemunerationStatus:
  -- RemunerationDetermined
  -- InputOutOfDomain
```

- `remuneration_input_out_of_domain` es cierto si `executive_functions_remuneration` es negativo, si
  `unforeseeable_concepts_remuneration` es negativo o mayor que lo devengado —una parte no excede el todo— o si
  `amount_provided_in_contract` es negativo.
- `remuneration_status` publica `InputOutOfDomain` en ese caso y `RemunerationDetermined` en el resto.
- `payable_executive_remuneration` y `non_contractual_remuneration` pasan a `optional of money` y quedan `Absent`
  con `InputOutOfDomain`. Con el reparto determinado se publican con `Present content` y el valor no cambia
  respecto de la entrega anterior: los cuatro casos de magnitud inválida son los únicos que cambian de forma.
- El `$0.00` de lo percibible **sin contrato aprobado o no conforme con la política** se conserva: no es un dato
  corregido, es la consecuencia que el precepto anuda a un hecho del llamador (ADR 045 §3).

| Entrada | Validación | Efecto con el dato fuera de dominio |
| :--- | :--- | :--- |
| `executive_functions_remuneration` | no negativa | `InputOutOfDomain`, las dos salidas `Absent` |
| `unforeseeable_concepts_remuneration` | no negativa y ≤ lo devengado | `InputOutOfDomain`, las dos salidas `Absent` |
| `amount_provided_in_contract` | no negativa | `InputOutOfDomain`, las dos salidas `Absent` |

El consumidor tiene que desenvolver la salida opcional y rechazar `InputOutOfDomain`; un consumidor que trate la
ausencia como `$0.00` comete el defecto que este ADR cierra, y así queda escrito en la prosa del módulo y en los
cierres.

## 3. Recongelación

- `W4-LSC-05` (`Lsc_director_remuneration`): `catala_metadata` →
  `9656e127b2679bd45e9619b9d78a954477964ca0cb7640633ef25a4197c594c1`. Cambia el contrato del art. 249.4:
  aparece la enumeración `LscExecutiveRemunerationStatus`, dos `internal` nuevos
  (`remuneration_input_out_of_domain` y `payable_determined`), una salida nueva (`remuneration_status`) y las dos
  cuantías pasan de `money` a `optional of money`. Nada más del módulo cambia.
- Unión de `planner_freeze` del fragmento: `46615805a2c091e4…2545e` →
  `c3d15015e0187d1126390b43d39f13afc1d5ec145f73192b13f1bd2c42d9e3fb`; `frozen_at: 2026-12-15`.
  La unión se recalcula con los bloques nuevos de **los dos** tickets (`W4-LSC-05` y `W4-LSC-06`), porque la
  entrega está consolidada; este ADR solo responde del bloque de `W4-LSC-05`.
- `produces` de `W4-LSC-05` cambia con el contrato: `payable_executive_remuneration` y
  `non_contractual_remuneration` pasan a `optional of money` y se añade `remuneration_status`
  (`LscExecutiveRemunerationStatus`). Ningún otro ticket declara esas salidas, así que ningún `consumes` se toca.
- `docs/SYMBOLS_INDEX.md` se regenera con `scripts/generate_symbol_index.py`.

## 4. Evidencia que se conserva y lo que cambia

- **Los 31 casos del Oracle y los 23 del Coder se mantienen**: ningún importe esperado de un caso válido cambia;
  las dos cuantías se envuelven en `Present content` y cada caso declara `RemunerationDetermined`. Los cuatro casos
  de magnitud inválida (devengo negativo, conceptos no previstos por encima del devengo, cuantía contractual
  negativa y su gemelo del Oracle) ya no esperan una cifra: esperan `InputOutOfDomain` con las dos cuantías
  `Absent`. Respecto de `main`, el devengo negativo esperaba `-$2.000,00`; respecto de la primera revisión de esta
  rama, esperaba `$0,00`. Las dos formas anteriores eran el defecto.
- **Los cierres de Coder y Oracle anteriores no se reescriben**: describen el contrato viejo y quedan como registro
  de otro rol.
- **La evidencia histórica del art. 217 no se toca**: el techo del art. 217.3 y el reparto por conceptos siguen
  exactamente como estaban, con el suelo `$0` del exceso (ADR 003 §4.1).

## 5. Por qué la fila no es `auditado`

La revisión pide «auditoría independiente nueva del contrato». Este ADR no la firma: lo escribe el mismo agente
que cambia el contrato y del mismo diff no puede salir un juicio independiente. La fila de `W4-LSC-05` en
`docs/COVERAGE.md` sigue `pendiente`, y lo que falta está escrito: un Auditor con el diff y `sources/` delante y
el cruce de las expectativas ciegas del contrato nuevo. **Tampoco hay `validado_aeat`**: estos preceptos no tienen
casilla del Manual Práctico ni contraste con Renta WEB.

## 6. Límites y calificación previa

1. **La calificación previa del llamador queda escrita, no supuesta.** El módulo no deduce de los importes que el
   consejero sea ejecutivo (art. 249.3), que el contrato esté aprobado por el consejo, que sea conforme con la
   política de retribuciones ni que los conceptos estén previstos: las cuatro calificaciones llegan acreditadas y
   el módulo solo publica su consecuencia. `InputOutOfDomain` no las revisa ni las presume.
2. **Duda `baja` que se conserva.** Que la no conformidad con la política de retribuciones deje lo percibible en
   `$0.00` es una lectura del párrafo último del art. 249.4 («deberá ser conforme»), no una consecuencia que el
   texto imponga con esas palabras.
3. **Cambio de tipos que el consumidor tiene que asumir.** Las dos salidas del art. 249.4 dejan de ser `money`:
   quien las consuma debe desenvolver la opcional y rechazar `InputOutOfDomain`. Es la consecuencia de no fabricar
   un importe, y se declara aquí porque cambia el contrato de interfaz del ticket.
4. **Límite abierto: el importe no previsto es una entrada obligatoria.** `unforeseeable_concepts_remuneration` es
   `money` y no opcional, de modo que un llamador que no conozca el importe de los conceptos no previstos solo
   puede declarar `$0.00`, y ese cero afirma que no hay ninguno. Convertirlo en `optional` (con `Absent` → reparto
   no determinable) exige otra recongelación y un ADR propio; queda declarado como límite y no se hace aquí.
4. **Fuera de este ADR:** `W4-LSC-06` (art. 218.3, en su propia rama con el `ADR 048`), `W4-LSC-02`, `W4-LSC-08`, el
   pool compartido, la cola, el plan, billing y las protecciones.
