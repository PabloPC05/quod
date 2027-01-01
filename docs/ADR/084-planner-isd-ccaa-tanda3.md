# ADR 084 — ISD autonómico 2026, tanda 3 de la oleada 8

**Decisión del Legal Planner · 28 de diciembre de 2026 · Perfil de patrimonio familiar**

La [especificación congelada](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/wave8_backlog/isd_ccaa_tanda3.json) define 94 tickets para
herencias, seguros y donaciones. La unidad de liquidación es la adquisición de una persona.
Este acuerdo complementa los ADR [079](079-planner-sucesiones-itpajd-iivtnu.md) y
[080 §6](080-planner-ip-autonomico-y-forales-vi-ss.md). La tabla del §6 identifica cada módulo.
Las decisiones se refieren a las versiones del [manifiesto](../../sources/MANIFEST.json).
Los enlaces al BOE sirven para contrastar vigencia y remisiones. Solo se transcriben los bytes
fijados en los intervalos inclusivos de `source_lines`. Las claves adicionales a `articles`
son remisiones, sin atribuir al ticket la implementación íntegra de esos textos.

## 1. Composición, prueba y vigencia

1. **Seleccionar la norma.** El llamador acredita el punto de conexión, la competencia, la
   modalidad, el título y el devengo de cada adquisición antes de invocar el adaptador. No deducir
   el territorio de la ubicación de un activo destinado a un beneficio. Conservar la fecha de
   entrega, de contrato, de escritura y de muerte cuando difieran. La selección de la modalidad
   estatal precede a las equiparaciones autonómicas. Usar `Isd_state_tariff_and_tax.IsdRelationshipGroup`
   y los tipos comunes de `Fiscal_types`. Una asimilación limitada a una ventaja no cambia el grupo
   de otros cálculos. Las entradas con origen nulo son hechos probados, opciones o agregados del
   expediente. Un dato obligatorio desconocido impide la liquidación correspondiente.
2. **Formar la base.** W7-SUC-01 aporta la base individual de herencia. W5-ISD-03 aporta la
   de donación. Conservar su signo. W7-SUC-02 y W5-ISD-04 proporcionan la alternativa estatal.
   Evaluar esta última sin reducciones regionales para `state_comparator`. Contabilizar por concepto
   y porción el importe estatal subsistente en `retained_state_reductions`. Quitar de esa suma
   los conceptos ya devueltos completos por W8, incluidos los que reproducen la alternativa
   estatal. Una mejora sustituye a su análoga y una reducción propia consume el saldo disponible
   tras las estatales, salvo exclusión expresa. En donaciones contrastar la sustitución con
   `replaced_state_reduction_amount` de W5. No restar una mejora de una base ya reducida por ella.
3. **Agregar.** Evaluar cada regla de bienes por derecho, entidad o porción y sumar sus salidas
   `_exact` por concepto antes del cierre. Los límites personales, por línea y por historial se
   aplican una vez al conjunto correspondiente. Ejecutar cada elección admisible por separado.
   Conservar como resultado la elegida en plazo. La base liquidable es el máximo entre cero y la
   base imponible menos los conceptos compatibles. `state_difference` es la liquidable autonómica
   menos el comparador estatal. Las ventajas no aplicables valen cero. Rechazar elecciones
   simultáneas incompatibles. Usar `label` y `exception` para las especialidades legales.
4. **Acumular.** El art. 30 LISD agrupa donaciones, negocios equiparables y pactos en vida entre
   las mismas personas dentro de tres años. Para la sucesión del transmitente, incluir los actos
   anteriores con intervalo máximo de cuatro años. Sumar a la liquidable actual las liquidables
   anteriores admisibles y el incremento por pleno dominio que proceda. Una lista vacía y un
   incremento cero dan la base actual. No acumular dos veces un título ni deducir de nuevo
   impuestos anteriores salvo crédito expresamente previsto.
5. **Determinar la cuota.** Aragón y Extremadura pasan la base teórica a `IsdStateTariff` de
   W5-ISD-05 y su íntegra a `IsdMultiplierCoefficient`, con tablas estatales y el patrimonio y
   grupo procedentes. Contrastar íntegra, coeficiente, exceso y cuota. Baleares y Cataluña
   sustituyen esas tablas. Para las escalas usar `Fiscal_math.ScaleBracket` y contrastar cada
   cuota de arranque. Imputar la cuota teórica por la razón liquidable actual / teórica.
   Sin acumulación ni desmembración la cuota actual coincide con la calculada. Si la teórica
   es cero, la cuota es cero. Las ventajas en cuota se limitan al saldo disponible. Salvo
   especialidad territorial, aplicar primero bonificaciones estatales, luego autonómicas y
   después deducciones estatales. `net_tax` tiene suelo cero. `tax_payable` conserva la diferencia
   firmada después de pagos a cuenta para identificar un eventual exceso.
6. **Precisión y seguimiento.** Usar fracciones y `decimal` para productos, cocientes y sumas
   compuestas hasta la conversión final de cada magnitud legal (ADR 003 §3.d). Conservar las
   cuotas teóricas legales como tales. Nunca reutilizar una salida de presentación para encadenar
   productos. Una razón de afectación usa activos necesarios netos de deudas de la actividad
   sobre patrimonio neto, acotada a la porción transmitida. Repetir de abajo arriba por entidad.
   Ante denominador no positivo no generar importe proporcional. Contrastar cero y ambos lados
   de cada umbral, los céntimos adyacentes y la igualdad, fechas de fin de mes y día adyacente,
   listas vacías y unitarias, y cada clase estricta del ticket. Una obligación futura asumida y
   pendiente permite el resultado provisional. Al incumplir, recalcular sin la ventaja, exigir
   la diferencia e intereses acreditados y conservar el plazo de regularización específico.

### Cortes de versión en el ejercicio

