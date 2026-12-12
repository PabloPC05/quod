> Module Iva_tax_rate
> Using Fiscal_types

# W4-IVA-04 — Tipos impositivos del Impuesto sobre el Valor Añadido: tipo general del 21 por ciento, tipos reducidos del 10, 4 y 0 por ciento y calificación de la operación

El módulo cubre los arts. 90 y 91 de la Ley 37/1992 —el tipo general del 21 por ciento, los tipos
reducidos del 10 y del 4 por ciento, el tipo del 0 por ciento de las entregas en concepto de
donativos y la regla de que el tipo aplicable es el vigente en el momento del devengo— y publica,
además, las tres consecuencias de la calificación de la operación de los arts. 4 y 5 con el art. 7 y
las exenciones de los arts. 20 a 25: sujeto, exento y sujeto no exento. Los arts. 90 y 91 no
contienen ninguna escala ni ningún umbral cuantitativo que el módulo tenga que reproducir: el
porcentaje se publica como fracción y la clase de tipo entra del llamador, porque los apartados uno,
dos y cuatro del art. 91 enumeran bienes y servicios con criterios cualitativos.

Texto literal copiado sin modificar de `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (norma
`LIVA_37_1992` del `sources/MANIFEST.json`, `BOE-A-1992-28740`, commit
`0867881142a53c353d9a33b19995bfa3eec1d349`, SHA-256
`3bdbda4a0303edf10f8a9c4d5d6288fafacbe1deeef64412e1995d7bfc7b3b10`, líneas 3703 a 3932). El
artículo 91 se transcribe entero, con las tres notas de consolidación «Téngase en cuenta» que
documentan las redacciones con efectos 1 de diciembre de 2026 y con las redacciones anteriores que
esas notas reproducen; las notas van sangradas y no como cita Markdown, porque fuera de las
directivas `> Module` y `> Using` un `>` inicial es una directiva de módulo en Catala 1.3.2.

Decisiones de modelado que el texto legal no cierra y que se aplican aquí:

1. **El tipo es una fracción en `[0, 1]` y nunca se convierte a `money` (ADR 003 §3.e.2).** El
   21, el 10, el 4 y el 0 por ciento son `21%`, `10%`, `4%` y `0%`, que Catala lee como `0.21`,
   `0.1`, `0.04` y `0.0`. No hay ninguna magnitud en euros que represente un tipo.
2. **Redondeo único (ADR 003 §3.d).** La cuota devengada es un solo producto sobre `money`,
   `$1.00 * (rate * (decimal of taxable_base))`: el tipo y la base se componen en `decimal` y la
   conversión a `money` ocurre una sola vez, al cerrar el producto. No hay ningún intermedio
   `money` entre dos operaciones.
3. **La clase de tipo entra del llamador (art. 91.uno, dos y cuatro).** El art. 91 enumera bienes
   y servicios con criterios que no son calculables desde `sources/` —«susceptibles de ser habitual
   e idóneamente utilizados para la nutrición humana o animal», «los libros, periódicos y
   revistas», «un grado de discapacidad igual o superior al 33 por ciento»—, así que
   `operation_rate_class` es un dato del llamador y el módulo solo aplica el porcentaje que el
   precepto asigna a cada clase.
4. **El tipo se exige solo en las operaciones sujetas y no exentas.** `tax_rate_applies` es cierto
   únicamente para `SubjectAndNotExempt`: en las exentas del art. 20 y en las no sujetas del art. 7
   no hay tipo que aplicar, y por eso `applicable_tax_rate` es `0%` y la cuota devengada es `$0.00`.
   `applicable_rate_class` devuelve siempre la clase que declaró el llamador, para que el dato no se
   pierda: la clase describe el bien o el servicio y su ausencia de gravamen es un hecho distinto.
5. **La fecha de devengo se recibe y no se compara (art. 90.dos).** «El tipo impositivo aplicable a
   cada operación será el vigente en el momento del devengo» es la razón por la que `accrual_date`
   está en la interfaz; el módulo no la compara con ninguna entrada en vigor porque `sources/` no
   fija ninguna para los tipos de 2026 y el art. 91 no contiene una escala temporal (ADR 014 §1).
6. **La cuota devengada conserva el signo (ADR 003 §4.1).** El art. 90 y el art. 91 no acotan el
   resultado a `$0`, así que el módulo no lo hace: una base imponible negativa —un dato fuera del
   dominio de los arts. 78 y 79— da una cuota negativa y el signo se ve, del mismo modo que una
   pérdida patrimonial negativa en la Oleada 1. Acotar a `$0` sin precepto ocultaría el error de
   quien llama.
7. **El art. 91.tres no añade un tipo propio.** «Lo dispuesto en los apartados uno.1 y dos.1 de
   este artículo será también aplicable a las ejecuciones de obra que sean prestaciones de
   servicios [...] y tengan como resultado inmediato la obtención de alguno de los bienes a cuya
   entrega resulte aplicable uno de los tipos reducidos» extiende las clases del 10 y del 4 por
   ciento a las ejecuciones de obra; el llamador declara la clase del bien resultante y el módulo
   no la deduce.
8. **Sin `label` ni `exception` (AGENTS.md §1.2).** Las tres salidas del primer *scope* son
   funciones totales de una enumeración de tres valores y el tipo es una función total de dos
   enumeraciones; no hay dos reglas que concurran sobre la misma salida, así que no hace falta
   jerarquía de excepciones ni condición negativa alguna.
9. **La condición de entidad sin fines lucrativos del art. 91.cuatro es un hecho del llamador.** El
   precepto remite al art. 2 de la Ley 49/2002 y a los fines de interés general de su art. 3; el
   módulo recibe la clase `ZeroRate` ya calificada y no comprueba la condición de la entidad.

## Artículo 90. Tipo impositivo general.

Uno. El Impuesto se exigirá al tipo del 21 por ciento, salvo lo dispuesto en el artículo siguiente.

    > **Atención:** esta última actualización del apartado 1 surte efectos desde el 1 de septiembre de 2012.

Dos. El tipo impositivo aplicable a cada operación será el vigente en el momento del devengo.

Tres. En las reimportaciones de bienes que hayan sido exportados temporalmente fuera de la Comunidad y que se efectúen después de haber sido objeto en un país tercero de trabajos de reparación, transformación, adaptación, ejecuciones de obra o incorporación de otros bienes, se aplicará el tipo impositivo que hubiera correspondido a las operaciones indicadas si se hubiesen realizado en el territorio de aplicación del Impuesto.

En las operaciones asimiladas a las importaciones de bienes que hayan sido exclusivamente objeto de servicios exentos mientras han permanecido vinculados a los regímenes o situaciones a que se refieren los artículos 23 y 24 de esta Ley, se aplicará el tipo impositivo que hubiera correspondido a los citados servicios si no hubiesen estado exentos.

    > <small>Se modifica el apartado 1, con efectos desde el 1 de septiembre de 2012, por el art. 23.2 del Real Decreto-ley 20/2012, de 13 de julio. [Ref. BOE-A-2012-9364](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9364).</small>

    > <small>Se modifica el apartado 1 por el art. 79 .1 de la Ley 26/2009, de 23 de diciembre. [Ref. BOE-A-2009-20765](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20765).</small>

    > <small>Se modifica el apartado 3 por el art. 28.13 del Real Decreto-Ley 12/1995, de 28 de diciembre. [Ref. BOE-A-1995-27964](https://www.boe.es/buscar/doc.php?id=BOE-A-1995-27964)</small>

    > <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 1995, por el art. 78.1 de la Ley 41/1994, de 30 de diciembre. [Ref. BOE-A-1994-28967](https://www.boe.es/buscar/doc.php?id=BOE-A-1994-28967)</small>

## Artículo 91. Tipos impositivos reducidos.

Uno. Se aplicará el tipo del 10 por ciento a las operaciones siguientes:

1\. Las entregas, adquisiciones intracomunitarias o importaciones de los bienes que se indican a continuación:

1.º Las sustancias o productos, cualquiera que sea su origen que, por sus características, aplicaciones, componentes, preparación y estado de conservación, sean susceptibles de ser habitual e idóneamente utilizados para la nutrición humana o animal, de acuerdo con lo establecido en el Código Alimentario y las disposiciones dictadas para su desarrollo.

Se excluyen de lo dispuesto en el párrafo anterior:

a) Las bebidas alcohólicas.

Se entiende por bebida alcohólica todo líquido apto para el consumo humano por ingestión que contenga alcohol etílico.

b) Las bebidas refrescantes, zumos y gaseosas con azúcares o edulcorantes añadidos.

A los efectos de este número no tendrán la consideración de alimento el tabaco ni las sustancias no aptas para el consumo humano o animal en el mismo estado en que fuesen objeto de entrega, adquisición intracomunitaria o importación.

2.º Los animales, vegetales y los demás productos susceptibles de ser utilizados habitual e idóneamente para la obtención de los productos a que se refiere el número anterior, directamente o mezclados con otros de origen distinto.

Se comprenden en este número los animales destinados a su engorde antes de ser utilizados en el consumo humano o animal y los animales reproductores de los mismos o de aquellos otros a que se refiere el párrafo anterior.

3.º Los siguientes bienes cuando por sus características objetivas, envasado, presentación y estado de conservación, sean susceptibles de ser utilizados directa, habitual e idóneamente en la realización de actividades agrícolas, forestales o ganaderas: semillas y materiales de origen exclusivamente animal o vegetal susceptibles de originar la reproducción de animales o vegetales; fertilizantes, residuos orgánicos, correctores y enmiendas, herbicidas, plaguicidas de uso fitosanitario o ganadero; los plásticos para cultivos en acolchado, en túnel o en invernadero y las bolsas de papel para la protección de las frutas antes de su recolección.

4.º Las aguas aptas para la alimentación humana o animal o para el riego, incluso en estado sólido.

5.º Los medicamentos de uso veterinario.

6.º Los siguientes bienes:

a) Los productos farmacéuticos comprendidos en el Capítulo 30 «Productos farmacéuticos» de la Nomenclatura Combinada, susceptibles de uso directo por el consumidor final, distintos de los incluidos en el número 5.º de este apartado uno.1 y de aquellos a los que les resulte de aplicación el tipo impositivo establecido en el número 3.º del apartado dos.1 de este artículo.

b) **(Suprimida)**

c) Los equipos médicos, aparatos y demás instrumental, relacionados en el apartado octavo del anexo de esta Ley, que por sus características objetivas, estén diseñados para aliviar o tratar deficiencias, para uso personal y exclusivo de personas que tengan deficiencias físicas, mentales, intelectuales o sensoriales, sin perjuicio de lo previsto en el apartado dos.1 de este artículo.

No se incluyen en esta letra otros accesorios, recambios y piezas de repuesto de dichos bienes.

7.º Los edificios o partes de los mismos aptos para su utilización como viviendas, incluidas las plazas de garaje, con un máximo de dos unidades, y anexos en ellos situados que se transmitan conjuntamente.

En lo relativo a esta ley no tendrán la consideración de anexos a viviendas los locales de negocio, aunque se transmitan conjuntamente con los edificios o parte de los mismos destinados a viviendas.

No se considerarán edificios aptos para su utilización como viviendas las edificaciones destinadas a su demolición a que se refiere el artículo 20, apartado uno, número 22.º, parte A), letra c) de esta ley.

8.º Las flores, las plantas vivas de carácter ornamental, así como las semillas, bulbos, esquejes y otros productos de origen exclusivamente vegetal susceptibles de ser utilizados en su obtención.

2\. Las prestaciones de servicios siguientes:

1.º Los transportes de viajeros y sus equipajes.

2.º Los servicios de hostelería, acampamento y balneario, los de restaurantes y, en general, el suministro de comidas y bebidas para consumir en el acto, incluso si se confeccionan previo encargo del destinatario.

Se incluyen en este número los arrendamientos de apartamentos o viviendas amueblados a que se refiere el artículo 20.Uno.23.º, letra e’) de esta ley.

    > Téngase en cuenta que esta actualización del apartado 2º produce efectos el 1 de diciembre de 2026, según establece el art. 7.2 del Real Decreto-ley 26/2026, de 29 de septiembre. [Ref. BOE-A-2026-20266#a7](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-20266)

    > Redacción anterior:

    > "2.º Los servicios de hostelería, acampamento y balneario, los de restaurantes y, en general, el suministro de comidas y bebidas para consumir en el acto, incluso si se confeccionan previo encargo del destinatario."

3.º Las efectuadas en favor de titulares de explotaciones agrícolas, forestales o ganaderas, necesarias para el desarrollo de las mismas, que se indican a continuación: plantación, siembra, injertado, abonado, cultivo y recolección; embalaje y acondicionamiento de los productos, incluido su secado, limpieza, descascarado, troceado, ensilado, almacenamiento y desinfección de los productos; cría, guarda y engorde de animales; nivelación, explanación o abancalamiento de tierras de cultivo; asistencia técnica; la eliminación de plantas y animales dañinos y la fumigación de plantaciones y terrenos; drenaje; tala, entresaca, astillado y descortezado de árboles y limpieza de bosques; y servicios veterinarios.

Lo dispuesto en el párrafo anterior no será aplicable en ningún caso a las cesiones de uso o disfrute o arrendamiento de bienes.

Igualmente se aplicará este tipo impositivo a las prestaciones de servicios realizadas por las cooperativas agrarias a sus socios como consecuencia de su actividad cooperativizada y en cumplimiento de su objeto social, incluida la utilización por los socios de la maquinaria en común.

4.º Los servicios de limpieza de vías públicas, parques y jardines públicos.

5.º Los servicios de recogida, almacenamiento, transporte, valorización o eliminación de residuos, limpieza de alcantarillados públicos y desratización de los mismos y la recogida o tratamiento de las aguas residuales.

Se comprenden en el párrafo anterior los servicios de cesión, instalación y mantenimiento de recipientes normalizados utilizados en la recogida de residuos.

Se incluyen también en este número los servicios de recogida o tratamiento de vertidos en aguas interiores o marítimas.

6.º La entrada a bibliotecas, archivos y centros de documentación, museos, galerías de arte, pinacotecas, salas cinematográficas, teatros, circos, festejos taurinos, conciertos, y a los demás espectáculos culturales en vivo.

7.º Las prestaciones de servicios a que se refiere el número 8º del apartado uno del artículo 20 de esta ley cuando no estén exentas de acuerdo con dicho precepto ni les resulte de aplicación el tipo impositivo establecido en el número 3º del apartado dos.2 de este artículo.

8.º Los espectáculos deportivos de carácter aficionado.

9.º Las exposiciones y ferias de carácter comercial.

10.º Las ejecuciones de obra de renovación y reparación realizadas en edificios o partes de los mismos destinados a viviendas, cuando se cumplan los siguientes requisitos:

a) Que el destinatario sea persona física, no actúe como empresario o profesional y utilice la vivienda a que se refieren las obras para su uso particular.

No obstante lo dispuesto en el párrafo anterior, también se comprenderán en este número las citadas ejecuciones de obra cuando su destinatario sea una comunidad de propietarios o cuando se trate de viviendas destinadas a su arrendamiento como vivienda habitual, cualquiera que sea la condición del arrendador.

La aplicación del tipo reducido queda condicionada a que el importe de la contraprestación de las ejecuciones de obras haya sido satisfecho mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito a favor de los sujetos pasivos que las realicen.

b) Que la construcción o rehabilitación de la vivienda a que se refieren las obras haya concluido al menos dos años antes del inicio de estas últimas.

c) Que la persona que realice las obras no aporte materiales para su ejecución o, en el caso de que los aporte, su coste no exceda del 40 por ciento de la base imponible de la operación.

    > Téngase en cuenta que esta actualización del apartado 10º produce efectos el 1 de diciembre de 2026, según establece el art. 7.2 del Real Decreto-ley 26/2026, de 29 de septiembre. [Ref. BOE-A-2026-20266#a7](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-20266)

    > Redacción anterior:

    > "10.º Las ejecuciones de obra de renovación y reparación realizadas en edificios o partes de los mismos destinados a viviendas, cuando se cumplan los siguientes requisitos:

    > a) Que el destinatario sea persona física, no actúe como empresario o profesional y utilice la vivienda a que se refieren las obras para su uso particular.

    > No obstante lo dispuesto en el párrafo anterior, también se comprenderán en este número las citadas ejecuciones de obra cuando su destinatario sea una comunidad de propietarios.

    > b) Que la construcción o rehabilitación de la vivienda a que se refieren las obras haya concluido al menos dos años antes del inicio de estas últimas.

    > c) Que la persona que realice las obras no aporte materiales para su ejecución o, en el caso de que los aporte, su coste no exceda del 40 por ciento de la base imponible de la operación."

11.º Los arrendamientos con opción de compra de edificios o partes de los mismos destinados exclusivamente a viviendas, incluidas las plazas de garaje, con un máximo de dos unidades, y anexos en ellos situados que se arrienden conjuntamente.

12.º La cesión de los derechos de aprovechamiento por turno de edificios, conjuntos inmobiliarios o sectores de ellos arquitectónicamente diferenciados cuando el inmueble tenga, al menos, diez alojamientos, de acuerdo con lo establecido en la normativa reguladora de estos servicios.

13.º Los prestados por intérpretes, artistas, directores y técnicos, que sean personas físicas, a los productores de películas cinematográficas susceptibles de ser exhibidas en salas de espectáculos y a los organizadores de obras teatrales y musicales.

3\. Las siguientes operaciones:

1.º Las ejecuciones de obras, con o sin aportación de materiales, consecuencia de contratos directamente formalizados entre el promotor y el contratista que tengan por objeto la construcción o rehabilitación de edificaciones o partes de las mismas destinadas principalmente a viviendas, incluidos los locales, anejos, garajes, instalaciones y servicios complementarios en ellos situados.

Se considerarán destinadas principalmente a viviendas, las edificaciones en las que al menos el 50 por ciento de la superficie construida se destine a dicha utilización.

2.º Las ventas con instalación de armarios de cocina y de baño y de armarios empotrados para las edificaciones a que se refiere el número 1º anterior, que sean realizadas como consecuencia de contratos directamente formalizados con el promotor de la construcción o rehabilitación de dichas edificaciones.

3.º Las ejecuciones de obra, con o sin aportación de materiales, consecuencia de contratos directamente formalizados entre las Comunidades de Propietarios de las edificaciones o partes de las mismas a que se refiere el número 1º anterior y el contratista que tengan por objeto la construcción de garajes complementarios de dichas edificaciones, siempre que dichas ejecuciones de obra se realicen en terrenos o locales que sean elementos comunes de dichas Comunidades y el número de plazas de garaje a adjudicar a cada uno de los propietarios no exceda de dos unidades.

4\. Las importaciones de objetos de arte, antigüedades y objetos de colección, cualquiera que sea el importador de los mismos, y las entregas de objetos de arte realizadas por las siguientes personas:

1.º Por sus autores o derechohabientes.

2.º Por empresarios o profesionales distintos de los revendedores de objetos de arte a que se refiere el artículo 136 de esta Ley, cuando tengan derecho a deducir íntegramente el Impuesto soportado por repercusión directa o satisfecho en la adquisición o importación del mismo bien.

5\. Las adquisiciones intracomunitarias de objetos de arte cuando el proveedor de los mismos sea cualquiera de las personas a que se refieren los números 1.º y 2.º del número 4 precedente.

Dos. Se aplicará el tipo del 4 por ciento a las operaciones siguientes:

1\. Las entregas, adquisiciones intracomunitarias o importaciones de los bienes que se indican a continuación:

1.º Los siguientes productos:

a) El pan común, así como la masa de pan común congelada y el pan común congelado destinados exclusivamente a la elaboración del pan común.

b) Las harinas panificables.

c) Los siguientes tipos de leche producida por cualquier especie animal: natural, certificada, pasterizada, concentrada, desnatada, esterilizada, UHT, evaporada, en polvo y fermentada.

d) Los quesos.

e) Los huevos.

f) Las frutas, verduras, hortalizas, legumbres, tubérculos y cereales, que tengan la condición de productos naturales de acuerdo con el Código Alimentario y las disposiciones dictadas para su desarrollo.

g) Los aceites de oliva.

2.º Los libros, periódicos y revistas, incluso cuando tengan la consideración de servicios prestados por vía electrónica, que no contengan única o fundamentalmente publicidad y no consistan íntegra o predominantemente en contenidos de vídeo o música audible, así como los elementos complementarios que se entreguen conjuntamente con aquellos mediante precio único.

Se comprenderán en este número las ejecuciones de obra que tengan como resultado inmediato la obtención de un libro, periódico o revista en pliego o en continuo, de un fotolito de dichos bienes o que consistan en la encuadernación de los mismos.

A estos efectos tendrán la consideración de elementos complementarios las cintas magnetofónicas, discos, videocasetes y otros soportes sonoros o videomagnéticos similares que constituyan una unidad funcional con el libro, periódico o revista, perfeccionando o completando su contenido y que se vendan con ellos, con las siguientes excepciones:

a) Los discos y cintas magnetofónicas que contengan exclusivamente obras musicales y cuyo valor de mercado sea superior al del libro, periódico o revista con el que se entreguen conjuntamente.

b) Los videocasetes y otros soportes sonoros o videomagnéticos similares que contengan películas cinematográficas, programas o series de televisión de ficción o musicales y cuyo valor de mercado sea superior al del libro, periódico o revista con el que se entreguen conjuntamente.

c) Los productos informáticos grabados por cualquier medio en los soportes indicados en las letras anteriores, cuando contengan principalmente programas o aplicaciones que se comercialicen de forma independiente en el mercado.

Se entenderá que los libros, periódicos y revistas contienen fundamentalmente publicidad cuando más del 90 por ciento de los ingresos que proporcionen a su editor se obtengan por este concepto.

Se considerarán comprendidos en este número las partituras, mapas y cuadernos de dibujo, excepto los artículos y aparatos electrónicos.

3.º Los medicamentos de uso humano, así como las formas galénicas, fórmulas magistrales y preparados oficinales.

4.º Los vehículos para personas con movilidad reducida a que se refiere el número 20 del Anexo I del Real Decreto Legislativo 339/1990, de 2 de marzo, por el que se aprueba el Texto Articulado de la Ley sobre Tráfico, Circulación de Vehículos a Motor y Seguridad Vial, en la redacción dada por el Anexo II A del Real Decreto 2822/1998, de 23 de diciembre, por el que se aprueba el Reglamento General de Vehículos, y las sillas de ruedas para uso exclusivo de personas con discapacidad.

Los vehículos destinados a ser utilizados como autotaxis o autoturismos especiales para el transporte de personas con discapacidad en silla de ruedas, bien directamente o previa su adaptación, así como los vehículos a motor que, previa adaptación o no, deban transportar habitualmente a personas con discapacidad en silla de ruedas o con movilidad reducida, con independencia de quien sea el conductor de los mismos.

La aplicación del tipo impositivo reducido a los vehículos comprendidos en el párrafo anterior requerirá el previo reconocimiento del derecho del adquirente, que deberá justificar el destino del vehículo.

A efectos de este apartado dos, se considerarán personas con discapacidad aquellas con un grado de discapacidad igual o superior al 33 por ciento. El grado de discapacidad deberá acreditarse mediante certificación o resolución expedida por el Instituto de Mayores y Servicios Sociales o el órgano competente de la comunidad autónoma.

5.º Las prótesis, ortesis e implantes internos para personas con discapacidad.

6.º Las viviendas calificadas administrativamente como de protección oficial de régimen especial o de promoción pública, así como las viviendas protegidas sujetas a calificación permanente o indefinida, cuando las entregas se efectúen por sus promotores, incluidos los garajes y anexos situados en el mismo edificio que se transmitan conjuntamente. A estos efectos, el número de plazas de garaje no podrá exceder de dos unidades.

Las viviendas que sean adquiridas por las entidades que apliquen el régimen especial previsto en el capítulo III del título VII de la Ley 27/2014, de 27 de noviembre, del Impuesto sobre Sociedades, siempre que a las rentas derivadas de su posterior arrendamiento les sea aplicable la bonificación establecida en el apartado 1 del artículo 49 de la citada ley. A estos efectos, la entidad adquirente comunicará esta circunstancia al sujeto pasivo con anterioridad al devengo de la operación en la forma que se determine reglamentariamente.

    > Téngase en cuenta que esta actualización del apartado 6º produce efectos el 1 de diciembre de 2026, según establece el art. 7.2 del Real Decreto-ley 26/2026, de 29 de septiembre. [Ref. BOE-A-2026-20266#a7](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-20266)

    > Redacción anterior:

    > "6.º Las viviendas calificadas administrativamente como de protección oficial de régimen especial o de promoción pública, cuando las entregas se efectúen por sus promotores, incluidos los garajes y anexos situados en el mismo edificio que se transmitan conjuntamente. A estos efectos, el número de plazas de garaje no podrá exceder de dos unidades.

    > Las viviendas que sean adquiridas por las entidades que apliquen el régimen especial previsto en el capítulo III del Título VII del Texto Refundido de la Ley del Impuesto sobre Sociedades aprobado por el Real Decreto Legislativo 4/2004, de 5 de marzo, siempre que a las rentas derivadas de su posterior arrendamiento les sea aplicable la bonificación establecida en el apartado 1 del artículo 54 de la citada Ley. A estos efectos, la entidad adquirente comunicará esta circunstancia al sujeto pasivo con anterioridad al devengo de la operación en la forma que se determine reglamentariamente."

7.º) Las compresas, tampones, protegeslips, preservativos y otros anticonceptivos no medicinales.

2\. Las prestaciones de servicios siguientes:

1.º Los servicios de reparación de los vehículos y de las sillas de ruedas comprendidos en el párrafo primero del número 4.º del apartado dos.1 de este artículo y los servicios de adaptación de los autotaxis y autoturismos para personas con discapacidad y de los vehículos a motor a los que se refiere el párrafo segundo del mismo precepto, independientemente de quién sea el conductor de los mismos.

2.º Los arrendamientos con opción de compra de edificios o partes de los mismos destinados exclusivamente a viviendas calificadas administrativamente como de protección oficial de régimen especial o de promoción pública, incluidas las plazas de garaje, con un máximo de dos unidades, y anexos en ellos situados que se arrienden conjuntamente.

3.º Los servicios de teleasistencia, ayuda a domicilio, centro de día y de noche y atención residencial, a que se refieren las letras b), c), d) y e) del apartado 1 del artículo 15 de la Ley 39/2006, de 14 de diciembre, de Promoción de la Autonomía Personal y Atención a las personas en situación de dependencia, siempre que se presten en plazas concertadas en centros o residencias o mediante precios derivados de un concurso administrativo adjudicado a las empresas prestadoras, o como consecuencia de una prestación económica vinculada a tales servicios que cubra más del 10 por ciento de su precio, en aplicación, en ambos casos, de lo dispuesto en la Ley.

Lo dispuesto en este número 3.º no se aplicará a los servicios que resulten exentos por aplicación del número 8.º del apartado uno del artículo 20 de esta Ley.

Tres. Lo dispuesto en los apartados uno.1 y dos.1 de este artículo será también aplicable a las ejecuciones de obra que sean prestaciones de servicios, de acuerdo con lo previsto en el artículo 11 de esta Ley, y tengan como resultado inmediato la obtención de alguno de los bienes a cuya entrega resulte aplicable uno de los tipos reducidos previstos en dichos preceptos.

El contenido del párrafo anterior no será de aplicación a las ejecuciones de obra que tengan por objeto la construcción o rehabilitación de viviendas de protección oficial de régimen especial o de promoción pública a que se refiere el apartado uno.3 de este artículo.

Cuatro. Se aplicará el tipo del 0 por ciento a las entregas de bienes realizadas en concepto de donativos a las entidades sin fines lucrativos definidas de acuerdo con lo dispuesto en el artículo 2 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, siempre que se destinen por las mismas a los fines de interés general que desarrollen de acuerdo con lo dispuesto por el artículo 3, apartado 1.º, de dicha Ley.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner (`docs/wave4_backlog/iva_nucleo.json`, ticket
`W4-IVA-04`, huella `01632e13c0c55c3d8d6eabcb897a3c340260fbe0a2dc4a2514aeb36a9336047c`) fija las
dos enumeraciones y los tres *scopes* obligatorios. Se pega completa y sin cambios:

- `IvaOperationQualification`: la sujeción y la exención ya calificadas por el llamador, en tres
  clases (`SubjectAndNotExempt`, `Exempt`, `NotSubject`). No se enumeran los 28 números del art. 20.
- `IvaTaxRateClass`: las cuatro clases de tipo de los arts. 90.uno, 91.uno, 91.dos y 91.cuatro.
- `IvaTaxableEvent` publica las tres consecuencias de la calificación.
- `IvaTaxRate` publica la clase, la fracción del tipo y si el tipo se exige.
- `IvaTaxAmount` publica la cuota devengada con un único redondeo al céntimo; su `internal
  vat_rate` es la fracción en `decimal` que se aplica a la base, y es `decimal` precisamente para
  que el producto final sobre `money` sea el único redondeo de la cadena (ADR 003 §3.d).

```catala-metadata
declaration enumeration IvaOperationQualification:
  # Arts. 4 y 5 con el art. 7 y las exenciones de los arts. 20 a 25: la sujeción
  # y la exención entran calificadas por el llamador y no se enumeran.
  -- SubjectAndNotExempt
  -- Exempt
  -- NotSubject

