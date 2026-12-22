# ADR-007: Dudas de los Planners de la Oleada 2B (Extremadura, Illes Balears, Asturias y Castilla-La Mancha)

- **Fecha:** 2026-12-11
- **Estado:** Aceptado
- **Artículos afectados:** Extremadura Decreto Legislativo 1/2018 arts. 3 bis.1, 11 septies y 11 nonies.1; Illes Balears Decreto Legislativo 1/2014 art. 2.a) y b); Asturias Decreto Legislativo 2/2014 arts. 2, 11.1 párrafo segundo, 14.3 y 14.4 y 14 sexdecies.1; Castilla-La Mancha Ley 8/2013 art. 12 bis.1 y disposición adicional segunda; LIRPF arts. 57.1, 63.2 y 74.2.
- **Fuentes:**
  - Textos fijados en `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md`, `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md`, `sources/ccaa/2026/asturias/BOE-A-2015-945.md`, `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md` y `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`. Todas las citas se han copiado de esos ficheros.
  - Manual práctico de Renta 2025 de la AEAT, páginas descargadas el 2026-12-11 con `curl -sL` (cada una lleva su URL en el apartado que la cita). Las páginas están fechadas «17/marzo/2026» en el pie de la sede.
  - `docs/ADR/003-convenciones-de-modelado.md` (§1.2, §3.c, §3.d, §3.e, §4.1 y §4.2), `docs/ADR/004-dudas-planner-oleada-2a.md` (§2 y §6) y `docs/ADR/005-dudas-planner-oleada-2b-canario.md` (§9 y §11).
  - `src/core/fiscal_math.catala_en.md` §2, §3 y §4: contrato de `ScaleBracket`, cálculo de `ProgressiveScale` y redondeo nativo de `money`.

## Contexto y ambigüedad detectada

Los cuatro Planners de la Oleada 2B de este bloque dejaron nueve dudas con `needs_adr: true` —Extremadura D-10, D-11 y D-12; Illes Balears D-IB-10; Asturias D-AS-07, D-AS-08, D-AS-12 y D-AS-13; y Castilla-La Mancha D-CM-02—, que bloquean el arranque de Coders y Oracles (`AGENTS.md` §5.6, `docs/ticket_reports/schema.json`).

Se han contrastado todas con el Manual práctico de Renta 2025 y con el texto fijado. El criterio de resolución, en este orden, es el del protocolo:

1. **Manda el texto legal fijado.** El Manual solo desempata cuando el texto admite dos lecturas.
2. **Una norma que no está en `sources/` no se modela:** el dato entra como `input` del llamador o el supuesto se queda fuera, explicándolo (ADR 003 §4.2).
3. **En empate total**, la lectura más fiel a la letra y más simple de modelar, explicada.

Ocho de las nueve dudas se cierran confirmando la lectura ya congelada (§1, §2, §3, §4, §6, §7, §8 y §9); §5 fija el valor esperado de un caso de la escala, sin cambiar la spec. Ningún ticket se recongela. Se sigue así la lección del ADR 004 §6 y del ADR 005: el 100 % de acuerdo entre Coder y Oracle no garantiza la lectura correcta si los dos comparten la misma interpretación.

## Decisión adoptada

### Extremadura

#### 1. Art. 11 septies: «los tipos medios de gravamen» es el tipo medio general autonómico del art. 74.2 LIRPF (D-10, confirma `W2-EX-13`)

**Pregunta.** La deducción es «el importe que resulte de aplicar los tipos medios de gravamen a la cuantía de la subvención o ayuda que se integre en la base liquidable». El plural «los tipos medios de gravamen» no identifica qué tipos: el medio general estatal (art. 63.2 LIRPF), el general autonómico (art. 74.2 LIRPF) o la suma de los dos. El importe cambia con cada lectura.

**Texto fijado** (`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:623`):

> Los contribuyentes que hubiesen integrado en la base imponible general el importe correspondiente a una subvención o cualquier otra ayuda pública otorgada por la Comunidad Autónoma de Extremadura a enfermos de Esclerosis Lateral Amiotrófica, podrán deducirse de la cuota íntegra el importe que resulte de aplicar los tipos medios de gravamen a la cuantía de la subvención o ayuda que se integre en la base liquidable.

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-extremadura/obtencion-ayudas-subvenciones-personas-enfermedad-amiotrofica.html>), «Cuantía y requisito para la aplicación de la deducción»:

> El importe de esta deducción será el resultado de aplicar los tipos medios de gravamen a la cuantía de la subvención o ayuda que se integre en la base liquidable.

Reproduce el precepto y **no interpreta**: no dice qué tipo medio ni publica ningún ejemplo numérico. La página no desempata.

**Decisión.** El tipo es **el tipo medio de gravamen general autonómico del art. 74.2 LIRPF**, aplicado a la cuantía de la subvención integrada en la base liquidable general. Tres razones, en este orden:

1. La deducción se practica «de la cuota íntegra», y en una ley de tributos cedidos eso es la cuota íntegra **autonómica**: el tipo que mide la carga que esa ayuda soporta en la cuota que se minora es el del art. 74.2.
2. El precepto integra la ayuda en la **base imponible general** y la mide sobre «la cuantía … que se integre en la base liquidable» general, no sobre la del ahorro.
3. Es la lectura que el ADR 005 §9 fijó para la misma fórmula («los tipos medios de gravamen») en el art. 612-13 de Cataluña y la que el Planner de Asturias congeló para el art. 14 quaterdecies. Modelar dos veces las mismas palabras produciría dos importes distintos del mismo precepto.

La suma «estatal + autonómica» queda descartada: el texto dice «los tipos medios de gravamen» en plural como fórmula genérica (la misma que el art. 74.2 usa en singular para su propio tipo), y ningún precepto del tramo autonómico permite minorar la cuota autonómica en un importe calculado con el tipo estatal.

**Contrato.** El scope recibe el tipo como `optional of decimal` en `[0, 1]` (fracción, ADR 003 §3.e.2), con `Absent` cuando la base liquidable general es cero (ADR 003 §3.e.4); `Absent` resuelve en `$0`, porque sin base liquidable general no hay ayuda integrada que pueda soportar cuota. La deducción se acota en `$0` (ADR 003 §4.1) y el producto se hace en `decimal` con un único redondeo.

**Caso de control numérico** (`W2-EX-13`). Entradas: `als_subsidy_in_taxable_base = $6,000.00`, `regional_general_average_tax_rate = 0.1046` (10,46 %, el tipo del art. 74.2 que publica `W2-EX-01`). Cálculo a mano: `6.000,00 × 0,1046 = 627,60`. Resultado: **`als_subsidy_deduction = $627.60`**. Caso con fracción de céntimo, para fijar el redondeo único: `als_subsidy_in_taxable_base = $4,738.55` y el mismo tipo: `4.738,55 × 0,1046 = 495,6523…` → **`$495.65`**. Bajo la lectura «estado + autonomía» (0,1046 + 0,1490 = 0,2508) la deducción del primer caso sería 1.504,80: el caso discrimina.

#### 2. Art. 11 nonies.1: los 200 euros son el tope único de la deducción, no un segundo tramo sumable (D-11, confirma `W2-EX-14`)

