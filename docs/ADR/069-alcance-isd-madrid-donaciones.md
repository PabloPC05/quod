# ADR 069: Alcance de acumulados de donaciones en Madrid

**Estado:** provisional, limitado por las interfaces congeladas de W5-ISD-MD-02 y W5-ISD-MD-05.

## Contexto legal

El art. 22 bis.Uno dispone:

> «A efectos de la aplicación del límite indicado en el párrafo anterior, se computarán todas las donaciones efectuadas por el mismo donante al mismo donatario en los tres años anteriores al momento del devengo, siempre que se destinen a los fines indicados en el apartado 2».

Y el art. 22 bis.Tres dispone:

> «Será requisito necesario para la aplicación de esta reducción que la donación se formalice en documento público cuando su base imponible sea superior a 10.000 euros o su contravalor en moneda extranjera. A estos efectos, se computarán todas las donaciones efectuadas por el mismo donante al mismo donatario en los tres años anteriores al momento del devengo».

El art. 25.2.a) dispone:

> «A efectos de la aplicación del límite indicado en el párrafo anterior, se computarán todos los negocios lucrativos *inter vivos* efectuados por el mismo donante al mismo donatario en los tres años anteriores al momento del devengo, de forma que no podrá aplicarse la bonificación una vez superado el límite establecido por el conjunto de todas las adquisiciones lucrativas *inter vivos* computables».

El mismo artículo, en su párrafo siguiente, dispone literalmente:

> «Los contribuyentes que apliquen esta bonificación no estarán obligados a presentar autoliquidación por el impuesto. No obstante, mantendrán la obligación de presentar la autoliquidación los adquirentes de bienes que deban ser objeto de inscripción en cualquier registro público».

Fuente literal: `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, arts. 22 bis.Uno, 22 bis.Tres y 25.2.a).

## Decisiones de interfaz

1. En `IsdMadridCashDonationReduction`, `previous_reductions_to_same_donee_amount` representa el importe acumulado de las reducciones anteriores computables para el límite de 250.000 euros. Para la prueba del umbral de escritura, el módulo suma el importe actual y ese acumulado antes de comparar con 10.000 euros. El límite de 250.000 se aplica al hueco restante, acotado legalmente a cero; el importe actual conserva su signo conforme a ADR 003 §4.1.
2. La interfaz congelada del art. 22 bis no distingue entre el importe de donaciones anteriores que computa para el límite de 250.000 euros y el total de todas las donaciones anteriores que computa para el umbral de escritura. El punto 1 asume que el importe previo comunicado basta para distinguir si el acumulado supera 10.000 euros. No permite detectar por separado donaciones anteriores no computables para el límite, pero que sí entren en el umbral de escritura. Resolver esa diferencia requiere una futura versión de la interfaz con ambos acumulados.
3. En `IsdMadridInterVivosBonification`, `taxable_base` representa, para la regla de 1.000 euros, la base imponible acumulada de las adquisiciones computables del mismo donante al mismo donatario dentro de los tres años, incluida la adquisición actual. El llamador debe entregar ese acumulado; la metadata congelada no ofrece una entrada independiente para adquisiciones previas. En el scope de cierre, `taxable_base` solo decide la bonificación y no recalcula la cuota ya recibida.
4. No se modifican las declaraciones de `catala-metadata`; se conserva su SHA-256 congelado. Los supuestos de esta decisión deben tenerse en cuenta al cablear ambos scopes. El supuesto 2 queda abierto hasta que la interfaz exponga el total previo de donaciones, separado de las reducciones previas.
5. La `catala-metadata` congelada de `W5-ISD-MD-05` no tiene una entrada que identifique si el bien donado debe inscribirse en un registro público. Por ello, `self_assessment_exempt` solo es válido bajo la precondición del llamador de que el objeto donado no sea un bien inscribible en registro público. Si lo es, el llamador debe mantener la obligación de autoliquidar, aunque se aplique la bonificación del 100 % del art. 25.2.a). Añadir una entrada para expresar esta excepción requiere recongelar la interfaz.
