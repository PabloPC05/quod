# ADR 075 — Criterios jurídicos para dudas de Navarra (Oleada 2C)

- **Fecha:** 2026-12-26
- **Estado:** Criterios del Planner cerrados con el texto fijado; se deben aplicar al revisar los cierres de los tickets indicados.
- **Ámbito:** W2-NA-03, W2-NA-07 a W2-NA-12, W2-NA-14, W2-NA-15, W2-NA-22 a W2-NA-24, W2-NA-28 a W2-NA-30, W2-NA-31 a W2-NA-37, W2-NA-39 a W2-NA-44.
- **Fuente primaria:** `sources/ccaa/2026/navarra/BON-n-2008-90013.md`, Decreto Foral Legislativo 4/2008, texto consolidado fijado en `sources/MANIFEST.json#CCAA_NAVARRA`.
- **Criterio de interpretación:** las citas entrecomilladas son literales de la fuente fijada. Las conclusiones identifican qué regla aplica; no añaden hechos al texto legal.

## W2-NA-07 — arts. 15.3.c) y 16.1.g): descuento común y límite de valoración

El artículo 16.1.g) fija el precio ofertado al público «deduciendo los descuentos ordinarios o comunes». Define como tales los ofrecidos a colectivos similares y los promocionales generales vigentes; para «cualquier otro distinto de los anteriores» limita la parte computable a la menor entre el 15 por 100 de aquel precio y 1.000 euros anuales. Si las restantes contraprestaciones son inferiores a 60.000 euros, la valoración final tampoco puede superar el 10 por 100 de estas.

**Decisión.** Se descuentan primero del precio público los descuentos ordinarios o promocionales generales. Sobre el precio así obtenido, el descuento adicional del empleado solo reduce la valoración hasta el menor entre el 15 por 100 y 1.000 euros; después se aplica, cuando las restantes contraprestaciones sean inferiores a 60.000 euros, el límite del 10 por 100. Por ello, con precio público de 10.000 euros, descuento general de 999,99 euros y precio pagado de cero, la valoración es 8.000,01 euros; con 59.999,99 euros de restantes contraprestaciones y valoración previa de 100.000 euros, queda en 6.000 euros tras el redondeo monetario. El caso Oracle de 16.1.g) que omitía el límite común de 1.000 euros se corrige contra esta lectura literal. El comportamiento de una entrada negativa de transporte no es una regla fiscal: la prueba solo cubre robustez del dominio de entrada.

## W2-NA-08 — arts. 17.2.b), c) y d): reducciones fuera de la interfaz

El artículo 17.2.b) condiciona el 40 por 100 a determinadas prestaciones de los ordinales 1.º y 2.º del artículo 14.2.a) y a dos años desde la primera aportación. Las letras c) y d) remiten, respectivamente, a prestaciones por dependencia o invalidez «en los términos y grados que se fijen reglamentariamente» y a prestaciones por fallecimiento de ciertos seguros. El artículo 17.3 excluye las prestaciones percibidas en forma de renta.

**Decisión.** W2-NA-08 implementa solo la reducción general del 30 por 100 del artículo 17.2.a), con las entradas congeladas `irregular_employment_income` y `generation_period_years`. Las reducciones de las letras b), c) y d), así como sus condiciones de prestación y forma de cobro, quedan fuera de ese contrato y no se infieren de la interfaz. No hay discrepancia normativa en el alcance elegido; ampliar el contrato exige otro ticket Planner.

## W2-NA-10 — arts. 25.2, 25.3 y disposición adicional trigésima

El artículo 25.2.a) establece el 70 por 100 para arrendamientos intermediados por la sociedad pública y eleva ese mismo porcentaje al 90 por 100 si la vivienda está en zona tensionada. La letra b) establece el 50 por 100 para vivienda permanente en zona tensionada. El artículo 25.3 ordena aplicar la reducción por irregularidad «una vez aplicada, en su caso, la reducción del apartado anterior». La disposición adicional trigésima suspende los porcentajes del 90 y 50 por 100 hasta el período en que las zonas estén declaradas y publicadas.

**Decisión.** Las letras a) y b) describen modalidades alternativas de reducción del apartado 2. La modalidad específica de intermediación pública de la letra a) rige sus contratos (70 por 100 o 90 por 100 en zona tensionada); la letra b) rige los contratos permanentes tensionados que no se encuadren en la letra a) (50 por 100). No se acumulan ambos porcentajes. El 30 por 100 del apartado 3 se aplica después al rendimiento que cumpla sus requisitos, limitado a 300.000 euros íntegros elegibles y excluido si hay cobro fraccionado. La condición de zona tensionada se recibe como hecho externo; el módulo no afirma que una zona concreta estuviera declarada en un período concreto.

## W2-NA-11 — arts. 28.d), 28.e) y 29.2: primas y especialidades no representadas

