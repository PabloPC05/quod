# ADR-039: **Propuesta** — el techo del 1 por 100 y la reversión de la letra l) del art. 15

- **Fecha:** 2026-12-15
- **Numeración:** este documento se numeró **038** en la primera redacción del 2026-12-15 y pasa a
  **039**; el **038 queda reservado** al recongelado de `W4-IS-07` (`docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md`,
  PR #20). El cambio es de número y de título, no de contenido: las dos lecturas abiertas y sus
  importes son los mismos. Las referencias del módulo, de los tests y de los cierres se actualizan a
  `039` en el mismo cambio.
- **Estado:** **Propuesta, sin arbitrar.** Este documento **no decide**: deja por escrito las dos
  lecturas que el texto fijado no cierra, la que el módulo implementa hoy y la que se recomienda, para
  que el orquestador (revisión personal de ChatGPT) arbitre antes de fusionar la rama
  `review-fix/is03-fix-r2-20261215` y antes de mover `W4-IS-03` de `pendiente` en `docs/COVERAGE.md`.
  Mientras no haya arbitraje, el cálculo afectado **no se declara validado** y el cierre del Coder
  registra la duda con `needs_adr: true`.
- **Ámbito:** LIS art. 15.e), párrafo tercero (límite del 1 por 100 del importe neto de la cifra de
  negocios) y art. 15.l) (disminuciones de valor por valor razonable), en el módulo
  `src/lis/2026/lis_non_deductible_expenses.catala_en.md` del ticket `W4-IS-03`. Solo esos dos puntos.
  No se reabre la interfaz congelada, ni el reparto de la letra i) (ADR 028 §7.1), ni el umbral del
  millón, ni el redondeo único del límite (ADR 028 §7.3), ni el suelo del gasto, que ya está decidido
  (§0).
