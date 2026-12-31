# ADR 083 · ISD autonómico de 2026, tanda 2

**28 de diciembre de 2026 · Decisión del Planner.** El [fragmento de la tanda](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/wave8_backlog/isd_ccaa_tanda2.json)
congela 53 módulos y 91 scopes para una familia residente que recibe una herencia, un seguro
o una donación. La tabla del §8 identifica las interfaces. Quedan pendientes la implementación,
el cálculo independiente del Oracle, la auditoría y los contrastes oficiales.

## 1. Contrato de liquidación

El llamador acredita la sujeción de la persona física, el punto de conexión de cada adquisición
y el devengo de 2026 según el art. 24 LISD. Separar fecha del acto, entrega, aceptación, escritura,
fallecimiento o firmeza y fecha de cada operación previa. Quedan fuera obligación real, bienes
sujetos a la excepción territorial del art. 21.3 LISD, no residentes y títulos sin devengo.
Congelamos las versiones del [manifiesto](../../sources/MANIFEST.json). Cada `source_lines`
delimita líneas inclusivas de la copia local. `additional_articles` identifica remisiones de
entrada, sin ampliar la cobertura del ticket. Omitir notas editoriales al copiar la ley.

Aplicar [ADR 079 §§2–4](079-planner-sucesiones-itpajd-iivtnu.md) y
[ADR 080 §6](080-planner-ip-autonomico-y-forales-vi-ss.md) en el siguiente orden.

1. **Base individual.** En sucesiones recoger `IsdInheritanceTaxableBase.taxable_base`
   de [W7-SUC-01](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/wave7_backlog/isd_sucesiones.json), incluidos seguros acumulables una vez.
   Usar los componentes de W7-SUC-02 antes de sustituirlos. Restar a la base imponible las
   reducciones compatibles, con mínimo cero para la liquidable. Evitar sumar una mejora a
   una base estatal ya minorada. En donaciones partir de la calificación W5-ISD-01/02 y del
   neto W5-ISD-03. Entregar a [W5-ISD-04](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/wave5_backlog/isd_donaciones.json) las dos listas
   de `IsdDonationReduction`, con normativa regional aplicable. Su `taxable_base` es liquidable.
2. **Selección.** Arts. 20 LISD y 48.1.a de la Ley 22/2009. Una mejora reemplaza el importe
   estatal de esa adquisición. Registrar ese importe en `replaced_state_reduction_amount`
   de `RegionalImprovementOfStateReduction`. En reducciones propias usar `RegionalOwn`
   con `Absent`, después de las estatales subsistentes. Si una propia excluye una estatal,
   retirar esta de la lista antes de liquidar. En las elecciones por activo, agrupar por
   adquirente, acto, bien y porción, resolver la opción acreditada y sumar solo lotes
   compatibles. `selection_valid` falso bloquea el cierre. Los agregados de origen nulo
   corresponden al expediente y a las sumas por lotes. Excluir todo concepto ya desglosado.
3. **Acumulación.** Art. 30 LISD, líneas 641–647 de la copia estatal. Sumar a la liquidable
   actual las liquidables anteriores entre las mismas personas. Para donación, integrar
   transmisiones gratuitas y pactos de presente de los tres años anteriores. Para sucesión
   por fallecimiento, integrar los acumulables hasta cuatro años inclusive. Deduplicar por acto.
   Probar el aniversario y un día a cada lado. Los saldos de topes, la prueba de forma de AN
   y la repetición de CA tienen historiales independientes. AS amplía solo su tarifa especial.
4. **Cuota.** Los scopes `Accumulation` o `Scale` publican la base teórica T. En CL, LR y CA
   pasar T a `IsdStateTariff` de W5-ISD-05. En AN y AS aplicar `Fiscal_math.ProgressiveScale`
   con la tabla seleccionada. Probar cada cuota de inicio publicada. Con la íntegra teórica G,
   llamar a `IsdMultiplierCoefficient` de W5-ISD-05 con la tabla estatal salvo en AN y sucesión I
   de AS. En las dos excepciones el exceso E es cero (ADR 031 §4). En los demás casos conservar
   el coeficiente c y `excess_reduction` de W5. Contrastar `state_tax_liability` con la cuota
   teórica corregida al céntimo. Para seguros seguir el vínculo del art. 22.2 LISD.
5. **Cuota actual y neto.** Con B liquidable actual, calcular en `decimal` el máximo entre
   cero y G × c − E, multiplicado por B / T. Si T es cero, exigir B cero y devolver cero
   sin dividir. Publicar `tax_liability` al céntimo y continuar desde la cantidad exacta.
   Aplicar primero las minoraciones estatales acreditadas (art. 48.1.d). Sobre cuota tributaria,
   calcular el porcentaje regional sobre la cuota actual elegible y limitar el beneficio al
   saldo. Cuando la norma menciona la cuota posterior a deducciones, usar ese saldo como base.
   El neto nunca es negativo. Para una cuota parcialmente elegible, acreditar su fracción
   entre cero y uno. El importe de presentación de un beneficio no alimenta otro producto.
   En AS donaciones basta descontar las deducciones estatales.

## 2. Datos, permanencia y fronteras