declaration enumeration IvaTaxRateClass:
  # Art. 90.uno: 21 por ciento. Art. 91.uno: 10 por ciento. Art. 91.dos: 4 por
  # ciento. Art. 91.cuatro: 0 por ciento.
  -- GeneralRate
  -- ReducedRate
  -- SuperReducedRate
  -- ZeroRate

declaration scope IvaTaxableEvent:
  # Arts. 4, 5, 7 y 20 a 25: consecuencia de la calificación de la operación.
  input operation_qualification content IvaOperationQualification
  output is_subject_to_tax content boolean
  output is_exempt_from_tax content boolean
  output is_taxable_operation content boolean

declaration scope IvaTaxRate:
  # Art. 90.uno y dos y art. 91: tipo aplicable a la operación.
  input operation_qualification content IvaOperationQualification
  input operation_rate_class content IvaTaxRateClass
  input accrual_date content date
  output applicable_rate_class content IvaTaxRateClass
  output applicable_tax_rate content decimal
  output tax_rate_applies content boolean

declaration scope IvaTaxAmount:
  # Arts. 90 y 91 sobre la base imponible de los arts. 78 y 79: cuota devengada,
  # con un único redondeo al céntimo.
  input taxable_base content money
  input operation_qualification content IvaOperationQualification
  input operation_rate_class content IvaTaxRateClass
  input accrual_date content date
  internal vat_rate content decimal
  output accrued_vat_amount content money
