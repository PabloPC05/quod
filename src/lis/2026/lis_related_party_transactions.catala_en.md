> Module Lis_related_party_transactions
> Using Fiscal_types

# W4-IS-04 — Operaciones vinculadas: límite de gastos financieros, valoración y ajuste del art. 18.11

El módulo cubre el art. 16 de la Ley 27/2014 —la limitación de la deducibilidad de los gastos
financieros netos: el 30 por ciento del beneficio operativo con el suelo de 1 millón de euros,
prorrateado cuando el período impositivo dura menos de un año, y las excepciones subjetiva y
temporal del apartado 6—, el art. 17 —la integración de la diferencia del apartado 5, el exceso de
la reducción de capital con devolución de aportaciones del apartado 6, la distribución de la prima
de emisión del apartado 7 y la exclusión del apartado 10— y el art. 18 —la documentación específica
del apartado 3, la presunción de valor de mercado en los servicios del socio profesional del
apartado 6 y el reparto de la diferencia del apartado 11—. La remisión del art. 41 LIRPF se lee por
su contenido y no por su número (ADR 011 §6): en la LIS vigente los arts. 17 y 18 son los de
valoración de operaciones vinculadas, y el valor de mercado entra aquí del llamador.

Texto literal copiado sin modificar de `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (norma
`LIS_27_2014` del `sources/MANIFEST.json`, `BOE-A-2014-12328`, commit
`c6bcc005446b5bcac10ac4994040d0e6d7af09c1`, líneas 830 a 1102) y de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (norma `LIRPF_35_2006`, `BOE-A-2006-20764`,
commit `688dc2066620c95c604b1d2673bcc8e1b8c5386b`, línea 1692). Las ocho notas de consolidación del
BOE (`<small>Se modifica…`) van sin el `>` inicial: fuera de las directivas `> Module` y
`> Using`, un `>` inicial es una directiva de módulo en Catala 1.3.2.

Decisiones de modelado que el texto legal no cierra y que se aplican aquí:

1. **Redondeo único (ADR 003 §3.d).** Toda magnitud compuesta de más de una operación —el
   prorrateo del millón por días, los porcentajes que reparten la diferencia del art. 18.11— se
   arrastra en `decimal` y se convierte a `money` una sola vez, al cerrar la expresión. No hay
   ningún `internal … content money` entre dos operaciones, y un producto de un porcentaje por un
   importe legal (`operating_profit * 30%`) es un único redondeo al céntimo.
2. **El beneficio operativo entra ya determinado (art. 16.1, párrafo tercero).** El precepto lo
   define «a partir del resultado de explotación de la cuenta de pérdidas y ganancias del
   ejercicio determinado de acuerdo con el Código de Comercio», con una lista de eliminaciones y
   adiciones que remite al Código de Comercio, que no está fijado en `sources/`. Por eso
   `operating_profit` es una entrada y el contrato dice que el llamador aplica esas eliminaciones
   y adiciones.
3. **El límite aplicable es el mayor del 30 por ciento y del millón de euros (art. 16.1).** El
   párrafo primero fija el techo del 30 por ciento del beneficio operativo y el párrafo cuarto
   añade que «En todo caso, serán deducibles gastos financieros netos del período impositivo por
   importe de 1 millón de euros»: el millón es un suelo de deducción, así que el límite con el que
   se compara el gasto es `Money.max` de los dos.
4. **El año del art. 16.4 son 365 días.** El apartado 4 prorratea el millón «por la proporción
   existente entre la duración del período impositivo respecto del año» y no dice cómo se mide el
   año. Se toma 365 días, que es el año natural de un ejercicio no bisiesto, y el prorrateo solo
   se aplica cuando el período dura menos de 365 días: 365 días o más dan el millón íntegro,
   porque el apartado 4 exige que el período sea «inferior al año».
5. **El límite adicional del art. 16.5 coincide con el del art. 16.1 con esta interfaz.** El
   apartado 5 añade un límite del 30 por ciento «del beneficio operativo de la propia entidad que
   realizó dicha adquisición» para los gastos de la deuda de adquisición de participaciones, y
   precisa que esos gastos «se tendrán en cuenta, igualmente, en el límite a que se refiere el
   apartado 1». La interfaz recibe un solo `operating_profit` y una sola bolsa de gastos, así que
   el límite adicional coincide con `thirty_percent_limit`. La excepción del párrafo tercero —no
   se aplica si la adquisición se financia con deuda «como máximo, en un 70 por ciento del precio
   de adquisición»— entra como hecho del llamador en
   `acquisition_debt_at_most_70_percent_of_price`, que por eso no altera ningún importe: es el
   hecho que decide si el apartado 5 se aplica, y aplicado o no el límite es el mismo.
6. **Las excepciones del art. 16.6 se modelan con `label`/`exception` (AGENTS.md §1.2).** Las
   entidades de crédito y aseguradoras y el período impositivo en que se extingue la entidad no
   están sujetos a la limitación; la segunda se encadena a la primera y no se escribe como
   condición negativa del límite. La extinción por operación de reestructuración es un hecho del
   llamador: si la extinción deriva de una reestructuración, no marca
   `period_is_entity_extinction`.
7. **Suelo `$0` solo donde la ley lo pone (ADR 003 §4.1 y ADR 025 §1.6).** El art. 16.1 acota el
   gasto deducible y el remanente de límite, el art. 17.6 integra «el exceso» del valor de mercado
   sobre el valor fiscal y el art. 18.11 reparte una diferencia que ya es no negativa; los cuatro
   llevan suelo `$0`. El art. 17.5, en cambio, integra «la diferencia» sin acotarla: el precepto
   integra una diferencia y no una deducción, y el suelo de ADR 003 §4.1 alcanza a las deducciones
   y a los importes que la ley no permite negativos, no a toda salida en `money`. Una diferencia
   negativa es una renta negativa y el módulo la conserva para que el error de quien llama se vea.
8. **Art. 17.6, párrafo primero, con el art. 17.10 dentro del `scope` (ADR 025 §1.4).** El `scope`
   modela la reducción de capital con devolución de aportaciones —«el exceso del valor de mercado
   de los elementos recibidos sobre el valor fiscal de la participación»— y aplica el apartado 10
   como excepción encadenada con `label`/`exception`, devolviendo `$0.00`, que es lo que el precepto
   dice: «no determinará para los socios rentas, positivas o negativas, integrables en la base
   imponible». La distribución de beneficios del art. 17.7 y la prima de emisión del párrafo segundo
   del art. 17.6 quedan **fuera del `scope`**: ningún hecho de la interfaz los distingue de la
   reducción de aportaciones.
9. **Art. 18.3: la documentación tiene tres estados, no dos (ADR 025 §1.1).**
   `specific_documentation_required` es la exigibilidad de la documentación del párrafo primero —el
   objeto que el precepto llama «la documentación específica»— y vale verdadero también cuando el
   contenido exigido es el simplificado del párrafo segundo; solo es falso en los supuestos del
   párrafo cuarto («La documentación específica no será exigible»). `simplified_documentation_required`
   dice si el contenido exigido es el simplificado, de modo que las dos salidas no son excluyentes. El
   contenido simplificado alcanza a la cifra de negocios «inferior a 45 millones de euros»
   —estrictamente inferior; la de la persona o entidad vinculada que documenta, consolidada si
   integra un grupo (ADR 025 §1.2)— y el párrafo tercero lo excluye para cinco clases de
   operaciones, que entran como hechos del llamador porque su calificación no se deduce del texto.
   De los cuatro supuestos del párrafo cuarto la interfaz recoge dos: el mismo grupo de
   consolidación fiscal (letra a) y la contraprestación que «no supere los 250.000 euros» (letra
   d). La exención se ancla en el importe igual o menor y la exigencia empieza en el céntimo
   siguiente.
10. **Art. 18.6: dónde es estricto el corte y dónde no, y qué queda en el llamador (ADR 025
    §1.3).** La letra a) exige «más del 75 por ciento» de los ingresos por actividades profesionales
    y la letra b) que la retribución de todos los socios-profesionales «no sea inferior al 75 por
    ciento» del resultado previo; la letra c) 2.º exige que la retribución de cada socio «no sea
    inferior a 1,5 veces el salario medio» de los asalariados con funciones análogas y, «en
    ausencia de estos últimos», a «5 veces el Indicador Público de Renta de Efectos Múltiples». Los
    dos primeros cortes se comparan en `decimal` y los dos últimos en `money`; el IPREM y el salario
    medio son datos del llamador. Los dos requisitos **cualitativos** —los «medios materiales y
    humanos adecuados» del segundo inciso de la letra a) y los criterios «por escrito» de la letra
    c) 1.º— son precondiciones del llamador (ADR 003 §4.4): el `scope` publica el resultado de los
    tres requisitos cuantitativos y se invoca una vez por socio, que es lo que significa el último
    párrafo («no impedirá la aplicación … a los restantes socios-profesionales»).
11. **Art. 18.11: qué publica cada salida.** La diferencia a favor del socio es, para la entidad,
    retribución de fondos propios en su totalidad (letra a): la parte que corresponde al
    porcentaje de participación es además «participación en beneficios para el socio» y el resto
    es «utilidad percibida» por su condición de socio (art. 25.1.d LIRPF). La diferencia a favor de
    la entidad (letra b) es, en la parte del porcentaje, «aportación del socio o partícipe a los
    fondos propios», que aumenta el valor de adquisición de su participación y no es renta, y en el
    resto es «renta para la entidad, y de liberalidad para el socio o partícipe». El porcentaje de
    participación se acota en `[0, 1]` (ADR 003 §3.e.2). **Convenio de signo (ADR 025 §1.5):**
    `agreed_value` es la contraprestación que la entidad paga al socio y `market_value` el valor de
    mercado de esa misma prestación, así que la diferencia es `agreed_value - market_value`,
    positiva cuando está «a favor del socio o partícipe» (letra a) y negativa cuando está «a favor
    de la entidad» (letra b). El precepto es simétrico y no fija convenio; se elige este porque la
    operación se lee desde la entidad que declara, y sin él el signo de las cuatro salidas sería
    indeterminado. **Reparto aditivo, en las dos letras.** La nota de redondeo congelada del ticket
    (`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-04`) fija la descomposición: «la parte que
    corresponde al porcentaje de participación es `diferencia × porcentaje` (un producto sobre `money`)
    y el resto es una resta exacta, de modo que los dos tramos suman la diferencia sin redondeo
    adicional». Se aplica a la letra a) (participación en beneficios más utilidad percibida) y a la
    letra b) (aportación a fondos propios más liberalidad): el tramo del porcentaje es el único
    producto y el tramo complementario se obtiene **restando** ese tramo de la diferencia, nunca con
    un segundo producto independiente. Con una diferencia de `$0.03` al 50 por ciento los dos tramos
    suman `$0.03` (`$0.02 + $0.01`) y no `$0.04` (`$0.02 + $0.02`), que es lo que daban los dos
    productos separados.
12. **`net_financial_expenses` llega ya depurado (ADR 025 §1.7).** El art. 16.1 define los gastos
    financieros netos «excluidos aquellos gastos no deducibles a que se refieren las letras g) y h)
    del artículo 15 y el artículo 15 bis de esta ley»: son gastos no deducibles por su naturaleza,
    los modela `Lis_non_deductible_expenses` (`W4-IS-03`) y el llamador los excluye antes de
    invocar este `scope`. Volver a restarlos aquí sería una doble minoración del mismo importe.
13. **Fuera de este módulo, y documentado en el ADR 011 §6:** el art. 18.1 y 18.2 (definición de
    vinculación y de grupo, que entran como hechos del llamador), el art. 18.4 y 18.5 (métodos de
    valoración: el valor de mercado llega ya determinado), el art. 18.7 (acuerdos de reparto de
    costes), el art. 18.8 (establecimientos permanentes), el art. 18.9 (acuerdos previos de
    valoración), el art. 18.12 (comprobación), el art. 18.13 (infracciones y sanciones) y el
    art. 18.14 (efectos en otros impuestos).

### Artículo 16. Limitación en la deducibilidad de gastos financieros.

1\. Los gastos financieros netos serán deducibles con el límite del 30 por ciento del beneficio operativo del ejercicio.

A estos efectos, se entenderá por gastos financieros netos el exceso de gastos financieros respecto de los ingresos derivados de la cesión a terceros de capitales propios devengados en el período impositivo, excluidos aquellos gastos no deducibles a que se refieren las letras g) y h) del artículo 15 y el artículo 15 bis de esta ley.

El beneficio operativo se determinará a partir del resultado de explotación de la cuenta de pérdidas y ganancias del ejercicio determinado de acuerdo con el Código de Comercio y demás normativa contable de desarrollo, eliminando la amortización del inmovilizado, la imputación de subvenciones de inmovilizado no financiero y otras, el deterioro y resultado por enajenaciones de inmovilizado, y adicionando los ingresos financieros de participaciones en instrumentos de patrimonio, siempre que se correspondan con dividendos o participaciones en beneficios de entidades en las que el porcentaje de participación, directo o indirecto, sea al menos el 5 por ciento, excepto que dichas participaciones hayan sido adquiridas con deudas cuyos gastos financieros no resulten deducibles por aplicación de la letra h) del apartado 1 del artículo 15 de esta ley. En ningún caso, formarán parte del beneficio operativo los ingresos, gastos o rentas que no se hubieran integrado en la base imponible de este Impuesto.

En todo caso, serán deducibles gastos financieros netos del período impositivo por importe de 1 millón de euros.

Los gastos financieros netos que no hayan sido objeto de deducción podrán deducirse en los períodos impositivos siguientes, conjuntamente con los del período impositivo correspondiente, y con el límite previsto en este apartado.

2\. En el caso de que los gastos financieros netos del período impositivo no alcanzaran el límite establecido en el apartado 1 de este artículo, la diferencia entre el citado límite y los gastos financieros netos del período impositivo se adicionará al límite previsto en el apartado 1 de este artículo, respecto de la deducción de gastos financieros netos en los períodos impositivos que concluyan en los cinco años inmediatos y sucesivos, hasta que se deduzca dicha diferencia.

3\. Los gastos financieros netos imputados a los socios de las entidades que tributen con arreglo a lo establecido en el artículo 43 de esta Ley se tendrán en cuenta por aquellos a los efectos de la aplicación del límite previsto en este artículo.

4\. Si el período impositivo de la entidad tuviera una duración inferior al año, el importe previsto en el párrafo cuarto del apartado 1 de este artículo será el resultado de multiplicar 1 millón de euros por la proporción existente entre la duración del período impositivo respecto del año.

5\. A los efectos de lo previsto en este artículo, los gastos financieros derivados de deudas destinadas a la adquisición de participaciones en el capital o fondos propios de cualquier tipo de entidades se deducirán con el límite adicional del 30 por ciento del beneficio operativo de la propia entidad que realizó dicha adquisición, sin incluir en dicho beneficio operativo el correspondiente a cualquier entidad que se fusione con aquella en los 4 años posteriores a dicha adquisición, cuando la fusión no aplique el régimen fiscal especial previsto en el capítulo VII del título VII de esta Ley. Estos gastos financieros se tendrán en cuenta, igualmente, en el límite a que se refiere el apartado 1 de este artículo.

Los gastos financieros no deducibles que resulten de la aplicación de lo dispuesto en este apartado serán deducibles en períodos impositivos siguientes con el límite previsto en este apartado y en el apartado 1 de este artículo.

El límite previsto en este apartado no resultará de aplicación en el período impositivo en que se adquieran las participaciones en el capital o fondos propios de entidades si la adquisición se financia con deuda, como máximo, en un 70 por ciento del precio de adquisición. Asimismo, este límite no se aplicará en los períodos impositivos siguientes siempre que el importe de esa deuda se minore, desde el momento de la adquisición, al menos en la parte proporcional que corresponda a cada uno de los ocho años siguientes, hasta que la deuda alcance el 30 por ciento del precio de adquisición.

6\. La limitación prevista en este artículo no resultará de aplicación:

a) A las entidades de crédito y aseguradoras. A estos efectos, recibirán el tratamiento de las entidades de crédito aquellas entidades cuyos derechos de voto correspondan, directa o indirectamente, íntegramente a aquellas, y cuya única actividad consista en la emisión y colocación en el mercado de instrumentos financieros para reforzar el capital regulatorio y la financiación de tales entidades.

b) En el período impositivo en que se produzca la extinción de la entidad, salvo que la misma sea consecuencia de una operación de reestructuración.

<small>Se modifica, con efectos para los periodos impositivos que se inicien a partir del 1 de enero de 2024, por la disposición final 5 de la Ley 13/2023, de 24 de mayo. [Ref. BOE-A-2023-12204#df-5](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-12204)</small>

<small>Se modifica el apartado 1 por el art. 1.2 de la Ley 5/2022, de 9 de marzo. [Ref. BOE-A-2022-3712#ap](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-3712), con efectos para los períodos impositivos que se inicien a partir del 1 de enero de 2020 y que no hayan concluido a su entrada en vigor.</small>

<small>Se modifica el apartado 1 por el art. 1.2 del Real Decreto-ley 4/2021, de 9 de marzo. [Ref. BOE-A-2021-3697#ap](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-3697)</small>

<small>Esta modificación tendrá efectos para los períodos impositivos que se inicien a partir del 1 de enero de 2020 y que no hayan concluido a la entrada en vigor del citado Real Decreto-ley.</small>

<small>Se modifica el apartado 1 por el art. 65.1 de la Ley 11/2020, de 30 de diciembre. [Ref. BOE-A-2020-17339#a6-7](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-17339), con efectos para los períodos impositivos que se inicien a partir de 1 de enero de 2021 que no hayan concluido a la entrada en vigor de esta Ley.</small>

### CAPÍTULO III. Reglas de valoración

### Artículo 17. Regla general y reglas especiales de valoración en los supuestos de transmisiones lucrativas y societarias.

1\. Los elementos patrimoniales se valorarán de acuerdo con los criterios previstos en el Código de Comercio, corregidos por la aplicación de los preceptos establecidos en esta Ley.

No obstante, las variaciones de valor originadas por aplicación del criterio del valor razonable no tendrán efectos fiscales mientras no deban imputarse a la cuenta de pérdidas y ganancias, sin perjuicio de lo señalado en la letra l) del artículo 15 de esta Ley, o mientras no deban imputarse a una cuenta de reservas si así lo establece una norma legal o reglamentaria. El importe de las revalorizaciones contables no se integrará en la base imponible, excepto cuando se lleven a cabo en virtud de normas legales o reglamentarias que obliguen a incluir su importe en la cuenta de pérdidas y ganancias. El importe de la revalorización no integrada en la base imponible no determinará un mayor valor, a efectos fiscales, de los elementos revalorizados.

2\. Las operaciones de aumento de capital o fondos propios por compensación de créditos se valorarán fiscalmente por el importe de dicho aumento desde el punto de vista mercantil, con independencia de cuál sea la valoración contable.

3\. Los elementos patrimoniales transmitidos en virtud de fusión y escisión total o parcial, se valorarán, en sede de las entidades y de sus socios, de acuerdo con lo establecido en el Capítulo VII del Título VII de esta Ley.

Los elementos patrimoniales aportados a entidades y los valores recibidos en contraprestación, así como los valores adquiridos por canje, se valorarán de acuerdo con lo establecido en el Capítulo VII del Título VII de esta Ley.

No obstante, en caso de no resultar de aplicación el régimen establecido en el Capítulo VII del Título VII de esta Ley en cualquiera de las operaciones mencionadas en este apartado, los referidos elementos patrimoniales se valorarán de acuerdo con lo establecido en el apartado siguiente.

4\. Se valorarán por su valor de mercado los siguientes elementos patrimoniales:

a) Los transmitidos o adquiridos a título lucrativo. No tendrán esta consideración las subvenciones.

b) Los aportados a entidades y los valores recibidos en contraprestación, salvo que resulte de aplicación el régimen previsto en el Capítulo VII del Título VII de esta Ley o bien que resulte de aplicación el apartado 2 anterior.

c) Los transmitidos a los socios por causa de disolución, separación de éstos, reducción del capital con devolución de aportaciones, reparto de la prima de emisión y distribución de beneficios.

d) Los transmitidos en virtud de fusión, y escisión total o parcial, salvo que resulte de aplicación el régimen previsto en el Capítulo VII del Título VII de esta Ley.

e) Los adquiridos por permuta.

f) Los adquiridos por canje o conversión, salvo que resulte de aplicación el régimen previsto en el Capítulo VII del Título VII de esta Ley.

Se entenderá por valor de mercado el que hubiera sido acordado entre partes independientes, pudiendo admitirse cualquiera de los métodos previstos en el artículo 18.4 de esta Ley.

5\. En los supuestos previstos en las letras a), b), c) y d) del apartado anterior, la entidad transmitente integrará en su base imponible la diferencia entre el valor de mercado de los elementos transmitidos y su valor fiscal. No obstante, en el supuesto de aumento de capital o fondos propios por compensación de créditos, la entidad transmitente integrará en su base imponible la diferencia entre el importe del aumento de capital o fondos propios, en la proporción que le corresponda, y el valor fiscal del crédito capitalizado.

En los supuestos previstos en las letras e) y f) del apartado anterior, las entidades integrarán en la base imponible la diferencia entre el valor de mercado de los elementos adquiridos y el valor fiscal de los entregados.

En la adquisición a título lucrativo, la entidad adquirente integrará en su base imponible el valor de mercado del elemento patrimonial adquirido.

La integración en la base imponible de las rentas a las que se refiere este artículo se efectuará en el período impositivo en el que se realicen las operaciones de las que derivan dichas rentas.

6\. En la reducción de capital con devolución de aportaciones se integrará en la base imponible de los socios el exceso del valor de mercado de los elementos recibidos sobre el valor fiscal de la participación.

La misma regla se aplicará en el caso de distribución de la prima de emisión de acciones o participaciones.

No obstante, tratándose de operaciones realizadas por sociedades de inversión de capital variable reguladas en la Ley 35/2003, de 4 de noviembre, de Instituciones de Inversión Colectiva, no sometidas al tipo general de gravamen, el importe total percibido en la reducción de capital con el límite del aumento del valor liquidativo de las acciones desde su adquisición o suscripción hasta el momento de la reducción de capital social, se integrará en la base imponible del socio sin derecho a ninguna deducción en la cuota íntegra.

Cualquiera que sea la cuantía que se perciba en concepto de distribución de la prima de emisión realizada por dichas sociedades de inversión de capital variable, se integrará en la base imponible del socio sin derecho a deducción alguna en la cuota íntegra.

Se aplicará lo anteriormente señalado a organismos de inversión colectiva equivalentes a las sociedades de inversión de capital variable que estén registrados en otro Estado, con independencia de cualquier limitación que tuvieran respecto de grupos restringidos de inversores, en la adquisición, cesión o rescate de sus acciones; en todo caso resultará de aplicación a las sociedades amparadas por la Directiva 2009/65/CE del Parlamento Europeo y del Consejo, de 13 de julio de 2009, por la que se coordinan las disposiciones legales, reglamentarias y administrativas sobre determinados organismos de inversión colectiva en valores mobiliarios.

7\. En la distribución de beneficios se integrará en la base imponible de los socios el valor de mercado de los elementos recibidos.

8\. En la disolución de entidades y separación de socios se integrará en la base imponible de éstos la diferencia entre el valor de mercado de los elementos recibidos y el valor fiscal de la participación anulada.

9\. En la fusión, absorción o escisión total o parcial se integrará en la base imponible de los socios la diferencia entre el valor de mercado de la participación recibida y el valor fiscal de la participación anulada, salvo que resulte de aplicación el régimen fiscal especial previsto en el Capítulo VII del Título VII de esta Ley.

10\. La reducción de capital cuya finalidad sea diferente a la devolución de aportaciones no determinará para los socios rentas, positivas o negativas, integrables en la base imponible.

11\. En los casos de coberturas contables y partidas cubiertas con cambios de valor reconocidos en la cuenta de pérdidas y ganancias, aquellas minorarán el valor de estas a los efectos de determinar el tratamiento fiscal que corresponda a la renta obtenida.

<small>Se modifica el apartado 1, con efectos para los periodos impositivos que se inicien a partir del 1 de enero de 2018, por el art. 2.1 del Real Decreto-ley 27/2018, de 28 de diciembre. [Ref. BOE-A-2018-17991#a2](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-17991)</small>

<small>Se modifica el apartado 1, con efectos para los períodos impositivos que se inicien a partir del 1 de enero de 2017, por el art. 3.2.4 del Real Decreto-ley 3/2016, de 2 de diciembre [Ref. BOE-A-2016-11475#a3](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-11475).</small>

### Artículo 18. Operaciones vinculadas.

1\. Las operaciones efectuadas entre personas o entidades vinculadas se valorarán por su valor de mercado. Se entenderá por valor de mercado aquel que se habría acordado por personas o entidades independientes en condiciones que respeten el principio de libre competencia.

2\. Se considerarán personas o entidades vinculadas las siguientes:

a) Una entidad y sus socios o partícipes.

b) Una entidad y sus consejeros o administradores, salvo en lo correspondiente a la retribución por el ejercicio de sus funciones.

c) Una entidad y los cónyuges o personas unidas por relaciones de parentesco, en línea directa o colateral, por consanguinidad o afinidad hasta el tercer grado de los socios o partícipes, consejeros o administradores.

d) Dos entidades que pertenezcan a un grupo.

e) Una entidad y los consejeros o administradores de otra entidad, cuando ambas entidades pertenezcan a un grupo.

f) Una entidad y otra entidad participada por la primera indirectamente en, al menos, el 25 por ciento del capital social o de los fondos propios.

g) Dos entidades en las cuales los mismos socios, partícipes o sus cónyuges, o personas unidas por relaciones de parentesco, en línea directa o colateral, por consanguinidad o afinidad hasta el tercer grado, participen, directa o indirectamente en, al menos, el 25 por ciento del capital social o los fondos propios.

h) Una entidad residente en territorio español y sus establecimientos permanentes en el extranjero.

En los supuestos en los que la vinculación se defina en función de la relación de los socios o partícipes con la entidad, la participación deberá ser igual o superior al 25 por ciento. La mención a los administradores incluirá a los de derecho y a los de hecho.

Existe grupo cuando una entidad ostente o pueda ostentar el control de otra u otras según los criterios establecidos en el artículo 42 del Código de Comercio, con independencia de su residencia y de la obligación de formular cuentas anuales consolidadas.

3\. Las personas o entidades vinculadas, con objeto de justificar que las operaciones efectuadas se han valorado por su valor de mercado, deberán mantener a disposición de la Administración tributaria, de acuerdo con principios de proporcionalidad y suficiencia, la documentación específica que se establezca reglamentariamente.

Dicha documentación tendrá un contenido simplificado en relación con las personas o entidades vinculadas cuyo importe neto de la cifra de negocios, definido en los términos establecidos en el artículo 101 de esta Ley, sea inferior a 45 millones de euros.

En ningún caso, el contenido simplificado de la documentación resultará de aplicación a las siguientes operaciones:

1.º Las realizadas por contribuyentes del Impuesto sobre la Renta de las Personas Físicas, en el desarrollo de una actividad económica, a la que resulte de aplicación el método de estimación objetiva con entidades en las que aquellos o sus cónyuges, ascendientes o descendientes, de forma individual o conjuntamente entre todos ellos, tengan un porcentaje igual o superior al 25 por ciento del capital social o de los fondos propios.

2.º Las operaciones de transmisión de negocios.

3.º Las operaciones de transmisión de valores o participaciones representativos de la participación en los fondos propios de cualquier tipo de entidades no admitidas a negociación en alguno de los mercados regulados de valores, o que estén admitidos a negociación en mercados regulados situados en países o territorios calificados como paraísos fiscales.

4.º Las operaciones sobre inmuebles.

5.º Las operaciones sobre activos intangibles.

La documentación específica no será exigible:

a) A las operaciones realizadas entre entidades que se integren en un mismo grupo de consolidación fiscal, sin perjuicio de lo previsto en el artículo 65.2 de esta Ley.

b) A las operaciones realizadas con sus miembros o con otras entidades integrantes del mismo grupo de consolidación fiscal por las agrupaciones de interés económico, de acuerdo con lo previsto en la Ley 12/1991, de 29 de abril, de Agrupaciones de interés Económico, y las uniones temporales de empresas, reguladas en la Ley 18/1982, de 26 de mayo, sobre régimen fiscal de agrupaciones y uniones temporales de Empresas y de Sociedades de desarrollo industrial regional, e inscritas en el registro especial del Ministerio de Hacienda y Administraciones Públicas. No obstante, la documentación específica será exigible en el caso de uniones temporales de empresas o fórmulas de colaboración análogas a las uniones temporales, que se acojan al régimen establecido en el artículo 22 de esta Ley.

c) Las operaciones realizadas en el ámbito de ofertas públicas de venta o de ofertas públicas de adquisición de valores.

d) A las operaciones realizadas con la misma persona o entidad vinculada, siempre que el importe de la contraprestación del conjunto de operaciones no supere los 250.000 euros, de acuerdo con el valor de mercado.

4\. Para la determinación del valor de mercado se aplicará cualquiera de los siguientes métodos:

a) Método del precio libre comparable, por el que se compara el precio del bien o servicio en una operación entre personas o entidades vinculadas con el precio de un bien o servicio idéntico o de características similares en una operación entre personas o entidades independientes en circunstancias equiparables, efectuando, si fuera preciso, las correcciones necesarias para obtener la equivalencia y considerar las particularidades de la operación.

b) Método del coste incrementado, por el que se añade al valor de adquisición o coste de producción del bien o servicio el margen habitual en operaciones idénticas o similares con personas o entidades independientes o, en su defecto, el margen que personas o entidades independientes aplican a operaciones equiparables, efectuando, si fuera preciso, las correcciones necesarias para obtener la equivalencia y considerar las particularidades de la operación.

c) Método del precio de reventa, por el que se sustrae del precio de venta de un bien o servicio el margen que aplica el propio revendedor en operaciones idénticas o similares con personas o entidades independientes o, en su defecto, el margen que personas o entidades independientes aplican a operaciones equiparables, efectuando, si fuera preciso, las correcciones necesarias para obtener la equivalencia y considerar las particularidades de la operación.

d) Método de la distribución del resultado, por el que se asigna a cada persona o entidad vinculada que realice de forma conjunta una o varias operaciones la parte del resultado común derivado de dicha operación u operaciones, en función de un criterio que refleje adecuadamente las condiciones que habrían suscrito personas o entidades independientes en circunstancias similares.

e) Método del margen neto operacional, por el que se atribuye a las operaciones realizadas con una persona o entidad vinculada el resultado neto, calculado sobre costes, ventas o la magnitud que resulte más adecuada en función de las características de las operaciones idénticas o similares realizadas entre partes independientes, efectuando, cuando sea preciso, las correcciones necesarias para obtener la equivalencia y considerar las particularidades de las operaciones.

La elección del método de valoración tendrá en cuenta, entre otras circunstancias, la naturaleza de la operación vinculada, la disponibilidad de información fiable y el grado de comparabilidad entre las operaciones vinculadas y no vinculadas.

Cuando no resulte posible aplicar los métodos anteriores, se podrán utilizar otros métodos y técnicas de valoración generalmente aceptados que respeten el principio de libre competencia.

5\. En el supuesto de prestaciones de servicios entre personas o entidades vinculadas, valorados de acuerdo con lo establecido en el apartado 4, se requerirá que los servicios prestados produzcan o puedan producir una ventaja o utilidad a su destinatario.

Cuando se trate de servicios prestados conjuntamente en favor de varias personas o entidades vinculadas, y siempre que no fuera posible la individualización del servicio recibido o la cuantificación de los elementos determinantes de su remuneración, será posible distribuir la contraprestación total entre las personas o entidades beneficiarias de acuerdo con unas reglas de reparto que atiendan a criterios de racionalidad. Se entenderá cumplido este criterio cuando el método aplicado tenga en cuenta, además de la naturaleza del servicio y las circunstancias en que éste se preste, los beneficios obtenidos o susceptibles de ser obtenidos por las personas o entidades destinatarias.

6\. A los efectos de lo previsto en el apartado 4 anterior, el contribuyente podrá considerar que el valor convenido coincide con el valor de mercado en el caso de una prestación de servicios por un socio profesional, persona física, a una entidad vinculada y se cumplan los siguientes requisitos:

a) Que más del 75 por ciento de los ingresos de la entidad procedan del ejercicio de actividades profesionales y cuente con los medios materiales y humanos adecuados para el desarrollo de la actividad.

b) Que la cuantía de las retribuciones correspondientes a la totalidad de los socios-profesionales por la prestación de servicios a la entidad no sea inferior al 75 por ciento del resultado previo a la deducción de las retribuciones correspondientes a la totalidad de los socios-profesionales por la prestación de sus servicios.

c) Que la cuantía de las retribuciones correspondientes a cada uno de los socios-profesionales cumplan los siguientes requisitos:

1.º Se determine en función de la contribución efectuada por estos a la buena marcha de la entidad, siendo necesario que consten por escrito los criterios cualitativos y/o cuantitativos aplicables.

2.º No sea inferior a 1,5 veces el salario medio de los asalariados de la entidad que cumplan funciones análogas a las de los socios profesionales de la entidad. En ausencia de estos últimos, la cuantía de las citadas retribuciones no podrá ser inferior a 5 veces el Indicador Público de Renta de Efectos Múltiples.

El incumplimiento del requisito establecido en este número 2.º en relación con alguno de los socios-profesionales, no impedirá la aplicación de lo previsto en este apartado a los restantes socios-profesionales.

7\. En el supuesto de acuerdos de reparto de costes de bienes o servicios suscritos entre personas o entidades vinculadas, deberán cumplirse los siguientes requisitos:

a) Las personas o entidades participantes que suscriban el acuerdo deberán acceder a la propiedad u otro derecho que tenga similares consecuencias económicas sobre los activos o derechos que en su caso sean objeto de adquisición, producción o desarrollo como resultado del acuerdo.

b) La aportación de cada persona o entidad participante deberá tener en cuenta la previsión de utilidades o ventajas que cada uno de ellos espere obtener del acuerdo en atención a criterios de racionalidad.

c) El acuerdo deberá contemplar la variación de sus circunstancias o personas o entidades participantes, estableciendo los pagos compensatorios y ajustes que se estimen necesarios.

El acuerdo suscrito entre personas o entidades vinculadas deberá cumplir los requisitos que reglamentariamente se fijen.

8\. En el caso de contribuyentes que posean un establecimiento permanente en el extranjero, en aquellos supuestos en que así esté establecido en un convenio para evitar la doble imposición internacional que les resulte de aplicación, se incluirán en la base imponible de aquellos las rentas estimadas por operaciones internas realizadas con el establecimiento permanente, valoradas por su valor de mercado.

9\. Los contribuyentes podrán solicitar a la Administración tributaria que determine la valoración de las operaciones efectuadas entre personas o entidades vinculadas con carácter previo a la realización de éstas. Dicha solicitud se acompañará de una propuesta que se fundamentará en el principio de libre competencia.

La Administración tributaria podrá formalizar acuerdos con otras Administraciones a los efectos de determinar conjuntamente el valor de mercado de las operaciones.

El acuerdo de valoración surtirá efectos respecto de las operaciones realizadas con posterioridad a la fecha en que se apruebe, y tendrá validez durante los períodos impositivos que se concreten en el propio acuerdo, sin que pueda exceder de los 4 períodos impositivos siguientes al de la fecha en que se apruebe. Asimismo, podrá determinarse que sus efectos alcancen a las operaciones de períodos impositivos anteriores siempre que no hubiese prescrito el derecho de la Administración a determinar la deuda tributaria mediante la oportuna liquidación ni hubiese liquidación firme que recaiga sobre las operaciones objeto de solicitud.

En el supuesto de variación significativa de las circunstancias económicas existentes en el momento de la aprobación del acuerdo de la Administración tributaria, éste podrá ser modificado para adecuarlo a las nuevas circunstancias económicas.

Las propuestas a que se refiere este apartado podrán entenderse desestimadas una vez transcurrido el plazo de resolución.

Reglamentariamente se fijará el procedimiento para la resolución de los acuerdos de valoración de operaciones vinculadas, así como el de sus posibles prórrogas.

10\. La Administración tributaria podrá comprobar las operaciones realizadas entre personas o entidades vinculadas y efectuará, en su caso, las correcciones que procedan en los términos que se hubieran acordado entre partes independientes de acuerdo con el principio de libre competencia, respecto de las operaciones sujetas a este Impuesto, al Impuesto sobre la Renta de las Personas Físicas o al Impuesto sobre la Renta de no Residentes, con la documentación aportada por el contribuyente y los datos e información de que disponga. La Administración tributaria quedará vinculada por dicha corrección en relación con el resto de personas o entidades vinculadas.

La corrección practicada no determinará la tributación por este Impuesto ni, en su caso, por el Impuesto sobre la Renta de las Personas Físicas o por el Impuesto sobre la Renta de no Residentes de una renta superior a la efectivamente derivada de la operación para el conjunto de las personas o entidades que la hubieran realizado. Para efectuar la comparación se tendrá en cuenta aquella parte de la renta que no se integre en la base imponible por resultar de aplicación algún método de estimación objetiva.

11\. En aquellas operaciones en las que se determine que el valor convenido es distinto del valor de mercado, la diferencia entre ambos valores tendrá, para las personas o entidades vinculadas, el tratamiento fiscal que corresponda a la naturaleza de las rentas puestas de manifiesto como consecuencia de la existencia de dicha diferencia.

En particular, en los supuestos en los que la vinculación se defina en función de la relación socios o partícipes-entidad, la diferencia tendrá, con carácter general, el siguiente tratamiento:

a) Cuando la diferencia fuese a favor del socio o partícipe, la parte de la misma que se corresponda con el porcentaje de participación en la entidad se considerará como retribución de fondos propios para la entidad y como participación en beneficios para el socio. La parte de la diferencia que no se corresponda con aquel porcentaje, tendrá para la entidad la consideración de retribución de fondos propios y para el socio o partícipe de utilidad percibida de una entidad por la condición de socio, accionista, asociado o partícipe de acuerdo con lo previsto en el artículo 25.1.d) de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

b) Cuando la diferencia fuese a favor de la entidad, la parte de la diferencia que se corresponda con el porcentaje de participación en la misma tendrá la consideración de aportación del socio o partícipe a los fondos propios de la entidad, y aumentará el valor de adquisición de la participación del socio o partícipe. La parte de la diferencia que no se corresponda con el porcentaje de participación en la entidad, tendrá la consideración de renta para la entidad, y de liberalidad para el socio o partícipe. Cuando se trate de contribuyentes del Impuesto sobre la Renta de no Residentes sin establecimiento permanente, la renta se considerará como ganancia patrimonial de acuerdo con lo previsto en el artículo 13.1.i).4.º del texto refundido de la Ley del Impuesto sobre la Renta de no Residentes, aprobado por el Real Decreto Legislativo 5/2004, de 5 de marzo.

No se aplicará lo dispuesto en este apartado cuando se proceda a la restitución patrimonial entre las personas o entidades vinculadas en los términos que reglamentariamente se establezcan. Esta restitución no determinará la existencia de renta en las partes afectadas.

12\. Reglamentariamente se regulará la comprobación de las operaciones vinculadas, con arreglo a las siguientes normas:

1.º La comprobación de las operaciones vinculadas se llevará a cabo en el seno del procedimiento iniciado respecto del obligado tributario cuya situación tributaria sea objeto de comprobación. Sin perjuicio de lo dispuesto en el siguiente párrafo, estas actuaciones se entenderán exclusivamente con dicho obligado tributario.

2.º Si contra la liquidación provisional practicada a dicho obligado tributario como consecuencia de la comprobación, éste interpusiera el correspondiente recurso o reclamación, se notificará dicha circunstancia a las demás personas o entidades vinculadas afectadas, al objeto de que puedan personarse en el correspondiente procedimiento y presentar las oportunas alegaciones.

Transcurridos los plazos oportunos sin que el obligado tributario haya interpuesto recurso o reclamación, se notificará la liquidación practicada a las demás personas o entidades vinculadas afectadas, para que aquellos que lo deseen puedan optar de forma conjunta por interponer el oportuno recurso o reclamación. La interposición de recurso o reclamación interrumpirá el plazo de prescripción del derecho de la Administración tributaria a efectuar las oportunas liquidaciones al obligado tributario y a las demás personas o entidades afectadas, a quienes se comunicará dicha interrupción, iniciándose de nuevo el cómputo de dicho plazo cuando la liquidación practicada por la Administración haya adquirido firmeza.

3.º La firmeza de la liquidación determinará su eficacia y firmeza frente a las demás personas o entidades vinculadas. La Administración tributaria efectuará las regularizaciones que correspondan, salvo que dichas regularizaciones se hayan efectuado por la propia persona o entidad vinculada afectada, en los términos que reglamentariamente se establezcan.

4.º Lo dispuesto en este apartado será aplicable respecto de las personas o entidades vinculadas afectadas por la corrección que sean contribuyentes del Impuesto sobre Sociedades, del Impuesto sobre la Renta de las Personas Físicas o del Impuesto sobre la Renta de no Residentes.

5.º Lo dispuesto en este apartado se entenderá sin perjuicio de lo previsto en los tratados y convenios internacionales que hayan pasado a formar parte del ordenamiento interno.

6.º Cuando en el seno de la comprobación a que se refiere este apartado se efectuase la comprobación del valor de la operación, no resultará de aplicación lo dispuesto en el apartado 2 del artículo 57 y en el artículo 135 de la Ley 58/2003, de 17 de diciembre, General Tributaria.

13\. 1.º Constituye infracción tributaria la falta de aportación o la aportación de forma incompleta, o con datos falsos, de la documentación que, conforme a lo previsto en el apartado 3 de este artículo y en su normativa de desarrollo, deban mantener a disposición de la Administración tributaria las personas o entidades vinculadas, cuando la Administración tributaria no realice correcciones en aplicación de lo dispuesto en este artículo.

Esta infracción tendrá la consideración de infracción grave y se sancionará de acuerdo con las siguientes normas:

a) La sanción consistirá en multa pecuniaria fija de 1.000 euros por cada dato y 10.000 euros por conjunto de datos, omitido, o falso, referidos a cada una de las obligaciones de documentación que se establezcan reglamentariamente para el grupo o para cada persona o entidad en su condición de contribuyente.

b) La sanción prevista en la letra anterior tendrá como límite máximo la menor de las dos cuantías siguientes:

– El 10 por ciento del importe conjunto de las operaciones sujetas a este Impuesto, al Impuesto sobre la Renta de las Personas Físicas o al Impuesto sobre la Renta de no Residentes realizadas en el período impositivo.

– El 1 por ciento del importe neto de la cifra de negocios.

2.º Constituyen infracción tributaria los siguientes supuestos, siempre que conlleven la realización de correcciones por la Administración tributaria, en aplicación de lo dispuesto en este artículo respecto de las operaciones sujetas a este Impuesto, al Impuesto sobre la Renta de las Personas Físicas o al Impuesto sobre la Renta de no Residentes:

(i) la falta de aportación o la aportación de documentación incompleta, o con datos falsos de la documentación que, conforme a lo previsto en el apartado 3 de este artículo y en su normativa de desarrollo, deban mantener a disposición de la Administración tributaria las personas o entidades vinculadas.

(ii) que el valor de mercado que se derive de la documentación prevista en este artículo y en su normativa de desarrollo no sea el declarado en el Impuesto sobre Sociedades, el Impuesto sobre la Renta de las Personas Físicas o el Impuesto sobre la Renta de no Residentes.

Estas infracciones tendrán la consideración de infracción grave y se sancionarán con multa pecuniaria proporcional del 15 por ciento sobre el importe de las cantidades que resulten de las correcciones que correspondan a cada operación. Esta sanción será incompatible con la que proceda, en su caso, por la aplicación de los artículos 191, 192, 193 o 195 de la Ley General Tributaria, por la parte de bases que hubiesen dado lugar a la imposición de la infracción prevista en este número 2.º

3.º Las correcciones realizadas por la Administración tributaria en aplicación de lo dispuesto en este artículo respecto de operaciones sujetas a este Impuesto, al Impuesto sobre la Renta de las Personas Físicas o al Impuesto sobre la Renta de no Residentes, que determinen falta de ingreso, obtención indebida de devoluciones tributarias o determinación o acreditación improcedente de partidas a compensar en declaraciones futuras o se declare incorrectamente la renta neta sin que produzca falta de ingreso u obtención de devoluciones por haberse compensado en un procedimiento de comprobación o investigación cantidades pendientes de compensación, habiéndose cumplido la obligación de documentación específica a que se refiere el apartado 3 de este artículo, no constituirá la comisión de las infracciones de los artículos 191, 192, 193 o 195 de la Ley 58/2003, de 17 de diciembre, General Tributaria, por la parte de bases que hubiesen dado lugar a la referidas correcciones.

4.º Las sanciones previstas en este apartado serán compatibles con la establecida para la resistencia, obstrucción, excusa o negativa a las actuaciones de la Administración tributaria en el artículo 203 de la Ley General Tributaria, por la desatención de los requerimientos realizados.

Respecto de las sanciones impuestas conforme a lo dispuesto en este artículo resultará de aplicación lo establecido en los apartados 1.b) y 3 del artículo 188 de la Ley General Tributaria.

14\. El valor de mercado a efectos de este Impuesto, del Impuesto sobre la Renta de las Personas Físicas o del Impuesto sobre la Renta de no Residentes, no producirá efectos respecto a otros impuestos, salvo disposición expresa en contrario. Asimismo, el valor a efectos de otros impuestos no producirá efectos respecto del valor de mercado de las operaciones entre personas o entidades vinculadas de este impuesto, del Impuesto sobre la Renta de las Personas Físicas o del Impuesto sobre la Renta de no Residentes, salvo disposición expresa en contrario.

<small>Se deroga la letra 2.f) y se reordenan las siguientes, con efectos para los períodos impositivos iniciados a partir de 1 de enero de 2015, por la disposición final 6.1 de la Ley 34/2015, de 21 de septiembre. [Ref. BOE-A-2015-10143#dfsexta](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-10143).</small>

### Artículo 41. Operaciones vinculadas.

La remisión del IRPF a la valoración de operaciones vinculadas, copiada literalmente de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (línea 1692), se lee por su contenido y no por su
número: el «texto refundido» al que remite es el RDLeg 4/2004, derogado por la LIS 27/2014, cuyo
art. 16 era el de operaciones vinculadas; en la LIS vigente la valoración es el art. 18, con las
reglas del art. 17 (ADR 011 §6). El valor normal de mercado entra del llamador y el módulo publica
la diferencia del art. 18.11 y su reparto, que son los dos importes que el IRPF necesita.

La valoración de las operaciones entre personas o entidades vinculadas se realizará por su valor normal de mercado, en los términos previstos en el artículo 16 del texto refundido de la Ley del Impuesto sobre Sociedades.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner (`docs/wave4_backlog/sociedades.json`, ticket
`W4-IS-04`, huella `206f9c2e7775b169aa21dc5a3f3f6f6ef26867c5d875da6c1deabf669ac43324`) fija los seis
*scopes* obligatorios y se pega completa y sin cambios:

- `LisNetFinancialExpensesDeduction`: los dos límites del art. 16.1 con el prorrateo del 16.4, el
  límite aplicable y las tres salidas del artículo (gasto deducible, gasto no deducible y remanente
  de límite del apartado 2).
- `LisMarketValueIncome`: la diferencia del art. 17.5.
- `LisCapitalReductionIncome`: el exceso del art. 17.6, párrafo primero, con la exclusión del
  art. 17.10; el art. 17.7 y la prima de emisión quedan fuera (ADR 025 §1.4).
- `LisRelatedPartyDocumentation`: los dos umbrales del art. 18.3, el contenido simplificado y la
  exigibilidad de la documentación del párrafo primero, que no es su complementaria (ADR 025 §1.1).
- `LisRelatedPartyProfessionalServices`: los tres requisitos cuantitativos del art. 18.6, socio a
  socio, con los dos cualitativos como precondiciones del llamador (ADR 025 §1.3).
- `LisRelatedPartyDifferenceAllocation`: el reparto de la diferencia del art. 18.11.

```catala-metadata
declaration scope LisNetFinancialExpensesDeduction:
  # Art. 16.1 a 16.6: límite del 30 por ciento del beneficio operativo y umbral de 1 millón.
  input net_financial_expenses content money
  input operating_profit content money
  input tax_period_days content integer
  input entity_is_credit_institution_or_insurer content boolean
  input period_is_entity_extinction content boolean
  input acquisition_debt_at_most_70_percent_of_price content boolean
  internal thirty_percent_limit content money
  internal million_euro_limit content money
  internal applicable_financial_expense_limit content money
  output deductible_net_financial_expenses content money
  output non_deductible_net_financial_expenses content money
  output unused_limit_to_carry_forward content money