El artículo 28.d) establece como regla general que la prima de emisión reduce el valor de adquisición hasta anularlo y que el exceso tributa. Para valores no admitidos a negociación añade el límite ligado a la diferencia positiva entre fondos propios del último ejercicio cerrado y valor de adquisición, con minoraciones expresas por reservas distribuidas e indisponibles. La letra e) exige cumulativamente las condiciones de sus ordinales a') a e'). El artículo 29.2 difiere la integración de pérdidas de activos homogéneos adquiridos dentro de los dos meses anteriores o posteriores, a medida que se transmitan los activos que permanecen.

**Decisión.** W2-NA-11 conserva el modelo congelado de la prima ordinaria y deja `deferred_negative_income` como saldo negativo diferido, conforme al mandato temporal expreso del artículo 29.2. La entrada de W2-NA-11 para prima se limita al supuesto de valores no admitidos a negociación; su elegibilidad y los datos de fondos propios ya ajustados por reservas son precondiciones del llamador. El contrato no calcula la especialidad del artículo 28.e), porque no recibe todas sus condiciones cumulativas, ni la regla general de prima en valores negociados. Esos supuestos quedan fuera de alcance, no se presume que sus requisitos se cumplen.

## W2-NA-12 — arts. 30.1.d), 32.1.b) y 32.2: límites del contrato

El artículo 30.1.d) suma a cada porcentaje de anualidad la rentabilidad acumulada hasta constituir una renta diferida; para adquisiciones gratuitas inter vivos solo aplica el porcentaje de las letras b) o c). El artículo 32.1.b) permite gastos necesarios y deterioro para asistencia técnica, arrendamientos de muebles, negocios, minas y subarrendamientos. El artículo 32.2 limita a 300.000 euros los rendimientos íntegros elegibles, aplica el 30 por 100 y excluye el cobro fraccionado.

**Decisión.** W2-NA-12 cubre el capital diferido y las rentas inmediatas de las letras 30.1.a), b) y c), además de los gastos de administración y depósito y la reducción general de irregularidad según su interfaz. No calcula las rentas diferidas de 30.1.d), los gastos del artículo 32.1.b) ni la reducción cuando existe fraccionamiento, porque el contrato no recibe los hechos necesarios. `irregular_mobiliary_income` se interpreta como el subconjunto elegible ya determinado por el llamador y no se suma de nuevo a `other_mobiliary_income`. Cada importe de anualidad se entiende como una anualidad del período, ya que el artículo aplica el porcentaje «a cada anualidad»; no se infiere periodicidad adicional.

## W2-NA-15 — D-6: coordinación de los artículos 34.6 y 36

El artículo 34.6.a) dispone: «Los rendimientos netos derivados de actividades con un periodo de generación superior a dos años, así como aquellos que se califiquen reglamentariamente como obtenidos de forma notoriamente irregular en el tiempo se reducirán en un 30 por 100». A continuación limita la magnitud a la que se aplica: «Los rendimientos íntegros a los que se podrá aplicar la reducción establecida en el párrafo anterior no podrán superar la cuantía de 300.000 euros. Al exceso sobre este importe no se le aplicará reducción alguna». Para actividades forestales, la letra b) fija los porcentajes del 55 o del 65 por 100 según el período de corte.

El artículo 36.A).3 ordena: «Del rendimiento neto positivo calculado de acuerdo con lo dispuesto en el apartado A).2 se deducirá el 5 por 100 del mismo». El artículo 36.B).4 establece, respectivamente, «Con carácter general, el 10 por 100», «Tratándose de actividades agrícolas, ganaderas, forestales o pesqueras, el 35 por 100» y «Tratándose de actividades de transporte de mercancías por carretera, el 45 por 100». La letra D añade que «El importe correspondiente a ingresos por ayudas o subvenciones no exentas se integrará en el rendimiento neto sin aplicación de las reducciones recogidas en las letras A).3 y B).4».

**Decisión.** Son operaciones sucesivas sobre sus respectivas bases, no reducciones alternativas entre los artículos. Primero se determina el rendimiento neto conforme a los artículos 34 y 35 y se aplica, si procede, el artículo 34.6: a la parte admisible de rendimientos íntegros hasta 300.000 euros, con el porcentaje que corresponda; al exceso no se le aplica esa reducción. Después, si el régimen del artículo 36 es aplicable, se aplica a su rendimiento neto positivo la reducción de A).3 o la de B).4 que corresponda. En B).4, el 10 por 100 es la regla general y el 35 o 45 por 100 sustituye esa regla para la actividad específicamente descrita; no se acumulan entre sí. Las ayudas o subvenciones no exentas se integran sin la reducción del artículo 36.A).3 o B).4, según la letra D. El cálculo compuesto conserva `decimal` hasta una conversión final a `money`, conforme a ADR 003 §3.d.

## W2-NA-22 — D-8: límite de deducción por transparencia fiscal internacional

El artículo 51.8 dice: «Esta deducción no podrá exceder de la cuota íntegra que correspondería pagar en España por la renta positiva imputada en la base imponible».

