# DUDAS — ambigüedades jurídicas de las declaraciones tipo 2026 (formato v2)

Cada duda se documenta con el texto literal, las lecturas posibles, el efecto en euros
sobre las declaraciones entregadas y la lectura adoptada («primaria») en los JSON.
Ordenadas de mayor a menor importancia económica. Los importes se dan en céntimos
(100 céntimos = 1 €). Ninguna lectura se ha elegido en silencio: la primaria queda
marcada en el paso correspondiente de cada JSON y las alternativas están aquí cuantificadas.

Los tres criterios que el encargo indica que están en estudio se señalizan expresamente:
**tope del 30 % en previsión social (duda 10: no afecta, 0 €), orden de compensación del
ahorro (duda 11: no afecta, 0 €) y comprobación patrimonial de la DT 18.ª (duda 3: sí afecta
a P7, aunque los hechos declarados la superan).**

**Aviso sobre el Manual práctico de la AEAT:** no ha podido ser localizado con las
herramientas disponibles (véanse las URLs intentadas en la sección final). Por tanto,
**ninguna cifra de esta tanda se apoya en el Manual** y las dudas 2, 4, 5 y 6 descansan
solo en argumentos estatutarios. Las respuestas sintetizadas de buscadores web tampoco se
han usado como fuente (no son verificables contra el texto legal).


## Resueltas con el Manual práctico de Renta 2025 (revisión del 2027-01-01)

El Manual sí está disponible en PDF: `https://sede.agenciatributaria.gob.es/static_files/Sede/Biblioteca/Manual/Practicos/IRPF/IRPF-2025/ManualRenta2025Parte1_es_es.pdf`.
Es el de 2025. El de 2026 aún no se ha publicado, así que el criterio debe confirmarse entonces.

- **Duda 2 (art. 20 en conjunta): confirma la lectura adoptada, la acumulada.** Página 260: «el importe
  de la reducción se determinará en función de la cuantía conjunta de los rendimientos netos del
  trabajo de todos los miembros de la unidad familiar […] sin que proceda multiplicar el importe de
  la reducción resultante en función del número de miembros de la unidad familiar perceptores de
  rendimientos del trabajo».
- **Duda 4 (gastos del art. 19.2.f) en conjunta): confirma la lectura adoptada, una sola vez.** Página
  254: «los gastos deducibles del artículo 19.2.f) de la Ley del IRPF se aplican por unidad familiar
  en el supuesto de tributación conjunta».

Ningún resultado cambia. Las demás dudas siguen abiertas.

---

## 1. Vigencia en 2026 de la deducción estatal por alquiler (art. 68.6, añadido por el RDL 29/2026) — CRITERIO PENDIENTE — 84.000 céntimos

