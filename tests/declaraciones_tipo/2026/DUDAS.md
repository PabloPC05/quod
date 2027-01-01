# DUDAS — ambigüedades jurídicas de las declaraciones tipo 2026

Cada duda se documenta con el texto literal, las lecturas posibles, el efecto en euros
sobre las 24 declaraciones entregadas y la lectura adoptada («primaria») en los JSON.
Ordenadas de mayor a menor importancia económica. Los importes se dan en céntimos
(100 céntimos = 1 €). Ninguna lectura se ha elegido en silencio: la primaria queda
marcada en el paso correspondiente de cada JSON y las alternativas están aquí cuantificadas.

Los tres criterios que el encargo indica que están en estudio señalizan expresamente:
**tope del 30 % en previsión social (duda 11: no afecta, 0 €), orden de compensación del
ahorro (duda 12: no afecta, 0 €) y comprobación patrimonial de la DT 18.ª (duda 3: sí afecta
a P7, aunque los hechos declarados la superan).**

---

## 1. Reducción del art. 20 en tributación conjunta: ¿RNT acumulado o por cónyuge?

**Texto literal (art. 20 LIRPF, snapshot pre2027):** «Los contribuyentes con rendimientos
netos del trabajo inferiores a 19.747,5 euros […] minorarán el rendimiento neto del trabajo
en las siguientes cuantías». Y art. 84.5 LIRPF: «Las rentas de cualquier tipo obtenidas por
las personas físicas integradas en una unidad familiar que hayan optado por la tributación
conjunta serán gravadas acumuladamente».

**Lecturas:**
- **A (primaria): acumulada.** El RNT* de la unidad (4.381.051 céntimos en P3-conjunta)
  supera 19.747,50 € → no hay reducción del art. 20 en la conjunta.
- **B: por cónyuge.** Cada cónyuge computes su propia reducción: el cónyuge A (RNT*
  2.862.783) no tiene derecho; el B (RNT* 1.518.268) tendría 672.331 céntimos de reducción.

**Efecto en euros:** en P3-conjunta la lectura B reduciría la BLG de 3.841.051 a 3.168.720
céntimos y la cuota diferencial bajaría **211.874 céntimos en Madrid, 223.500 en Galicia y
224.172 en Andalucía** (CD conjunta pasaría de 245.680/262.457/292.714 a 33.806/38.957/68.542).
La recomendación de P3 (conviene tributar individual) **no cambia** en ninguna comunidad,
pero el margen se reduce mucho (de ~305.037 a ~93.163 céntimos en Madrid).

**Propuesta:** lectura A, por el art. 84.5 («gravadas acumuladamente») y porque el art. 20
habla de «contribuyentes» y en conjunta la unidad presenta una sola declaración. Se señala
en la nota del paso `minimo_personal_y_familiar_*` y en `descripcion_hechos` de la conjunta.

## 2. Categoría de familia numerosa de P5: título reconocido «general» frente a clasificación legal posiblemente «especial»

**Texto literal (art. 4 Ley 40/2003, redacción publicada el 09-05-2023, vigente en 2026;
la ley no está en `sources/`: https://www.boe.es/buscar/act.php?id=BOE-A-2003-21052&p=20230509):**
«2. No obstante, las unidades familiares con cuatro hijos se clasificarán en la categoría
especial cuando sus ingresos anuales […] divididos por el número de miembros […], no superen
[…] el 75 por ciento del salario mínimo interprofesional […]». «3. Cada hijo discapacitado
[…] computará como dos para determinar la categoría».

**Lecturas:**
- **A (primaria): la categoría que acredita el título reconocido.** El hecho declarado es que
  ostenta título de categoría **general** en vigor a 31-12-2026, y las normas de deducción
  se remiten al título (p. ej. art. 5.2 de la Ley 5/2021 de Andalucía: título «que acredite
  condición y categoría»).
- **B: clasificación legal fresca.** Con 3 hijos reales, uno con discapacidad del 45 % que
  computa como dos (art. 4.3), la unidad tiene **cuatro hijos computables**; si los ingresos
  por miembro (≈ 8.200–8.500 €/año con los hechos de P5) no superan el 75 % del SMI, el
  art. 4.2 la clasificaría como **especial**.

**Efecto en euros si la categoría fuera especial:** deducción del art. 81 bis.1.c) al 200 %
(240.000 en vez de 120.000 céntimos: **+120.000**); Madrid art. 13 bis al 100 % de la cuota
íntegra autonómica en vez del 50 % (**+77.913**); Galicia art. 5.Tres.2 con base de 400 € en
vez de 250 € (**+15.000**, bajo la lectura A de la duda 6); Andalucía art. 14 seguiría en 0
por el límite de BI. Total: **−197.913 céntimos en P5-Madrid, −135.000 en P5-Galicia y
−120.000 en P5-Andalucía** (la cuota diferencial sería más negativa).