**Decisión.** El límite es la cuota íntegra hipotética que corresponda a esa renta positiva bajo las reglas tributarias navarras aplicables a su integración, y no un tipo medio, marginal o porcentaje autónomo que el ADR pueda elegir. La renta, su clasificación e integración y la cuota íntegra hipotética son hechos/cálculos de la liquidación completa; el módulo de la deducción recibe la cuota íntegra española ya determinada por el llamador como `money` y limita la deducción al menor entre ese importe y el gravamen extranjero admisible. No se inventa una tasa para suplir entradas ausentes.

## W2-NA-23 — D-8: límite de deducción por derechos de imagen

El artículo 52 bis.4.2.º establece: «Estas deducciones no podrán exceder, en su conjunto, de la cuota íntegra que corresponda satisfacer en España por la renta imputada en la base imponible».

**Decisión.** La suma de deducciones enumeradas en el apartado 4 queda limitada a la cuota íntegra española que corresponda a la renta imputada. Se aplica como un techo agregado, no como un techo independiente para cada impuesto o concepto. El llamador aporta esa cuota íntegra hipotética ya calculada con la clasificación y reglas aplicables a la renta; el módulo limita la suma a dicho importe. No se introduce una tasa no expresada por la ley.

## W2-NA-24 — D-9: alcance del régimen de personas trabajadoras desplazadas

El artículo 52 ter.1 permite optar por «tributar por el Impuesto sobre la Renta de no Residentes, manteniendo la condición de sujetos pasivos por el Impuesto sobre la Renta de las Personas Físicas» y fija la duración y condiciones de acceso. El apartado 4 dice: «Este régimen se aplicará de conformidad con los términos y con el procedimiento que establezca la persona titular del departamento competente en materia tributaria».

**Decisión.** W2-NA-24 determina elegibilidad, duración y límites expresos del artículo 52 ter; no calcula la cuota efectiva del régimen. El artículo remite la tributación a las normas del IRNR y el procedimiento a desarrollo departamental, textos no fijados en la fuente de este ticket. La determinación de la cuota bajo esas normas es una precondición del llamador y no se sustituye por una cuota IRPF ordinaria.

## W2-NA-28 — N-D-13: incremento por discapacidad, tope y compatibilidad por actividad

El artículo 62.5.2.º dice que «la deducción a que se refiere el número anterior se verá incrementada en un 50 por 100» o «en un 100 por 100» según el grado de discapacidad. El ordinal 3.º dispone: «El importe de la deducción prevista en este apartado 5 no podrá exceder del importe resultante de aplicar la escala del artículo 59.1 a los rendimientos netos del trabajo».

**Decisión.** Se calcula primero la deducción del ordinal 1.º, luego se aplica el incremento del ordinal 2.º y finalmente se aplica el tope del ordinal 3.º al importe resultante. El tope es la escala del artículo 59.1 aplicada a los rendimientos netos del trabajo; el texto no autoriza incrementar esa base del tope por discapacidad. La expresión «deducción prevista en este apartado 5» abarca la cuantía ya incrementada. En la deducción por actividad del apartado 10, los ordinales simplificado y especial del método de estimación directa excluyen la deducción cuando en esa misma actividad se aplican las reducciones del artículo 36.A).3 o B).4; ambas incompatibilidades se representan explícitamente en la interfaz y anulan la deducción.

## W2-NA-29 y W2-NA-31 — N-D-14: límite de 600 euros en tributación conjunta

El artículo 62.6 dispone que «Los sujetos pasivos que obtengan rendimientos del trabajo podrán deducir el 15 por 100 de las cuotas satisfechas a los sindicatos. La base de esta deducción tendrá un límite máximo de 600 euros anuales». El artículo 62.8 repite el límite para las cuotas y aportaciones a partidos políticos. El artículo 73 regula la opción y el cálculo de la tributación conjunta, pero no dispone que estos dos límites individuales se multipliquen ni se conviertan en un único límite por declaración.

**Decisión.** El máximo de base de 600 euros se aplica por sujeto pasivo y por cada deducción de los apartados 6 y 8, incluso en tributación conjunta. La ley atribuye el derecho a los «sujetos pasivos» y no establece para estas deducciones una regla conjunta que altere la unidad subjetiva. El tope no se prorratea ni se suma entre miembros de la unidad familiar.

## W2-NA-35 — D-19: porcentajes de la deducción transitoria por vivienda

El artículo 62.1 aparece expresamente como «(Derogado)». La disposición transitoria decimoquinta.1 permite la deducción «con arreglo a las condiciones y requisitos vigentes a 31 de diciembre de 2012»; su apartado 2 fija «7.000 euros anuales en tributación individual y [...] 15.000 euros anuales en el supuesto de tributación conjunta» como bases máximas.

La disposición adicional trigésima tercera.1 ordena que los porcentajes remitidos de las letras a) y g) «se incrementarán en cinco puntos porcentuales y pasarán a ser, respectivamente, el 20 por 100, el 23 por 100 y el 35 por 100». La disposición adicional trigésima quinta.1 contiene literalmente la misma serie de porcentajes y el mismo incremento de cinco puntos.