El grupo es `Isd_state_tariff_and_tax.IsdRelationshipGroup`. Recalcularlo únicamente para el
beneficio al que alcanza una equiparación. La edad se obtiene con `Fiscal_types.CompletedAge`
en la fecha exigida, y la discapacidad con `Fiscal_types.DisabilityLevel`. En una guarda,
distinguir al acogedor del acogido y la edad del descendiente. Rechazar parentescos
contradictorios, fechas imposibles, porcentajes fuera de dominio y hechos exigibles desconocidos.
Una fecha opcional ausente señala que el acto no ha ocurrido. El compromiso vigente o el
cumplimiento acreditado satisface la permanencia hasta que conste su incumplimiento.
La muerte anterior solo la dispensa en los casos expresos. El llamador aporta el calendario
de días hábiles y las prórrogas. Las fechas calculadas son vencimientos ordinarios de fecha a
fecha con ajuste al último día del mes de destino. El expediente controla la regularización,
intereses e ingreso efectivo.

**Importes.** Conservar el signo del neto estatal y rechazar valores negativos de activos,
plazos, cuotas previas o saldos consumidos. Para bases máximas agregadas, limitar la entrega
actual al saldo positivo del tope menos la base previamente consumida antes de multiplicar.
Si el máximo recae en la reducción, aplicarlo después del porcentaje. Para participaciones
proporcionales, multiplicar el valor adquirido por la fracción de activos necesarios menos
deudas de actividad sobre patrimonio neto, depurando recursivamente las participadas.
Exigir fracción entre cero y uno. Con patrimonio neto cero impedir el cociente, rechazar la
valoración si es necesaria y probar el caso sin participaciones. Las fracciones retributivas
entran acreditadas tras las exclusiones propias de cada norma. Para `passive_days` contar una
vez cada día con más de la mitad del activo en valores o no afecto. Excluir valores obligatorios,
créditos de actividad, cartera propia de sociedades de valores y participaciones de dirección
con al menos 5 % de voto y medios suficientes. Aplicar las condiciones sobre beneficios retenidos
del año y diez anteriores y dividendos de participadas con ingresos económicos de al menos 90 %.

**Oracle.** Fronteras monetarias en cero, un céntimo por debajo, igualdad y un céntimo por encima.
Probar también vecinos de cada edad, proporción, plazo y grado, cortes al céntimo del tope
dividido por el porcentaje, ausencia de acreditación, coincidencia de causas y clases estrictas.
Resolver especialidades con `label` y `exception`. Contrastar base imponible, liquidable,
teórica, íntegra, coeficiente, exceso, cuota actual, beneficio y neto. Rige ADR 003 §3.d.
Los informes Planner registran fronteras revisadas en la fuente para estos casos futuros.

## 3. Andalucía · W8-AN

- **01–02.** Art. 26, pareja inscrita en Andalucía o registro público análogo, acogimiento
  permanente y guarda con fines de adopción en ambos sentidos. Alcanzan el art. 20 LISD,
  reducciones autonómicas, coeficientes y bonificaciones. Arts. 2, 3 y DT primera, atender a
  anexos y hasta dos garajes conjuntos, ocupación en doce meses y residencia de tres años con
  excepciones. Validar discapacidad asimilada de pensionistas y grado mínimo del 65 % para
  incapacidad judicial previa a la ley. El art. 27 mejora el porcentaje al 99 % y reduce a
  tres años la permanencia salvo muerte. Conservamos el límite individual de 122.606,47 €
  del art. 20.2.c LISD al modificarse porcentaje y requisitos. Admitir cónyuge, ascendiente,
  descendiente o colateral mayor de 65 con dos años previos de convivencia. I y II reciben
  1.000.000 €, III recibe 10.000 €, IV cero. Sumar 250.000 € desde el 33 % o 500.000 € desde
  el 65 %, incluidos seguros. `other_compatible_reductions` incluye el resultado de 03.
- **03 y 06.** Arts. 30–31 y 35–36, mejoras al 99 %. Admitir los derechos expresamente
  contemplados y bienes comunes. Para empresa tomar el neto afecto del art. 11 IP. Exigir
  ejercicio habitual, personal, directo y remunerado del transmitente, o de familiar admisible
  contratado o cesionario en jubilación, absoluta o gran invalidez. En participaciones exigir
  5 % individual o 20 % conjunto hasta sexto grado, dirección familiar remunerada y entidad
  activa. Añadir a los activos computables solo tesorería y activos financieros que superen
  la prueba de beneficios del §2, sin doble cómputo. Mantener tres años salvo muerte.
  En I–III verificar la persona indicada en cada letra a), incluido el donante del art. 35.
  En IV, al adquirente exigir vínculo vigente de cinco años y gestión los tres inmediatamente
  anteriores sin interrupción, acreditable por grupo 1 o 2 o poder especial.
- **04.** Arts. 32–33, ascendiente a descendiente, menor de 35, discapacidad, violencia
  doméstica o terrorismo y afectados según arts. 6–7. En violencia doméstica comprobar
  orden vigente inscrita o sentencia firme en los últimos diez años. Patrimonio previo hasta 402.678,11 €.
  99 % hasta base de 150.000 € o 250.000 € por discapacidad, mantenimiento tres años.
  Dinero íntegro para vivienda andaluza, compra durante la autoliquidación (art. 68,
  ordinariamente dos meses) y escritura con origen y aplicación al precio. Acumular todos los
  ascendientes. En especie exigir pleno dominio y escritura con destino y compromiso, sumando
  donantes cotitulares. Ninguna vía exige primera vivienda.