**Propuesta:** lectura A (el título reconocido es el hecho y las normas se remiten a él), con
la alternativa B cuantificada aquí y señalada en las notas de los pasos `deduccion_81bis_familia_numerosa`
y `minimo_personal_y_familiar_*`. Conviene que el motor resuelva la categoría desde el título
declarado, no desde un recálculo del art. 4.

## 3. Comprobación patrimonial de la DT 18.ª (art. 70.1 LIRPF en redacción de 31-12-2012)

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

## 4. Vigencia en 2026 de la deducción estatal por alquiler (art. 68.6, añadido por el RDL 29/2026)

**Texto literal (art. 68.6 LIRPF):** «Los contribuyentes cuya base imponible sea inferior a
33.007,20 euros anuales podrán deducirse el 10 por ciento de las cantidades satisfechas […]
por el alquiler de su vivienda habitual», con nota «Se añade el apartado 6 por el art. 6.2.4
del Real Decreto-ley 29/2026, de 6 de octubre». Art. 10.2 LGT: «Salvo que se disponga lo
contrario, las normas tributarias no tendrán efecto retroactivo y se aplicarán […] a los
demás tributos cuyo período impositivo se inicie desde ese momento».

**Lecturas:**
- **A (primaria): no aplicable al período 2026.** El RDL 29/2026 entró en vigor en octubre de
  2026; el período impositivo 2026 se inició el 1-1-2026, y no consta cláusula de retroactividad.
  La página de la AEAT situa la novedad entre las de «efectos desde entrada en vigor del RDL
  29/2026 (8 de octubre de 2026)»: https://sede.agenciatributaria.gob.es/Sede/irpf/novedades-impuesto/novedades-normativa-2026/real-decreto-ley-29-2026.html
- **B: aplicable a 2026** (lectura extensiva de «novedades 2026»).

**Efecto en euros:** si fuera aplicable, P6 tendría una deducción estatal adicional de
10 % × 840.000 = **84.000 céntimos** (BI 2.187.654 < 3.300.720; base máxima 11.630 € no
alcanzada), integra estatal, en las tres comunidades (CD bajaría 84.000 céntimos).

**Propuesta:** lectura A (art. 10.2 LGT + ubicación en la página de la AEAT). El paso
`deduccion_alquiler_art68_6_estatal` documenta la no aplicación con valor 0 y remite a esta duda.

## 5. Gastos de 2.000 € (art. 19.2.f)) en tributación conjunta: ¿una vez por unidad o por cónyuge?

**Texto literal (art. 84.2 LIRPF):** «Los importes y límites cuantitativos establecidos a
efectos de la tributación individual se aplicarán en idéntica cuantía en la tributación
conjunta, sin que proceda su elevación o multiplicación en función del número de miembros de
la unidad familiar».

**Lecturas:**
- **A (primaria): una sola vez por unidad** (4.181.051 − 200.000 = RNT 3.981.051… en P3-conjunta
  se aplica 200.000 céntimos una vez). Coherente con el art. 84.2 («sin multiplicación») y con
  el criterio del Manual práctico de Renta de la AEAT (sede.agenciatributaria.gob.es; el
  contenido del manual es dinámico y no archivable automáticamente: se anota la sede como fuente).
- **B: 2.000 € por cada cónyuge** (400.000 céntimos en total).

**Efecto en euros:** la lectura B bajaría la BLG de P3-conjunta a 3.641.051 y la cuota
diferencial **71.800 céntimos en Madrid, 73.800 en Galicia y 74.000 en Andalucía**. La
recomendación de P3 no cambia.