**Textos literales.** Art. 68.6 LIRPF (snapshot `sources/lirpf_35_2006/2026/pre2027/`,
que ya lo contiene porque sus efectos son anteriores a 1-1-2027): «Los contribuyentes cuya
base imponible sea inferior a 33.007,20 euros anuales podrán deducirse el 10 por ciento de
las cantidades satisfechas en el período impositivo por el alquiler de su vivienda habitual»,
con base máxima «a) cuando la base imponible sea igual o inferior a 23.007,20 euros anuales:
11.630 euros anuales, b) cuando la base imponible esté comprendida entre 23.007,20 y
33.007,20 euros anuales: 11.630 euros menos el resultado de multiplicar 1,163 por la
diferencia entre la base imponible y 23.007,20 euros anuales», y nota «Se añade el apartado 6
por el art. 6.2.4 del Real Decreto-ley 29/2026, de 6 de octubre». Art. 10.2 LGT
(`sources/lgt_58_2003/2026/`): «Salvo que se disponga lo contrario, las normas tributarias no
tendrán efecto retroactivo y se aplicarán […] a los demás tributos cuyo período impositivo se
inicie desde ese momento». Resolución de 12 de noviembre de 2026 del Congreso de los Diputados
(BOE-A-2026-23755, BOE núm. 283 de 13-11-2026,
https://www.boe.es/buscar/doc.php?id=BOE-A-2026-23755): «la Diputación Permanente del Congreso
de los Diputados, en su sesión del día de hoy, acordó convalidar el Real Decreto-ley 29/2026,
de 6 de octubre […] publicado en el "Boletín Oficial del Estado" número 249, de 7 de octubre de
2026». Página de la AEAT sobre el RDL 29/2026
(https://sede.agenciatributaria.gob.es/Sede/irpf/novedades-impuesto/novedades-normativa-2026/real-decreto-ley-29-2026.html),
que agrupa la novedad del alquiler bajo el epígrafe «Con efectos desde entrada en vigor del
Real Decreto-ley 29/2026, de 6 de octubre (8 de octubre de 2026)».

**Argumento A (no aplicable al período 2026).** El RDL 29/2026 entró en vigor el 8-10-2026;
el período impositivo 2026 se inició el 1-1-2026 y no consta cláusula que disponga lo
contrario, así que el art. 10.2 LGT excluye su aplicación al tributo devengado el 31-12-2026.
La ubicación de la novedad en la página de la AEAT (sección de «efectos desde entrada en
vigor») apoya esta lectura.

**Argumento B (aplicable al período devengado el 31-12-2026).** El RDL 29/2026, ya
convalidado, distingue **tres momentos de efectos** (1-1-2026, entrada en vigor 8-10-2026 y
1-1-2027) y situa el art. 68.6 en el **segundo**. Si las normas de ese segundo momento solo
valieran para períodos impositivos iniciados después de la entrada en vigor, no se
distinguirían de las del tercer momento (1-1-2027) para un tributo periódico de devengo anual
al 31-12; la distinción de momentos solo tiene sentido si las del segundo momento alcanzan al
período en curso, devengado el 31-12-2026.

**Estado: PENDIENTE — ninguna lectura se marca como la correcta.** El fichero `P6.json` de
cada comunidad contiene **dos declaraciones completas** (`individual_criterio_A`, sin la
deducción, y `individual_criterio_B`, con ella) y un bloque `criterio_pendiente` con
`estado: "pendiente"`, `correcto: null` y los dos argumentos. Efecto en euros: **84.000
céntimos** en cada comunidad (10 % × 840.000 de alquiler; BI 2.187.654 < 3.300.720 y base
máxima de 11.630 € no alcanzada): la cuota diferencial pasa de 4.381 / 108.995 / 25.363
(criterio A) a −79.619 / 24.995 / −58.637 (criterio B) en Madrid / Galicia / Andalucía.

**Revisión de los arts. 6.2.1 a 6.2.14 del RDL 29/2026 sobre los ocho perfiles.** De las
modificaciones del apartado 6.2, solo tres tocan los perfiles de esta tanda, y todas en P6:
**6.2.3** (modifica el art. 67.1: la deducción del art. 68.6 minora íntegra la cuota íntegra
**estatal**), **6.2.4** (añade el art. 68.6) y **6.2.13** (modifica la DT 15.3: incompatibilidad
de la DT 15.ª si se aplicó el art. 68.6 por la misma vivienda y período; P6 no ejercita la
DT 15.ª, queda solo documentado). Las demás (6.1 → DA 55.ª imputación de rentas inmobiliarias
con efectos 1-1-2026; 6.2.2 → art. 23.2; 6.2.5 → arts. 95 bis/ter; 6.2.6 a 6.2.12 → DA 5.ª,
26.ª, 50.ª, 58.ª, 62.ª, 65.ª y 66.ª; 6.2.14 → DT 38.ª) no afectan a ningún perfil de la tanda,
y las de 6.3 tienen efectos 1-1-2027.

**Corrección aplicada en esta revisión.** La rama b) del art. 68.6 (reducción de la base
máxima a partir de 23.007,20 € de BI) no la ejercita P6 (BI 2.187.654 ≤ 2.300.720, aplica la
letra a)). En el árbol documentado de la declaración criterio B el divisor del coeficiente
llevaba 100.000 en vez de 1.000 (el literal manda «multiplicar 1,163 por la diferencia», que
en céntimos es 1.163 × exceso / 1.000); se ha corregido sin cambio de resultados porque esa
rama no se toma con los hechos de P6.

## 2. Reducción del art. 20 en tributación conjunta: ¿RNT acumulado o por cónyuge? (P3) — hasta 224.172 céntimos