- **05.** Art. 34, donante I–III, destino exclusivo documentado, inversión en seis meses,
  actividad no patrimonial, gestión y dirección en Andalucía tres años salvo muerte. Una
  entrega reduce el menor de 99 % y 1.000.000 €. Para varias, aplicar el segundo párrafo
  del apartado 2 a la base conjunta de todos los donantes y descontar la reducción disfrutada,
  con suelo cero. No reabrir ingresos anteriores desde este scope.
- **07–09.** Arts. 37–40, once tramos del 7 al 26 %. Coeficiente 1 para I–II, 1,5 para
  III y 1,9 para IV. En I–II bonificar 99 % en sucesión y seguro. En donación restringir
  a la parte espontánea sin requerimiento. Para la letra a) sumar al acto actual los gratuitos
  de la pareja de los tres años anteriores sin título público constitutivo. Cuando superen
  5.000 € exigir documento público y entrega simultánea. Verificar por separado la letra b)
  para metálico o art. 12 IP sobre la base de la donación superior a 5.000 €, con origen
  justificado y manifestado y formalización en un mes desde la entrega. Para metálico aplazado
  de importe determinado exigir escritura única de todas las entregas y medir el mes desde
  la primera. Esta es la excepción expresa de simultaneidad. Probar exactamente 5.000 €,
  acumulación que rebasa el límite y entrega espontánea solo parcial.

## 4. Principado de Asturias · W8-AS

- **01–02.** Art. 24, pareja estable y acogimiento permanente o preadoptivo para art. 20 LISD
  y coeficientes. Conservar grupo original al seleccionar tarifa. Art. 17, 300.000 € en I–II.
  Art. 17 bis, 99, 98, 97, 96 o 95 % según valor íntegro del inmueble con límites inclusivos
  de 90.000, 120.000, 180.000 y 240.000 €. Aplicar al valor individual con límite de
  122.606,47 €, requisitos estatales y permanencia de tres años salvo muerte.
- **03 y 06.** Arts. 18 y 19, empresa regional exenta en IP. En familia hasta cuarto grado
  colateral consanguíneo, añadir el 4 % del valor después del art. 20.2.c o 20.6. Domicilio
  y conservación cinco años, sin merma sustancial. El art. 18.4 vigente desde 1-1-2026
  sustituye ese 4 % por 99 % en cuarto grado sin descendientes ni adoptados y extiende a
  diez años únicamente la letra d). En los artículos ter, sin parentesco, aplicar 95 % con
  contrato vigente diez años, gestión cinco, domicilio, adquisición y plantilla media
  conservados cinco años. Acreditar actividad efectiva además del empleo. En ambas donaciones
  exigir 65 años o incapacidad permanente total, absoluta o gran invalidez y cese de dirección
  y remuneración cuando proceda. El consejo por sí solo no implica dirección. En el art. 19.2
  excluir patrimoniales y aplicar la proporción del §2 a participaciones valoradas por art. 16 IP.
- **04 y 07.** Arts. 18 bis y 19 bis, 99 % en explotaciones locales, elementos y usufructos.
  Actividad superior a dos años, parentesco hasta tercer grado consanguíneo, conservación
  sin merma y domicilio cinco años. Para explotación, agricultor profesional el causante o
  cónyuge, o el propio donante. Para elementos, adquirente o cónyuge profesional titular.
- **05 y 08.** Artículos quáter, 95 % hasta base conjunta de 120.000 € o 180.000 € desde
  33 % de discapacidad. Máximo cinco socios en constitución participada. Documento público
  en plazo con destino expreso y seis meses desde la primera escritura. Exigir actividad
  efectiva, censo, al menos un trabajador distinto a jornada completa durante un año y
  empleo y domicilio local cinco años salvo muerte. Patrimonio hasta 402.678,11 € a la
  aceptación, o a la donación excluyendo solo en esta última la vivienda. Acumular por
  adquirente dentro de cada modalidad e incluir todos los transmitentes.
- **09.** Art. 20, primera vivienda protegida en Asturias. Admitir acogimiento del art. 24.1.b–c.
  Exigir escritura de destino íntegro, edad inferior a 35 o discapacidad desde 65 %, renta
  hasta 4,5 IPREM, compra dentro de los seis meses desde la primera entrega y conservación
  cinco años desde donación salvo muerte. Excluir entregas posteriores a la compra. Reducción
  del 95 % con base máxima de 60.000 € o 120.000 € por discapacidad grave. Controlar el
  saldo por adquisición. En 03–09 documentar incumplimientos en treinta días hábiles.
- **10–11.** Art. 21, tabla general de dieciséis filas. Sucesión I–II usa cuatro filas desde
  21,25 %. Donación I–II usa cinco desde 2 % si hay documento público en plazo, patrimonio
  sin vivienda hasta 402.678,11 € y justificación de origen y medios de entrega para dinero
  o art. 12 IP. Solo en esta última tabla ampliar a diez años las donaciones de la misma
  pareja mediante `additional_decennial_bases` sin duplicar las del art. 30. Art. 22, solo
  sucesión I aplica 0, 0,02, 0,03 y 0,04 con límites superiores inclusivos de 402.678,11,
  2.007.380,43 y 4.020.770,98 €. En los demás casos usar W5. Art. 23, sucesión con discapacidad
  desde el 65 % y patrimonio hasta 402.678,11 € bonifica el 100 % tras todas las deducciones.

