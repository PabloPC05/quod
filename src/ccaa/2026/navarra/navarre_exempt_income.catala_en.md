> Module Navarre_exempt_income

# W2-NA-02 — Rentas exentas del art. 7: supuestos con límite cuantitativo y total exento

El artículo 7 de la Ley Foral del IRPF de Navarra enumera las rentas exentas del impuesto. Cinco de
sus letras llevan un límite cuantitativo propio —la indemnización por despido o cese del art. 7.c),
los trabajos efectivamente realizados en el extranjero del art. 7.n), el premio por la invención de
activos intangibles del art. 7.w), las rentas destinadas a adquirir participaciones de la empresa del
art. 7.x) y las ayudas agrarias y de transformación de flotas del art. 7.z)— y el resto no lo lleva.
El módulo publica, por un lado, el importe exento de cada uno de esos cinco supuestos acotados por el
texto y, por otro, el total exento del artículo, que suma la parte sin límite propio y la ya acotada.

Texto literal copiado sin modificar de `sources/ccaa/2026/navarra/BON-n-2008-90013.md` (la norma
fijada del ticket, commit `5e54720246ed751d514d34ea7335c2b88a78725c`): líneas 271 a 467, el artículo 7
completo con sus letras y con las notas de consolidación que cierran el precepto. Las notas
`<small>…</small>` se transcriben sin el `>` inicial que el BON usa para citarlas, porque Catala lee
cualquier `>` al principio de línea como directiva de módulo.

## Decisiones de modelado

1. **Los cinco topes del artículo son importes legales en `money` y se aplican con `Money.min` y
   `Money.max`.** Ninguna de estas letras trae un porcentaje ni un prorrateo, así que no hay cadena en
   `decimal` que redondear: cada salida es una comparación exacta entre importes legales (ADR 003
   §3.b). El suelo en `$0` va en cada resultado y en cada sumando por separado, de modo que un importe
   negativo del llamador no reste de otra renta (ADR 003 §4.1).
2. **El límite de 180.000 euros del art. 7.c) se mide sobre la indemnización exenta.** La letra
   declara exenta la indemnización «en la cuantía establecida con carácter obligatorio en el Estatuto
   de los Trabajadores» y su párrafo cuarto topa «el importe de la indemnización exenta a que se
   refiere esta letra», no la satisfecha. El módulo recibe la cuantía obligatoria ya resuelta
   (`legally_mandatory_dismissal_indemnity`) y la total satisfecha (`dismissal_indemnity`), y acota el
   mínimo de las dos en 180.000 euros: no puede quedar exento más de lo percibido, y cuando la
   indemnización pagada es igual o superior a la obligatoria —el caso ordinario— el resultado es el
   de la letra.
3. **El art. 7.n) se modela sobre las retribuciones que el llamador ya ha devengado en el extranjero.**
   La exención alcanza «las retribuciones devengadas durante los días de estancia en el extranjero, con
   el límite máximo de 60.000 euros anuales»: el reparto por días y el procedimiento del párrafo
   tercero son del llamador, y aquí solo se acota el importe recibido.
4. **El art. 7.w) topa cada invención, no el conjunto.** «El límite máximo será de 30.000 euros por
   cada una de las invenciones realizadas, con independencia de los periodos impositivos en los que se
   perciban las rentas»: el scope acota el premio de una invención, y quien tenga varias lo aplica una
   vez por cada una.
5. **El art. 7.x) lleva un límite anual de 20.000 euros**, y la incompatibilidad con la deducción del
   art. 62.11 que declara su párrafo final es una elección del contribuyente: el llamador decide qué
   régimen aplica y entrega la renta solo cuando ha optado por la exención.
6. **El art. 7.z) tiene dos límites «máximo y conjunto» independientes, uno por párrafo numerado.** El
   primero cierra las ayudas FEAGA del primer párrafo y las del programa de desarrollo rural
   cofinanciadas por FEADER; el segundo, las ayudas para la transformación de flotas de los Reales
   Decretos 983/2021 y 902/2022. Cada uno dice «no podrá superar 20.000 euros» de las ayudas «citadas
   en el párrafo anterior», así que el módulo acota cada grupo en 20.000 euros y suma los dos importes
   ya acotados, con suelo en `$0` en cada sumando (ADR 003 §4.1). Las ayudas de los párrafos segundo y
   tercero del art. 7.z).1.º —los eco-regímenes y la primera instalación de agricultores— están
   exentas «sin sujeción al límite» y no son entradas de la interfaz congelada: su importe entra por
   la parte sin límite propio (duda 2).
7. **Todo lo que el precepto exige como hecho entra como dato del llamador (ADR 003 §4.2).** El
   despido, la incapacidad, el carácter de los trabajos como prestación de servicios transnacional,
   los requisitos de los tres números del art. 7.n), la condición de inventor y la vigencia del
   contrato laboral del art. 7.w), el cumplimiento de los requisitos del art. 62.11 en el art. 7.x) y
   la naturaleza de cada ayuda del art. 7.z) se acreditan antes de entregar el importe; el módulo no
   los reconstruye ni levanta una excepción que el texto no declare.
8. **El total exento suma las dos partes sin prorrateo y con suelo en cero en cada una.** El art. 7 no
   reparte la exención entre contribuyentes: `exempt_income_total` es la suma de la renta exenta sin
   límite propio y de la ya acotada por las cinco letras del módulo (ADR 003 §4.1).