**Texto literal (art. 20 LIRPF, snapshot pre2027):** «Los contribuyentes con rendimientos
netos del trabajo inferiores a 19.747,5 euros […] minorarán el rendimiento neto del trabajo
en las siguientes cuantías». Y art. 84.5 LIRPF: «Las rentas de cualquier tipo obtenidas por
las personas físicas integradas en una unidad familiar que hayan optado por la tributación
conjunta serán gravadas acumuladamente».

**Lecturas:**
- **A (primaria): acumulada.** El RNT* de la unidad (4.381.051 céntimos en P3-conjunta)
  supera 19.747,50 € → no hay reducción del art. 20 en la conjunta.
- **B: por cónyuge.** Cada cónyuge computa su propia reducción sobre su RNT*: el cónyuge A
  (RNT* 2.862.783) no tiene derecho; el B (RNT* 1.518.268) tendría 672.331 céntimos
  (7.302 − 1,75 × (15.182,68 − 14.852)).

**Efecto en euros (recalculado en esta revisión sobre los JSON v2):** la lectura B reduciría
la BLG de P3-conjunta de 3.841.051 a 3.168.720 céntimos y la cuota diferencial pasaría de
245.680 / 262.457 / 292.714 a **33.806 / 38.957 / 68.542** en Madrid / Galicia / Andalucía
(efecto **211.874 / 223.500 / 224.172 céntimos**). La recomendación de P3 (conviene tributar
individual) **no cambia** en ninguna comunidad, pero el margen se reduce mucho.

**Propuesta:** lectura A, por el art. 84.5 («gravadas acumuladamente») y porque el art. 20
habla de «contribuyentes» y en conjunta la unidad presenta una sola declaración. El Manual
práctico no ha podido ser localizado (sección final): si el revisor halla allí el criterio,
que cite URL y frase literal.

## 3. Comprobación patrimonial de la DT 18.ª (art. 70.1 LIRPF en redacción de 31-12-2012) (P7) — 135.600 céntimos si fallara

**Texto literal (art. 70.1, redacción 2012, snapshot `sources/aux/2012/`):** «La aplicación de
la deducción por inversión en vivienda […] requerirá que el importe comprobado del patrimonio
del contribuyente al finalizar el período […] exceda del valor que arrojase su comprobación al
comienzo del mismo al menos en la cuantía de las inversiones realizadas, sin computar los
intereses». Art. 70.2: «no se computarán los incrementos o disminuciones de valor […] por los
elementos patrimoniales que al final […] sigan formando parte del patrimonio». La DT 18.ª.2
remite expresamente al art. 70.1 en su redacción de 2012.

**Lecturas:**
- **A (primaria): la comprobación se aplica y se supera.** Hechos de P7: patrimonio
  18.450.000 → 19.678.000 céntimos (incremento 1.228.000, declarado como ahorro nuevo, no
  revalorización, para no incurrir en la exclusión del art. 70.2) ≥ amortización 621.432.
- **B: si la comprobación se exigiera y no se cumplieras**, la deducción sería 0.

**Efecto en euros:** si fallara, **+135.600 céntimos** en la cuota diferencial de P7 en las
tres comunidades (se perderían 67.800 estatales + 67.800 autonómicas).

**Propuesta:** lectura A. Es uno de los tres criterios en estudio: **sí afecta a estas
declaraciones (P7)**, aunque con los hechos declarados la comprobación se supera. El motor
necesita implementar el art. 70.1-2012 con sus hechos de patrimonio inicial/final e inversión.

## 4. Gastos de 2.000 € (art. 19.2.f)) en tributación conjunta: ¿una vez por unidad o por cónyuge? (P3) — hasta 74.000 céntimos

**Texto literal (art. 84.2 LIRPF):** «Los importes y límites cuantitativos establecidos a
efectos de la tributación individual se aplicarán en idéntica cuantía en la tributación
conjunta, sin que proceda su elevación o multiplicación en función del número de miembros de
la unidad familiar».

**Lecturas:**
- **A (primaria): una sola vez por unidad** (en P3-conjunta se aplican 200.000 céntimos una
  vez). Coherente con el art. 84.2 («sin multiplicación»).
- **B: 2.000 € por cada cónyuge** (400.000 céntimos en total).

