> Using Lis_loss_offset

# Tests (Oracle) — W4-IS-05 Compensación de bases imponibles negativas: art. 26 y DA 15.ª.1

Escenarios independientes del art. 26 LIS (con el art. 25 y el art. 29.1 como remisiones),
calculados a mano desde el texto fijado y la `catala-metadata` congelada (huella
`d635169fcd48bb44488f1cbcf69dd449c4a6d594c3c7fe4248cc70c23e7b088c`). Este fichero prueba el
contrato del `scope` `LisLossOffset` con lo que la ley manda, no con la implementación del Coder:
si un caso falla, el hallazgo es del módulo o de la spec, y se escala con el cierre JSON.

Todos los importes están en `$` (el literal `€` no parsea en `catala_en`) y ningún `money` lleva
más de dos decimales. Los intermedios (el 70 por ciento de la base previa y el millón prorrateado)
se escriben aquí ya redondeados a céntimos, que es como los publica el contrato del `scope`: son
dos importes legales, y el mayor de los dos no añade redondeo (ADR 003 §3.c.2 y ADR 011 §4).

**Revisión tras el ADR 025.** El ADR 025 §2 arbitró el cruce ciego y decide las cinco dudas del
cierre con el texto delante: **las veintinueve cifras de este fichero son correctas y se confirman
una a una**, incluidas las del art. 26.3, el período de extinción y el art. 26.4, y ninguna se
mueve aquí. Lo que sí cambia es el recuento, que se leía mal: el «18 de 29 fallidos» de la
verificación **no son dieciocho divergencias**. Los tres backends compilados abortan el fichero en
la primera aserción que falla y los escenarios de detrás se cuentan como fallidos sin haberse
ejecutado; con `--backend interpret`, que no aborta, el resultado es **5 de 29**, y son exactamente
los cinco que el ADR da por buenos contra el módulo (§2.6). Las quince aserciones que se habían
atribuido a `remaining_negative_bases` no eran quince resultados distintos: eran la misma pregunta
sin respuesta en la spec, y el ADR 025 §2.4 la responde. Con ese contrato ya fijado se añaden aquí
los casos que faltaban: la forma de la lista cuando un ejercicio se agota (§2.4), `offset_limit_applies`
en los dos supuestos en que la limitación no procede y cuando el pendiente ya cabe bajo el techo
(§2.5) y el reparto del techo entre el tramo de quita y el ordinario cuando la limitación muerde en
el tramo ordinario (§2.2). Los valores esperados siguen deducidos a mano del texto fijado, nunca de
una ejecución (`AGENTS.md` §5.2).

## 1. Texto legal de referencia

`sources/lis_27_2014/2026/BOE-A-2014-12328.md`, líneas 1478–1490 (norma `LIS_27_2014`,
`BOE-A-2014-12328`, commit `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`):

```text
###### Artículo 26. Compensación de bases imponibles negativas.

1\. Las bases imponibles negativas que hayan sido objeto de liquidación o autoliquidación podrán ser compensadas con las rentas positivas de los períodos impositivos siguientes con el límite del 70 por ciento de la base imponible previa a la aplicación de la reserva de capitalización establecida en el artículo 25 de esta Ley y a su compensación.

En todo caso, se podrán compensar en el período impositivo bases imponibles negativas hasta el importe de 1 millón de euros.

La limitación a la compensación de bases imponibles negativas no resultará de aplicación en el importe de las rentas correspondientes a quitas o esperas consecuencia de un acuerdo con los acreedores del contribuyente. Las bases imponibles negativas que sean objeto de compensación con dichas rentas no se tendrán en consideración respecto del importe de 1 millón de euros a que se refiere el párrafo anterior.

El límite previsto en este apartado no se aplicará en el período impositivo en que se produzca la extinción de la entidad, salvo que la misma sea consecuencia de una operación de reestructuración a la que resulte de aplicación el régimen fiscal especial establecido en el Capítulo VII del Título VII de esta Ley.

2\. Si el período impositivo tuviera una duración inferior al año, las bases imponibles negativas que podrán ser objeto de compensación en el período impositivo, en los términos establecidos en el segundo párrafo del apartado anterior, serán el resultado de multiplicar 1 millón de euros por la proporción existente entre la duración del período impositivo respecto del año.

3\. El límite establecido en el primer párrafo del apartado 1 de este artículo no resultará de aplicación en el caso de entidades de nueva creación a que se refiere el artículo 29.1 de esta Ley, en los 3 primeros períodos impositivos en que se genere una base imponible positiva previa a su compensación.
```

`sources/lis_27_2014/2026/BOE-A-2014-12328.md`, líneas 1496–1510, la letra b) y la letra c) del
apartado 4 y el apartado 5:

```text
b) Las personas o entidades a que se refiere el párrafo anterior hubieran tenido una participación inferior al 25 por ciento en el momento de la conclusión del período impositivo al que corresponde la base imponible negativa.

c) La entidad adquirida se encuentre en alguna de las siguientes circunstancias:

1.º No viniera realizando actividad económica alguna dentro de los 3 meses anteriores a la adquisición;

2.º Realizara una actividad económica en los 2 años posteriores a la adquisición diferente o adicional a la realizada con anterioridad, que determinara, en sí misma, un importe neto de la cifra de negocios en esos años posteriores superior al 50 por ciento del importe medio de la cifra de negocios de la entidad correspondiente a los 2 años anteriores. Se entenderá por actividad diferente o adicional aquella que tenga asignado diferente grupo a la realizada con anterioridad, en la Clasificación Nacional de Actividades Económicas.

3.º Se trate de una entidad patrimonial en los términos establecidos en el apartado 2 del artículo 5 de esta Ley.

4.º La entidad haya sido dada de baja en el índice de entidades por aplicación de lo dispuesto en la letra b) del apartado 1 del artículo 119 de esta Ley.

5\. El derecho de la Administración para iniciar el procedimiento de comprobación de las bases imponibles negativas compensadas o pendientes de compensación prescribirá a los 10 años a contar desde el día siguiente a aquel en que finalice el plazo establecido para presentar la declaración o autoliquidación correspondiente al período impositivo en que se generó el derecho a su compensación.

Transcurrido dicho plazo, el contribuyente deberá acreditar las bases imponibles negativas cuya compensación pretenda mediante la exhibición de la liquidación o autoliquidación y la contabilidad, con acreditación de su depósito durante el citado plazo en el Registro Mercantil.
```

`sources/lis_27_2014/2026/BOE-A-2014-12328.md`, líneas 1422–1476, el art. 25 al que el art. 26.1
remite para situar la base imponible previa (y las dos notas de consolidación del BOE, copiadas sin
el `>` inicial porque este fichero no lleva más directiva que `> Using`):