9. **Las rentas cuya cifra vive fuera de la ley foral no se inventan.** El tope del art. 7.a) y del
   art. 7.k) es «el importe de la prestación máxima que reconozca la Seguridad Social por el concepto
   que corresponda»: el llamador entrega esas rentas ya acotadas dentro de `uncapped_exempt_income`,
   como ya se documentó en la duda D-1 del fragmento del Planner.

## Interfaz

La `catala-metadata` congelada por el Planner para `docs/wave2_backlog/navarra.json` (ticket
`W2-NA-02`, artículo Navarra 7; huella
`bada3856618d10d2a71efba66d6b0e157886d675597c81d89496ce025f67cc4b`) se reproduce completa y sin
cambios. No lleva sub-scopes: los dos `scope` del ticket se implementan directamente en este módulo.

```catala-metadata
declaration scope NavarreCappedExemptions:
  # Art. 7.c): indemnización por despido o cese, con exención máxima de 180.000 euros.
  input dismissal_indemnity content money
  input legally_mandatory_dismissal_indemnity content money
  # Art. 7.n): rendimientos de trabajos realizados en el extranjero, 60.000 euros anuales.
  input foreign_work_income content money
  # Art. 7.w): premio a la invención, 30.000 euros por cada invención.
  input invention_reward_income content money
  # Art. 7.x): rendimientos destinados a adquirir participaciones de la empresa, 20.000 euros.
  input share_purchase_income content money
  # Art. 7.z).1.º: ayudas FEAGA y FEADER, 20.000 euros; 7.z).2.º: transformación de flotas.
  input feaga_feader_aid content money
  input fleet_conversion_aid content money
  output exempt_dismissal_indemnity content money
  output exempt_foreign_work_income content money
  output exempt_invention_reward_income content money
  output exempt_share_purchase_income content money
  output exempt_agricultural_aids content money

declaration scope NavarreExemptIncome:
  # Art. 7.a) a 7.z): rentas exentas sin límite propio en el texto (prestaciones por
  # incapacidad, becas, anualidades por alimentos, ayudas públicas, etc.).
  input uncapped_exempt_income content money
  # Art. 7.c), 7.n), 7.w), 7.x) y 7.z): las que sí llevan límite.
  input capped_exempt_income content money
  output exempt_income_total content money
```

## Texto literal del artículo 7

###### Artículo 7. Rentas exentas.

Estarán exentas las siguientes rentas:

a) Las prestaciones reconocidas al sujeto pasivo por la Seguridad Social o por las Entidades que la sustituyan como consecuencia de incapacidad permanente absoluta o gran invalidez.

Asimismo, estarán exentas las siguientes prestaciones siempre que se perciban en situaciones idénticas a las previstas para la incapacidad permanente absoluta o gran invalidez de la Seguridad Social:

1.º Las reconocidas a los profesionales no integrados en el régimen especial de la Seguridad Social de los trabajadores por cuenta propia o autónomos por las mutualidades de previsión social que actúen como alternativas al mencionado régimen especial de la Seguridad Social.

2.º Las percibidas de entidades de previsión social voluntaria por las personas socias trabajadoras de cooperativas.

La cuantía exenta tendrá como límite el importe de la prestación máxima que reconozca la Seguridad Social por el concepto que corresponda. El exceso tributará como rendimiento del trabajo, entendiéndose producido, en caso de concurrencia de prestaciones de la Seguridad Social y de las mutualidades o de las entidades de previsión social voluntaria antes citadas, en las prestaciones de estas últimas.

Igualmente estarán exentas las prestaciones por desempleo satisfechas por la correspondiente Entidad Gestora de la Seguridad Social en su modalidad de pago único, regulada en el Real Decreto 1044/1985, de 19 de junio, por el que se regula el abono de la prestación por desempleo en su modalidad de pago único por el valor actual de su importe, como medida de fomento de empleo, siempre que las cantidades percibidas se destinen a las finalidades y en los casos previstos en la citada norma.

La exención contemplada en el párrafo anterior estará condicionada al mantenimiento de la acción o participación durante el plazo de cinco años en el supuesto de que el sujeto pasivo se hubiere integrado en sociedades laborales o cooperativas de trabajo asociado o hubiera realizado una aportación al capital social de una entidad mercantil, o al mantenimiento de la actividad en el caso del trabajador autónomo durante idéntico plazo.

b) Las pensiones por inutilidad o incapacidad reconocidas por las Administraciones Públicas cuando el grado de disminución física o psíquica sea constitutivo de una incapacidad permanente absoluta para el desempeño de cualquier puesto de trabajo o de una gran invalidez.

c) Las indemnizaciones por despido o cese del trabajador en la cuantía establecida con carácter obligatorio en el Estatuto de los Trabajadores, en su normativa de desarrollo o, en su caso, en la normativa reguladora de la ejecución de sentencias, sin que pueda considerarse como tal la establecida en virtud de convenio, pacto o contrato.

Sin perjuicio de lo dispuesto en el párrafo anterior, en los supuestos de despidos colectivos realizados de conformidad con lo establecido en el artículo 51 del Estatuto de los Trabajadores o producidos por las causas previstas en el artículo 52.c.) del citado Estatuto siempre que en ambos casos se deban a causas económicas, técnicas, organizativas, de producción o por fuerza mayor, quedará exenta la parte de indemnización percibida que no supere los límites establecidos con carácter obligatorio en el mencionado Estatuto para el despido improcedente.