**Pregunta.** El art. 11 nonies es nuevo del ejercicio 2026. Fija un máximo de 100 euros por declaración «incrementándose hasta un máximo de 200 euros cuando los gastos estén vinculados a la tenencia de perros de asistencia». ¿Los 200 euros son el tope de toda la deducción o solo de la parte de gastos de perros de asistencia, de modo que con un animal de compañía y un perro de asistencia se deduzcan hasta 300 euros?

**Texto fijado** (`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:663-665`):

> 1\. Los contribuyentes podrán aplicar una deducción del 30 % de las cantidades satisfechas en el período impositivo en concepto de gastos por servicios veterinarios derivados de la tenencia de animales de compañía o de perros de asistencia.
>
> El importe máximo de la deducción será de 100 euros por declaración, incrementándose hasta un máximo de 200 euros cuando los gastos estén vinculados a la tenencia de perros de asistencia.

**Manual de la AEAT.** Sin cita. El índice del Manual práctico de Renta 2025 para Extremadura (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-extremadura.html>, descargado el 2026-12-11 y comprobado entero) no incluye ninguna página de gastos veterinarios: el precepto se añadió por la disposición final 2.14 de la Ley 2/2026, de 3 de agosto, y el Manual cubre el ejercicio 2025.

**Decisión.** **Un único tope**, que vale 200 euros cuando existen gastos vinculados a perros de asistencia y 100 euros en el resto de los casos, aplicado a la deducción del 30 % de la **suma** de los dos tipos de gasto. El sujeto de la frase es «el importe máximo de la deducción» —uno solo— y el verbo es «se incrementa»: la norma eleva el techo del mismo importe, no crea un segundo tramo. Un tramo adicional habría dicho «adicionales» (como el art. 5.Tres.2.b) de Galicia, ADR 004 §1) o habría descrito dos deducciones; la única deducción del artículo es el 30 % de las cantidades satisfechas. Es además la lectura más simple de modelar: un tope y un hecho del llamador, sin reparto de la base entre dos bloques.

**Contrato.** Entradas `companion_animal_veterinary_expenses` y `assistance_dog_veterinary_expenses` (art. 11 nonies.1 y 2.b), el umbral de base imponible del art. 11 nonies.3 (`30.000` individual / `55.000` conjunta) y el tope del apartado 1. La base es la suma y el tope se aplica después del producto, ya en `money`.

**Caso de control numérico** (`W2-EX-14`). Entradas: `companion_animal_veterinary_expenses = $600.00`, `assistance_dog_veterinary_expenses = $200.00`, bases imponibles por debajo del umbral. Cálculo a mano: base `600,00 + 200,00 = 800,00`; `30 % × 800,00 = 240,00`; tope con perro de asistencia, `200,00`; `240,00 > 200,00` → **`veterinary_expenses_deduction = $200.00`**. Con la lectura sumable serían 240,00 (el 30 % no llegaría ni a agotar los dos topes) y con 1.000 euros de gasto serían 300,00; el modelo da 200,00 en los dos casos. Segundo caso, solo animal de compañía: `companion_animal_veterinary_expenses = $400.00`, `assistance_dog_veterinary_expenses = $0.00` → `120,00` con tope `100,00` → **`$100.00`**.

#### 3. Art. 3 bis.1: el ordinal del hijo se cuenta entre los hijos del contribuyente (D-12, confirma `W2-EX-03`)

**Pregunta.** El art. 3 bis, nuevo del ejercicio 2026, da 500 euros «por el primer hijo», 1.000 «por el segundo» y 1.200 «por el tercero y siguientes», deducibles en el año del nacimiento o adopción y en los dos siguientes. No dice si el ordinal se cuenta entre todos los hijos del contribuyente, entre los nacidos en el período o entre los que generan deducción ese año, ni si con dos gemelos se aplican los ordinales primero y segundo.

**Texto fijado** (`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:173-181`):

> ###### Artículo 3 bis. Deducción en la cuota íntegra autonómica por nacimiento o adopción de descendientes.
>
> 1\. Por cada hijo nacido o adoptado en el período impositivo, los contribuyentes podrán deducir de la cuota íntegra autonómica de dicho año y de los dos siguientes:
>
> a) 500 euros por el primer hijo.
>
> b) 1.000 euros por el segundo hijo.
>
> c) 1.200 euros por el tercero y siguientes.

**Manual de la AEAT.** Sin cita. El índice del Manual de Renta 2025 para Extremadura (misma URL que en §2, comprobado entero) no incluye ninguna página del art. 3 bis: se añadió por la disposición final 2.3 de la Ley 2/2026, de 3 de agosto, y el Manual cubre el ejercicio 2025.

**Decisión.** El ordinal es **la posición del hijo entre todos los hijos del contribuyente** (no entre los nacidos en el período ni entre los que generan deducción ese año), y dos gemelos ocupan los ordinales primero y segundo. La escala 500 / 1.000 / 1.200 crece con el tamaño de la familia, igual que la escala de cuantías del mínimo por descendientes de los arts. 58.1 LIRPF y 2 ter de Asturias («por el primero», «por el segundo», «por el tercero»), que se cuenta por la posición del descendiente en la unidad familiar; contar solo los nacidos en el ejercicio convertiría el ordinal en un número de parto y dejaría sin sentido «el tercero y siguientes» para un matrimonio que lleva tres hijos tenidos en tres años distintos.

**Contrato.** La entrada es `birth_or_adoption_ordinals`, la lista de ordinales de los hijos **cuya deducción corresponde al ejercicio** (el año del nacimiento o adopción y los dos siguientes); la ventana temporal la controla el llamador, que solo incluye los hijos que dan derecho, y el prorrateo del art. 3 bis.3 se aplica después, con la base imponible del art. 3 bis.2.

**Caso de control numérico** (`W2-EX-03`). Tercer hijo nacido el 2026 en una unidad con dos hijos anteriores, base imponible 25.000 euros (por debajo de los 30.000 del art. 3 bis.2), un solo contribuyente con derecho: `birth_or_adoption_ordinals = [3]` → **`birth_or_adoption_deduction = $1,200.00`**, el mismo importe en 2026, 2027 y 2028. Mellizos como hijos primero y segundo: `birth_or_adoption_ordinals = [1, 2]` → `500,00 + 1.000,00 =` **`$1,500.00`**, y con dos contribuyentes que conviven con ellos (`taxpayers_sharing_deduction = 2`), `1.500,00 ÷ 2 =` **`$750.00`** cada uno.

### Illes Balears

#### 4. Art. 2: el 10 % no alcanza al mínimo general del contribuyente, que se queda en 5.550 euros (D-IB-10, confirma `W2-IB-02`)

**Pregunta.** ¿El mínimo general del contribuyente se incrementa en el 10 % del art. 2? La página del Manual dedicada a Illes Balears dice 6.105 euros «por importe del mínimo por contribuyente general», el cuadro comparativo del mismo Manual dice 5.550 euros y la enumeración del art. 2 no incluye el mínimo general.

**Texto fijado** (`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:226-236`):