**Efecto en euros (recalculado en esta revisión):** la lectura B bajaría la BLG de
P3-conjunta a 3.641.051 y la cuota diferencial pasaría de 245.680 / 262.457 / 292.714 a
**173.880 / 188.657 / 218.714** en Madrid / Galicia / Andalucía (efecto **71.800 / 73.800 /
74.000 céntimos**). La recomendación de P3 no cambia.

**Propuesta:** lectura A (art. 84.2). El Manual práctico no ha podido ser localizado; la
`descripcion_hechos` de la conjunta declara la lectura adoptada y remite a esta duda (en la
tanda anterior citaba el Manual sin URL ni texto, cita que se ha retirado).

## 5. Galicia, art. 5.Tres.2.b): «la deducción se incrementará en 250 euros adicionales por cada hijo/a» (P5-Galicia) — 25.000 / 50.000 céntimos

**Texto literal (art. 5.Tres.2 TR Galicia, snapshot `sources/ccaa/2026/galicia/`):** «b) en el
resto de los casos, la deducción se incrementará en 250 euros adicionales por cada hijo/a»,
tras el apartado a) que fija 250 € «en caso de que se trate de familias de hasta dos hijos/as».

**Lecturas (P5-Galicia, 3 hijos; deducción primaria aplicada: 50.000 céntimos):**
- **A (primaria): 250 € + 250 € por cada hijo que excede de dos** → 50.000 céntimos.
- **B: 250 € por cada hijo** (sin base) → 75.000 céntimos.
- **C: 250 € + 250 € por cada hijo** (incluidos los dos primeros) → 100.000 céntimos.

**Efecto en euros:** B supondría **−25.000** y C **−50.000 céntimos** en la cuota diferencial
de P5-Galicia respecto de la primaria (la deducción no está topada por la cuota en este perfil).

**Propuesta:** lectura A (el «incremento» se entiende sobre la cuantía del apartado a)), marcada
en el paso `gal_tres2_familia_numerosa`. El manual autonómico de deducciones de la AEAT no ha
podido ser localizado (sección final).

## 6. Galicia, art. 5.Cinco.b): «Que ambos padres realicen una actividad…» en familia monoparental (P4-Galicia) — 40.000 céntimos

**Texto literal:** «b) Que ambos padres realicen una actividad por cuenta propia o ajena por la
que estén dados de alta en el régimen correspondiente de la Seguridad Social o mutualidad».

**Lecturas:**
- **A (primaria): lectura finalista extensiva a familias monoparentales** (la finalidad es
  conciliar trabajo y cuidado; en P4 solo existe un progenitor, que trabaja todo el año).
- **B: lectura literal estricta** (exige dos padres trabajadores) → la deducción no aplicaría.

**Efecto en euros:** la lectura B supondría **+40.000 céntimos** en la cuota diferencial de
P4-Galicia (se perdería la deducción de 400 € aplicada en `gal_cinco_cuidado_menores`).

**Propuesta:** lectura A, señalada en los `requisitos` del paso `gal_cinco_cuidado_menores`.
El manual autonómico de deducciones no ha podido ser localizado (sección final).

## 7. DT 18.ª: porcentaje del tramo autonómico cuando la CCAA no ha aprobado uno propio (P7) — 9.040 céntimos por punto

**Texto literal (art. 78.2.a) LIRPF redacción 2012, vía DT 18.ª.2):** «Si la Comunidad Autónoma
no hubiese aprobado los porcentajes a que se refiere el apartado anterior, serán de aplicación
los siguientes: a) Con carácter general el 7,5 por ciento». La DT 18.ª.2 añade «sin perjuicio de
los porcentajes de deducción que conforme a lo dispuesto en la Ley 22/2009 hayan sido aprobados
por la Comunidad Autónoma».

**Lecturas:**
- **A (primaria): 7,5 % supletorio**, porque en las leyes autonómicas fijadas
  (`sources/ccaa/2026/{madrid,galicia,andalucia}/`) no consta porcentaje aprobado para este tramo.
- **B: un porcentaje propio aprobado por norma autonómica no fijada en `sources/`** (las leyes
  están fijadas con `last_updated` 2026-07-11 Madrid, 2026-03-27 Galicia, 2026-01-01 Andalucía;
  normas posteriores con efectos 2026 no constan).

