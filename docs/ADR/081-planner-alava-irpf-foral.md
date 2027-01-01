# ADR 081 · Liquidación individual del IRPF foral de Álava en 2026

**28 de diciembre de 2026 · Decisión del Planner.** El [fragmento de Álava](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/wave2_backlog/alava.json)
congela doce contratos para un contribuyente sujeto a la NF 33/2013. La identificación territorial,
la modalidad individual y el devengo son hechos de entrada. La salida final es la cuota diferencial
foral con signo. Quedan pendientes la implementación, los casos independientes, la auditoría y el
contraste al céntimo con Hacienda Foral.

La sigla de la petición era AL. El [glosario](../GLOSSARY.md), `FORAL_TERRITORIES` y la comprobación
`ticket_id_problems` reservan **VI** para Álava. Se usa una sola identidad, `W2-VI-01` a
`W2-VI-12`, en contratos, dependencias e informes. El constructor sigue siendo `Alava`.

## Qué texto rige en 2026

El [MANIFEST](../../sources/MANIFEST.json) ya fija los dos originales que faltaban para Álava en el
[ADR 080 §5](080-planner-ip-autonomico-y-forales-vi-ss.md). Se cotejan la
[NF 33/2013 consolidada a 27 de noviembre](https://web.araba.eus/documents/d/araba/indice_norma-foral_irpf_cas-8-pdf)
y el [BOTHA 148 de 22 de diciembre, anuncio 2026-03706](https://www.araba.eus/BOTHA/Boletines/2026/148/2026_148_03706_C.pdf).
Los rangos siguientes corresponden a los textos fijados
[CCAA_ALAVA](../../sources/ccaa/2026/alava/NF-33-2013.md) y
[CCAA_ALAVA_NF_28_2026](../../sources/ccaa/2026/alava/NF-28-2026.md).
Para transcribir se mantienen separados los originales. En los artículos 71 y DA 20 se omiten
los párrafos sustituidos del consolidado. La disposición final primera de la NF 28/2026
(líneas 2249–2251) respeta las fechas específicas de efectos.

| Art. 2 de la NF 28/2026 | Efectos y tratamiento |
|---|---|
| Primero y Segundo, 102–130 | Desde 2025, con el alcance retroactivo indicado en Primero. Exenciones, ganancias, otras deducciones y opciones se califican antes de traer las partidas al núcleo. |
| Tercero, 131–669 | Desde 1-1-2026. Incorporar Siete (art. 17.2), Ocho (22.c), Quince (incompatibilidad de 56 bis.6), Dieciséis (71.1.b), Veintiséis (DA 20.Uno) y Veintiocho (DT 35). El régimen de desplazados y su opción transitoria de la DT 34 se acreditan fuera. Las demás reformas inciden en entradas calificadas o en otras deducciones. |
| Cuarto, 670–675 | Desde 1-8-2026. La transferencia exenta de la DT 36 queda fuera de las rentas aportadas. |
| Quinto, 676–702 | Ejercicios 2026 a 2035. Vehículos y actividades se consideran al obtener rendimientos y otras deducciones. |
| Sexto, 703–1127 | Desde 1-1-2027. Excluir en bloque, en particular Ocho, Dieciséis, Diecisiete y Veinte. |
| Séptimo, 1128–1156 | En 2026 y 2027, la deducción por vehículo del art. 87 sexies puede entrar en las otras deducciones tras resolver su incompatibilidad. |
| Octavo, 1157–1217 | DA 45.Seis circunscribe las transmisiones a 2027. |
| Noveno, desde 1219 | Desde 8-10-2026. Los arts. 32 y 39 se aplican al determinar los rendimientos de capital previos a la integración. |

**La deflactación anunciada del 3 % empieza en 2027.** El primer corte general de 2026 permanece
en 18.080 €, la minoración general en 1.615 € y las cuantías de edad en 393 y 714 €. Las cifras
18.630, 1.664, 405 y 736 € y el corte de trabajo de 18.800 € pertenecen al ejercicio siguiente.
La tarifa del ahorro sigue en el art. 76 del consolidado.

## Trabajo y opción sobre valores

### 1. W2-VI-01 · Arts. 15 a 17

Los importes llegan valorados, netos de exenciones y sin solaparse.
El efectivo ordinario incluye las entregas en metálico del art. 15 y las dietas sujetas.
Se añade el exceso de compensación por teletrabajo sobre el menor del convenio y el mercado.
En especie se separan el transporte concertado, los préstamos, las acciones y la vivienda de
las restantes utilidades sujetas. Aplicar el límite de transporte de 1.500 € y excluir el transporte
en medios propios en origen. Para las nuevas letras (NF 28, 183–208) se requiere lo siguiente.

- **j)** El beneficio elegible es parte del diferencial total de intereses. Comprende acciones de
  la empresa o grupo, aportación inicial obligatoria a cooperativa y adquisición de vivienda habitual.
- **g) y k)** El trabajador elige una vía por entrega. El llamador asigna a g) la diferencia
  elegible y a k) el importe elegible antes del límite de 12.000 € anuales por trabajador. Verifica
  actividad, condiciones reglamentarias y, fuera de pymes, la restricción por control. Las entregas
  sin derecho van en las restantes utilidades. Para k) y j.a’) y b’) verifica mantenimiento de tres
  años o fallecimiento, despido o liquidación concursal. La regularización posterior con intereses
  queda fuera del cálculo inicial.
