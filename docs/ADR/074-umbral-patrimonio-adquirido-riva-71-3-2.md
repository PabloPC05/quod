# ADR 074 — Volumen de operaciones en adquisición de patrimonio empresarial (RIVA 71.3.2.º)

## Contexto

La congelación de W4-IVA-14 tenía una entrada `acquired_business_patrimony_volume_amount` y otra `transmitted_patrimony_volume_amount`. El art. 71.3.2.º no compara el valor o el volumen intrínseco del patrimonio adquirido con el umbral: distingue el hecho de adquirir la totalidad o parte de un patrimonio empresarial o profesional y el volumen de operaciones del transmitente efectuadas mediante el patrimonio transmitido.

## Texto fijado

El art. 71.3.2.º del RIVA establece el período mensual para «Aquéllos que hubiesen efectuado la adquisición de la totalidad o parte de un patrimonio empresarial o profesional a que se refiere el segundo párrafo del apartado uno del artículo 121 de la Ley del Impuesto, cuando la suma de su volumen de operaciones del año natural inmediato anterior y la del volumen de operaciones que hubiese efectuado en el mismo período el transmitente de dicho patrimonio mediante la utilización del patrimonio transmitido hubiese excedido de 6.010.121,04 euros».

Añade: «Lo previsto en este número resultará aplicable a partir del momento en que tenga lugar la referida transmisión, con efectos a partir del día siguiente al de finalización del período de liquidación en el curso del cual haya tenido lugar».

## Decisión

El umbral se supera solo cuando la suma es estrictamente mayor de 6.010.121,04 euros. Para el número 2.º, la suma está formada por (a) el volumen de operaciones propio del adquirente en el año natural inmediato anterior y (b) el volumen de operaciones realizado por el transmitente en ese mismo período mediante la utilización del patrimonio transmitido. El importe, valor o volumen de operaciones propio del patrimonio como activo no es un sumando ni una condición monetaria separada.

La aplicación del número 2.º exige como hecho la adquisición de la totalidad o parte de un patrimonio empresarial o profesional que encaje en la remisión legal del art. 121.uno, párrafo segundo, LIVA. El llamador declara ese hecho y aporta el volumen de operaciones atribuible al transmitente y al patrimonio transmitido. La adquisición habilita el supuesto desde que ocurre; el período mensual comienza con efectos el día siguiente a la finalización del período de liquidación en que ocurre la transmisión. La clasificación mensual por el volumen de operaciones anual del número 1.º y los supuestos autónomos de los números 3.º a 5.º permanecen independientes.

## Consecuencias

- El Planner debe sustituir `acquired_business_patrimony_volume_amount` por un booleano de adquisición legalmente cualificada y definir expresamente `transmitted_patrimony_volume_amount` como el volumen de operaciones del transmitente efectuado con el patrimonio transmitido en el año natural inmediato anterior.
- Coder y Oracle deben probar que un activo adquirido no suma su valor a la cifra, que una adquisición cualificada sí activa la suma de los volúmenes correspondientes y que el límite es estricto.
- La liquidación mensual derivada de una transmisión empieza en la fecha efectiva que fija el segundo párrafo del número 2.º. Este criterio no altera los otros supuestos de mensualidad ni el umbral.