> ###### Artículo 2. Incremento del mínimo personal y familiar.
>
> Se incrementan en un 10 % los importes correspondientes a los mínimos del contribuyente, por descendientes y por discapacidad, que forman parte del mínimo personal y familiar, siguientes:
>
> a) El mínimo del contribuyente mayor de sesenta y cinco años y mayor de setenta y cinco años.
>
> b) El mínimo por el segundo, el mínimo por el tercero y el mínimo por el cuarto y siguientes descendientes.
>
> c) El mínimo por ascendientes.
>
> d) El mínimo por discapacidad.

El mínimo general no incrementado es el del art. 57.1 LIRPF (`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2118`):

> 1\. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.

**Manual de la AEAT.** Se contradice a sí mismo, y las dos páginas se han descargado enteras:

- «Comunidad Autónoma de las Illes Balears: Importes de los mínimos del contribuyente, por descendientes y por discapacidad» (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c14-adecuacion-impuesto-circunstancias-personales/minimo-autonomico-personal-familiar/comunidad-autonoma-illes-balears.html>), bajo el epígrafe «Mínimo del contribuyente mayor de 65 años»: «6.105 euros anuales por importe del mínimo por contribuyente general / Más 1.265 euros anuales por contribuyente mayor de 65 años. / Adicionalmente 1.540 euros anuales por contribuyente mayor de 75 años.»
- «Cuadro comparativo de los importes de los mínimos personales y familiares, estatal y autonómicos para 2025» (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c14-adecuacion-impuesto-circunstancias-personales/minimo-autonomico-personal-familiar/cuadro-minimos-personales-familiares-estatal-autonomicos.html>), fila «C.A Illes Balears»: «5.550 euros anuales, en general. / 6.105 euros anuales si tiene más de 65 años / + 1.265 euros anuales, mayor de 65 años / + 1.540 euros anuales adicionales, mayor de 75 años.»

**El Manual no desempata; el texto fijado sí.** El art. 2 cierra su enumeración con «siguientes:» y la letra a) nombra solo «el mínimo del contribuyente mayor de sesenta y cinco años y mayor de setenta y cinco años»: es una lista cerrada y el mínimo general no está en ella. Los 6.105 euros de la primera página son, además, el mínimo general de **Asturias** (art. 2 bis.1 del Decreto Legislativo 2/2014, `sources/ccaa/2026/asturias/BOE-A-2015-945.md:197`), y la página balear reproduce literalmente las tres primeras líneas de la página asturiana del mismo Manual: es un error de copia, no una segunda lectura. La cifra 6.105 es también exactamente 5.550 × 1,1, de modo que quien lea el art. 2 como un incremento general obtiene la misma cifra por otra vía; el texto, la enumeración cerrada y el cuadro comparativo («5.550 euros anuales, en general») dicen lo contrario.

**Decisión.** El mínimo general del contribuyente en Illes Balears es **5.550,00 euros** y **no se incrementa**. El 10 % alcanza solo a los cuatro supuestos enumerados: el incremento por mayor de 65 años (1.265,00), el incremento adicional por mayor de 75 años (1.540,00), el segundo, tercero y cuarto y siguientes descendientes (2.970,00 / 4.400,00 / 4.950,00), los ascendientes (1.265,00 más 1.540,00) y el mínimo por discapacidad (3.300,00 / 9.900,00 más 3.300,00). El primer descendiente (2.400,00) y el aumento por menor de tres años (2.800,00) quedan en la cuantía estatal.

**Caso de control numérico** (`W2-IB-02`). Entradas: `taxpayer_birth_date = 1960-03-15`, `accrual_date = 2026-12-31` → 66 años cumplidos a la fecha de devengo (arts. 57 y 61.3.ª LIRPF y ADR 002), sin descendientes, ascendientes ni discapacidad. Cálculo a mano: `5.550,00 + 1.265,00 =` **`regional_taxpayer_personal_allowance = $6,815.00`**. Bajo la lectura que incrementa el mínimo general serían `6.105,00 + 1.265,00 = 7.370,00`, 555,00 euros más de mínimo. Y el ajuste del art. 56.3 LIRPF que publica el cierre (`W2-IB-15`) es `6.815,00 − (5.550,00 + 1.150,00) =` **`$115.00`**.

### Asturias

#### 5. Art. 2: la escala se calcula por tramos con `Fiscal_math.ProgressiveScale` y la columna «Cuota íntegra» del BOE no se usa como dato (D-AS-07, fija el valor esperado de `W2-AS-01`)

**Pregunta.** Dos tramos de la escala autonómica tienen cuota con fracción de céntimo (5.257,20 × 12,00 % = 630,864 y 16.592,80 × 21,50 % = 3.567,452). La columna «Cuota íntegra» del BOE solo cierra con el cálculo acumulado exacto redondeado una vez (11.377,616 → 11.377,62), mientras que `Fiscal_math.ProgressiveScale` suma los productos ya redondeados y da 11.377,61. ¿Qué manda: la columna publicada o el cálculo por tramos?

**Texto fijado** (`sources/ccaa/2026/asturias/BOE-A-2015-945.md:172-187`):

> ###### Artículo 2. Escala autonómica aplicable a la base liquidable general.
>
> La escala autonómica aplicable a la base liquidable general del impuesto sobre la renta de las personas físicas será la siguiente:
>
> | Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
> | --- | --- | --- | --- |
> | – | 0,00 | 12 450,00 | 9,00 |
> | 12 450,00 | 1 120,50 | 5 257,20 | 12,00 |
> | 17 707,20 | 1 751,36 | 15 300,00 | 14,00 |
> | 33 007,20 | 3 893,36 | 20 400,00 | 19,20 |
> | 53 407,20 | 7 810,16 | 16 592,80 | 21,50 |
> | 70 000,00 | 11 377,62 | 20 000,00 | 22,50 |
> | 90 000,00 | 15 877,62 | 85 000,00 | 25,00 |
> | 175 000,00 | 37 127,62 | En adelante | 26,00 |

**Manual de la AEAT.** Sin cita: el Manual no reproduce la escala autonómica ni sus cuotas acumuladas. No hay página que desempate.

**Lo que ya está decidido en el repo, y por qué manda aquí.** Las escalas ya integradas —Andalucía (art. 23) y Madrid (art. 1)— se modelan con `Fiscal_math.ProgressiveScale` y **la columna «Cuota íntegra» no se guarda**: `docs/wave2_backlog/madrid.json`, `scale.brackets`, dice literalmente «la columna «Cuota íntegra» del BOE no se guarda: se contrasta en los tests», y `src/core/fiscal_math.catala_en.md` §2 lo razona («guardarla permitiría que la tabla se contradijera a sí misma»). El tipo `ScaleBracket` tiene tres campos —`bracket_floor`, `bracket_width`, `applicable_rate`— y no tiene cuota. Madrid sí tiene amplitudes con céntimos (13.362,22 / 5.642,41 / 16.421,05 / 21.894,72) y su columna cierra igual por los dos caminos, así que ninguna de las dos comunidades se topó con este caso: **la misma cuestión no estaba resuelta en ningún sitio y se resuelve aquí para toda la oleada.**