```

## La implementación

```catala
scope IvaTaxableEvent:
  # Art. 4.uno: «Estarán sujetas al impuesto las entregas de bienes y prestaciones de servicios
  # realizadas en el ámbito espacial del impuesto por empresarios o profesionales a título
  # oneroso, con carácter habitual u ocasional, en el desarrollo de su actividad empresarial o
  # profesional». Art. 5.uno para las adquisiciones intracomunitarias. El
  # art. 7 enumera los supuestos de no sujeción y los arts. 20 a 25 los de exención; los dos entran
  # ya calificados por el llamador, y aquí solo se publican las tres consecuencias: sujeto, exento
  # y sujeto no exento.
  definition is_subject_to_tax equals
    operation_qualification = SubjectAndNotExempt or operation_qualification = Exempt

  definition is_exempt_from_tax equals
    operation_qualification = Exempt

  definition is_taxable_operation equals
    operation_qualification = SubjectAndNotExempt

scope IvaTaxRate:
  # Art. 90.uno: «El Impuesto se exigirá al tipo del 21 por ciento, salvo lo dispuesto en el
  # artículo siguiente», y art. 91 para los tipos reducidos. Solo hay tipo en las operaciones
  # sujetas y no exentas: en las exentas de los arts. 20 a 25 y en las no sujetas del art. 7 no se
  # devenga ninguna cuota, y por eso `tax_rate_applies` es falso y la fracción es cero.
  definition tax_rate_applies equals
    operation_qualification = SubjectAndNotExempt

  # Art. 91.uno, dos y cuatro: la clase que corresponde al bien, al servicio o a la ejecución de
  # obra la declara el llamador con los criterios cualitativos del precepto (decisión 3). El
  # módulo la publica tal cual para que el dato no se pierda cuando la operación no soporta tipo.
  # Art. 91.tres no añade clase propia: extiende las del 10 y el 4 por ciento a las ejecuciones de
  # obra con resultado inmediato de los bienes de los apartados uno.1 y dos.1 (decisión 7).
  definition applicable_rate_class equals operation_rate_class

  # Art. 90.uno: el 21 por ciento. Art. 91.uno: el 10 por ciento. Art. 91.dos: el 4 por ciento.
  # Art. 91.cuatro: el 0 por ciento de las entregas en concepto de donativos a las entidades del
  # art. 2 de la Ley 49/2002. Las cuatro fracciones son literales del precepto y no se convierten
  # a `money` (ADR 003 §3.e.2). Art. 90.dos: el tipo aplicable es el vigente en el devengo, y la
  # fecha que lo determina la aporta el llamador (decisión 5).
  definition applicable_tax_rate equals
    if tax_rate_applies then
      (match operation_rate_class with pattern
       -- GeneralRate: 21%
       -- ReducedRate: 10%
       -- SuperReducedRate: 4%
       -- ZeroRate: 0%)
    else 0%

scope IvaTaxAmount:
  # Art. 90.uno, art. 91.uno, art. 91.dos y art. 91.cuatro: la fracción del tipo que se aplica a la
  # base imponible de los arts. 78 y 79. Se arrastra en `decimal` y no se convierte a `money`: es
  # el tipo, no un importe (ADR 003 §3.e.2).
  definition vat_rate equals
    if operation_qualification = SubjectAndNotExempt then
      (match operation_rate_class with pattern
       -- GeneralRate: 21%
       -- ReducedRate: 10%
       -- SuperReducedRate: 4%
       -- ZeroRate: 0%)
    else 0%

  # Arts. 90 y 91: la cuota devengada es el tipo por la base imponible. Un solo producto sobre
  # `money` —`$1.00 * (…)`— con un único redondeo al céntimo (ADR 003 §3.d): la fracción se
  # compone con la base en `decimal` y la conversión a `money` ocurre una sola vez, al cerrar la
  # operación. No se acota a `$0`: el art. 90 y el art. 91 no lo mandan y el signo de un dato fuera
  # de dominio tiene que verse (ADR 003 §4.1).
  definition accrued_vat_amount equals
    $1.00 * (vat_rate * (decimal of taxable_base))
```