No tendrán la consideración de indemnizaciones establecidas en virtud de convenio, pacto o contrato, las acordadas en el acto de conciliación ante el Servicio administrativo al que se refiere el artículo 63 de la Ley 36/2011, de 10 de octubre, reguladora de la jurisdicción social.

El importe de la indemnización exenta a que se refiere esta letra tendrá como límite máximo la cantidad de 180.000 euros.

En el supuesto de que la indemnización por despido sea satisfecha total o parcialmente mediante la entrega de elementos patrimoniales procedentes de la entidad en la que el trabajador despedido prestaba sus servicios, el valor de mercado de dichos elementos patrimoniales resultará exento siempre que se cumplan los siguientes requisitos:

1.º Que el sujeto pasivo aporte esos elementos patrimoniales para realizar una actividad económica como trabajador autónomo o como socio trabajador de una cooperativa de trabajo asociado o de una sociedad laboral.

2.º Que el sujeto pasivo desarrolle la actividad como trabajador autónomo o permanezca como socio trabajador durante un mínimo de cinco años.

3.º Que el sujeto pasivo perciba la prestación por desempleo en la modalidad de pago único, regulada en el Real Decreto 1044/1985.

4.º El importe exento de la indemnización en especie no podrá ser superior a la diferencia entre 180.000 euros y el importe de la indemnización dineraria que resulte exento de conformidad con los dos primeros párrafos de esta letra.

d) Las indemnizaciones satisfechas por las Administraciones Públicas por daños personales como consecuencia del funcionamiento de los servicios públicos, cuando vengan establecidas de acuerdo con lo previsto en la Ley 39/2015, de 1 de octubre, del Procedimiento Administrativo Común de las Administraciones Públicas y en el capítulo IV del título preliminar de la Ley 40/2015, de 1 de octubre, de Régimen Jurídico del Sector Público.

Asimismo estarán exentas de este Impuesto las cantidades percibidas como consecuencia de las indemnizaciones a que se refieren la Ley Foral 9/2010, de 28 de abril, de ayuda a las víctimas del terrorismo, la Ley 32/1999, de 8 de octubre, de Solidaridad con las víctimas del terrorismo, y la Ley 29/2011, de 22 de septiembre, de Reconocimiento y Protección Integral a las Víctimas del Terrorismo, así como las prestaciones públicas extraordinarias concedidas para paliar los daños producidos por actos de terrorismo y las pensiones derivadas de medallas y condecoraciones concedidas en la lucha contra el terrorismo.

También estarán exentas las cantidades percibidas de la Administración de la Comunidad Foral de Navarra como consecuencia de las indemnizaciones a que se refiere el artículo 12 de la Ley Foral 16/2019, de 26 de marzo, de reconocimiento y reparación de las víctimas por actos de motivación política provocados por grupos de extrema derecha o funcionarios públicos, así como las satisfechas por otras Administraciones Públicas por actos de esta naturaleza.

e) Las indemnizaciones como consecuencia de responsabilidad civil por daños personales, en la cuantía legal o judicialmente reconocida, así como en las cuantías establecidas en un acuerdo de mediación alcanzado con arreglo a la Ley 5/2012, de 6 de julio, de mediación en asuntos civiles y mercantiles.

Igualmente estarán exentas las indemnizaciones por idéntico tipo de daños derivadas de contratos de seguro de accidentes, salvo aquellos cuyas primas hubieran podido reducir la base imponible o ser consideradas gasto deducible por aplicación de la regla 1.ª del artículo 35 de la presente ley foral, hasta la cuantía que resulte de aplicar, para el daño sufrido, el sistema para la valoración de los daños y perjuicios causados a las personas en accidentes de circulación, establecido en el título IV del texto refundido de la Ley sobre Responsabilidad Civil y Seguro en la Circulación de Vehículos a Motor, aprobado por el Real Decreto Legislativo 8/2004, de 29 de octubre y en el anexo de la Ley 35/2015 de 22 de septiembre, de reforma del sistema para la valoración de los daños y perjuicios causados a las personas en accidentes de circulación.

f) Las indemnizaciones previstas en la legislación del Estado y de las Comunidades Autónomas para compensar la privación de libertad en establecimientos penitenciarios como consecuencia de los supuestos contemplados en la Ley 46/1977, de 15 de octubre, de Amnistía.

g) Los premios literarios, artísticos o científicos relevantes, con las condiciones que reglamentariamente se determinen, así como los premios “Príncipe de Viana” y “Princesa de Asturias” en sus distintas modalidades.

h) Las becas públicas, las becas concedidas por las entidades a las que sea de aplicación el régimen tributario especial previsto en el título I del Texto Refundido de las disposiciones del régimen tributario especial de las fundaciones y otras entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, aprobado por Decreto Foral Legislativo 2/2023, de 24 de mayo, y las becas concedidas por las fundaciones bancarias reguladas en el título II de la Ley 26/2013, de 27 de diciembre, de cajas de ahorros y fundaciones bancarias en el desarrollo de su actividad de obra social, percibidas para cursar estudios reglados, tanto en España como en el extranjero, en todos los niveles y grados del sistema educativo, hasta el doctorado inclusive, en los términos que reglamentariamente se establezcan.