## 5. Castilla y León · W8-CL

- **01.** Arts. 21 y 22, equiparar cónyuge si hay convivencia estable los dos años anteriores
  e inscripción autonómica o análoga UE/EEE. Usar el último período IRPF del causante.
  Incompatibilidad por adquisición entre 16, 17 y 20.2.c LISD. Prohibir merma sustancial en
  16–17. Ante incumplimiento, complementaria en un mes e intereses. El art. 10 incorpora
  incapacidad judicial al 65 % y descarta primera vivienda si hubo plena propiedad de al
  menos el 50 % de otra.
- **02–03.** Art. 14, 99 % del mueble inventariado cedido gratuitamente a exposición pública
  admitida durante más de diez años. Art. 15, 99 % de indemnizaciones públicas del síndrome
  tóxico y prestaciones extraordinarias por terrorismo sin sujeción al IRPF. Separar el 99 %
  por causante víctima de terrorismo o violencia de género o adquirente víctima de terrorismo.
  Art. 16, 99 % de explotación local o usufructo con causante agricultor profesional.
  Art. 17, 99 % para actividad local habitual, directa y personal del causante o del cónyuge
  adjudicatario en su supuesto, con rendimientos agregados de al menos 50 %. Para participaciones
  no cotizadas exigir ambos domicilios locales, prueba patrimonial del §2 en el ejercicio
  social (más de 90 días), 5 % individual o 20 % conjunto hasta cuarto grado y dirección
  retribuida desde el 50 %, depurada por entidad. Mantener el domicilio fiscal cinco años.
  Ambos artículos exigen vínculo directo, cónyuge o colateral consanguíneo hasta tercero y
  cinco años de conservación salvo muerte. En el 17 admitir expropiación o transmisión a
  otro beneficiario potencial que complete siete años desde la primera transmisión.
- **04.** Arts. 12–13, sustituir discapacidad por 125.000 € desde 33 % o 225.000 € desde 65 %.
  I y II sustituyen parentesco por 60.000 € más 6.000 € por año que falte a los 21 en I.
  Solo para ambos grupos añadir el saldo positivo de 400.000 € menos estatales subsistentes,
  parentesco fijo y arts. 12 y 14–17. Contar una sola vez seguro y discapacidad. Conservar
  la reducción estatal de parentesco en los demás grupos.
- **06–08.** Arts. 18 y 18 bis, 100 % de la parte sujeta del patrimonio protegido hasta
  60.000 € y 99 % a víctima de terrorismo. Art. 19, primera vivienda local, donatario menor
  de 36 o discapacidad desde 65 % al formalizar. Ascendientes, adoptantes o acogedores,
  destino íntegro, compra en período de autoliquidación y documento de aplicación al precio.
  99 % de base agregada hasta 180.000 € o 250.000 € por discapacidad grave. Art. 20.1,
  99 % de empresa o dinero de ascendiente, adoptante o colateral consanguíneo o afín hasta
  tercero, ambos domicilios locales, actividad no patrimonial, mantenimiento cinco años
  desde escritura salvo muerte. En dinero, escritura de destino exclusivo e inversión en
  seis meses. Art. 20.2, si se cumplen art. 20.6 LISD y plantilla del año de donación
  mantenida tres años en personas/año, sustituir el 95 % por 99 % sobre la valoración original.
- **05 y 09.** Arts. 17 bis y 20 bis, 99 % para cónyuge y línea directa o adoptiva. En
  sucesión incluir seguros acumulados. Recabar el certificado por cuenta con movimientos del
  año natural anterior (art. 45). En donaciones exigir documento público y, para dinero
  o art. 12 IP, justificación y mención del origen.

## 6. La Rioja · W8-LR

- **01.** Pareja equiparada al cónyuge en el capítulo III con dos años previos e inscripción
  riojana o análoga incluso extranjera. Diferenciar esta regla del acceso de convivientes a
  las deducciones de cuota. El art. 43 carece de contenido y queda como referencia en 08.
- **02 y 05.** Arts. 35 y 39, empresa exenta o participaciones con requisitos de IP adaptados,
  domicilio fiscal y social cuando corresponda y mantenimiento cinco años sin pérdida sustancial.
  Para participaciones, 5 % individual o 20 % familiar (colaterales hasta cuarto consanguíneo,
  tercero afín o segundo adoptivo), proporción del §2 y exclusión de cotizadas solo en sucesión.
  Vínculo del adquirente hasta cuarto consanguíneo o tercero afín, incluidos los acogimientos y
  guardas previstos. En sucesión admitir también segundo y tercer grado adoptivo a falta de
  descendientes y adoptados. Aplicar 99 %, elevado al 99,5 % cultural para empresa o negocio
  en ambas modalidades y para participaciones solo en donación. En donación exigir 60 años
  para empresa y 65 para participaciones, o incapacidad absoluta o gran invalidez, cese
  exigible y mantenimiento de exención. En participaciones exigir remuneración directiva
  superior al 50 % y excluir la mera pertenencia al consejo.