- **l)** Agregar por mes de utilización. Contar desde el primer pago, incluidos los huecos.
  En vivienda ajena al empleador excluir hasta 300 €, o 700 € con renta limitada, en cada uno
  de los primeros 24 meses. El mes 25 tributa íntegro.

### 2. W2-VI-02 · Arts. 18 a 20

Añadir a la parte ordinaria las partidas adicionales una sola vez. Recibir
por separado los rendimientos del art. 37.e) en el ahorro. El llamador clasifica los supuestos
remitidos a la letra a), la primera prestación por contingencia y los plazos reglamentarios
ajustados por fraccionamiento. El régimen anterior opcional de la DT 31, las DT 11 y 20 y los
complementos especiales de la DA 21 requieren cálculo externo cuando procedan.

| Grupo | Porción a integrar |
|---|---|
| 19.2.a) | 60 % si la generación excede dos años sin recurrencia, 50 % si excede cinco sin recurrencia o es notoriamente irregular. Resto al 100 %. Para opciones del art. 20 exigir concesión no anual y plazo desde concesión. Antes del límite anual acotar cada opción por cuantía reglamentaria por años, duplicada solo con oferta uniforme y mantenimiento mínimo de tres años. |
| 19.2.b) | 70 % para la primera prestación en capital de cada contingencia con más de dos años desde la primera aportación o sin plazo por invalidez o dependencia. Resto al 100 %. Agrupar las percepciones del mismo período por contingencia. |
| 19.2.c), primas imputadas | Jubilación al 60 % si la prima tiene más de dos años y al 25 % si supera cinco, o 25 % sobre el total con regularidad y más de ocho años desde la primera prima. Invalidez al 25 % con grado reglamentario o contrato regular de más de ocho años, en otro caso al 60 %. Aplicar también la remisión al seguro temporal de riesgo puro. |
| 19.2.c), sin imputación | 60 % por invalidez o primas de más de dos años. En los demás casos rige el 100 %. |

La DT 10 (5209–5211) reserva el 25 % a contratos desde el 31-12-1994 inclusive. Sin esa
condición se busca el tipo restante aplicable. La fecha es obligatoria para los seguros.
Las líneas 629–631 y 671 fijan dos límites anuales de 300.000 €, uno para a) y otro compartido
por b) y c). En cada grupo consumir primero los porcentajes menores, computar al 100 % el
exceso y publicar como `reduced_integration_excess` la suma de excesos de esos dos límites.

### 3. W2-VI-03 · Arts. 21 a 23

