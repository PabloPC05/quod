# ADR-053: Cuota líquida ordinaria del IS (art. 30.2 LIS) y conexión del puerto a la cuota íntegra

- **Fecha:** 2026-12-15
- **Estado:** Aceptado, con dos piezas declaradas pendientes (§6). Lo motiva la entrega de Pazos que
  conecta `LisGrossTax` al puerto `CatalaCompanyTaxPort` y exige publicar la cuota íntegra **separada**
  de la líquida, sin aproximar ninguna de las dos. El número 053 estaba libre: el ADR más alto del
  repositorio es el 050 y no existe `docs/ADR/051` ni `052`.
- **Ámbito:** LIS 27/2014, art. 30.2 y art. 30 bis; en relación con el art. 30.1, ya modelado por
  `Lis_gross_tax` (ADR 050). Añade **un** módulo adaptador, `Lis_net_tax`, no modifica ningún
  `.catala_en.md` existente y no toca las congelaciones de W4-IS-06, W4-IS-07, W4-IS-30, ni los
  módulos de LSC, SS ni ISD.
- **Fuentes:**
  - LIS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIS_27_2014`:
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`. Art. 30.2 en la línea 1640; art. 30 bis en las
    líneas 1644-1656; art. 29.1 en las líneas 1544-1588; DT 44.ª.2 en las líneas 4916-4928.
  - `docs/ADR/003-convenciones-de-modelado.md` §3.d (redondeo único), §4.1 y §4.4 (el signo de una
    base y los datos fuera de dominio del llamador).
  - `docs/ADR/050-cuota-integra-is-art-30.md` (forma del adaptador de la cuota íntegra) y
    `docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §10.8 y §16.2 (salida discriminada: estado
    más bloque opcional).
  - `docs/GLOSSARY.md` y `docs/glossary_proposals/W4-IS-30-LIQ.md` (términos nuevos).

## 1. El hueco que cierra y el que no

`Lis_gross_tax` publica la cuota **íntegra** del art. 30.1 y deja el art. 30.2 fuera de alcance a
propósito. Mientras el puerto no consumiera ese módulo, la ruta no podía distinguir cuatro cosas
distintas: que falte la cuota, que la cuota sea cero, que la base sea negativa y que la cuota líquida
exija bonificaciones o deducciones que ningún módulo modela. Este ADR cierra las dos primeras y acota
las otras dos:

1. El puerto ejecuta `LisGrossTax` y publica `impuesto_sociedades.cuota_integra` como **magnitud con
   nombre propio**, nunca como importe del término.
2. El puerto ejecuta `LisNetTax` y publica `impuesto_sociedades.cuota_liquida` **solo** en el caso en
   que el llamador acredita que sobre esa cuota íntegra no procede ninguna bonificación ni deducción y
   que la entidad no está obligada a la tributación mínima del art. 30 bis. Entonces —y solo entonces—
   el término del IS lleva importe.
3. La **cuota diferencial, los pagos a cuenta y las retenciones** siguen sin módulo: la cuota líquida
   publicada no es la cuota a ingresar y el término lo dice con `cuota_diferencial_is` en `blocked_by`.

No se modela ninguna bonificación ni deducción, ni siquiera como importe de entrada: recibirlas
obligaría a sumarlas y restarlas, que es modelar el art. 30.2 entero sin sus módulos.

## 2. Decisión: el caso nulo del art. 30.2 como `scope` mínimo

Se añade `src/lis/2026/lis_net_tax.catala_en.md` (`> Module Lis_net_tax`, scope `LisNetTax`), que
encadena la cuota íntegra y publica una sola magnitud de cuota:

| Entrada o salida | Origen | Precepto |
| :--- | :--- | :--- |
| Cuota íntegra | `Lis_gross_tax.LisGrossTax` (subscope, trece entradas tal cual) | art. 30.1 |
| Acreditación del caso nulo | `net_tax_adjustments_certification` (hecho del llamador) | art. 30.2 |
| Entidad sujeta a tributación mínima | `entity_subject_to_article_30_bis` (hecho del llamador) | art. 30 bis |
| Cuota líquida ordinaria | `LisNetTax.outcome.net_tax` | art. 30.2 |

Reglas de la decisión, verificables en el módulo y en sus dos tests (Coder y Oracle ciego):

1. **Un solo escenario, y acreditado.** La acreditación es una enumeración de dos constructores, no un
   `boolean`: `NetTaxAdjustmentsCertifiedNil` declara el caso nulo y
   `NetTaxAdjustmentsPresentOrNotCertified` declara que hay ajustes o que no consta. El valor por
   defecto no existe: sin hecho declarado el puerto no ejecuta el *scope*.
2. **La cuota íntegra no determinada no se sustituye.** Los cuatro estados del art. 30.1 (base no
   determinada, base negativa, art. 105 y régimen de tipos indeterminado) llegan como un solo
   `GrossTaxNotDetermined` porque el art. 30.2 no los distingue: en los cuatro falta la cuota sobre la
   que opera. La distinción sigue disponible en `LisGrossTax` y en el puerto.
3. **El suelo del artículo se modela.** «En ningún caso podrá ser negativa» se aplica en el único punto
   donde la líquida se construye. Con la cuota íntegra del art. 30.1 —no negativa cuando está
   determinada— el suelo no cambia hoy ninguna cifra; está para que la líquida no pueda ser negativa
   ni por un contrato roto.
4. **El art. 30 bis se declara, no se modela.** La tributación mínima eleva la cuota líquida hasta la
   cuota líquida mínima con sus propios porcentajes, escalas y excepciones. Con el hecho cierto el
   estado es `Article30BisNotModeled` y no hay cifra: la líquida ordinaria no es la cuota líquida del
   ejercicio.
5. **Prelación explícita de bloqueos.** Primero la cuota íntegra, después la acreditación del art. 30.2
   y por último el art. 30 bis, que compara una cuota líquida ya calculada. Los tres desenlaces no
   entregan importe; el orden solo decide qué estado se nombra.

## 3. La base negativa es un estado con nombre, no un desconocido

Con base imponible negativa el art. 30.1 no publica cuota —la base se compensa en períodos siguientes
(art. 26)— y el art. 30.2 no tiene cuota íntegra que minorar. El puerto publica entonces:

- la base **con su importe negativo** como `impuesto_sociedades.taxable_base`, que es un hecho
  determinado;
- ninguna cuota, ni íntegra ni líquida;
- `blocked_by` **vacío**, porque no falta ningún hecho, y un motivo que cita los arts. 10.1 y 26.

La base sin determinar es el estado contrario: no publica ninguna magnitud y `blocked_by` nombra los
hechos y sus tickets. Una cuota determinada de `$0.00` es un tercer caso distinto: el art. 30.1 aplica
el tipo a una base nula, y una base nula puede venir de una pérdida compensada **acreditada** (art.
26.1), que se publica como cuota cero determinada con la renta del período, la compensación y su
procedencia en la evidencia.

## 4. El perímetro se publica entero y el total no se cierra

El smoke conjunto publica, por alternativa, un término por actor, ejercicio e impuesto, y comprueba el
perímetro completo (`_check_perimeter`). Con la cuota líquida determinada, todos los términos presentes
quedan cerrados; aun así el total sigue siendo `Absent`:

- `PERIMETER_COMPLETE = False` y `OUTSIDE_PERIMETER` nombran lo que falta (cuota diferencial y pagos a
  cuenta del IS, bonificaciones y deducciones del art. 30.2, cuota líquida mínima del art. 30 bis,
  cuota marginal de Seguridad Social, IVA, donante como contribuyente y cuota líquida del ISD);
- `total_blockers()` incluye esas piezas, así que una suma de lo presente es **subtotal** y no se
  presenta como carga total.

El coste real de la Seguridad Social se sigue contando una sola vez —la aportación del empresario es
coste de la sociedad y se paga además del salario bruto, y la del trabajador va dentro del rendimiento
neto del trabajo— y las retenciones y pagos a cuenta no son coste: un impuesto no se excluye del
perímetro por ser deducible. La aportación del empresario tampoco se queda fuera del impuesto: es
gasto de personal devengado y contabilizado en el ejercicio y baja la base del art. 10 (arts. 10.3 y
11.3.1.º LIS, con el art. 15 como lista cerrada de no deducibles), así que la base del smoke se
determina **después** de contabilizarla y su composición se publica en la sección 4 del registro.

## 5. Verificación ejecutada

- `clerk test` del módulo y de su test de Coder, con los tres backends (`ocaml`, `python`, `c`): ver la
  entrega de la PR, que registra el resultado real de cada ejecución.
- `clerk test` del test de **Oracle ciego** escrito sin ver la implementación: sus doce casos se
  calcularon a mano desde el art. 29.1, la DT 44.ª.2 y el art. 30.2.
- `clerk build` + la batería `tests/engine/` completa, con el backend Python del proyecto.
- `python3 scripts/check_repo.py` y `python3 engine/vertical_cli.py docs --write` (los documentos
  generados —contratos, matriz de huecos y registro del smoke— se regeneran, no se editan a mano).

Ninguna cifra de este ADR es una declaración ante la AEAT y ningún módulo de la ruta pasa a
`validado_aeat`: implementar y cruzar no es auditar.

## 6. Pendiente declarado (no aproximado)

1. **Bonificaciones y deducciones del art. 30.2** y la **cuota líquida mínima del art. 30 bis**: sin
   sus módulos, la líquida solo se publica en el caso acreditado nulo y el resto se declara ausente con
   su nombre.
2. **Cuota diferencial, pagos a cuenta y retenciones** (arts. 17, 40 y 41): la líquida publicada no es
   la cuota a ingresar.
3. **Reparto por ejercicios del precio aplazado en el IS**: el par prioritario de escenarios (venta al
   contado frente a la misma venta con pago aplazado) comparte precio, actores, participaciones finales
   y canal, y difiere solo en liquidez; la huella económica de los dos ya se publica
   (`same_result_as`, `timing_differences`) y la ruta **no** ordena. Llevar ese reparto a la base del IS
   por ejercicio exige el módulo de imputación del art. 11 y el reparto por períodos (G-04), así que
   queda pendiente en vez de fabricarse.
4. **Dos dudas del Oracle ciego**, que este ADR asume en vez de resolver a la callada: (a) el suelo del
   art. 30.2 no puede morder con esta interfaz —una cuota líquida negativa solo nace de bonificaciones
   y deducciones, que el contrato no recibe como importe— y se modela como cota, no como cálculo; y
   (b) la prelación entre bloqueos simultáneos no es del texto legal sino del orden de operaciones del
   artículo, y queda declarada en la `catala-metadata` para que el Oracle pueda probarla.