- **Finca y vivienda.** Para explotación o finca rústica, 99 % con colaterales hasta cuarto
  consanguíneo o afín. Causante agricultor, arrendador o cedente, donante agricultor.
  Adquirente agricultor titular con incorporación hasta el ejercicio siguiente inclusive.
  Conservar cinco años salvo muerte o fuerza mayor acreditada. En vivienda del causante
  aplicar 95 % hasta 122.606,47 € por sujeto, cinco años salvo muerte y vínculo directo o
  conyugal o colateral mayor de 65 con dos años de convivencia. Validar residencia y ocupación
  conforme al art. 58, tres años y doce meses respectivamente con sus excepciones.
- **03 y 06.** Arts. 34, 36, 38 y 40, para la misma adquisición excluir la concurrencia
  de la propia y art. 20.2.c LISD en sucesión, art. 20.6 en donación o título I de la Ley
  19/1995 en ambas. Si falla la propia, recuperar la estatal solo cuando reúna sus requisitos.
  Mantener separada la opción agraria. Comunicar incumplimientos en treinta días hábiles,
  salvo la regla específica de micromecenazgo.
- **04.** Arts. 37 y 37 bis. El apartado 1 permite al contribuyente optar por el 25 % de
  la aportación del caudal a fundación domiciliada, censada y con fin estratégico dentro
  del año posterior. Su tenor no repite la restricción de grupo del apartado 2. Publicar
  aparte lo no absorbido por cuota para el posible crédito. Tras deducciones estatales y
  autonómicas, deducir el 99 % del saldo en I–II o convivencia estable acreditada en el mismo
  domicilio los quince años inmediatamente anteriores. Por traslado asistencial necesario
  bastan diez de esos quince. Una coincidencia de títulos da una sola deducción.
- **07.** Arts. 39.5 y 41 bis. Por donación al receptor censado para proyecto elegible,
  reducir hasta 1.000 € sin sobrepasar base computable conjunta anual de 10.000 € por
  contribuyente. En especie valorar por art. 18 de la Ley 49/2002. Para base individual
  hasta 1.000 € permitir declaración única en enero siguiente con identificación y domicilio
  del donante, fecha e importe o documento auténtico del bien o usufructo y finalidad.
  Ante incumplimiento, comunicación y reintegro en enero del año siguiente al incumplimiento.
- **08.** Art. 41, 99 % en I–II o convivencia del 04. Exigir documento notarial salvo
  seguro con distinto contratante y beneficiario, o metálico transferido con autoliquidación
  en treinta días hábiles, justificante y documento privado. En dinero y art. 12 IP mantener
  justificación y manifestación documental del origen incluso en la vía privada.

## 7. Canarias · W8-CA

- **01, 08 y 14.** Arts. 19, 24 bis, 25 y 41. Pareja de hecho probada por cualquier medio
  admitido para materias autonómicas. Equiparar acogimiento permanente o preadoptivo a adopción
  en las reducciones sucesorias, multiplicador y art. 26 ter por remisión expresa. Para
  arts. 21–24 tomar derechos plenos, nudos u otros, descontar cargas y deudas, limitar al
  neto adquirido y a la participación matrimonial del causante con independencia de adjudicación.
  Resolver por porción una reducción por naturaleza respetando las compatibilidades expresas.
  Comparar la alternativa estatal acreditada que sea más favorable, incluso si falla la canaria.
  En sucesión son propias edad y patrimonio natural. En donación mejoran los arts. 26 y 26 bis,
  subsiste el art. 20.7 LISD y son propias las de los arts. 26 ter a quinquies.
  Con igualdad de importe preservar la alternativa acreditada con condiciones más favorables.
- **02–03.** Grupo I, 100 % de la base positiva hasta 138.650 € antes de los 10 años,
  92.150 € de 10 a 14, 57.650 € de 15 a 17 o 40.400 € de 18 a 20. En II, cónyuge
  40.400 €, hijos o adoptados 23.125 €, restantes 18.500 €. III recibe 9.300 €, IV cero.
  Aparte del parentesco, escoger entre discapacidad (72.000 € desde 33 %, 400.000 € desde
  65 %) y edad (125.000 € desde 75 años). `selected_personal_reduction` excluye parentesco.
  Seguro ordinario elegible al 100 % con máximo conjunto 23.150 € por sujeto. En colectivos
  atender al asegurado. Respetar opción acreditada por DT cuarta LISD. Terrorismo o misión
  cualificada sin tope ni parentesco.
- **04.** Arts. 22 y 22 bis, 99 % al cónyuge, descendientes o adoptados. Sin descendencia
  ni adoptados, 95 % a ascendientes, adoptantes o colaterales hasta tercero. Conservar cinco
  años salvo muerte. Empresa exenta en alguno de los dos ejercicios anteriores, valor neto
  afecto, actividad, dirección y control locales mantenidos. Admitir aportación a sociedad
  con participaciones exentas y presencia local. En participaciones excluir cotizadas e IIC,
  aplicar proporción del §2, prueba patrimonial de más de 90 días del año natural anterior,
  5 % individual o 20 % familiar hasta tercero y remuneración directiva de al menos 50 %.
- **05–06.** Art. 22 ter, menor entre 99 % del valor individual y 200.000 € multiplicados
  por la participación en la vivienda canaria. Admitir cónyuge, descendiente o adoptado y
  colateral mayor de 65 con dos años previos de convivencia. Incluir trastero y una plaza
  disponibles en el edificio o complejo y la última residencia previa al centro asistencial.
  Comprobar alternativa estatal de ascendientes. Arts. 23 y 23 bis, 97 % para cónyuge o
  descendencia en histórico protegido o finca rústica en espacio incluido. En los tres casos
  mantener cinco años salvo muerte y en los dos últimos admitir adquisición por Comunidad,
  Cabildo o Ayuntamiento canario.