La cuota política obligatoria exige fuente principal y modelo informativo.
El máximo se calcula sobre el íntegro del cargo. Añadir a este gasto y a las cotizaciones la
movilidad del art. 22.c) nuevo (210–222, 504 y 639–643). La DT 35 admite en 2026 traslados
de 2023, 2024 y 2025 por la parte restante del plazo. Un traslado en 2026 abre el período
inicial y tres posteriores. Fecha ausente o fuera de 2023–2026 da cero. El llamador acredita
tres años previos sin residencia fiscal vasca y fuera de los territorios de fecha a fecha,
permanencia posterior de tres años, inicio o traslado laboral en el ejercicio de primera
aplicación o el anterior, y relación directa con la titulación. Exigir nivel MECES mínimo 1.
El régimen incompatible del art. 56 bis excluye el gasto. Con menos de 36 años al devengo
corresponden 3.000 €, desde 36 corresponden 2.000 €.

La diferencia positiva entre íntegro y gastos determina la bonificación. Hasta 14.800 € son
8.000 €, después se restan 0,6098 por euro de exceso hasta 23.000 € inclusive. En ese punto
resultan 2.999,64 €. Por encima corresponden 3.000 €. Con otras rentas computadas superiores
a 7.500 € prevalecen los 3.000 €. El llamador aporta estas rentas antes de calcular el neto
del trabajo. Para trabajadores activos con discapacidad desde el 33 % multiplicar por 2,
o por 3,5 desde el 65 % o con BLAM desde el 25 %. Limitar al saldo positivo. Si los gastos
ya superaban al íntegro, conservar el déficit.

### 4. W2-VI-04 · DA 20

La opción se resuelve antes de integrar (NF 28, 608–614 y NF 33, 4045).
Por debajo de 15.000 € de valor anual, el 3 % opcional se añade a la íntegra y la partida
correspondiente de ganancias o pérdidas pasa a cero. En igualdad rige el cálculo ordinario.
El llamador respeta FIFO y deja los derechos de suscripción en el saldo ordinario separado.

## Bases y tarifas

### 5. W2-VI-05 · Arts. 64 a 66

El llamador clasifica conforme a los arts. 61 a 63. Mantener el signo del
grupo general de rendimientos e imputaciones. Las pérdidas de actividad se compensan solo
con actividad positiva dentro de treinta años y por la cuantía admitida según la remisión
a Sociedades. En 65.c) integrar el ejercicio y absorber pérdidas pendientes contra ganancias
positivas del grupo. Sobre el resto negativo opera una sola capacidad del 25 % de la suma
positiva de a) y b). En ahorro los dos grupos positivos se suman tras compensar cada uno
por separado. El llamador acredita y separa los pendientes aún vigentes de cuatro años,
conserva su origen y retira lo caducado después de la aplicación máxima. Las salidas sin
absorber incluyen el déficit nuevo en magnitud positiva.

### 6. W2-VI-06 · Arts. 70 a 72

Se reciben importes financieramente admisibles. Separar en a) la
parte sujeta a 70.6, limitada por la percepción efectivamente integrada, de las excepciones.
Excluir aportaciones desde el ejercicio siguiente a la jubilación y excesos ordinarios si
ya hay jubilación al aplicarlos, atendiendo al titular correspondiente. El llamador aporta
excesos vigentes de cinco ejercicios, con la reclasificación de la DT 33 en a) cuando proceda.

- Aplicar 5.000 € a a), **10.000 € a b)** por sustitución expresa de 2253–2257 por 506–519
  de la NF 28 y 4.000 € a c). Las aportaciones propias empresariales proporcionales van a b)
  y las no proporcionales a c). El llamador separa los autónomos sin personal en c) y los socios
  de trabajo excluidos de c). Prioridad conjunta de b) y c) antes de a), máximo global 10.000 €.
- Añadir fuera de ese máximo hasta 2.400 € por cónyuge o pareja con rentas generales
  estrictamente inferiores a 8.000 €. La salida ordinaria incluye esta reducción.
- El art. 72 se liquida aparte por beneficiario con discapacidad física o sensorial desde el
  65 %, psíquica desde el 33 % o curatela representativa. Acreditar vínculo y designación
  exigidos para terceros. Primero aportación propia hasta 24.250 €. Distribuir el remanente en
  proporción a aportaciones de terceros ya limitadas a 8.000 € por aportante. El tercero recibe
  como máximo su aportación limitada. Si el total es cero se evita la división. El llamador
  controla el límite individual entre beneficiarios y los arrastres del art. 72.2.