**Efecto en euros:** cada punto porcentual de diferencia sobre la base de 904.000 céntimos son
**9.040 céntimos** en la cuota diferencial de P7.

**Propuesta:** lectura A, documentada en el paso `deduccion_vivienda_habitual_dt18_autonomica`.

## 8. Conflicto de fuentes: art. 96.3 LIRPF (15.876 €) frente a art. 61.3.A)2.º RIRPF (15.000 €) — 0 céntimos en esta tanda

**Textos literales.** Art. 96.3.a) LIRPF (snapshot pre2027): el límite de 22.000 € se reduce a
**15.876 €** cuando hay más de un pagador y la suma de lo percibido del segundo y restantes
supera 1.500 €. Art. 61.3.A)2.º RIRPF (snapshot pre2027, `sources/lirpf_35_2006/2026/pre2027/BOE-A-2007-6820.pre2027-42269705b9fe.md`):
fija **15.000 €** para el mismo supuesto.

**Lecturas:**
- **A (primaria): prevalece la ley por rango** (art. 96.3 LIRPF, 15.876 €); el reglamento no
  puede contradecir la ley.
- **B: aplicar el límite del reglamento** (15.000 €), por ser la norma desarrollada.

**Efecto en euros:** **0 céntimos en esta tanda**: P2 (RIT 1.850.000) y P3-conjunta
(4.684.690) superan ambos límites, así que la obligación de declarar no cambia con ninguna
lectura. El bloque `obligacion_declarar` de los supuestos multipagador lleva
`limite_alternativo_rirpf_centimos: 1500000`, el texto de la discrepancia y
`sensible_a_discrepancia` (recalculado por `verificar.py`), para que el motor resuelva
explícitamente el conflicto de rango en vez de heredarlo en silencio. Detectado en el repaso
del RIRPF de esta revisión (antes no estaba documentado).

## 9. DA 61.ª: fórmula del límite «parte de la suma de las cuotas íntegras que proporcionalmente corresponda» — 0 céntimos en esta tanda (duda real de fórmula)

**Texto literal (DA 61.ª.1, párrafo final, redacción 2026 por RDL 5/2026):** «El importe de la
deducción no podrá exceder de la parte de la suma de las cuotas íntegras estatal y autonómica
que proporcionalmente corresponda a los rendimientos netos del trabajo […] computados para la
determinación de las bases liquidables». La ley no desarrolla la proporcionalidad.

**Lecturas:** fórmula primaria declarada: `(CI_estatal + CI_autonómica) × RNT computado en base
/ base liquidable total`. Alternativas: aplicar el límite sobre cada cuota por separado, o sin
prorrateo (límite = suma de cuotas íntegras).

**Efecto en euros:** **0 céntimos en estas declaraciones**. En P2 la proporción es del 100 %
(RNT en base = BL total) y el límite no recorta (30.969 ≤ cuotas íntegras). En P3-cónyuge B las
cuotas íntegras son 0 (BLG < mínimo), así que el límite es 0 bajo cualquier fórmula y recorta la
DA 61.ª de 59.089 a 0: ahí lo que recorta es la existencia del límite, no su fórmula.

**Propuesta:** fórmula primaria declarada en el paso `deduccion_da61_rendimientos_del_trabajo`;
el motor deberá fijar una fórmula única y documentarla.

## 10. Tope del 30 % del art. 52.1.a) en previsión social: base antes o después de la reducción del art. 20 (criterio en estudio) — 0 céntimos aquí

**Texto literal (art. 52.1 LIRPF):** «se aplicará la menor de las cantidades siguientes: a) El
30 por 100 de la suma de los rendimientos netos del trabajo y de actividades económicas
percibidos individualmente en el ejercicio. b) 1.500 euros anuales».

**Lecturas:** base del 30 % = RNT del art. 19 (primaria, antes de la reducción del art. 20) o
RNT ya minorado por el art. 20. Además, «percibidos individualmente» sugiere cómputo por
persona en tributación conjunta.