- **07.** Art. 24, mismo bien o subrogación fehaciente, sucesiones a cónyuge o línea directa
  en diez años con presentación e ingreso efectivos. Comparar cuotas satisfechas con el
  porcentaje sobre valor remanente tras las demás reducciones. Por años naturales, aplicar
  50 % en el siguiente al anterior fallecimiento, 30 % con diferencia de años de dos a
  cuatro y 10 % desde cinco, dentro de la ventana decenal de fecha a fecha. En el mismo año
  natural conservar la vía de cuotas sin inventar un tramo. Probar 31 de diciembre y 1 de enero.
- **09 y 15.** Arts. 24 ter y 26 sexies, 99,9 % en sucesión I–III incluidos seguros
  acumulados, y en donación I–II con documento público salvo seguro gravado como donación.
  Rastrear en el trienio anterior la adquisición ya bonificada del mismo bien o derecho.
  La excepción exige adquisición sucesoria de ese bien en el plazo. No bloquear bienes
  distintos de la misma pareja. La DA segunda, líneas 1868–1896, exige adquisición anterior
  al 1-1-2023 en ambas modalidades.
- **10.** Arts. 26 y 26 bis, escritura, 65 años o incapacidad absoluta o gran invalidez,
  cinco años desde escritura salvo muerte. 95 % al cónyuge y descendencia o 50 % para otros
  con diez años de servicio y cinco de responsabilidad. En empresa, ejercicio personal,
  habitual y directo, rendimientos desde 50 % tras depurar art. 26.2.d y cese de actividad
  y rendimientos. Para participaciones aplicar los filtros patrimoniales y de capital del 04,
  exigir dirección efectiva del donante sin trasladar el umbral retributivo de sucesiones.
  En la vía laboral exigir además dirección y participación resultante superior al 50 %.
- **11.** Art. 26 ter, dinero de ascendiente a menor de 35 a la escritura con destino expreso
  a primera vivienda. Por bandas de discapacidad aplicar respectivamente 85, 90 o 95 % sobre
  base agregada de hasta 24.040, 25.242 o 26.444 €. Compra o inicio de obras en seis meses
  desde primera donación, construcción o rehabilitación sin interrupción imputable y terminada
  en dos años desde inicio. Excluir ampliación. Conservar cinco años desde compra o fin de obras.
- **12–13.** Art. 26 quáter, dinero de ascendientes a menores de 40 al formalizar, patrimonio
  hasta 300.000 €. 85 % de base conjunta hasta 100.000 € entre ascendientes. Solo entregas
  en los seis meses anteriores a inversión. Domicilios locales, actividad no patrimonial y
  ausencia de vinculación en compras. Última cifra de negocios hasta tres millones para empresa
  o un millón para negocio profesional. En participaciones aplicar el límite de empresa, al
  menos 50 % de capital y dirección, con las excepciones de economía social de la letra g).
  Mantener dirección cuando corresponda y bienes o subrogados equivalentes cinco años salvo
  muerte. Art. 26 quinquies, 95 % del exceso sujeto al ISD sobre el rendimiento del trabajo
  en aportación formalmente válida a patrimonio protegido.
- **16.** Art. 27, seis meses desde fallecimiento o firmeza, incluidos seguro y usufructo
  pendiente del fallecimiento aunque proceda de donación. Demás actos un mes. Complementaria
  en un mes desde el día siguiente al incumplimiento, con ingreso e intereses. Art. 27 bis,
  solicitud dentro de la primera reclamación, o plazo desde firmeza si existe reserva motivada
  por insuficiente fundamentación. Transmitente con notificación separada, un mes desde el
  día siguiente. Distinguir solicitud y reserva, esta última con notificación conjunta para
  suspender ingreso y plazos de reclamación.

## 8. Verificación y huellas

El fragmento sigue la plantilla de IP. La huella global une en `module_order` cada texto UTF-8
con su LF final y un LF adicional entre módulos. Para reproducir la comprobación en `nix develop`,
crear en un directorio temporal un enlace `src` al del repositorio y un fichero por módulo
con la línea `> Module`, los tres `> Using` de `Fiscal_types`, `Fiscal_math` e
`Isd_state_tariff_and_tax` y el bloque `catala-metadata` sin cambios. Establecer
`CATALA_STDLIB="$(dirname "$(command -v catala)")/../lib/catala/runtime"` y ejecutar allí
`catala typecheck -I src/core -I src/isd/2026` seguido del fichero. Repetir para el conjunto.
Las advertencias sobre entradas sin uso y salidas sin cuerpo corresponden a esta fase. Validar
`check_planner_fragments` añadiendo `docs/wave8_backlog` a `FRAGMENT_DIRS` solo en memoria
como en ADR 080 §7 y ejecutar `python3 scripts/collect_reports.py --strict` desde la raíz.

**SHA-256 del conjunto** `41dc33920dfc6dd320a29859529e3de762f16aba39ab076e6eaa5f0f5c4b46ee`

