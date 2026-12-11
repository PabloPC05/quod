# ADR-005: Dudas de los Planners canario de la Oleada 2B (Andalucía, Cataluña y Comunitat Valenciana)

- **Fecha:** 2026-12-11
- **Estado:** Aceptado
- **Artículos afectados:** Andalucía Ley 5/2021 arts. 10.4, 11, 15.5 y 20; Cataluña DL 1/2024 arts. 612-3, 612-7, 612-11, 612-13, 612-15 y 613-1; Comunitat Valenciana Ley 13/1997 art. 4.Uno (letras e, f, i, n, ñ, t, u, w, aa), 4.Cuatro, 4.Cinco y 7; LIRPF DA 48.ª.
- **Fuentes:** textos fijados en `sources/ccaa/2026/` y `sources/lirpf_35_2006/2026/`; Manual práctico de Renta 2025, deducciones autonómicas (AEAT), páginas citadas en cada apartado. Las citas se verificaron por el Integrador sobre la página publicada el 2026-12-11.

## Contexto y ambigüedad detectada

Los tres Planners canario de la Oleada 2B dejaron 17 dudas con `needs_adr` (Andalucía 3, Cataluña 8, Comunitat Valenciana 6). Se contrastaron todas con el Manual práctico de Renta 2025. Seis de ellas **contradicen** la lectura congelada y obligan a recongelar la `catala-metadata` del ticket afectado. Es la lección de ADR 004 §6: los topes «adicionales» y los repartos no se deducen del texto, se contrastan.

## Decisión adoptada

### Andalucía

#### 1. Art. 20.2 y 20.4: los límites de 4.000 y 12.000 euros son independientes (recongela W2-AN-09)

Manual 2025, «Por inversión en la adquisición de acciones y participaciones sociales…» (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-andalucia/inversion-adquisicion-acciones-participaciones-sociales.html>): «el límite incrementado de 12.000 euros es independiente del límite general de 4.000 euros establecido para el resto de las inversiones que originan el derecho a la deducción».

**Decisión:** dos bases separadas en la entrada —inversión general e inversión en sociedades creadas o participadas por universidades o centros de investigación— y deducción `min(20 % × base general; 4.000) + min(50 % × base universitaria; 12.000)`, cada sumando en `decimal` y un único redondeo. Sustituye al booleano `university_or_research_center_entity` y al límite único de 12.000 €.

#### 2. Art. 11: numeración tras la Ley 8/2025

El cuerpo consolidado ya aplica la supresión del antiguo apartado 4 y la renumeración de la disposición final 9.2 de la Ley 8/2025: el apartado 4 es el reparto por partes iguales, el 5 la incompatibilidad con los arts. 12 y 14 y el 6 el acogimiento. **Decisión:** se confirma la lectura congelada; la cita es la del cuerpo.

#### 3. Arts. 10.4 y 15.5: tope por declarante

Manual 2025, «Por gastos educativos»: «Cuando haya más de un contribuyente con derecho a la aplicación de la deducción, la misma se aplicará sobre la base de las cantidades que cada declarante hubiera satisfecho, con el límite máximo de 150 euros anuales por cada descendiente». **Decisión:** se confirma la lectura congelada: cada declarante aplica el tope entero sobre lo que ha pagado él; el art. 10.4 tiene la misma redacción («para cada caso»). Los pagos con dinero ganancial se imputan por mitades a cada cónyuge, y ese reparto lo hace el llamador.

### Cataluña

#### 4. Art. 612-3.5: reparto del alquiler entre declarantes de una misma vivienda (recongela W2-CT-05)

Manual 2025, «Por alquiler de la vivienda habitual» (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-cataluna/alquiler-vivienda-habitual.html>): «cada uno de ellos podrá aplicar en su declaración el importe que se obtenga de dividir la cantidad resultante de la aplicación del 10 por 100 del gasto total o el límite máximo de 1.000 euros, si procede, por el número de declarantes con derecho a la deducción».

**Decisión:** el dividendo es `min(10 % × gasto total de la vivienda; 1.000)` y se divide por el número de declarantes con derecho; el tope individual del apartado 1 (500 €) o del apartado 2 (1.000 €) se aplica **después**, sobre la parte de cada uno. La entrada del alquiler es el gasto total de la vivienda (con un único declarante coincide con lo que paga). Caso de control: dos declarantes del apartado 1 con 6.000 € de alquiler → 300,00 € cada uno (no 250,00 €).