**Decisión.** No se modela el contenido derogado del artículo 62.1 como una regla vigente autónoma. Para las viviendas incluidas en las disposiciones adicionales trigésima tercera o trigésima quinta, se aplican los porcentajes incrementados que estas expresan de forma directa: 20, 23 y 35 por 100, dentro de su ámbito y ventana temporal. La mención legal a un incremento de cinco puntos implica como porcentajes subyacentes 15, 18 y 30 por 100, respectivamente. La nota de W2-NA-35 que afirma «15 %, 20 % y 23 %» como serie anterior no concuerda con la resta literal de cinco puntos respecto de 20 %, 23 % y 35 %; queda corregida como criterio jurídico por este ADR. La base máxima sigue siendo la de la disposición transitoria decimoquinta.2.


## W2-NA-36 — DT 13: prelación del cónyuge y condición IPREM

La disposición transitoria decimotercera establece que la deducción se practica por «el cónyuge o pareja estable» y, «en su defecto», por el familiar de grado más próximo; la condición de rentas superiores al IPREM se atribuye a este último y, si no se cumple, se pasa al siguiente grado.

**Decisión.** El cónyuge o pareja estable conserva la prelación inicial sin que se le aplique el umbral IPREM previsto para el familiar de grado más próximo. Si no es cónyuge ni pareja estable, el familiar de grado más próximo solo puede aplicar la deducción cuando sus rentas no exentas superan el IPREM; en caso contrario corresponde al siguiente grado. El llamador representa cuál de esas categorías ocupa el contribuyente.

## W2-NA-37 — D-20: base del límite común del artículo 64.1

El artículo 64.1 limita la suma de las bases de ciertas deducciones al «25 por 100 de la base liquidable del sujeto pasivo». El artículo 55 denomina «base liquidable general» a la que regula, y el artículo 57 denomina «base liquidable especial del ahorro» a la otra base liquidable.

**Decisión.** A falta de una calificación que restrinja la expresión, «la base liquidable del sujeto pasivo» comprende ambas categorías: la base liquidable general y la base liquidable especial del ahorro. Para el límite del artículo 64.1 se suman ambas magnitudes una vez y el 25 por 100 se calcula sobre esa suma. No se usa solamente una de ellas ni se suma dos veces ninguna.

## W2-NA-39 — D-21: cuota líquida para el tipo medio del artículo 67.2

El artículo 61 define: «La cuota líquida del impuesto se obtendrá practicando en la íntegra las deducciones que procedan de las previstas en el artículo siguiente, sin que en ningún caso pueda resultar negativa». El artículo 67.1 deduce de la cuota líquida el menor de dos importes. El artículo 66, a su vez, define la cuota diferencial como el resultado de minorar la cuota líquida por, entre otros importes, «La deducción por doble imposición internacional prevista en el artículo siguiente». El artículo 67.2 expresa el tipo medio como «el resultado de multiplicar por 100 el cociente obtenido de dividir la cuota líquida por la base liquidable» y exige diferenciar parte general y parte especial del ahorro.

**Decisión.** No hay circularidad. La cuota líquida del artículo 67.2 es la definida por el artículo 61, después de las deducciones del artículo 62 y antes de restar la deducción del artículo 67 en el cálculo de la cuota diferencial del artículo 66. Se calcula por separado el cociente correspondiente a la parte general y al ahorro, con la cuota líquida de cada parte y su base liquidable pertinente; el porcentaje se expresa con dos decimales como manda el artículo 67.2. Si la base pertinente es cero, el cociente no se calcula y se aplica la representación opcional de ADR 003 §3.e.4. La interfaz recibe `general_net_tax_liability` y `savings_net_tax_liability` como componentes anteriores a la deducción del artículo 67; la cuota líquida total de W2-NA-38 no sustituye ninguno de ellos.

## W2-NA-40 — D-22: límite de rentas que incluye la deducción del artículo 68.C).1

El artículo 68.C).1 exige que las otras rentas, «sumadas a las pensiones percibidas y a la propia deducción, supongan una cantidad total» que no exceda de 21.619,59 euros; para unidad familiar fija 30.800 euros. Añade: «En caso de que las rentas mencionadas superen ese límite, el exceso disminuirá el importe de la deducción en la cuantía necesaria hasta anularla, en su caso».

**Decisión.** Sea `D0` la deducción que resulte de los apartados A o B antes de este límite, `P` la suma de pensiones y demás rentas computables, y `L` el límite individual o familiar aplicable. La deducción final es `min(D0, max(0, L - P))`. Así se incluye la propia deducción en el total, se reduce exactamente por el exceso y se anula si el exceso alcanza o supera `D0`; no hace falta iteración. Las rentas excluidas expresamente en el último párrafo de C).1 no forman parte de `P`. El cálculo compuesto se conserva en `decimal` hasta una única conversión final a `money`.

