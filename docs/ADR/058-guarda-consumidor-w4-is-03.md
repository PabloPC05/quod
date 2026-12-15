# ADR-058: guardas ejecutables del consumidor de `W4-IS-03` — `scope` acotado separado, `Absent` si un hecho no está acreditado

- **Fecha:** 2026-12-15
- **Estado:** **Aceptado como guarda ejecutable de consumidor, no como cierre del ticket.** Lo motiva
  la revisión `6360050487` de la PR #61 («No fusionar PR roja. Delimitación documental no basta:
  definir guardas ejecutables de consumidor de gasto positivo, INCN acreditada no negativa, ausencia
  de reversión y requisitos generales; si desconocido no cifra. Conservar evidencia y dudas, no
  declarar no-excluido como gasto deducible. Para primer caso venta al contado/aplazada sin
  remuneración adicional no bloquear toda ruta por estos casos si hechos certificados; no inventar
  certificación. No repetir otra ronda de prosa»). **No fusiona la PR #61**, **no cierra la duda del
  techo del 1 por ciento con INCN negativa** y **no toca el módulo del art. 15**: mientras ADR 039 no
  se arbitre, `W4-IS-03` sigue en `pendiente` y esta entrega queda como PR separada para revisión
  personal.
- **Ámbito:** módulo nuevo `src/lis/2026/lis_non_deductible_consumer_gate.catala_en.md` (`scope`
  `LisNonDeductibleConsumerGate`), su fichero de pruebas, `clerk.toml`, `docs/COVERAGE.md` y
  `docs/SYMBOLS_INDEX.md`. **No modifica** `src/lis/2026/lis_non_deductible_expenses.catala_en.md`,
  su `catala-metadata`, sus tests, su cierre del Coder ni el del Oracle, ni `W4-IS-11`, ni `engine/`.
