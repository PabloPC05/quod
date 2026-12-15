# ADR-047: Segunda pasada de LSC sobre remuneración — el art. 249.4 por conceptos con magnitudes validadas (`W4-LSC-05`) y los beneficios líquidos del ejercicio en el art. 218.3 (`W4-LSC-06`)

- **Fecha:** 2026-12-15
- **Estado:** Aceptado como **propuesta de la segunda pasada**, no como cierre. Recoge las dos objeciones de la
  revisión `6356628769` de la PR #49: «validar magnitudes no negativas y que conceptos excluidos no excedan
  devengo» para `W4-LSC-05` y «usa máximo distribuible art273.2 que puede incluir reservas de libre disposición
  en vez de beneficios líquidos del ejercicio art218.3» para `W4-LSC-06`. **Ninguna de las dos filas pasa a
  `auditado`**: la auditoría independiente del contrato recongelado sigue pendiente y se declara así.
- **Ámbito:** LSC (RDL 1/2010) arts. 217, 218.2, 218.3 y 249.3 y 249.4. Enmienda **solo** la congelación de
  `W4-LSC-05` y `W4-LSC-06` en `docs/wave4_backlog/lsc.json`; no toca `W4-LSC-02`, `W4-LSC-08` ni ningún otro
  ticket de la oleada.