El atributo `source_effective_date` identifica la instantánea completa. No cambia por sí mismo
el devengo de todos sus artículos. Para los tickets con `effective_from`, probar el día anterior,
el propio día y el siguiente. Con `version_applicable` falso se detiene la composición afectada.
El resultado de esa rama no representa una denegación del beneficio ni una cuota de cero euros.
El repositorio no fija en estas cuatro fuentes todas las redacciones anteriores del ejercicio.

| Devengos desde | Tickets | Motivo |
| --- | --- | --- |
| 23-05-2026 | CT-14 y CT-32 | Reforma agraria de la [Ley 5/2026, art. 16](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-15679) |
| 14-07-2026 | CT-13, CT-27 y CT-33 | Fincas forestales y derogación del 632-1.4 por la [Ley 11/2026](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-24007) |
| 05-08-2026 | EX-02, EX-08, EX-09 y EX-14 | Especial vinculación, vivienda, inversión y cuota por la [Ley 2/2026, DF segunda, apartados 17 a 22](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839) |

## 2. Aragón

[DL 1/2005](https://www.boe.es/buscar/act.php?id=BOA-d-2005-90006), capítulo III, DA primera y
DT primera. Los arts. 131-13 y 132-7 están derogados. La DT segunda se agota en 2013.

- **Título y presentación.** Para el pacto sucesorio de presente, conservar base, devengo y
  comparador sucesorios y seleccionar los beneficios de donaciones del art. 133-4.3. Exigir
  opción expresa en período voluntario cuando haya alternativa. A falta de opción aplicar
  la estatal solo en el supuesto sin condición posterior del 133-4.1. La afinidad subsiste tras
  la muerte del cónyuge de enlace salvo nuevas nupcias. Pareja inscrita en UE o EEE al menos
  cuatro años antes, requisitos vigentes y constancia civil si es preceptiva. Excluir línea
  recta y colaterales hasta segundo grado por sangre o adopción.
- **Fiducia.** Porción sin asignar al cierre del plazo, declaración informativa anual del
  administrador con copia de escritura e información de disposiciones. Cada ejecución exige
  autoliquidación. Sumar solo lo efectivamente adjudicado al mismo beneficiario y compartir el
  límite del 131-5. El administrador puede optar dentro de seis meses por liquidar con cargo
  a la herencia yacente. Al completarse la ejecución, atribuir caudales reales y practicar
  complementarias. Calcular el crédito de la DT primera en una segunda evaluación de AR-04,
  conocida la cuota imputable. Usar el menor de esa cuota y el pago provisional aún disponible
  por bienes coincidentes o subrogados. Excluir otra minoración legal y devolución solicitada
  u obtenida. No deducir el mismo anticipo como pago ordinario.
- **Reducciones sucesorias.** Calcular primero las personales, las mejoras y las opciones de
  activo. Para el 131-5 usar 500.000 € o 575.000 € con discapacidad de 33 % a menos de 65 %.
  Añadir al cónyuge 150.000 € por hijo menor conviviente del causante. Incluir hijos del cónyuge.
  En grados distintos repartir por línea a prorrata de liquidables previas. Aplicar el límite
  de acceso sin seguros. Para el saldo restar las demás reducciones computables, lo consumido
  en ejecuciones previas y las reducciones de 132-2 y 132-8 del mismo causante en cinco años.
  Acotar a base restante incluido el seguro y minorar la reducción en el 65 % de las bases de
  132-6 del mismo causante en esa ventana, con suelo cero.
- **Empresa.** La opción autonómica excluye el 20.2.c o el 20.6 estatal en el activo afectado.
  Diferenciar exención en uno de los dos ejercicios anteriores del negocio y exención en el
  devengo para participaciones. En estas últimas el grupo local llega a cuarto grado. Aplicar
  la regla de la tesorería y activos financieros hasta el beneficio operativo retenido del
  ejercicio y diez anteriores. Solo asimilar dividendos si los ingresos económicos alcanzan el
  90 % y mantener sin reparto cinco años. En terceros, controlar los tres períodos previos y
  plantilla equivalente mantenida cinco años. Reestructuraciones y transmisiones admitidas
  conservan el plazo inicial. En creación, el empleo es de persona distinta y la inversión
  efectiva debe realizarse en dieciocho meses.
- **Remisión del 131-7.1.h.** Bloquear la combinación con 131-5. El texto fijado, línea 1207,
  llama bonificación al 131-8, que hoy regula una reducción. El 131-10 contiene una bonificación.
  Conservar ambas señales en AR-09. Si se pretende combinar creación con cualquiera de estas
  ventajas de vivienda, emitir `cross_reference_review` y separar las simulaciones, sin cerrar
  una suma automática ni sustituir el numeral en la fuente. En una herencia ordinaria el 65 %
  del 131-10 afecta solo a la cuota atribuible al valor neto de vivienda dentro de la liquidable.
- **Donaciones.** Los topes de 100.000 € y 300.000 € consumen todas las reducciones por
  donaciones en cinco años, cualquiera que sea el donante. Si coinciden, reflejar el orden
  elegido y descontar lo ya aplicado en la misma operación. Admitir al nieto por premoriencia
  del progenitor hijo del donante. Vivienda aragonesa conforme a la definición estatal de
  31-12-2012, incluida reposición acreditada por vulnerabilidad tras dación o ejecución.
  El umbral del 132-6 suma todas las donaciones recibidas en cinco años con la actual. El
  132-9 tiene exigencia propia de presentación en período voluntario.
- **Plazos.** Art. 133-1 desde el día siguiente, seis meses por muerte o usufructo pendiente
  de muerte y un mes para donación. Trasladar al primer hábil. Solicitud de prórroga sucesoria
  dentro de seis meses del devengo. En el 133-3 el mes se cuenta desde el día siguiente al
  incumplimiento. En 131-7, 132-4 y 132-5 se cuenta desde el propio incumplimiento.

## 3. Extremadura

[DL 1/2018](https://www.boe.es/buscar/act.php?id=BOE-A-2018-8159), arts. 16 a 35, con
remisiones a 11 quinquies, 52, 69 y 70. El art. 26 está derogado.

- **Equiparación.** Excluir separación legal o de hecho. Admitir la prueba específica del
  31, incluido documento público constitutivo. La vinculación especial fuera de I y II
  requiere supuesto del 20 ter y registro o solicitud eficaz sujeta a comprobación. Extender
  beneficios autonómicos sucesorios, incluidos seguros, sin cambiar el multiplicador estatal
  ni las donaciones. En discapacidad usar el porcentaje exacto porque hay corte adicional
  en 50 %. La mejora personal sustituye al parentesco estatal y la de discapacidad se añade.
- **Empresa y explotación.** Aplicar el 99 % al adjudicatario en su porción y comprobar
  permanencia y domicilio durante cinco años. En participaciones distinguir el grupo del
  transmitente del grupo por consanguinidad para el control resultante. En 19 bis mantener
  domicilio fiscal y social, en 27 el fiscal. El 32 prohíbe acumular por naturaleza sobre la
  misma porción, excluye entre sí 25 y 28 y sus análogas estatales y exige preservar valor.
  El 28 mejora los arts. 9, 10, 11 y 20.2 de la Ley 19/1995 y excluye la bonificación del 30.
- **Vivienda.** Último IRPF con plazo de declaración concluido al devengo, suma general y
  ahorro de hasta 30.000 € individual o 55.000 € conjunta. Patrimonio hasta 402.678,11 €.
  En dinero acreditar entrega bancaria y finalidad, elevar a público al superar 10.000 €
  entre las mismas personas en tres años y comprar en seis meses desde la primera entrega.
  Excluir regalos posteriores a la compra. Admitir mitad indivisa del 21.1.f. En 22 y 23
  exigir pleno dominio sin reserva, destino y compromiso en escritura. Rectificación dentro
  de un mes del devengo en 21 o del otorgamiento inicial en 22 y 23. Para solar, obra en
  cuatro años y cédula o licencia. Controlar cinco años desde adquisición, donación u
  obtención del documento de ocupación según la vía.
- **Otros destinos.** En 24 acumular aportaciones de todos los colaterales habilitados para
  la base máxima, con escritura si la propia donación supera 10.000 €. En 29 computar el año
  por donante y excluir patrocinio por cónyuge, pareja o línea directa del deportista.
- **Cuota.** En 30 separar base imponible documental de base liquidable para los tramos.
  Con tipo medio usar el valor íntegro del 30.3. Asignar a la operación actual las longitudes
  que ocupa en cada tramo después de las transmisiones acumulables. Ponderar el 99 % y el
  50 % por esas longitudes sobre la magnitud actual, sin ventaja por encima del segundo corte.
  Desplazar ambos cortes en 150.000 € por discapacidad. La excepción de seguro afecta al
  documento público. En metálico y fondos exigir además medio bancario, justificante, origen
  documentado y declaración en el mes desde entrega. En sucesiones la afectación a pymes
  es destino de la cuota a ingresar y conserva la deuda.
- **Control documental.** Para el 52 contar pagos bancarios y la salvedad de arras entre
  particulares hasta 3.000 €. Plazos de seis meses o un mes desde sucesión o contrato sujetos
  al calendario aplicable. La opción con requisitos futuros debe figurar en la autoliquidación
  en plazo, incluida prórroga concedida. Regularización en un mes. La tasación contradictoria
  puede suspender el ingreso. Comprobar por cuenta el año natural anterior al fallecimiento.

## 4. Illes Balears

[DL 1/2014](https://www.boe.es/buscar/act.php?id=BOE-A-2014-6925), arts. 20 a 60. El art. 38
está derogado. Conservar separadas ambas cadenas incluso cuando las escalas coinciden.

- **Derecho civil.** Aplicar la sección del 56 solo con derecho civil balear y competencia
  autonómica. Pactos de Mallorca y Menorca y de Eivissa y Formentera como títulos sucesorios.
  Distinguir distribución y fiducia del 58. Pareja con requisitos de Ley 18/2001 e inscripción
  balear o pública análoga, incluidos otros Estados. Extender también coeficientes y derechos
  del supérstite. La presentación conjunta no fusiona los límites individuales.
- **Sucesiones.** Las propias enumeradas en 20.2 son 28, 28 bis, 28 ter y 32. Calcular 32 bis
  por vehículo según su clasificación. Conservar por separado el seguro ordinario, la exclusión
  por derecho a DT cuarta y los supuestos sin límite. En vivienda, separar valor del usufructo,
  nuda propiedad y consolidación. Calcular el tipo medio con pleno dominio y mantener a salvo
  el ajuar. En las transmisiones consecutivas descontar únicamente el tributo efectivamente
  satisfecho por los mismos bienes o sustitutos de igual valor.
- **Donaciones.** El 43 es alternativa con empleo al 41 o 42 y conserva los requisitos del
  44. En 45 a 45 ter se dona dinero con destino expreso en escritura. Contrastar la distinta
  base máxima y porcentaje de los paralelos sucesorios. El 45 quater figura en la sección de
  donaciones y alcanza el exceso gratuito de adjudicación en partición hereditaria pactada,
  incluida la procedente de pacto sucesorio. Separar el exceso indivisible no compensable de
  la porción sucesoria ordinaria. En 47 bis no importar los ascendientes ni el plazo para
  alcanzar rentas del 32. El 48 excluye 49 y 50. En 50 acumular donaciones de cualquier
  ascendiente para una misma adquisición. El valor real o declarado superior de 270.151,20 €
  es umbral de acceso en 48 y 50, frente al tope individual del 23. La discapacidad y familia
  cualificada dispensan solo del carácter de primera vivienda.
- **Tarifa y coeficiente.** En 33 aplicar escala especial a I y II. El 51 conserva la general.
  En ambas matrices de patrimonio cerrar por arriba en 400.000, 2.000.000 y 4.000.000 €.
  En III separar colaterales por afinidad de los consanguíneos y de ascendientes o descendientes
  por afinidad. Para cada salto restar el exceso positivo de diferencia entre cuotas corregidas
  contiguas sobre el exceso patrimonial del tramo. No intercambiar coeficientes de 34 y 52.
  En sucesión con causahabientes desconocidos usar provisionalmente el máximo de IV.
- **De corregida a ingreso.** Aplicar bonificaciones estatales primero. Calcular 36 y 36 bis
  sobre corregida, limitadas al saldo. I y II al 100 %. Para el 60 % del III comprobar grado,
  sangre y concurrencia con descendientes o adoptados, con excepción de desheredación. Resto
  de III al 35 %. En 53 bis la referencia es la íntegra atribuible al exceso sobre la pensión
  vitalicia, con conservación diez años. Calcular después deducciones estatales. En 54 usar
  como cuota líquida de partida el saldo previo a la propia deducción. En III no trasladar
  la condición de concurrencia sucesoria. Si falla la escritura inmobiliaria, solo I y II
  pueden descontar la diferencia positiva entre ese saldo y el 7 % de la liquidable. Para
  fondos, la falta de prueba y de escritura con origen impide también la alternativa.
  Restar anticipos al final, incluidas las liquidaciones parciales en 39.
- **Documentos.** Comprobar cada inmueble y reunir todos los resultados mediante conjunción,
  verdadera sin inmuebles. El valor escriturado admite hasta referencia certificable por 1,20
  o mercado en su defecto. Conservar obligación de autoliquidar aun con saldo cero. En 88,
  grupos I y II aportan el título de la letra b. Para los demás revisar defunción, últimas
  voluntades, título, seguros, cargas, edad, saldos y movimientos bancarios. En 89 justificar
  el 48. En 90 rigen seis meses por fallecimiento y consolidación por muerte, y en los demás
  casos un mes, con diez días naturales adicionales si presentación y pago son telemáticos,
  salvo modificación reglamentaria.

## 5. Cataluña

[Libro sexto, título III](https://www.boe.es/buscar/act.php?id=BOE-A-2024-6951). Usar solo
`CCAA_CATALUNA_PRE2027_A`, commit `0d3f84b709448974634633c784ea17641536c6e6`. No hay nota con
efectos en 2027 dentro de las líneas 525–1513. El cambio del 684-2 y el calendario de otros
tributos quedan excluidos. El cuerpo del 632-28 de las líneas 1313–1333 se repite idéntico
en 1341–1361. Usar la primera aparición una vez y omitir las anotaciones editoriales.

- **Personas.** Los arts. 634-4 y 634-5 rigen las dos modalidades desde CT-01. Aplicar
  equiparaciones por pareja acreditada, hijos del otro miembro y acogimiento legal actual o
  anterior, con dirección correcta del vínculo. La convivencia de ayuda mutua exige dos años
  por escritura anticipada o acta de notoriedad. Solo asimila al resto de descendientes en
  las subsecciones primera y sexta de sucesiones y en el coeficiente. No habilita por sí
  misma la bonificación del 633-4.2. La edad de 75 años y la discapacidad son alternativas.
  En seguro, elegir entre DT cuarta y límite único de 25.000 €.
- **Porciones.** Para el 631-1 separar las mejoras de las reducciones propias por edad,
  participación laboral, explotación agraria y patrimonio natural. En subsecciones tercera a
  décima restar cargas específicas, aplicar participación del causante en la comunidad conyugal
  y no prorratear deudas o gastos generales. Registrar cada porción y bloquear doble reducción
  o ventaja vinculada a su naturaleza. El 631-29 conserva la comparación más favorable entre
  cuotas previas y escala temporal del 50, 30 o 10 % sobre remanente, con tributación efectiva
  y subrogación probada. Respetar el año natural siguiente y los cortes de cinco y diez años.
- **Actividad y participaciones.** Para el 631-12 calcular por día los valores y activos
  no afectos una vez depurados. Excluir las participaciones de dirección con medios y al
  menos 5 % de voto, las demás categorías del apartado 3 y los beneficios admisibles del año
  y diez anteriores. Patrimonial si durante más de noventa días del año natural anterior se
  supera la mitad en alguna de las dos pruebas. Distinguir el 50 % inclusivo de remuneración
  del capital estrictamente superior al 50 % exigido al trabajador tras recibir participaciones.
  El umbral laboral de más del 25 % se circunscribe a 631-16. En 632-7 comprobar durante
  cinco años también las letras b, c y d del 632-6.1. En dinero para empresa acumular por
  adquirente dentro de seis meses, incluso con varios ascendientes. Los máximos de 632-11
  limitan el resultado del 95 %.
- **Vivienda.** En sucesiones aplicar al 95 % del valor individual el tope mayor entre
  180.000 € y 500.000 € por la participación. Tener en cuenta trastero y hasta dos plazas,
  mudanza dentro de diez años a domicilio ajeno o estancia residencial sin aquel plazo.
  Mantener cinco años o subrogar en seis meses. En 632-20 y 632-25 acumular dinero, vivienda
  y terreno. Restar mínimos personal y familiar de la última declaración presentada para el
  corte de 36.000 €. Escritura finalista, en dinero dentro de un mes de entrega, y compra
  en seis meses desde la primera donación. Construcción en tres años, ocupación en doce meses
  y residencia por tres años salvo cambio forzoso. El 632-26 remite a letras a a d del
  632-21.2. No importar la edad máxima de 36 años a la vía por violencia machista. Devolver
  la diferencia e intereses en un mes desde el día siguiente al incumplimiento.
- **Fincas y mantenimiento.** En forestales computar uso residencial no turístico solo con
  superficie ordenada superior a la mitad. Separar los diez años de permanencia forestal o
  natural de los cinco de patrimonio cultural. En agricultura, comprobar el 50 % de renta
  conjunta, 25 % directa sin agroturismo y media unidad de trabajo. Admitir acreditación en
  dos años, edad de hasta 40 años, responsabilidad y 150 horas para el 99 %. En explotación
  societaria exigir objeto cualificado y más del 50 % de capital profesional incluyendo al
  adquirente. Excluir las alternativas de negocio y participaciones indicadas en 631-23.4
  y 632-28.4.
- **Remisiones agrarias.** El 632-29.1 arranca en la donación. Para participaciones el
  apartado 2 expresa muerte del causante. Conservar el hito literal como fecha opcional, sin
  anticiparlo a la donación. Sin ese hito o sin transcurso del plazo, devolver
  `retention_pending` y mantener seguimiento provisional. La remisión del apartado 3 al
  631-28 no contiene una definición profesional. Para identificar al agricultor usar la
  definición expresa del 632-28.1 del mismo beneficio y mantener su condición cinco años.
  El 632-29.4 fija regularización en un mes desde el día siguiente. No extender a este caso
  las salvedades de 632-19 para las subsecciones primera a sexta.
- **Donaciones y documentación.** Aplicar las mejoras empresariales y culturales y las
  propias del 632-1. No reconstruir la prohibición general derogada del apartado 4. En
  aportaciones protegidas separar el exceso sujeto a ISD. En 632-24 exigir entidad operativa,
  registro, cuentas cuando proceda y documento bilateral en un mes con partes, fines, objeto,
  destino y reversión en su caso. Justificar pago directo al acreedor o transferencia nominativa
  aplicada en seis meses ampliables por otros seis. El desvío pierde toda la reducción. Una
  devolución pactada y probada permite solicitar rectificación. En ambas modalidades adjuntar
  justificantes de cada reducción. Los arts. 682-1 a 682-4 distinguen envío notarial previo,
  declaración incompleta, requerimiento y denegación por falta de subsanación.
- **Cuota.** Los cortes de 633-1 y 633-2 son superiores acumulados. Usar sus diferencias
  como anchuras. Escala reducida solo para donación de I o II con sentencia o escritura válida.
  Si el otorgamiento no es constitutivo, un mes desde entrega o celebración del negocio
  equiparado. Excluir el art. 12.e RISD. Aplicar 633-3 por grupo y patrimonio, sin importar
  el corrector balear. En sucesiones, el 99 % del cónyuge y el de familiares del apartado
  1 bis con muerte por violencia machista acreditada preceden a la ponderación. Para el resto
  de I y II sumar las porciones de **base imponible** por su marginal y dividir por la misma
  base, teórica si hay desmembración. No encadenar los porcentajes medios impresos. En puntos
  porcentuales conservar centésima con tercera cifra de 0 a 5 y elevar con 6 a 9. Convertir
  después a fracción. Sin base positiva no dividir. Excluyen la ponderada las opciones por
  subsecciones tercera a décima salvo vivienda, Ley 19/1995 y demás ventajas voluntarias del
  apartado 4.c. Prevalece la última opción en plazo, sin rehabilitación por comprobación ni
  incumplimiento posterior.

## 6. Congelación y comprobación

Cada bloque termina en LF. La huella conjunta usa los bloques UTF-8 en `module_order` unidos
por un LF adicional. En `nix develop`, preparar un directorio temporal `D` con
`clerk start --build-dir="$D/build"` y exportar `CATALA_STDLIB="$D/build/libcatala"`.
Para cada módulo escribir en ese directorio la cabecera de módulo, los tres `Using` indicados
en `planner_freeze.rule` y el bloque de metadatos exacto. Ejecutar los comandos de los informes
y repetir para el agregado. El compilador advierte de entradas sin uso y salidas sin definición
en declaraciones aisladas. Son contratos pendientes de implementación.

Verificar también los cinco ficheros fuente, las huellas individuales y conjunta, las rutas,
la unicidad de identificadores, las referencias de entrada con sus tipos y los rangos de
artículos. Para comprobar el esquema usar la comprobación directa del ADR 080 §7 con
`docs/wave8_backlog` añadido solo al proceso de validación. El descubrimiento permanente de W8
corresponde al Integrador. Los informes acreditan revisión de fronteras y clases de la
especificación. Quedan pendientes los casos ejecutables independientes de Coder y Oracle,
el cruce ciego, la auditoría y el contraste oficial al céntimo.

**SHA-256 conjunto** `2d67dbc37b6b5c275c6ff839c94a577e37dee4deba88ddc1eeb88e1fb3bb750a`

### Aragón · 18 tickets

| Ticket | Módulo | Artículos | SHA-256 de la declaración |
| --- | --- | --- | --- |
| W8-AR-01 | `Isd_aragon_election` | 133-4 | `6913355dba680793e7d7326fbbb38f3db8787b33e567e5f5be5811e8d19281a7` |
| W8-AR-02 | `Isd_aragon_filing` | 133-1, 133-5 | `9f432ab3c76ad123982513a6da919d310fe4693bf3f04200c9e7af78caa7ed8d` |
| W8-AR-03 | `Isd_aragon_breach` | 133-3 | `76153fb06fc2e1994d110bc04f269a2e9c8f5e9fb6f189945c37f40c1e9a5f00` |
| W8-AR-04 | `Isd_aragon_fiduciary` | 133-2 | `a289ec90b25e29df9819f06c976ae533da62188868e8968acf48e353c1351a53` |
| W8-AR-05 | `Isd_aragon_inheritance_personal` | 131-1, 131-2, 131-11 | `481e151e06c55c0ce7f9533d9fa2df0c3afa51c50fdce12d1f5bf46af9f8e33a` |
| W8-AR-06 | `Isd_aragon_inheritance_siblings` | 131-9 | `be7c5d1149843faaf948f5403f7c04992ade92fba7b37cb0d50f32b2306d0f0f` |
| W8-AR-07 | `Isd_aragon_share_assets` | 131-4 | `8e66f05285227da39665ae7291723f2126ef4166d6367427fd208e9b0cf62940` |
| W8-AR-08 | `Isd_aragon_inheritance_business` | 131-3, 131-4, 131-6 | `e844778fa869ac66503f153244ac18fbeb7b668a500193c09945deb5b39c1333` |
| W8-AR-09 | `Isd_aragon_inheritance_startup` | 131-7 | `70da53fecb1309f125fe20e9f201d89f954b883804b6ea96d99c07430c928ff2` |
| W8-AR-10 | `Isd_aragon_inheritance_home` | 131-8 | `8cb76bdfd5e3165b20ce9f765d6b09cb75665e641121e21d9a78f95717a5a989` |
| W8-AR-11 | `Isd_aragon_inheritance_family` | 131-5 | `0585bfb0ba01dc52874678241cabc4824ac51f5a149338210071616bc8c13416` |
| W8-AR-12 | `Isd_aragon_inheritance_base` | 131-5 | `8ab845d11581648b3b35cb50fab01a6f100e9767fa4b39fd58e4f4a188d28765` |
| W8-AR-13 | `Isd_aragon_inheritance_tax` | 131-10, 131-12 | `9984163b91fe2cf62471ec54d097cf81ce178f86237049a204673893cf22b4fa` |
| W8-AR-14 | `Isd_aragon_donation_business` | 132-1, 132-3, 132-4 | `258ab45cb1b3d3e03ad6d4646d9e7cd0fce3416598920ce430d7eb3eb832c59b` |
| W8-AR-15 | `Isd_aragon_donation_startup` | 132-5 | `1f0905cb6975c0543385dbc42657a1562e74c6e492b573b8593eb7321c2acf17` |
| W8-AR-16 | `Isd_aragon_donation_family` | 132-2, 132-8 | `5f3deef45c8fb48b75fc077c292cde26150dce73ef5a1bcee56428899396cea8` |
| W8-AR-17 | `Isd_aragon_donation_base` | 132-2 | `797bdc8004e14ce7732aa04271c559bdfaf41fc6229ee5c4892c53fddc7c104c` |
| W8-AR-18 | `Isd_aragon_donation_tax` | 132-6, 132-9 | `6a38c78180519d6db3b45f09370dc69675ace15807ecede5013721a22005032f` |

### Extremadura · 14 tickets

| Ticket | Módulo | Artículos | SHA-256 de la declaración |
| --- | --- | --- | --- |
| W8-EX-01 | `Isd_extremadura_common_rules` | 31 | `5d87f5883b507815510847b244929440d1393f7ef0334d90f1fc1a9d7f3cb495` |
| W8-EX-02 | `Isd_extremadura_special_relationship` | 20 bis, 20 ter, 20 quater | `2056cf44bd3aea9cb5ed8f63a605cb6698bc2a5a1776c0a287fdb70c11fb5924` |
| W8-EX-03 | `Isd_extremadura_filing` | 34, 35 | `387da32463665287c5dea96bd0a9003b0516ff85f885abe0611832f2b9f46c62` |
| W8-EX-04 | `Isd_extremadura_inheritance_personal` | 16, 17, 18 | `419407a45bbb1aaa03e5ccd25314a9be387863b209c528babb2bc1fe4a628e2b` |
| W8-EX-05 | `Isd_extremadura_inheritance_business` | 19, 19 bis | `21d686734e0058da915cdc06f440b2be7b87d3aa6d602ef7c3fef8357241345c` |
| W8-EX-06 | `Isd_extremadura_inheritance_base` | 16 | `d8255b0e57ba8dc8672b0c12e8507f63e4fae7df9a888896dba0d8b1e0026d5e` |
| W8-EX-07 | `Isd_extremadura_inheritance_tax` | 20, 33 | `7dac0f7e16f9c4305a30d25708ce659b814d1e22441b197f4c904a323b92abd8` |
| W8-EX-08 | `Isd_extremadura_donation_home` | 21, 22, 23 | `39244836bfab504c9825157cc58cdd9cb7e30b2a66f0e094baac9905e5cee13c` |
| W8-EX-09 | `Isd_extremadura_donation_investment` | 24 | `a1500d422d741b04ab149f5841a571f782b3bf2a04fead314f977de41d90f595` |
| W8-EX-10 | `Isd_extremadura_donation_business` | 25, 27 | `45094dfc32e3cf6a86a299f3de23d7b3ed30db80ef927baed5ee125b3fe6b0f4` |
| W8-EX-11 | `Isd_extremadura_donation_farm` | 28, 32 | `73bbbdaabed8670254f2fb7e8f64fb306df374737831023a174fee6564719350` |
| W8-EX-12 | `Isd_extremadura_donation_sponsorship` | 29 | `8bfafb2e0a3ae42a79e10ed4d7af5a03dcf76d58e8f75e8febb29bdaa3877c10` |
| W8-EX-13 | `Isd_extremadura_donation_base` | 32 | `463e096cd58336c350aa4271e43db6f637bc7b9cd508c8ca67269134723208cd` |
| W8-EX-14 | `Isd_extremadura_donation_tax` | 30 | `9d5b1c3d9fa6bfcf4a76317257e1d923342001493b76af14b99635e14a4396a1` |

### Illes Balears · 27 tickets

| Ticket | Módulo | Artículos | SHA-256 de la declaración |
| --- | --- | --- | --- |
| W8-IB-01 | `Isd_illes_balears_succession_titles` | 56, 57, 59 | `456ec4ff8d6ee4228e0dac06df06b8ec7c8918d360c42e46d4fbf8cfdc04da4b` |
| W8-IB-02 | `Isd_illes_balears_fiduciary` | 58 | `a94090d1103c6ec2d2b134181a9278298f138032b10a88c9b2dcd68fc3a9743c` |
| W8-IB-03 | `Isd_illes_balears_partnership` | 60 | `2ec397e9d9112c697227eaa835180db336418a8d5bafebf7b00bd4e3d1655b4a` |
| W8-IB-04 | `Isd_illes_balears_inheritance_personal` | 21, 22 | `91f93fc4b1af7361af6a12cf4d95ade8a66c4d6ac726076dfb68a6372e3ac535` |
| W8-IB-05 | `Isd_illes_balears_inheritance_home` | 23, 24 | `268a07f1c6ee8e0464d8e53488e3cb4ab76ed7b02dad8c4543d1131d4c5a6ab1` |
| W8-IB-06 | `Isd_illes_balears_inheritance_business` | 25, 26, 27 | `21a871ed5264ba1f17a0040fab390d2117049f8451845c2eb8b6a13575d85e70` |
| W8-IB-07 | `Isd_illes_balears_inheritance_startup` | 28, 28 bis, 28 ter | `1837543c2f49e449031df6c89c279d52093a7b462930e3896aec4cad898e66f4` |
| W8-IB-08 | `Isd_illes_balears_inheritance_heritage` | 29, 30 | `1244ae8b64f2e3ef6703875964826d0b15b2fd1b2ae0d3ee6dfefcc6ea8cbb4b` |
| W8-IB-09 | `Isd_illes_balears_inheritance_repeat` | 31 | `59f3ab0e39fbd8734c39d6cf32f8d7de8976804a57918e2ce47e96b56c39b1e3` |
| W8-IB-10 | `Isd_illes_balears_inheritance_farm` | 32 | `bebbe016401d45c2fc69b547b1e69352f806a9cbd537cd426c508529659d840e` |
| W8-IB-11 | `Isd_illes_balears_inheritance_vehicle` | 32 bis | `85af43fba7f17b0411cbbc95d1fb2f1f4ccc17c86389a66c2431ae5cfcb8a629` |
| W8-IB-12 | `Isd_illes_balears_inheritance_base` | 20 | `e3f8ae3cd536b15857675441b5b7ab6a278a1e8f50faa9f87a6c6e61803d8eb0` |
| W8-IB-13 | `Isd_illes_balears_inheritance_tariff` | 33, 34 | `5c679edbf69a266f3c2308ab96c4b6d9e276a9b41b67b0eba39bbd4a554694b8` |
| W8-IB-14 | `Isd_illes_balears_property_deed` | 36, 36 bis, 54 | `ad6e41521016747774afbc0e51a195a5c39927b924df7d16bd0730448e5fccdb` |
| W8-IB-15 | `Isd_illes_balears_inheritance_bonus` | 35, 36, 36 bis | `76366e5399f91d24be713499485033a9dd4f9c75592dd1561099f395e6979129` |
| W8-IB-16 | `Isd_illes_balears_inheritance_tax` | 37, 39 | `12704b892c251fd862dc2e14abacad0535f69461c3ad18f41fe1ca9d1d2443e1` |
| W8-IB-17 | `Isd_illes_balears_donation_retention` | 44 | `7dd7116275e895201c0a3b960b01fd5cca50f48b02d6d9b0d9285064a4286e95` |
| W8-IB-18 | `Isd_illes_balears_donation_business` | 41, 42, 43 | `8d89a7f5c16b255e33aa29641ecba7970d8998845e8bfeb969b801d558d0a853` |
| W8-IB-19 | `Isd_illes_balears_donation_startup` | 45, 45 bis, 45 ter | `d006dfbed8f2092c6162ef4dbe239a8f31eaf7e1a28691ddb611ce2cc0eda658` |
| W8-IB-20 | `Isd_illes_balears_donation_partition` | 45 quater | `28f8087ce939e8ce89de29943e7ba471e6bf030924105bb720a38a01eb883473` |
| W8-IB-21 | `Isd_illes_balears_donation_heritage` | 46, 47 | `83f80e3c8351415947b7244e010f5533e9f46e72696811259f5a3582406a979a` |
| W8-IB-22 | `Isd_illes_balears_donation_farm` | 47 bis | `9fa7894d036ee035d3369e317e4b560b5cbdb9fe237bdc85dde2efcbfa7d4bad` |
| W8-IB-23 | `Isd_illes_balears_donation_home` | 48, 49, 50 | `22ef5f23b10e334f46a04abd7655fddce88ddac865afb0837f79d892a43aca97` |
| W8-IB-24 | `Isd_illes_balears_donation_base` | 40 | `786973ed1ae020aa9364a7b381ce8524748a3f3913d514b29f2bcf2d0aa598d0` |
| W8-IB-25 | `Isd_illes_balears_donation_tariff` | 51, 52 | `0b2f03fde594721b4428cde159eda4df173bf5386b513ec8008aeaf5dd47cef5` |
| W8-IB-26 | `Isd_illes_balears_donation_bonus` | 53, 53 bis | `6994cd3c349274e4786bc410bf0ba597afa3bb1a727a520296391e8238da1f6b` |
| W8-IB-27 | `Isd_illes_balears_donation_tax` | 53 ter, 54, 55 | `5d60c7944ca68c25e419772a8c6d7792ecc14f87c3a6875e59db9b32a6d73000` |

### Cataluña · 35 tickets

| Ticket | Módulo | Artículos | SHA-256 de la declaración |
| --- | --- | --- | --- |
| W8-CT-01 | `Isd_cataluna_kinship` | 634-1, 634-2, 634-3 | `e376b6e0cd88206534ca56065463ece42585fdbf3c44bdcc7b0ab1ec93dbf875` |
| W8-CT-02 | `Isd_cataluna_mutual_support` | 631-34 | `da859b13d2aea25c16884e5cae1368b289e5d5613bebdb8c6065ef7f0989bb14` |
| W8-CT-03 | `Isd_cataluna_inheritance_asset_base` | 631-30, 631-31, 631-32 | `9b148a6a7a4861a38cae899534d329fa999244ee859b6764b039ef45b62553a7` |
| W8-CT-04 | `Isd_cataluna_inheritance_maintenance` | 631-33 | `eec7a0f9e8e7e69c3e462da1c13ad522ba6f4214954ab29392aabc51ff92c8d0` |
| W8-CT-05 | `Isd_cataluna_inheritance_personal` | 631-2, 631-3, 631-4 | `fc893717cee697cbb693fa49296d6a8ffe1fef811feb5bb1ace7b7fdd38fa645` |
| W8-CT-06 | `Isd_cataluna_inheritance_insurance` | 631-5 | `1ecbaefb78c38c6ae1c772859417228283e1a50c1aa7594da8a1598bde52d835` |
| W8-CT-07 | `Isd_cataluna_business_assets` | 631-7, 631-8, 631-13 | `b2a3f457eb76a5ba0d1809f9d82112679c63f6d6896449d447ab863873be5628` |
| W8-CT-08 | `Isd_cataluna_inheritance_business` | 631-6, 631-9 | `7889ded97c8ca0f4605fa47c6ccb74bdf3ce67328cab83cf0ae0387517830727` |
| W8-CT-09 | `Isd_cataluna_investment_company` | 631-12 | `c6003ae6b8f6a32598987080fb35e00b25ed6fe162db199b1ac0076edc45150f` |
| W8-CT-10 | `Isd_cataluna_inheritance_shares` | 631-10, 631-11, 631-14 | `80bf758e34c8127f8244e1de816e793d23d941c5b5e6af3ba837507bc690fb75` |
| W8-CT-11 | `Isd_cataluna_inheritance_employee_shares` | 631-15, 631-16 | `6fc1db4cd9877c67cd00503844495397865a2af3dbf2342e7af586b9e6f89d23` |
| W8-CT-12 | `Isd_cataluna_inheritance_home` | 631-17, 631-18, 631-19 | `58de22423243b414d0c95400992e753ce16c0e4a5926959d6fd7c64aa79318e0` |
| W8-CT-13 | `Isd_cataluna_inheritance_forest` | 631-20, 631-21 | `246be82d2a39d335d1e005c278464b71f1b219b0b202c6874b172534d9571442` |
| W8-CT-14 | `Isd_cataluna_inheritance_farm` | 631-22, 631-23, 631-24 | `4831fbca4affefa8180ec33ed06b02f5d13f8578afaf816cc213a9dc4c5126fb` |
| W8-CT-15 | `Isd_cataluna_inheritance_heritage` | 631-25, 631-26 | `7a9d9d8090d57456e698cc9e24a8a7a27252364da4062b54eb81028d7110bc48` |
| W8-CT-16 | `Isd_cataluna_inheritance_nature` | 631-27, 631-28 | `d845b296baee5e3f1c56628496162d43915e118a233454854e8ea0518ae462f0` |
| W8-CT-17 | `Isd_cataluna_inheritance_repeat` | 631-29 | `e0f521a43197032cc57652c9259a390bca880c981ca67bddb1c8c8091c061b31` |
| W8-CT-18 | `Isd_cataluna_inheritance_base` | 631-1 | `e77c3617401f2cf286eff5ae4674c68a6471afeca872f681a4102f6bc6e14c37` |
| W8-CT-19 | `Isd_cataluna_inheritance_tariff` | 633-1, 633-3 | `796d778a2a49e10f19e1065716d75acc192a43ed4614158e50a43a81cf8fc598` |
| W8-CT-20 | `Isd_cataluna_inheritance_tax` | 633-4 | `5f87bb148fbef39b9e7c6499c64b8fd8c2bd77f545512c6bb2ccfb4bd8aafd59` |
| W8-CT-21 | `Isd_cataluna_donation_maintenance` | 632-18, 632-19 | `184d6d57cf0cc77aff38bacf756f88f47b6347300291b766ca74e16fd45e44fb` |
| W8-CT-22 | `Isd_cataluna_donation_business` | 632-2, 632-3, 632-4 | `e99eade12f60a066fefbd8c28d3efffbb92932de11b164356cae31460c7ba6f1` |
| W8-CT-23 | `Isd_cataluna_donation_shares` | 632-5, 632-6, 632-7 | `f0355c4acaad3babecd8eb27ebb96af9e6d1be09e92568c7e5870e986f9c0ede` |
| W8-CT-24 | `Isd_cataluna_donation_employee_shares` | 632-8, 632-9, 632-10 | `c39a8bffd139fc4eae5c47a7340bbc36a6e4840f26be55e0e7464737ed0dfdd3` |
| W8-CT-25 | `Isd_cataluna_donation_investment` | 632-11, 632-12, 632-13 | `c640cb367cc0efdce70ae6e34d8a08c3207862e637e04f7ea71347f0d015a401` |
| W8-CT-26 | `Isd_cataluna_donation_heritage` | 632-14, 632-15 | `c81e510cf159a695c04a7b4ccdf17ceb1eedb151b90524d6bf6b7977d84ef94f` |
| W8-CT-27 | `Isd_cataluna_donation_forest` | 632-16, 632-17 | `69d11b9f48fd3929df957735d4c62f51077d4eff9b1f7369088b9c5f62027cd7` |
| W8-CT-28 | `Isd_cataluna_donation_home` | 632-20, 632-21 | `bc902638b2193372d79a7969e1dd30b801881c2daf6a66c8e2b2b43968c2a4f1` |
| W8-CT-29 | `Isd_cataluna_donation_protected` | 632-22 | `bd076cc46ac05a3e0f059860fc24d286267211f977806a3fd19ba427019be812` |
| W8-CT-30 | `Isd_cataluna_donation_nonprofit` | 632-23, 632-24 | `fc7cd19f33ca638a43c85a595ea7d6853850deea1c4385d9a55fb8fd2005874d` |
| W8-CT-31 | `Isd_cataluna_donation_relocation` | 632-25, 632-26 | `879917e09669599d70c98d983adcfdab02cac6bf02a3d71c70587318f17857e9` |
| W8-CT-32 | `Isd_cataluna_donation_farm` | 632-27, 632-28, 632-29 | `17d63273e351aeded2b00896c4a66cab8aeb62c94bc569fd54ba643409ec5557` |
| W8-CT-33 | `Isd_cataluna_donation_base` | 632-1 | `461d24c02efee6359c0e0b3d84729fc597996da5d651d6a7492006cc2bc1a5fb` |
| W8-CT-34 | `Isd_cataluna_donation_tariff` | 633-1, 633-2, 633-3 | `d22e284c8ef7412a1d8c5f750aa3fd7ad5dea8b4795529ee27ef4f6ecbaf8914` |
| W8-CT-35 | `Isd_cataluna_donation_tax` | 633-3 | `40c397921a197c19e82206ef0ade4993dd363fc32f77fa6f27a8b068d47fd697` |