declaration scope LisMarketValueIncome:
  # Art. 17.5: integración de la diferencia entre el valor de mercado y el valor fiscal.
  input market_value_of_element content money
  input tax_value_of_element content money
  output integrated_income content money

declaration scope LisCapitalReductionIncome:
  # Art. 17.6, 17.7 y 17.10: reducción de capital, prima de emisión y distribución de beneficios.
  input market_value_of_element_received content money
  input tax_value_of_participation content money
  input capital_reduction_returns_contributions content boolean
  output integrated_income content money

declaration scope LisRelatedPartyDocumentation:
  # Art. 18.3: documentación específica, contenido simplificado y sus excepciones.
  input net_turnover_amount content money
  input counterparty_transactions_amount content money
  input transaction_is_business_transfer content boolean
  input transaction_is_share_transfer content boolean
  input transaction_is_real_estate content boolean
  input transaction_is_intangible_asset content boolean
  input entity_and_counterparty_in_same_fiscal_group content boolean
  input objective_estimation_related_party_transaction content boolean
  internal simplified_documentation_applicable content boolean
  output simplified_documentation_required content boolean
  output specific_documentation_required content boolean

declaration scope LisRelatedPartyProfessionalServices:
  # Art. 18.6: presunción de valor de mercado en los servicios del socio profesional.
  input professional_activity_income_share content decimal
  input partners_remuneration_over_prior_result content decimal
  input partner_remuneration_amount content money
  input average_salary_of_comparable_employees content money
  input public_multiple_income_indicator content money
  input comparable_employees_exist content boolean
  internal minimum_remuneration_per_partner content money
  output market_value_presumption_applicable content boolean