#### 5. Art. 612-3.3: el tope de 1.000 euros en conjunta es de la declaración

Manual 2025, misma página: «En el caso de tributación conjunta, si alguno de los declarantes se encuentra en alguna de las situaciones anteriores, el límite máximo de la deducción será de 1.000 euros anuales». **Decisión:** se confirma; un único tope por declaración conjunta. Una unidad familiar tiene una sola vivienda habitual: el caso de dos viviendas queda fuera del dominio del scope (precondición documentada).

#### 6. Arts. 612-3 y 612-11: compatibles; el reparto del 612-11 no se modela

Ni la ley ni el Manual declaran incompatibilidad: se confirma la lectura congelada (no hay entrada en `incompatibilities`). El Manual añade al art. 612-11 un tope por vivienda con reparto entre las personas con derecho que el texto fijado (apartados 1 y 2) no contiene. **Decisión:** no se modela (`AGENTS.md` §1.1: el modelo sigue el texto legal); se documenta como deuda en el ticket W2-CT-05 hasta contrastarlo con Renta WEB.

#### 7. Art. 613-1: el 9 % sustituye al 7,5 %; el 15 % tiene base propia

Manual 2025, «Tramo autonómico de la deducción por inversión en vivienda habitual»: «se aplica un porcentaje incrementado del 9 por 100». **Decisión:** el 9 % sustituye al 7,5 % general (no se suman). El 15 % de las obras de adecuación por discapacidad se aplica a su propia base (las cantidades de esas obras), así que no compite con el 9 %: son bases distintas, cada una con su porcentaje. Se confirma la congelación si ya separa las bases; si no, se recongela W2-CT-06 con dos bases.

#### 8. Art. 612-7.1: el límite del 100 % se mide sobre la misma base donada (recongela W2-CT-08)

El Manual reproduce el texto («no puede superar en ningún caso el porcentaje de deducción del 100 por 100») sin ejemplo. **Decisión:** «porcentaje de deducción» es el tipo aplicado a la base donada, así que la suma de la deducción autonómica y la estatal por los **mismos** donativos no puede superar el importe donado: `límite = min(10 % × cuota íntegra autonómica; base donada − deducción estatal por esos donativos)`, con suelo en $0 y en `decimal`. Entra un dato nuevo: la deducción estatal (art. 68.3 LIRPF) imputable a esos donativos. Caso de control: 250 € donados con 80 % estatal (200 €) → la autonómica (30 %, 75 €) queda en 50,00 €. **Pendiente de contraste** con Renta WEB.

#### 9. Art. 612-13: tipo medio autonómico de la base general (recongela W2-CT-12)

Sin cita: el art. 612-13 lo añadió la Ley 11/2026 y el Manual 2025 no lo recoge. El apartado 1 exige integrar la ayuda «en la base imponible general» y el apartado 3 habla de las «bases imponibles generales»; la deducción se practica en la cuota íntegra autonómica. **Decisión:** la deducción es `ayuda integrada × tipo medio autonómico de la base liquidable general` (cuota íntegra autonómica de la base general / base liquidable general, art. 74 LIRPF), redondeado una sola vez. Se retiran del scope la rama de la base del ahorro y el tipo medio estatal, que el texto no sostiene. El plural «tipos medios» se lee como genérico (un tipo por ejercicio, apartado 3). **Pendiente de contraste** con el Manual de Renta 2026.

#### 10. Art. 612-15: entrada en vigor condicionada (recongela W2-CT-04)

Sin cita. La disposición final 8.2 de la Ley 11/2026 condiciona la entrada en vigor a que el Gobierno no haya aprobado el 31-12-2026 el sistema de ayudas. Esa nota no es una redacción 2027 (`AGENTS.md` §5.10) sino una condición de vigencia. **Decisión:** el scope recibe un dato explícito `celiac_deduction_in_force` (booleano) y devuelve $0 si es falso, en lugar de confiar en que el llamador entregue $0: una deducción nula por la condición tiene que distinguirse en la entrada de una deducción nula por falta de personas celíacas.

#### 11. Arts. 612-1 y 611-2

Se confirman las lecturas congeladas: 612-1 por cada hijo (el Manual de ayuda pide el «número de hijos» en la casilla), 300 € del progenitor de familia monoparental y los aumentos del art. 57.2 LIRPF en el mínimo (cuadro de mínimos 2025: «igual que los mínimos estatales»).