```text
###### Artículo 25. Reserva de capitalización.

1\. Los contribuyentes que tributen al tipo de gravamen previsto en los apartados 1 o 6 del artículo 29 de esta ley tendrán derecho a una reducción en la base imponible del 20 por ciento del importe del incremento de sus fondos propios, siempre que se cumplan los siguientes requisitos:

a) Que el importe del incremento de los fondos propios de la entidad se mantenga durante un plazo de 3 años desde el cierre del período impositivo al que corresponda esta reducción, salvo por la existencia de pérdidas contables en la entidad.

b) Que se dote una reserva por el importe de la reducción, que deberá figurar en el balance con absoluta separación y título apropiado y será indisponible durante el plazo previsto en la letra anterior.

A estos efectos, no se entenderá que se ha dispuesto de la referida reserva, en los siguientes casos:

a) Cuando el socio o accionista ejerza su derecho a separarse de la entidad.

b) Cuando la reserva se elimine, total o parcialmente, como consecuencia de operaciones a las que resulte de aplicación el régimen fiscal especial establecido en el capítulo VII del título VII de esta ley.

c) Cuando la entidad deba aplicar la referida reserva en virtud de una obligación de carácter legal.

Sin perjuicio de lo anterior, el contribuyente tendrá derecho a una reducción en la base imponible, en los términos previstos en este apartado, del 23 por ciento del importe del incremento de los fondos propios, siempre que la plantilla media total del contribuyente, en el período impositivo, se haya incrementado, respecto de la plantilla media total del período impositivo inmediato anterior en un mínimo de un 2 por ciento sin superar un 5 por ciento. En el supuesto de que el incremento de la plantilla media total del contribuyente, en el período impositivo, respecto de la plantilla media total del período impositivo inmediato anterior, se encuentre entre un 5 y un 10 por ciento, el contribuyente tendrá derecho a una reducción en la base imponible del 26,5 por ciento del importe del incremento de los fondos propios. Cuando el referido incremento resulte superior a un 10 por ciento, la reducción a la que tendrá derecho el contribuyente será del 30 por ciento.

El referido incremento de plantilla deberá mantenerse durante un plazo de 3 años desde el cierre del período impositivo al que corresponda la reducción.

En ningún caso, el derecho a la reducción prevista en este apartado podrá superar el siguiente importe:

i) El 20 por ciento de la base imponible positiva del período impositivo previa a esta reducción, a la integración a que se refiere el apartado 12 del artículo 11 de esta ley y a la compensación de bases imponibles negativas.

ii) El 25 por ciento de la base imponible positiva del período impositivo previa a esta reducción, a la integración a que se refiere el apartado 12 del artículo 11 de esta ley y a la compensación de bases imponibles negativas, tratándose de contribuyentes cuyo importe neto de la cifra de negocios sea inferior a 1 millón de euros durante los 12 meses anteriores a la fecha en que se inicie el período impositivo al que corresponda esta reducción.

No obstante, en caso de insuficiente base imponible para aplicar la reducción, las cantidades pendientes podrán ser objeto de aplicación en los períodos impositivos que finalicen en los 2 años inmediatos y sucesivos al cierre del período impositivo en que se haya generado el derecho a la reducción, conjuntamente con la reducción que pudiera corresponder, en su caso, por aplicación de lo dispuesto en este artículo en el período impositivo correspondiente, y con el límite previsto en las letras i) e ii) anteriores.

2\. El incremento de fondos propios vendrá determinado por la diferencia positiva entre los fondos propios existentes al cierre del ejercicio sin incluir los resultados del mismo, y los fondos propios existentes al inicio del mismo, sin incluir los resultados del ejercicio anterior.

No obstante, a los efectos de determinar el referido incremento, no se tendrán en cuenta como fondos propios al inicio y al final del período impositivo:

a) Las aportaciones de los socios.

b) Las ampliaciones de capital o fondos propios por compensación de créditos.

c) Las ampliaciones de fondos propios por operaciones con acciones propias o de reestructuración.

d) Las reservas de carácter legal o estatutario.

e) Las reservas indisponibles que se doten por aplicación de lo dispuesto en el artículo 105 de esta Ley y en el artículo 27 de la Ley 19/1994, de 6 de julio, de modificación del Régimen Económico y Fiscal de Canarias.

f) Los fondos propios que correspondan a una emisión de instrumentos financieros compuestos.

g) Los fondos propios que se correspondan con variaciones en activos por impuesto diferido derivadas de una disminución o aumento del tipo de gravamen de este Impuesto.

Estas partidas tampoco se tendrán en cuenta para determinar el mantenimiento del incremento de fondos propios en cada período impositivo en que resulte exigible.

3\. La reducción correspondiente a la reserva prevista en este artículo será incompatible en el mismo período impositivo con la reducción en base imponible en concepto de factor de agotamiento prevista en los artículos 91 y 95 de esta Ley.

4\. El incumplimiento de los requisitos previstos en este artículo dará lugar a la regularización de las cantidades indebidamente reducidas, así como de los correspondientes intereses de demora, en los términos establecidos en el artículo 125.3 de esta Ley.

<small>Se modifica el apartado 1, con efectos para los períodos impositivos que se inicien a partir de 1 de enero de 2025, por la disposición final 8.2 de la Ley 7/2024, de 20 de diciembre. [Ref. BOE-A-2024-26694#df-8](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-26694)</small>

<small>Se modifica el apartado 1, con efectos para los períodos impositivos que se inicien a partir de 1 de enero de 2024, por el art. 4.2 del Real Decreto-ley 4/2024, de 26 de junio. [Ref. BOE-A-2024-12944#a4](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-12944)</small>
```

## 2. Reglas que se deducen del texto (y de los ADR que las cierran)

1. **La compensación se hace «con las rentas positivas» (art. 26.1, párrafo primero).** El objeto
   de la compensación son las rentas positivas del período, así que el importe compensado no puede
   exceder la base imponible previa `prior_taxable_base`: una compensación mayor dejaría la base del
   período en negativa, que es exactamente la magnitud que el art. 26 hace nacer para compensarla en
   el futuro. Y si la base previa es cero o negativa no hay renta positiva con la que compensar:
   `applied_loss_offset` es `$0.00` y las bases siguen pendientes. El último paso es, por tanto,
   `min(total pendiente, max($0, prior_taxable_base), techo aplicable)`, con las tres cotas a la vez
   (ADR 025 §2.1).
2. **El límite del art. 26.1 es el mayor de dos importes (ADR 011 §4).** «El límite del 70 por
   ciento de la base imponible previa» y «en todo caso … hasta el importe de 1 millón de euros» no
   se suman: el «en todo caso» introduce un supuesto de compensación incondicional, de modo que el
   techo aplicable es el mayor de los dos. Acumularlos produciría un resultado absurdo con base
   previa de cero, en el que el porcentaje valdría cero y el «en todo caso» quedaría sin efecto.
3. **El 70 por ciento se calcula sobre la base imponible previa a la reserva de capitalización del
   art. 25 y a la propia compensación.** Ese es el importe que entra por `prior_taxable_base`; el
   art. 25 no se modela en esta oleada y su reducción no se resta aquí.
4. **El millón se prorratea por la duración del período (art. 26.2).** «Si el período impositivo
   tuviera una duración inferior al año … multiplicar 1 millón de euros por la proporción existente
   entre la duración del período impositivo respecto del año», y el año son 365 días (ADR 011 §7:
   es el único denominador que la Ley escribe, en el art. 29.1): `1.000.000 × tax_period_days ÷ 365`.
   Con 365 días el millón vale $1,000,000.00 exactos. El prorrateo se mide sobre un **período
   impositivo**, y el art. 27.1 lo hace coincidir con el ejercicio económico de la entidad, que el
   art. 34.3 del Código de Comercio —no fijado en `sources/`— limita a doce meses; el art. 27.2 lo
   cierra además en la extinción, en el cambio de residencia y en la transformación societaria. Por
   eso el dominio útil de `tax_period_days` aquí es 0–366 y un período de 730 días no tiene encaje
   en el art. 26: este fichero no le inventa un límite prorrateado.
5. **Quitas y esperas (art. 26.1, párrafo tercero).** El párrafo tiene dos frases y las dos
   obligan: «La limitación … no resultará de aplicación en el importe de las rentas
   correspondientes a quitas o esperas» y «las bases imponibles negativas que sean objeto de
   compensación con dichas rentas no se tendrán en consideración respecto del importe de 1 millón
   de euros». El techo se compone, por tanto, de dos tramos (ADR 025 §2.2): el **tramo de quita**,
   `min(max($0, prior_taxable_base), max($0, debt_waiver_income))`, que no lleva ni el 70 por
   ciento ni el millón y solo se acota en la base previa positiva; y el **tramo ordinario**, que es
   la base que queda (`base previa positiva − tramo de quita`) y sobre el que el millón se aplica
   **entero**, porque las bases compensadas con la quita no lo consumen. El techo aplicable es
   `tramo de quita + max(70 % de la base ordinaria, millón prorrateado)`, después acotado por la
   base previa y por el saldo pendiente. Cuando todas las rentas del período son de quita o espera,
   la limitación no alcanza a nada y la compensación llega hasta la base entera. Restar la quita
   del millón —modelar la primera frase e ignorar la segunda— deja el millón mermado por unas
   rentas que la Ley manda no computar.
6. **Art. 26.3: los tres primeros períodos con base positiva de una entidad de nueva creación.**
   «El límite establecido en el primer párrafo del apartado 1 … no resultará de aplicación … en los
   3 primeros períodos impositivos en que se genere una base imponible positiva previa a su
   compensación». La exención alcanza **solo al límite del primer párrafo**, el del 70 por ciento:
   el «en todo caso … hasta el importe de 1 millón de euros» vive en el párrafo segundo, el apartado
   3 no lo menciona y el apartado 2 lo toma como el límite que prorratea, así que el millón —y su
   prorrateo— siguen rigiendo en esos tres períodos. El ordinal entra por
   `positive_base_periods_as_new_entity` y el supuesto exige además `entity_is_newly_created`: con
   ordinal 1, 2 o 3 de una entidad de nueva creación el techo es el millón, con ordinal 4 es el del
   art. 26.1 completo, y una entidad que no es de nueva creación no se beneficia del apartado por
   mucho que el ordinal sea pequeño.
7. **Art. 26.1, párrafo cuarto: el período de extinción.** «El límite previsto en este apartado no
   se aplicará en el período impositivo en que se produzca la extinción de la entidad, salvo que la
   misma sea consecuencia de una operación de reestructuración» del Capítulo VII del Título VII. El
   llamador ya ha calificado la extinción con esa salvedad (`period_is_entity_extinction`), de modo
   que el hecho verdadero levanta el límite. El párrafo dice «el límite previsto en este apartado» y
   no «el del primer párrafo», así que la remisión alcanza a los dos límites del apartado 1: en el
   período de extinción se compensan las bases pendientes enteras ($2,000,000.00 en el caso de este
   fichero), el doble de lo que deja el art. 26.3, que solo levanta el primero. Los dos supuestos que
   lo levantan son independientes y su concurrencia no crea conflicto, porque la consecuencia es la
   misma: el techo desaparece.