- **Fuentes:**
  - LIS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIS_27_2014`:
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`. Art. 15.e), párrafo tercero, en la línea 688; art.
    15.l) en la línea 716; art. 11.3.1.º en la línea 406.
  - `docs/ADR/039-propuesta-techo-y-reversion.md` §1 y §3 (reversión del art. 11.5 bloqueada en
    `W4-IS-11`) y §2 (el techo del 1 por ciento con cifra de negocios negativa, sin lectura única).
  - `docs/ADR/028-arbitraje-ss-pf-is.md` §7.2 (disminución del art. 15.l) deducible solo hasta el
    incremento previo), `docs/ADR/020-dudas-planner-lsc.md` §7 (calificación del administrador como
    hecho del llamador) y `docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §13 bis y §17.2 (la
    base del art. 10 no se sustituye por una suma de partidas).
  - El módulo de W4-IS-03, sus decisiones 1 a 12 y su cierre del Coder, que **no se tocan**; y la
    duda D-11 del fragmento (reversión de atenciones e indemnizaciones), que sigue abierta.

## 1. El hueco que la revisión señaló

La ronda anterior (ADR 056) fijó el contrato del consumidor **en prosa**, en §9 del fichero de
pruebas del Coder. La revisión acepta conservar dudas y evidencias y rechaza la forma: «delimitación
documental no basta». Un hecho que solo vive en un párrafo no bloquea nada: el `scope` del art. 15
sigue publicando `deductible_expenses` con una lista que trae un gasto negativo o una cifra de
negocios que el llamador no ha determinado, y un consumidor que no lea §9 no tiene ningún error.

## 2. Decisión: una guarda ejecutable en un `scope` acotado separado

Se añade `LisNonDeductibleConsumerGate`, que **envuelve** el `scope` del art. 15
(`non_deductible_scope scope Lis_non_deductible_expenses.LisNonDeductibleExpenses`) y solo publica
cuantías con los cuatro hechos acreditados:

| Hecho | Cómo se exige | Si falta |
| :--- | :--- | :--- |
| Gasto devengado positivo | ningún `expense_amount < $0` y suma de importes `> $0` | `Absent` |
| Cifra de negocios no negativa y acreditada | `net_turnover_accredited = Accredited` y `net_turnover_amount >= $0` | `Absent` |
| Sin reversión de valor razonable | `fair_value_reversal_absent = Accredited` | `Absent` |
| Requisitos generales acreditados | `general_deductibility_requirements_accredited = Accredited` | `Absent` |

- **`Accredited` / `NotAccredited` / `Unknown`, y solo `Accredited` cifra.** `Unknown` no es una
  tercera cifra: el consumidor que no sabe si la cifra de negocios está determinada no puede leer un
  techo del 1 por ciento, y el que sabe que hubo reversión no puede leer una exclusión del art. 15 sin
  el reparto del art. 11.5. `NotAccredited` y `Unknown` dejan `outcome` en `Absent`; el estado de cada
  hecho vive en su propia entrada y no se adivina.
- **La salida es un bloque opcional**, `outcome: optional of LisNonDeductibleConsumerAmounts`, con las
  dos cuantías renombradas por su relación con la lista: `expenses_not_excluded_by_article_15` y
  `expenses_excluded_by_article_15`. **«No excluido por el art. 15» no es «deducible en la base
  imponible»**, y el nombre lo dice para que ningún consumidor lo lea al revés.
- **El importe negativo no se acota, se rechaza.** El módulo del art. 15 lo acota en `$0` para que las
  dos salidas conserven el importe entregado; la guarda lo rechaza porque un negativo es una reversión
  y su reparto es de `W4-IS-11` (ADR 039 §1 y §3).
- **La fila a cero no bloquea.** Un importe cero no suma ni resta y el módulo lo conserva; la guarda
  exige que el total sea positivo, no que cada fila lo sea, para no bloquear el caso ordinario por una
  fila sin importe. Una lista vacía o toda a cero no acredita gasto devengado y se rechaza.
- **La cifra de negocios negativa se rechaza, no se interpreta** (ADR 039 §2): con INCN negativa el
  techo del 1 por ciento no tiene lectura única y la duda conserva su severidad.

## 3. Por qué un módulo separado y no el módulo del art. 15

1. **El módulo no tiene ningún defecto que declarar.** Aplica el art. 15 partida a partida y sus dos
   salidas suman siempre el importe entregado; lo que falta son hechos del llamador, no una cifra
   incoherente.
2. **Cambiar su metadata abriría una recongelación que la revisión no pide** y obligaría a un Oracle
   nuevo para los 783 casos que hoy fijan `deductible_expenses` y `non_deductible_expenses`. La
   revisión pide «guardas ejecutables … o scope acotado separado»; esta es la segunda forma.
3. **El reparto y la reversión no son de este ticket.** Lo que queda fuera del dominio (arts. 11.5 y
   11.6, reversión del valor razonable, INCN negativa) está bloqueado en `W4-IS-11` y arbitrado en
   ADR 039; duplicar aquí su estado crearía dos contratos del mismo hecho y reabriría ajustes que no
   afectan a la transmisión ordinaria.

## 4. Lo que se conserva y lo que no se toca

- **La evidencia original de la PR #61 sigue donde estaba.** El fichero del Coder de W4-IS-03 no se
  modifica, ni su §6 (límite declarado de `negative_money`), ni su §9 (contrato del consumidor), ni su
  cierre. Los casos de reversión y de INCN negativa no se reescriben: se quedan como evidencia y como
  duda.
- **No se resuelven el art. 11.5 ni el 11.6**, ni el techo del 1 por ciento con INCN negativa, ni la
  calificación de la retribución del administrador (ADR 020 §7). La guarda los rechaza.
- **No se toca la ruta vertical** (`engine/`) ni la interfaz de `W4-IS-07`: el reparto de
  responsabilidades no cambia.
- **El primer caso ordinario no se bloquea por estos hechos** cuando el llamador los certifica: una
  venta al contado o aplazada sin remuneración adicional entra con gastos positivos, INCN acreditada,
  sin reversión y con los requisitos generales acreditados, y la guarda publica el bloque. La guarda
  no inventa la certificación: si no viene, `Absent`.

## 5. Consecuencias

- **La puerta sigue roja, y es lo buscado.** `collect_reports.py --strict` sigue en rc=1 por la duda
  `alta`/`needs_adr` del techo del 1 por ciento con INCN negativa (ADR 039 §2) y por las dudas D-11 a
  D-13 de la reversión. No se baja ninguna severidad ni se cierra ninguna duda para ponerla en verde.
- **`W4-IS-03` sigue en `pendiente`** y la guarda también: implementar una guarda no es auditar ni
  validar. `docs/COVERAGE.md` gana una fila de guarda en `pendiente` y no cambia la del ticket.
- **Esta PR queda separada y sin fusionar.** Cerrar `W4-IS-03` exige el arbitraje jurídico de ADR 039
  (reversión y techo con INCN negativa) y la reposición de la evidencia del Oracle de la rama
  `review-fix/is03-oracle-r2-20261215`; ninguna de las dos cosas se hace aquí.
- No se declara nada ante la AEAT.

## 6. Lo que este ADR no decide

- No fija el reparto de la reversión del art. 11.5 ni el techo del 1 por ciento con INCN negativa.
- No reclasifica gastos: la clase del art. 15 sigue siendo un hecho del llamador.
- No asevera la base imponible del período: esa cifra es de `Lis_taxable_base` con su certificación de
  correcciones completas (ADR 038 §13 bis y §17.2).
- No modifica el módulo del art. 15, ni su metadata, ni sus tests, ni sus cierres.
- No inventa ninguna certificación: los cuatro hechos los acredita el llamador y el módulo no los
  deriva de la lista salvo los dos que la lista permite comprobar (gasto no negativo y gasto total
  positivo).

## 7. Evidencia

Los comandos y sus resultados van en el cuerpo de la PR. La rama es
`review-fix/is03-guarda-consumidor-20261215`, sobre `main` `0ffa34d9`. No hay cierre JSON de rol: la
guarda no es un ticket del Planner y no se inventa un informe con un `ticket_id` que el esquema de
`docs/ticket_reports/` no admite; el cierre del ticket `W4-IS-03` sigue siendo el de la PR #61 y no se
toca.