declaration scope LisRelatedPartyDifferenceAllocation:
  # Art. 18.11: tratamiento de la diferencia entre el valor convenido y el valor de mercado.
  input agreed_value content money
  input market_value content money
  input participation_percentage content decimal
  internal difference_favouring_partner content money
  internal difference_favouring_entity content money
  output own_funds_remuneration_amount content money
  output partner_profit_distribution_amount content money
  output partner_income_amount content money
  output partner_liberality_amount content money
```

Contrato de las entradas que no vienen de `sources/`, y que el llamador entrega ya calculadas:

| Entrada | Qué entrega el llamador |
| :--- | :--- |
| `net_financial_expenses` | Los gastos financieros netos del art. 16.1, párrafo segundo, ya depurados de los gastos no deducibles de las letras g) y h) del art. 15 y del art. 15 bis: el llamador aplica esa exclusión y este módulo no la repite (decisión 12 y ADR 025 §1.7). |
| `operating_profit` | El beneficio operativo del art. 16.1, párrafo tercero: el resultado de explotación de la cuenta de pérdidas y ganancias eliminando la amortización del inmovilizado, la imputación de subvenciones de inmovilizado no financiero y otras, el deterioro y resultado por enajenaciones de inmovilizado, y adicionando los ingresos financieros de participaciones en instrumentos de patrimonio con un porcentaje de participación, directo o indirecto, de al menos el 5 por ciento, con las exclusiones del precepto (decisión 2). |
| `tax_period_days` | Los días que dura el período impositivo (art. 16.4 y art. 27). Un período de 365 días o más no prorratea el millón (decisión 4). |
| `acquisition_debt_at_most_70_percent_of_price` | Cierto si la adquisición de las participaciones se financió con deuda, como máximo, en el 70 por ciento del precio de adquisición: es el hecho que excluye el límite adicional del art. 16.5 (decisión 5). |
| `agreed_value`, `market_value` | La contraprestación que la entidad paga al socio (`agreed_value`) y el valor de mercado de esa misma prestación, que resulte de los métodos del art. 18.4 (`market_value`): la diferencia es `agreed_value - market_value` y es positiva cuando está a favor del socio y negativa cuando está a favor de la entidad (decisión 11 y ADR 025 §1.5). |
| `net_turnover_amount` | El importe neto de la cifra de negocios «definido en los términos establecidos en el artículo 101 de esta Ley» (art. 18.3, párrafo segundo): el de la persona o entidad vinculada que documenta —el declarante, o la consolidada si integra un grupo—, porque el RIS que fija la regla del grupo no está en `sources/` (ADR 025 §1.2). |
| `partner_remuneration_amount` | La retribución del socio-profesional cuya presunción se decide: el `scope` se invoca una vez por socio, como permite el último párrafo del art. 18.6 (ADR 025 §1.3). |
| `average_salary_of_comparable_employees`, `public_multiple_income_indicator` | «El salario medio de los asalariados de la entidad que cumplan funciones análogas a las de los socios profesionales» y «el Indicador Público de Renta de Efectos Múltiples» vigente (art. 18.6.c) 2.º). En `sources/` solo consta el IPREM de 2023 (Ley 31/2022, disposición adicional 90.ª: 7.200 euros anuales); el de 2026 no se deduce del texto fijado y entra como dato. |
| `participation_percentage` | Porcentaje de participación del socio en la entidad; el módulo lo acota en `[0, 1]` (ADR 003 §3.e.2). |

## La implementación

```catala
scope LisNetFinancialExpensesDeduction:
  # Art. 16.1: «Los gastos financieros netos serán deducibles con el límite del 30 por ciento del
  # beneficio operativo del ejercicio». Un solo producto sobre `money` y el suelo `$0` en el propio
  # límite: un beneficio operativo negativo no genera un límite negativo (ADR 003 §4.1).
  definition thirty_percent_limit equals
    Money.max of $0, (operating_profit * 30%)

  # Art. 16.4: «Si el período impositivo de la entidad tuviera una duración inferior al año, el
  # importe previsto en el párrafo cuarto del apartado 1 de este artículo será el resultado de
  # multiplicar 1 millón de euros por la proporción existente entre la duración del período
  # impositivo respecto del año». La proporción se compone en `decimal` y se convierte a `money`
  # una sola vez (ADR 003 §3.d); el divisor es la constante de 365 días de la decisión 4, así que
  # no hay división por cero.
  definition million_euro_limit equals
    if tax_period_days < 365 then
      $1.00 * (1000000.0 * (decimal of tax_period_days) / 365.0)
    else $1,000,000.00

  # Art. 16.1, párrafo cuarto con el párrafo primero: el límite con el que se compara el gasto es el
  # mayor del 30 por ciento del beneficio operativo y del millón de euros, porque el millón es un
  # suelo de deducción («En todo caso, serán deducibles … 1 millón de euros») y el 30 por ciento un
  # techo que puede superarlo.
  definition applicable_financial_expense_limit equals
    Money.max of thirty_percent_limit, million_euro_limit

  # Art. 16.1: el gasto deducible son los gastos financieros netos acotados al límite aplicable y
  # nunca por debajo de `$0` (ADR 003 §4.1).
  label financial_expense_limit_art_16_1
  definition deductible_net_financial_expenses equals
    Money.max of $0, (Money.min of net_financial_expenses, applicable_financial_expense_limit)

  # Art. 16.6.a): «La limitación prevista en este artículo no resultará de aplicación … a las
  # entidades de crédito y aseguradoras». Excepción legal con `label`/`exception` (AGENTS.md §1.2):
  # todo el gasto neto es deducible.
  label credit_institutions_and_insurers_exemption_art_16_6_a
  exception financial_expense_limit_art_16_1
  definition deductible_net_financial_expenses
  under condition entity_is_credit_institution_or_insurer
  consequence equals Money.max of $0, net_financial_expenses

  # Art. 16.6.b): tampoco en «el período impositivo en que se produzca la extinción de la entidad,
  # salvo que la misma sea consecuencia de una operación de reestructuración»; que la extinción no
  # sea una reestructuración es el hecho que marca el llamador (decisión 6).
  label entity_extinction_period_exemption_art_16_6_b
  exception credit_institutions_and_insurers_exemption_art_16_6_a
  definition deductible_net_financial_expenses
  under condition period_is_entity_extinction
  consequence equals Money.max of $0, net_financial_expenses

  # Art. 16.1, párrafo quinto: «Los gastos financieros netos que no hayan sido objeto de deducción
  # podrán deducirse en los períodos impositivos siguientes»; aquí se publica la parte que no se
  # deduce en el período, que es el exceso sobre el límite aplicable, con suelo `$0` (ADR 003 §4.1).
  definition non_deductible_net_financial_expenses equals
    Money.max of $0, (net_financial_expenses - deductible_net_financial_expenses)

  # Art. 16.2: «la diferencia entre el citado límite y los gastos financieros netos del período
  # impositivo se adicionará al límite previsto en el apartado 1 … respecto de la deducción de
  # gastos financieros netos en los períodos impositivos que concluyan en los cinco años inmediatos
  # y sucesivos». Es un remanente de límite, no un gasto deducible del período.
  label unused_limit_carryforward_art_16_2
  definition unused_limit_to_carry_forward equals
    Money.max of $0, (applicable_financial_expense_limit - net_financial_expenses)

  # Art. 16.6: si la limitación no se aplica no hay diferencia de límite que adicionar a los cinco
  # años siguientes, porque el apartado 2 existe solo «en el caso de que los gastos financieros
  # netos del período impositivo no alcanzaran el límite establecido en el apartado 1».
  label unused_limit_zero_for_credit_institutions_art_16_6_a
  exception unused_limit_carryforward_art_16_2
  definition unused_limit_to_carry_forward
  under condition entity_is_credit_institution_or_insurer
  consequence equals $0.00

  label unused_limit_zero_in_extinction_period_art_16_6_b
  exception unused_limit_zero_for_credit_institutions_art_16_6_a
  definition unused_limit_to_carry_forward
  under condition period_is_entity_extinction
  consequence equals $0.00