8. **Art. 26.4: la entidad adquirida.** «Cuando concurran las siguientes circunstancias» —la
   adquisición posterior al cierre, la participación del adquirente inferior al 25 por ciento y
   alguna de las letras c)— las bases de la entidad adquirida no se compensan en el período. El
   resultado es `applied_loss_offset = $0.00` y las bases siguen pendientes **íntegras**: el
   precepto niega la compensación, no consume las bases. Con una sola de las circunstancias ausente
   no hay concurrencia y rige el art. 26.1 sin más.
9. **Orden de aplicación y forma de `remaining_negative_bases` (ADR 011 §5 y ADR 025 §2.4).** El
   art. 26 no fija el orden; se consumen primero las bases de generación más antigua, y dentro de
   un mismo año, en el orden de la lista. La salida es el **mapa posicional de la entrada**: una
   entrada por cada elemento de `pending_negative_bases`, en el mismo orden de entrada, con el
   saldo de cada una acotado en `$0.00`. Un ejercicio consumido del todo sigue en la lista con
   `$0.00` y no desaparece: el art. 26.5 obliga a «acreditar las bases imponibles negativas cuya
   compensación pretenda», y el año agotado tiene que seguir visible para documentar que se
   consumió. El importe compensado se descuenta **una sola vez**, aunque haya dos entradas del
   mismo ejercicio.
10. **Los umbrales del 25, del 50, de los 3 meses y de los 2 años los califica el llamador.** El
    art. 26.4.b) («participación inferior al 25 por ciento») y el art. 26.4.c) 1.º y 2.º (los 3
    meses sin actividad y los 2 años posteriores con cifra de negocios superior al 50 por ciento del
    importe medio de los 2 años anteriores) llegan al `scope` como hechos ya resueltos
    (`acquirer_prior_participation_below_25_percent`,
    `entity_inactive_three_months_before_acquisition`). El módulo no los calcula; lo que se prueba
    aquí es la consecuencia de cada polaridad y la concurrencia del apartado (§10).
11. **`offset_limit_applies` publica la procedencia del límite del primer párrafo, no si llegó a
    recortar (ADR 025 §2.5).** Vale `false` en los dos únicos supuestos en que la limitación no
    procede —el período de extinción (art. 26.1, párrafo cuarto) y los tres primeros períodos con
    base positiva de una entidad de nueva creación (art. 26.3)— y `true` en el resto, **también
    cuando el pendiente ya cabe bajo el techo** y el límite no recorta nada: eso se lee en
    `applied_loss_offset`. Es la única lectura que no obliga a inventar un tercer valor para «no se
    aplica» frente a «no llega a recortar», distinción que ni el texto ni la interfaz pueden
    expresar.

## 3. Tabla de los casos y cálculo a mano

Los importes de la columna «cálculo» son `0,70 × prior_taxable_base` y
`1.000.000 × tax_period_days ÷ 365`, redondeados al céntimo una sola vez (ADR 003 §3.c.1 y §3.d,
mitad al alza), y después `min(total pendiente, base previa positiva, mayor de los dos)`. En los
casos con quita el techo es `tramo de quita + max(0,70 × base ordinaria, millón)` (ADR 025 §2.2).

| Caso | `prior_taxable_base` | días | pendiente | cálculo | esperado |
| :--- | ---: | ---: | ---: | :--- | ---: |
| Millón − 0,01 | 1.428.571,42 | 365 | 2.000.000,00 | 0,70 × = 999.999,994 → 999.999,99, menor que el millón 1.000.000,00 | 1.000.000,00 |
| Millón exacto | 1.428.571,43 | 365 | 2.000.000,00 | 0,70 × = 1.000.000,001 → 1.000.000,00, igual al millón | 1.000.000,00 |
| Millón + 0,01 | 1.428.571,44 | 365 | 2.000.000,00 | 0,70 × = 1.000.000,008 → 1.000.000,01, mayor que el millón | 1.000.000,01 |
| 70 % exacto | 2.000.000,00 | 365 | 2.000.000,00 | 0,70 × = 1.400.000,00, mayor que el millón | 1.400.000,00 |
| Millón como suelo | 1.000.000,00 | 365 | 1.500.000,00 | 0,70 × = 700.000,00, menor que el millón 1.000.000,00 | 1.000.000,00 |
| 70 % sobre 10 millones | 10.000.000,00 | 365 | 20.000.000,00 | 0,70 × = 7.000.000,00, mayor que el millón | 7.000.000,00 |
| Prorrateo 183 días, base de un millón | 1.000.000,00 | 183 | 900.000,00 | millón = 501.369,863 → 501.369,86, menor que 0,70 × = 700.000,00 | 700.000,00 |
| Prorrateo 183 días, manda el millón | 700.000,00 | 183 | 800.000,00 | millón = 501.369,86, mayor que 0,70 × = 490.000,00 | 501.369,86 |
| Prorrateo 183 días, base de 800.000 | 800.000,00 | 183 | 800.000,00 | millón = 501.369,86, menor que 0,70 × = 560.000,00 | 560.000,00 |
| Prorrateo 1 día | 3.000,00 | 1 | 5.000,00 | millón = 2.739,726 → 2.739,73, mayor que 0,70 × = 2.100,00 | 2.739,73 |
| Prorrateo 0 días | 2.000.000,00 | 0 | 2.000.000,00 | millón = 0,00 frente a 0,70 × = 1.400.000,00 | 1.400.000,00 |
| Base previa $0 | 0,00 | 365 | 1.000.000,00 | sin rentas positivas | 0,00 |
| Base previa $0,01 | 0,01 | 365 | 0,01 | min(0,01; 1.000.000,00; 0,01) | 0,01 |
| Base previa negativa | −1.000,00 | 365 | 1.000.000,00 | sin rentas positivas | 0,00 |
| Nueva creación, ordinal 1 | 2.000.000,00 | 365 | 2.000.000,00 | sin el 70 %; manda el millón del párrafo segundo | 1.000.000,00 |
| Nueva creación, ordinal 3 | 2.000.000,00 | 365 | 2.000.000,00 | ídem | 1.000.000,00 |
| Nueva creación, ordinal 4 | 2.000.000,00 | 365 | 2.000.000,00 | 0,70 × = 1.400.000,00 | 1.400.000,00 |
| No nueva creación, ordinal 2 | 2.000.000,00 | 365 | 2.000.000,00 | 0,70 × = 1.400.000,00 | 1.400.000,00 |
| Extinción | 2.000.000,00 | 365 | 2.000.000,00 | límite no aplicable | 2.000.000,00 |
| Extinción y nueva creación | 2.000.000,00 | 365 | 2.000.000,00 | límite no aplicable por los dos lados | 2.000.000,00 |
| Adquirida, inactiva 3 meses | 2.000.000,00 | 365 | 2.000.000,00 | art. 26.4 concurrente | 0,00 |
| Adquirida, patrimonial | 2.000.000,00 | 365 | 2.000.000,00 | art. 26.4 concurrente por la letra c) 3.º | 0,00 |
| Adquirida, participación del 25 % | 2.000.000,00 | 365 | 2.000.000,00 | sin concurrencia: 0,70 × = 1.400.000,00 | 1.400.000,00 |
| Adquirida, sin adquisición posterior | 2.000.000,00 | 365 | 2.000.000,00 | sin concurrencia: 0,70 × = 1.400.000,00 | 1.400.000,00 |
| Quitas: toda la base | 2.000.000,00 | 365 | 3.000.000,00 | limitación inaplicable a las rentas de quita | 2.000.000,00 |
| Quitas: no consumen el millón | 1.200.000,00 | 365 | 1.700.000,00 | 1.000.000,00 de quita más 200.000,00 de renta ordinaria | 1.200.000,00 |
| Lista vacía | 2.000.000,00 | 365 | — | no hay base pendiente | 0,00 |
| Pendiente por debajo del límite | 10.000.000,00 | 365 | 500.000,00 | 0,70 × = 7.000.000,00, muy por encima de 500.000,00 | 500.000,00 |
| Tope de la base previa | 500.000,00 | 365 | 2.000.000,00 | techo 1.000.000,00, pero la base previa es 500.000,00 | 500.000,00 |
| Ejercicio agotado, orden de entrada | 400.000,00 | 365 | 2020: 300.000,00; 2021: 200.000,00 | techo 1.000.000,00, base 400.000,00; FIFO: 2020 entero y 100.000,00 de 2021 | 400.000,00 |
| FIFO por año con la entrada al revés | 350.000,00 | 365 | 2021: 200.000,00; 2020: 300.000,00 | techo 1.000.000,00, base 350.000,00; FIFO: 2020 entero (300.000,00) y 50.000,00 de 2021 | 350.000,00 |
| Dos entradas del mismo ejercicio | 1.000.000,00 | 365 | 2020: 400.000,00; 2020: 400.000,00 | techo 1.000.000,00, base 1.000.000,00; pendiente total 800.000,00 | 800.000,00 |
| Quita repartida, muerde el tramo ordinario | 3.000.000,00 | 365 | 4.000.000,00 | quita 1.000.000,00 + max(0,70 × 2.000.000,00 = 1.400.000,00; 1.000.000,00) = 2.400.000,00 | 2.400.000,00 |
| Quita repartida, millón entero en el tramo ordinario | 1.500.000,00 | 365 | 2.000.000,00 | quita 1.000.000,00 + max(0,70 × 500.000,00 = 350.000,00; 1.000.000,00) = 2.000.000,00, acotado en la base | 1.500.000,00 |
| Quita repartida, manda el pendiente | 3.000.000,00 | 365 | 1.500.000,00 | techo 2.400.000,00, pero solo hay 1.500.000,00 pendientes | 1.500.000,00 |