- **Fuentes:**
  - LIS (`legalize-es`), fijada en `sources/MANIFEST.json` como `LIS_27_2014`:
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, BOE-A-2014-12328, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`. Art. 15 en `:668`; letra e) en `:680`, su párrafo
    segundo —las cinco exclusiones— en `:684`, el párrafo tercero —«serán deducibles con el límite del
    1 por ciento del importe neto de la cifra de negocios del período impositivo»— en `:688` y el
    párrafo cuarto en `:690`; letra i) en `:698`-`:706`; letra l) en `:716`. Art. 10.3 en `:396`; art.
    11.5 en `:422`.
  - `docs/wave4_backlog/sociedades.json`, ticket `W4-IS-03`: `boundary_thresholds` (`$0`,
    `$1,000,000.00`, `1 %`), `edge_classes` (`empty_and_singleton_list`, `negative_money`, con
    `edge_classes_strict: true`), `rounding_notes` y la `catala_metadata` congelada, huella
    `f936598d7af2e7cf15611dca89021ebcf9b2f98f1c73c232b9e8759b2ab36968`.
  - `docs/ADR/003-convenciones-de-modelado.md` §4.1 («solo se acota a `$0` donde la ley lo dice», la
    regla de las deducciones limitada a la deducción **en cuota**, y la conservación del signo fuera de
    esos casos).
  - `docs/ADR/023-dudas-oracle-sociedades.md` §2.1, §2.2 y §2.3 (el reparto del art. 14 conserva el
    signo; el art. 11.5 necesita ver la reversión con su signo para no integrarla).
  - `docs/ADR/028-arbitraje-ss-pf-is.md` §0.2 (tabla del suelo `$0`), §7.2 (la letra l) deduce hasta el
    importe integrado, con la fórmula `min(mayor(0, disminución), mayor(0, incremento previo))`) y §7.3
    (el límite del 1 por 100 en `money`, sin divergencia de redondeo).

## 0. Lo que ya está decidido y esta propuesta no reabre

El suelo `$0` no alcanza a un gasto de la base ni a sus componentes: solo a la deducción **en cuota** y a
cada sumando suyo, y a los importes con cláusula de no negatividad propia (ADR 003 §4.1, ADR 023 §2.1,
ADR 028 §0.2). Con ese criterio, la revisión r2 retira los ocho suelos que el módulo aplicaba al gasto
(`:288`, `:293`, `:310`, `:314`, `:318`, `:322`, `:332` y `:364`) y conserva los dos que no son del gasto:
el del techo del 1 por 100 y el del `prior_increase_in_taxable_base` que fija ADR 028 §7.2. Lo único que
queda por arbitrar es qué significan esos dos suelos en los casos que el texto no contempla.

## 1. Abierto — el signo de una reversión en la letra l)

**El hecho.** La letra l) regula «las disminuciones de valor originadas por aplicación del criterio del
valor razonable […] que se imputen en la cuenta de pérdidas y ganancias» (`:716`). Una anotación de signo
contrario —un incremento de valor que revierte la disminución anterior— no es una «disminución de valor»:
la letra no la contempla. ADR 028 §7.2 fijó la deducción como
`min(mayor(0, disminución), mayor(0, incremento previo))` pensando en una disminución positiva, y su
`mayor(0, …)` se lee como «el importe de la disminución», no como un suelo que se aplique al importe del
gasto (ADR 028 §0.2 no admite ese suelo sobre un gasto).

**Las dos lecturas en liza.**

| | Fórmula del módulo | Reversión de 500,00 con 200,00 integrados antes |
| :--- | :--- | :--- |
| **A (implementada)** | `min(importe, mayor(0, incremento previo))` | `-500,00` deducible / `0,00` no deducible |
| **B (acotar en valor absoluto)** | `signo(importe) × min(abs(importe), mayor(0, incremento previo))` | `-200,00` deducible / `-300,00` no deducible |

**Por qué no se cierra sin arbitraje.** Las dos conservan la suma (deducible + no deducible = importe
entregado), pero reparten distinto y el reparto es el que el llamador usa para ajustar la base. El art.
11.5 («No se integrará en la base imponible la reversión de gastos que no hayan sido fiscalmente
deducibles», `:422`) favorece **B** siempre que la disminución original no fuera deducible, y la
interfaz congelada no lleva el dato de cuánto se dedujo en el período anterior: solo lleva
`prior_increase_in_taxable_base`, que es el incremento previo y no el importe que en su día resultó
deducible. **A** es la lectura que no necesita ese dato y que conserva el signo del importe; **B** es la
que respeta el art. 11.5 cuando el dato existiera.

**Estado en la rama.** El módulo implementa **A** y los tests **solo aseveran la conservación**
(`Test_W4IS03_Coder_Reversion_Disminucion_Valor_Solo_Conservacion`), no el reparto: la aserción del
reparto queda bloqueada hasta el arbitraje.

**Recomendación del que propone.** A mientras la interfaz no transporte el importe deducido en el período
anterior, porque es la única que no inventa un dato; si el Integrador decide ampliar el contrato con un
`deducted_decrease_in_previous_period`, entonces B es la lectura correcta y la letra deja de perder el
art. 11.5.

## 2. Abierto — el techo del 1 por 100 con una cifra de negocios negativa

**El hecho.** El párrafo tercero de la letra e) limita la deducción de las atenciones a clientes o
proveedores al «1 por ciento del importe neto de la cifra de negocios del período impositivo» (`:688`).
El importe neto de la cifra de negocios se determina con los apartados 2 y 3 del art. 101 y puede ser
negativo; el ticket declara `negative_money` entre sus clases de entrada. El 1 por 100 de un importe
negativo es negativo, y el precepto no dice qué es un límite negativo.

**Las tres lecturas posibles.**

| | Lectura | Atención de 500,00 con cifra de negocios de −50.000,00 |
| :--- | :--- | :--- |
| **A (implementada)** | el techo se acota en `$0` y no hay atención deducible | `0,00` deducible / `500,00` no deducible |
| **B** | el techo se arrastra con su signo | `-500,00` deducible / `1.000,00` no deducible: una minoración **mayor** que el gasto |
| **C** | sin cifra de negocios positiva no hay límite y la atención es deducible entera | `500,00` deducible / `0,00` no deducible |

**Por qué no se cierra sin arbitraje.** Ninguna de las tres tiene cita: ADR 003 §4.1 manda acotar solo
donde la ley lo dice y aquí la ley no lo dice. **B** produce un deducible negativo mayor en magnitud que
el gasto —una minoración que excede lo minorado—, que el párrafo no autoriza; **C** deja sin efecto el
límite justo cuando la cifra de negocios no lo sostiene. **A** es la única que mantiene el techo como
techo, y por eso es la implementada, pero es una lectura del módulo y no una cita del precepto.

**Estado en la rama.** El módulo acota **el techo** en `$0` y nunca el gasto (decisión 13 del módulo);
`Test_W4IS03_Coder_Cifra_De_Negocios_Negativa` sella A.

**Recomendación del que propone.** A, por coherencia con que un techo no puede ser negativo. Si el
orquestador prefiere C, el cambio es de una línea y afecta a un solo caso.

## 3. Qué no se ha tocado

- El informe del auditor de `W4-IS-03` en la PR #18 (`docs/ticket_reports/W4-IS-03__auditor.json`) sigue
  **NO-GO**: no se ha editado, ni se ha convertido en aprobación, ni se ha cerrado la PR. Este ADR no lo
  sustituye.
- Los esperados del Oracle que no dependen de estos dos puntos, y sus casos previos: se conservan. Los dos
  esperados que sellaban el suelo del gasto se corrigen en la rama del Oracle con su razón legal, y el
  histórico queda en `git log` y en el §4.
- `docs/COVERAGE.md`: `W4-IS-03` sigue en `pendiente`. Nada queda validado AEAT.

## 4. Evidencia ejecutada de esta revisión

Se detalla en el cuerpo de la PR de la rama `review-fix/is03-fix-r2-20261215`: los comandos, sus códigos
de salida reales y el resultado del cruce ciego Coder/Oracle con `scripts/cross_check_wave2.py`. Los dos
esperados del Oracle que contradicen ADR 028 §0.2 son
`Test_Oracle_W4IS03_Negative_Entertainment_Keeps_The_Floor` (aserción de `:1387`) y
`Test_Oracle_W4IS03_Severance_Negative_Payment` (aserción de `:1689`), que fijaban `$0.00` deducible para
un importe negativo.