Para los ordinales A).2.1.º y B).2.1.º, la pensión contributiva ordinaria debe superar la cuantía mínima anual de su clase y ser inferior a 15.400 euros. Si no supera la mínima, no nace esa deducción. Las modalidades SOVI de A).3 y B).3 tienen regla propia y no heredan ese requisito; los supuestos de concurrencia de pensiones se calculan con su regla expresa.

## Consecuencia para los cierres

Los informes de Oracle/Coder citados para estos tickets identifican estas cuestiones como abiertas. Al emitir el cierre actualizado, cada duda aquí resuelta debe citar este ADR y dejar de bloquear el ticket conforme al esquema de `docs/ticket_reports/schema.json`. Para los tickets de su ámbito original, este ADR no altera la `catala-metadata`, módulos ni tests. Para W2-NA-19..24, las decisiones añadidas abajo sí requieren los campos congelados y modificados en `docs/wave2_backlog/navarra.json`, con sus huellas y módulos sincronizados conforme a `AGENTS.md` §5.1.

## W2-NA-13 — D-5: individualización de incrementos patrimoniales

El artículo 46 establece que «Los incrementos y disminuciones de patrimonio se considerarán obtenidos por los sujetos pasivos que [...] sean titulares de los bienes, derechos y demás elementos patrimoniales de que provengan». Para adquisiciones sin transmisión previa, como ganancias en el juego, dispone que «se considerarán incrementos de patrimonio de la persona a quien corresponda el derecho a su obtención o que las haya ganado directamente».

**Decisión.** Se atribuye el incremento según la titularidad del elemento del que procede; si no hay transmisión previa, a quien tenga el derecho a obtenerlo o lo haya ganado. El artículo 46 remite para identificar titulares al artículo 7.º de la Ley Foral 13/1992, que no está fijado en este fragmento. Por ello, la titularidad y su cuota —incluida la eventual regla civil aplicable— son datos resueltos por el llamador. El módulo distribuye el importe con esa cuota y no inventa una regla de cotitularidad.


## W2-NA-32 — art. 62.11: condición de tenencia y base por incremento

El artículo 62.11.a) determina que, cuando se realizó una transmisión de participaciones de la misma empresa o grupo en los cinco años anteriores, la base es «el importe de la adquisición o suscripción que se corresponda con el aumento de participación en la entidad, respecto a la existente en el momento anterior a la referida transmisión».

**Decisión.** La base reducida no es un exceso monetario de la adquisición sobre el precio de transmisión. Es el importe de adquisición o suscripción atribuible al aumento de participación frente a la participación anterior a aquella transmisión, magnitud que el módulo recibe como `participation_increase_amount`; su determinación requiere los datos de participación societaria del llamador. Los topes anual y acumulado y las condiciones de permanencia siguen siendo reglas separadas.

## W2-NA-33 — D-18: acumulación de incrementos de la deducción renovable

El artículo 62.12.a) fija una deducción del «15 por 100 del importe de dichas inversiones». La letra d) dice que ese porcentaje «podrá incrementarse, sin que en ningún caso supere el 30 por 100», y enumera incrementos de 10, 10, 5 y 5 puntos para los supuestos de sus ordinales 1.º a 4.º.

**Decisión.** Se parte del 15 por 100, se suman los incrementos de los supuestos acreditados y el porcentaje total queda limitado al 30 por 100. Por tanto, si concurren varios supuestos, los puntos se acumulan hasta ese máximo; el techo limita el porcentaje final, no cada incremento por separado.

## W2-NA-34 — certificados y separación de obras de eficiencia energética

La disposición adicional sexagésima quinta.1 y 2 exige un certificado posterior a las obras, «que, en todo caso, deberá ser expedido antes de 1 de enero de 2027». Para el apartado 3, el certificado posterior debe expedirse antes de 1 de enero de 2028. El apartado 5 admite certificados anteriores al inicio «siempre que no hubiera transcurrido un plazo de dos años entre la fecha de su expedición y la del inicio de estas». El apartado 4 dispone: «En ningún caso, una misma obra realizada en una vivienda dará derecho a las deducciones previstas en los apartados 1 y 2» y excluye las deducciones de los apartados 1 y 2 cuando las actuaciones y cuantías correspondan al conjunto del edificio y proceda la del apartado 3.

**Decisión.** Para los apartados 1 y 2 el certificado acreditativo debe quedar expedido antes del 1 de enero de 2027; para el apartado 3, antes del 1 de enero de 2028. La base se conserva separada por apartado: el tope de 5.000 euros de los apartados 1 y 3 y el de 7.500 euros del apartado 2 operan sobre sus propias obras pagadas. En los tres casos se admite el certificado previo a las obras solo dentro del plazo máximo de dos años. Una misma obra de vivienda no se duplica entre los apartados 1 y 2; cuando la actuación y el gasto son del conjunto del edificio y corresponde el apartado 3, no se aplican además los apartados 1 o 2 a esa actuación. Las obras distintas se identifican y computan por separado conforme al apartado que cumplan; no se mezclan sus bases para sortear la incompatibilidad.

## W2-NA-41 — D-23: tope de la deducción por instalaciones eléctricas