## 4. El límite del millón de euros: frontera del $1,000,000.00 (art. 26.1, párrafo segundo)

La frontera del millón se alcanza cuando el 70 por ciento de la base previa cruza el millón, es
decir en torno a 1.428.571,43. Los tres literales de la frontera son los del límite —$999,999.99,
$1,000,000.00 y $1,000,000.01— y se obtienen con las bases previas de $1,428,571.42, $1,428,571.43 y
$1,428,571.44.

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Million_Minus_One_Cent:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Million_Minus_One_Cent:
  # u − 0,01 del límite: 0,70 × 1.428.571,42 = 999.999,994 → $999,999.99, por debajo del millón
  # del párrafo segundo, que es el mayor de los dos y por tanto el techo aplicable.
  # -- prior_taxable_base: $1,428,571.42 (art. 26.1, párrafo primero: base previa a la reserva del art. 25 y a su compensación)
  # -- pending_negative_bases: [2022: $2,000,000.00] (art. 26.1: bases de períodos anteriores)
  # -- tax_period_days: 365 (art. 26.2 y ADR 011 §7: el año son 365 días)
  # -- debt_waiver_income: $0.00 (art. 26.1, párrafo tercero: sin quitas ni esperas)
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $1,428,571.42
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $1,000,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Million_Exact:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Million_Exact:
  # u exacto: 0,70 × 1.428.571,43 = 1.000.000,001 → $1,000,000.00, el mismo importe que el
  # millón del párrafo segundo. El máximo de dos importes legales iguales no mueve el techo ni
  # añade redondeo.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $1,428,571.43
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $1,000,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Million_Plus_One_Cent:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Million_Plus_One_Cent:
  # u + 0,01: 0,70 × 1.428.571,44 = 1.000.000,008 → $1,000,000.01, ya por encima del millón: el
  # techo es el 70 por ciento y el céntimo de más se compensa. Con truncamiento en vez de
  # redondeo al céntimo más próximo el techo se quedaría en 1.000.000,00 (ADR 003 §3.d).
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $1,428,571.44
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,000,000.01
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $999,999.99
    }]
```

## 5. El límite del 70 por ciento (art. 26.1, párrafo primero)

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Seventy_Percent_At_Two_Million:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Seventy_Percent_At_Two_Million:
  # u exacto del 70 por ciento: 0,70 × 2.000.000,00 = $1,400,000.00, que supera el millón y por
  # tanto es el techo. Se compensa el techo entero y quedan $600,000.00 de la base de 2022.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,400,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $600,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Million_Floor_Over_Seventy_Percent:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Million_Floor_Over_Seventy_Percent:
  # El «en todo caso» del párrafo segundo levanta el techo cuando el 70 por ciento es menor:
  # 0,70 × 1.000.000,00 = $700,000.00 y el millón vale $1,000,000.00, así que se compensa el
  # millón y no el porcentaje. Acumular los dos importes daría 1.700.000,00 y quedarse con el
  # porcentaje daría 700.000,00 (ADR 011 §4).
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $1,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $1,500,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $500,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Seventy_Percent_On_Ten_Million:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Seventy_Percent_On_Ten_Million:
  # Base previa grande: 0,70 × 10.000.000,00 = $7,000,000.00 frente a un millón. Quedan
  # $13,000,000.00 de la base de 2021, que es la que se consume primero (ADR 011 §5).
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $10,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $20,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $7,000,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $13,000,000.00
    }]
```

## 6. El prorrateo del millón por la duración del período (art. 26.2)

El año son 365 días (ADR 011 §7) y el millón del párrafo segundo se multiplica por la proporción
entre la duración del período y ese año. El art. 26.2 habla de períodos «de duración inferior al
año»; el período impositivo coincide con el ejercicio económico (art. 27.1) y el ejercicio no pasa de
doce meses, así que los casos van de 0 a 365 días y ninguno inventa un período más largo que el año.
Con medio año los dos límites se cruzan en una base previa de $716,242.66 (0,70 × 716.242,66 =
501.369,862 → $501,369.86, el millón prorrateado): por debajo del cruce manda el millón y por encima
el porcentaje, que es lo que separan los dos casos siguientes.

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Prorated_Half_Year_183_Days:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Prorated_Half_Year_183_Days:
  # Período de 183 días: 1.000.000 × 183 ÷ 365 = 501.369,863 → $501,369.86, por debajo del
  # 0,70 × 1.000.000,00 = $700,000.00, que es el techo. Sin prorratear, el millón valdría
  # 1.000.000,00 y el techo sería el millón: este caso separa las dos lecturas.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $1,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $900,000.00
    }]
  definition result.tax_period_days equals 183
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $700,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $200,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Prorated_Half_Year_Million_Binds:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Prorated_Half_Year_Million_Binds:
  # Medio año en que manda el millón prorrateado: 1.000.000 × 183 ÷ 365 = 501.369,863 → $501,369.86,
  # por encima del 0,70 × 700.000,00 = $490,000.00. El pendiente (800.000,00) y la base previa
  # (700.000,00) están holgados, así que el caso mide el prorrateo del párrafo segundo y no el
  # máximo ni el recorte por la base. Los dos límites se cruzan en una base de 716.242,66
  # (0,70 × 716.242,66 = 501.369,862 → 501.369,86, el millón prorrateado): por debajo manda el
  # millón, por encima el porcentaje.
  # -- prior_taxable_base: $700,000.00 (art. 26.1, párrafo primero: base previa a la reserva del art. 25 y a su compensación)
  # -- pending_negative_bases: [2022: $800,000.00] (art. 26.1: bases de períodos anteriores)
  # -- tax_period_days: 183 (art. 26.2 y ADR 011 §7: 1.000.000 × 183 ÷ 365)
  # -- debt_waiver_income: $0.00 (art. 26.1, párrafo tercero: sin quitas ni esperas)
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $700,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $800,000.00
    }]
  definition result.tax_period_days equals 183
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $501,369.86
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $298,630.14
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Prorated_Half_Year_Seventy_Percent_Binds:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Prorated_Half_Year_Seventy_Percent_Binds:
  # El mismo medio año con la base previa del otro lado del cruce: 0,70 × 800.000,00 =
  # $560,000.00 supera el millón prorrateado de $501,369.86, que es el que da el otro caso con
  # exactamente los mismos días y el mismo pendiente. Se compensan 560.000,00 y quedan 240.000,00.
  # -- prior_taxable_base: $800,000.00 (art. 26.1, párrafo primero)
  # -- pending_negative_bases: [2022: $800,000.00] (art. 26.1)
  # -- tax_period_days: 183 (art. 26.2 y ADR 011 §7)
  # -- debt_waiver_income: $0.00 (art. 26.1, párrafo tercero)
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $800,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $800,000.00
    }]
  definition result.tax_period_days equals 183
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $560,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $240,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Prorated_One_Day:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Prorated_One_Day:
  # Período de un día: 1.000.000 × 1 ÷ 365 = 2.739,726 → $2,739.73, el millón prorrateado más
  # pequeño con un día entero. Supera el 0,70 × 3.000,00 = $2,100.00, así que el techo es el
  # millón prorrateado y quedan $2,260.27 pendientes (5.000,00 − 2.739,73).
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $3,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $5,000.00
    }]
  definition result.tax_period_days equals 1
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $2,739.73
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,260.27
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Prorated_Zero_Days:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Prorated_Zero_Days:
  # Divisor a cero: -- tax_period_days: 0. Un período de duración nula no existe en el art. 27,
  # así que el cociente 1.000.000 × 0 ÷ 365 ha de estar blindado (ADR 003 §3.e, `Integer.max`
  # sobre el divisor). El caso se elige para que las dos lecturas del blindaje den lo mismo: con
  # 0 días el millón prorrateado es 0,00 y el techo es el 0,70 × 2.000.000,00 = $1,400,000.00;
  # con el divisor protegido a 1 día el millón valdría 2.739,73 y el porcentaje seguiría
  # mandando. Se compensan 1.400.000,00 y quedan 600.000,00.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 0
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,400,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $600,000.00
    }]