Por otro lado, `src/core/fiscal_math.catala_en.md` §4.3 previó exactamente este supuesto y fijó la respuesta: «Amplitudes con céntimos impares podrían desviar hasta un céntimo por tramo. … Ninguna norma de `sources/` fija ese redondeo y `AGENTS.md` §1.1 prohíbe inventarlo, así que no se corrige: se documenta y se fija con un caso en los tests.»

**Decisión.** Se usa **el cálculo por tramos de `Fiscal_math.ProgressiveScale`**, y **no** la cuota acumulada publicada. La cuota de la escala del art. 2 es la suma de los productos ya redondeados, un único redondeo por tramo (ADR 003 §3.c.2: un `money` intermedio es legítimo cuando el importe intermedio es él mismo un importe legal, y el producto de un tramo lo es). Consecuencias, todas verificadas:

| Base liquidable general | Modelo (`ProgressiveScale`) | Columna del BOE | Diferencia |
| --- | ---: | ---: | ---: |
| 12.450,00 | 1.120,50 | 1.120,50 | 0,00 |
| 17.707,20 | 1.751,36 | 1.751,36 | 0,00 |
| 33.007,20 | 3.893,36 | 3.893,36 | 0,00 |
| 53.407,20 | 7.810,16 | 7.810,16 | 0,00 |
| 70.000,00 | 11.377,61 | 11.377,62 | −0,01 |
| 90.000,00 | 15.877,61 | 15.877,62 | −0,01 |
| 175.000,00 | 37.127,61 | 37.127,62 | −0,01 |

La divergencia **no** se limita a los límites publicados: aparece en cualquier base en la que las fracciones de céntimo de los tramos se acumulen (con 20.000,00 la suma de tramos da 2.072,35 y el acumulado exacto 2.072,36). Es un artefacto de redondeo de la escala genérica, no un error del Coder ni del Oracle.

Se descarta la otra salida —añadir la cuota acumulada a `ScaleBracket` o un scope de escala propio que acumule en `decimal`—: cambiaría un tipo del núcleo que usan las 15 comunidades y la Oleada 1 (`AGENTS.md` §5.1 y `docs/CATALA_1X_SPEC.md` §7 prohíben reimplementar la aritmética), contradeciría el ADR 003 §1.2.2 y dejaría la tabla del BOE como fuente de un importe que la propia tabla contradice en los tramos interiores. Si en el futuro se fija una regla de redondeo de escala en `sources/`, este apartado pasa a «Reemplazado» y se reescribe `Fiscal_math`.

**Caso de control numérico** (`W2-AS-01`, obligatorio para el Coder y para el Oracle). Entrada: `general_taxable_base = $70,000.00`, mínimo autonómico `$0` y sin anualidades por alimentos:

| Tramo | Base del tramo | Tipo | Producto | Redondeo |
| --- | ---: | ---: | ---: | ---: |
| 0,00 – 12.450,00 | 12.450,00 | 9,00 % | 1.120,50 | 1.120,50 |
| 12.450,00 – 17.707,20 | 5.257,20 | 12,00 % | 630,864 | 630,86 |
| 17.707,20 – 33.007,20 | 15.300,00 | 14,00 % | 2.142,00 | 2.142,00 |
| 33.007,20 – 53.407,20 | 20.400,00 | 19,20 % | 3.916,80 | 3.916,80 |
| 53.407,20 – 70.000,00 | 16.592,80 | 21,50 % | 3.567,452 | 3.567,45 |
| **Suma** | | | | **11.377,61** |

Resultado: **`regional_general_gross_tax = $11,377.61`** con `general_taxable_base = $70,000.00`, frente a los 11.377,62 de la columna del BOE: el Oracle **debe esperar 11.377,61** y no puede deducir el caso de la columna publicada. En `base_amount = $53,407.20` el modelo coincide con el BOE (**`$7,810.16`**), que es el caso que fija que la divergencia es de redondeo y no de escala.

#### 6. Art. 14.3 y 14.4: se acota en 1.000 euros y se prorratea después (D-AS-08, confirma `W2-AS-17`)

**Pregunta.** El art. 14.3 fija el importe máximo en «1.000 euros por contribuyente» y el art. 14.4 manda prorratear «la deducción» por partes iguales entre los contribuyentes con derecho sobre los mismos bienes. ¿Se acota primero en 1.000 euros y se prorratea después, o cada copropietario aplica su propio tope sobre su parte de inversión?

**Texto fijado** (`sources/ccaa/2026/asturias/BOE-A-2015-945.md:431` y `:433`):

> 3\. La deducción se aplicará en el ejercicio en que se obtenga la certificación de la gestión forestal sostenible y el importe máximo será de 1.000 euros por contribuyente.
>
> 4\. Cuando exista más de un contribuyente con derecho a la aplicación de la deducción en relación con los mismos bienes y aquéllos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-principado-asturias/certificacion-gestion-forestal-sostenible.html>), «Cuantía y límite máximo de la deducción» y «Condiciones y otros requisitos»:

> La deducción se aplicará en el ejercicio en que se obtenga la certificación de la gestión forestal sostenible y el importe máximo será de 1.000 euros por contribuyente.
>
> Cuando exista más de un contribuyente con derecho a la aplicación de la deducción en relación con los mismos bienes y aquellos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.
>
> Se entenderá por los mismos bienes, a efectos de aplicar el prorrateo de la deducción, los montes … que constituyan una finca o parcela independiente, con referencia catastral que la identifique delimitando su ámbito espacial, pertenecientes a varios dueños pro indiviso o en régimen de copropiedad.

El Manual repite las dos reglas sin conciliarlas, pero su tercera frase decide el objeto: lo que se reparte es **una deducción referida a los montes**, es decir a una certificación y a una inversión comunes, no a una inversión por cabeza.

**Decisión.** **Acotar primero, prorratear después**: `min(30 % × (inversión − subvenciones); 1.000,00) ÷ número de contribuyentes con derecho`. Es la única lectura que hace operativo el apartado 4 —si cada uno calculara sobre su parte de inversión, el prorrateo no tendría nada que repartir— y la única en la que la suma de lo deducido por todos los copropietarios no supera el importe máximo del apartado 3. El tope «por contribuyente» se cumple por construcción, porque cada parte es menor o igual que el total acotado. Toda la cadena (base, 30 %, tope y reparto) se arrastra en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d.1).

**Caso de control numérico** (`W2-AS-17`). Entradas: `investment_amount = $5,000.00`, `public_subsidies_for_certification = $0.00`, `taxpayers_sharing_deduction = 3`. Cálculo a mano: `30 % × 5.000,00 = 1.500,00`; tope `1.000,00`; `1.000,00 ÷ 3 = 333,3333…` → **`forest_certification_deduction = $333.33`** por contribuyente (un solo redondeo). Segundo caso, sin tope: `investment_amount = $2,000.00`, dos copropietarios → `600,00 ÷ 2 =` **`$300.00`**. Bajo la lectura «cada uno sobre su parte de inversión», con una inversión de 5.000,00 repartida en tercios, cada uno deduciría `min(30 % × 1.666,66; 1.000) = 499,998 → 500,00` y la suma sería 1.500,00: el caso discrimina.

