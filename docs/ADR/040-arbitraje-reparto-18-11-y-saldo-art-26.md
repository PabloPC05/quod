# ADR-040: Arbitraje de las lecturas abiertas de la Oleada 4B — el reparto del art. 18.11 y el saldo por ejercicio del art. 26

- **Fecha:** 2026-12-15
- **Estado:** Aceptado para esta entrega, con revisión personal pendiente. Fija el reparto del art. 18.11
  —que la nota de redondeo congelada del ticket ya mandaba— y el del saldo de bases negativas del art. 26
  (el 70 por ciento compuesto en `decimal` y el saldo del ejercicio por resta exacta). No arbitra la
  reversión de la letra l) del art. 15 ni el contrato del art. 11.5: eso se queda donde lo dejó
  `docs/ADR/039-propuesta-techo-y-reversion.md`, que se conserva como **propuesta** y con `W4-IS-11`
  bloqueado.
- **Ámbito:** LIS 27/2014 arts. 18.11 y 26.1 a 26.5, en los módulos
  `src/lis/2026/lis_related_party_transactions.catala_en.md` (`W4-IS-04`) y
  `src/lis/2026/lis_loss_offset.catala_en.md` (`W4-IS-05`). No toca la interfaz congelada de ninguno de los
  dos tickets: mismos `input`, `internal` y `output`, con los mismos tipos.