Asimismo estarán exentas, en los términos que reglamentariamente se establezcan, las becas públicas y las otorgadas por las entidades sin fines lucrativos y por las fundaciones bancarias mencionadas anteriormente, específicamente con fines de investigación, a los funcionarios y demás personal al servicio de las Administraciones Públicas y al personal docente e investigador de las universidades.

También estarán exentas las becas concedidas por la Administración de la Comunidad Foral para la formación de tecnólogos en los Centros Tecnológicos, en las Universidades o en las empresas, en aquellos proyectos de investigación y desarrollo que hayan sido seleccionados en la convocatoria correspondiente.

Igualmente estarán exentas las Becas Navarra para cursar programas de Master en universidades extranjeras, así como las ayudas concedidas por la Administración de la Comunidad Foral mediante el programa «Beca Emprendedor.

i) Las anualidades por alimentos percibidas de los padres en virtud de decisión judicial o escritura notarial.

j) Las cantidades percibidas de instituciones públicas con motivo del acogimiento, o para financiar la estancia en residencias o centros de día, de personas de una edad igual o superior a sesenta y cinco años, de personas con discapacidad, o de menores de edad en situación de desprotección.

Igualmente las cantidades percibidas de instituciones públicas para facilitar a las personas en situación de de-pendencia la obtención de cuidados necesarios para su atención personal en el propio domicilio y las prestaciones económicas públicas vinculadas al servicio, para cuidados en el entorno familiar y de asistencia personalizada, que se derivan de la Ley 39/2006, de 14 de diciembre, de Promoción de la Autonomía Personal y Atención a las personas en situación de dependencia.

Asimismo, las subvenciones concedidas por la Administración de la Comunidad Foral a los adquirentes o adjudicatarios de Viviendas de Integración Social.

k) Las prestaciones familiares reguladas en el capítulo I del título VI del texto refundido de la Ley General de la Seguridad Social, aprobado por Real Decreto Legislativo 8/2015, de 30 de octubre, así como la ayuda familiar por hijo con discapacidad establecida para el personal, tanto activo como pasivo, de las Administraciones Públicas.

Asimismo, las pensiones y los haberes pasivos de orfandad y a favor de nietos y hermanos, menores de veintidós años o incapacitados para todo trabajo, percibidos de los regímenes públicos de la Seguridad Social y clases pasivas y demás prestaciones públicas por situación de orfandad.

Igualmente estarán exentas las prestaciones reconocidas a los profesionales no integrados en el régimen especial de la Seguridad Social de los trabajadores por cuenta propia o autónomos por las mutualidades de previsión social que actúen como alternativas al régimen especial de la Seguridad Social mencionado, siempre que se trate de prestaciones en situaciones idénticas a las contempladas en los dos párrafos anteriores como previstas por la Seguridad Social para los profesionales integrados en dicho régimen especial. La cuantía exenta tendrá como límite el importe de la prestación máxima que reconozca la Seguridad Social por el concepto que corresponda. El exceso tributará como rendimiento del trabajo, entendiéndose producido, en caso de concurrencia de prestaciones de la Seguridad Social y de las mutualidades antes citadas, en las prestaciones de estas últimas.

También estarán exentas las prestaciones económicas establecidas en el Decreto Foral 168/1990, de 28 de junio, por el que se regulan las prestaciones y ayudas individuales y familiares en materia de Servicios Sociales, así como la renta garantizada establecida en la ley foral por la que se regulan los derechos a la Inclusión Social y a la Renta Garantizada, y el ingreso mínimo vital regulado en la Ley 19/2021, de 20 de diciembre. Asimismo, estarán exentas las demás prestaciones públicas por nacimiento, adopción, hijos a cargo, acogimiento de menores, orfandad, parto o adopción múltiple, cuidado de hijos menores afectados por cáncer u otra enfermedad grave, así como las ayudas concedidas mediante las correspondientes convocatorias en materia de familia como medidas complementarias para fomentar la natalidad y conciliar la vida laboral y familiar de las personas trabajadoras.

No se aplicará la exención establecida en esta letra a las prestaciones reguladas en los capítulos VI y VII del título II del Texto Refundido de la Ley General de la Seguridad Social.

l) Las ayudas de contenido económico a los deportistas de alto nivel, ajustadas a los programas de preparación establecidos por el Instituto Navarro de Deporte y Juventud o el Consejo Superior de Deportes con las Federaciones Deportivas Españolas o con el Comité Olímpico Español, en las condiciones que se determinen reglamentariamente.

m) Las gratificaciones extraordinarias satisfechas por el Estado español por la participación en misiones internacionales de paz o humanitarias, en los términos que reglamentariamente se establezcan.

n) Los rendimientos del trabajo percibidos por trabajos efectivamente realizados en el extranjero, con los siguientes requisitos:

1.º Que dichos trabajos exijan el desplazamiento al extranjero del trabajador en el ámbito de una prestación de servicios transnacional por parte de la empresa o entidad empleadora de la persona desplazada.

2.º Que dichos trabajos se realicen para una empresa o entidad no residente en territorio español o un establecimiento permanente radicado en el extranjero en las condiciones que reglamentariamente se establezcan. En particular, cuando la entidad destinataria de los trabajos esté vinculada con la entidad empleadora del trabajador o con aquella en la que preste sus servicios, deberán cumplirse los requisitos previstos en el artículo 33 de la Ley Foral 26/2016, de 28 de diciembre, del Impuesto sobre Sociedades.