```

## 7. El suelo de las rentas: $0, el primer céntimo y la base previa negativa

El art. 26.1 compensa bases negativas «con las rentas positivas»: sin rentas positivas no hay nada
que compensar, y la compensación no puede dejar la base del período en negativa.

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Zero_Prior_Base_Keeps_Bases_Pending:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Zero_Prior_Base_Keeps_Bases_Pending:
  # u = $0 en la base previa: 0,70 × 0,00 = $0.00 y el millón vale 1.000.000,00, de modo que el
  # «en todo caso» del párrafo segundo daría techo de sobra, pero no hay renta positiva con la que
  # compensar y las bases siguen pendientes íntegras. Este es el caso que separa «el techo es el
  # mayor de los dos» de «se compensa lo que la base permite» (duda D-1 del cierre).
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $0.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $1,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $0.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $1,000,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_One_Cent_Prior_Base:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_One_Cent_Prior_Base:
  # $0,01 de base previa: el 70 por ciento es 0,70 × 0,01 = 0,007 → $0.01 al céntimo más
  # próximo, y el pendiente es del mismo céntimo, así que se compensa el céntimo entero con
  # cualquiera de las lecturas del techo.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $0.01
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $0.01
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $0.01
  assertion result.offset_limit_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Negative_Prior_Base:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Negative_Prior_Base:
  # Importe negativo literal en la entrada: -- prior_taxable_base: -$1,000.00. Una base imponible
  # previa negativa no es renta positiva (art. 26.1) y el 70 por ciento de −1.000,00 es −700,00,
  # que no puede ser el techo de nada: no se compensa y las dos bases siguen pendientes enteras.
  # Un módulo que tomara el máximo sin más compensaría el millón del párrafo segundo contra una
  # base negativa.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals -$1,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $500,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2023
      -- pending_amount: $500,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $0.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $500,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2023
      -- pending_amount: $500,000.00
    }]
```

## 8. Art. 26.3: entidades de nueva creación y los tres primeros períodos con base positiva

El ordinal `positive_base_periods_as_new_entity` cuenta el período en que se genera la base
positiva previa a su compensación. Los tres primeros pierden el límite del 70 por ciento —el del
párrafo primero—, pero no el millón del párrafo segundo; el cuarto ya lleva los dos. Y el beneficio
exige ser entidad de nueva creación del art. 29.1. El contraste con el período de extinción (§9) es
el que separa las dos remisiones: el párrafo cuarto dice «el límite previsto en este apartado» y el
apartado 3 dice «el límite establecido en el primer párrafo del apartado 1».

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_New_Entity_First_Positive_Period:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_New_Entity_First_Positive_Period:
  # Primer período con base positiva de una entidad de nueva creación (art. 26.3): no se aplica el
  # límite del párrafo primero (0,70 × 2.000.000,00 = $1,400,000.00), pero sí el «en todo caso …
  # hasta el importe de 1 millón de euros» del párrafo segundo, que el apartado 3 no deroga. Se
  # compensan $1,000,000.00 y quedan otros $1,000,000.00 pendientes.
  # -- prior_taxable_base: $2,000,000.00 (art. 26.1, párrafo primero)
  # -- pending_negative_bases: [2022: $2,000,000.00] (art. 26.1)
  # -- tax_period_days: 365 (art. 26.2 y ADR 011 §7)
  # -- entity_is_newly_created / positive_base_periods_as_new_entity: true / 1 (art. 26.3 y art. 29.1)
  # -- debt_waiver_income: $0.00 (art. 26.1, párrafo tercero)
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals true
  definition result.positive_base_periods_as_new_entity equals 1
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.offset_limit_applies = false
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $1,000,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_New_Entity_Third_Positive_Period:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_New_Entity_Third_Positive_Period:
  # Tercer período con base positiva: el último de los «3 primeros» del art. 26.3. Sigue sin el
  # límite del párrafo primero y sigue con el del párrafo segundo, así que el resultado es el mismo
  # millón que en el primer período: $1,000,000.00 compensados y $1,000,000.00 pendientes.
  # -- prior_taxable_base: $2,000,000.00 (art. 26.1, párrafo primero)
  # -- pending_negative_bases: [2022: $2,000,000.00] (art. 26.1)
  # -- tax_period_days: 365 (art. 26.2 y ADR 011 §7)
  # -- entity_is_newly_created / positive_base_periods_as_new_entity: true / 3 (art. 26.3 y art. 29.1)
  # -- debt_waiver_income: $0.00 (art. 26.1, párrafo tercero)
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals true
  definition result.positive_base_periods_as_new_entity equals 3
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,000,000.00
  assertion result.offset_limit_applies = false
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $1,000,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_New_Entity_Fourth_Positive_Period:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_New_Entity_Fourth_Positive_Period:
  # Cuarto período: quedó fuera de los «3 primeros» y el límite del párrafo primero vuelve. Se
  # compensan 0,70 × 2.000.000,00 = $1,400,000.00 y quedan $600,000.00.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals true
  definition result.positive_base_periods_as_new_entity equals 4
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,400,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $600,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Not_New_Entity_With_Ordinal_Two:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Not_New_Entity_With_Ordinal_Two:
  # El ordinal pequeño no basta: el art. 26.3 ampara a «entidades de nueva creación a que se
  # refiere el artículo 29.1». Con `entity_is_newly_created` en falso el límite se aplica aunque
  # el ordinal sea 2, y se compensa solo el 70 por ciento.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 2
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,400,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $600,000.00
    }]
```

## 9. Art. 26.1, párrafo cuarto: el período de extinción

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Extinction_Period:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Extinction_Period:
  # Período en que se produce la extinción de la entidad, sin reestructuración del Capítulo VII
  # del Título VII (el llamador ya ha descartado esa salvedad al poner el hecho en verdadero):
  # «el límite previsto en este apartado no se aplicará», y se compensan los 2.000.000,00
  # pendientes.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals true
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $2,000,000.00
  assertion result.offset_limit_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Extinction_And_New_Entity_Together:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Extinction_And_New_Entity_Together:
  # Los dos supuestos que levantan el límite a la vez: el párrafo cuarto del art. 26.1 y el
  # apartado 3. La consecuencia es la misma, así que la cadena de excepciones del módulo no puede
  # caer en un `Conflict` ni compensar solo por uno de los dos caminos.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals true
  definition result.positive_base_periods_as_new_entity equals 2
  definition result.period_is_entity_extinction equals true
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $2,000,000.00
  assertion result.offset_limit_applies = false
```

## 10. Art. 26.4: la entidad adquirida

Las circunstancias del apartado 4 son concurrentes. Los umbrales que contiene —«inferior al 25 por
ciento» en la letra b), «los 3 meses anteriores» en la c) 1.º y «superior al 50 por ciento» con «los
2 años posteriores» en la c) 2.º— los califica el llamador antes de entrar al `scope`, así que aquí
se prueba la consecuencia de cada polaridad y de la concurrencia:
`acquirer_prior_participation_below_25_percent` en falso es una participación del 25,00 por ciento o
superior (el valor exacto del umbral queda fuera, porque el texto dice «inferior al 25 por ciento»),
y `entity_inactive_three_months_before_acquisition` en verdadero es la letra c) 1.º cumplida, con los
3 meses exactos ya valorados por quien llama.

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Acquired_Entity_Inactive_Before_Acquisition:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Acquired_Entity_Inactive_Before_Acquisition:
  # Las tres circunstancias del art. 26.4 concurren: adquisición posterior al cierre del período
  # al que corresponde la base negativa, participación del adquirente inferior al 25 por ciento en
  # ese momento, y letra c) 1.º cumplida («no viniera realizando actividad económica alguna dentro
  # de los 3 meses anteriores a la adquisición»). Las bases de la entidad adquirida no se
  # compensan: $0.00 y siguen pendientes íntegras, porque el precepto niega la compensación del
  # período, no la consume.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $1,000,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2023
      -- pending_amount: $1,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals true
  definition result.acquirer_prior_participation_below_25_percent equals true
  definition result.entity_inactive_three_months_before_acquisition equals true
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $0.00
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $1,000,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2023
      -- pending_amount: $1,000,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Acquired_Entity_Asset_Holding:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Acquired_Entity_Asset_Holding:
  # La letra c) 1.º no se cumple pero sí la c) 3.º («entidad patrimonial en los términos
  # establecidos en el apartado 2 del artículo 5»): dentro de la letra c) las circunstancias son
  # alternativas y basta una, así que el art. 26.4 vuelve a impedir la compensación.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $1,000,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2023
      -- pending_amount: $1,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals true
  definition result.acquirer_prior_participation_below_25_percent equals true
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals true
  assertion result.applied_loss_offset = $0.00
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $1,000,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2023
      -- pending_amount: $1,000,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Acquired_Entity_Participation_Twenty_Five_Percent:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Acquired_Entity_Participation_Twenty_Five_Percent:
  # Frontera del 25 por ciento por el lado que no cumple: una participación del 25,00 por ciento
  # no es «inferior al 25 por ciento» (art. 26.4.b, desigualdad estricta, ADR 003 §1.1), así que
  # la letra b) no se cumple, el apartado 4 no concurre y rige el art. 26.1: se compensan
  # 0,70 × 2.000.000,00 = $1,400,000.00 y quedan $600,000.00.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals true
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals true
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,400,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $600,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Acquired_Entity_No_Ownership_After_Period_End:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Acquired_Entity_No_Ownership_After_Period_End:
  # Sin adquisición posterior al cierre del período al que corresponde la base negativa no hay
  # primera circunstancia del art. 26.4, y las otras dos no bastan porque el apartado exige que
  # «concurran»: se aplica el límite del art. 26.1.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals true
  definition result.entity_inactive_three_months_before_acquisition equals true
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,400,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $600,000.00
    }]