**Propuesta:** lectura A (art. 84.2).

## 6. Galicia, art. 5.Tres.2.b): «la deducción se incrementará en 250 euros adicionales por cada hijo/a»

**Texto literal (art. 5.Tres.2 TR Galicia, snapshot `sources/ccaa/2026/galicia/`):** «b) en el
resto de los casos, la deducción se incrementará en 250 euros adicionales por cada hijo/a»,
tras el apartado a) que fija 250 € «en caso de que se trate de familias de hasta dos hijos/as».

**Lecturas (P5-Galicia, 3 hijos):**
- **A (primaria): 250 € + 250 € por cada hijo que excede de dos** → 50.000 céntimos.
- **B: 250 € por cada hijo** (sin base) → 75.000 céntimos.
- **C: 250 € + 250 € por cada hijo** (incluidos los dos primeros) → 100.000 céntimos.

**Efecto en euros:** B supondría **−25.000** y C **−50.000 céntimos** en la cuota diferencial
de P5-Galicia respecto de la primaria.

**Propuesta:** lectura A (el «incremento» se entiende sobre la cuantía del apartado a)), marcada
en el paso `gal_tres2_familia_numerosa`.

## 7. Galicia, art. 5.Cinco.b): «Que ambos padres realicen una actividad…» en familia monoparental

**Texto literal:** «b) Que ambos padres realicen una actividad por cuenta propia o ajena por la
que estén dados de alta en el régimen correspondiente de la Seguridad Social o mutualidad».

**Lecturas:**
- **A (primaria): lectura finalista extensiva a familias monoparentales** (la finalidad es
  conciliar trabajo y cuidado; en P4 solo existe un progenitor, que trabaja todo el año).
- **B: lectura literal estricta** (exige dos padres trabajadores) → la deducción no aplicaría.

**Efecto en euros:** la lectura B supondría **+40.000 céntimos** en la cuota diferencial de
P4-Galicia (se perdería la deducción de 400 €).

**Propuesta:** lectura A, señalada en los `requisitos` del paso `gal_cinco_cuidado_menores`.

## 8. Art. 81: cómputo de meses de la deducción por maternidad (mes del nacimiento)

**Texto literal (art. 81.3 LIRPF):** la deducción «se calculará de forma proporcional al número
de meses en que se cumplan de forma simultánea los requisitos[…]», y el art. 81.1 exige ser
madre trabajadora con hijo menor de tres años con derecho al mínimo.

**Lecturas (P4, hijo nacido el 15-03-2026):**
- **A (primaria): meses posteriores al cumplimiento de los requisitos** → 9 meses
  (abril–diciembre) → 90.000 + 75.000 = 165.000 céntimos.
- **B: incluir el mes del nacimiento** → 10 meses → 100.000 + 83.333 = 183.333 céntimos.

**Efecto en euros:** la lectura B daría **−18.333 céntimos** más de deducción en P4 (las tres
comunidades).

**Propuesta:** lectura A, marcada en el paso `deduccion_por_maternidad_base`.

## 9. DT 18.ª: porcentaje del tramo autonómico cuando la CCAA no ha aprobado uno propio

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

## 10. DA 61.ª: fórmula del límite «parte de la suma de las cuotas íntegras que proporcionalmente corresponda»

**Texto literal (DA 61.ª.1, párrafo final, redacción 2026 por RDL 5/2026):** «El importe de la
deducción no podrá exceder de la parte de la suma de las cuotas íntegras estatal y autonómica
que proporcionalmente corresponda a los rendimientos netos del trabajo […] computados para la
determinación de las bases liquidables». La ley no desarrolla la proporcionalidad.

**Lecturas:** fórmula primaria declarada: `(CI_estatal + CI_autonómica) × RNT computado en base
/ base liquidable total`. Alternativas: aplicar el límite sobre cada cuota por separado, o sin
prorrateo (límite = suma de cuotas íntegras).

**Efecto en euros:** **0 céntimos en estas 24 declaraciones**. En P2 la proporción es del 100 %
(RNT en base = BL total) y el límite no recorta (30.969 ≤ cuotas íntegras). En P3-conyuge B las
cuotas íntegras son 0 (BLG < mínimo), así que el límite es 0 bajo cualquier fórmula y recorta la
DA 61.ª de 59.089 a 0: ahí el que recorta es la existencia del límite, no su fórmula.