```

```catala
scope LisMarketValueIncome:
  # Art. 17.5: «la entidad transmitente integrará en su base imponible la diferencia entre el valor
  # de mercado de los elementos transmitidos y su valor fiscal». Una sola resta sobre `money` y sin
  # suelo: el precepto integra «la diferencia», no su exceso, así que una diferencia negativa es una
  # renta negativa y el módulo la conserva. El suelo `$0` de ADR 003 §4.1 alcanza a las deducciones
  # y a los importes que la ley no permite negativos, no a toda salida `money` (decisión 7 y
  # ADR 025 §1.6).
  definition integrated_income equals
    market_value_of_element - tax_value_of_element
```

```catala
scope LisCapitalReductionIncome:
  # Art. 17.6, párrafo primero: «En la reducción de capital con devolución de aportaciones se
  # integrará en la base imponible de los socios el exceso del valor de mercado de los elementos
  # recibidos sobre el valor fiscal de la participación». «El exceso» es un importe no negativo:
  # aquí sí hay suelo `$0` (ADR 003 §4.1). La distribución de beneficios del art. 17.7 y la prima
  # de emisión del párrafo segundo del art. 17.6 no se modelan: ningún hecho de la interfaz las
  # distingue de la reducción de aportaciones (decisión 8 y ADR 025 §1.4).
  label capital_reduction_excess_art_17_6
  definition integrated_income equals
    Money.max of $0, (market_value_of_element_received - tax_value_of_participation)

  # Art. 17.10: «La reducción de capital cuya finalidad sea diferente a la devolución de
  # aportaciones no determinará para los socios rentas, positivas o negativas, integrables en la
  # base imponible». El precepto nombra la finalidad por su diferencia con la devolución de
  # aportaciones, así que la condición es literal y no un atajo para silenciar un `Conflict`: la
  # excepción se encadena con `label`/`exception` (AGENTS.md §1.2 y ADR 025 §1.4).
  label non_contribution_capital_reduction_no_income_art_17_10
  exception capital_reduction_excess_art_17_6
  definition integrated_income
  under condition not (capital_reduction_returns_contributions)
  consequence equals $0.00