**Efecto en euros:** **0 céntimos en esta tanda**: en P8 el 30 % del RNT (1.221.431 céntimos)
supera con creces el tope de 150.000 bajo cualquier lectura, así que el límite operativo es
siempre el tope absoluto de 1.500 €. **Este criterio en estudio no afecta a la tanda.**
Perfil frontera propuesto para fijarlo: RNT* = 1.000.000 céntimos con reducción del art. 20
aplicable, donde las lecturas dan 98.433 frente a 150.000 céntimos de límite.

**Corrección aplicada en esta revisión (art. 52.2 LIRPF):** la nota del paso de P8 decía que
«el exceso sobre el límite puede reducirse en los 5 ejercicios siguientes». El literal del
art. 52.2 solo permite ese arrastre para las cantidades no reducidas «por insuficiencia de la
base imponible o por aplicación del límite porcentual establecido en el apartado 1 anterior»,
**no** por el tope absoluto de 1.500 €. En P8 el límite operativo es el tope absoluto, así que
los 50.000 céntimos de aportación sobrantes (2.000 − 1.500 €) **no son arrastrables**; la nota
del paso se ha corregido en consecuencia. Regla que el motor debe implementar tal cual.

**Propuesta:** base = RNT del art. 19 (parámetro `art52_limite_30_pct` sobre el paso
`rendimiento_neto_trabajo`).

## 11. Orden de compensación de la base imponible del ahorro (art. 49) (criterio en estudio) — 0 céntimos aquí

**Texto literal (art. 49.1 LIRPF):** primero se compensan «exclusivamente entre sí» los
rendimientos del capital mobiliario (letra a)); si queda saldo negativo «se compensará con el
saldo positivo de las rentas previstas en la letra b) […] con el límite del 25 por ciento de
dicho saldo positivo», y el remanente «se compensará en los cuatro años siguientes en el mismo
orden».

**Lecturas:** el orden a)-b) con límite del 25 % y arrastre de 4 años es el literal; la duda
habitual es si el límite del 25 % se aplica antes o después de otras compensaciones y cómo se
ordena con las ganancias patrimoniales de otros períodos.

**Efecto en euros:** **0 céntimos en esta tanda**: ningún perfil tiene rentas del ahorro
(todas las bases del ahorro son 0). **Este criterio en estudio no afecta a la tanda.**
Perfil propuesto para la extensión: componente de ahorro con rendimientos de capital mobiliario
negativos y ganancias patrimoniales positivas mezcladas, para fijar el orden y el límite del 25 %.

**Propuesta:** implementar el orden literal a) → b) con límite del 25 % y arrastre de 4 años.

## 12. Art. 81 bis.2: cuya cotización computa en el límite — 0 céntimos aquí

**Textos literales.** Art. 81 bis.2 LIRPF: «tendrán como límite para cada una de las deducciones
[…] las cotizaciones y cuotas totales a la Seguridad Social y Mutualidades devengadas en cada
período impositivo. [… ] se computarán las cotizaciones y cuotas por sus importes íntegros, sin
tomar en consideración las bonificaciones». RIRPF art. 60 bis.1 (snapshot pre2027): el límite
son las cotizaciones «devengadas en cada período impositivo **con posterioridad al momento en
que se cumplan tales requisitos**», aplicado «de forma independiente respecto de cada uno de
ellos» cuando hay varios ascendientes o descendientes con discapacidad, y «en caso de familias
numerosas, los incrementos de la deducción a que se refiere la letra c) […] no se tendrá en
cuenta a efectos del citado límite».

**Lecturas:** cuota del trabajador (primaria) frente a suma de cuotas de empresa y trabajador;
y, sobre el momento, cotizaciones de todo el período frente a las devengadas solo después de
cumplirse los requisitos.

**Efecto en euros:** **0 céntimos con los hechos de esta tanda**: en P5 los requisitos se
cumplen todo el año y las cotizaciones del trabajador (249.584 céntimos) superan cada deducción
(120.000) bajo cualquier lectura; la lectura alternativa (empresa + trabajador) también las
superaría. Cambiaría en perfiles de renta baja o con requisitos cumplidos a mitad de año.

**Propuesta:** cuota del trabajador devengada con posterioridad al cumplimiento de los
requisitos, por importes íntegros, aplicada independientemente por persona y con los
incrementos de la letra c) fuera del límite (pasos `deduccion_81bis_*`, parámetros
`cotizaciones_ss_trabajador` y `art81bis_meses_*`).