El artículo 68 ter.1 permite la deducción a titulares o cotitulares de instalaciones cuya potencia «no supere los 100 kW por instalación». El apartado 4 dice: «El importe de la deducción no podrá ser superior a 500 euros por sujeto pasivo».

**Decisión.** El umbral de 100 kW se comprueba por instalación. Se agregan las cuotas elegibles atribuidas al sujeto pasivo por sus instalaciones y se aplica después el límite único de 500 euros por sujeto pasivo; el tope no se multiplica por el número de instalaciones.

## W2-NA-42 — D-24: reparto de la deducción por emancipación

El artículo 68 quinquies.C.7 ordena que, si hay varios solicitantes titulares del contrato, «el importe de la deducción que corresponda se prorrateará entre todos ellos por partes iguales, dividiendo el cincuenta por ciento de la renta mensual, o en su caso el límite de 280 euros, entre todos los titulares del contrato, cumplan estos o no los requisitos de acceso a esta deducción».

**Decisión.** Primero se determina el importe mensual sujeto al límite de 280 euros y después se divide por igual entre todos los titulares del contrato. El reparto incluye a titulares que no cumplan los requisitos; su parte no se reasigna a los demás.

El artículo 68 quinquies.B.4 limita la deducción por acceso del apartado B.1.b) a dos años consecutivos. La interfaz cuenta los años consecutivos previos con derecho y solo permite el año actual si ese contador es menor que dos.

## W2-NA-45 — D-28: alcance del prorrateo en período inferior al año

El artículo 77.6 limita su regla a «Las deducciones por mínimos familiares a que se refiere el artículo 62.9.b)» y dispone que «se minorarán proporcionalmente al número de días del año natural que integren el periodo impositivo, salvo en el caso de tributación conjunta que se computarán en su totalidad».

**Decisión.** El prorrateo por días se aplica a las deducciones de mínimos familiares del artículo 62.9.b) en tributación individual y no se aplica en tributación conjunta. El tenor no extiende esta regla al mínimo personal del artículo 62.9.a) ni al incremento de 668 euros del artículo 75; no se prorratean por el artículo 77.6.

El denominador es el número de días del año natural correspondiente: 366 en año bisiesto y 365 en los demás. El numerador es el número de días que integran el período impositivo inferior.

## W2-NA-15 — bases, umbrales y encadenamiento de la estimación directa (arts. 35 y 36)

El artículo 35.1.4.ª permite deducir «los gastos de restauración, hostelería, viajes y desplazamientos» con el límite de «el 5 por 100 del volumen de ingresos de la actividad». El denominador es, por tanto, el volumen de ingresos de esa misma actividad, y no la cifra de negocios del ejercicio anterior. La metadata de W2-NA-15 recibe `activity_volume_of_income` por actividad para aplicar el límite.

El artículo 36.A).1 limita la modalidad simplificada a «600.000 euros» de importe neto de cifra de negocios del año anterior y excluye las actividades agrícolas, ganaderas, forestales y pesqueras. En cambio, el artículo 36.B).1.a) restringe la modalidad especial para dichas actividades primarias cuando la cifra anterior «no haya superado 350.000 euros»; la letra b) fija «250.000 euros» para actividades empresariales sujetas al recargo de equivalencia o al régimen simplificado de IVA. Los dos últimos límites son puertas distintas por clase de actividad, ambos inclusivos («no haya superado»), y no umbrales intercambiables ni tramos progresivos. W2-NA-15 conserva una cifra de negocios anterior común y recibe por separado los indicadores de actividad elegible para cada modalidad.

El artículo 36.A).3 ordena deducir del «rendimiento neto positivo calculado» el 5 por 100. El art. 36.B).4 señala «Con carácter general, el 10 por 100», y luego «Tratándose de actividades agrícolas, ganaderas, forestales o pesqueras, el 35 por 100» y «Tratándose de actividades de transporte de mercancías por carretera, el 45 por 100». La letra D aclara: «El importe correspondiente a ingresos por ayudas o subvenciones no exentas se integrará en el rendimiento neto sin aplicación de las reducciones recogidas en las letras A).3 y B).4».

**Decisión.** Los porcentajes del art. 36.B).4 son alternativas: el 35 o 45 por 100 desplaza el 10 por 100 general en la actividad descrita. La reducción del art. 34.6, en los casos en que proceda, se aplica primero a la parte admisible de los rendimientos íntegros —el límite de 300.000 euros se refiere expresamente a los íntegros—; después se calcula el neto de los arts. 34 y 35 y se aplica la reducción propia del régimen del art. 36 sobre el rendimiento neto positivo. Las subvenciones no exentas se integran sin la reducción del art. 36. Esta decisión resuelve D-6. El contrato de W2-NA-15 consume `positive_net_income` desde la salida `net_business_income` de W2-NA-14; esa salida ya incorpora, cuando procede, la reducción del art. 34.6. W2-NA-15 aplica después la reducción del art. 36 y el llamador no debe volver a aplicar la reducción del art. 34.6.
**Decisión.** Los porcentajes del art. 36.B).4 son alternativas: el 35 o 45 por 100 desplaza el 10 por 100 general en la actividad descrita. La reducción del art. 34.6, en los casos en que proceda, se aplica primero a la parte admisible de los rendimientos íntegros —el límite de 300.000 euros se refiere expresamente a los íntegros—; después se calcula el neto de los arts. 34 y 35 y se aplica la reducción propia del régimen del art. 36 sobre el rendimiento neto positivo. Las subvenciones no exentas se integran sin la reducción del art. 36. Esta decisión resuelve D-6; W2-NA-15 recibe `positive_net_income` ya procedente de W2-NA-14 y el llamador debe encadenar la eventual reducción previa del art. 34.6 antes de suministrar el neto positivo para el art. 36.