| Ticket | Artículos | Módulo | SHA-256 de la declaración |
|---|---|---|---|
| W8-AN-01 | 26 | `Isd_andalucia_relationship` | `d697ebd11319d2d3cb15ae568f4f8c059e70f280aff85ac07de21fdfd27e502c` |
| W8-AN-02 | 27, 28, 29 | `Isd_andalucia_inheritance_personal` | `190bce37a905b205eb2d55ac1f1183be4cbdde53465658adb5b25a26fd601e8c` |
| W8-AN-03 | 30, 31 | `Isd_andalucia_inheritance_business` | `d8d10fa740ef004d26d75bf281e6aa4696df3851801b9e500fdf9c0984799fe0` |
| W8-AN-04 | 32, 33 | `Isd_andalucia_donation_home` | `48e382cc07cccba983343120e183a1d70a24825d09fa7fa0fe1990aac63f2fce` |
| W8-AN-05 | 34 | `Isd_andalucia_donation_startup` | `58eedff732b320f4a854abdf74d9ecf6b9a5a5411978facbe0941a9f81cbf799` |
| W8-AN-06 | 35, 36 | `Isd_andalucia_donation_business` | `925663949e03b46b586905f9498cab7767d501d2adbfd5444e4938e29a79978a` |
| W8-AN-07 | 37, 38 | `Isd_andalucia_tariff` | `9d7476fb4ec8846b2a2c17c1e7452af2a3eada9c0ecccbee85c8f9f8f63612a2` |
| W8-AN-08 | 39 | `Isd_andalucia_inheritance_bonus` | `d6e310920c6f81af54b17c3ab0911fe29f0602aab0ff51130a147508380cce50` |
| W8-AN-09 | 40 | `Isd_andalucia_donation_bonus` | `74abd49be9f8eee7c2486997415a27af6c2338590ecd0ea9da29aefd67cf1ace` |
| W8-AS-01 | 24 | `Isd_asturias_relationship` | `334f51a464a55d9be6a5528710f580eeee11f89b7383abb7e465091d07965d9a` |
| W8-AS-02 | 17, 17 bis | `Isd_asturias_inheritance_personal` | `4a93b818e686f7b4985a7d0eba71e87b93f1a0da9476c7238761ef49a3b911a8` |
| W8-AS-03 | 18, 18 ter | `Isd_asturias_inheritance_business` | `b6bf91b9220e0513581d7b0ac40162f62e36356862f675964851dec2d23098d5` |
| W8-AS-04 | 18 bis | `Isd_asturias_inheritance_farm` | `5d9975d299de7c0f3fe71a1a6e9998fdc4f2a68e2c60a2a7b66d3bf6b0e8b223` |
| W8-AS-05 | 18 quáter | `Isd_asturias_inheritance_startup` | `a9a6f928373096a2c8bf2be2da6660b54e9d8852849417fa3873806887168979` |
| W8-AS-06 | 19, 19 ter | `Isd_asturias_donation_business` | `51bb1729193e996d9e1e16b95fd95839b9a8c6a3831ca226cb54b883729c953f` |
| W8-AS-07 | 19 bis | `Isd_asturias_donation_farm` | `4c229feec671064608e5359079edeaa8b72f650b8ed7ddd2b864ac09d87d511e` |
| W8-AS-08 | 19 quáter | `Isd_asturias_donation_startup` | `8b5fbf4a2f591fa7dd1de8cb1e10e7f7fcbed8ec9fb5463add1be0b6b207d653` |
| W8-AS-09 | 20 | `Isd_asturias_donation_home` | `533dab0037390c1c74340677f3f51de8c86cd0fc28b14bb20f50567333a799e0` |
| W8-AS-10 | 21, 22 | `Isd_asturias_tariff` | `ecbbf5342254a170b5725ea59e3096042b1461d3fd46d441336d8d2baae17998` |
| W8-AS-11 | 23 | `Isd_asturias_inheritance_bonus` | `d557b080f0a4b44c6aed908745e69ec6d46d6844bbbe4e8fe4ad3bd6b8f60bf1` |
| W8-CL-01 | 21, 22 | `Isd_castilla_y_leon_common` | `7afab4a20e9589bf7562d3a2ed5595e0cd2fce40664ddbc9495836e203555725` |
| W8-CL-02 | 14, 15 | `Isd_castilla_y_leon_inheritance_assets` | `5f6c9f3679c53ce33a6cc1bf62c3bbc85a772a2e687accbc93733bf38c66329d` |
| W8-CL-03 | 16, 17 | `Isd_castilla_y_leon_inheritance_business` | `5f993a26855dfbcefb24b98ed7553b3e68b0229d07695e39b95a07ffd8cc28da` |
| W8-CL-04 | 12, 13 | `Isd_castilla_y_leon_inheritance_base` | `433578ccafbb06ef0b9d46ead6aa2b36a0bffc7eb376bbba0e12636f02e16336` |
| W8-CL-05 | 17 bis | `Isd_castilla_y_leon_inheritance_bonus` | `0b37d1474d2ca156a0cb81ed20cd4ea8842a4144e735ef1da5c33e0d76e81eb2` |
| W8-CL-06 | 18, 18 bis | `Isd_castilla_y_leon_donation_protection` | `82c6b0f2b08479430ec51e8119838b0df9eee735d8f7b9398ed43c403df4516e` |
| W8-CL-07 | 19 | `Isd_castilla_y_leon_donation_home` | `1fd2a9d4866dffff0f70fde55a27ce8557cb8ed54a3cbf68ae9b21ebcf3d26e5` |
| W8-CL-08 | 20 | `Isd_castilla_y_leon_donation_business` | `da32f2cdc405073e1ebe3e86dddecdbc43fd3e7b9de6d31bdc3a38abba1b8a98` |
| W8-CL-09 | 20 bis | `Isd_castilla_y_leon_donation_bonus` | `1a5d0268d1d48d7cfc78c62157ebf221323168c3e08c7ef635463f49f8709fd0` |
| W8-LR-01 | 42 | `Isd_la_rioja_relationship` | `459c57e87ce8abae20ba370805c03110129705afcf507bf50ef6028d8b13a265` |
| W8-LR-02 | 35 | `Isd_la_rioja_inheritance_assets` | `d15f90a9ce2f3e9496a93a3544ddd6807c96cc746eac52a2e22580e26ef746b2` |
| W8-LR-03 | 34, 36 | `Isd_la_rioja_inheritance_base` | `ce68a40066fff5e0a3706d4f3fc340fb1175aa4ff8c3b71e935734ca8dc70291` |
| W8-LR-04 | 37, 37 bis | `Isd_la_rioja_inheritance_credit` | `c111978b04f73ec73862bfc1a0e25a999cfc3e4d75bada72ca3a5ee587f0fbb7` |
| W8-LR-05 | 39 | `Isd_la_rioja_donation_assets` | `786b3a0b60dde87eecb7290ca5903607fd1d5d61371fdafdaafd91cd499aa2ab` |
| W8-LR-06 | 38, 40 | `Isd_la_rioja_donation_choice` | `e1172c594fa27efaf37dc141e37f59a4ecbf7462bdc23e64e3f86ba239ae0ecc` |
| W8-LR-07 | 39, 41 bis | `Isd_la_rioja_micropatronage` | `ced1f5cdd2b6f6f8b2dfa7df206ed7cfe871a9752dd87c92d65ad4a8c9c5a6b5` |
| W8-LR-08 | 41 | `Isd_la_rioja_donation_credit` | `2c987cfaa7d1f6440b768e40522f9c2880f377ba9478387845360ef3b1e5e4de` |
| W8-CA-01 | 24 bis, 41 | `Isd_canarias_common` | `4a87c61ecf176506137ff0d1d23f509fe3aefd4e41c46c7ff1f57de8e833b527` |
| W8-CA-02 | 20, 20 bis, 20 ter | `Isd_canarias_inheritance_personal` | `1a10f2ddd1493f8b5ea397ae8e5eb57cf565cf091378cb7b6badccd12088a001` |
| W8-CA-03 | 21 | `Isd_canarias_insurance` | `e552d73f501c6aaf9e592c992ce5ae106f854a8e31de18daf55586a252fef28f` |
| W8-CA-04 | 22, 22 bis | `Isd_canarias_inheritance_business` | `8009b1b00dae2ff51a9cc12d8523346868439614a0b3618a36da8e406b7f247d` |
| W8-CA-05 | 22 ter | `Isd_canarias_inheritance_home` | `d5e6d868874cd18bd547fc82990c1feedb7eee2a5736b26af49dbc43858bb456` |
| W8-CA-06 | 23, 23 bis | `Isd_canarias_inheritance_heritage` | `157320f634ee60faa2dde8d8610e105c3af1bf2712571ab70aed4cfa190bfb70` |
| W8-CA-07 | 24 | `Isd_canarias_successive_transfers` | `345d4cd75351cee873fd5a76399b0d30844cd076db13faf8dae5a792dddf5724` |
| W8-CA-08 | 19 | `Isd_canarias_inheritance_base` | `b5e873390071f7643ab10bdb42b554b5d8020fa58b6be2320aeb4af11af53751` |
| W8-CA-09 | 24 ter | `Isd_canarias_inheritance_bonus` | `019ffbe7a3abbec85e8f628ee777e11ef8113a0e6d964fed0afda62cee22b412` |
| W8-CA-10 | 26, 26 bis | `Isd_canarias_donation_business` | `589f1846716f2f15860d81a430eab9437214ba7117f1aa130eabb02a7cf387f5` |
| W8-CA-11 | 26 ter | `Isd_canarias_donation_home` | `d7da01a42a6c9d5d72f3de7a5a7d810f889e5ce94547957f0c4b30e6c46266cb` |
| W8-CA-12 | 26 quáter | `Isd_canarias_donation_startup` | `e33ebedebd4102c45eb30fc0a6f4577c31ff2ed1d5f64305720256dd48018fa6` |
| W8-CA-13 | 26 quinquies | `Isd_canarias_donation_protected` | `27f1fb1b37e5c6890d53dc8e305b589296e1c56aa2d90bebe81b43ca8d947fa2` |
| W8-CA-14 | 25 | `Isd_canarias_donation_choice` | `8130fdb88d7254c444ddfb94a52cf95512ae4fd337f5712e5b47cadc7a7b67ab` |
| W8-CA-15 | 26 sexies | `Isd_canarias_donation_bonus` | `f63249cda0349835868da160ba166fd44c77409696ca75be8f44fb1d8bc1dd22` |
| W8-CA-16 | 27, 27 bis | `Isd_canarias_filing` | `5ed984974c251ff0243df11b7a18683fa0c3aff856adf2d2e12428a5840c5b94` |