- **Fuentes:**
  - LSC fijada en `sources/MANIFEST.json` (`LSC_1_2010`): `BOE-A-2010-10544`, commit
    `71d07b76177e89a689b272407a8a08ec108cd77c`, texto de `sources/lsc_1_2010/2026/BOE-A-2010-10544.md`. Las
    citas se dan por línea: `:2621` («cuyas cantidades o conceptos no estén previstos en ese contrato»),
    `:2623` («El contrato deberá ser conforme con la política de retribuciones aprobada, en su caso, por la
    junta general») y el art. 218.3 transcrito en el §1 del módulo.
  - `docs/ADR/003-convenciones-de-modelado.md` §3 (redondeo único), §4.1 (dónde recae un suelo `$0`) y §4.4
    (datos fuera de dominio del llamador).
  - `docs/ADR/020-dudas-planner-lsc.md` §7 y §9 (qué es hecho del llamador y qué cálculo), y
    `docs/ADR/030-arbitraje-lsc.md` §5.2 y §5.3 (contrato del consejero ejecutivo y doble detracción).
  - `docs/ADR/045-remuneracion-ejecutiva-por-conceptos-art249-4.md` (rama de la PR #49): se adopta su lectura
    por conceptos y se corrige en lo que la revisión rechaza.
  - `docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §17.2: forma de una salida discriminada cuando una
    cifra suelta se leería como base validada.

## 1. `W4-LSC-05`: la retribución ejecutiva se mide por conceptos y las magnitudes se validan

La lectura por conceptos de la PR #49 se mantiene: el art. 249.4 prohíbe percibir «retribución alguna por el
desempeño de funciones ejecutivas cuyas cantidades o conceptos no estén previstos en ese contrato», y el relativo
«cuyas» limita la prohibición a la retribución afectada. El contrato del `scope` recibe, por tanto, el devengado y
el importe de los conceptos no previstos, y lo percibible es lo devengado por los conceptos previstos dentro de la
cuantía contractual.

Lo que cambia es que **las magnitudes se validan antes de repartir**:

| Entrada | Validación | Efecto |
| :--- | :--- | :--- |
| `executive_functions_remuneration` | no negativa | se acota en `$0.00` (`accrued_executive_remuneration`) |
| `unforeseeable_concepts_remuneration` | no negativa y ≤ lo devengado | se acota en `[0, devengado]` antes de restar |
| `amount_provided_in_contract` | no negativa | se acota en `$0.00` |

Con la entrega anterior, un devengo de `-$2.000,00` se publicaba con su signo y la resta de un importe no previsto
mayor que el devengado producía una retribución percibible mayor que lo devengado. Las dos cosas son datos fuera
de dominio del llamador (ADR 003 §4.4), no supuestos regulados, y el suelo `$0` recae donde el precepto no admite
minoración (ADR 003 §4.1): una parte no excede el todo.

La validación **no sustituye** a los hechos que el precepto exige acreditar: la aprobación previa del consejo
(`contract_approved_by_the_board`, art. 249.3) y la conformidad del contrato con la política de retribuciones
(`contract_conforms_to_remuneration_policy`, art. 249.4, párrafo último) entran como hechos del llamador, y sin
los dos lo percibible es `$0.00`. Que la conformidad con la política tenga esa consecuencia es una lectura del
párrafo último —«deberá ser conforme»— y se registra como duda de severidad baja, no como texto literal.

## 2. `W4-LSC-06`: la base del art. 218.3 es el beneficio del ejercicio, no el máximo distribuible

El art. 218.2 y el 218.3 detraen la participación de bases distintas, y la entrega anterior las confundía:

- **Art. 218.2 (sociedad de responsabilidad limitada).** «los beneficios repartibles entre los socios», que es el
  máximo distribuible del art. 273.2. Se mantiene `distributable_profit` como base.
- **Art. 218.3 (sociedad anónima).** «los beneficios líquidos», una vez cubiertas las atenciones de la reserva
  legal y de la estatutaria y reconocido el dividendo preferente. Esa base **no es** el máximo distribuible del
  art. 273.2: el 273.2 mide lo que la junta puede repartir e incluye las reservas de libre disposición y el
  remanente de ejercicios anteriores. Usarlo como base de la participación del consejero permite retribuir con
  cargo a reservas un ejercicio que no ha generado beneficio, que es exactamente lo que la revisión señala.

Contrato recongelado: se añade `profit_for_the_year` —los beneficios líquidos del ejercicio, es decir, el
resultado después de impuestos **antes** de la dotación de la reserva legal, de la atención de la estatutaria y del
dividendo preferente— y la rama de la anónima pasa a

```catala
profit_available_for_sharing
  = profit_for_the_year - legal_reserve_endowment - statutory_reserve_endowment - priority_dividend_amount
```

Tres consecuencias que el ADR fija por escrito:

1. **No hay doble resta.** `profit_for_the_year` llega antes de las dotaciones, así que restar la de la reserva
   legal es la única detracción de esa cifra. La entrega anterior la restaba de un importe que ya venía neto.
2. **Caso de beneficio cero con reservas positivas.** `Test_Profit_Sharing_Zero_Year_Profit_With_Free_Reserves`
   (y su gemelo del Oracle): ejercicio en `$0,00`, `$200.000,00` de máximo distribuible por reservas de libre
   disposición, dividendo preferente de `$4.000,00`. La participación es `$0,00`, no `$20.000,00`. Es el caso que
   distingue las dos bases y el que la revisión pide.
3. **El suelo `$0` sigue recayendo sobre la detracción**, no sobre el remanente (ADR 030 §6.3): el remanente
   negativo por las atenciones se publica con su signo y la participación se acota en `$0.00`.

## 3. Recongelación

- `W4-LSC-05`: huella `catala_metadata` → `66ebdbdca46af2be…`; `W4-LSC-06` → `eef82c709b1f7c4d…`.
- Unión de `planner_freeze` del fragmento: `46615805a2c091e4…2545e` → `33d0313e22eecdcd…`;
  `frozen_at: 2026-12-15`.
- `produces` no cambia en ninguno de los dos tickets: `W4-LSC-05` sigue publicando
  `payable_executive_remuneration` y `non_contractual_remuneration` en `money`, y `W4-LSC-06` añade una entrada,
  no una salida. `consumes` tampoco: ningún otro ticket declara esas salidas.
- `docs/SYMBOLS_INDEX.md` se regenera con `scripts/generate_symbol_index.py`.

## 4. Evidencia histórica que se conserva

- **Los esperados del Oracle de `W4-LSC-06` se conservan**: cada caso de la anónima mantiene su importe y solo
  gana la entrada `profit_for_the_year` con el mismo valor que ya declaraba como `distributable_profit`, de modo
  que ninguna cifra esperada cambia por la recongelación. Los dos casos nuevos son adiciones (beneficio cero con
  reservas y el caso gemelo del Oracle).
- **Un esperado de `W4-LSC-05` cambia y se declara**: `Test_Art249_4_Devengado_Negativo_Fuera_De_Dominio` (y su
  gemelo del Oracle) esperaba `-$2.000,00` y ahora espera `$0,00` en las dos salidas, porque publicar el signo era
  justamente lo que la revisión rechaza. No hay ningún otro cambio de valor: los 126 casos de los cuatro ficheros
  de los dos tickets pasan con los esperados anteriores más los cuatro casos nuevos del Coder.
- **Los cierres de Coder y Oracle anteriores no se reescriben**: describen el contrato viejo y quedan como
  registro de otro rol. El contrato que los supera está en este ADR y en la prosa de los dos módulos.

## 5. Por qué ninguna de las dos filas es `auditado`

La revisión pide «auditoría independiente nueva del contrato, no aprobar por 122/122 solamente». Este ADR no
firma esa auditoría: lo escribe el mismo agente que cambia el contrato y del mismo diff no puede salir un juicio
independiente. Las dos filas de `docs/COVERAGE.md` siguen `pendiente`, y lo que falta está escrito: un Auditor con
el diff y `sources/` delante, sin el razonamiento del Coder, y el cruce de las expectativas ciegas del contrato
nuevo. **Tampoco hay `validado_aeat`**: estos preceptos no tienen casilla del Manual Práctico ni contraste con
Renta WEB.

## 6. Límites y dudas

1. **`W4-LSC-06`, duda `media`, sin ADR todavía.** El art. 218.2 habla de «los beneficios repartibles entre los
   socios» y aquí se leen como el máximo distribuible del art. 273.2, que incluye reservas de libre disposición.
   Es la lectura que el fragmento congelado trae para la limitada y no la cambia este ADR; si el Planner entiende
   que también en la limitada la base es el beneficio del ejercicio, hace falta recongelar el ticket y abrir el
   ADR correspondiente. Mientras no se decida, la fila no se audita.
2. **`W4-LSC-05`, duda `baja`.** Que la no conformidad con la política de retribuciones deje lo percibible en
   `$0.00` es una lectura del párrafo último del art. 249.4, no una consecuencia que el texto imponga con esas
   palabras. Se mantiene la lectura de la PR #49 y se registra.
3. **`W4-LSC-05`, duda `baja`.** La validación acota en `$0` y en el devengado; no distingue en una salida propia
   el dato fuera de dominio. Añadir un estado explícito exigiría cambiar dos salidas `money` a opcionales y
   reescribir los 49 casos del módulo; queda como propuesta para una recongelación posterior.
4. **Fuera de este ADR:** `W4-LSC-02` (techo de la reserva legal), `W4-LSC-08` (los tres mil euros), la rama
   `fix/lsc-segunda-pasada-20261215`, el pool compartido, la cola, el plan, billing y las protecciones.