```

```catala
scope LisRelatedPartyDocumentation:
  # Art. 18.3, párrafo segundo: el contenido simplificado alcanza a «las personas o entidades
  # vinculadas cuyo importe neto de la cifra de negocios … sea inferior a 45 millones de euros»
  # —estrictamente inferior— y el párrafo tercero lo excluye en cinco supuestos, que entran como
  # hechos del llamador porque su calificación no se deduce de `sources/`: 1.º la estimación
  # objetiva del IRPF, 2.º la transmisión de negocios, 3.º la transmisión de valores no admitidos a
  # negociación o admitidos en paraísos fiscales, 4.º los inmuebles y 5.º los activos intangibles.
  # La cifra es la de la persona o entidad vinculada que documenta —la del declarante, o la
  # consolidada si integra un grupo—: el RIS que fijaría la regla del grupo no está en `sources/`,
  # así que el importe entra ya calificado (decisión 9 y ADR 025 §1.2).
  definition simplified_documentation_applicable equals
    net_turnover_amount < $45,000,000.00
    and not (objective_estimation_related_party_transaction
      or transaction_is_business_transfer
      or transaction_is_share_transfer
      or transaction_is_real_estate
      or transaction_is_intangible_asset)

  # Art. 18.3, párrafo primero: las entidades vinculadas «deberán mantener a disposición de la
  # Administración tributaria … la documentación específica que se establezca reglamentariamente».
  # La salida es la exigibilidad de esa documentación —el objeto que el precepto llama «la
  # documentación específica»— y vale verdadero también cuando el contenido exigido es el
  # simplificado del párrafo segundo, que no crea otra obligación ni exime de ninguna: dice que
  # «dicha documentación tendrá un contenido simplificado» (ADR 025 §1.1). Solo es falso en los
  # supuestos del párrafo cuarto, de los que la interfaz recoge la letra a) —«las operaciones
  # realizadas entre entidades que se integren en un mismo grupo de consolidación fiscal»— y la
  # letra d) —«siempre que el importe de la contraprestación del conjunto de operaciones no supere
  # los 250.000 euros, de acuerdo con el valor de mercado»—: la exención alcanza al importe igual a
  # 250.000 euros y la exigencia empieza en el céntimo siguiente.
  definition specific_documentation_required equals
    not (entity_and_counterparty_in_same_fiscal_group)
    and counterparty_transactions_amount > $250,000.00

  # Art. 18.3, párrafo segundo: «Dicha documentación tendrá un contenido simplificado» cuando la
  # cifra de negocios es inferior a 45 millones y la operación no es una de las cinco del párrafo
  # tercero. La salida dice si el contenido exigido es el simplificado, de modo que la documentación
  # tiene que ser exigible: con la letra a) o la letra d) del párrafo cuarto no hay contenido que
  # exigir y las dos salidas son falsas (ADR 025 §1.1).
  definition simplified_documentation_required equals
    simplified_documentation_applicable and specific_documentation_required
