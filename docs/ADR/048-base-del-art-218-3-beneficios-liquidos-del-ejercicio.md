# ADR-048: La base del art. 218.3 es el beneficio líquido del ejercicio, no el máximo distribuible (`W4-LSC-06`)

- **Fecha:** 2026-12-15
- **Estado:** Aceptado como **propuesta de la segunda pasada**, no como cierre. Recoge la objeción de la
  revisión `6356628769` de la PR #49 —«usa máximo distribuible art273.2 que puede incluir reservas de libre
  disposición en vez de beneficios líquidos del ejercicio art218.3»— y la mantiene separada de `W4-LSC-05`,
  que se corrige en su propia rama y con su propio ADR. **`W4-LSC-06` no pasa a `auditado`**: la auditoría
  independiente del contrato recongelado sigue pendiente y se declara así.
- **Ámbito:** LSC (RDL 1/2010), arts. 218.2 y 218.3 y 219. Enmienda la congelación de `W4-LSC-06` en
  `docs/wave4_backlog/lsc.json`. La rama consolida además `W4-LSC-05` con su propio `ADR 049`: son dos
  recongelaciones independientes y esta no decide nada del art. 249.4.
- **Fuentes:**
  - LSC fijada en `sources/MANIFEST.json` (`LSC_1_2010`): `BOE-A-2010-10544`, commit
    `71d07b76177e89a689b272407a8a08ec108cd77c`, texto de `sources/lsc_1_2010/2026/BOE-A-2010-10544.md`. El
    art. 218.2 y el 218.3 se transcriben literales en el §1 del módulo.
  - `docs/ADR/003-convenciones-de-modelado.md` §3 (redondeo único) y §4.1 (dónde recae un suelo `$0`).
  - `docs/ADR/020-dudas-planner-lsc.md` §7 (qué es hecho del llamador y qué cálculo) y
    `docs/ADR/030-arbitraje-lsc.md` §6.2 y §6.3 (exceso del art. 219 y suelo `$0` de la cadena del art. 218.3).

## 1. Las dos bases del art. 218 no son la misma

El art. 218.2 y el art. 218.3 detraen la participación de bases distintas, y la entrega anterior las confundía:

- **Art. 218.2 (sociedad de responsabilidad limitada).** «los beneficios repartibles entre los socios», que es
  el máximo distribuible del art. 273.2. Se mantiene `distributable_profit` como base.
- **Art. 218.3 (sociedad anónima).** «los beneficios líquidos», una vez cubiertas las atenciones de la reserva
  legal y de la estatutaria y reconocido el dividendo preferente. Esa base **no es** el máximo distribuible del
  art. 273.2: el 273.2 mide lo que la junta puede repartir e incluye las reservas de libre disposición y el
  remanente de ejercicios anteriores. Usarlo como base de la participación del consejero permite retribuir con
  cargo a reservas un ejercicio que no ha generado beneficio.

Contrato recongelado: se añade `profit_for_the_year` —los beneficios líquidos del ejercicio, es decir, el
resultado después de impuestos **antes** de la dotación de la reserva legal, de la atención de la estatutaria y
del dividendo preferente— y la rama de la anónima pasa a

```catala
profit_available_for_sharing
  = profit_for_the_year - legal_reserve_endowment - statutory_reserve_endowment - priority_dividend_amount
```

Tres consecuencias que este ADR fija por escrito:

1. **No hay doble resta.** `profit_for_the_year` llega antes de las dotaciones, así que restar la de la reserva
   legal es la única detracción de esa cifra. La entrega anterior la restaba de un importe que ya venía neto.
2. **Caso de beneficio cero con reservas positivas.** `Test_Profit_Sharing_Zero_Year_Profit_With_Free_Reserves`
   (y su gemelo del Oracle): ejercicio en `$0,00`, `$200.000,00` de máximo distribuible por reservas de libre
   disposición, dividendo preferente de `$4.000,00`. La participación es `$0,00`, no `$20.000,00`. Es el caso que
   distingue las dos bases y el que la revisión pide.
3. **El suelo `$0` sigue recayendo sobre la detracción**, no sobre el remanente (ADR 030 §6.3): el remanente
   negativo por las atenciones se publica con su signo y la participación se acota en `$0.00`.

## 2. Recongelación