### Comunitat Valenciana

#### 12. Art. 4.Cuatro y Cinco: la minoración por renta se aplica al límite, no al resultado (recongela W2-CV-06, W2-CV-08, W2-CV-11, W2-CV-15)

La ley dice «los importes y límites de deducción serán los siguientes». Manual 2025, «Por cantidades destinadas a la custodia no ocasional en guarderías»: «el resultado de multiplicar el límite máximo de la deducción (297 euros) por un porcentaje obtenido de la aplicación de la siguiente fórmula». **Decisión:**

- Deducciones de **cuantía fija** (letras a, b, c, d, g, h, k, l, v, w, y, ab): el coeficiente multiplica el importe. Sin cambio.
- Deducciones de **porcentaje con límite en euros** (letras e, i, n, ñ, u): el coeficiente multiplica el **límite**: `min(porcentaje × base; límite × coeficiente)`, no `min(porcentaje × base; límite) × coeficiente`. Caso de control (letra e): base liquidable 28.500 € (coeficiente 0,5), guardería 1.000 € → 148,50 €.
- Letra f): el coeficiente minora el importe de 460 €; el tope de las cotizaciones no se minora: `min(460 × coeficiente; cotizaciones)`.
- Umbrales (30.000/47.000, 27.000/44.000, 35.000/58.000 con 31.000/54.000 y divisor 4.000), deducción nula por encima y aplicación única en conjunta: se confirman.

#### 13. Art. 4.Uno.i): los límites de descendientes y ascendientes se suman (recongela W2-CV-08)

Manual 2025, «Por contratar de manera indefinida a personas afiliadas…» (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunitat-valenciana/contratar-manera-indefinida-personas-afiliadas.html>), ejemplo: «Límite máximo: 1.430 euros (1.100 por los dos hijos + 330 por ascendiente…)». **Decisión:** límite = tramo de descendientes (0/660/1.100) + tramo de ascendientes (0/330/550), y después el coeficiente del §12. El prorrateo del límite solo procede si dos contribuyentes han contratado durante el año; con un solo empleador vale 1. La elección ante la incompatibilidad con las letras e), f) y h) es del contribuyente (ADR 004 §2).

#### 13 bis. Art. 4.Uno.i): el tramo de 1.100 euros de las familias monoparentales exige un menor a cargo

Cruce de W2-CV-08. El párrafo cuarto dice «El límite de la deducción será de 660 euros en caso de que el contribuyente tenga a su cargo un menor, y de 1.100 euros en el supuesto de que sean dos menores o más o se trate de familias monoparentales», y el Manual lo coloca bajo «Por descendientes a cargo». **Decisión:** es el tramo de descendientes; sin un menor de 5 años a cargo no hay tramo de descendientes aunque la familia sea monoparental, y una familia monoparental que solo cumple el requisito a) por un ascendiente tiene el límite de 330 € (o 550 €). Se sustituye el caso del Oracle que sumaba 1.100 + 330.

#### 14. Art. 4.Uno.aa): incremento único y reparto del escalón marginal (recongela W2-CV-21)

Manual 2025, «Por residir habitualmente en un municipio en riesgo de despoblamiento»: «El importe del incremento es único en función del número de descendientes. Cuando dos o más contribuyentes tengan derecho a la aplicación del mínimo por descendientes por una misma persona […] los importes adicionales se prorratearán entre ellos por partes iguales», con el ejemplo «330 + 132 + [(198 − 132) ÷ 2] = 495». **Decisión:** el incremento es por tramo según el número de descendientes, y lo que se reparte es el escalón que aporta cada descendiente entre los contribuyentes con derecho a su mínimo. Entra una lista de descendientes con el número de titulares de cada uno.

#### 15. Art. 4.Uno.t): la base incluye la DA 48.ª LIRPF (recongela W2-CV-24)

Manual 2025, «Contribuyentes con dos o más descendientes»: la base resta de la cuota íntegra autonómica la parte autonómica de las deducciones estatales, las demás deducciones autonómicas «y casilla [0566] correspondiente a la nueva deducción aplicable a las unidades familiares formadas por residentes fiscales en Estados Miembros de la Unión Europea o del Espacio Económico Europeo» (DA 48.ª LIRPF). **Decisión:** se confirma la base congelada (incluye el 50 % del art. 77.1.a) y se añade la entrada de la DA 48.ª imputada a la cuota autonómica.

#### 16. Letras u) y w); art. 7