3.º Que en el territorio en que se realicen los trabajos se aplique un impuesto de naturaleza idéntica o análoga a la de este Impuesto y no se trate de un país o territorio considerado como paraíso fiscal. Se considerará cumplido este requisito cuando el país o territorio en el que se realicen los trabajos tenga suscrito con España un convenio para evitar la doble imposición internacional que contenga cláusula de intercambio de información.

La exención se aplicará a las retribuciones devengadas durante los días de estancia en el extranjero, con el límite máximo de 60.000 euros anuales. Reglamentariamente podrá establecerse el procedimiento para calcular el importe diario exento.

La presente exención será incompatible, para los sujetos pasivos destinados en el extranjero, con el régimen de excesos excluidos de tributación previsto en el artículo 8.ºA).3.b) del Reglamento de este Impuesto, cualquiera que sea su importe. El sujeto pasivo podrá optar por la aplicación del régimen de excesos en sustitución de esta exención.

La presente exención no se aplicará a los trabajadores que tengan la consideración de fronterizos de acuerdo con lo previsto en la Orden Foral 59/2011, de 29 de abril.

ñ) Las pensiones reconocidas en favor de aquellas personas que sufrieron lesiones o mutilaciones con ocasión o como consecuencia de la Guerra 1936-1939, ya sea por el régimen de Clases Pasivas del Estado o al amparo de la legislación especial dictada al efecto.

o) Las ayudas de cualquier clase percibidas por los afectados por el Virus de Inmunodeficiencia Humana, reguladas en el Real Decreto Ley 9/1993, de 28 de mayo, por el que se conceden ayudas a los afectados por el Virus de Inmunodeficiencia Humana (VIH) como consecuencia de actuaciones realizadas en el sistema sanitario público.

Asimismo, las ayudas económicas reguladas en el artículo 2 de la Ley 14/2002, de 5 de junio, por la que se establecen ayudas sociales a las personas con hemofilia u otras coagulopatías congénitas que hayan desarrollado la hepatitis C como consecuencia de haber recibido tratamiento con concentrados de factores de coagulación en el ámbito del sistema sanitario público, y otras normas tributarias; y las ayudas previstas en el Real Decreto 574/2023, de 4 de julio, por el que se regula el procedimiento de concesión de ayudas a las personas afectadas por la talidomida en España durante el período 1950-1985.

También estará exenta la compensación económica prevista en la Ley 21/2022, de 19 de octubre, de creación de un fondo de compensación para las víctimas del amianto.

p) Las prestaciones económicas efectuadas por la Administración de la Comunidad Foral a personas con discapacidad para la adquisición o adaptación de vehículos de motor de uso particular.

q) Las prestaciones percibidas por entierro o sepelio, con el límite del importe total de los gastos incurridos.

r) Las rentas que se pongan de manifiesto en el momento de la constitución de rentas vitalicias aseguradas resultantes de los planes individuales de ahorro sistemático a que se refiere el artículo 30.1.g) de esta ley foral.

s) Los rendimientos positivos del capital mobiliario procedentes de los seguros de vida, depósitos y contratos financieros a través de los cuales se instrumenten los Planes de Ahorro a Largo Plazo, según lo establecido en la normativa estatal, siempre que el contribuyente no efectúe disposición alguna del capital resultante del Plan antes de finalizar el plazo de cinco años desde su apertura.

Cualquier disposición del citado capital o el incumplimiento de cualquier otro requisito de los previstos en la normativa estatal antes de la finalización de dicho plazo, determinará la obligación de integrar los rendimientos a que se refiere el párrafo anterior, generados durante la vigencia del Plan, en el período impositivo en el que se produzca tal incumplimiento.

t) Las prestaciones económicas procedentes de instituciones públicas concedidas a las víctimas de la violencia de género, así como las ayudas concedidas a las víctimas de delitos violentos a que se refiere la Ley 35/1995, de 11 de diciembre, de ayudas y asistencia a las víctimas de delitos violentos y contra la libertad sexual.

También estarán exentas las compensaciones económicas satisfechas por la Iglesia Católica a las víctimas de abusos sexuales cometidos en el seno de la Iglesia.

u) Las prestaciones económicas de carácter público procedentes de la concesión de ayudas a la sucesión empresarial en Sociedades Laborales y Cooperativas de Trabajo Asociado.

v) Las subvenciones públicas destinadas a la adquisición de vehículos automóviles, de ordenadores portátiles, de aparatos de televisión, de electrodomésticos, de descodificadores para la recepción de la televisión digital terrestre y las destinadas a la puesta a punto de vehículos turismos y pesados.

w) Los rendimientos del trabajo de carácter extraordinario o suplementario que se satisfagan a las personas trabajadoras de la empresa como premio por la invención de activos intangibles que estén incluidos en el primer párrafo del artículo 39.1 de la Ley Foral 26/2016, del Impuesto sobre Sociedades, siempre que se cumplan las siguientes condiciones:

1.ª Que el importe de los rendimientos de carácter extraordinario o suplementario conste por escrito.

2.ª Que la persona trabajadora perceptora de la renta exenta figure mencionada en el registro correspondiente como inventor o autor de la invención y que esta haya sido realizada durante la vigencia del contrato laboral.

3.ª Que el activo intangible se aplique en la actividad económica de la empresa o que, en el supuesto de cesión de la explotación o de transmisión de dicho activo, las rentas derivadas de dicha cesión o transmisión cumplan además los requisitos contemplados en el artículo 39 de la mencionada Ley Foral 26/2016, para beneficiarse de la reducción regulada en el citado artículo.