#### 7. Art. 14 sexdecies.1: los 28.000 euros son un umbral único de la declaración, sin distinguir modalidad (D-AS-12, confirma `W2-AS-15`)

**Pregunta.** El umbral de 28.000 euros de base imponible de la deducción por gastos vitales no distingue entre tributación individual y conjunta, a diferencia de las demás deducciones personales del fragmento, que tienen un par 35.000 / 45.000. ¿Es un umbral único por declaración?

**Texto fijado** (`sources/ccaa/2026/asturias/BOE-A-2015-945.md:767`):

> 1\. Los contribuyentes de hasta 35 años de edad cuya base imponible no resulte superior a 28.000 euros anuales, podrán deducirse el importe de las cantidades satisfechas en concepto de: …

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-principado-asturias/gastos-vitales-que-incurran-contribuyentes-anos.html>), «Requisitos y otras condiciones para la aplicación de la deducción»:

> Que la suma de las bases imponibles general y del ahorro, casillas [0435] y [0460] de la declaración, no supere los 28.000 euros anuales.

Y la misma página, «Precisiones»:

> En el supuesto de tributación conjunta, cuando varios miembros de la unidad familiar cumplan los requisitos para la aplicación de la deducción el límite anterior se aplicará para cada uno de ellos y no por declaración.

**Decisión.** Se confirma la lectura congelada y el Manual la respalda en los dos sentidos: el umbral de 28.000 es **uno solo, por declaración**, medido sobre la suma de las bases imponibles general y del ahorro de la declaración (las casillas [0435] y [0460] que el Manual nombra son las de la declaración, no las de cada miembro), y no hay umbral de 45.000 para la conjunta porque el precepto no lo fija y añadirlo sería inventar una regla; el tope de la deducción, en cambio, **sí** es por contribuyente en la conjunta («el límite anterior se aplicará para cada uno de ellos y no por declaración»), que es lo que ya modela `maximum_deduction` con `youngest_completed_age_in_period`. La consecuencia se documenta y se acepta: en tributación conjunta la unidad familiar puede perder la deducción por la base agregada de uno solo de sus miembros, y es exactamente lo que el Manual describe.

**Caso de control numérico** (`W2-AS-15`). Entradas: `general_tax_base = $26,000.00`, `savings_tax_base = $2,000.00` (suma 28.000,00, en el límite), `vital_expenses = $3,000.00`, `youngest_completed_age_in_period = 27` → tope del tramo 26-30: `1.500,00`; la deducción es el importe de los gastos acotado por el tope: **`vital_expenses_deduction = $1,500.00`**. Frontera superior: `general_tax_base = $26,000.01` y `savings_tax_base = $2,000.00` → **`$0.00`**. Y en conjunta con dos miembros de 27 y 40 años y bases agregadas de 40.000,00: **`$0.00`** para toda la declaración, sin umbral de 45.000 que la salve.

#### 8. Art. 11.1, párrafo segundo: el límite de base imponible alcanza solo a las unidades equiparadas, no a las que ostentan el título (D-AS-13, confirma `W2-AS-09`)

**Pregunta.** El párrafo segundo del art. 11.1 equipara a la categoría general «las familias que a fecha de devengo del impuesto estén constituidas por uno o dos ascendientes con dos hijos» y añade el límite de base imponible «en este supuesto». ¿El límite alcanza a una familia numerosa con título cuya unidad tenga dos hijos —por ejemplo, porque uno de ellos tiene una discapacidad—?

**Texto fijado** (`sources/ccaa/2026/asturias/BOE-A-2015-945.md:377-383`):

> 1\. Los contribuyentes que formen parte de una unidad familiar que, a fecha de devengo del impuesto, ostente el título de familia numerosa expedido por la autoridad competente en materia de servicios sociales, tendrán derecho a una deducción de:
>
> a) 1000 euros para familias numerosas de categoría general.
>
> b) 2000 euros para familias numerosas de categoría especial.
>
> Se equiparan a familia numerosa de categoría general, a los efectos de la presente deducción, las familias que a fecha de devengo del impuesto estén constituidas por uno o dos ascendientes con dos hijos, sean o no comunes. En este supuesto solo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35 000 euros en tributación individual ni a 45 000 euros en tributación conjunta.

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-principado-asturias/familias-numerosas.html>), «Cuantía de la deducción»:

> Se equiparan a familia numerosa de categoría general, a los efectos de la presente deducción, las familias que a fecha de devengo del impuesto estén constituidas por uno o dos ascendientes con dos hijos, sean o no comunes. En este supuesto sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35.000 euros en tributación individual ni a 45.000 euros en tributación conjunta.

Reproduce el texto palabra por palabra y **no resuelve** el caso de la unidad con dos hijos y título: no hay cita que desempate.

**Decisión.** Se **confirma** la lectura congelada. El límite de 35.000 / 45.000 alcanza **solo** a la unidad que tiene derecho a la deducción **por la equiparación** del párrafo segundo, es decir, la que no ostenta el título y está constituida por uno o dos ascendientes con dos hijos. La unidad que ostenta el título de familia numerosa entra por el párrafo primero y no tiene límite de base imponible, tenga los hijos que tenga. Razones, en orden:

1. «En este supuesto» sigue inmediatamente a la frase que crea la equiparación («Se equiparan a familia numerosa de categoría general, a los efectos de la presente deducción, las familias…»): el supuesto es el de la equiparación. Quien ya ostenta el título no necesita equipararse a nada; su derecho nace del párrafo primero, que no contiene límite alguno. Extender el límite a ese párrafo es añadirle una condición que el párrafo primero no tiene (`AGENTS.md` §1.1).
2. La lectura contraria daría a una familia numerosa de categoría general con título y dos hijos un trato peor que a la de tres hijos con el mismo título, y haría depender el párrafo primero del segundo, que se presenta como una extensión («a los efectos de la presente deducción»), no como una restricción.
3. La entrada `two_children_household_without_title` no es una condición negativa del modelo (`AGENTS.md` §1.2 prohíbe `not` para silenciar un `Conflict`): es un hecho positivo que aporta el llamador, «la unidad accede a la deducción por la equiparación del párrafo segundo», y el modelo lo usa en una excepción positiva.

**Alcance.** Qué categoría tiene una unidad con título lo decide la Ley 40/2003, de 18 de noviembre, a la que remite el art. 11.2 y que **no está** en `sources/MANIFEST.json`: es un hecho del llamador (ADR 003 §4.2). Las tres precisiones del Manual sobre el prorrateo se mantienen.

**Cambio de spec.** Ninguno: `W2-AS-09` conserva su `catala-metadata` y su huella (`1e26924c…7bac`). [Nota del Integrador: el borrador de este ADR sustituía la lectura congelada; se revisó en la integración y se confirma la del Planner.]

**Caso de control numérico** (`W2-AS-09`, el que discrimina las dos lecturas). Entradas: `large_family_category = General`, `two_children_household_without_title = true`, `general_tax_base = $38,000.00`, `savings_tax_base = $2,000.00` (base imponible 40.000,00), `filing_mode = Individual`, `taxpayers_sharing_deduction = 1` → supera los 35.000 del párrafo segundo → **`large_family_deduction = $0.00`**. Misma unidad con 30.000,00 de base → **`$1,000.00`**. Unidad con título general y dos hijos (`two_children_household_without_title = false`) con 40.000,00 → **`$1,000.00`**: el límite no aplica (la otra lectura daba 0,00). Unidad con título especial y 40.000,00 → **`$2,000.00`**.