```

## 11. Art. 26.1, párrafo tercero: quitas y esperas de un acuerdo con los acreedores

La limitación no alcanza a «el importe de las rentas correspondientes a quitas o esperas», y las
bases que se compensan con ellas no consumen el millón: el techo se compone de los dos tramos que
fija el ADR 025 §2.2, `tramo de quita + max(70 % de la base ordinaria, millón prorrateado)`. Los dos
primeros casos llevan la quita hasta la base previa entera y el resultado no depende del reparto;
los tres siguientes dejan base ordinaria y hacen morder el reparto —uno contra el 70 por ciento,
otro contra el millón del tramo ordinario y otro contra el saldo pendiente—, que es donde las
lecturas se separan.

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Debt_Waiver_All_Base_Unlimited:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Debt_Waiver_All_Base_Unlimited:
  # Todas las rentas del período son de quita o espera: -- debt_waiver_income: $2,000,000.00 con
  # una base previa de $2,000,000.00. La limitación no se aplica a ese importe, así que se
  # compensan los $2,000,000.00 de la base y no el 0,70 × 2.000.000,00 = $1,400,000.00, que es lo
  # que daría un módulo que ignorase el párrafo tercero.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $3,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $2,000,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $2,000,000.00
  assertion result.offset_limit_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Debt_Waiver_Bases_Do_Not_Consume_Million:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Debt_Waiver_Bases_Do_Not_Consume_Million:
  # Rentas de quita por $1,000,000.00 y renta ordinaria por los $200,000.00 que restan de una base
  # previa de $1,200,000.00. Las bases compensadas con la quita «no se tendrán en consideración
  # respecto del importe de 1 millón de euros», así que el millón del párrafo segundo sigue entero
  # para el tramo ordinario: se compensan 1.000.000,00 + 200.000,00 = $1,200,000.00, la base
  # previa completa. Contar la quita dentro del millón dejaría la compensación en 1.000.000,00 y
  # este caso lo delata.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $1,200,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $1,700,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $1,000,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,200,000.00
  assertion result.offset_limit_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Debt_Waiver_Split_Ordinary_Tranche_Binds:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Debt_Waiver_Split_Ordinary_Tranche_Binds:
  # El reparto muerde en el tramo ordinario (ADR 025 §2.2): la base previa es $3,000,000.00, de
  # los que $1,000,000.00 son rentas de quita. El tramo de quita vale 1.000.000,00 y no lleva ni
  # el 70 por ciento ni el millón. La base ordinaria es 3.000.000,00 − 1.000.000,00 = 2.000.000,00,
  # su 70 por ciento es 1.400.000,00 y el millón vale 1.000.000,00, así que manda el 70 por ciento:
  # techo = 1.000.000,00 + 1.400.000,00 = $2,400,000.00.
  # Lecturas rivales: tratar la base entera como ordinaria da max(0,70 × 3.000.000,00 =
  # 2.100.000,00; 1.000.000,00) = $2,100,000.00; restar la quita de la base y no sumarla al techo
  # da $1,400,000.00. Se compensan los $2,400,000.00 del techo y quedan $1,600,000.00.
  # -- prior_taxable_base: $3,000,000.00 (art. 26.1, párrafo primero)
  # -- pending_negative_bases: [2021: $4,000,000.00] (art. 26.1)
  # -- tax_period_days: 365 (art. 26.2 y ADR 011 §7)
  # -- debt_waiver_income: $1,000,000.00 (art. 26.1, párrafo tercero: quita o espera del acuerdo)
  # -- entity_is_newly_created / positive_base_periods_as_new_entity: false / 0 (art. 26.3)
  # -- period_is_entity_extinction: false (art. 26.1, párrafo cuarto)
  # -- ownership_acquired_after_period_end, acquirer_prior_participation_below_25_percent,
  #    entity_inactive_three_months_before_acquisition, entity_is_asset_holding: false × 4 (art. 26.4)
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $3,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $4,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $1,000,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $2,400,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $1,600,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Debt_Waiver_Million_Intact_Under_Ordinary:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Debt_Waiver_Million_Intact_Under_Ordinary:
  # La segunda frase del párrafo tercero, aislada: base previa de $1,500,000.00 con
  # $1,000,000.00 de quita. El tramo de quita es 1.000.000,00; la base ordinaria, 500.000,00, y su
  # 70 por ciento, 350.000,00, que es menor que el millón. Como las bases compensadas con la quita
  # «no se tendrán en consideración respecto del importe de 1 millón de euros», el millón llega
  # entero al tramo ordinario: techo = 1.000.000,00 + 1.000.000,00 = 2.000.000,00, acotado por la
  # base previa de $1,500,000.00. Descontar la quita del millón daría 1.000.000,00 + 350.000,00 =
  # $1,350,000.00 y este caso lo delata.
  # -- prior_taxable_base: $1,500,000.00 (art. 26.1, párrafo primero)
  # -- pending_negative_bases: [2020: $2,000,000.00] (art. 26.1)
  # -- tax_period_days: 365 (art. 26.2 y ADR 011 §7)
  # -- debt_waiver_income: $1,000,000.00 (art. 26.1, párrafo tercero)
  # -- entity_is_newly_created / positive_base_periods_as_new_entity: false / 0 (art. 26.3)
  # -- period_is_entity_extinction: false (art. 26.1, párrafo cuarto)
  # -- los cuatro hechos del art. 26.4, en false
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $1,500,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $1,000,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,500,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $500,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Debt_Waiver_Pending_Binds_Under_Cap:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Debt_Waiver_Pending_Binds_Under_Cap:
  # Mismo techo que el primer caso de reparto —1.000.000,00 + 1.400.000,00 = $2,400,000.00— con
  # un saldo pendiente menor: solo $1,500,000.00. El importe compensado es el pendiente, porque no
  # se puede compensar más base negativa de la que hay (art. 26.1), y el ejercicio queda agotado en
  # `$0.00` sin desaparecer de la lista (ADR 025 §2.4).
  # -- prior_taxable_base: $3,000,000.00 (art. 26.1, párrafo primero)
  # -- pending_negative_bases: [2020: $1,500,000.00] (art. 26.1)
  # -- tax_period_days: 365 (art. 26.2 y ADR 011 §7)
  # -- debt_waiver_income: $1,000,000.00 (art. 26.1, párrafo tercero)
  # -- entity_is_newly_created / positive_base_periods_as_new_entity: false / 0 (art. 26.3)
  # -- period_is_entity_extinction: false (art. 26.1, párrafo cuarto)
  # -- los cuatro hechos del art. 26.4, en false
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $3,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $1,500,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $1,000,000.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $1,500,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $0.00
    }]
```