El límite máximo será de 30.000 euros por cada una de las invenciones realizadas, con independencia de los periodos impositivos en los que se perciban las rentas.

x) Los rendimientos del trabajo de carácter extraordinario o suplementario, satisfechos por las sociedades a sus trabajadores, destinados a la adquisición o suscripción de participaciones en el capital social de la empresa en la que presten sus servicios o de las de cualquiera de las sociedades integrantes del grupo en el sentido del artículo 42 del Código de Comercio, con un límite de 20.000 euros anuales, siempre que:

1.º El importe de los rendimientos de carácter extraordinario o suplementario conste por escrito.

2.º La persona trabajadora y las participaciones adquiridas cumplan los requisitos establecidos para practicar la deducción recogida en el artículo 62.11.

3.º Las participaciones sean adquiridas y su importe satisfecho en el plazo de un mes desde que se hayan percibido los rendimientos destinados a su adquisición.

El incumplimiento de los requisitos establecidos en este artículo supondrá la obligación para el sujeto pasivo de regularizar su situación tributaria conforme a lo establecido en el artículo 83.4.

La aplicación de esta exención es incompatible por los importes exentos con la deducción recogida en el artículo 62.11.

y) Las becas, ayudas de transporte, manutención y alojamiento, y ayudas a la conciliación previstas en el Capítulo IV de la Orden TMS/368/2019, de 28 de marzo, por la que se desarrolla el Real Decreto 694/2017, de 3 de julio, por el que se desarrolla la Ley 30/2015, de 9 de septiembre, por la que se regula el Sistema de Formación Profesional para el Empleo en el ámbito laboral, en relación con la oferta formativa de las administraciones competentes y su financiación, y se establecen las bases reguladoras para la concesión de subvenciones públicas destinadas a su financiación.

z)

1º Las ayudas financiadas totalmente por el Fondo Europeo Agrícola de Garantía (FEAGA), percibidas por quienes en la fecha de devengo del impuesto tengan la consideración de agricultor a título principal o sean titulares de explotaciones agrarias prioritarias, conforme a lo previsto en el texto refundido de la Ley Foral del Registro de Explotaciones Agrarias de Navarra aprobado por Decreto Foral Legislativo 150/2002, de 2 de julio, así como las ayudas del programa de desarrollo rural de Navarra cofinanciadas por el Fondo Europeo Agrícola de Desarrollo Rural (FEADER).

El importe máximo y conjunto de la exención correspondiente a las ayudas citadas en el párrafo anterior no podrá superar 20.000 euros.

También estarán exentas, sin sujeción al límite y requisitos establecidos en los párrafos anteriores, las ayudas de la política agraria comunitaria a los regímenes en favor del clima y del medio ambiente (eco-regímenes) y las ayudas públicas para la primera instalación de agricultores.

2.º Las ayudas para la transformación de flotas de transporte de viajeros y de mercancías de empresas privadas prestadoras de servicios de transporte por carretera concedidas al amparo del Real Decreto 983/2021, de 16 de noviembre; así como las ayudas para la modernización de empresas de transporte de viajeros y de empresas que intervienen en el transporte de mercancías por carretera, concedidas al amparo del Real Decreto 902/2022, de 25 de octubre.

El importe máximo y conjunto de la exención correspondiente a las ayudas citadas en el párrafo anterior no podrá superar 20.000 euros.

<small>Se modifica la letra v) y, con efectos a partir de 1 de enero de 2025, las letras o), t) y z) por el art. 1.1 a 4 de la Ley Foral 17/2025, de 22 de diciembre. [Ref. BOE-A-2026-3910](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-3910)</small>

<small>Se modifica la letra z), con efectos para las ayudas que se perciban a partir del 1 de enero de 2024, por el art. 1.1 de la Ley Foral 20/2024, de 26 de diciembre. [Ref. BOE-A-2025-719](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-719)</small>

<small>Se modifican el primer párrafo de la letra h) y, con efectos a partir de 1 de enero de 2023, el primer párrafo de la letra z) por el art. 1.1 y 2 de la Ley Foral 22/2023, de 26 de diciembre. [Ref. BOE-A-2024-1694](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1694)</small>

<small>Se modifican las letra c), d), k) y z) por el art. 1.1 a 4 de la Ley Foral 36/2022, de 28 de diciembre. [Ref. BOE-A-2023-3349](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3349)</small>

<small>Téngase en cuenta que la adición de un párrafo a la letra d) y la modificacion de la letra z), tendrá efectos a partir del 1 de enero de 2022, según se establece en el art. 1.2 y 4 de la citada ley.</small>

<small>Se añade la letra z), con efectos desde el 1 de enero de 2022, por el art. 1.1 de la Ley Foral 19/2021, de 29 de diciembre de 2021. [Ref. BOE-A-2022-2067](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-2067)</small>

<small>Se modifican las letras a), k) y se añade la letra y), con efectos desde el 1 de enero de 2021, por el art. 1.1 de la Ley Foral 21/2020, de 29 de diciembre. [Ref. BOE-A-2021-1355#a1](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-1355)</small>

<small>Se modifica la letra x), con efectos desde el 1 de enero de 2020, por la disposición final 9 Ley Foral 5/2020, de 4 de marzo. [Ref. BOE-A-2020-3785](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-3785)</small>

