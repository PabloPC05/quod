# ADR-078: Arbitraje de `W4-IS-09` a `W4-IS-11` y cierre de las dudas LIS

- **Fecha:** 2026-12-27
- **Estado:** Aceptado por el Integrador, con autorización expresa del propietario del proyecto para arbitrar ADR 038 §12 y ADR 039 §9.
- **Ámbito:** LIS, arts. 10.3, 11.1, 11.3.2.º, 11.4, 11.5 y 15. Cierra D-7 a D-13 y congela los contratos de `W4-IS-09`, `W4-IS-10` y `W4-IS-11`.
- **Fuentes fijadas:** `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, en particular arts. 10.3 (`:394`), 11.1 (`:402`), 11.3.2.º (`:410-412`), 11.4 (`:414-420`), 11.5 (`:422`) y 15.e), i) y l) (`:688`, `:698-706`, `:716`).
- **Fuentes contables y doctrinales:** PGC aprobado por RD 1514/2007, Marco Conceptual §7, NRV 9.ª (método del tipo de interés efectivo) y NRV 14.ª.1 (intereses incorporados al nominal de créditos); consulta vinculante DGT V4088-15, de 21-12-2015, que aplica el efecto financiero conforme al PGC y distingue ese devengo del momento de liquidación/cobro. DGT V1402-16, de 05-04-2016, confirma la aplicación de la regla general del art. 11.1 cuando el ingreso no nace de una contraprestación aplazada.
- **Criterio de este arbitraje:** las conclusiones de cada decisión se incorporan al contrato de Catala. Ninguna duda se cierra por cambiar su severidad, por una suite verde o por una cifra esperada.

## 1. D-7 / O-1 — componente financiero del precio aplazado

**Decisión.** Los intereses explícitos o implícitos derivados del aplazamiento siguen el devengo financiero de los arts. 10.3 y 11.1 LIS y de la normativa contable; no forman parte de la renta comercial diferible del art. 11.4. Las NRV 9.ª y 14.ª del PGC separan la remuneración financiera de la contraprestación comercial y reconocen el interés por el método del tipo de interés efectivo. La consulta DGT V4088-15 confirma que, cuando hay diferencia temporal entre el reconocimiento del ingreso y el flujo monetario, se considera el efecto financiero bajo el PGC; la regla especial de plazos difiere la renta de la operación que origina la contraprestación. La DGT no se invoca como una respuesta literal a todo supuesto de interés contractual: la decisión resulta de la lectura conjunta LIS-PGC indicada.

El llamador entrega separados el componente comercial y el componente financiero. Si la separación no está acreditada, el resultado es `FinancialComponentNotSeparable` y los importes de salida son `Absent`; no se asigna el interés al denominador ni a la renta diferida.

## 2. D-8 / O-2 — importe del crédito sujeto a deterioro

**Decisión.** En el art. 11.4, párrafo cuarto, «importe que no haya sido objeto de integración» se refiere a la renta pendiente de integración. Para determinar qué parte del deterioro de un crédito puede ser deducible, solo se admite la parte del crédito que corresponda al coste o a la renta ya integrada en la base. La fracción del crédito que corresponda a renta aún pendiente no admite deducción por deterioro hasta que esa renta se integre. El contrato publica estado y bloque opcional de importes para que un valor no determinado no se lea como `$0.00` deducible.

## 3. D-9 / O-3 — opción por el criterio del devengo

**Decisión.** `accrual_option_elected_in_first_return` es un hecho acreditado de la primera declaración. La opción ejercida vincula al contribuyente conforme al art. 119.3 LGT. Si el hecho es `true`, se integra el 100 % de la renta de la operación en el período impositivo que contiene la fecha de devengo de esa operación; si es `false`, se aplica la regla proporcional de exigibilidad del art. 11.4. El ticket no vuelve a inferir la opción en declaraciones posteriores.

## 4. D-10 / O-4 — endoso, descuento o cobro anticipado parcial

**Decisión.** El suceso parcial rompe el diferimiento en la proporción del importe anticipado respecto del precio aplazado pendiente. Se integra `pending_rent_not_integrated × amount_early_realised / deferred_price_pending`, con el cociente y el producto compuestos en `decimal` y conversión a `money` una sola vez al final (ADR 003 §3.d). Si el importe anticipado cubre todo el precio aplazado pendiente, se integra el 100 % de la renta pendiente en ese momento, como dispone literalmente el art. 11.4, párrafo tercero. El precio aplazado pendiente y la renta pendiente se mantienen como magnitudes distintas.

## 5. D-11 — art. 11.5: opción C de ADR 039 y propietario único

**Decisión.** Se aprueba la opción C de ADR 039 §1 y §3: el reparto de la reversión se hace según evidencia del gasto de origen y su deducción efectiva. El resultado tiene estado discriminado y `amounts` de tipo opcional; sin evidencia, sin atribución trazable o con importes inconsistentes, el bloque es `Absent`. No se presume la atribución por el signo, no se sustituye lo deducido por el techo de la letra l), y no se introduce una prorrata que el texto no contiene.

Se aprueban las invariantes R1–R7 de ADR 039 §3.2. **R1 queda aprobada como límite contractual:** el importe absoluto de la reversión no puede superar el gasto de origen que queda por revertir. Un importe mayor no se atribuye al art. 11.5 como reversión de ese gasto y devuelve `ReversalBlockedByInconsistentAmounts`. Para las clases cuya no deducibilidad es incondicional, se admite la determinación por clase. En cualquier otro caso se exige evidencia del origen y atribución.

`W4-IS-11` (`LisNonDeductibleExpenseReversal`) es el propietario único del ajuste del art. 11.5. `W4-IS-03` califica el gasto del período; `W4-IS-11` determina la parte no integrada de la reversión; `W4-IS-07` agrega el ajuste sin volver a calcularlo. La congelación aplica el delta limpio respecto de `W4-IS-07` decidido en ADR 039 §5.

## 6. D-12 — techo de atenciones con cifra de negocios no positiva

**Decisión.** Si el importe neto de la cifra de negocios del período es menor o igual a `$0.00`, el techo del 1 % del art. 15.e) es `$0.00`. El scope conserva el suelo únicamente en el techo, no en el importe del gasto ni en sus demás componentes. Así, una cifra negativa no produce un límite negativo que exceda el gasto ni elimina el límite del precepto.

## 7. D-13 — enumeración de clases del art. 15

**Decisión.** `W4-IS-11` reutiliza `LisNonDeductibleExpenseClass`, ya declarada por `W4-IS-03` (`Lis_non_deductible_expenses`). El módulo declara `> Using Lis_non_deductible_expenses`; no copia la enumeración y no modifica `Fiscal_types`. La clase solo determina el resultado cuando el art. 15 establece la no deducibilidad sin hechos ni límites; las clases condicionadas por excepciones o límites requieren la evidencia de origen que fija §5.

## 8. Cambios del contrato y límites de esta integración

- D-7 a D-13 permanecen en `open_doubts` como historial, con `status: resuelta`, `needs_adr: false`, `blocks: []` y resolución identificada con este ADR.
- `W4-IS-09` conserva su metadata existente y pasa a `determinista_implementable`, con lanzamiento habilitado.
- `W4-IS-10` congela cuatro scopes del art. 11.4 y se habilita para Coder y Oracle.
- `W4-IS-11` congela el scope del art. 11.5 con estado obligatorio, bloque de importes opcional, evidencia de origen y R1–R7; se habilita para Coder y Oracle.
- Se recalculan las huellas SHA-256 de los contratos de los tickets y de `planner_freeze` en `docs/wave4_backlog/sociedades.json`.
- Esta decisión no marca un módulo como `auditado` o `validado_aeat`, no afirma contraste oficial de resultados y no crea módulos Catala, filas de cobertura ni entradas en `clerk.toml`. Esas entregas y sus puertas siguen correspondiendo a Coder, Oracle y Auditor.

## 9. Correspondencia con las preguntas cerradas

| Duda | Decisión | Ticket habilitado |
| :--- | :--- | :--- |
| D-7 / O-1 | Componente financiero por devengo separado; sin separación, estado discriminado y ausencia de importes | `W4-IS-10` |
| D-8 / O-2 | Elegibilidad de deterioro limitada a la parte del crédito correspondiente a coste/renta integrada | `W4-IS-10` |
| D-9 / O-3 | Hecho de opción acreditada en la primera declaración, vinculante; integración íntegra al devengo si se ejercita | `W4-IS-10` |
| D-10 / O-4 | El anticipo parcial imputa a prorrata del precio aplazado pendiente; el total, el 100 % | `W4-IS-10` |
| D-11 | Opción C, evidencia de origen, bloque opcional, R1–R7 y cota R1 | `W4-IS-11` |
| D-12 | Techo del art. 15.e) igual a `$0.00` cuando la cifra neta es `≤ $0.00` | `W4-IS-11` / evidencia de origen de `W4-IS-03` |
| D-13 | Reutilizar la enumeración `LisNonDeductibleExpenseClass` de `W4-IS-03` | `W4-IS-11` |