## 13. Prorrateo del mínimo por descendientes en P3-Madrid: redondeo por descendiente o sobre la suma — 1 céntimo

En tributación individual con dos progenitores, el mínimo por descendientes se prorratea al 50 %
(art. 61.1 LIRPF). Con cuantías autonómicas de Madrid (2.575,85 € y 2.897,83 €), prorratear
cada descendiente y redondear da 869.350 céntimos; sumar y dividir entre dos da 869.349.

**Efecto en euros:** **1 céntimo** en el mínimo autonómico de P3-Madrid (individual A y B) y en
consecuencia en su cuota íntegra autonómica. **Propuesta (primaria):** prorrateo y redondeo por
descendiente (cada mínimo es una magnitud legal propia), marcado en las notas de
`minimo_personal_y_familiar_autonomico`.

## 14. Riesgo de cobertura (no es una lectura): vigencia de los ficheros fijados en `sources/`

Las leyes de Madrid, Galicia y Andalucía están fijadas con `last_updated` 2026-07-11,
2026-03-27 y 2026-01-01 respectivamente. Normas autonómicas posteriores con efectos en 2026 no
constan en `sources/`. **Efecto en euros: no cuantificable** con la información disponible; se
señala como riesgo de cobertura, no como elección silenciosa. Lo mismo aplica a la LIRPF y al
RIRPF: se han usado los snapshots `pre2027` porque los ficheros consolidados ya incorporan
reformas con efectos 1-1-2027 (DA 61.ª con importes de 2027, arts. 24, 85 y 100.11 LIRPF;
retención del art. 86.3 RIRPF vía RDL 38/2026).

---

# Resueltas en esta revisión (ya no son dudas abiertas)

## R1. Meses de la deducción por maternidad y del incremento por guardería (P4) — resuelta por el RIRPF art. 60

**Texto literal (RIRPF art. 60, snapshot pre2027 `sources/lirpf_35_2006/2026/pre2027/BOE-A-2007-6820.pre2027-42269705b9fe.md`):**
- art. 60.2.1.ª: «La determinación de los hijos se realizará de acuerdo con su situación el
  último día de cada mes»;
- art. 60.2.2.ª: «A los efectos del cálculo de la deducción, se computará el mes
  correspondiente al momento en el que se cumplan los requisitos previstos en el apartado 1 del
  artículo 81 de la Ley del Impuesto»;
- art. 60.2.3.ª: «A los efectos del incremento de la deducción por maternidad, los meses a
  tomar en consideración serán exclusivamente aquéllos en los que los gastos abonados se
  efectúen por mes completo»;
- art. 60.1: el incremento «tendrá como límite anual para cada hijo el importe anual total del
  gasto efectivo no subvencionado satisfecho en dicho período a la guardería o centro educativo
  en relación con ese hijo, **sea o no por meses completos**».

**Aplicación en P4 (hijo nacido el 15-03-2026; guardería con gasto por mes completo de
abril a diciembre):** para la deducción base cuentan **10 meses** (marzo-diciembre: el último
día de marzo el hijo ya existe y marzo es el mes en que se cumplen los requisitos) →
1.200 € × 10/12 = **100.000 céntimos**; para el incremento solo los **9 meses** de gasto por
mes completo (abril-diciembre) → min(1.000 € × 9/12, gasto anual 3.412 €) = **75.000
céntimos** (el límite anual es el gasto total del período, no prorrateado). Corrección
aplicada respecto de la tanda anterior: **−10.000 céntimos** en la cuota diferencial de P4 en
las tres comunidades (la base pasó de 90.000 a 100.000; el incremento no cambió). Los pasos
`deduccion_por_maternidad_base` e `deduccion_por_maternidad_incremento_guarderia` citan ya el
RIRPF art. 60 con estos literales.

## R2. Categoría de familia numerosa de P5 — resuelta rediseñando los hechos

