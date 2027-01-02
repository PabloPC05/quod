# Dudas y constancias — Comunitat Valenciana (declaraciones tipo Renta 2026)

Comunidad: `comunitat_valenciana`. Fuente citada en `fuentes.json`:
`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (Ley 13/1997, de 23 de
diciembre, del tramo autonómico del IRPF y restantes tributos cedidos; instantánea con
`last_updated` 2026-08-11), SHA-256
`a163e0eec4d7804b3207b6e38f181a7de89aa2adf92bec7547058d61f8a4f607`.

Los importes se dan en céntimos (100 céntimos = 1 €). Ninguna lectura se ha elegido en
silencio: la lectura adoptada («primaria») queda marcada en el paso correspondiente del JSON
y las alternativas están aquí cuantificadas. La revisión de **todas** las deducciones del
art. 4 (letras a) a ae)) y del art. 3 bis contra los ocho perfiles está en la sección 8.

## 0. Redacción aplicable en 2026 y instantáneas (constancia, efecto 0 € en lo aplicado)

- **Escala del art. 2.** El cuerpo del art. 2 del fichero principal trae la escala dada por
  el art. 18 de la **Ley 5/2026, de 31 de julio, con efectos de 1 de enero de 2026**
  (8,8 / 11,7 / 14,6 / 17 / 19,4 / 21,9 / 24,4 / 26,1 / 27,35 / 28,35 / 29,35 %): es la que
  rige en 2026 y la transcrita en `parametros/comunitat_valenciana.json`. El mismo art. 2
  lleva una nota «Téngase en cuenta» con la redacción de la disposición transitoria tercera
  de la Ley 5/2026, **con efectos desde 1-1-2027** (8,7 / 11,6 / 14,5 / … %): **excluida**,
  como ordena el encargo. La instantánea `pre20260811/` contiene la escala anterior a la
  Ley 5/2026 (9,00 / 12,00 / 15,00 / … / 29,50 %), que **no** rige en 2026 para el IRPF; se
  ha verificado por `diff` que los arts. 2 bis, 3, 3 bis y 4 son **idénticos** en el fichero
  principal y en `pre20260811` (solo difiere el art. 2 y las notas de vigencia), por lo que
  mínimo, deducciones y DT 18.ª no cambian con la instantánea elegida. Efecto de usar la
  escala equivocada (la de `pre20260811` o la nota de 2027): altera todas las cuotas
  autonómicas; no se ha usado ninguna de las dos.
- **Cadena de la escala.** La transcripción respeta la cuota publicada de cada tramo
  (método de la cuota publicada del README). Verificado además por acumulación de tipos:
  en los once tramos la cadena HALF_UP cierra exacta con la tabla publicada (sin desviación
  de ±1 céntimo en ningún perfil de esta tanda).
- **Mínimo autonómico (art. 2 bis, añadido por el Decreto-ley 14/2022).** Cuantías propias:
  personal 6.105 €; descendientes 2.640 / 2.970 / 4.400 € (1.º/2.º/3.º); incremento por
  menor de 3 años de 3.080 € (remite al art. 58.2 LIRPF); ascendiente 1.265 € con incremento
  de 1.540 € si es mayor de 75; discapacidad 3.300 € (9.900 € si el grado es ≥ 65 % o con
  necesidad de ayuda de terceras personas). Composiciones aplicadas: P1/P2/P6/P7/P8 =
  610.500; P3 individual = 610.500 + (264.000 + 297.000)/2 = 891.000 (prorrateo del art.
  61.1 LIRPF) y P3 conjunta = 610.500 + 561.000 = 1.171.500 (íntegro, art. 84.2.2.º);
  P4 = 610.500 + 264.000 + 308.000 = 1.182.500; P5 = 610.500 + 1.001.000 + 126.500 +
  154.000 + 330.000 = 2.222.000.
- **Art. 3 bis (tramo autonómico de la DT 18.ª): «Sin contenido»** desde el art. 51 de la
  Ley 5/2013. La CCAA no ha aprobado porcentaje propio: aplica el **7,5 % supletorio** del
  art. 78.2.a) LIRPF en su redacción de 31-12-2012 (DUDAS.md, duda 7). P7: base
  min(1.053.648, 904.000) = 904.000 → **67.800 céntimos**.
- **Magnitudes de los límites de renta (constancia de criterio).** El apartado Cuatro y el
  Cinco (y los requisitos que remiten a ellos: letras a), b), c), d), e).2, f).3, g), h),
  i), k), l), n).4.º, ñ).3.º, u), v).3, w), y), ab)) usan la **suma de la base liquidable
  general y de la base liquidable del ahorro** (texto literal); las fórmulas de los pasos
  referencian `pasos.base_liquidable_general + pasos.base_liquidable_del_ahorro`. La letra
  **t)** es la excepción: su requisito 2.º propio habla de «bases imponibles» y no está en
  la lista del apartado Cuatro (no le aplica ni su límite ni la reducción del Cinco). En los
  perfiles de esta tanda no hay reducciones de base salvo P8 (plan de pensiones), donde
  ninguna deducción con límite de renta resulta aplicable, por lo que imponible y liquidable
  coinciden en todos los casos numéricamente relevantes.

## 1. Letra n) del art. 4.Uno: cláusula «siempre que figure de manera separada en el recibo
que se le emita por la entidad titular» (P6) — **efecto 95.000 céntimos**

**Texto literal:** «n) Por arrendamiento o pago por la cesión en uso de la vivienda habitual,
sobre las cantidades satisfechas en el periodo impositivo, **siempre que figure de manera
separada en el recibo que se le emita por la entidad titular** la parte que se corresponda
con este concepto. – El 20 %, con el límite de 800 euros. – El 25 %, con el límite de 950
euros, si el arrendatario reúne una de las siguientes condiciones, o del 30 %, con el límite
de 1.100 euros, si reúne dos o más: […]».

**Lecturas:**
- **A (primaria, adoptada):** la cláusula del recibo se refiere a la modalidad de **pago por
  cesión en uso de la vivienda por una entidad titular** (vivienda social/cesión en uso), no
  al arrendamiento entre particulares, que se rige por los requisitos 1.º a 4.º (contrato
  posterior al 23-04-1998 y duración ≥ 1 año; no titularidad de otra vivienda a menos de
  50 km; no deducción por inversión en vivienda habitual; límite de renta del apartado
  Cuatro). P6 es arrendatario particular con contrato de 01-09-2024 de dos años, 29 años
  (una condición personal: 25 % con límite de 950 €), sin otra vivienda a menos de 50 km y
  con base liquidable de 21.876,54 € (< 27.000 €: factor pleno del Cinco.1): se aplica el
  límite → **95.000 céntimos** en las declaraciones de los criterios A y B.
- **B (alternativa):** la cláusula es exigible también al arrendamiento entre particulares,
  y el recibo debe ser emitido por una «entidad titular», lo que un arrendador particular no
  es: la deducción quedaría en **0 €**. Efecto de la lectura B frente a la A: **−95.000
  céntimos** en cada una de las dos declaraciones de P6.

No se ha localizado criterio administrativo (consullas de la Generalitat o manual autonómico)
que zanje la cláusula; queda abierta.

## 2. Letra f) del art. 4.Uno (conciliación, 460 € por hijo de más de 3 y menos de 5 años,
solo la madre) frente a P3 — **efecto no determinado (0 a 42.167 céntimos); no aplicada**

**Texto literal:** «f) Por conciliación del trabajo con la vida familiar: 460 euros por cada
hijo o hija […] **mayor de tres años y menor de cinco años**. Esta deducción corresponderá
exclusivamente a la madre o acogedora […]. La deducción se calculará de forma proporcional al
número de meses en que se cumplan los requisitos anteriores, entendiéndose a tal efecto que:
a. La determinación de las personas que den derecho a la aplicación de la deducción se
realizará de acuerdo con su situación **el último día de cada mes**. […] La deducción tendrá
como límite las cotizaciones y cuotas totales a la Seguridad Social […] devengadas en cada
periodo impositivo, y que, además, lo hubiesen sido **desde el día en que el menor cumpla los
tres años y hasta el día anterior al que cumpla los cinco años**.».

**Hechos del perfil P3:** matrimonio con dos hijos de **8 y 5 años a la fecha de devengo**;
ambos cónyuges trabajan por cuenta ajena todo el año. El perfil **no fija** la fecha de
nacimiento del hijo de 5 años dentro de 2021, **no identifica qué cónyuge es la madre** y no
da el devengo mensual de las cotizaciones de esta.

**Lecturas y efecto:**
- Con los hechos establecidos la deducción **no puede aplicarse**: el número de meses de 2026
  en que el hijo era menor de 5 (determinación mes a mes) depende de su fecha de nacimiento
  dentro de 2021 (0 meses si nació en enero de 2021; 11 si nació en diciembre de 2021), y la
  deducción corresponde solo a la madre, no identificable en el perfil. Se documenta con paso
  en 0 (`cv_4f_conciliacion_descartada`) y **no se han inventado hechos** para hacerla
  aplicable.
- **Cuantificación del efecto potencial** (460 € prorrateados por meses, con límite en las
  cotizaciones de la madre en la ventana [3.er cumpleaños, víspera del 5.º]): nacido el
  02-07-2021 → 6 meses en 2026 → **23.000 céntimos** (230 €) en la individual de la madre y
  en la conjunta; nacido en enero de 2021 → 0 €; nacido en diciembre de 2021 → 11 meses →
  **42.167 céntimos** (421,67 €). El límite de renta del apartado Cuatro sí se cumple en las
  tres modalidades (26.627,83 € / 6.459,37 € en individuales < 30.000 €; 38.410,51 € en
  conjunta < 47.000 €; todas por debajo de 27.000 € / 44.000 €: importe pleno).
- El requisito de alta en la SS se cumpliría cualquier mes (ambos trabajan todo el año), pero
  sigue sin saberse a qué declaración individual correspondería.

## 3. Letra t) del art. 4.Uno: base del 10 % («cuota íntegra autonómica una vez deducidas las
minoraciones […] a que se refiere la normativa estatal») — lectura adoptada, efecto potencial
cuantificado

**Texto literal:** «t) Por contribuyentes con dos o más descendientes: el 10 % del importe de
la cuota íntegra autonómica, en tributación individual o conjunta, **una vez deducidas de la
misma las minoraciones para determinar la cuota líquida autonómica, excluida la presente
deducción, a las que se refiere la normativa estatal reguladora del impuesto**.» Requisito
2.º: «Que la suma de las siguientes bases imponibles no sea superior a 30.000 euros: a) las de
los contribuyentes que tengan derecho, por los mismos descendientes, a la aplicación del
mínimo por descendientes; b) las de los propios descendientes […]; c) las de todos los
miembros de la unidad familiar que tributen conjuntamente […].».

**Lectura adoptada (base del 10 %):** las «minoraciones […] a que se refiere la normativa
estatal» son la **parte autonómica de las deducciones estatales sobre la cuota** (arts. 67.1.b)
y 77.1.a) LIRPF). En P3 y P5 no hay deducciones estatales sobre la cuota, por lo que la base
sería la cuota íntegra autonómica total. La letra t) **no está en la lista del apartado
Cuatro**: no le aplica el límite de 30.000/47.000 € de base liquidable ni la reducción del
Cinco; solo su requisito 2.º propio sobre bases **imponibles**.

**Aplicación y efecto potencial si el requisito 2.º se cumplieras:**
- **P3** (dos hijos con mínimo, prorrateado al 50 % en individual): suma de bases imponibles =
  26.627,83 + 6.459,37 = **33.087,20 €** en las individuales y **38.410,51 €** en la conjunta
  (hecho declarado `cv_t_suma_bases_imponibles`, cruzado en el segundo camino de cálculo con
  las bases imponibles recalculadas) > 30.000 € → **0 €** (paso `cv_4t_dos_descendientes_descartada`).
  Si cupiera: 10 % de la CI autonómica = **21.176** céntimos (individual A, CI 211.758),
  **0** (individual B, CI 0) y **37.449** (conjunta, CI 374.487).
- **P5** (tres hijos con mínimo íntegro): la suma es la base imponible de la propia
  contribuyente (los hijos no tienen rentas y no hay otros miembros que tributen
  conjuntamente) = **33.960,94 €** > 30.000 € → **0 €**. Si cupiera: 10 % de la CI
  autonómica (176.124) = **17.612** céntimos.
- **P8**: el requisito 1.º falla (los hijos de 17 y 20 años viven con su madre y no generan
  mínimo a favor de la declarante; su mínimo estatal es solo el personal) → **0 €**
  (paso `cv_4t_dos_descendientes_descartada`).
- **P4**: un solo hijo; la letra exige «dos o más descendientes» → no roce.

## 4. Letra i) del art. 4.Uno (empleada de hogar indefinida) frente a P4 — descartada;
efecto hipotético **107.722 / 92.115 céntimos** (neto +83.962 / +68.355 frente a la letra e))

**Texto literal:** «i) Por contratar **de manera indefinida** a personas afiliadas en el
Sistema Especial de Empleados de Hogar […] para el cuidado de personas: el 50 % de las cuotas
satisfechas por las cotizaciones efectuadas durante el periodo impositivo por los meses en
cuyo último día se cumplan los siguientes requisitos: a) Que el contribuyente tenga a su cargo
[…] una o varias personas de edad **menor de 5 años** […] o ascendientes mayores de 75 años
[…]; b) Que los contribuyentes desarrollen actividades […]. […] El límite de la deducción
será de 660 euros en caso de que el contribuyente tenga a su cargo un menor, y de **1.100
euros** en el supuesto de que sean dos menores o más o se trate de **familias monoparentales**
[…]. […] **Esta deducción resultará incompatible con las establecidas en las letras e, f y h**
de este apartado.».

**Aplicación en P4:** la cuidadora está contratada **de abril a diciembre de 2026, no de
manera indefinida** (hecho declarado) → **0 €** (paso `cv_4i_empleada_hogar_descartada`).
Además sería incompatible con la letra e) aplicada en el mismo perfil.

**Efecto hipotético si el contrato fuera indefinido:** 50 % de las cuotas satisfechas en los
meses con contrato. Base «cuotas satisfechas»: lectura A sobre el total de cuotas
(2.154,44 €) → 1.077,22 € = **107.722 céntimos** (bajo el límite de 1.100 € por monoparental);
lectura B solo sobre la cuota a cargo de la empleadora (1.842,30 €) → 921,15 € =
**92.115 céntimos**. Como es incompatible con la letra e) (23.760 céntimos aplicados), el
efecto neto de sustituir e) por i) sería **+83.962** céntimos (lectura A) o **+68.355**
(lectura B). No se ha elegido base al estar la deducción descartada por el contrato.

## 5. Letra e) del art. 4.Uno (guardería): prorrateo del límite por días de minoría de edad
(P4) — lectura adoptada, efecto de la alternativa **+5.940 céntimos**

**Texto literal:** «e) Por las cantidades destinadas […] a la custodia no ocasional en
guarderías y centros de primer ciclo de educación infantil de hijos […] **menores de 3 años**:
el 15 por 100 de las cantidades satisfechas, con un límite de 297 euros por cada una de ellas.
[…] 2. Que la suma de la base liquidable general y de la base liquidable del ahorro no sea
superior a los límites […]. **El límite de esta deducción se prorrateará por el número de días
del periodo impositivo en que el niño o niña sea menor de 3 años.**».

**Lectura adoptada:** se prorratea **solo el límite** (texto literal: «el límite de esta
deducción»), no la base del 15 %. P4: hijo nacido el 15-03-2026 → 292 días de 2026 en minoría
de 3 años; límite = 297 € × 292/365 = 237,60 € = **23.760 céntimos**; base = 15 % × 3.412,00 €
(gasto satisfecho de abril a diciembre) = 511,80 €; resultado = min(51.180, 23.760) =
**23.760 céntimos**, con factor pleno del Cinco.1 (22.638,47 € < 27.000 €).
**Alternativa** (límite sin prorratear, 297 €): min(51.180, 29.700) = 29.700 → efecto
**+5.940 céntimos**. También se ha considerado y rechazado prorratear la base por meses de
gasto: el gasto declarado (3.412,00 €) es ya el satisfecho en el período (abril-diciembre).

## 6. Letra a).1 del art. 4.Uno (nacimiento): prorrateo entre contribuyentes con derecho
(P4 aplicada; P3 descartada) — efecto hipotético en P3 **37.500 / 75.000 céntimos**

**Texto literal:** «a) 1) Por nacimiento o adopción durante el período impositivo por cada
hijo o hija nacido o adoptado […]: a. 600 euros si se trata del primero. b. 750 euros si se
trata del segundo. c. 900 euros si se trata del tercero y sucesivos. **Esta deducción podrá
ser aplicada también en los dos ejercicios posteriores al del nacimiento o adopción.** […]
Cuando más de un contribuyente declarante tenga derecho a la aplicación de las deducciones a
las que se refiere esta letra a), su importe respectivo se **prorrateará entre ellos por
partes iguales**.».

- **P4 (aplicada, 60.000 céntimos):** hijo único nacido el 15-03-2026; «el otro progenitor no
  consta» (hecho del perfil estatal), por lo que no hay prorrateo: 600 € íntegros, con límite
  del apartado Cuatro cumplido (22.638,47 € < 30.000 €) y factor pleno del Cinco.1.
- **P3 (descartada, 0 €):** hijos de 8 y 5 años a devengo (nacidos en 2018 y 2021); las
  ventanas (año del nacimiento + dos ejercicios posteriores: 2018-2020 y 2021-2023) no
  alcanzan 2026 bajo cualquier lectura razonable → paso `cv_4a1_nacimiento_descartada`.
  **Efecto hipotético** si un segundo hijo hubiera nacido en 2026: 750 €; en individual se
  prorratearía al 50 % entre ambos progenitores (ambos con derecho al mínimo: **37.500**
  céntimos cada uno) y en conjunta se aplicaría íntegra a la unidad (**75.000** céntimos);
  en las tres modalidades la renta está por debajo de 27.000 € / 44.000 € (importe pleno).

## 7. Letra d) del art. 4.Uno frente a P5: categoría del título de familia numerosa
(constancia; el título declarado es de categoría **general**)

**Texto literal:** «d) Por ostentar, a la fecha del devengo, la condición de familia numerosa
o monoparental […]: – 330 euros, cuando se trate de familia numerosa o monoparental de
**categoría general**. – 660 euros, cuando se trate de […] **categoría especial**.» Apartado
Cuatro: límite de 30.000 € (individual) para la categoría general y de **35.000 €** para la
especial; Cinco.2: importe pleno por debajo de 31.000 € y reducción entre 31.000 y 35.000 €
con la fórmula 100 × (1 − (x − 31.000)/4.000).

**Constancia:** el perfil declara el **título de familia numerosa de categoría general** en
vigor a 31-12-2026 (tres hijos, arts. 2.1 y 4.1.b) de la Ley 40/2003): es un hecho declarado,
no una lectura. Con el límite de la categoría general (30.000 €), la base liquidable de P5
(33.960,94 €) lo supera → **0 €** (paso `cv_4d_familia_numerosa_descartada`). Se deja
constancia de que, si el título fuera de categoría **especial**, la renta quedaría dentro del
límite de 35.000 € y la deducción sería 660 € × (1 − 2.960,94/4.000) = 171,44 € ≈ **17.144
céntimos**; no es el caso declarado. Efecto si la renta cumplieras el límite general:
33.000 céntimos (330 € de importe pleno).

## 8. Revisión de TODAS las deducciones del art. 4 (y art. 3 bis) contra los ocho perfiles

Códigos: **A** = aplicada (importe en céntimos en el JSON); **D** = descartada y documentada
con paso propio en el JSON (motivo en el paso y en las secciones 1-7); **—** = no roce, con el
motivo en la leyenda de cada letra. Perfiles: P1 soltera 38 s/hijos; P2 soltera 34 s/hijos
dos pagadores; P3 matrimonio, hijos 8 y 5, ambos trabajan; P4 madre soltera 32, hijo nacido
15-03-2026, guardería y cuidadora; P5 madre divorciada 40, tres hijos (12/9/7), título de
familia numerosa general, padre conviviente de 78 años con discapacidad del 45 %; P6 soltera
29 en alquiler; P7 soltera 47, vivienda adquirida en 2011 con hipoteca (DT 18.ª); P8 divorciada
52, plan de pensiones, donativo de 400 €, anualidades a hijos de 17 y 20 que viven con su madre.

| Letra (art. 4.Uno salvo indicación) | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
|---|---|---|---|---|---|---|---|---|
| a).1 nacimiento/adopción | — | — | D | A 60.000 | — | — | — | — |
| a).2 acogimiento/delegación | — | — | — | — | — | — | — | — |
| b) nacimiento múltiple | — | — | — | — | — | — | — | — |
| c) nacimiento con discapacidad | — | — | — | — | — | — | — | — |
| d) familia numerosa/monoparental | — | — | — | A 33.000 | D | — | — | — |
| e) guardería < 3 años | — | — | — | A 23.760 | — | — | — | — |
| f) conciliación 3-5 años (madre) | — | — | D | — | — | — | — | — |
| g) discapacidad del contribuyente ≥ 33 % y ≥ 65 años | — | — | — | — | — | — | — | — |
| h) ascendientes > 75 (o > 65 con discapacidad) | — | — | — | — | D | — | — | — |
| i) empleada de hogar indefinida | — | — | — | D | — | — | — | — |
| j) rentas de arrendamiento (arrendador) | — | — | — | — | — | — | — | — |
| k) 1.ª adquisición vivienda ≤ 35 años | — | — | — | — | — | — | D | — |
| l) adquisición vivienda con discapacidad ≥ 65 % | — | — | — | — | — | — | D | — |
| m) adquisición/rehabilitación con ayudas públicas | — | — | — | — | — | — | — | — |
| n) arrendamiento vivienda habitual | — | — | — | — | — | A 95.000 | — | — |
| ñ) alquiler por actividad en otro municipio | — | — | — | — | — | D | — | — |
| o) instalaciones de energías renovables | — | — | — | — | — | — | — | — |
| p) donativos ecológicos | — | — | — | — | — | — | — | D |
| q) donativos patrimonio cultural valenciano | — | — | — | — | — | — | — | D |
| r) donativos fomento del valenciano | — | — | — | — | — | — | — | D |
| s) donativos otros fines cultural/científico/deportivo | — | — | — | — | — | — | — | D |
| t) dos o más descendientes (10 % CI autonómica) | — | — | D | — | D | — | — | D |
| u) incremento de costes de financiación de vivienda | — | — | — | — | — | — | D | — |
| v) material escolar | — | — | D | — | D | — | — | D |
| w) obras en vivienda habitual | — | — | — | — | — | — | D | — |
| x) abonos culturales | — | — | — | — | — | — | — | — |
| y) vehículos eléctricos / bicicletas | — | — | — | — | — | — | — | — |
| z) inversión en empresas (30 %) | — | — | — | — | — | — | — | — |
| aa) municipio en riesgo de despoblamiento | — | — | — | — | — | — | — | — |
| ab) tratamientos de fertilidad (mujeres 40-45) | — | — | — | — | — | — | — | — |
| ac) gastos por enfermedades crónicas / daño cerebral / alzhéimer | — | — | — | — | — | — | — | — |
| ad) gastos de deporte y actividades saludables | — | — | — | — | — | — | — | — |
| ae) gastos de fomento y formación musicales | — | — | — | — | — | — | — | — |
| art. 3 bis / DT 18.ª (tramo autonómico) | — | — | — | — | — | — | A 67.800 | — |

**Leyenda de los «—» (motivo por letra):**
- **a).1:** P1/P2/P6/P7 sin hijos; P5 sin nacimiento ni adopción en 2024-2026 (hijos de 12, 9
  y 7 años: últimos nacimientos 2014/2017/2019, ventanas ya cerradas); P8 sin nacimiento y sin
  mínimo por descendientes.
- **a).2, b), c):** ningún perfil declara acogimiento, delegación de guarda, parto múltiple ni
  nacimiento/adopción de persona con discapacidad (P5 declara hijos «sin discapacidad ninguno
  de ellos»).
- **d):** P3 matrimonio con dos hijos (sin título de familia numerosa —dos hijos— ni
  monoparental); P8 divorciada cuyos hijos viven con su madre (no convive con ellos; la
  deducción se practica por el contribuyente con quien convivan); P1/P2/P6/P7 sin hijos o sin
  título.
- **e):** P3 sin hijo menor de 3 años ni gasto de guardería; P5 hijos de 12/9/7; P8 sin hijos
  convivientes ni gasto; P1/P2/P6/P7 sin hijos.
- **f):** P4 hijo de 0 años (no mayor de 3); P5 hijos de 12/9/7 (mayores de 5 durante todo
  2026); P8 hijos de 17/20; P1/P2/P6/P7 sin hijos. P3: véase la sección 2.
- **g):** ningún contribuyente reúne discapacidad ≥ 33 % **y** edad ≥ 65 años; en P5 la
  discapacidad del 45 % es la del **ascendiente**, no la de la contribuyente (40 años).
- **h):** P3/P4 sin ascendientes convivientes declarados; P8 sin ascendientes; P1/P2/P6/P7
  ídem. P5: véase el paso documentado.
- **i):** solo P4 declara cuidadora en el Sistema Especial de Empleados de Hogar; el resto de
  perfiles no declara contratación de empleada de hogar.
- **j):** ningún perfil obtiene rendimientos por arrendamiento de vivienda (P6 es arrendataria;
  P7 ocupa su vivienda).
- **k):** P6 (29 años) y P2 (34) están dentro del límite de edad pero **no constan cantidades
  destinadas a la primera adquisición de vivienda habitual** (P6 vive de alquiler); P7 adquirió
  en 2011 y tiene 47 años (paso documentado); P1/P3/P4/P5/P8 sin adquisición en 2026.
- **l):** ningún contribuyente tiene discapacidad ≥ 65 % (o intelectual/mental ≥ 33 %); en P5
  la discapacidad del 45 % es del ascendiente y además es inferior al 65 %.
- **m):** no constan ayudas públicas destinadas a adquisición o rehabilitación de vivienda en
  ningún perfil (P7 adquirió en 2011 con préstamo hipotecario, sin ayudas declaradas).
- **n):** P7 es propietaria ocupante (no arrendataria); P1/P2/P3/P4/P5/P8 no declaran
  arrendamiento de vivienda habitual.
- **ñ):** ningún perfil declara traslado por actividad a municipio distinto con alquiler allí.
- **o), x), y), z), ad), ae):** ningún perfil declara inversiones en instalaciones de energías
  renovables, abonos culturales, vehículos, suscripciones de acciones/participaciones, gastos
  de deporte ni de formación musical.
- **p) a s):** solo P8 declara donativos (400 € a una entidad del mecenazgo de la Ley 49/2002
  que no es ecológica, ni del patrimonio cultural valenciano, ni de fomento del valenciano, ni
  beneficiaria de la Ley 20/2018: hecho declarado en la descripción); el resto de perfiles no
  declara donativos. Efecto máximo si alguna letra aplicara en P8: 20 % de los primeros 250 €
  y 25 % del exceso sobre 400 € = 87,50 € = **8.750 céntimos** (el límite del apartado Dos —30 %
  de la base liquidable— no ligaría: 30 % de 39.214,37 € ≫ 400 €; la certificación del
  apartado Tres tampoco consta).
- **t):** P4 tiene un solo hijo (la letra exige dos o más); P1/P2/P6/P7 sin descendientes con
  derecho al mínimo. Véase la sección 3 para P3, P5 y P8.
- **u):** solo P7 tiene préstamo de vivienda habitual con intereses en 2026; descartada por
  haber aplicado la DT 18.ª estatal (la letra exige no haberla aplicado) y por renta
  (36.559,44 € > 30.000 €). El resto de perfiles no declara préstamo hipotecario vigente.
- **v):** P4 tiene un hijo de 0 años (no escolarizado en primaria/ESO/especial); P1/P2/P6/P7
  sin hijos escolarizados. Véanse P3, P5 y P8 en sus pasos documentados. Efectos hipotéticos:
  P3, 110 € por el hijo de 8 años en primaria (el de 5 años cursa infantil, no computa) =
  **11.000 céntimos** si alguno de los progenitores estuviera en desempleo (el requisito de
  renta sí se cumple en las tres modalidades); P5, 110 € × 3 hijos = **33.000 céntimos** si
  la contribuyente estuviera en desempleo y la renta cumplieras.
- **w):** solo P7 es propietaria de vivienda habitual; no declara obras de conservación o
  mejora en 2026 y su renta (36.559,44 €) supera además el límite del apartado Cuatro. P6 es
  arrendataria; el resto no declara vivienda en propiedad con obras.
- **aa):** ningún perfil declara residencia habitual en municipio **beneficiario del Fondo de
  Cooperación Municipal para la lucha contra el despoblamiento** (apartado Seis), requisito
  previo tanto de los 330 € base como de los incrementos por descendientes (132/198/264 €);
  por tanto no roce en los ocho perfiles y no se ha añadido ningún hecho de municipio.
- **ab):** ningún perfil declara cantidades satisfechas en tratamientos de fertilidad; se
  deja constancia de que la contribuyente de P5 tiene 40 años (dentro de la banda de 40 a 45)
  pero sin gastos de ese concepto.
- **ac):** ningún perfil declara gastos de tratamiento y cuidado de enfermedades crónicas de
  alta complejidad, «raras», daño cerebral adquirido o alzhéimer (la discapacidad del 45 % del
  ascendiente de P5 no es uno de esos diagnósticos declarados ni hay gastos).
- **art. 3 bis / DT 18.ª:** solo P7 tiene derecho a la deducción por inversión en vivienda
  habitual (adquisición en 2011, anterior a 2013); al estar el art. 3 bis «Sin contenido»,
  aplica el 7,5 % supletorio estatal (sección 0). El resto de perfiles no tiene derecho a la
  DT 18.ª.

## 9. Lo no comprobado

- **Manual práctico de la AEAT y manual/autoliquidación autonómica de la Generalitat:** no se
  han podido localizar con las herramientas disponibles en esta sesión; todos los importes
  salen del texto de la ley fijado en `sources/` (origen `boe_statutory_reference`).
- **Criterios administrativos no contrastados:** reconocimiento de familia monoparental
  (Decreto 19/2018 del Consell), censo de entidades de fomento del valenciano, registros de
  entidades ecológicas y de autoconsumo, relación de municipios beneficiarios del Fondo de
  Cooperación Municipal (apartado Seis), precio de referencia de alquileres (letra j)) y la
  cláusula del recibo de la letra n) (sección 1).
- **Normas posteriores a la instantánea:** la fuente fijada tiene `last_updated` 2026-08-11;
  no se ha podido contrastar si existe reforma con efectos en 2026 publicada después de esa
  fecha. La nota «Téngase en cuenta» de 2027 del art. 2 queda excluida por efectos.
- **Devengo mensual de cotizaciones:** ningún perfil fija la distribución mensual de las
  cotizaciones a la SS, relevante solo para los límites de las letras f) e i) (ambas no
  aplicadas; véanse las secciones 2 y 4).