## 12. Las listas de bases pendientes: vacía, de un elemento, el ejercicio agotado y el tope de la base previa

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Empty_Pending_List:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Empty_Pending_List:
  # Lista vacía: -- pending_negative_bases: []. No hay base negativa que compensar, así que la
  # salida es $0.00 y la lista devuelta sigue vacía; el techo no llega a compararse con nada.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $2,000,000.00
  definition result.pending_negative_bases equals []
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $0.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = []
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Pending_Below_Limit:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Pending_Below_Limit:
  # Dos ejercicios con $300,000.00 y $200,000.00: el total pendiente (500.000,00) está muy por
  # debajo del 0,70 × 10.000.000,00 = $7,000,000.00, así que se compensa todo y no queda saldo. El
  # caso fija que el importe compensado no puede exceder el pendiente aunque el techo lo permita.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $10,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $300,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $200,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $500,000.00
  assertion result.offset_limit_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Offset_Capped_At_Positive_Base:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Offset_Capped_At_Positive_Base:
  # El millón del párrafo segundo es mayor que la base previa: 0,70 × 500.000,00 = $350,000.00 y
  # el millón vale 1.000.000,00, así que el techo son 1.000.000,00, pero solo hay $500,000.00 de
  # renta positiva con la que compensar (art. 26.1, párrafo primero). Se compensan 500.000,00 y
  # quedan 1.500.000,00 pendientes; compensar el millón dejaría la base del período en −500.000,00,
  # que el art. 26 no autoriza (duda D-1 del cierre).
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $500,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $2,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $500,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2022
      -- pending_amount: $1,500,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Remaining_Keeps_Exhausted_Year:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Remaining_Keeps_Exhausted_Year:
  # Forma de la salida con un ejercicio agotado (ADR 025 §2.4): dos bases pendientes,
  # [2020: $300,000.00; 2021: $200,000.00], y una base previa de $400,000.00. El techo es
  # max(0,70 × 400.000,00 = 280.000,00; 1.000.000,00) = $1,000,000.00 y la base previa lo acota a
  # $400,000.00, que es menor que los $500,000.00 pendientes: se compensan $400,000.00.
  # Se imputan primero a la base más antigua (ADR 011 §5): 2020 se agota entero (300.000,00) y a
  # 2021 le quedan 100.000,00 compensados. La salida conserva las dos entradas, en el orden de
  # entrada, con el saldo de cada una y el año agotado en `$0.00`: [2020: $0.00; 2021: $100,000.00].
  # Una salida que borrase el ejercicio agotado devolvería una sola entrada y este caso lo delata.
  # -- prior_taxable_base: $400,000.00 (art. 26.1, párrafo primero)
  # -- pending_negative_bases: [2020: $300,000.00; 2021: $200,000.00] (art. 26.1 y art. 26.5)
  # -- tax_period_days: 365 (art. 26.2 y ADR 011 §7)
  # -- debt_waiver_income: $0.00 (art. 26.1, párrafo tercero)
  # -- entity_is_newly_created / positive_base_periods_as_new_entity: false / 0 (art. 26.3)
  # -- period_is_entity_extinction: false (art. 26.1, párrafo cuarto)
  # -- los cuatro hechos del art. 26.4, en false
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $400,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $300,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $200,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $400,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $0.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $100,000.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Remaining_Keeps_Input_Order_Under_FIFO:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Remaining_Keeps_Input_Order_Under_FIFO:
  # La entrada llega desordenada —[2021: $200,000.00; 2020: $300,000.00]— y la salida la respeta:
  # el mapa es posicional sobre la entrada, no una lista reordenada por año (ADR 025 §2.4.1).
  # La base previa es $350,000.00, el techo max(245.000,00; 1.000.000,00) = $1,000,000.00 y el
  # importe compensado lo acota la base, que es menor que los $500,000.00 pendientes: $350,000.00.
  # El FIFO va por año de generación, del más antiguo al más reciente: 2020 se lleva sus
  # 300.000,00 enteros y a 2021 le quedan 50.000,00 compensados. Salida, en el orden de entrada:
  # [2021: $150,000.00; 2020: $0.00]. Un módulo que imputara por orden de lista agotaría 2021 antes
  # y devolvería [2021: $0.00; 2020: $150,000.00]; uno que reordenara la salida devolvería el par
  # al revés.
  # -- prior_taxable_base: $350,000.00 (art. 26.1, párrafo primero)
  # -- pending_negative_bases: [2021: $200,000.00; 2020: $300,000.00] (art. 26.1 y art. 26.5)
  # -- tax_period_days: 365 (art. 26.2 y ADR 011 §7)
  # -- debt_waiver_income: $0.00 (art. 26.1, párrafo tercero)
  # -- entity_is_newly_created / positive_base_periods_as_new_entity: false / 0 (art. 26.3)
  # -- period_is_entity_extinction: false (art. 26.1, párrafo cuarto)
  # -- los cuatro hechos del art. 26.4, en false
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $350,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $200,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $300,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $350,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2021
      -- pending_amount: $150,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $0.00
    }]
```

```catala
#[test]
declaration scope Test_Oracle_IS_W4IS05_Remaining_Two_Entries_Same_Year:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Oracle_IS_W4IS05_Remaining_Two_Entries_Same_Year:
  # Dos entradas del mismo ejercicio: [2020: $400,000.00; 2020: $400,000.00]. La base previa es
  # $1,000,000.00, el techo max(700.000,00; 1.000.000,00) = $1,000,000.00 y el pendiente total
  # 800.000,00, que es el menor de los tres: se compensa $800,000.00. Las dos entradas se agotan y
  # las dos siguen en la salida con `$0.00`, una por elemento y en el orden de entrada: el importe
  # compensado se descuenta una sola vez (ADR 025 §2.4.3), no una vez por entrada.
  # -- prior_taxable_base: $1,000,000.00 (art. 26.1, párrafo primero)
  # -- pending_negative_bases: [2020: $400,000.00; 2020: $400,000.00] (art. 26.1 y art. 26.5)
  # -- tax_period_days: 365 (art. 26.2 y ADR 011 §7)
  # -- debt_waiver_income: $0.00 (art. 26.1, párrafo tercero)
  # -- entity_is_newly_created / positive_base_periods_as_new_entity: false / 0 (art. 26.3)
  # -- period_is_entity_extinction: false (art. 26.1, párrafo cuarto)
  # -- los cuatro hechos del art. 26.4, en false
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $1,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $400,000.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $400,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.applied_loss_offset = $800,000.00
  assertion result.offset_limit_applies = true
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $0.00
    };
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2020
      -- pending_amount: $0.00
    }]

#[test]
declaration scope Test_Lis_Loss_Offset_Tres_Bases_Mismo_Ejercicio_Residuo_De_Centimo_Oracle:
  output result scope Lis_loss_offset.LisLossOffset

scope Test_Lis_Loss_Offset_Tres_Bases_Mismo_Ejercicio_Residuo_De_Centimo_Oracle:
  # Art. 26.1 y 26.5: el reparto por elemento asigna el céntimo residual sin alterar el total.
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $1.00
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  definition result.pending_negative_bases equals
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1.00 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $1.00 }]
  assertion result.applied_loss_offset = $1.00
  assertion result.remaining_negative_bases =
    [Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.67 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.67 }
    ; Lis_loss_offset.LisNegativeBaseCarryforward { -- generation_tax_year: 2020 -- pending_amount: $0.66 }]

```

## 13. Cobertura de umbrales, clases de entrada y lo que no se puede probar aquí

**Umbrales del ticket.** `$0` se prueba en `$0` (base previa nula) y en `$0.01`; el punto negativo
no es una base imponible (§7). `$1,000,000.00` se prueba en `$999,999.99`, `$1,000,000.00` y
`$1,000,000.01` (§4), y además como suelo frente al 70 por ciento (§5) y prorrateado por días (§6).
El 70 por ciento se prueba en el importe exacto que produce, con las dos ramas del máximo (§4 y §5).

**Umbrales que el módulo no calcula.** El 25 por ciento, el 50 por ciento, los 3 meses y los 2 años
del art. 26.4 entran al `scope` ya calificados
(`acquirer_prior_participation_below_25_percent`,
`entity_inactive_three_months_before_acquisition`); no se recibe la cifra de negocios de
los 2 años posteriores, y por eso aquí solo se prueba la consecuencia de cada polaridad y de la
concurrencia (§10). La frontera literal queda documentada: 24,99 por ciento cumple «inferior al 25
por ciento» y 25,00 por ciento no; 49,99 por ciento no cumple «superior al 50 por ciento» y 50,01 sí;
los 3 meses exactos y los 2 años exactos los valora el llamador al poner el hecho. Es la duda D-6
del cierre.

**Clases de entrada del ticket (`negative_money`, `empty_and_singleton_list`).** `negative_money`:
la base previa de −$1,000.00 de §7. `empty_and_singleton_list`: la lista vacía de §12, las listas de
un solo elemento de §4, §5, §6, §8, §9, §10 y §11, y las listas de dos elementos de §7 y §12 (que
son, además, las que prueban la forma de la salida). `zero_divisor`: aunque el ticket no la declara,
el divisor del art. 26.2 está cubierto con `tax_period_days = 0` en §6. `boundary_dates`: no
procede, porque el `scope` no recibe ninguna fecha; la duración del período entra como días
(`tax_period_days`, ADR 011 §7) y el fin de mes y el 29 de febrero los resuelve el llamador al
contarlos.

**Lo que no se puede aseverar.** Los cinco `internal` de la spec
(`total_pending_negative_bases`, `offset_limit_rate`, `percentage_limit`, `million_euro_limit`,
`applicable_offset_limit`) no se leen desde un test de Catala: se prueban por sus consecuencias en
`applied_loss_offset`. `offset_limit_applies` se asevera ya con el contrato del ADR 025 §2.5:
`false` en el período de extinción (§9), `false` en los tres primeros períodos con base positiva de
una entidad de nueva creación (§8) y `true` en el resto, **también** cuando el pendiente ya cabe
bajo el techo y el límite no recorta nada (§12) o cuando la base previa es nula o negativa (§7). No
se asevera en los dos casos del art. 26.4 (§10): allí la compensación es `$0.00` por la concurrencia
del apartado y no por el techo, y tanto «el límite procede y no hay nada que compensar» como «no
procede» son defendibles con el texto; el ADR 025 §2.5 ampara no aseverar donde el régimen es
ambiguo. `remaining_negative_bases` se asevera con el contrato del ADR 025 §2.4 en las tres formas
que el texto obliga a distinguir: listas intactas cuando no se compensa nada (§7, §10), una entrada
por elemento del saldo con el ejercicio agotado en `$0.00` (§11 y §12), y el orden de entrada
preservado aunque la entrada llegue desordenada (§12).

**Errores que esta red evita.** Un `clerk test` sobre este fichero no puede dar «0 fallos sobre cero
casos»: los treinta y seis escenarios llevan el atributo exacto `#[test]` dentro de un bloque `catala`.
Ningún `money` del fichero lleva tres decimales ni el literal `€`, y ningún importe intermedio se
encadena: los dos límites se escriben ya redondeados porque son importes legales (ADR 003 §3.c.2).