<small>Se modifican las letras h), k) y n) y se añade la letra x), con efectos desde el 1 de enero de 2020, por el art. 1.1 a 4 de la Ley Foral 29/2019, de 23 de diciembre. [Ref. BOE-A-2020-450](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-450)</small>

<small>Se modifica la letra i) y se añade la w), con efectos desde el 1 de enero de 2019, por el art. 1.1 y 2 de la Ley Foral 30/2018, de 27 de diciembre. [Ref. BOE-A-2019-752](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-752)</small>

<small>Se modifican los apartados e) y n) con efectos desde el 1 de enero de 2018 y 2017 respectivamente, por el art. 1.1 y 2 de la Ley Foral 16/2017, de 27 de diciembre. [Ref. BOE-A-2018-801](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-801)</small>

<small>Se modifica, con efectos desde el 1 de enero de 2017, por el art. 1.1 de la Ley Foral 25/2016, de 28 de diciembre. [Ref. BOE-A-2017-2355](https://www.boe.es/buscar/doc.php?id=BOE-A-2017-2355)</small>

<small>Se modifica el último párrafo de la letra K) por la disposición final 5.1 de la Ley Foral 15/2016, de 11 de noviembre. [Ref. BOE-A-2016-11671#df-5](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-11671)</small>

<small>Se modifican los apartados h), n) y w), con efectos desde el 1 de enero de 2015, excepto el nuevo límite máximo de 30.000 euros que tendrá efectos a partir de 1 de enero de 2016, por el art. 1.1 a 3 de la Ley Foral 23/2015, de 28 de diciembre. [Ref. BOE-A-2016-573](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-573)</small>

<small>Se modifica el apartado f) y se suprime el v), con efectos desde el 1 de enero de 2015, por el art. 1.1 y 2 de la Ley Foral 29/2014, de 24 de diciembre. [Ref. BOE-A-2015-1017](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1017)</small>

<small>Se modifican los apartados a) y h), con efectos desde el 1 de enero de 2013, por el art. 1.1 y 2 de la Ley Foral 38/2013, de 28 de diciembre. [Ref. BOE-A-2014-888](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-888)</small>

<small>Se modifica el segundo párrafo del apartado c), con efectos desde el 12 de febrero de 2012, y suprime la letra f) y modifica la K), con efectos de 1 de enero de 2013, por el art. único.1 a 3 de la Ley Foral 22/2012, de 26 de diciembre. [Ref. BOE-A-2013-502](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-502)</small>

<small>Se modifican las letras f) y p), con efectos desde el 1 de enero de 2012, por el art. 1.1 y 2 de la Ley Foral 20/2011, de 28 de diciembre. [Ref. BOE-A-2012-1546](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-1546)</small>

<small>Se modifica, con los efectos indicados, las letras c), f) e y) y añade la z) por el art. 1.1 a 4 de la Ley Foral 23/2010, de 28 de diciembre. [Ref. BOE-A-2011-3431](https://www.boe.es/buscar/doc.php?id=BOE-A-2011-3431)</small>

<small>Se añade la letra y), con efectos de 1 de enero de 2009, por el art. 1.1 de la Ley Foral 17/2009, de 23 de diciembre. [Ref. BOE-A-2010-2630](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-2630)</small>

## Implementación — exenciones con límite cuantitativo