En la tanda anterior los hechos declaraban título «general» cuando la clasificación legal
podría ser «especial» (un hijo con discapacidad computaba como dos, art. 4.3 Ley 40/2003). Se
han **rediseñado los hechos** para que la categoría sea indiscutible y coincida con el título:
tres hijos **sin discapacidad** (arts. 2.1 y 4.1.b) de la Ley 40/2003, redacción publicada el
09-05-2023, https://www.boe.es/buscar/act.php?id=BOE-A-2003-21052&p=20230509: familia numerosa
de categoría **general** con tres hijos) y la persona con discapacidad pasa a ser un
**ascendente** (abuelo de 78 años con discapacidad del 45 %), que no computa como hijo a
efectos del art. 4.3. Se conserva lo que el perfil debe probar: mínimos de los arts. 58 a 60
(descendientes; ascendiente mayor de 75 años con discapacidad), deducción del art. 81 bis en
sus letras **b)** (ascendiente con discapacidad) y **c)** (familia numerosa), deducciones
autonómicas, y al menos un límite que recorta (en P5 recortan `mad_art14` y `and_art14`, que
quedan en 0 por su límite de base imponible). Los resultados numéricos de P5 no cambiaron
respecto de la tanda anterior (la discapacidad se trasladó del hijo al abuelo y el total del
art. 81 bis se mantiene en 240.000 céntimos, ahora letra b) + c)).

## R3. Repaso del RIRPF realizado en esta revisión (arts. 60, 60 bis, 61, 51 y 20)

Sobre el snapshot pre2027 del RIRPF se repasaron íntegramente:
- **art. 60** (maternidad): reglas de meses y límite del incremento → corrección R1.
- **art. 60 bis** (81 bis): meses por situación el último día de cada mes (2.1.ª), límite en
  cotizaciones devengadas con posterioridad al cumplimiento de los requisitos, por importes
  íntegros sin bonificaciones, independiente por persona, e incrementos de la letra c) fuera
  del límite (1) → la implementación de P5 ya lo reflejaba; queda como duda 12 solo la lectura
  de *cuya* cotización computa (0 € aquí).
- **art. 61** (obligación de declarar): 22.000 € con un pagador; con varios, **15.000 €**
  (61.3.A)2.º) frente a los **15.876 €** del art. 96.3 LIRPF → nueva **duda 8**; el art. 61.4
  sustenta la nota de presentación voluntaria de P3-cónyuge B (devolución de retenciones).
- **art. 51** (reducciones de previsión social): desarrollo reglamentario sin efectos
  numéricos adicionales en la tanda; el arrastre de excesos es del art. 52.2 LIRPF y se ha
  corregido su nota en P8 (duda 10).
- **art. 20 LIRPF**: no tiene desarrollo reglamentario del lado de la declaración (el RIRPF
  solo lo desarrolla del lado de la retención, art. 82.d)); los arts. 54 a 57 RIRPF están
  suprimidos y el art. 53 trata solo adopciones. Ninguna corrección numérica procede de ahí.

---

# El Manual práctico de la AEAT no ha podido ser localizado

Se intentó obtener el criterio del **Manual práctico de Renta 2025** (el de 2026 aún no está
publicado) y del manual de deducciones autonómicas para las dudas 2, 4, 5 y 6. URLs
intentadas:

- Capítulo del manual por secciones:
  `https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c03-rendimientos-trabajo/rendimiento-neto-trabajo-integrar-base-imponible/fase-3-determinacion-rendimiento-neto-reducido.html`
  → devuelve solo la carcasa de navegación JavaScript, sin el texto del capítulo.
- PDF del manual:
  `https://sede.agenciatributaria.gob.es/static_files/Sede/Biblioteca/Manual/Practicos/IRPF/IRPF-2025/ManualRenta2025Parte1_es_es.pdf`
  → dentro del límite de lectura de la herramienta (32.793 caracteres) solo se alcanza el
  índice, no el cuerpo.

**Consecuencia:** no se cita el Manual como fuente en ningún paso ni parámetro (la cita que la
tanda anterior hacía en la duda de los 2.000 € en conjunta, sin URL ni texto, se ha retirado de
la `descripcion_hechos` de P3-conjunta). Las dudas 2, 4, 5 y 6 quedan abiertas con sus
argumentos estatutarios y sus efectos cuantificados. Si el revisor localiza el criterio en el
Manual, debe citar la **URL exacta y la frase literal**; las respuestas sintetizadas de
buscadores web no se han aceptado como fuente por no ser verificables contra el texto legal.
