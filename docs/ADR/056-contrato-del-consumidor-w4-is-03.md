# ADR-056: contrato del consumidor de `W4-IS-03` — gasto positivo, sin reversión e INCN no negativa acreditadas

- **Fecha:** 2026-12-15
- **Estado:** **Aceptado como delimitación documental.** Lo motiva la revisión `6357643074` de la PR
  #61 («No merge de cierre rojo. Gracias por restaurar dudas, conservar evidencias de rama Oracle y no
  cambiar módulo. Delimitar en consumidor gasto positivo y ausencia de reversión/INCN negativo
  acreditada; no confundir no excluido art15 con deducibilidad completa. No usar rama para cerrar todo
  IS03»). El número 056 estaba libre: los ADR del repositorio llegan al 050 y ningún número por encima
  aparece en ninguna rama publicada.
- **Ámbito:** `src/lis/tests/test_lis_non_deductible_expenses.catala_en.md` (§6 y §9) y el cierre
  `docs/ticket_reports/W4-IS-03__coder.json`. **No cambia el módulo** `Lis_non_deductible_expenses`,
  ni su `catala-metadata`, ni el fichero ni el cierre del Oracle, ni la ruta vertical.
- **Fuentes:**
  - LIS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIS_27_2014`:
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`. Art. 15.a), 15.e) párrafo tercero, 15.l) e i).
  - `docs/ADR/039-propuesta-techo-y-reversion.md` §1 y §3 (la reversión del art. 11.5 y su reparto,
    bloqueados en `W4-IS-11`) y §2 (el techo del 1 por 100 con cifra de negocios negativa, sin
    lectura única).
  - `docs/ADR/028-arbitraje-ss-pf-is.md` §7.2 (la disminución del art. 15.l) es deducible solo hasta
    el incremento previo) y `docs/ADR/020-dudas-planner-lsc.md` §7 (la calificación de la
    retribución del administrador es un hecho del llamador).
  - `docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §13 bis y §17.2 (la certificación de
    correcciones completas y la base del art. 10 no se sustituyen por una suma de partidas) y §10.8.
  - `docs/GLOSSARY.md` y `docs/wave4_backlog/sociedades.json` (contrato de los campos de
    `LisExpenseItem` y de `net_turnover_amount`).

## 1. El hueco que cierra

La revisión aceptó las tres correcciones de la PR #61 —dudas `alta` restauradas, evidencia del Oracle
declarada como pendiente de reposición y módulo sin tocar— y señaló el hueco que queda: el fichero
del Coder describe **lo que el módulo calcula** con un gasto negativo o con una cifra de negocios
negativa, pero no fija **qué hechos tiene que acreditar el llamador** para que la base sea
determinista. Sin esa delimitación, un consumidor puede leer

- los casos de la clase `negative_money` (§6) como «el módulo acepta gastos negativos»,
- el caso de la cifra de negocios negativa (§3) como «el techo del 1 por 100 está decidido» y
- `deductible_expenses` como «gasto deducible en la base imponible»,

y las tres lecturas son falsas. Las tres nacen del mismo malentendido: confundir «el `scope` no
excluye este gasto» con «este gasto entra en la base del art. 10».

## 2. Decisión

Se fija el contrato del consumidor en cuatro hechos, en §9 del fichero de pruebas del Coder, y los
casos que ya existían se declaran límite en lugar de contrato:

1. **Gasto devengado positivo** (`expense_amount` ≥ `$0`). Un importe negativo no es un gasto del
   período: es una reversión o un ingreso, y su integración la gobierna el art. 11.5, cuyo contrato
   está bloqueado en `W4-IS-11`. Los casos de §6 conservan la clase de entrada `negative_money` como
   límite declarado —el suelo de `$0` al deducir y el signo conservado en la partida no deducible
   mantienen la suma de las dos salidas igual al importe entregado—, sin acreditar su calificación.
2. **Cifra de negocios no negativa** (`net_turnover_amount` ≥ `$0`). Con cifra negativa el techo del
   1 por 100 no tiene lectura única (ADR 039 §2) y el caso se queda como duda `alta` con
   `needs_adr`, aseverando solo la suma de las dos salidas y no el reparto.
3. **Sin reversión**: ninguna entrada de `FairValueDecreases` con importe negativo. La disminución
   del art. 15.l) se modela solo en su orilla positiva, hasta el incremento previo integrado en la
   base (ADR 028 §7.2); la reversión del art. 11.5 y el reparto entre la parte deducida en origen y
   la no deducida son de `W4-IS-11` (ADR 039 §1 y §3).
4. **«No excluido por el art. 15» ≠ «deducible en la base imponible»**. `deductible_expenses` es el
   importe que el art. 15 no excluye. La deducibilidad exige además el art. 11.3.1.º (inscripción
   contable, `LisAccountingImputation`, `W4-IS-07`), la calificación estatutaria y el límite de la
   LSC (`W4-LSC-05` y `W4-LSC-06`) y la correlación con los ingresos cuando el llamador no la aporte
   como hecho. Nada de eso se asevera en este ticket.

## 3. Por qué no se cambia el módulo

La alternativa natural —una salida de estado que declarara el defecto, como la de `W4-IS-05`
(ADR 055)— se descarta aquí por tres motivos, y los tres son de este ticket:

1. **No hay defecto que declarar, sino hechos que el llamador no entrega.** `LisNonDeductibleExpenses`
   no tiene un campo de importe agregado que dependa de la validez de la lista (a diferencia del saldo
   por ejercicio de `W4-IS-05`): aplica el art. 15 partida a partida y sus dos salidas suman siempre lo
   entregado. Un estado «el importe es incoherente» no cambiaría ninguna cifra; solo repetiría en la
   metadata lo que el contrato del campo ya dice.
2. **Cambiar la metadata abriría una recongelación que la revisión no pide.** Añadir una salida al
   `scope` obliga al Planner a recongelar el bloque de `W4-IS-03` y a un Oracle nuevo para los casos
   que hoy fijan `deductible_expenses` y `non_deductible_expenses`. La revisión dice expresamente «no
   usar rama para cerrar todo IS03».
3. **El reparto y la reversión no son de este ticket.** Lo que falta del dominio (art. 11.5, reversión
   del valor razonable, INCN negativa) está bloqueado en `W4-IS-11` y arbitrado en ADR 039; duplicar
   aquí su estado crearía dos contratos del mismo hecho.

## 4. Consecuencias

- La duda `alta`/`needs_adr` del techo del 1 por 100 con INCN negativa (ADR 039 §2) sigue abierta y
  **es la que mantiene la puerta de cierres en rojo**: `collect_reports.py --strict` devuelve rc=1.
  No se baja ninguna severidad ni se cierra ninguna duda para poner la puerta en verde.
- La evidencia de la reversión que la PR #47 borró sigue viviendo solo en la rama del Oracle
  `review-fix/is03-oracle-r2-20261215`, no fusionada. Reponerla en `main` es paso del Oracle y del
  Planner, y así queda declarado en el cierre en lugar de afirmar que ya está.
- `W4-IS-03` sigue en `pendiente` en `docs/COVERAGE.md`. No se toca la cobertura ni se declara nada
  validado ante la AEAT.
- El consumidor que componga el actor sociedad tiene ahora, en el propio fichero de pruebas, la lista
  de hechos que debe traer acreditados antes de llamar al `scope`. No se toca la ruta vertical
  (`engine/`) ni la documentación de interfaz de `W4-IS-07`: el reparto de responsabilidades no cambia.

## 5. Lo que este ADR no decide

- No fija el reparto de la reversión del art. 11.5, ni el techo del 1 por 100 con INCN negativa, ni
  la calificación de la retribución del administrador (ADR 020 §7).
- No añade estados ni validaciones al módulo, ni enmienda su `catala-metadata` congelada.
- No reclasifica gastos: la clase del art. 15 sigue siendo un hecho del llamador (decisión 1 del
  módulo).
- No asevera la base imponible del período: esa cifra es de `Lis_taxable_base` con su propia
  certificación de correcciones completas (ADR 038 §13 bis y §17.2).

## 6. Evidencia

La rama de la PR #61, sobre `main` `0bc9e916`. Los comandos y sus resultados van en el cuerpo de la PR
y en `docs/ticket_reports/W4-IS-03__coder.json` (`checks_run`).