- **u)**, prorrateo /360: el Manual reproduce el texto. Se confirma la lectura literal, con el tope en los intereses efectivamente satisfechos en el ejercicio.
- **w)**, «hasta un 50 por ciento»: el 50 % es el porcentaje aplicable, no un techo discrecional (Manual: «El 50 por 100 de las cantidades satisfechas»). La persona con discapacidad puede ser el contribuyente u otra persona que conviva con él; se documenta en el comentario de la entrada.
- **Art. 7**: sus remisiones internas están desactualizadas y no sirven como fuente de umbrales; solo se usa su regla de no multiplicación en conjunta, que confirma el Manual.

#### 17. Art. 4.Uno.a).2: el requisito de los 183 días alcanza también a la persona de la posición que se valora

Cruce de W2-CV-04. El párrafo dice «Para que puedan aplicarse los importes de las letras b) y c) anteriores será necesario que la primera y sucesivas personas computadas hayan permanecido acogidas o guardadas por el contribuyente durante más de ciento ochenta y tres días del período impositivo» (`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:292`). El Coder exigía los 183 días a todas las personas hasta la posición valorada, ella incluida; el Oracle, solo a las anteriores. El Manual de Renta no se pudo descargar en el cruce (la sede rechaza el acceso automatizado). **Decisión:** «la primera y sucesivas» incluye a la persona cuya cuantía de la letra b) o c) se valora: el segundo menor devenga 750 euros solo si él y el primero superan los 183 días, y el tercero o siguientes, 900 euros solo si todos los computados hasta él los superan. Si no se cumple, la persona no devenga importe en este apartado: la letra a) («600 euros si se trata del primero») no es aplicable a quien ocupa la segunda posición o una posterior. Es la lectura literal; la contraria dejaría sin efecto el requisito para la última persona computada. **Caso de control:** primer menor 365 días y segundo 100 días, sin prorrateo entre declarantes y coeficiente 1: 600,00 + 0,00 = **600,00** (la lectura del Oracle daba 805,48). Queda pendiente de contraste con Renta WEB.

#### 18. Art. 4.Uno.j).2: cero meses de arrendamiento anterior es «no hubo arrendamiento anterior»

Cruce de W2-CV-09. El requisito dice «En el caso de que la vivienda hubiese estado arrendada con anterioridad por una duración inferior a tres años, la persona inquilina no coincida con la establecida en el contrato anterior» (`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`, art. 4.Uno.j).2). La spec congelada recibe `previous_lease_duration_months` (entero) y `tenant_differs_from_previous_contract`. El Oracle leía 0 meses como «arrendada menos de tres años» y exigía la no coincidencia; el Coder lo lee como «no estuvo arrendada». **Decisión:** el supuesto del párrafo 2) exige un arrendamiento anterior: con `previous_lease_duration_months = 0` no hay «contrato anterior» con el que comparar y el requisito no se aplica, sea cual sea `tenant_differs_from_previous_contract`. Con 1 a 35 meses se exige la no coincidencia; con 36 o más, no. No se recongela: el cero del entero ya codifica la ausencia de arrendamiento previo, y así se documenta en el contrato del módulo. **Caso de control:** 0 meses, inquilino «coincidente», 1.000,00 euros de rendimientos íntegros y los demás requisitos cumplidos: 5 % × 1.000,00 = **50,00**.

#### 19. Art. 4.Uno.h): la discapacidad intelectual o mental permanente entra como dato propio del ascendiente (recongela W2-CV-07)

Cruce de W2-CV-07. La letra h) admite a los ascendientes «mayores de 65 años que tengan un grado de discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %». `Fiscal_types.DisabilityLevel` no distingue la naturaleza del grado, y el Coder daba derecho a cualquier `Between33And65`, que concede la deducción a un 40 % físico que el texto excluye. **Decisión:** se recongela `ValenciaAscendantWithDeduction` con `permanent_intellectual_or_mental_disability content boolean`. De 65 a 74 años cumplidos, el ascendiente da derecho con `AtLeast65`, o con `Between33And65` y el booleano a true; con `Between33And65` y false, no. Con 75 años o más el grado no importa. La letra g) (contribuyente) no cambia: exige «un grado de discapacidad igual o superior al 33 %» sin calificarlo. En las dos letras el importe se acota en 0 (ADR 003 §4.1), también con un coeficiente fuera de dominio. **Casos de control:** ascendiente de 66 años, `Between33And65`, intelectual permanente, coeficiente 1, sin reparto: **197,00**; el mismo con el booleano a false: **0,00**.