```catala
scope NavarreCappedExemptions:
  # Contrato de las entradas:
  # -- dismissal_indemnity: money. Art. 7.c): «Las indemnizaciones por despido o cese del trabajador».
  #    El llamador entrega el importe total satisfecho al trabajador por el despido o cese, incluida la
  #    parte que exceda de la cuantía obligatoria y la pactada en convenio, pacto o contrato, que la
  #    letra no considera exenta.
  # -- legally_mandatory_dismissal_indemnity: money. Art. 7.c): la indemnización «en la cuantía
  #    establecida con carácter obligatorio en el Estatuto de los Trabajadores, en su normativa de
  #    desarrollo o, en su caso, en la normativa reguladora de la ejecución de sentencias», con los
  #    límites del párrafo segundo cuando el despido sea colectivo o por las causas del art. 52.c) por
  #    motivos económicos, técnicos, organizativos, de producción o fuerza mayor. El llamador la
  #    resuelve; el módulo no la reconstruye (decisión 7).
  # -- foreign_work_income: money. Art. 7.n): «los rendimientos del trabajo percibidos por trabajos
  #    efectivamente realizados en el extranjero» que el llamador ha devengado allí, con los tres
  #    requisitos de los números 1.º a 3.º acreditados y sin el régimen de excesos del art. 8.ºA).3.b)
  #    del Reglamento, incompatible con esta exención (decisión 7).
  # -- invention_reward_income: money. Art. 7.w): «los rendimientos del trabajo de carácter
  #    extraordinario o suplementario que se satisfagan a las personas trabajadoras de la empresa como
  #    premio por la invención de activos intangibles», con las tres condiciones de los números 1.ª a
  #    3.ª acreditadas y por una sola invención (decisión 4).
  # -- share_purchase_income: money. Art. 7.x): «los rendimientos del trabajo de carácter extraordinario
  #    o suplementario, satisfechos por las sociedades a sus trabajadores, destinados a la adquisición o
  #    suscripción de participaciones en el capital social de la empresa», con los requisitos de los
  #    números 1.º a 3.º y el del párrafo final sobre el art. 62.11 acreditados, y con el contribuyente
  #    habiendo optado por la exención y no por la deducción (decisión 5).
  # -- feaga_feader_aid: money. Art. 7.z).1.º: «las ayudas financiadas totalmente por el Fondo Europeo
  #    Agrícola de Garantía (FEAGA), percibidas por quienes en la fecha de devengo del impuesto tengan
  #    la consideración de agricultor a título principal o sean titulares de explotaciones agrarias
  #    prioritarias, … así como las ayudas del programa de desarrollo rural de Navarra cofinanciadas por
  #    el Fondo Europeo Agrícola de Desarrollo Rural (FEADER)».
  # -- fleet_conversion_aid: money. Art. 7.z).2.º: «las ayudas para la transformación de flotas de
  #    transporte de viajeros y de mercancías … concedidas al amparo del Real Decreto 983/2021 … así
  #    como las ayudas para la modernización de empresas de transporte … al amparo del Real Decreto
  #    902/2022».
  # Contrato de las salidas: los cinco importes exentos que el contribuyente suma a su renta exenta,
  # cada uno ya acotado por el límite de su letra y con suelo en `$0` (ADR 003 §4.1).

  # Art. 7.c), párrafo cuarto: «El importe de la indemnización exenta a que se refiere esta letra tendrá
  # como límite máximo la cantidad de 180.000 euros». El tope se mide sobre la indemnización exenta
  # —la de cuantía obligatoria del primer párrafo, y nunca más de lo efectivamente satisfecho— y no
  # sobre la satisfecha (decisión 2). Los tres importes son legales y en `money`, así que las
  # comparaciones son exactas (ADR 003 §3.b) y el suelo en `$0` cubre un dato negativo del llamador
  # (ADR 003 §4.1).
  definition exempt_dismissal_indemnity equals
    Money.max of $0,
      (Money.min of ((Money.min of (legally_mandatory_dismissal_indemnity, dismissal_indemnity)),
        $180,000.00))

  # Art. 7.n): «La exención se aplicará a las retribuciones devengadas durante los días de estancia en
  # el extranjero, con el límite máximo de 60.000 euros anuales» (decisión 3). El suelo en `$0` cierra
  # la acotación sobre un importe negativo (ADR 003 §4.1).
  definition exempt_foreign_work_income equals
    Money.max of $0, (Money.min of (foreign_work_income, $60,000.00))

  # Art. 7.w): «El límite máximo será de 30.000 euros por cada una de las invenciones realizadas, con
  # independencia de los periodos impositivos en los que se perciban las rentas» (decisión 4).
  definition exempt_invention_reward_income equals
    Money.max of $0, (Money.min of (invention_reward_income, $30,000.00))

  # Art. 7.x): «con un límite de 20.000 euros anuales» (decisión 5).
  definition exempt_share_purchase_income equals
    Money.max of $0, (Money.min of (share_purchase_income, $20,000.00))

  # Art. 7.z): los dos párrafos numerados dicen, cada uno, que «El importe máximo y conjunto de la
  # exención correspondiente a las ayudas citadas en el párrafo anterior no podrá superar 20.000
  # euros». Son dos límites independientes (decisión 6): cada grupo se acota en 20.000 euros y la suma
  # se hace sobre los dos importes ya acotados, con suelo en `$0` en cada sumando para que una ayuda
  # negativa no reste de la otra (ADR 003 §4.1). No hay producto ni división: la suma de dos importes
  # legales en `money` no añade redondeo (ADR 003 §3.b y §3.d.2).
  definition exempt_agricultural_aids equals
    (Money.max of $0, (Money.min of (feaga_feader_aid, $20,000.00)))
    + (Money.max of $0, (Money.min of (fleet_conversion_aid, $20,000.00)))
```

## Implementación — total exento del artículo

```catala
scope NavarreExemptIncome:
  # Contrato de las entradas:
  # -- uncapped_exempt_income: money. Art. 7.a) a 7.z): las rentas exentas que el texto no acota con
  #    una cifra propia —las prestaciones por incapacidad permanente absoluta o gran invalidez del
  #    art. 7.a), las pensiones del art. 7.b), las indemnizaciones por daños personales de los arts.
  #    7.d) y 7.e), las becas del art. 7.h), las anualidades por alimentos del art. 7.i), las ayudas
  #    públicas del art. 7.j), las prestaciones familiares del art. 7.k), los premios del art. 7.g) y
  #    el resto—, ya resueltas y sumadas por el llamador. Su tope externo, cuando lo tienen —la
  #    prestación máxima de la Seguridad Social de los arts. 7.a) y 7.k)—, llega aplicado (decisión 9).
  # -- capped_exempt_income: money. Arts. 7.c), 7.n), 7.w), 7.x) y 7.z): la suma de los cinco importes
  #    que publica `NavarreCappedExemptions`, ya acotados por el límite de su letra.
  # Contrato de la salida: el total de renta exenta del artículo, sin prorrateo entre contribuyentes
  # (decisión 8).

  # Art. 7: «Estarán exentas las siguientes rentas». La suma se hace sobre las dos partes con el suelo
  # en `$0` en cada una por separado, para que un dato negativo del llamador no reste de la otra parte
  # (ADR 003 §4.1); son importes legales en `money`, sin producto ni división que redondear
  # (ADR 003 §3.b).
  definition exempt_income_total equals
    (Money.max of $0, uncapped_exempt_income) + (Money.max of $0, capped_exempt_income)
```