**Propuesta:** fórmula primaria declarada en el paso `deduccion_da61_rendimientos_del_trabajo`;
el motor deberá fijar una fórmula única y documentarla.

## 11. Tope del 30 % del art. 52.1.a) en previsión social: base antes o después de la reducción del art. 20

**Texto literal (art. 52.1 LIRPF):** «se aplicará la menor de las cantidades siguientes: a) El
30 por 100 de la suma de los rendimientos netos del trabajo y de actividades económicas
percibidos individualmente en el ejercicio. b) 1.500 euros anuales».

**Lecturas:** base del 30 % = RNT del art. 19 (primaria, antes de la reducción del art. 20) o
RNT ya minorado por el art. 20. Además, «percibidos individualmente» sugiere cómputo por
persona en tributación conjunta.

**Efecto en euros:** **0 céntimos en estas 24 declaraciones**: en P8 el 30 % del RNT
(1.221.431 céntimos) supera con creces el tope de 150.000 bajo cualquier lectura, así que el
tope operativo es siempre el de 1.500 €. **Este criterio en estudio no afecta a la tanda.**
Perfil frontera propuesto para fijarlo: RNT* = 1.000.000 céntimos con reducción del art. 20
aplicable, donde las lecturas dan 98.433 frente a 150.000 céntimos de límite.

**Propuesta:** base = RNT del art. 19 (parámetro `art52_limite_30_pct` sobre el paso
`rendimiento_neto_trabajo`).

## 12. Orden de compensación de la base imponible del ahorro (art. 49)

**Texto literal (art. 49.1 LIRPF):** primero se compensan «exclusivamente entre sí» los
rendimientos del capital mobiliario (letra a)); si queda saldo negativo «se compensará con el
saldo positivo de las rentas previstas en la letra b) […] con el límite del 25 por ciento de
dicho saldo positivo», y el remanente «se compensará en los cuatro años siguientes en el mismo
orden».

**Lecturas:** el orden a)-b) con límite del 25 % y arrastre de 4 años es el literal; la duda
habitual es si el límite del 25 % se aplica antes o después de otras compensaciones y cómo se
ordena con las ganancias patrimoniales de otros períodos.

**Efecto en euros:** **0 céntimos en estas 24 declaraciones**: ningún perfil tiene rentas del
ahorro (todas las bases del ahorro son 0). **Este criterio en estudio no afecta a la tanda.**
Perfil propuesto para la extensión: componente de ahorro con rendimientos de capital mobiliario
negativos y ganancias patrimoniales positivas mezcladas, para fijar el orden y el límite del 25 %.

**Propuesta:** implementar el orden literal a) → b) con límite del 25 % y arrastre de 4 años.

## 13. Art. 20: base de la que se minora la reducción

**Texto literal:** «minorarán el rendimiento neto del trabajo en las siguientes cuantías», con
aclaración final: «A estos efectos, el rendimiento neto del trabajo será el resultante de
minorar el rendimiento íntegro en los gastos previstos en las letras a), b), c), d) y e) del
artículo 19.2» (es decir, sin los 2.000 € de la f)).

**Lecturas:** la reducción se calcula sobre el RNT* (sin 2.000 €) —no hay duda— y se resta del
RNT del art. 19 (primaria, con los 2.000 € ya deducidos) o del RNT* antes de aplicar los 2.000 €.

**Efecto en euros:** **0 céntimos**: la resta conmuta (RNT* − 2.000 € − reducción = RNT* −
reducción − 2.000 €) y en P2 y P3-B ningún saldo toca el suelo de cero. Solo podría importar la
posición del suelo «el saldo resultante no podrá ser negativo» en rentas muy bajas no presentes.

**Propuesta:** resta sobre el RNT del art. 19 con suelo en cero (paso `rendimiento_neto_reducido`).

## 14. Art. 81 bis.2: límite de «las cotizaciones y cuotas totales a la Seguridad Social"

**Texto literal:** «tendrán como límite para cada una de las deducciones […] las cotizaciones y
cuotas totales a la Seguridad Social y Mutualidades devengadas en cada período impositivo. […]
se computarán las cotizaciones y cuotas por sus importes íntegros, sin tomar en consideración
las bonificaciones».