```

```catala
scope LisRelatedPartyProfessionalServices:
  # Art. 18.6.c) 2.º: la retribución de cada socio-profesional «No sea inferior a 1,5 veces el
  # salario medio de los asalariados de la entidad que cumplan funciones análogas a las de los
  # socios profesionales de la entidad. En ausencia de estos últimos, la cuantía de las citadas
  # retribuciones no podrá ser inferior a 5 veces el Indicador Público de Renta de Efectos
  # Múltiples». Un solo producto sobre `money` en cada rama (ADR 003 §3.d).
  definition minimum_remuneration_per_partner equals
    if comparable_employees_exist then
      average_salary_of_comparable_employees * 1.5
    else public_multiple_income_indicator * 5.0

  # Art. 18.6: la presunción exige los tres requisitos cuantitativos a la vez. La letra a) pide «más
  # del 75 por ciento de los ingresos de la entidad» —corte estricto—; la letra b) que la retribución
  # de todos los socios-profesionales «no sea inferior al 75 por ciento del resultado previo» y la
  # letra c) 2.º que la de cada socio «no sea inferior» al mínimo calculado —cortes no estrictos
  # (decisión 10)—. Los dos requisitos cualitativos —los «medios materiales y humanos adecuados» de
  # la letra a) y los criterios «por escrito» de la letra c) 1.º— son precondiciones del llamador, y
  # el último párrafo del apartado se sirve invocando este `scope` una vez por socio (ADR 025 §1.3).
  definition market_value_presumption_applicable equals
    professional_activity_income_share > 75%
    and partners_remuneration_over_prior_result >= 75%
    and partner_remuneration_amount >= minimum_remuneration_per_partner