#### 20. Art. 4.Uno.n): la misma regla del §19 para la circunstancia de discapacidad del arrendatario (recongela W2-CV-11)

Cruce de W2-CV-11. La letra n) sube al 25 % (límite 950) o al 30 % (límite 1.100) según cuántas condiciones reúna el arrendatario. Una de ellas es tener «un grado de discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %», con la misma literalidad que la letra h). La `catala-metadata` congelada solo recibía `disability_level`, de modo que un 40 % físico contaba como condición y cobraba el 25 % donde el texto da el 20 %. **Decisión:** se recongela `ValenciaPrimaryResidenceLeaseDeduction` con `input permanent_intellectual_or_mental_disability content boolean` (nueva huella `a1139890…`). La discapacidad cuenta como condición con `AtLeast65`, o con `Between33And65` y el booleano a true; con `Between33And65` y false no cuenta. El resto del ticket no cambia: el conteo de condiciones, el coeficiente del art. 4.Cinco sobre el límite (§12), el prorrateo por días y el reparto por partes iguales. **Casos de control:** alquiler 1.000,00, 40 años, sin violencia de género, período completo, un declarante, coeficiente 1. Con `Between33And65` e intelectual permanente: **250,00**. El mismo con el booleano a false: **200,00**.

#### 21. Art. 4.Dos: el tope del 30 % alcanza solo a los números 2 y 3 de la letra q), a la r) y a la s) (recongela W2-CV-13)

Cruce de W2-CV-13. El art. 4.Dos (`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`, línea 772) dice: «la base de las deducciones a las que se refieren los números 2 y 3 de la letra q, la letra r y la letra s del citado apartado uno no podrá superar el 30 por cien de la base liquidable del contribuyente». La `catala-metadata` congelada tenía dos fallos:

- daba `donations_base_limit` a la letra p), que la norma no cita;
- con una sola entrada `donation_value` y un solo tope en la letra q), juntaba el número 1 (bienes donados, sin tope) con el número 2 (cantidades dinerarias, con tope).

**Decisión:** manda el texto literal. Se recongela W2-CV-13 (nueva huella `dfe1cc0a…`):

- `ValenciaEcologicalDonationsDeduction` (letra p) pierde la entrada `donations_base_limit`.
- `ValenciaHeritageDonationsDeduction` (letra q, números 1 y 2) cambia `donation_value` por `in_kind_donation_value` (número 1, sin tope) y `cash_donation_value` (número 2). Solo `cash_donation_value` se acota con `donations_base_limit`.
- La escala del 20 % para los primeros 250 euros y del 25 % para el resto se aplica una vez, sobre la suma `in_kind_donation_value + min(cash_donation_value, donations_base_limit)`, en `decimal` y con una sola conversión a `money` (ADR 003 §3.d).
- `ValenciaHeritageConservationDeduction` (número 3) no cambia: conserva su tope.
- La cita `base_y_limite_art_4_dos` del fragmento pasa a la línea 772.

**Casos de control:**

| Caso | Cálculo | Resultado |
| :--- | :--- | :--- |
| Letra p): 1.000,00 donados, cualquier base | 50,00 + 187,50 | 237,50 |
| Letra q): número 1 = 1.000,00, número 2 = 1.000,00, tope 500,00 | base 1.500,00: 50,00 + 312,50 | 362,50 |
| Letra q): número 1 = 0,00, número 2 = 1.000,00, tope 0,00 | | 0,00 |

## Consecuencias

- Se recongelan: W2-CV-07 (§19); W2-CV-11 (§20); W2-CV-13 (§21); W2-AN-09; W2-CT-04, W2-CT-05, W2-CT-08, W2-CT-12 (y W2-CT-06 si no separa las bases del §7); W2-CV-06, W2-CV-08, W2-CV-11, W2-CV-15, W2-CV-21, W2-CV-24. Cada recongelado actualiza la huella del ticket y la de `planner_freeze`.
- Las `open_doubts` resueltas aquí pasan a `needs_adr: false` con `resolution` que cita el apartado de este ADR.
- Los casos de control de los §4, §8, §12 y §13 entran como casos obligatorios del Oracle del ticket.
- Quedan pendientes de contraste con Renta WEB: §6 (612-11), §8, §9, §10 y §17.