## W2-NA-19 a W2-NA-24 — discrepancias y dudas de Planner

## Decisiones

1. **W2-NA-19 — art. 43.** La comprobación de mercado independiente se expresa como un hecho de entrada que permite distinguir el precio acreditado del suelo presuntivo para valores no cotizados. Se distinguen las acciones cotizadas, las acciones de IIC reembolsadas, las acciones de IIC transmitidas y las aportaciones no dinerarias: el valor liquidativo rige el reembolso; en la transmisión se comparan precio pactado y cotización; en la aportación no dineraria se toma el mayor valor de los tres conceptos legales. El caso del derecho real protege el divisor nulo y calcula la reducción proporcional por el tiempo sin rendimientos inmobiliarios. El cierre no extiende estos cálculos a las demás letras del artículo ni al FIFO del apartado 2, que requieren hechos de entrada adicionales; esos resultados no se afirman como cubiertos.

2. **W2-NA-20 — arts. 44 y 45.** La reinversión de vivienda habitual se separa de las reinversiones en activos afectos, entidades emprendedoras y rentas vitalicias. La renta vitalicia del apartado 3 exige edad cumplida superior a 65 años; cumplir 65 no basta. El llamador aporta el importe reinvertido en vivienda y confirma que cumple las condiciones reglamentarias, que no se desarrollan en la ley fijada. El tope acumulado de 240.000 euros solo afecta a la renta vitalicia del apartado 3. La cuantía de la exención no puede convertir una pérdida en incremento exento, y la ganancia neta gravable conserva su signo. La cuantía no justificada se limita a cero si los importes de entrada produjeran un importe negativo, supuesto fuera del dominio legal de una ganancia; la titularidad acreditada anterior a la prescripción excluye el incremento.

3. **W2-NA-21 — arts. 48 y 49.** La renta atribuida conserva la calificación que suministra su fuente y el reparto ordinario por miembro se hace a partes iguales a falta de pacto fehaciente. Para actividad empresarial o profesional, el llamador distingue a quien realiza de forma habitual, personal y directa la ordenación y aporta la participación atribuible a ese miembro. El saldo pendiente del art. 49.1.3.ª suma el exceso negativo sobre la renta positiva del mismo país y fuente al saldo pendiente anterior. Se acepta el importe negativo firmado o su magnitud positiva; no se resta la renta positiva del saldo pendiente existente.

4. **W2-NA-22 — art. 51.** La excepción de falta de medios se recibe como un hecho compuesto (`full_income_imputation_under_article_51_2`) que el llamador solo marca cuando no se acredita la excepción por medios de otra entidad del grupo ni por motivos económicos válidos. El módulo expresa la imputación total mediante una `label` y `exception`; no usa una condición negativa artificial. La renta de la letra i) se recibe ya en su importe computable conforme a la exclusión de operaciones no vinculadas del propio artículo. Se aplica el umbral del 15 por ciento al agregado, sin excluir la renta de la letra i). La deducción por dividendos se limita al menor entre el gravamen extranjero efectivamente pagado y la cuota íntegra española informada, y se excluye si el impuesto procede de jurisdicción no cooperativa.

5. **W2-NA-23 — arts. 52 y 52 bis.** El diferimiento por reinversión de acciones societarias exige más de 500 socios y participación previa no superior al 5 por ciento; el caso de cero socios no habilita el diferimiento. Para entidades en jurisdicción no cooperativa, la presunción del 15 por ciento se aplica cuando el llamador indica que no ha sido desvirtuada. La imputación por derechos de imagen exige simultáneamente cesión, relación laboral y obtención de derechos por la empleadora o vinculada. La excepción laboral se aplica al alcanzar el 85 por ciento. El límite de deducción se calcula con el impuesto pagado, el límite de cuota íntegra española aportado y la exclusión de jurisdicciones no cooperativas.

6. **W2-NA-24 — art. 52 ter.** La aplicabilidad exige los hechos de cualificación especial, contrato o carta de desplazamiento, beneficio para empleador o establecimiento español, y ausencia de exención por IRNR, además de residencia previa, trabajo efectivo, porcentaje de prestación en el extranjero y el requisito decenal. La participación extranjera del 30 por ciento se aplica cuando se asumen funciones para otra empresa del grupo fuera de España; en otro caso rige el 15 por ciento. Para el cónyuge se aportan el momento válido de desplazamiento y la suma acumulada de bases de los períodos de aplicación, que debe ser estrictamente inferior a la del contribuyente principal. El procedimiento remitido al departamento competente por el apartado 4 queda fuera del resultado numérico de estos scopes.

