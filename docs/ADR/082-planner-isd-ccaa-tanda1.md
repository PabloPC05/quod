# ADR 082 — ISD autonómico 2026, tanda 1

**28 de diciembre de 2026 · Decisión del Legal Planner · Oleada 8**

## 1. Contrato común y vigencia

El [fragmento congelado](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/wave8_backlog/isd_ccaa_tanda1.json) cubre al adquirente de una
herencia o donación en Murcia, Cantabria, Castilla-La Mancha o la Comunitat Valenciana.
Cada ticket contiene sus declaraciones, fuentes y casos exigibles. En orden de
`module_order`, unir los bloques UTF-8 conservando el LF final de cada uno e intercalando
otro LF. Las huellas del bloque y del conjunto incluyen el salto final. El Oracle recibe
la misma versión, las fuentes por líneas y este ADR. Calcula sus casos desde el texto fijado.

La fecha de cada adquisición determina la redacción aplicable. Las cuatro copias locales son
las del MANIFEST. Dos reformas de 2026 exigen además conservar las siguientes instantáneas de
`legalize-es`, verificadas por commit y SHA-256 en `historical_snapshots`. Los intervalos de
`historical_source_lines` completan el cuerpo vigente de `source_lines`.

| Territorio | Devengo | Texto y decisión |
|---|---|---|
| Cantabria | Hasta el 30 de abril | [Art. 5.A.5 anterior](https://raw.githubusercontent.com/legalize-dev/legalize-es/cb265807e354e8259265e528f429c814c905eedf/es-cb/34/BOCT-c-2008-90028.md#L555). La [Ley 5/2026, art. 2.9 y DF 3](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-10431) cambia el cómputo de convivencia el 1 de mayo. |
| Comunitat Valenciana | Hasta el 10 de agosto | [Arts. 10, 10 bis y 12 bis anteriores](https://raw.githubusercontent.com/legalize-dev/legalize-es/3b8962d8c79947f3962291150da88984d730bbf0/es-vc/d1/BOE-A-1998-8202.md#L993-L1302). El 1 de junio entra el 25 % de la [DT 2 de la Ley 5/2025](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-11959). Desde el 11 de agosto rigen los [arts. 20–22 y DF 5 de la Ley 5/2026](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-19331). |

Las instantáneas históricas quedan identificadas en el contrato. El Integrador debe incorporarlas
a `sources/` y al manifiesto antes de transcribir las ramas anteriores. Solo se transcribe el texto
de los intervalos aplicables. Se excluyen expresamente la nota valenciana de 2027 de las líneas
1348–1376 y la redacción futura que empieza en la 1304 de la instantánea anterior.

### Cadena de cálculo

1. El llamador acredita un único punto de conexión conforme al art. 32 de la Ley 22/2009
   (líneas 1044–1064). Usa residencia habitual del causante en sucesiones y seguros acumulados,
   situación del inmueble o asimilado en donación y residencia habitual del donatario para los
   demás bienes. Determina el devengo del art. 24 LISD, el título y el grupo civil antes de las
   equiparaciones. Los repartos entre territorios y la determinación de residencia quedan fuera.
2. Partir de la base individual de W7-SUC-01 o W5-ISD-03. Reutilizar W7-SUC-02 y W5-ISD-04.
   Una mejora sustituye a su homóloga, cada reducción propia actúa después de las estatales
   (Ley 22/2009, art. 48, líneas 1278–1294). Cuando se parte de la base original, restar solo
   los conceptos desglosados y los compatibles residuales. Cuando se recibe el saldo estatal,
   resolver antes las elecciones y omitir en origen los importes incompatibles. En W5-ISD-04
   usar el saldo previo a reducciones regionales. Nunca restaurar una partida tras truncar a cero.
3. Por cada bien o conjunto homogéneo calcular las reducciones que correspondan. Evaluar por
   separado las participaciones de entidades distintas y agregar importes del mismo concepto
   antes del cierre individual. Aplicar una vez cada mínimo personal y límite por contribuyente.
   `reduced_taxable_base` es la diferencia con suelo cero. Conservar el signo de la base imponible
   sucesoria de origen. Un importe indebido negativo de beneficio no aumenta la base.
4. Sumar las bases liquidables anteriores entre las mismas personas del art. 30 LISD, líneas
   641–647, incluidas las entregas por pacto sucesorio que procedan. Ventana de tres años
   entre actos en vida y hasta cuatro a la sucesión por muerte. El llamador filtra fechas,
   personas y títulos. Los historiales de topes tienen sus propias ventanas. La base actual
   más la suma anterior da `theoretical_taxable_base`, salvo la opción de MU-04.
5. Pasar al selector solo el par de bases activo y cero en la otra vía. Para la íntegra teórica
   elegir el mayor suelo publicado que no supere la base teórica. Sumar a la cuota fija de
   esa fila el exceso sobre el suelo por el tipo marginal. En igualdad usar la cuota fija
   publicada, incluso si hay discontinuidad por céntimos. La lista de `Fiscal_math.ScaleBracket`
   documenta suelos, diferencias sucesivas y tipos con último ancho ausente. Por sí sola no
   contiene las cuotas fijas. W5-ISD-05 conserva su propio algoritmo en Castilla-La Mancha.
6. Valorar patrimonio preexistente por IP, excluyendo bienes ya gravados de la donación previa
   del causante o en la acumulación e incluyendo lo recibido por el cónyuge heredero al disolver
   la sociedad conyugal. Para seguros, patrimonio del beneficiario y parentesco con el contratante
   o, en colectivos de empresa, con el asegurado. Usar techo inclusivo y el siguiente tramo
   desde un céntimo más. Aplicar el coeficiente y la corrección que proceda a la íntegra teórica.
7. Según ADR 079 §4, prorratear la cuota teórica corregida por base actual entre teórica.
   Devolver cero antes de dividir por cero. Publicar `tax_liability` actual. Descontar hasta
   agotamiento las deducciones previas, primero las estatales. Aplicar el beneficio autonómico
   al saldo disponible y publicar importe y `net_tax`. En CM, `bonus_rate` es el tipo de la
   primera bonificación y `regional_bonus_amount` incluye también la segunda. En CV el tipo
   nominal se muestra antes del prorrateo por declaración.
8. Arrastrar cada magnitud compuesta en `decimal`, incluidas fracciones de cuota y porcentajes
   sucesivos. Convertir una vez por salida legal conforme a ADR 003 §3.d. No realimentar
   desgloses de presentación redondeados dentro de un cálculo. Aplicar `label` y `exception`
   a excepciones, sin resolver concurrencias con negaciones artificiales.

Los hechos documentales, el parentesco concreto, la naturaleza y valoración de cada bien y el
cumplimiento de plazos no calculados por el contrato son atestaciones externas. Un compromiso
vigente que habilite el beneficio al devengo admite la aplicación provisional. Un incumplimiento
posterior exige recalcular sin el beneficio, ingresar la diferencia e intereses cuando proceda.
No cuantificar aquí intereses ni presumir documentos desconocidos. Rechazar datos incompatibles,
duplicados, fracciones fuera de [0, 1] y fechas imposibles. Para las proporciones empresariales
limitar activos necesarios netos entre cero y patrimonio neto positivo. Si este no es positivo,
no dividir y devolver cero por participaciones. En cesiones temporales distinguir el aniversario
exacto de un día más, sin truncar a años completos.

## 2. Región de Murcia

- **MU-01.** El art. 3.Seis admite la pareja acreditada conforme a la norma autonómica.
  El 4.Nueve admite además la inscrita en registros públicos de la UE o EEE. Tratar como
  cónyuge del grupo II para beneficios propios, art. 20 y coeficiente del art. 22 LISD.
  Incluir también al miembro equiparado en el cómputo familiar del capital aunque adquiera otro.
- **MU-02.** Empresa adjudicada y exenta en IP, grupos I a III o colateral de cuarto grado.
  Exigir domicilios fiscal y social regionales cinco años e inversión cinco años sin pérdida
  sustancial, permitiendo reinversión análoga empresarial. En participaciones exigir al menos
  5 % individual o 20 % familiar hasta cuarto grado. El 99 % del art. 3.Uno es incompatible
  con el art. 20.2.c LISD para la misma adquisición. El art. 3.Dos excluye la reducción
  estatal análoga y la del apartado Uno. Rechazar la doble elección en origen y en el contrato.
  Los indicadores de aplicación estatal se refieren a la adquisición en conflicto.
- La cesión cultural de muebles elegibles, gratuita y para fines culturales del cesionario
  enumerado, da 100 % permanente, 99 % desde diez años y 50 % si supera cinco sin llegar a diez.
  En sucesiones exigir acuerdo favorable testimoniado y entrega conforme en treinta días hábiles
  desde el siguiente a la autoliquidación, con remisión del acta por el receptor. La revocación
  anticipada obliga a regularizar. En donaciones el art. 4.Dos exige documento público y las
  condiciones de cesión de ese apartado. No trasladar el dictamen ni la entrega del art. 3.
- En finca rústica aplicar las definiciones del art. 8.Quinto, incluidos derechos reales.
  En sucesiones, adjudicatario del círculo de MU-02 y transmisión en un año a agricultor
  profesional titular de explotación y de alta. En donaciones, cualquier grupo y agricultor
  adquirente o cónyuge al devengo, sobre el total incluso en gananciales. El 99 % requiere nota
  marginal si consta inscripción y afectación cinco años desde muerte o devengo según la vía,
  salvo fallecimiento del adquirente, expropiación o fuerza mayor acreditada.
- **MU-03.** Grupos III y IV, patrimonio neto hasta 500.000 €, domicilios regionales y
  destino exclusivo expreso. Aplicar 99 % al menor entre la entrega y el saldo positivo del
  límite de cada destino, sumando entregas previas incluso de otros donantes. En empresa,
  negocio y economía social, 300.000 € o 450.000 € desde el 33 % de discapacidad. Ejecución en
  seis meses, actividad no patrimonial, adquisición de empresa hasta tres millones de cifra
  de negocios o de negocio profesional hasta un millón. Conservar tres años desde escritura
  salvo muerte, admitiendo reinversión análoga sin pérdida sustancial.
  Para adaptación sanitaria, escritura, seis meses, facturas de gastos necesarios y tope
  independiente de 10.000 €. Preservar «99o» de la línea 929. La lectura aritmética es 99 %
  según el [ejemplo de la Agencia Tributaria regional, p. 79](https://agenciatributaria.carm.es/documents/20632/814228/GUIA%2BBENEFICIOS%2BFISCALES%2BATRM.PDF/d752c3f7-d3b6-411a-9cdf-a196e7bcabe6?version=1.2#page=79).
- **MU-04.** Empresa al 99 % bajo los requisitos de localización, IP y participación del
  art. 4.Uno. Donante desde 65 años o incapacidad permanente absoluta o gran invalidez.
  Si sigue dirigiendo efectivamente debe quedar por debajo del 50 %. El mero consejo no basta.
  Mantener adquisición y exención cinco años salvo muerte, sin pérdida sustancial, y ambos
  domicilios cinco años desde escritura. Incompatible con art. 20.6 sobre los mismos bienes.
  Para el art. 4.Ocho admitir elección solo si todos los bienes son elegibles y las entregas
  corresponden al mismo par en tres años. Repetir el cálculo sobre el bloque agregado, consumir
  una vez sus topes y usar la diferencia con suelo cero como teórica. No alterar la actual.
- **MU-05 a 07.** Usar las 16 filas del art. 5, incluidas las dos últimas al 31,75 y 36,50 %.
  Enviar la íntegra a `IsdMultiplierCoefficient` con coeficientes autonómicos desactivados.
  Sobre el saldo deducir 99 % en sucesiones I y II y donaciones I a III. En donaciones exigir
  documento público y para metálico o bienes del art. 12 IP, justificar y manifestar el origen.
  Arts. 3.Cuatro y 4.Siete exigen formalización y subsanación de menciones dentro del plazo
  cuando procedan. Rechazar la rectificación tardía aunque la escritura original fuera puntual.

## 3. Cantabria

- **CB-01.** DA 2, pareja de la Ley 1/2005 inscrita en registro autonómico o análogo español,
  UE, EEE o de tercer país. En sucesiones de persona con discapacidad, un llamado de III o IV
  pasa a descendiente de II por tutela, curatela o guarda de hecho judicial, o guarda de hecho
  reconocida administrativamente, protocolizada a instancia del causante o con dos años de
  convivencia inmediata. Usar el mismo resultado en arts. 5, 6 y 7. El vínculo asimilado
  prevalece al decidir si el adquirente actúa como colateral.
- **CB-02.** Grupo I, 50.000 € más 5.000 por año que falte para 21, sin tope adicional.
  II, 50.000 €. III, 25.000 € para segundo grado consanguíneo y 8.000 € para el resto.
  IV, cero. Discapacidad desde 33 % y 65 %, respectivamente 50.000 y 200.000 €. Seguro
  ordinario I y II hasta 50.000 € por persona, separando DT 4 y seguros excepcionales del
  art. 20.2.b. Empresa exenta, incluido usufructo, 99 % en I y II o hasta cuarto grado en
  ausencia de adquirentes I y II. Incluir al supérstite en todo caso. Patrimonio histórico
  elegible I y II al 95 %.
- Vivienda I a III al 95 % con máximo individual de 125.000 €. El valor incluye como máximo
  un trastero y dos plazas disponibles sin cesión en el mismo edificio o complejo. Colateral
  mayor de 65 años y dos años mínimos de convivencia. Desde el 1 de mayo excluir del cómputo
  la estancia inmediatamente anterior en centro de mayores, retrotrayendo la observación.
  En empresa, vivienda y patrimonio histórico exigir permanencia cinco años salvo muerte
  y ausencia de minoración sustancial. Reversión al aportante por muerte del titular protegido
  al 100 %. En segunda o ulterior transmisión mortis causa a descendientes dentro de diez años,
  añadir el impuesto anterior satisfecho sobre los mismos bienes o subrogados con prueba.
- **CB-03.** Donación de empresa exenta al 99 % a familiares hasta cuarto grado. Si no existen
  familiares adquirentes de ese círculo, extender a extraños por empresa o negocio, sin
  extender esta excepción a participaciones. Donante desde 65 años o incapacidad absoluta
  o gran invalidez. Conservación y exención IP cinco años desde escritura salvo muerte, sin
  minoración sustancial. Patrimonio histórico al 95 % con esos requisitos para cónyuge,
  descendientes o adoptados. Aportación formal de Ley 41/2003 al 100 % sobre el exceso sujeto
  al ISD, hasta 100.000 €.
- **CB-04 y 05.** Tarifa general salvo donaciones de I y II, con tipos 1, 10, 20 y 30 % y
  suelos 0, 50.000, 100.000 y 400.000 €. En art. 7 usar grupos del art. 5 y techos 403.000,
  2.007.000 y 4.020.000 €. Para cada salto restar la parte positiva de la diferencia entre
  cuotas de los dos coeficientes contiguos que exceda la distancia al techo anterior.
  Aplicar también la tabla cuando proceda el apartado 4. En sucesión con causahabientes
  desconocidos aplicar provisionalmente 2,4, sin salto, a regularizar al identificarlos.
  El encargo termina en la cuota corregida del art. 7. Las bonificaciones y la tasa del
  art. 8, líneas 811–835, son posteriores. No presentar esa cuota como ingreso definitivo.

## 4. Castilla-La Mancha

- **CM-01.** En ambas modalidades exigir bien catalogado cedido gratuitamente a los
  destinatarios del art. 16 bis para los fines culturales propios. Permanente, 100 %.
  Temporal, 95 % si supera veinte años, 75 % si supera diez y 50 % si supera cinco, en
  ese orden. Elegir en la autoliquidación y acreditar dentro de dos años desde su presentación.
- **CM-02 y 03.** El 4 % adicional se calcula sobre el valor neto elegible original tras
  reconocer la reducción estatal, sin aplicar el porcentaje al remanente. Exigir empresa o
  negocio operativo, o participaciones no cotizadas de entidad no patrimonial, domicilio
  fiscal y ubicación regional durante cinco años. En participaciones prorratear el valor
  del art. 16.Uno IP por activos necesarios menos deudas de la actividad sobre patrimonio
  neto. Verificar los requisitos del 20.2.c o 20.6 con permanencia de cinco años para el 4 %.
  Preservar el control de plazo propio de la reducción estatal. El art. 15 sustituye solo
  la discapacidad en sucesiones por 125.000 € desde el 33 % o 225.000 € desde el 65 %.
  Sumar el parentesco y los conceptos compatibles. Pasar la base teórica a `IsdStateTariff`
  y su íntegra a `IsdMultiplierCoefficient`, ambos de W5-ISD-05 con tablas estatales.
- **CM-04 y 05.** Incluyen los seguros de su modalidad. Solo para bonificar, admitir pareja
  con convivencia estable previa de dos años e inscripción autonómica o análoga admitida,
  ambas circunstancias en documento público. Equiparar acogido y acogedor permanentes o
  por delegación de guarda para convivencia preadoptiva a adoptado y adoptante.
  Aplicar a I y II o equiparados el tipo del tramo que empieza en el umbral, usando la
  base liquidable de la declaración actual.

| Modalidad | Suelos sucesivos en euros | Tipos en el mismo orden |
|---|---|---|
| Sucesión | 0 · 175.000 · 225.000 · 275.000 · 300.000 | 100 · 95 · 90 · 85 · 80 % |
| Donación | 0 · 120.000 · 240.000 | 95 · 90 · 85 % |

Después, sobre el saldo, aplicar una sola vez el 95 % por discapacidad desde el 65 % o,
si no abarca toda la cuota, sobre la fracción de aportación sujeta al patrimonio protegido.
Probar coincidencia de causas, cuota agotada y grupo III con solo esta segunda bonificación.

El art. 18.3 condiciona ambas bonificaciones inter vivos. Exigir escritura con origen y
situación. Para bienes distintos de dinero o signo equivalente exigir además identificación
fiscal completa y mantenimiento sin transmisión cinco años. En empresa exenta basta el
cumplimiento del art. 20.6.c durante esos cinco años. El art. 39.1 fija un mes para presentar
la donación, con traslado del último día inhábil. El incumplimiento de permanencia, empresa
o cesión cultural obliga a complementaria en un mes e intereses.

## 5. Comunitat Valenciana

### CV-01 y 02. Plazos, parentesco y prueba

Equiparar a cónyuge si se cumplen la Ley 5/2012 y la inscripción autonómica o análoga
española, UE, EEE o de tercer país. Usar el vínculo efectivo también al formar los indicadores
específicos de familiares. Desde fallecimiento o firmeza de la declaración computar seis
meses para sucesiones, seguro y consolidación por muerte del usufructuario incluso si el
desmembramiento fue inter vivos. En el resto, un mes desde el acto. Añadir meses de calendario
con ajuste al último día del mes de destino. El llamador aplica al vencimiento ordinario los
inhábiles y prórrogas acreditados antes de verificar fechas. Si hay incumplimiento, un mes
para regularizar salvo especialidad, con diferencia e intereses.

La DA 4 exige en sucesiones documentar los movimientos del año anterior de las cuentas,
depósitos y valores enumerados, salvo grupos I y II con base imponible hasta 100.000 €.
La DA 6 exige certificado, incluido el carácter permanente de discapacidad intelectual o
mental. Reconocer el nivel del 33 % a pensionistas en los supuestos tasados y el beneficio
superior por curatela judicial con representación plena o incapacidad declarada judicialmente.
La equivalencia fiscal se acredita sin alterar el grado médico. La banda superior incluye
también el grado desde el 65 % o el intelectual o mental permanente desde el 33 %.

| Devengo inter vivos | Reducciones y bonificación |
|---|---|
| Hasta el 10 de agosto | Para parentesco exigir documento público inicial o dentro de plazo. En metálico o art. 12 IP acreditar procedencia y medios en el instrumento o por contrato digital cualificado con manifestación de origen en documento público. La discapacidad tiene su propia vía sin esa condición de parentesco. Vivienda requiere escritura con destino expreso. |
| Desde el 11 de agosto | Documento público inicial o en plazo para parentesco, discapacidad y bonificaciones. Para vivienda exigir escritura con destino expreso. Admitir la sustitución digital que se detalla a continuación. |

Desde el 11 de agosto, si la eficacia del negocio no impone forma pública, la firma por
servicio cualificado puede sustituir el instrumento en dinero o vehículo inscrito o matriculado
de uso exclusivamente particular, hasta 4.000 € incluida la entrega actual entre el mismo par
en tres años. Para vivienda solo dinero. Mantener el destino expreso y, en metálico o bienes
del art. 12 IP, la prueba y manifestación de origen e identificación del medio de entrega.
Probar 4.000 € exactos y un céntimo adicional, escritura tardía, vehículo profesional y
firma sin prueba de los fondos. La firma previa a la reforma solo complementa la prueba.

### CV-03 y 04. Empresa, participaciones y agricultura

Calcular el 99 % del valor neto afecto por empresa o negocio ejercido de forma habitual,
personal y directa como mayor fuente de renta. Agrupar actividades y excluir remuneraciones
de participaciones con reducción. Para la empresa individual agrícola secundaria aplicar
su reducción propia con ejercicio habitual, personal y directo. Distinguir ambos hechos
para cada actividad. En sucesión admitir bienes afectos a la actividad del supérstite por la
parte adjudicada del art. 27 LISD y comprobar las condiciones en él.

En participaciones exigir 5 % individual o 20 % conjunto, dirección efectiva y retribución
predominante del titular o miembro legitimado en el grupo conjunto. Evaluar la fuente de
renta por entidad, excluyendo otras direcciones y actividades con reducción según el texto
vigente. Aplicar la proporción de activos necesarios netos sobre patrimonio neto y, desde
la reforma, mirar también las participadas. La mera tenencia no acredita dirección.

| Elemento | Hasta 10 de agosto | Desde 11 de agosto |
|---|---|---|
| Naturaleza | Empresa y participaciones propias compatibles con las estatales, sujetas al saldo disponible | Mejoras sustitutivas. Agricultura secundaria sigue siendo propia |
| Sucesión | Cónyuge, línea directa y colaterales hasta tercero | Ampliación hasta cuarto, incluidos los derechos de usufructo, consolidación y contraprestaciones tipificados en 10.1.d–e |
| Donación ordinaria | Cónyuge o descendientes, en ausencia de descendientes también padres o adoptantes | Cónyuge o descendientes, en ausencia de descendientes también ascendientes, adoptantes y colaterales hasta cuarto |
| Donación agrícola | Hijos o adoptados, en su defecto padres o adoptantes, también nieto con progenitor hijo del donante premuerto | Mismo círculo de la donación ordinaria reformada |
| Grupo conjunto y entidad | Colaterales hasta segundo. Excluir si valores e inmuebles no afectos superan la mitad del activo | Colaterales hasta cuarto. Excluir gestión patrimonial del art. 4.Ocho.Dos.a IP |
| Sustitución funcional | Jubilación, solo adjudicatario que cumple personalmente, por su parte | Jubilación, incapacidad permanente absoluta o gran invalidez con cumplimiento por adquirente legitimado |

En participaciones reservar la sustitución a la vía individual. Usar la edad al jubilarse,
con 90 % entre 60 y 64 años cumplidos y 99 % desde 65. Con incapacidad sin jubilación
en la versión reformada aplicar el general. La excepción de edad no se extrapola fuera
de su intervalo. Exigir mantenimiento cinco años salvo muerte del adquirente. Verificar
continuidad de la actividad en empresa donada y en la versión anterior de empresa heredada.
Desde la reforma, en empresa ordinaria y participaciones impedir minoraciones sustanciales.
En agricultura secundaria conservar la empresa. Regularizar al perder el derecho.

### CV-05 y 06. Bases por modalidad

- En sucesiones, grupo I recibe 100.000 € más 8.000 € por año que falte para 21, máximo
  156.000 €. Grupo II recibe 100.000 €. Conservar el parentesco estatal residual de III
  y IV y el seguro compatible. Discapacidad de 120.000 € desde el 33 % y 240.000 € en la
  banda superior, compatible con parentesco. Vivienda, 95 % hasta 150.000 € por persona
  para cónyuge, ascendiente, descendiente o colateral mayor de 65 con dos años de convivencia.
  Conservar cinco años salvo fallecimiento. Bienes culturales inscritos antes de vencer
  la declaración y cedidos gratis para exposición a entidad admitida, 95, 75 y 50 % al
  superar estrictamente veinte, diez y cinco años en ese orden.
- Donaciones de cónyuge, padres, adoptantes, hijos, adoptados, nietos y abuelos, 100.000 €.
  Para hijo, adoptado o nieto menor de 21 añadir 8.000 € por año hasta 156.000 € en total.
  Restar del límite las adquisiciones inter vivos del mismo donante de los cinco años
  anteriores. Discapacidad superior, 240.000 € sin restringir familiares. Desde el 33 %,
  120.000 € para familiares enumerados. Descontar aquí todas las entregas inter vivos al
  mismo donatario en cinco años. Ambos saldos tienen suelo cero y son compatibles.
- En actividad cultural, investigación o ámbito social con fondos propios inferiores a
  300.000 €, limitar el dinero cualificado al saldo de 1.000 € después de adquisiciones
  dinerarias del mismo donante en tres años. Compatible con las demás del precepto.
  Para mujer con violencia de género acreditada, vivienda habitual valenciana, sin otra
  vivienda salvo la compartida con el agresor, 95 % sobre el dinero destinado hasta
  60.000 € acumulados por contribuyente. Comprar en doce meses desde la primera donación.
  Tras la compra admitir solo precio aplazado o financiación con aplicación probada al pago
  o cancelación en el plazo legal. Mantener la reducción estatal del art. 20.7 compatible.

### CV-07 a 10. Tarifa, coeficiente y bonificación

Las 16 filas del art. 11 usan la primera columna aunque la suma de anchos difiera un
céntimo, por ejemplo en 15.662,38 €. Art. 12, techos de 390.657,87, 1.965.309,58 y
3.936.629,28 €. Aplicar coeficiente propio, con exceso estatal cero según ADR 031 §4.5.

Calcular la base liquidable hipotética de los bienes íntegramente incluidos en autoliquidación
voluntaria o extemporánea espontánea anterior a requerimiento. Dividir por la base liquidable
actual total, con proporción cero si esta es cero. Exigir numerador entre cero y total.
Aplicar al saldo en esa proporción un único porcentaje.

1. Prioridad del 99 % por discapacidad superior. Desplaza el parentesco de 12 bis.1.a–b.
2. En su defecto, 99 % para sucesiones I y II o donaciones de los familiares enumerados.
3. Desde el 1 de junio, 25 % para colaterales consanguíneos de segundo o tercer grado de III
   en ambas vías. Si coincide con discapacidad superior, elegir el 99 % sobre la misma
   porción, sin acumular porcentajes. La regla de 2027 queda excluida.

En donación comprobar en cada vía los documentos de CV-02, también para los colaterales
desde junio. Probar declaración parcial, cuota agotada, requerimiento, segundo grado por
afinidad y triple coincidencia de fechas, documentos y discapacidad.

## 6. Verificación y límites de la congelación

Cada umbral monetario requiere cero, un céntimo por debajo, igualdad y un céntimo por encima.
Probar vecinos enteros, días contiguos y ambos extremos de las fracciones, también los
predicados que el llamador acredita, las opciones incompatibles y cada clase estricta.
Contrastar base imponible, liquidable actual y teórica, íntegra, coeficiente, exceso, cuota
actual, beneficio y saldo donde corresponda. Los informes del Planner acreditan revisión
de los umbrales y clases exigidos. La ejecución de casos corresponde al Coder y al Oracle.

En Nix, comprobar en temporales cada bloque y su concatenación, con cabecera de módulo e
importaciones de Fiscal_types, Fiscal_math e Isd_state_tariff_and_tax. Las declaraciones
carecen aún de definiciones. Comprobar también esquema, SHA-256, rutas, contratos y cierres
estrictos. El descubrimiento de fragmentos llega a W7 en esta revisión. Para verificar W8,
añadir su directorio en memoria como en ADR 080 §7. La integración, el cableado, la auditoría
y los ejemplos oficiales quedan pendientes. Ningún ticket cambia el estado de cobertura.

## 7. Inventario de interfaces

SHA-256 del conjunto de declaraciones en orden de congelación,
`8dd83744d627dbf5542f5293542c8b3e4b4cdf28576dd9262711caf6bb289dff`.

| Ticket | Módulo | SHA-256 de catala_metadata |
|---|---|---|
| [W8-MU-01](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-MU-01__planner.json) | `Isd_murcia_relationship` | `b441c88374a57ee79330c2d2f2867579ba3e1ec3ff2d87c21f64df65d48f2c56` |
| [W8-MU-02](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-MU-02__planner.json) | `Isd_murcia_inheritance_reductions` | `51383b035795edaf41ba9fb16a22f7446d2e6aebeae75562dcb15ac85600e5dc` |
| [W8-MU-03](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-MU-03__planner.json) | `Isd_murcia_donation_cash` | `666e6924ffe4b717c80c70446827a5ecda383629ed555354c72fd150889e87b4` |
| [W8-MU-04](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-MU-04__planner.json) | `Isd_murcia_donation_reductions` | `1e910aaeae54f129f3e918ff6bc7d174afbbe2f128acaf94cfb7231883ec190a` |
| [W8-MU-05](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-MU-05__planner.json) | `Isd_murcia_tariff` | `9e022d4e8455a68dabfc62320b36f6fed9c6a50d0e98321913e5f236e5d489e1` |
| [W8-MU-06](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-MU-06__planner.json) | `Isd_murcia_inheritance_bonus` | `191122688205b53ae3ffedd862062dd695fb4abbf57eb39d4b6aae83737e9c58` |
| [W8-MU-07](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-MU-07__planner.json) | `Isd_murcia_donation_bonus` | `b6b59a11013434c9249a9d711995702137b512d6285360ef8640475f05f53c81` |
| [W8-CB-01](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CB-01__planner.json) | `Isd_cantabria_relationship` | `746b36a6c221007ffd5f09ab337bec6287af3116994cc5b784fbade4fd436508` |
| [W8-CB-02](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CB-02__planner.json) | `Isd_cantabria_inheritance_reductions` | `a18f85cf349cfd1ee3a7957786e1f8372af84bfda979fe208972c26cab6dad1d` |
| [W8-CB-03](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CB-03__planner.json) | `Isd_cantabria_donation_reductions` | `c07122f4980d64d38cfd463f5f185e32a98b28b643867b7fc1ca872e0e5ccba6` |
| [W8-CB-04](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CB-04__planner.json) | `Isd_cantabria_tariff` | `3ae7758d741ca45cbd9e052bcf05000a5183585589d6b54217fe94b0f0131d6c` |
| [W8-CB-05](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CB-05__planner.json) | `Isd_cantabria_multiplier` | `652f06b944396617404c0e2d539fc0d176cf4e716b2286761a7a17648945557d` |
| [W8-CM-01](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CM-01__planner.json) | `Isd_castilla_la_mancha_cultural_assignment` | `38a79d8719a9411aa625d1d58e6d9456419e6e7484fefe67412af6060b68340d` |
| [W8-CM-02](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CM-02__planner.json) | `Isd_castilla_la_mancha_inheritance_reductions` | `06589713629a1c873f841e4bb0c6c575007465ad7688b476d144be19f66136ea` |
| [W8-CM-03](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CM-03__planner.json) | `Isd_castilla_la_mancha_donation_reductions` | `9f8d457cb15230c525c31e9248cec8940d349d1e32868f4aa96e549023ff38e3` |
| [W8-CM-04](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CM-04__planner.json) | `Isd_castilla_la_mancha_inheritance_bonus` | `fbb074c505dcd772a4cad05135d126de2638a60cf2e5cb0433bc7e2b1babd2e0` |
| [W8-CM-05](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CM-05__planner.json) | `Isd_castilla_la_mancha_donation_bonus` | `e3fe19e1a77f34532557a51616817640c9f465b9ac472f515345bb052aaeba22` |
| [W8-CV-01](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CV-01__planner.json) | `Isd_comunitat_valenciana_filing_and_relationship` | `96397b6b743e6a5ac9bdaf4878cf0c88bbd931ec57658fd3db21a4eb6ed07ab1` |
| [W8-CV-02](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CV-02__planner.json) | `Isd_comunitat_valenciana_donation_documents` | `b8a680c18207a5791123cdd3b35eafb5c958fe5b95e48e03980d9812973dde12` |
| [W8-CV-03](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CV-03__planner.json) | `Isd_comunitat_valenciana_inheritance_business` | `5e164c0cee195d890899b11202f23054124bb9a93a225c08d0524748185c8076` |
| [W8-CV-04](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CV-04__planner.json) | `Isd_comunitat_valenciana_donation_business` | `f238b47fb0990b1cffb800b4c716d3984cb4d5c8a9f26aa32210e28d31dab498` |
| [W8-CV-05](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CV-05__planner.json) | `Isd_comunitat_valenciana_inheritance_reductions` | `5ec5052028a894654737028b187b2f3c188b6bfd12a6d241d6a88da166f5dd44` |
| [W8-CV-06](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CV-06__planner.json) | `Isd_comunitat_valenciana_donation_reductions` | `e026358966fa475e1b245c2187030f38eada8431a866477b55633b297d69977c` |
| [W8-CV-07](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CV-07__planner.json) | `Isd_comunitat_valenciana_tariff` | `529239bc82fda65402b9ed8f482e666af222d3a30403fdb2782b83a15dacf224` |
| [W8-CV-08](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CV-08__planner.json) | `Isd_comunitat_valenciana_multiplier` | `4d2c37799d71e52f12ea3e301cfb84cad6b1fc3f1143872bec0fb9f8867633a7` |
| [W8-CV-09](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CV-09__planner.json) | `Isd_comunitat_valenciana_inheritance_bonus` | `0a5170e1eaee872154e6b974564903ec42f31fb2c801eb10fe59b60019df23c7` |
| [W8-CV-10](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/ticket_reports/W8-CV-10__planner.json) | `Isd_comunitat_valenciana_donation_bonus` | `ea5b03efb20726c47be5e8dd75afa609c254be83b2df5e652fae1e20170371ec` |