### 7. W2-VI-07 · Arts. 67 a 69

Primero pensiones compensatorias y alimentos judiciales, sin convivencia
con el perceptor y excluidos los alimentos a hijos. Agotar general positiva y trasladar solo su
remanente al ahorro. Aplicar después previsión en general hasta el saldo positivo. Conservar
una general ya negativa. Compensar bases liquidables generales negativas documentadas de los
cuatro años anteriores contra general positiva tras reducciones. Publicar por separado la
reducción judicial aplicada en ambas bases para el art. 83.4.

### 8. W2-VI-08 · Arts. 75 y 76

Las cuatro columnas de cada fila se conservan en
`table_verification`, cotejadas con las páginas 100 y 101 del PDF. Las amplitudes enlazan
con la siguiente base y cada cuota acumulada coincide con la anterior más amplitud por tipo.
Usar `Fiscal_math.ProgressiveScale` mediante llamada en el cuerpo de cada escala. Con base
no positiva devolver cuota cero y tipo medio ausente. Sobre base positiva redondear el cociente
a cuatro decimales de fracción según ADR 003 §3.e.

El art. 75.3 usa el exceso positivo del tipo medio general sobre el tipo general de Sociedades
que aporta el llamador. Aplicarlo a las ganancias incluidas en rendimiento positivo de actividad
tras descontar pérdidas computadas y compensaciones, con mínimo cero.

### 9. W2-VI-09 · Arts. 74 y 77

El art. 77 reduce solo
la cuota general en 1.615 € por declaración más 200 € por residencia habitual en zona o núcleo
rural de hasta 500 habitantes. El ámbito de población es el núcleo o zona, distinto del municipio
del art. 79.2 bis. Acotar la parte general a cero, añadir ahorro y DA 20 y descontar una sola vez
el ajuste de 75.3 de la íntegra resultante.

## Personas y cierre

### 10. W2-VI-10 · Arts. 79, 82 y 84

Una fila por persona, incluido el declarante. Calcular con
`Fiscal_types.CompletedAge` al devengo o, si falleció el causante durante el período, al
fallecimiento. Tomar en esa misma fecha las circunstancias acreditadas. La deducción anual
se reparte entre titulares, sin prorrateo por días. El SMI anual positivo es una entrada
externa. Comparar las rentas sin exentas.

1. Determinar la cuantía de discapacidad o dependencia por la fila más alta acreditada del
   art. 82 (PDF, p. 108). En el intervalo desde el 33 % hasta antes del 65 % corresponden
   1.025,64 €. Desde el 65 % o con grado I son 1.464,54 €, grado II 1.756,75 € y grado III
   2.191,03 €. Aplicar una sola cuantía por persona.
2. Declarante y cónyuge o pareja siguen el apartado 1. Para familiares, colaterales hasta
   cuarto grado y asimilados del apartado 2 exigir renta ≤ 2 SMI y convivencia o, donde
   proceda, pago acreditado de centro ajeno a la red foral o asimilada por pariente del
   grado más próximo. Otros convivientes requieren al menos 65 años y renta < 2 SMI.
   La asignación incorpora la opción íntegra del apartado 4. Cuando se comparte, dividir
   entre titulares con derecho. Conservar el derecho objetivo antes del reparto a efectos
   del art. 79.3.a).
3. Para descendientes y asimilados exigir convivencia o sostenimiento judicial acreditado,
   renta ≤ SMI, ausencia de exceso en otra unidad familiar, de declaración propia y de
   obligación de declarar. El art. 79.3.a) excluye a quienes tengan «más de treinta años»
   salvo derecho del art. 82. Aplicar aquí el comparador estricto sobre años cumplidos.
   El llamador identifica el grado más cercano o el que le sustituye si ninguno de los
   próximos supera el SMI. En vía judicial prima el mantenimiento exclusivo o compartido.