- `W4-LSC-06` (`Lsc_profit_sharing_remuneration`): `catala_metadata` →
  `7d4965ebb0ab6c45af6bd6a7801e3aaf092805a7457c29bd7f620cd943828fbd`. Solo se añade la entrada
  `profit_for_the_year content money` y se amplía el comentario de `LscDirectorProfitSharingAmount`; ningún
  otro `input`, `internal`, `output` ni constructor cambia de tipo ni de nombre.
- Unión de `planner_freeze` del fragmento: `46615805a2c091e4…2545e` → `c3d15015e0187d1126390b43d39f13afc1d5ec145f73192b13f1bd2c42d9e3fb`; `frozen_at: 2026-12-15`.
  La unión se recalcula con los bloques nuevos de **los dos** tickets (`W4-LSC-05` y `W4-LSC-06`), porque la
  entrega está consolidada; este ADR solo responde del bloque de `W4-LSC-06`.
- `produces` no cambia: el ticket añade una entrada, no una salida. `consumes` tampoco: ningún otro ticket
  declara las salidas del módulo.
- `docs/SYMBOLS_INDEX.md` se regenera con `scripts/generate_symbol_index.py`.
- `W4-LSC-05` **no** se toca en esta rama: su recongelación (estado de validez y salidas opcionales del
  art. 249.4) va en su propio ADR y su propia PR, de modo que la corrección del art. 218.3 se puede revisar y,
  si procede, integrar sin esperar a la del art. 249.4.

## 3. Evidencia que se conserva

- **Los esperados del Oracle de `W4-LSC-06` se conservan**, pero las dos bases ya no se confunden en los datos
  de los casos: `profit_for_the_year` es el beneficio líquido **antes** de las dotaciones y
  `distributable_profit` queda en ese beneficio menos la dotación de la reserva legal, que es su relación real
  (art. 273.2). Con las dos magnitudes distintas y coherentes, los casos válidos conservan su importe y prueban
  que la base no es el máximo distribuible. Los casos nuevos son adiciones (beneficio cero con reservas de
  libre disposición y su gemelo del Oracle).
- **Los cierres de Coder y Oracle anteriores no se reescriben**: describen el contrato viejo y quedan como
  registro de otro rol. El contrato que los supera está en este ADR y en la prosa del módulo.
- **Los 126 casos de los cuatro ficheros de la segunda pasada** (los dos tickets) siguen pasando en `ocaml`,
  `python` y `c`; en esta rama se ejecutan los dos ficheros de `W4-LSC-06` y el `clerk typecheck` global.

## 4. Por qué la fila no es `auditado`

La revisión pide «auditoría independiente nueva del contrato, no aprobar por 122/122 solamente». Este ADR no
firma esa auditoría: lo escribe el mismo agente que cambia el contrato y del mismo diff no puede salir un juicio
independiente. La fila de `W4-LSC-06` en `docs/COVERAGE.md` sigue `pendiente`, y lo que falta está escrito: un
Auditor con el diff y `sources/` delante, sin el razonamiento del Coder, y el cruce de las expectativas ciegas
del contrato nuevo. **Tampoco hay `validado_aeat`**: estos preceptos no tienen casilla del Manual Práctico ni
contraste con Renta WEB.

## 5. Límites y dudas

1. **Duda `media` del art. 218.2, sin ADR todavía.** El art. 218.2 habla de «los beneficios repartibles entre
   los socios» y aquí se leen como el máximo distribuible del art. 273.2, que incluye reservas de libre
   disposición. Es la lectura que el fragmento congelado trae para la limitada y no la cambia este ADR; si el
   Planner entiende que también en la limitada la base es el beneficio del ejercicio, hace falta recongelar el
   ticket y abrir el ADR correspondiente. Mientras no se decida, la fila no se audita.
2. **`profit_for_the_year` es un dato del llamador.** El módulo no recalcula el resultado del ejercicio ni lee
   la cuenta de pérdidas y ganancias: recibe «los beneficios líquidos» ya determinados, antes de las dotaciones
   y del dividendo preferente. Un importe negativo es un ejercicio con pérdidas y se publica tal cual; el suelo
   `$0` solo alcanza a la participación que se detrae (ADR 030 §6.3).
3. **Fuera de este ADR:** `W4-LSC-05` (art. 249.4), `W4-LSC-02` (techo de la reserva legal), `W4-LSC-08` (los
   tres mil euros), el pool compartido, la cola, el plan, billing y las protecciones.