- **Fuentes:**
  - LIS (`legalize-es`), fijada en `sources/MANIFEST.json` como `LIS_27_2014`:
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, BOE-A-2014-12328, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`. Art. 18.11 en `:349`; art. 26.1 a 26.5 en `:1480`-`:1508`.
  - `docs/wave4_backlog/sociedades.json`: la `catala-metadata` congelada de `W4-IS-04` (huella
    `206f9c2e…`), la de `W4-IS-05` (huella `203586b7…`) y sus `rounding_notes`, que son el contrato que
    esta entrega aplica. Las `notes` del Planner fijan el alcance del art. 26.3 y la forma del saldo.
  - `docs/ADR/003-convenciones-de-modelado.md` §3.a, §3.b, §3.c.2, §3.d.1 y §4.1; `docs/ADR/023` §2;
    `docs/ADR/025` §2.1 a §2.5 y §2.7; `docs/ADR/028` §0.2 y §7.2; `docs/ADR/039` §0 a §3.
  - Cierres del Auditor de `W4-IS-04` y `W4-IS-05` (`docs/ticket_reports/W4-IS-04__auditor.json`,
    `docs/ticket_reports/W4-IS-05__auditor.json`), que son la duda que este ADR cierra.

## 1. Art. 18.11 — la diferencia se parte en dos tramos que la suman

**El hecho.** El precepto dice que, cuando el valor convenido difiere del de mercado, «la diferencia entre
ambos valores tendrá … el tratamiento fiscal que corresponda a la naturaleza de las rentas puestas de
manifiesto»: la letra a) llama «participación en beneficios para el socio» a «la parte de la misma que se
corresponda con el porcentaje de participación en la entidad» y «utilidad percibida» a la que no se
corresponde. Son dos partes **complementarias de una sola diferencia**, y el texto no dice cuál absorbe el
céntimo.

**La decisión.** La parte proporcional es `diferencia × porcentaje`, un solo producto sobre `money` —un solo
redondeo, ADR 003 §3.d.1— y el resto es una **resta exacta**:

```
partner_profit_distribution_amount = diferencia_a_favor_del_socio × porcentaje    # un producto, un redondeo
partner_income_amount              = diferencia_a_favor_del_socio − partner_profit_distribution_amount
```

Con `$0.03` de diferencia al 50 por ciento el reparto es `$0.02` de participación en beneficios y `$0.01`
de utilidad percibida: los dos tramos suman los `$0.03`. Dos productos independientes daban `$0.02` y
`$0.02`, es decir `$0.04`, un céntimo más que la diferencia repartida; es el defecto que abre el cierre del
Auditor de `W4-IS-04`.

**Fundamento.** No es una lectura nueva: la `rounding_note` congelada del ticket ya la escribía —«la parte
que corresponde al porcentaje de participación es `diferencia × porcentaje` (un producto sobre `money`) y el
resto es una resta exacta, de modo que los dos tramos suman la diferencia sin redondeo adicional»— y el
módulo no la aplicaba. Es el mismo reparto aditivo que usa `Lis_non_deductible_expenses` (`W4-IS-03`) entre
la parte deducible y la no deducible, y el que ADR 003 §3.d.1 pide para toda magnitud compuesta: un solo
redondeo por operación y las partes complementarias por diferencia.

**La rama de la entidad (letra b) no cambia.** El tramo que se publica —la liberalidad para el socio— se
sigue componiendo con un solo producto, `diferencia_a_favor_de_la_entidad × (100% − porcentaje)`, porque su
complemento —la «aportación del socio o partícipe a los fondos propios»— **no se publica** y no hay ninguna
suma que cerrar. Si en el futuro se publicara, se obtendría también por resta.

**Consecuencias.** Cuatro casos nuevos en la prueba separada del fichero del Coder (§13: `$0.03` al 50 por
ciento, `$0.03` al 25 por ciento, `$0.01` al 50 por ciento y `$1.00` al 33 por ciento). Ningún caso de los
ficheros existentes cambia de valor: todos usan importes donde el producto es exacto. No hay cambio de
interfaz, así que no se relanza el Oracle.

## 2. Art. 26 — el 70 por ciento en `decimal` y el saldo del ejercicio por resta exacta

### 2.1. El 70 por ciento se compone en `decimal`

**El hecho.** La nota 4 del módulo decía que el producto se hacía en `decimal` con una sola conversión, y el
código calculaba `(base sujeta) * 70%`, es decir `money * decimal`, que es justo lo que la `rounding_note`
congelada prohíbe («no con `money * decimal` (ADR 003 §3.a)»).

**La decisión.** `seventy_percent_limit = $1.00 * (70% * (decimal de la base sujeta))`. La resta previa
—base previa menos quita, acotada en `$0`— es exacta, el producto se compone en `decimal` y se convierte a
`money` una sola vez. **Ningún importe cambia**: el redondeo es el mismo y la frontera de
`$1,428,571.44` de base (`70 por ciento = $1,000,000.01`) ya estaba asertada. Lo que cambia es que el
código cumple la nota que el ticket congeló, que es el defecto de severidad baja del Auditor.

### 2.2. El saldo del ejercicio no se redondea: se resta

**El hecho.** `pending_negative_bases` es, por contrato, el «saldo pendiente de compensación por ejercicio de
generación»: la unidad de la magnitud es el ejercicio, no la entrada de la lista. El módulo repartía el
saldo de cada ejercicio a prorrata del importe de cada elemento, con un producto y un redondeo **por
elemento**: con `[$1.00; $1.00; $1.00]` del mismo ejercicio y `$1.00` compensado devolvía `$0.67` por
elemento —`$2.01`— cuando el saldo del ejercicio es `$2.00`, y con base previa de `$2.00` devolvía `$0.33`
por elemento —`$0.99`— contra `$1.00`. La nota de redondeo congelada dice que el reparto «opera sobre
`money` y solo suma y resta: no añade redondeos».

**La decisión.**

1. **Un elemento por ejercicio es el contrato.** Con una sola entrada del ejercicio, el saldo es
   `pendiente − compensado del ejercicio`, una **resta exacta sobre `money`**, sin producto ni división y sin
   ningún redondeo. Es el caso normal del contribuyente —una base negativa por ejercicio— y el único que la
   magnitud del art. 26.5 mide.
2. **Varias entradas del mismo ejercicio quedan fuera de ese contrato y conservan la prorrata.** Si el
   llamador entrega dos o más entradas del mismo `generation_tax_year`, el importe del año se reparte a
   prorrata: el total del ejercicio se conserva y cada elemento puede desviarse **como máximo un céntimo**.
3. **El residuo de un céntimo no se reparte porque no se puede repartir.** Con entradas iguales —tres bases
   de `$0.01` del mismo ejercicio y `$0.01` compensado— el saldo del ejercicio son `$0.02` y ningún reparto
   **simétrico** en céntimos enteros da `$0.02`: dos de las tres entradas tendrían que recibir un céntimo y
   la tercera ninguno, y el lenguaje no expone la posición de un elemento en la lista (`map each … among …`
   no lleva índice, y `AGENTS.md` §1.2 prohíbe inventar un orden que la entrada no lleva). La Ley tampoco
   reparte céntimos entre dos bases negativas del mismo ejercicio. Por eso el reparto simétrico deja el
   residuo y se declara como límite: no se asevera ningún caso con él y **no se convierte en una cifra**.

**Fundamento.** ADR 025 §2.4 fija una entrada por elemento, en el orden de entrada, con el saldo acotado en
`$0.00`, y que el importe compensado se descuente **una sola vez** por ejercicio (§2.4.3). Esta entrega
respeta las tres cosas y añade lo que §2.4 no fijaba: la forma del cálculo. El saldo de un ejercicio con una
sola entrada es su saldo exacto; con varias, el total del ejercicio es el correcto y el reparto interno es
el único que no depende de una posición que la entrada no lleva.

**Consecuencias.** Tres casos nuevos en la prueba separada del fichero del Coder (§8): saldo con céntimos de
un ejercicio de una sola entrada (`$10.00` con `$3.33` compensados → `$6.67`), frontera de `$0`
(`$0.03 − $0.01 = $0.02`) y dos entradas del mismo ejercicio cuyo total se conserva al céntimo. Ningún caso
existente cambia de valor: los dos que usan dos entradas del mismo ejercicio —`$400,000.00` y
`$400,000.00`— tienen un producto exacto y siguen dando `$200,000.00` cada uno. No hay cambio de interfaz.

## 3. Lo que este ADR no reabre

- **La reversión de la letra l) del art. 15 y el contrato del art. 11.5.** Se quedan donde están:
  `docs/ADR/039-propuesta-techo-y-reversion.md` se conserva **como propuesta sin arbitrar**, `W4-IS-11`
  sigue bloqueado y sin congelar, y ni el módulo de `W4-IS-03` ni sus pruebas ejercitan un importe negativo
  de `FairValueDecreases`: el reparto de una reversión no se asevera en ningún caso. La rama de la
  coordinación de `W4-IS-07` no se toca.
- **El suelo `$0` del gasto** (ADR 003 §4.1, ADR 023 §2.1, ADR 028 §0.2) y la retirada de los ocho suelos de
  `W4-IS-03`, que es la decisión §0 de ADR 039 y no se reabre.
- **El contrato de `W4-IS-07`.** No se propone ni se recongela: `Lis_taxable_base` sigue como está en
  `origin/main`.
- **El reparto de la letra i) del art. 15** (ADR 028 §7.1) y el techo del 1 por ciento (ADR 028 §7.3).
- **Las lecturas del art. 26 ya arbitradas** por ADR 025 §2.1 a §2.5: el recorte por la base previa, los dos
  tramos de la quita, el alcance del art. 26.3 y el significado de `offset_limit_applies`.

## 4. La recongelación de ADR 025 sigue pendiente, y aquí se bloquea el supuesto

ADR 025 §Consecuencias 1 ordena recongelar `W4-IS-04` y `W4-IS-05` con huellas nuevas
(`637171cf…` y `9c9f53f8…`, y `ff91ea38…` para la unión de los ocho). **Esa recongelación no está aplicada y
este ADR no la inventa**: el texto congelado que produjo esas huellas no está en el repositorio, así que
reproducirlas exigiría adivinar la redacción del Planner. Las huellas declaradas en
`docs/wave4_backlog/sociedades.json` siguen siendo coherentes con su propio texto —que es lo que valida
`check_repo.py`— y los módulos siguen reproduciendo la metadata congelada sin cambios. Queda como paso del
Planner, con su huella real, no como una cifra inventada por el Coder.

## 5. Evidencia y límites de esta entrega

- `clerk typecheck` global en verde (Catala 1.3.2, sin Lean).
- Los cuatro ficheros de prueba de esta entrega —Coder y Oracle de `W4-IS-03`, Coder de `W4-IS-04` y Coder
  de `W4-IS-05`— en verde en los tres backends, con los casos nuevos de §1 y §2.
- `python3 scripts/check_repo.py`, `check_boundaries.py`, `check_contracts.py` y `check_legal_text.py` sobre
  los módulos tocados en verde.
- **Nada queda validado AEAT**: los tres tickets siguen en `pendiente` en `docs/COVERAGE.md` y no hay
  contraste con el Manual Práctico ni con Renta WEB.
- **No hay Oracle nuevo**: ninguna de las dos correcciones cambia la interfaz congelada, así que los ficheros
  del Oracle siguen valiendo. Si una revisión posterior cambia la forma de una salida, hará falta un Oracle
  ciego nuevo y esta entrega no lo sustituye.