**Lecturas:** cuota del trabajador (primaria) frente a suma de cuotas de empresa y trabajador.

**Efecto en euros:** **0 céntimos con los hechos de esta tanda**: en P5 las cotizaciones del
trabajador (249.584 céntimos) superan cada deducción (120.000), y la lectura alternativa
(empresa + trabajador) también las superaría. Cambiaría en perfiles de renta baja.

**Propuesta:** cuota del trabajador, aplicada independientemente por deducción (paso
`deduccion_81bis_*`).

## 15. Arts. 64 y 75: base de la minoración por mínimo en anualidades por alimentos

**Texto literal (art. 64):** «La cuantía total resultante se minorará en el importe derivado de
aplicar la escala […] a la parte de la base liquidable general correspondiente al mínimo personal
y familiar incrementado en 1.980 euros anuales, sin que pueda resultar negativa».

**Lecturas:** el incremento de 1.980 € es statutory (no hay duda); la única lectura razonable de
«la parte de la BLG correspondiente» es `min(MPF + 1.980 €, BLG)`.

**Efecto en euros:** **0 céntimos de ambigüedad real en esta tanda** (en P8, MPF + 1.980 € =
753.000 < BLG 3.921.437, así que el tope no recorta). Se documenta para que el motor no olvide
el incremento de 1.980 €.

## 16. Vigencia de los ficheros autonómicos fijados en `sources/`

Las leyes de Madrid, Galicia y Andalucía están fijadas con `last_updated` 2026-07-11,
2026-03-27 y 2026-01-01 respectivamente. Normas autonómicas posteriores con efectos en 2026 no
constan en `sources/`. **Efecto en euros: no cuantificable** con la información disponible; se
señala como riesgo de cobertura, no como elección silenciosa. Lo mismo aplica a la LIRPF: se ha
usado el snapshot `pre2027` porque el fichero consolidado ya incorpora reformas con efectos
1-1-2027 (DA 61.ª con importes de 2027, arts. 24, 85 y 100.11).

## 17. Normas remitidas que no están en `sources/` (fuentes en línea usadas)

- **Ley 40/2003 (familias numerosas):** no está en `sources/`. Fuente usada:
  https://www.boe.es/buscar/act.php?id=BOE-A-2003-21052 con la redacción publicada el
  09-05-2023 (`&p=20230509`), vigente durante 2026 (la actualización de 11-11-2026 corresponde
  al RDL 35/2026, con efectos 1-1-2027). Afecta a la duda 2.
- **Página de la AEAT sobre el RDL 29/2026** (vigencia del art. 68.6): URL en la duda 4.
- **Manual práctico de Renta de la AEAT** (criterio de los 2.000 € una vez por unidad en
  conjunta): sede.agenciatributaria.gob.es; contenido dinámico no archivable, anotado en la
  duda 5. El art. 68.1 en su redacción de 2012 y la Ley 49/2002 **sí están** en `sources/`
  (`sources/aux/2012/` y `sources/aux/2026/BOE-A-2002-25039.md`), con su SHA-256 citado en los JSON.
- **LGT art. 10.2:** en `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`; el fichero consolidado
  tiene `source_effective_date` 2027-01-01, pero la redacción del art. 10.2 es anterior a 2026
  (sin notas de modificación recientes en ese precepto).

## 18. Prorrateo del mínimo por descendientes en P3-Madrid: redondeo por descendiente o sobre la suma

En tributación individual con dos progenitores, el mínimo por descendientes se prorratea al 50 %
(art. 61.1 LIRPF). Con cuantías autonómicas de Madrid (2.575,85 € y 2.897,83 €), prorratear
cada descendiente y redondear da 869.350 céntimos; sumar y dividir entre dos da 869.349.

**Efecto en euros:** **1 céntimo** en el mínimo autonómico de P3-Madrid (individual A y B) y en
consecuencia en su cuota íntegra autonómica. **Propuesta (primaria):** prorrateo y redondeo por
descendiente (cada mínimo es una magnitud legal propia), marcado en las notas de
`minimo_personal_y_familiar_autonomico`.