### Castilla-La Mancha

#### 9. Art. 12 bis.1: el cuarto supuesto del Manual (zonas rurales intermedias) no se modela (D-CM-02, confirma `W2-CM-10`)

**Pregunta.** El fichero fijado enumera tres supuestos (zonas de intensa despoblación, de extrema despoblación y en riesgo de despoblación) con seis porcentajes. El Manual de Renta 2025 añade un cuarto supuesto —zonas rurales intermedias con predominio de la actividad agrícola, al 15 %— y lo apoya en la disposición adicional sexta de la Ley 2/2021 y en la disposición adicional segunda de la Ley 8/2013. ¿Se modela ese cuarto supuesto?

**Texto fijado** (`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:457-475`):

> ###### Artículo 12 bis. Deducción por residencia habitual en zonas rurales.
>
> 1\. Los contribuyentes que teniendo su residencia habitual en alguno de los municipios incluidos en las zonas a que se refieren los artículos 12 y 13 de la Ley 2/2021, de 7 de mayo, de Medidas Económicas, Sociales y Tributarias frente a la Despoblación y para el Desarrollo del Medio Rural en Castilla-La Mancha, cumplan además el requisito de estancia efectiva en el mismo en los términos previstos en el artículo 5 de la ley antes citada, podrán aplicarse en la cuota íntegra autonómica la que corresponda de las siguientes deducciones:
>
> a) Por residencia habitual en un municipio incluido en una zona de intensa despoblación: …
>
> b) Por residencia habitual en un municipio incluido en una zona de extrema despoblación: …
>
> c) Por residencia habitual en un municipio incluido en una zona en riesgo de despoblación: …

La disposición adicional segunda de la propia Ley 8/2013, que el Manual cita como apoyo, sí está fijada, y regula algo distinto (`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:1186-1188`):

> A efectos de aplicación de las deducciones previstas en los artículos 12 bis, 12 ter y 12 quater se tomará como población de los municipios la que, conforme a su respectivo padrón municipal, tuvieran a 1 de enero de cada año.
>
> No obstante, a los efectos indicados en el párrafo anterior no se tomarán en consideración las variaciones de población respecto al padrón municipal de 2021 que supongan una minoración o inaplicación de las deducciones que conforme al mismo resultasen procedentes. …

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-castilla-mancha/residencia-habitual-zonas-rurales.html>), «Cuantía de la deducción»:

> D) Residencia habitual en municipios incluido de una de las zonas rurales intermedias con predominio de la actividad agrícola a que se refiere la disposición adicional sexta de la Ley 2/2021: El 15 por 100 de la cuota íntegra autonómica, si se trata de un municipio de una zona rural intermedia con predominio de la actividad agrícola, con población inferior a 2.000 habitantes, que hayan perdido población durante los cinco años anteriores a 1 de enero de 2021.

**Decisión.** **No se modela.** El texto fijado del art. 12 bis tiene tres letras y su apartado 1 remite solo a «los artículos 12 y 13 de la Ley 2/2021»: el supuesto de las zonas rurales intermedias no está en el precepto. La regla del protocolo es que una norma que no está en `sources/` no se modela (ADR 003 §4.2, `AGENTS.md` §1.1), y aquí ni siquiera hace falta la norma ausente para decidir: el porcentaje del 15 % y la definición de la zona tampoco están en el texto fijado, así que modelarlos sería escribir en el módulo un supuesto y un tipo que ley fijada no contiene.

Dos comprobaciones refuerzan la decisión y quedan anotadas:

1. **El Manual no es coherente consigo mismo.** Su letra D) apoya el supuesto en la **disposición adicional sexta** de la Ley 2/2021, pero su propio apartado de requisitos define las zonas rurales intermedias con el **artículo 14** de la misma ley («aquellas agrupaciones de municipios o núcleos de población, con una densidad de población superior a 20 habitantes por km2 e inferior a 50 habitantes por km2…»). Ninguna de las dos está fijada.
2. **La disposición adicional segunda de la Ley 8/2013 que el Manual cita no crea ningún supuesto:** solo fija qué padrón se toma como población y que no se aplican las minoraciones respecto del padrón de 2021. Ese contenido ya está modelado como dato del llamador (`municipality_population`).

El supuesto queda fuera del fragmento (`out_of_scope`, entrada ya existente) y no entra como `input` del llamador: una entrada que solo sirviera para inyectar un tipo que la ley fijada no fija trasladaría al llamador una decisión que es de la norma. Si en una oleada posterior se fija la Ley 2/2021 en `sources/MANIFEST.json`, se abre la duda otra vez, se añade el cuarto supuesto con su 15 % y se recongela `W2-CM-10`.

**Caso de control numérico** (`W2-CM-10`). Entradas: `regional_gross_tax = $2,207.00`, `municipality_population = 1500`, `intense_depopulation_zone = true` (los otros dos booleanos en `false`) → `20 % × 2.207,00 =` **`rural_residence_deduction = $441.40`**. Y el caso que fija la exclusión: municipio de 1.500 habitantes de una zona rural intermedia con predominio de la actividad agrícola, con los tres booleanos en `false` → **`$0.00`**; el 15 % que el Manual publica para ese supuesto serían `0,15 × 2.207,00 = 331,05`, importe que el modelo no produce y no debe producir.

#### 10. Art. 14 decies: la edad y la familia numerosa o monoparental son dos entradas distintas (recongela W2-AS-14)

Cruce de W2-AS-14. La spec congelada reunía en un único booleano, `enhanced_percentage_condition_met`, dos hechos que el precepto separa: ser «contribuyente de hasta 35 años» y ser «miembro de familia numerosa o monoparental». Dentro de los concejos en riesgo de despoblamiento o en crisis demográfica (apartado 1) cualquiera de los dos eleva el porcentaje del 5 al 10 %; fuera de ellos (apartado 2) **solo** la edad da derecho, al 5 % y con el límite de 250.000 euros de valor. Con un único booleano, un contribuyente de 40 años de familia numerosa que compra fuera de un concejo obtendría el 5 % que el apartado 2 no le concede. **Decisión:** se recongela `AsturiasCollectiveHousingDeduction` con `taxpayer_up_to_35_years` y `large_or_single_parent_family_member` en lugar de `enhanced_percentage_condition_met`. La edad incluye el año en que se cumplen 36 (Manual práctico de Renta 2025) y la resuelve el llamador. **Casos de control** (base de 10.000,00, sin reparto, renta dentro del límite): 40 años, familia numerosa, fuera de concejo: **0,00**; el mismo dentro de concejo: **1.000,00**; 30 años, fuera de concejo, valor 250.000,00: **500,00**.

#### 11. Art. 3 y 3 quater de Illes Balears: requisitos del arrendador y tipo de interés variable (sin recongelado, W2-IB-03)

Cruce de W2-IB-03 (cola de Luffy). Dos dudas del Oracle:

- **`landlord_requirements_met` (art. 3.4, párrafo segundo):** los requisitos a) a d) se exigen «cuando […] el contribuyente sea el arrendador de la vivienda». **Decisión:** el booleano significa «se cumplen los requisitos del arrendador, o no son exigibles porque el contribuyente invierte en su propia vivienda habitual». El llamador entrega `true` cuando no es arrendador. Con `false` la deducción es 0,00, como ya prueban los dos ficheros.
- **Tipo de interés variable (art. 3 quater.1):** que el préstamo sea «con tipo de interés variable» delimita el supuesto de la deducción, igual que la condición 1.ª (vivienda habitual), que ya acredita el llamador. **Decisión:** es precondición del llamador, que solo invoca `BalearicIslandsVariableMortgageInterestDeduction` para préstamos a tipo variable; el contrato del `scope` lo documenta.

No cambia la `catala-metadata` congelada: los dos puntos se resuelven por la semántica de las entradas, y los casos del Oracle siguen valiendo.

#### 12. Arts. 5 bis.2 y 5 ter.2 de Illes Balears: el tope de 660 euros también se prorratea en las cesiones de menos de un año (sin recongelado, W2-IB-08)

Cruce de W2-IB-08 (cola de Luffy). El texto fija «el límite de la deducción aplicable es de 660 euros por ejercicio» y añade que, si la cesión de uso o el comodato dura menos de un año, «esta deducción se debe prorratear en función del número de días del periodo anual», sin decir si el prorrateo alcanza al límite. El Coder prorratea el importe ya acotado y el Oracle prorrateaba la cuantía y mantenía el límite entero. **Decisión:** se sigue el Manual práctico de la AEAT, que en estas cesiones prorratea «el límite máximo» por los días del periodo, igual que la base. Las dos formas de escribirlo coinciden: `min(15 % × A, 660) × días ÷ 365` es igual que `min(15 % × A × días ÷ 365, 660 × días ÷ 365)`. Vale también para el límite de 1.200 euros del proyecto propio de la Administración y para el mecenazgo deportivo del art. 5 ter.

**Casos de control** (`A = 30.000,00`, 182 días): **329,10** (y no 660,00). Proyecto propio con `A = 4.800,00` y 182 días: rama del 15 % **329,10**, rama del 25 % **598,36**.

#### 13. Arts. 6 ter y 6 quater de Illes Balears: las dos reducciones del 50 % se componen (sin recongelado, W2-IB-12)

Cruce de W2-IB-12 (cola de Luffy). El apartado 3 da a quien supera los límites de renta «el 50 % de la deducción correspondiente» y el apartado 4, cuando concurren dos progenitores que no optan por la conjunta, fija para cada uno «el 50% de este importe». El Oracle preguntaba si las dos mitades se componen o prevalece una sola. **Decisión:** se componen en el orden del texto. Primero se determina la deducción que corresponde al contribuyente, ya reducida a la mitad por el exceso de renta (apartado 3), y después el apartado 4 reparte ese importe entre los progenitores. Ninguno de los dos apartados excluye al otro, y «este importe» remite a la deducción que corresponda, no a la cuantía bruta del apartado 1. Las dos fracciones se aplican en `decimal` y el resultado se convierte a `money` una sola vez (ADR 003 §3.d). Vale igual para el art. 6 quater, que reproduce la misma estructura.

**Casos de control** (primer hijo, 900,00): renta por encima del límite y dos progenitores en declaraciones separadas: **225,00** (900 × ½ × ½); solo el exceso de renta: **450,00**; solo los dos progenitores: **450,00**; ninguna de las dos: **900,00**.

#### 14. Art. 7 ter.5 de Illes Balears: el ajuste por isla es solo para el apartado 2 y lo señala `destination_island` (sin recongelado, W2-IB-14)

Cruce de W2-IB-14 (cola de Luffy). El apartado 5 reduce un 30 % los límites del apartado 3 en Mallorca y los incrementa un 30 % en Formentera solo para «los contribuyentes mencionados en el apartado 2» (Policía Nacional y Guardia Civil con destino efectivo en las islas). La `catala-metadata` congelada no tiene una entrada que distinga a esos contribuyentes de los perceptores del complemento de difícil cobertura del apartado 1: `destination_island` es la única señal. **Decisión:** `destination_island` significa «isla a efectos del ajuste del apartado 5». El llamador entrega `Mallorca` o `Formentera` solo para los contribuyentes del apartado 2 destinados en esas islas, y `OtherIsland` para todos los perceptores del complemento del apartado 1, estén en la isla que estén, y para los del apartado 2 destinados en Menorca, Ibiza o Cabrera. Con `OtherIsland` los límites de 2.000 y 1.000 euros se aplican sin ajuste. El prorrateo por días de destino en varias islas (apartado 5, párrafo segundo) sigue siendo del llamador, igual que la condición de destino durante más de la mitad del periodo.

**Casos de control** (base imponible individual de 30.000,00, gastos de 10.000,00): perceptor del complemento del apartado 1 en Mallorca (`OtherIsland`): **2.000,00**; guardia civil destinado en Mallorca: **1.400,00**; destinado en Formentera: **2.600,00**.

#### 15. Regla general: un booleano de requisitos exigibles solo en uno de los supuestos significa «se cumplen o no son exigibles» (sin recongelado, W2-CL-11)

Cruce de W2-CL-11 (cola de Luffy). El art. 8.4 de la ley de Castilla y León extiende la deducción por fomento del emprendimiento a la aportación de capital a sociedades que cumplan sus letras a) y b) («también será de aplicación»), y la spec congelada reúne esas condiciones en `holding_company_requirements_met` sin una entrada que distinga a la sociedad de aportación de la sociedad operativa del apartado 1. Es la misma forma que §11 resolvió para `landlord_requirements_met`. **Decisión:** se generaliza §11. Cuando la `catala-metadata` congelada reúne en un booleano requisitos que el texto exige solo en uno de los supuestos del precepto, el booleano significa «se cumplen esos requisitos, o no son exigibles porque el contribuyente no está en ese supuesto»: el llamador entrega `true` fuera del supuesto, y `false` solo cuando está en él y no los cumple, con resultado 0,00. No se recongela la spec, y los casos del Oracle construidos con `false` siguen valiendo. En W2-CL-11, una sociedad del apartado 1 entra con `holding_company_requirements_met = true`.

**Caso de control** (W2-CL-11, inversión de 5.000,00, 10 % del capital, 3 años): sociedad de aportación que no cumple el 8.4 (`false`): **0,00**.

#### 16. Castilla-La Mancha, W2-CM-09: los umbrales de la base liquidable son del art. 12 quater, y el tope prorrateado del art. 12 ter.2 va en `decimal` (sin recongelado de la `catala-metadata`)

Cruce de W2-CM-09 (cola de Luffy). Dos puntos:

- **Umbrales inalcanzables:** los `boundary_thresholds` de W2-CM-09 incluían 22.946 y 31.485 euros, que son la base **liquidable** del art. 12 quater.1.a) (`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`, línea 525). Ningún `scope` de W2-CM-09 recibe esa magnitud: sus arts. 12, 12 ter y 12 octies limitan la base **imponible** (12.500 / 25.000 y 27.000 / 36.000 euros). **Decisión:** los dos importes salen de los `boundary_thresholds` de W2-CM-09 y quedan solo en W2-CM-11, que es el ticket del art. 12 quater. Regla general: un umbral en dinero de un ticket tiene que poder alcanzarse con una entrada de su propia `catala-metadata` congelada.
- **Tope del art. 12 ter.2:** las `rounding_notes` del ticket ya dicen que el art. 12 ter «compone en `decimal` el coeficiente del 15 %, la base acotada por el tope de la vivienda repartido por titularidad y la minoración por reinversión». **Decisión:** el tope de 180.000 euros repartido por titularidad no se redondea a `money`; se arrastra en `decimal` hasta la única conversión final (ADR 003 §3.d y ADR 004 §7). Un tope prorrateado es un importe calculado, no uno que la ley nombre.

#### 17. Un fichero de tests que no ejecuta ningún caso no acredita nada (W2-CB-09)

Cruce de W2-CB-09. El ticket es correcto, pero la duda del Oracle destapó un hueco del proceso: el Oracle de W2-CB-05 (`src/ccaa/tests/test_cantabria_foster_and_single_parent_deductions_oracle.catala_en.md`, ya fusionado en `feat/wave2b-luffy`) marca 35 de sus 36 casos con `##[test]`, que Catala no reconoce, y `clerk test` informa «0 fallos» sobre 1 caso ejecutado (los otros 35 no corren). **Decisión:**

1. «Cero fallos» y «cero casos» son estados distintos: un fichero de tests solo acredita verificación si ejecuta al menos un caso en cada backend.
2. El único marcador de test es `#[test]` dentro de un bloque catala. Cualquier variante (`##[test]`, `#[Test]`) en `src/**/tests/` es un error de formato.
3. Puertas: `scripts/check_repo.py` falla si un `test_*.catala_en.md` de `src/` no tiene ningún `#[test]` dentro de un bloque catala o tiene una variante; `cross_check_wave2.py` marca como error un backend cuyo resumen trae `total == 0`.
4. W2-CB-05 se reabre: se corrige el marcador y sus casos se cruzan con el Coder antes de integrar Cantabria en `main`.

La duda de W2-CB-09 se cierra con esta cita (`needs_adr: false`): la regla es de proceso y no cambia el modelo.

#### 18. Castilla y León, W2-CL-05: el prorrateo del art. 10.3.a) alcanza a los partos y adopciones múltiples del art. 4.4 (recongelado)

Cruce de W2-CL-05. El art. 10.3.a) del Decreto Legislativo 1/2013 (`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`, línea 500) dice: «Cuando exista más de un contribuyente con derecho a practicar las deducciones establecidas en los artículos 3 a 5, ambos incluidos, el importe de las mismas se prorrateará en la declaración de cada uno de ellos». El art. 4.4 está dentro del art. 4, pero la `catala-metadata` congelada (huella `506d95bf…`) solo daba el divisor al `scope` del art. 4.5. Ningún otro `scope` lo suple: la entrada del art. 4.4 es `birth_or_adoption_deduction_per_child` de W2-CL-04, definida «antes del prorrateo del art. 10.3.a)», y `CastileAndLeonTaxLiability` (W2-CL-15) suma `regional_deductions` sin dividir. Con dos progenitores con derecho, cada declaración publicaba el importe entero.

**Decisión:** manda el texto literal. Se recongela W2-CL-05 (nueva huella `f6023176…`):

- `CastileAndLeonMultipleBirthDeduction` gana `input taxpayers_sharing_deduction content integer` e `internal sharing_share content decimal`, con la misma semántica que en W2-CL-04 y en el art. 4.5: partes iguales, y un cero es un dato fuera de la precondición «entero ≥ 1» (ADR 003 §4.4).
- `multiple_birth_amount` y `additional_multiple_birth_amount` pasan a `decimal`. El resultado es `(porcentaje × suma de los importes + 901 si procede) × sharing_share`, convertido a `money` una sola vez (ADR 003 §3.d). Es el mismo tratamiento que ADR 004 §7 y §10.
- El 901 euros de la letra c) también se prorratea, porque es una deducción del art. 4.

**Casos de control** para el Coder y el Oracle. Primer y segundo hijo de un parto doble en el período: importes 1.010 y 1.475, así que la letra c) no se devenga.

| Caso | Resultado |
| :--- | :--- |
| Un contribuyente con derecho | 1.242,50 |
| Dos contribuyentes con derecho | 621,25 |
| Lista vacía, parto múltiple en el año anterior y dos contribuyentes | 450,50 |
| Lista vacía, parto múltiple en el año anterior y tres contribuyentes | 300,33 (901 / 3 = 300,333…) |

## Consecuencias

- **`open_doubts` cerradas.** D-10, D-11, D-12, D-IB-10, D-AS-07, D-AS-08, D-AS-12, D-AS-13 y D-CM-02 pasan a `needs_adr: false` con su `resolution` y su `adr`, y `planner_reading` queda marcada como lectura previa a este ADR.
- **Ninguna spec se recongela.** El borrador recongelaba `W2-AS-09` (§8); en la integración se confirmó la lectura del Planner y se restauraron su `catala_metadata` y las huellas de `docs/wave2_backlog/asturias.json`.
- **Casos de control obligatorios para el Coder y el Oracle:** los de §1 (627,60 y 495,65), §2 (200,00 y 100,00), §3 (1.200,00 / 1.500,00 / 750,00), §4 (6.815,00 y el ajuste de 115,00), §5 (11.377,61 en 70.000,00 frente a 11.377,62 del BOE, y 7.810,16 en 53.407,20), §6 (333,33 y 300,00), §7 (1.500,00 en el límite, 0,00 en 28.000,01 y 0,00 en la conjunta con 40.000,00), §8 (0,00 con dos hijos sin título y 40.000,00, 1.000,00 con 30.000,00, 1.000,00 con título general, dos hijos y 40.000,00, y 2.000,00 con título especial) y §9 (441,40 y el 0,00 del cuarto supuesto).
- **El Oracle de `W2-AS-01` no puede deducir sus casos de la columna «Cuota íntegra».** Desde 70.000,00 euros, y en cualquier base interior en la que se acumulen fracciones de céntimo, la cifra correcta es la del cálculo por tramos; el caso de 53.407,20 fija que en los límites exactos las dos vías coinciden.
- **Pendientes de contraste con Renta WEB:** §1 (qué tipo medio aplica la AEAT en la práctica), §2 (alcance del incremento), §3 (ordinal del hijo) y §8 (unidad con dos hijos y título). Ninguna de las cuatro tiene cita que las desempate; si un caso oficial contradice alguna, este ADR pasa a «Reemplazado» en ese apartado y se recongela el ticket.
- **Deuda documental:** el cuarto supuesto del art. 12 bis de Castilla-La Mancha depende de la Ley 2/2021, de 7 de mayo, que no está en `sources/MANIFEST.json`. Fijarla con `scripts/fetch_norm.sh --add` es lo que desbloquearía §9; mientras tanto, el modelo cubre los tres supuestos del texto fijado.