## 14. Las cinco dudas del cierre, ya decididas, y las dos notas que quedan

El ADR 025 §2 arbitró el cruce desde el BOE y decidió las cinco dudas que esta sección escalaba en la
revisión anterior. **Ninguna se reabre aquí**; el fichero adopta la lectura decidida. Las decisiones
están también en `docs/ticket_reports/W4-IS-05__oracle.json`.

- **D-1, decidida (ADR 025 §2.1).** El importe compensado nunca excede `max($0, prior_taxable_base)`:
  el párrafo segundo dice cuántas bases negativas entran, no contra qué, y la compensación se hace
  «con las rentas positivas». Con base previa `$0.00` o negativa no hay renta y no se compensa nada
  (`Zero_Prior_Base_Keeps_Bases_Pending`, `Negative_Prior_Base`, `Offset_Capped_At_Positive_Base`).
- **D-2, decidida (ADR 025 §2.3).** El art. 26.3 levanta solo el 70 por ciento del párrafo primero; el
  millón del párrafo segundo y su prorrateo siguen rigiendo en los tres primeros períodos con base
  positiva (`New_Entity_First_Positive_Period`, `New_Entity_Third_Positive_Period` → $1,000,000.00).
  El contraste con el párrafo cuarto del art. 26.1 —que dice «el límite previsto en este apartado»,
  sin «primer párrafo»— es el que sostiene la diferencia con el período de extinción.
- **D-3, decidida (ADR 025 §2.5).** `offset_limit_applies` publica la procedencia del límite del
  primer párrafo: `false` en la extinción y en los tres primeros períodos de la entidad de nueva
  creación, `true` en el resto, también cuando el pendiente ya cabe y el límite no recorta nada.
- **D-4, decidida (ADR 025 §2.4).** `remaining_negative_bases` es el mapa posicional de la entrada:
  una entrada por elemento, en el orden de entrada, con el saldo acotado en `$0.00` y el ejercicio
  agotado dentro de la lista; la compensación se imputa por año de generación y se descuenta una sola
  vez (`Remaining_Keeps_Exhausted_Year`, `Remaining_Keeps_Input_Order_Under_FIFO`,
  `Remaining_Two_Entries_Same_Year`).
- **D-5, decidida (ADR 025 §2.2).** El techo se reparte en dos tramos: el de quita, sin límite y
  acotado solo en la base previa, y el ordinario, con `max(70 %, millón)` y el millón entero. Los tres
  casos nuevos de §11 prueban el reparto cuando muerde (`Debt_Waiver_Split_Ordinary_Tranche_Binds`,
  `Debt_Waiver_Million_Intact_Under_Ordinary`, `Debt_Waiver_Pending_Binds_Under_Cap`).

Quedan dos notas que no son discrepancias entre la spec y la ley, sino límites del módulo:

- **D-6 (severidad media, sin ADR).** Los umbrales del 25 por ciento, del 50 por ciento, de los 3
  meses y de los 2 años del art. 26.4 no se pueden probar en el módulo: llegan como hechos ya
  calificados y falta el INCN posterior a la adquisición. La frontera literal queda documentada en §13
  y la aplica quien llama al `scope`.
- **D-7 (severidad baja, sin ADR).** `tax_period_days` no tiene cota superior en la spec y el art.
  26.2 solo prorratea períodos «de duración inferior al año»; el período impositivo coincide con el
  ejercicio económico (art. 27.1) y el ejercicio no pasa de doce meses (art. 34.3 del Código de
  Comercio, que no está en `sources/`). Este fichero no prueba ningún período de más de 366 días.

**Redondeo del reparto por elemento.** El residuo de céntimos se asigna al último elemento del
mismo ejercicio en el orden de entrada. `Test_Lis_Loss_Offset_Tres_Bases_Mismo_Ejercicio_Residuo_De_Centimo_Oracle`
prueba tres saldos de `$1.00` y `$1.00` compensado: dos elementos absorben `$0.33` y el último `$0.34`,
de modo que quedan `$0.67`, `$0.67` y `$0.66` y el saldo agregado conserva exactamente los `$2.00`.
La misma regla hace que el reparto proporcional de entradas duplicadas de `Remaining_Two_Entries_Same_Year`
no descuente el límite una vez por elemento.

## DA 15.ª.1 y art. 26.1

Con base y saldo de ocho millones, los tres porcentajes dan 5,6, 4 y 2 millones.
El millón queda por debajo de los tres importes. Se comprueba también el saldo por ejercicio.

```catala
#[test]
declaration scope Oracle_W4IS05_Turnover_Zero:
  output result scope Lis_loss_offset.LisLossOffset
scope Oracle_W4IS05_Turnover_Zero:
  definition result.net_turnover_previous_twelve_months equals $0.00
  definition result.prior_taxable_base equals $8,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $8,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.offset_limit_applies
  assertion result.applied_loss_offset = $5,600,000.00
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $2,400,000.00
    }]

#[test]
declaration scope Oracle_W4IS05_Turnover_Below20:
  output result scope Lis_loss_offset.LisLossOffset
scope Oracle_W4IS05_Turnover_Below20:
  definition result.net_turnover_previous_twelve_months equals $19,999,999.99
  definition result.prior_taxable_base equals $8,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $8,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.offset_limit_applies
  assertion result.applied_loss_offset = $5,600,000.00
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $2,400,000.00
    }]

#[test]
declaration scope Oracle_W4IS05_Turnover_At20:
  output result scope Lis_loss_offset.LisLossOffset
scope Oracle_W4IS05_Turnover_At20:
  definition result.net_turnover_previous_twelve_months equals $20,000,000.00
  definition result.prior_taxable_base equals $8,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $8,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.offset_limit_applies
  assertion result.applied_loss_offset = $4,000,000.00
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $4,000,000.00
    }]

#[test]
declaration scope Oracle_W4IS05_Turnover_Above20:
  output result scope Lis_loss_offset.LisLossOffset
scope Oracle_W4IS05_Turnover_Above20:
  definition result.net_turnover_previous_twelve_months equals $20,000,000.01
  definition result.prior_taxable_base equals $8,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $8,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.offset_limit_applies
  assertion result.applied_loss_offset = $4,000,000.00
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $4,000,000.00
    }]

#[test]
declaration scope Oracle_W4IS05_Turnover_Below60:
  output result scope Lis_loss_offset.LisLossOffset
scope Oracle_W4IS05_Turnover_Below60:
  definition result.net_turnover_previous_twelve_months equals $59,999,999.99
  definition result.prior_taxable_base equals $8,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $8,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.offset_limit_applies
  assertion result.applied_loss_offset = $4,000,000.00
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $4,000,000.00
    }]

#[test]
declaration scope Oracle_W4IS05_Turnover_At60:
  output result scope Lis_loss_offset.LisLossOffset
scope Oracle_W4IS05_Turnover_At60:
  definition result.net_turnover_previous_twelve_months equals $60,000,000.00
  definition result.prior_taxable_base equals $8,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $8,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.offset_limit_applies
  assertion result.applied_loss_offset = $2,000,000.00
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $6,000,000.00
    }]

#[test]
declaration scope Oracle_W4IS05_Turnover_Above60:
  output result scope Lis_loss_offset.LisLossOffset
scope Oracle_W4IS05_Turnover_Above60:
  definition result.net_turnover_previous_twelve_months equals $60,000,000.01
  definition result.prior_taxable_base equals $8,000,000.00
  definition result.pending_negative_bases equals [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $8,000,000.00
    }]
  definition result.tax_period_days equals 365
  definition result.entity_is_newly_created equals false
  definition result.positive_base_periods_as_new_entity equals 0
  definition result.period_is_entity_extinction equals false
  definition result.debt_waiver_income equals $0.00
  definition result.ownership_acquired_after_period_end equals false
  definition result.acquirer_prior_participation_below_25_percent equals false
  definition result.entity_inactive_three_months_before_acquisition equals false
  definition result.entity_is_asset_holding equals false
  assertion result.offset_limit_applies
  assertion result.applied_loss_offset = $2,000,000.00
  assertion result.remaining_negative_bases = [
    Lis_loss_offset.LisNegativeBaseCarryforward {
      -- generation_tax_year: 2025
      -- pending_amount: $6,000,000.00
    }]
```
