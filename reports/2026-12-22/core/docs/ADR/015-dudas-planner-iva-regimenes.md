# ADR-015: Dudas del Planner de la Oleada 4C (IVA, regímenes especiales)

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Planner de la Oleada 4C; `W4-IVR-01` a `W4-IVR-09`)
- **Ámbito:** LIVA 37/1992: arts. 122 y 123 (régimen simplificado), 124 a 134 (régimen especial de la
  agricultura, ganadería y pesca), 148 a 163 (recargo de equivalencia) y 163 decies a 163
  sexiesdecies (régimen especial del criterio de caja); RIVA 1624/1992: arts. 33 a 49 bis y 54 a 61
  nonies.
- **Fuentes:**
  - LIVA (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIVA_37_1992`: `BOE-A-1992-28740`,
    commit `0867881142a53c353d9a33b19995bfa3eec1d349`, SHA-256
    `3bdbda4a0303edf10f8a9c4d5d6288fafacbe1deeef64412e1995d7bfc7b3b10`, 985.119 bytes, consolidado
    con última actualización de 2026-11-25. Todas las citas de este ADR están comprobadas contra
    `sources/liva_37_1992/2026/BOE-A-1992-28740.md`.
  - RIVA fijada como `RIVA_1624_1992`: `BOE-A-1992-28925`, commit
    `4e90a689cede4a4fd9acced448678cc731698503`, SHA-256
    `169fb7ce1ed9a621dd5633f6496075ea297e7830618b97db16355ea5b55b443f`, 614.099 bytes, con última
    actualización de 2026-11-25. Citas contra `sources/liva_37_1992/2026/BOE-A-1992-28925.md`.
  - `docs/ADR/003-convenciones-de-modelado.md`: desigualdades (§1), cómputo de plazos (§2), `money`
    frente a `decimal` (§3) y preceptos que entran como datos del llamador (§4.2 y §4.4).
  - `docs/ADR/013-reorientacion-estatal-iva-cotizaciones-lgt-lsc.md`: encargo de la oleada.
  - `docs/CATALA_1X_SPEC.md` y `docs/GLOSSARY.md`.

## Contexto y ambigüedad detectada

La Oleada 4C se reparte en dos Planners que no se ven: el núcleo del IVA
(`docs/wave4_backlog/iva_nucleo.json`, tickets `W4-IVA-*`) y este fragmento de regímenes especiales
(`docs/wave4_backlog/iva_regimenes.json`, tickets `W4-IVR-*`). Al leer el texto fijado aparecen siete
clases de ambigüedad que ningún módulo puede resolver por su cuenta: un régimen entero del título IX
está publicado pero no está en vigor; dos magnitudes del régimen simplificado las fija una Orden
ministerial anual que no está en `sources/`; tres preceptos ordenan «elevar al año» un importe sin
decir cómo; el recargo de equivalencia depende de dos magnitudes del núcleo (la base y el apartado del
art. 91 aplicable); tres límites porcentuales admiten lectura en `money` o en `decimal`; el criterio de
caja tiene una remisión reglamentaria que la RIVA sí resuelve; y su devengo diferido combina una fecha
de cierre de año con un plazo de cuatro años, que es justo donde el ADR 003 exige cuidado. Las seis
dudas abiertas del fragmento (`D-1` a `D-6`) se cierran aquí, en los apartados §1, §3, §4, §6, §7 y §8:
ninguna queda con `needs_adr` y ninguna con severidad alta al leerla como resuelta, aunque la de la
Orden de módulos (`D-2`) sea alta por su efecto económico.

## Decisiones

### 1. El régimen de franquicia del IVA está en el texto fijado pero no está en vigor en 2026

El capítulo XII del título IX (`:6297`), «Régimen especial de declaración anual para pequeños
empresarios y profesionales», contiene los arts. 163 novovicies a 163 duotricies: el umbral de 85.000
euros de volumen de operaciones (`:6303`), las condiciones de la opción (`:6315-6335`), las seis
exclusiones subjetivas (`:6319-6331`) y el contenido con los tres pagos a cuenta trimestrales
(`:6351-6363`). Su nota de consolidación dice, sin ambigüedad: «Se añade, con efectos desde el 1 de
enero de 2027, por el art. 3.2 del Real Decreto-ley 43/2026, de 24 de noviembre» (`:6299`), y el mismo
real decreto modifica el art. 120.1 con la misma fecha (`:4825`).

**Decisión.** **No se congela ningún ticket de la franquicia.** La oleada modela la redacción vigente
durante 2026 y este capítulo no lo está. Se excluye citándolo, como el ADR 013 hace con las
redacciones autonómicas de 2027 y el ADR 011 con la disposición transitoria 44.ª de la LIS: el texto se
transcribe solo cuando el módulo lo necesita, y aquí no hay módulo. El `out_of_scope` del fragmento lo
registra con su fecha de entrada en vigor, para que la Oleada 4C de 2027 sepa que este capítulo ya está
fijado en `sources/` y solo hay que abrirle tickets.

### 2. Vigencia del resto del alcance: revisión de las notas posteriores a 2026

Se ha revisado el texto fijado de los arts. 122 a 163 sexiesdecies de la LIVA y de los arts. 33 a 61
nonies de la RIVA. Las únicas notas de vigencia posterior a 2026 son tres, y ninguna afecta a lo que se
modela:

| Precepto | Nota de vigencia | Efecto en la oleada |
| :--- | :--- | :--- |
| LIVA, capítulo XII del título IX (`:6299`) y art. 120.1 (`:4825`) | Efectos desde el 1 de enero de 2027 (RDL 43/2026) | §1: fuera del alcance |
| RIVA 33.1 (`:1710`) | Apartado añadido con efectos desde el 1 de enero de 2027 (RDL 43/2026) | Regula la opción y la renuncia de la franquicia: fuera del alcance |
| RIVA 33.2, párrafo segundo, notas (`:1712` y siguientes) | Los plazos de renuncia «que deben surtir efectos para el año 2027» (DT única del RDL 43/2026) y las sucesivas notas de 2024, 2026 y 2027 | La renuncia es un hecho del llamador: el módulo no calcula plazos de opción |

Los arts. 20 y 91 LIVA sí se han modificado con efectos desde el 1 de diciembre de 2026 (Real
Decreto-ley 26/2026, según las notas «Téngase en cuenta» del art. 91; la Resolución de 2 de octubre de
2026 dejó sin efecto una modificación anterior de los mismos artículos). Esa reforma es del **núcleo**
(`W4-IVA-*`), no de este fragmento: los porcentajes del art. 161 LIVA no se tocan desde el 1 de
septiembre de 2012 (`:5623`) y la remisión del art. 161.2.º y 3.º a los apartados uno y dos del art. 91
se mantiene (`:5617` y `:5619`).

### 3. «Se elevará al año»: la regla de elevación no está en el texto fijado

El art. 122.dos.2.º y el 122.dos.3.º dicen «Cuando en el año inmediato anterior se hubiese iniciado una
actividad, el volumen de ingresos se elevará al año» (`:4879`) y lo mismo con las adquisiciones
(`:4885`); el art. 124.dos.6.º y la RIVA 43.2 repiten la regla. Ninguno de los dos textos fija el
denominador: no dice si se eleva por días naturales, por meses, por días de alta ni con qué regla de
prorrateo, y el RIRPF, que podría fijarlo, no está en `sources/`.

**Decisión.** La elevación al año **no se reconstruye**: el llamador aporta el volumen ya elevado y el
contrato del campo lo dice (`prior_year_income_from_general_activities`,
`prior_year_income_from_agricultural_activities`,
`prior_year_acquisitions_and_imports_excluding_fixed_assets`, `prior_year_operations_volume`). Es la
misma solución que el ADR 003 §4.2 fija para toda remisión que no está en `sources/` y la que el ADR
011 §9 aplica al beneficio operativo del art. 16.1 LIS. Un prorrateo inventado sobre días sería una
cifra que ninguna norma del repo autoriza.

### 4. La Orden ministerial anual de índices y módulos no está en `sources/`: es dato del llamador

El régimen simplificado no se puede liquidar sin tres magnitudes que la Ley no contiene:

- la **cuota devengada por índices y módulos**, que el art. 123.uno.A), párrafo primero, remite a «los
  índices, módulos y demás parámetros, así como del procedimiento que establezca el Ministro de
  Economía y Hacienda» (`:4923`) y que la RIVA 42 manda aprobar por Orden ministerial, publicada antes
  del 1 de diciembre anterior al período de aplicación (`:1942`);
- el **importe mínimo de las cuotas a ingresar por actividad**, que la RIVA 38.1, párrafo segundo,
  permite establecer al Ministro «en el procedimiento que desarrolle el cálculo» (`:1870`);
- la **parte del resultado anual que se ingresa a cuenta** en las tres primeras declaraciones, que el
  art. 39 RIVA remite al «procedimiento que establezca el Ministro de Hacienda» (`:1896`).

**Decisión.** Las tres magnitudes entran como entradas del llamador con el contrato escrito al lado del
campo (`accrued_vat_and_retail_surcharge_from_modules`, `minimum_amount_fixed_by_the_minister`,
`ministerial_instalment_share`). El módulo fija el **procedimiento del art. 123** —el orden A → B → C,
las reglas a) a e) de la letra A y el suelo del importe mínimo—, no las cuantías de la Orden. El
`minimum_amount_fixed_by_the_minister` es un `money` y no un `optional`: si la Orden del ejercicio no
fija mínimo, el llamador pasa `$0` y `Money.max` no altera el resultado (`W4-IVR-02`).

### 5. El 1 por ciento de cuotas de difícil justificación se aplica a la cuota devengada del párrafo primero

El art. 123.uno.A) e) permite deducir «el 1 por ciento del importe de la cuota devengada a que se
refiere el párrafo primero de este apartado» (`:4935`). El párrafo primero es el que manda determinar
«el importe de las cuotas devengadas en concepto de Impuesto sobre el Valor Añadido **y del recargo de
equivalencia**» (`:4923`).

**Decisión.** El porcentaje se aplica sobre la magnitud completa —IVA y recargo— y no solo sobre la
cuota del Impuesto. El cálculo es un producto `money * decimal` con un único redondeo al céntimo
(ADR 003 §3.c.1), y el orden del precepto se conserva: la letra A (cuota devengada menos cuotas
corrientes deducibles, con el 1 por ciento incluido), después la letra B (cuotas devengadas por
adquisiciones intracomunitarias, inversión del sujeto pasivo y activos fijos) y por último la letra C
(cuotas soportadas por activos fijos). No es una suma conmutativa de la ley: la letra C opera sobre el
resultado de las dos anteriores (`:4945`).

### 6. Las dos interfaces del recargo de equivalencia con el núcleo del IVA

El art. 160 dice, completo: «La base imponible del recargo de equivalencia será la misma que resulte
para el Impuesto sobre el Valor Añadido» (`:5609`). El art. 161 selecciona el tipo por el apartado del
art. 91 aplicable: «Para las entregas de bienes a las que resulte aplicable el tipo impositivo
establecido en el artículo 91, apartado uno de esta Ley, el 1,4 por ciento» (`:5617`) y «… apartado dos …
el 0,50 por ciento» (`:5619`).

**Decisión.** La base y el apartado del art. 91 son del núcleo: `W4-IVR-06` y `W4-IVR-07` los declaran
en `consumes` con `from: null`, `status: "pending"` y una nota que describe la magnitud esperada, **sin
inventar el nombre del módulo del núcleo**, que está pendiente. Mientras no exista, los dos valores
entran como entradas del llamador y el régimen especial no los reconstruye: reconstruir la base del
art. 78 o la tabla del art. 91 aquí sería duplicar el núcleo y crear dos fuentes para el mismo número.
En la misma línea, `W4-IVR-09` recibe `vat_rate_of_the_operation` como entrada para aplicar la
repercusión al importe efectivamente cobrado.

### 7. Los tres límites porcentuales se comparan en `decimal`

Tres preceptos del alcance fijan un umbral como porcentaje de otra magnitud:

- art. 127.dos: los servicios accesorios quedan fuera del régimen «si durante el año inmediato anterior
  el importe del conjunto de los servicios accesorios prestados excediera del 20 por 100 del volumen
  total de operaciones de las explotaciones … principales» (`:5051`);
- art. 149.uno.2.º: es comerciante minorista quien supera el 80 por 100 de ventas a la Seguridad Social
  y a consumidores finales (`:5505`);
- art. 130.cinco: la compensación es el 12 por 100 o el 10,5 por 100 del precio de venta (`:5105` y
  `:5107`).

**Decisión.** Los dos primeros se evalúan en `decimal` —`decimal of importe > (decimal of magnitud) *
porcentaje`—, porque `money * decimal` redondea a céntimos antes de comparar y desplaza el umbral hasta
un céntimo (ADR 003 §3.a). El tercero no es una comparación sino un producto: se aplica **una sola vez**
sobre la base de la compensación, que se compone en `money` porque sus tres componentes son importes
legales ya redondeados, con un único redondeo final (ADR 003 §3.c.1 y §3.d.1). Ninguna de las tres
magnitudes se calcula como cociente, así que ningún ticket declara la clase de entrada `zero_divisor`:
la ausencia está razonada, no olvidada.

Los tres umbrales en importe del ámbito —150.000, 250.000 y 150.000 euros (art. 122.dos.2.º y 3.º,
art. 124.dos.6.º y RIVA 36.1 y 43.2)— se comparan en `money`, porque son importes legales sin
porcentaje (ADR 003 §3.b).

### 8. El límite de 100.000 euros del criterio de caja sí está en `sources/`

El art. 163 decies.cinco excluye del régimen a «los sujetos pasivos cuyos cobros en efectivo respecto de
un mismo destinatario durante el año natural superen la cuantía que se determine reglamentariamente»
(`:5825`): la Ley no da la cifra. La RIVA 61 nonies, párrafo tercero, sí: «Quedarán excluidos del
régimen especial del criterio de caja los sujetos pasivos cuyos cobros en efectivo respecto de un mismo
destinatario durante el año natural supere la cuantía de 100.000 euros» (`:2564`), y el párrafo primero
reitera el límite de 2.000.000 euros del art. 163 decies.uno (`:2560`).

**Decisión.** Las dos cifras se modelan como **constantes internas** del `scope`
(`operations_volume_limit` y `cash_collections_limit`), no como entradas: la remisión reglamentaria está
resuelta dentro de `sources/`, que es el supuesto contrario al de la Orden de módulos (§4). Es la misma
distinción que el ADR 011 §9 hace entre «la remisión no disponible» y «la remisión disponible, que se
cita».

### 9. El devengo diferido del criterio de caja: una fecha construida y un plazo de cuatro años

El art. 163 terdecies.uno devenga el Impuesto «en el momento del cobro total o parcial del precio por
los importes efectivamente percibidos o si este no se ha producido, … el 31 de diciembre del año
inmediato posterior a aquel en que se haya realizado la operación» (`:5859`); el apartado tres.a) aplica
la misma regla al nacimiento del derecho a la deducción (`:5871`) y el art. 163 quinquiesdecies.uno al
destinatario no acogido (`:5889`). La letra b) del apartado tres limita el ejercicio a «los cuatro años,
contados a partir del nacimiento del mencionado derecho» (`:5873`).

**Decisión.**

1. **El 31 de diciembre del año siguiente es una fecha, no una duración.** Se construye con
   `Date.of_year_month_day of (Date.get_year of fecha_operación + 1, 12, 31)` y **nunca** con
   `fecha + 1 year`, que sobre un 29 de febrero lanza `ambiguous date computation` en Catala 1.3.2
   (ADR 003 §2.2; es la divergencia D-2 del ADR 003).
2. **El plazo de cuatro años se computa de fecha a fecha** con `Date.add_round_down` y el día de
   vencimiento sigue dentro del plazo (ADR 003 §2.1).
3. **El cobro o pago parcial no se prorratea**: el precepto devenga «por los importes efectivamente
   percibidos», de modo que la cuota es un solo producto del importe cobrado por el tipo, con un único
   redondeo (`IvaCashBasisAccrual`), y no una parte proporcional del total de la operación.
4. **El concurso** (art. 163 sexiesdecies, `:5903-5913`) produce en la fecha del auto el devengo de las
   cuotas pendientes y el nacimiento de las deducciones pendientes, con el mismo límite de cuatro años;
   se modela en `IvaCashBasisInsolvency` con la fecha del auto como entrada.

### 10. Alcance exacto de los artículos que se modelan parcialmente

El Planner congela qué parte de cada precepto se modela, para que el Coder no elija y el Oracle no
pruebe supuestos que la spec no cubre.

- **Art. 122 (simplificado, ámbito).** Se modelan el apartado uno, las cuatro causas del apartado dos y
  el período mínimo de tres años de la renuncia (apartado tres). **Fuera:** los plazos y la forma de la
  renuncia (RIVA 33 y 35), que son del llamador.
- **Art. 123 (simplificado, contenido).** Se modelan las letras A) a D) del apartado uno y se citan los
  apartados dos (estimación indirecta), tres (sanción) y cinco (sector diferenciado). **Fuera:** el
  apartado cuatro (desarrollo reglamentario) y RIVA 40 y 41 (libros registro y declaraciones).
- **Arts. 124, 126 y 127 (agrario, ámbito).** Se modelan el ámbito subjetivo con sus dos exclusiones
  subjetivas y seis objetivas, la reentrada del apartado tres, los cuatro fines que excluyen el régimen
  «en la medida en que» se usen los productos (art. 126.uno), las cuatro actividades del art. 126.dos y
  los servicios accesorios con su límite del 20 por ciento. **Fuera:** el art. 125 (enunciado del ámbito
  objetivo, que se cita), el art. 128 (sectores diferenciados) y el art. 129 (obligaciones formales).
- **Arts. 130, 131 y 134 (agrario, compensación).** Se modelan la no deducibilidad del apartado uno, el
  derecho a la compensación del apartado dos, los porcentajes y la base del apartado cinco, el reparto
  del reintegro del art. 131 y la deducción del art. 134. **Fuera:** el apartado tres (qué operaciones
  generan derecho) y el cuatro, que entran como hechos del llamador; el art. 132 (recursos), el 133
  (devolución de lo indebido) y el 134 bis (comienzo o cese).
- **Arts. 148 y 149 (recargo, sujeto).** Se modelan el ámbito y el concepto de comerciante minorista con
  el 80 por ciento y sus dos excepciones del IAE. **Fuera:** los arts. 150 a 153 (derogados), el 154
  (contenido, del que solo se cita la prorrata cero), el 155 (comienzo o cese) y el 163 (acreditación).
- **Arts. 156, 157 y 160 (recargo, sujeción).** Se modelan las tres operaciones del art. 156, los cuatro
  supuestos de no aplicación y la base del art. 160. Se transcribe la lista del art. 59.2 RIVA como
  enumeración. **Fuera:** el art. 158 (sujetos pasivos), el 159 (repercusión) y el 162 (liquidación
  conjunta, que solo se cita).
- **Arts. 161 y 162 (recargo, tipos).** Se modelan los cuatro tipos y la cuota. **Fuera:** el modelo de
  liquidación (Modelo 303) y el calendario.
- **Arts. 163 decies a 163 duodecies (caja, requisitos).** Se modelan los cinco apartados del art. 163
  decies, las condiciones del art. 163 undecies y las seis exclusiones objetivas del art. 163
  duodecies.dos. **Fuera:** RIVA 61 septies a 61 undecies (opción, renuncia y obligaciones registrales),
  que entran como hechos.
- **Arts. 163 terdecies a 163 sexiesdecies (caja, contenido).** Se modelan el devengo, la repercusión
  diferida, las tres reglas de la deducción, el supuesto del destinatario y los efectos del concurso.
  **Fuera:** el art. 163 quaterdecies (efectos de la renuncia), que se cita y no se calcula.

### 11. Lo que no se modela porque no es un cálculo

No entran en el alcance, aunque el texto los regule: la regularización en régimen general cuando la
Inspección constata una causa de exclusión (RIVA 36.3); la reducción de índices o módulos por incendios,
inundaciones o grandes averías (RIVA 38.3 y 38.4), que se incorpora al módulo ya minorado; las
obligaciones formales y registrales de los cuatro regímenes (RIVA 40, 41, 47, 61, 61 decies y 61
undecies); los plazos de presentación (RIVA 41 y 48); la estimación indirecta y el régimen sancionador
por falseamiento de índices (art. 123.dos y tres); y las reclamaciones y devoluciones de compensaciones
indebidas (arts. 132 y 133). Ninguno produce una magnitud que el llamador pueda necesitar para calcular
la carga fiscal.

## Consecuencias

1. **Los nueve módulos de la oleada quedan congelados** en `docs/wave4_backlog/iva_regimenes.json`, con
   la `catala-metadata` de cada ticket, la unión de las nueve en `planner_freeze.catala_metadata` y su
   SHA-256 `71ebc9d612610ff1a95e96e5e44d2f3ef98b2b3456ed3770d933bf24c29fe48f`. La metadata de la unión y
   la de cada ticket se han pasado por `catala typecheck -I src/core` (Catala 1.3.2) y tipan: la unión
   en un módulo temporal `Ivr_scratch` fuera del repo y cada bloque en el suyo.
2. **Ningún ticket arrastra una duda con `needs_adr`**; las seis dudas del fragmento (`D-1` a `D-6`) se
   resuelven en los apartados §1, §4, §3, §6, §7 y §8 de este ADR, y cada una lo dice en
   `open_doubts[].resolution`. La de severidad alta (`D-2`, la Orden de módulos) es alta por su efecto
   económico, no por falta de decisión: la solución es la del §4.
3. **No hace falta ninguna instantánea histórica nueva** ni ninguna entrada en `sources/MANIFEST.json`:
   las dos normas están fijadas y la redacción 2027 se excluye citando su nota (§1 y §2).
4. **La frontera con el núcleo del IVA queda declarada, no duplicada.** Los tickets `W4-IVR-06`,
   `W4-IVR-07` y `W4-IVR-09` consumen tres magnitudes del núcleo —la base imponible, el apartado del
   art. 91 aplicable y el tipo de la operación— con `from: null` y `status: "pending"`; el integrador
   cierra el contrato cuando el fragmento `iva_nucleo.json` exista.
5. **Deuda documental abierta:** la Orden ministerial anual de índices y módulos (art. 42 RIVA) no está
   en `legalize-es`. Mientras no se fije, el régimen simplificado no puede pasar a `validado_aeat` por sí
   solo: sin la Orden no hay cuota devengada que contrastar, solo el procedimiento.
6. **Riesgo asumido:** la lectura del 1 por ciento del art. 123.uno.A) e) sobre la cuota devengada que
   incluye el recargo (§5) y el orden A → B → C (§5) son lecturas literales, no cifras comprobadas
   contra un modelo de la AEAT. Si el Manual práctico del IVA publica un ejemplo de liquidación del
   régimen simplificado, se contrasta y, si difiere, se enmienda este ADR y se recongelan los tickets
   `W4-IVR-02` y `W4-IVR-06`.