```

```catala
scope LisRelatedPartyDifferenceAllocation:
  # Art. 18.11: convenio de signo (ADR 025 §1.5). `agreed_value` es la contraprestación que la
  # entidad paga al socio y `market_value` el de mercado de esa misma prestación, así que
  # `agreed_value - market_value` positiva es la diferencia «a favor del socio o partícipe» (letra
  # a) y negativa la «a favor de la entidad» (letra b). El suelo `$0` separa las dos letras del
  # apartado sin silenciar ninguna (ADR 003 §4.1).
  definition difference_favouring_partner equals
    Money.max of $0, (agreed_value - market_value)

  # Art. 18.11.b): la diferencia está «a favor de la entidad» cuando el valor de mercado supera el
  # convenido.
  definition difference_favouring_entity equals
    Money.max of $0, (market_value - agreed_value)

  # Art. 18.11.a): «la parte de la misma que no se corresponda con aquel porcentaje, tendrá para la
  # entidad la consideración de retribución de fondos propios», y la que sí se corresponde también
  # («se considerará como retribución de fondos propios para la entidad»), así que la retribución de
  # fondos propios para la entidad es la diferencia a favor del socio en su totalidad.
  definition own_funds_remuneration_amount equals difference_favouring_partner

  # Art. 18.11.a): «la parte de la misma que se corresponda con el porcentaje de participación en la
  # entidad se considerará … como participación en beneficios para el socio». El porcentaje se acota
  # en `[0, 1]` (ADR 003 §3.e.2) y el producto es un único redondeo sobre `money`.
  definition partner_profit_distribution_amount equals
    difference_favouring_partner
    * (Decimal.max of 0%, (Decimal.min of participation_percentage, 100%))

  # Art. 18.11.a): la parte de la diferencia a favor del socio que «no se corresponda con aquel
  # porcentaje» es para él «utilidad percibida de una entidad por la condición de socio, accionista,
  # asociado o partícipe», la renta del art. 25.1.d) LIRPF. El precepto parte «la diferencia» en dos
  # partes complementarias, así que el resto se obtiene por **sustracción** del tramo proporcional ya
  # redondeado y no con un segundo producto: es la nota de redondeo congelada del ticket (decisión
  # 11). Con dos productos independientes, una diferencia de `$0.03` al 50 por ciento daría `$0.02` y
  # `$0.02` y los dos tramos sumarían `$0.04`, un céntimo más que la diferencia repartida.
  definition partner_income_amount equals
    difference_favouring_partner - partner_profit_distribution_amount

  # Art. 18.11.b): la parte de la diferencia a favor de la entidad que no se corresponde con el
  # porcentaje «tendrá la consideración de renta para la entidad, y de liberalidad para el socio o
  # partícipe». La parte que sí se corresponde es «aportación del socio o partícipe a los fondos
  # propios de la entidad, y aumentará el valor de adquisición de la participación»: no es renta y
  # no se publica (decisión 11). Por la misma razón que en la letra a), el tramo del porcentaje es el
  # único producto y la liberalidad es la **resta** de ese tramo, de modo que su suma con la
  # aportación reaparece exactamente la diferencia a favor de la entidad (nota de redondeo congelada
  # del ticket y decisión 11).
  definition partner_liberality_amount equals
    let partner_contribution_amount equals
      difference_favouring_entity
      * (Decimal.max of 0%, (Decimal.min of participation_percentage, 100%))
    in
    difference_favouring_entity - partner_contribution_amount
```