## Cierre

La spec congelada se amplía solo para hechos necesarios para distinguir las reglas anteriores. Las huellas `catala_metadata_sha256` del fragmento de Navarra se recalculan a partir del texto exacto de cada `catala_metadata`, y se copian literalmente en los módulos. Las 14 dudas de los cierres de W2-NA-19..24 quedan resueltas por estas decisiones (`needs_adr: false`, `adr: "075"`). Las aserciones se mantienen y se corrigen las que mezclaban artículos o no seguían la fuente fijada.

## W2-NA-03 — art. 9: alcance de la remisión a la Ley Foral 26/2016

El art. 9 remite íntegramente al artículo 28 de la Ley Foral 26/2016, que no forma parte de las fuentes fijadas de esta cadena.

**Decisión.** Este módulo no afirma reproducir la valoración ni las consecuencias del artículo remitido. El llamador aporta el valor de plena competencia ya determinado conforme a esa norma y este scope publica únicamente la diferencia entre dicho valor y el importe pactado. D-2 queda cerrada como límite de interfaz; una futura formalización del artículo 28 requiere fijar esa ley y un ticket propio.

## W2-NA-14 — art. 33.2: clasificación del arrendamiento inmobiliario

El artículo dispone que el arrendamiento de inmuebles solo tiene la consideración de actividad empresarial si se utiliza «al menos, una persona empleada con contrato laboral y jornada completa» que no sea cónyuge ni pariente hasta el tercer grado.

**Decisión.** La entrada `is_real_estate_rental_activity` distingue un alquiler del resto de actividades. Si es verdadera, el importe solo entra en los rendimientos de actividad cuando `rental_with_full_time_employee` es verdadero y `employee_is_spouse_or_third_degree_relative` es falso. Para las demás actividades, la calificación del art. 33.1 sigue siendo una precondición del importe de entrada.

## W2-NA-30 — art. 62.9.b), párrafo final: prelación por grado

El párrafo final asigna la deducción al grado más cercano y permite acudir al grado siguiente cuando el más cercano no tiene rentas superiores al IPREM.

**Decisión.** `taxpayer_is_closest_degree_holder` identifica al titular de grado más cercano. Si el contribuyente no es ese titular, se compara directamente la renta no exenta del titular más cercano con el IPREM: rentas positivas iguales o inferiores al IPREM permiten pasar al siguiente grado, y las superiores conservan la prelación del grado más cercano. Los mínimos familiares de ascendiente, descendiente y discapacidad se calculan después de resolver esta prelación.

## W2-NA-43 — arts. 71.1.a), 71.1.b) y 71.3: unidad familiar y fallecimiento

Las letras a) y b) excluyen de la unidad familiar a todos los hijos menores que vivan independientemente con consentimiento.

**Decisión.** La entrada `children_living_independently_with_consent_count` es un recuento entero y se resta del número de hijos menores o sujetos a curatela representativa, acotado a dicho número. Así pueden representarse varios hijos independientes sin producir un recuento de miembros negativo por esta causa. Además, el supuesto excepcional de fallecimiento del artículo 71.3 no permite la tributación conjunta cuando el cónyuge supérstite contrae matrimonio antes de terminar el año; W2-NA-43 representa ese hecho y deniega la opción en ese caso.

## W2-NA-44 — arts. 73.2, 73.3 y 74: orden de compensación y límite del scope

Los artículos 73.2 y 74 mandan compensar partidas negativas antes de aplicar por separado las escalas a las bases de cada miembro. El art. 73.4 limita la deducción personal correspondiente a cada hijo a su cuota íntegra individual.

**Decisión.** `NavarreJointFiling` es el agregador posterior a la liquidación individual: `member_gross_tax` representa las cuotas individuales calculadas después de las compensaciones de los arts. 73.2 y 74, y `family_unit_gross_tax` las suma. Las bases y saldos negativos quedan documentados como datos de la fase previa, pero este módulo no recalcula escalas ni compensaciones porque no recibe las categorías y límites de arrastre requeridos por los arts. 53 y 54. El llamador tampoco puede sumar cuotas previas a compensación como si fueran el resultado final. La deducción personal por hijo debe llegar ya limitada a la cuota íntegra individual antes de agregarse.

## W2-NA-42 — art. 68 quinquies.B.4: alcance temporal

El límite de dos años consecutivos está referido por el tenor del apartado B.4 a «la deducción establecida en el apartado 1.b)».

**Decisión.** El contador `prior_consecutive_access_deduction_years` se consulta solo para beneficiarios del programa de vivienda de integración social del apartado B.1.b). No limita la deducción del apartado B.1.a) para solicitantes inscritos en el censo.