4. Filtrar antes de numerar por el orden acreditado. Importes sucesivos de 734,80 €, 909,70 €,
   1.532,30 €, 1.811,70 € y 2.366,10 € desde el quinto. Incrementar solo el ordinal en un 15 %
   si la residencia habitual y el centro principal de intereses familiares radican en un
   municipio alavés de menos de 4.000 habitantes. Evaluar por ascendiente. Añadir 424,60 €
   antes de 6 años o 68,20 € de 6 a 15 cumplidos. Repartir por partes iguales entre
   ascendientes con derecho, íntegro en mantenimiento exclusivo y mitad si es compartido.
   Los complementos se excluyen por persona y pueden coexistir en una declaración.

Los divisores de reparto deben ser positivos cuando proceda dividir. Con cero titulares
la partida repartible aporta cero, sin alterar los casos de titular único o reparto judicial.
Los subtotales publicados de ordinales y complementos incluyen los repartos. Calcular el
total de descendientes desde los importes exactos anteriores a su redondeo.

### 11. W2-VI-11 · Arts. 82 bis y 83

Según [ADR 002](002-umbrales-de-edad.md) y
[ADR 003 §1.3](003-convenciones-de-modelado.md), aplicar los umbrales de 65 y 75 años
**el día del cumpleaños**. Es una convención de Quod para «edad superior a» pendiente
de contraste foral. El tramo de 75 sustituye al de 65. Comprobar víspera, cumpleaños y
día posterior. En los contratos que reciben `taxpayer_age`, el llamador debe obtenerlo
igualmente con `CompletedAge` al devengo.

Para viudedad sumar la general imponible positiva y el ahorro imponible. Para edad restar
además la reducción judicial efectivamente practicada en las dos bases. En cada caso,
hasta 20.000 € inclusive rige la cuantía íntegra. Sobre el exceso y hasta antes de 30.000 €
restar el producto por el coeficiente respectivo. A partir de 30.000 € corresponde cero.

| Derecho | Importe íntegro | Coeficiente |
|---|---:|---:|
| Edad de 65 a 74 años | 393 € | 0,0393 |
| Edad desde 75 años | 714 € | 0,0714 |
| Viudedad | 200 € | 0,0200 |

La condena firme indicada por el art. 82 bis.4 impide la deducción por viudedad.
Si concurren derechos, la entrada de elección deja a cero la alternativa descartada.

### 12. W2-VI-12 · Arts. 78, 94 bis y 95

Sumar las deducciones familiares y personales y las demás
cantidades admisibles justificadas según el art. 94. Separar los importes de descendientes
pendientes de 2021 a 2025, con derecho acreditado en origen. Aplicarlos antes de la deducción
del mismo concepto de 2026 si el contribuyente tiene menos de 36 años al devengo. Las
restantes deducciones llegan con sus límites y pendientes resueltos, sin duplicar conceptos.
El llamador mantiene el detalle de saldos por ejercicio. La líquida tiene suelo cero.

El enlace local lleva `AlavaTaxLiability.net_tax` a `AlavaSettlement.net_tax`. Restar las
retenciones, ingresos a cuenta, pagos fraccionados y retenciones especiales acreditados.
Si el contribuyente adquiere su condición por cambio de residencia, incluir también los
importes documentados de la letra c) devengados en el período. Conservar el signo del
resultado. La deuda tributaria posterior del art. 96 queda fuera.

## Contrato de verificación

Las excepciones jurídicas se implementarán con `label` y `exception`. Toda operación
compuesta conserva `decimal` hasta la conversión final a `money`. Las entradas de gasto,
deducción, pérdida pendiente y pagos a cuenta se expresan como magnitudes no negativas.
Un importe negativo improcedente no genera una ventaja. Se conservan los saldos fiscales
con signo, en particular las pérdidas y la diferencial.

El Planner comprueba huellas, tipos, rangos y contratos. La verificación de metadatos usa
Catala 1.3.2 por entrada estándar con el encabezado del módulo y un bloque
`catala-metadata`. Las advertencias por entradas sin uso y salidas aún sin definición son
propias de esta fase. El Coder y el Oracle deberán cubrir cero, igualdad y ambos lados de
cada umbral, los divisores nulos, listas vacías y unitarias y fechas límite según cada ticket.
La integración del fragmento requiere dar de alta `CCAA_ALAVA` en el mapa de cobertura
y regenerar sus artefactos compartidos. Esa operación pertenece al Integrador.
