# ADR-2C: Dudas del Planner de Navarra y Bizkaia (Oleada 2C)

- **Fecha:** 2026-12-18
- **Estado:** **Borrador.** Registra las dudas abiertas de los dos fragmentos; **no las decide**. Ninguna entrada vale como resuelta hasta que lleve su apartado fechado y su lectura, y hasta que el fragmento se recongele si la lectura cambia una cifra.
- **Ámbito:** `docs/wave2_backlog/navarra.json` (45 tickets, `W2-NA-01`…`W2-NA-45`) y `docs/wave2_backlog/bizkaia.json` (29 tickets, `W2-BI-01`…`W2-BI-29`).
- **Fuentes:** `sources/ccaa/2026/navarra/BON-n-2008-90013.md` (Decreto Foral Legislativo 4/2008, Texto Refundido de la Ley Foral del IRPF, `sources/MANIFEST.json#CCAA_NAVARRA`) y `sources/ccaa/2026/bizkaia/NF-13-2013.md` (Norma Foral 13/2013, consolidada «a fecha de 01/01/2026», `sources/MANIFEST.json#CCAA_BIZKAIA`).
- **Origen:** el campo `open_doubts` de los dos fragmentos congelados. Cada duda apunta aquí en su campo `adr`; este fichero es el destino que el Planner dejó escrito al congelar.
- **Territorio:** este ADR es el de `dev-machine` ([guía histórica de la 2C](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/archive/WAVE2C_DUAL_OPUS.md) §2.3). Gipuzkoa y Álava, cuando se fijen sus fuentes, van a `docs/ADR/ADR_2C_gipuzkoa_alava.md`; no se abren aquí.
- **Respaldo:** `AGENTS.md` §5.1 (la `catala-metadata` la congela el Planner), `docs/ADR/003` §3.d (redondeo único) y `scripts/orchestrate_wave2.py` (`verify-scope`, red de seguridad de la 2C).

## Contexto

Los dos fragmentos forales se congelaron con su `catala-metadata` y su huella, y con una lista de dudas que el Planner no puede cerrar leyendo solo la ley fijada: remisiones a normas que no están en `sources/`, silencios del texto sobre el orden de dos operaciones, topes que no dicen a qué declaración alcanzan y parámetros que la propia norma deja a una orden foral. Ninguna de esas dudas impide escribir el módulo, porque el Planner congeló también su lectura; lo que impide es **cerrar el ticket**: una duda con `needs_adr` o de severidad `alta` bloquea el `auditado` y el `validado_aeat` del módulo (`AGENTS.md` §3 y `collect_reports.py --strict`).

Son **46 dudas** en total (30 de Navarra y 16 de Bizkaia), de ellas **22 de severidad alta** (19 de Navarra y 3 de Bizkaia). Todas llevan `needs_adr: true` salvo dos de Bizkaia (B-D-5 y B-D-9), que se anotan aquí como constancia aunque su lectura no exige decisión.

Este ADR existía solo como destino: los dos fragmentos lo citan en las 46 entradas y el fichero no estaba en el repo en ninguna rama. Se crea como borrador para que la duda tenga dónde cerrarse y para que el revisor vea de una vez qué queda abierto antes de sembrar los fragmentos.

## Cómo se cierra una entrada

1. Se lee el texto fijado y se escribe aquí un apartado propio con fecha, la cita literal que lo sostiene y la lectura que se adopta; la entrada del `open_doubts` del fragmento pasa a citar ese apartado.
2. Si la lectura **cambia una cifra, un umbral o un campo** de la `catala-metadata`, el fragmento se **recongela** (`AGENTS.md` §5.1): cambia su `catala_metadata_sha256` y los tickets afectados se vuelven a cablear con `scripts/wire_wave2.py <ccaa>`. Una spec no se "arregla" editando el módulo para que cuadre.
3. Solo entonces el ticket puede pasar a `needs_adr: false` y su `auditado` deja de estar bloqueado. Un caso del Oracle no se adapta nunca a lo que devuelve el módulo.

## Inventario

| Dudas | Territorio | Alta | Media | Baja | `needs_adr` |
| :--- | :--- | ---: | ---: | ---: | ---: |
| 30 | Navarra (`navarra`) | 19 | 9 | 2 | 30 |
| 16 | Bizkaia (`bizkaia`) | 3 | 7 | 6 | 14 |

## Dudas de severidad alta

Las que pueden mover una cifra. Cada una con su lectura propuesta por el Planner al congelar; **ninguna está ratificada**.

### Navarra

#### N-D-2 · CCAA_NAVARRA 9 · W2-NA-03

**Duda.** ¿Cómo se modela el art. 9 (operaciones vinculadas) si remite en bloque al art. 28 de la Ley Foral 26/2016 del Impuesto sobre Sociedades, que no está en `sources/`?

**Lectura propuesta al congelar.** Remisión documentada: el módulo recibe `arm_length_value` y `related_party_transaction_amount` del llamador y publica la diferencia, sin reimplementar la norma remitida. La remisión queda aquí en lugar de enlazar un módulo de la Oleada 1 (no es la LIRPF).

**Por qué no se cerró.** El protocolo de la 2C exige que una remisión expresa a otra norma vaya a `open_doubts` con `needs_adr: true`; modelarla exigiría fijar antes la Ley Foral 26/2016 en `sources/MANIFEST.json`.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-4 · CCAA_NAVARRA 25.2, CCAA_NAVARRA 25.3, CCAA_NAVARRA DA 30 · W2-NA-10

**Duda.** ¿En qué orden se aplican las reducciones del art. 25.2.a) y b) (70 %, 90 % y 50 %) y la del art. 25.3 (30 % por irregularidad) sobre el rendimiento neto del capital inmobiliario?

**Lectura propuesta al congelar.** Lectura literal en cascada, en el orden de los apartados: primero la reducción del art. 25.2 que corresponda, después la del art. 25.3, cada una compuesta en `decimal` y con un solo redondeo al final, y el resultado acotado en `$0`.

**Por qué no se cerró.** El texto no fija prelación ni dice si las reducciones del 70 %, 90 % y 50 % son alternativas entre sí cuando concurren zona tensionada e intermediación; la disposición adicional trigésima suspende además los porcentajes del 90 % y del 50 % «hasta el periodo impositivo en que estén declaradas y publicadas las zonas de mercado residencial tensionado», dato que el llamador no puede aportar desde `sources/`.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-6 · CCAA_NAVARRA 34.6, CCAA_NAVARRA 36.A).3, CCAA_NAVARRA 36.B).4 · W2-NA-15

**Duda.** ¿Cómo se coordina la reducción del art. 34.6 (30 %, 55 % y 65 %) con las del art. 36.A).3 y B).4 (5 %, 10 %, 35 % y 45 %) sobre el mismo rendimiento neto positivo?

**Lectura propuesta al congelar.** Cada reducción se calcula en su ticket (W2-NA-14 y W2-NA-15) y el llamador las encadena; se documenta que el orden del texto es el de los artículos y que el exceso de base que la letra D del art. 36 excluye se aplica antes de las reducciones.

**Por qué no se cerró.** El art. 36.B).4.c) no dice si el 45 % del transporte sustituye o se acumula al 10 % general, y el art. 34.6.a) mezcla rendimientos netos (base de la reducción) e íntegros (base del tope de 300.000 euros).

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-9 · CCAA_NAVARRA 52 ter · W2-NA-24

**Duda.** ¿Se modela la tributación efectiva del régimen de personas trabajadoras desplazadas, o solo su aplicabilidad?

**Lectura propuesta al congelar.** Solo la aplicabilidad y los límites del 15 % y del 30 %: la cuota se remite al Impuesto sobre la Renta de no Residentes, que no está en `sources/` ni se modela en la Oleada 2.

**Por qué no se cerró.** El art. 52 ter.1 remite a las normas del IRNR y el apartado 4 al departamento competente; modelar la cuota exigiría fijar el Texto Refundido del IRNR, que no está en `sources/MANIFEST.json`.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-10 · CCAA_NAVARRA 55.1.4.º, CCAA_NAVARRA 55.1.6.º · W2-NA-25

**Duda.** ¿Cómo se aplican los límites de las aportaciones a sistemas de previsión social que el art. 55 remite al Texto Refundido estatal de planes de pensiones y a los «límites financieros establecidos en la normativa estatal»?

**Lectura propuesta al congelar.** Se modelan los límites que sí están en el texto foral —1.500 euros, 8.500 euros, 4.250 euros, 5.000 euros, 1.000 euros, el 30 % y el 50 % de los rendimientos netos— y el límite del art. 5.3 del Texto Refundido estatal entra como `input` del llamador.

**Por qué no se cerró.** El art. 55.1.6.º remite al art. 5.3 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones y el art. 55.1.4.º a los «límites financieros establecidos en la normativa estatal»; ninguno de los dos está en `sources/`.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-12 · CCAA_NAVARRA 62.2 · W2-NA-27

**Duda.** ¿El 20 por 100 del art. 62.2, párrafo segundo, sustituye al 15 por 100 del párrafo primero o se suma a él?

**Lectura propuesta al congelar.** Se congela la lectura sustitutiva: quien tiene menos de 30 años o forma parte de una unidad del art. 71.1.c) aplica el 20 % con el tope de 1.600 euros, y no el 15 % más el 20 %.

**Por qué no se cerró.** El texto dice «Esta deducción será del 20 por 100» y la duda solo se puede cerrar con una consulta o con Renta WEB; el Manual Práctico de la AEAT no cubre Navarra.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-13 · CCAA_NAVARRA 62.5.2.º, CCAA_NAVARRA 62.5.3.º · W2-NA-28

**Duda.** ¿El tope del art. 62.5.3.º (escala del art. 59.1 sobre los rendimientos netos del trabajo) se aplica antes o después del incremento del 50 % o del 100 % por discapacidad del ordinal 2.º?

**Lectura propuesta al congelar.** Se congela el orden del texto: primero la cuantía del ordinal 1.º con su tramo, después el incremento del ordinal 2.º, y el tope del ordinal 3.º sobre el resultado.

**Por qué no se cerró.** El ordinal 3.º se refiere a «el importe de la deducción prevista en este apartado 5», que ya incluye el incremento, pero el tope se mide con la escala aplicada a los rendimientos netos del trabajo, sin decir si la discapacidad entra en esa escala.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-16 · CCAA_NAVARRA 62.9.b), párrafo final · W2-NA-30

**Duda.** ¿Cómo se prorratean las deducciones por mínimos familiares entre contribuyentes con derecho, y cómo se aplica la prelación por grado de parentesco del art. 62.9.b)?

**Lectura propuesta al congelar.** Se congela: **primero se acota** cada cuantía por sus requisitos propios (IPREM, edad, grado de discapacidad) y **después** el importe resultante se divide por partes iguales entre los contribuyentes con derecho, salvo el incremento del ordinal 2.º, que no se prorratea (regla 2 de la red de seguridad de la 2B).

**Por qué no se cerró.** El texto dice «su importe … se prorrateará entre ellos por partes iguales» y excluye el incremento del ordinal 2.º, pero no dice si el reparto es entre declaraciones o entre personas, ni qué pasa cuando el familiar de grado más próximo no tiene rentas por encima del IPREM: ese supuesto tiene un booleano propio porque el modelo no puede decidirlo.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-17 · CCAA_NAVARRA 62.9.b).b’).2.º · W2-NA-30

**Duda.** ¿El incremento del 40 por 100 del art. 62.9.b).b’).2.º se calcula sobre la suma de todas las cuantías de descendientes o solo sobre la del ordinal 1.º?

**Lectura propuesta al congelar.** Se congela sobre «el importe de la deducción del ordinal 1.º) que corresponda a cada sujeto pasivo», como dice el texto, y no sobre el complemento de 644 euros ni sobre la cuantía del art. 62.9.b).c’).

**Por qué no se cerró.** La dicción es explícita en el ordinal, pero deja fuera el complemento por menor de tres años o adopción, y el resultado cambia en más de 250 euros por descendiente.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-18 · CCAA_NAVARRA 62.12.a).2.º, CCAA_NAVARRA 62.12.d) · W2-NA-33

**Duda.** ¿Son acumulables entre sí los incrementos de puntos del art. 62.12.d) y cómo interactúa el tope del 30 por 100 con el 70 por 100 del art. 62.12.a).2.º?

**Lectura propuesta al congelar.** Se congela: los incrementos se suman al 15 % de partida, sin que el porcentaje final supere el 30 %, y la base se compone antes con el 70 % del coste cuando la instalación es obligatoria por el Código Técnico de la Edificación.

**Por qué no se cerró.** El precepto no dice si los incrementos son acumulables entre sí, ni ordena la minoración de la base respecto del porcentaje, y con cuatro incrementos se llega al 30 % sin usar el de hidrógeno.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-19 · CCAA_NAVARRA DT 15, CCAA_NAVARRA DA 33, CCAA_NAVARRA DA 35 · W2-NA-35

**Duda.** ¿Qué porcentaje se aplica en la deducción por inversión en vivienda habitual de la disposición transitoria decimoquinta cuando el art. 62.1 está derogado y las disposiciones adicionales trigésima tercera y trigésima quinta remiten a sus letras a) y g)?

**Lectura propuesta al congelar.** Se congela con los porcentajes que las propias disposiciones citan —15 %, 20 % y 23 %, incrementados en cinco puntos hasta 20 %, 23 % y 35 %— y con la base máxima de 7.000 euros en individual y 15.000 en conjunta de la disposición transitoria decimoquinta.2.

**Por qué no se cerró.** Las letras a) y g) del art. 62.1 están derogadas desde la Ley Foral 16/2017 y el texto fijado no conserva su contenido; los porcentajes solo se pueden reconstruir desde la redacción que citan las disposiciones adicionales y desde las notas de la disposición transitoria.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-20 · CCAA_NAVARRA 64.1 · W2-NA-37

**Duda.** ¿La «base liquidable del sujeto pasivo» del art. 64.1 es la general, la del ahorro o su suma?

**Lectura propuesta al congelar.** Se congela la suma de la base liquidable general y de la especial del ahorro, que es la lectura del art. 64.5 cuando quiere una magnitud agregada de renta y la del art. 69.1 LIRPF para la misma expresión.

**Por qué no se cerró.** El art. 64.1 dice solo «la base liquidable del sujeto pasivo» y el art. 57 llama «base liquidable especial del ahorro» a la otra mitad; la diferencia afecta a todas las deducciones de inversión.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-21 · CCAA_NAVARRA 67.2 · W2-NA-39

**Duda.** ¿Cómo se resuelve la circularidad del art. 67.2, que divide «la cuota líquida» —la magnitud de la que se resta la propia deducción— por la base liquidable?

**Lectura propuesta al congelar.** Se congela el tipo sobre la cuota líquida **antes** de esta deducción, calculado en `decimal` con un solo redondeo final y devuelto como fracción en [0, 1] con cuatro decimales de fracción; `Absent` cuando la base liquidable del tipo es cero (ADR 003 §3.e.4).

**Por qué no se cerró.** El precepto reproduce el art. 80.2 LIRPF pero no dice si la cuota líquida se toma antes o después de las demás deducciones ni si se diferencian las cuotas de la parte general y del ahorro; el Manual Práctico de la AEAT no cubre Navarra.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-22 · CCAA_NAVARRA 68.C).1 · W2-NA-40

**Duda.** ¿Cómo se aplica el límite de rentas del art. 68.C).1 si la suma incluye «la propia deducción»?

**Lectura propuesta al congelar.** Se congela: el exceso sobre 21.619,59 euros (30.800 en la unidad familiar) minora la deducción en la cuantía necesaria hasta anularla, resolviendo la circularidad con la deducción calculada sin el límite y comprobando después que la suma no lo supere.

**Por qué no se cerró.** El texto ordena sumar «las pensiones percibidas y la propia deducción», de modo que el importe depende de sí mismo, y no fija el método iterativo ni el orden.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-24 · CCAA_NAVARRA 68 quinquies.C.7 · W2-NA-42

**Duda.** ¿Se prorratea el límite de 280 euros del art. 68 quinquies.C.7 antes o después de aplicar el 50 por 100 de la renta mensual, y qué pasa con los titulares que no cumplen los requisitos?

**Lectura propuesta al congelar.** Se congela la lectura literal: se divide el 50 % de la renta mensual **o el límite de 280 euros** entre todos los titulares del contrato, «cumplan estos o no los requisitos», de modo que el límite se prorratea antes de compararlo (ADR 007 §6).

**Por qué no se cerró.** El texto no dice el orden de las dos operaciones ni si el tope individual del A.1 (280 euros) se aplica después del reparto; el resultado cambia para un titular que convive con otro que no cumple los requisitos.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-25 · CCAA_NAVARRA 68 quinquies.C.10 · W2-NA-42

**Duda.** ¿Se modelan los parámetros del art. 68 quinquies si su apartado C.10 permite modificarlos por orden foral?

**Lectura propuesta al congelar.** Se congelan los parámetros del texto consolidado (23 a 35 años, 50 % y 60 %, 280, 340, 360 y 220 euros mensuales, 22.000 y 33.000 euros de rentas) y se pide al orquestador que confirme que la orden foral vigente en 2026 no los ha alterado.

**Por qué no se cerró.** El precepto habilita a la persona titular del departamento a modificar «los porcentajes, cuantías y plazos» y los «requisitos de ingresos mínimos y máximos»: la ley fijada no garantiza que el texto consolidado sea el aplicable en 2026.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-26 · CCAA_NAVARRA 71.1.b), CCAA_NAVARRA DA 2 · W2-NA-43

**Duda.** ¿Cómo se determina la unidad familiar de pareja estable si la disposición adicional segunda, que la equiparaba a los cónyuges, está derogada y el art. 71.1.b) remite a «su legislación específica»?

**Lectura propuesta al congelar.** El llamador aporta `marital_status` ya resuelto con la situación civil y la convivencia, y el módulo no reimplementa la norma foral de parejas estables.

**Por qué no se cerró.** La disposición adicional segunda está derogada por la Ley Foral 17/2025 y el art. 71.1.b) sigue reconociendo la unidad familiar de pareja estable; la Ley Foral de parejas estables no está en `sources/`.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-28 · CCAA_NAVARRA 77.6, CCAA_NAVARRA 62.9.a), CCAA_NAVARRA 75, regla 4.ª · W2-NA-45

**Duda.** ¿El prorrateo por días del art. 77.6 alcanza solo a los mínimos familiares del art. 62.9.b) o también al mínimo personal del art. 62.9.a) y al incremento de 668 euros del art. 75?

**Lectura propuesta al congelar.** Se congela literal: solo se minoran las deducciones por mínimos familiares del art. 62.9.b), y en tributación conjunta se computan en su totalidad. El mínimo personal del art. 62.9.a) y el incremento del art. 75, regla 4.ª, no se prorratean.

**Por qué no se cerró.** El precepto nombra únicamente las deducciones del art. 62.9.b), y no explica por qué quedan fuera las demás cuantías personales; la diferencia en un fallecimiento a mitad de año es de más de 500 euros.

**Estado.** Pendiente de ratificación en este ADR.

#### N-D-29 · CCAA_NAVARRA 62.3, CCAA_NAVARRA 62.4, CCAA_NAVARRA 64.2 · —

**Duda.** ¿Cómo se modelan las deducciones de los apartados 3 y 4 del art. 62, que remiten a la normativa del Impuesto sobre Sociedades y al Texto Refundido de mecenazgo?

**Lectura propuesta al congelar.** No se modelan: sus porcentajes y límites viven en la Ley Foral 26/2016 y en el Decreto Foral Legislativo 2/2023, que no están en `sources/`. El art. 64.1 los incluye en el tope del 25 % de la base liquidable y el art. 64.2 remite sus límites a la cuota líquida: ambos se documentan y el llamador aporta las bases ya calculadas.

**Por qué no se cerró.** El protocolo de la 2C prohíbe enlazar un módulo de la Oleada 1 y exige que la remisión vaya a `open_doubts`; además la remisión del art. 64.2 mezcla la cuota íntegra societaria con la cuota líquida del IRPF.

**Estado.** Pendiente de ratificación en este ADR.

### Bizkaia

#### B-D-1 · Bizkaia 79.5 y 98.1.D · —

**Duda.** La Norma Foral 4/2026, de 21 de octubre, de modificación de la Norma Foral 13/2013 (BOB de 2 de noviembre de 2026) cambia la definición de unidad familiar y los requisitos de mantenimiento económico exclusivo de los hijos, con efectos desde el 1 de enero de 2025: añade la unidad familiar del art. 98.1.C por custodia o patria potestad exclusiva atribuida por violencia doméstica o de género y concreta el umbral de 235 euros al mes por descendiente y los medios de acreditación. El texto fijado está consolidado a 1 de enero de 2026 y no la recoge.

**Estado.** Pendiente de ratificación en este ADR.

#### B-D-2 · Bizkaia 27, 51, 57, 59, 60.3, 88 y 91 · W2-BI-03

**Duda.** Siete preceptos con efectos en la liquidación remiten expresamente a la Norma Foral del Impuesto sobre Sociedades: gastos no deducibles y amortizaciones del art. 27, transparencia fiscal internacional del art. 51, imputación temporal de las actividades del art. 57.1.b), operaciones vinculadas del art. 59, rentas en especie de actividades del art. 60.3 y las deducciones del art. 88 («con igualdad de porcentajes y límites»). El art. 91 remite además a la Norma Foral 4/2019 de mecenazgo. Ninguna de las dos está fijada en sources/.

**Estado.** Pendiente de ratificación en este ADR.

#### B-D-3 · Bizkaia 16.1.d), 17.2, 20.1.b) y 45.2 · W2-BI-04

**Duda.** El reglamento del Impuesto no está fijado en sources/ y el texto le deja cuatro magnitudes que la liquidación necesita: los límites de las dietas y asignaciones para gastos de viaje (art. 16), los límites de las rentas en especie excluidas del art. 17, «la cantidad que reglamentariamente se determine» del límite de las opciones sobre acciones (art. 20.1.b) y «los coeficientes que se aprueben reglamentariamente» de actualización de los valores del art. 45.2.

**Estado.** Pendiente de ratificación en este ADR.

## Dudas de severidad media y baja

Se registran para que no se pierdan; ninguna de ellas bloquea un ticket por sí sola mientras su lectura no se mueva. La lectura propuesta de cada una está en el `open_doubts` de su fragmento, en la entrada que cita este ADR.

| Duda | Severidad | Artículos | Tickets | `needs_adr` |
| :--- | :--- | :--- | :--- | :--- |
| N-D-1 | media | CCAA_NAVARRA 7.a), CCAA_NAVARRA 7.k), CCAA_NAVARRA 68 quater.4 | W2-NA-02 | sí |
| N-D-3 | baja | CCAA_NAVARRA 10 | W2-NA-04 | sí |
| N-D-5 | media | CCAA_NAVARRA 23, CCAA_NAVARRA 46 | W2-NA-13 | sí |
| N-D-7 | media | CCAA_NAVARRA 43.3 | W2-NA-19 | sí |
| N-D-8 | media | CCAA_NAVARRA 51.8 | W2-NA-22 | sí |
| N-D-11 | media | CCAA_NAVARRA 55.3, CCAA_NAVARRA DA 13, CCAA_NAVARRA DA 14 | W2-NA-25 | sí |
| N-D-14 | baja | CCAA_NAVARRA 62.6, CCAA_NAVARRA 62.8 | W2-NA-29 | sí |
| N-D-15 | media | CCAA_NAVARRA 62.9.b).a’), CCAA_NAVARRA 62.9.b).c’), CCAA_NAVARRA DT 13 | W2-NA-30 | sí |
| N-D-23 | media | CCAA_NAVARRA 68 ter.1, CCAA_NAVARRA 68 ter.4 | W2-NA-41 | sí |
| N-D-27 | media | CCAA_NAVARRA 73.4 | W2-NA-44 | sí |
| N-D-30 | media | CCAA_NAVARRA DA 37 | — | sí |
| B-D-4 | media | Bizkaia 45.2 y 47.1 | W2-BI-06 | sí |
| B-D-5 | baja | Bizkaia 113 bis y obligaciones de información | W2-BI-06 | no |
| B-D-6 | media | Bizkaia 9.38, 37.e), DA 42.ª y DA 45.ª | W2-BI-28 | sí |
| B-D-7 | media | Bizkaia DA 44.ª | W2-BI-09 | sí |
| B-D-8 | media | Bizkaia 83.1 y 99.d) | W2-BI-14 | sí |
| B-D-9 | baja | Bizkaia 101 y 73 | W2-BI-20 | no |
| B-D-10 | baja | Bizkaia 19.2 y 19.3 | — | sí |
| B-D-11 | baja | Bizkaia 42.f) y 9.37 | — | sí |
| B-D-12 | baja | Bizkaia 99.2 y 86.5 | — | sí |
| B-D-13 | media | Bizkaia 74, tercer guion, y DA 24.Dos | W2-BI-16, W2-BI-29 | sí |
| B-D-14 | baja | Bizkaia 11.4 y 12.6 | — | sí |
| B-D-15 | media | Bizkaia 86.6 y 87.7 | W2-BI-22, W2-BI-23 | sí |
| B-D-16 | media | Bizkaia 88.1, 95 y 110 (por remisión) | — | sí |

## Lo que este borrador no decide

- **No fija la Norma Foral 4/2026 de Bizkaia ni el DFN 1/2026**, que las dudas B-D-1 y B-D-16 citan: fijarlas es un acto de `sources/` con el procedimiento del ADR 008 (original, huella y `.md` derivado), no una entrada de este ADR.
- **No abre las fuentes de Gipuzkoa ni de Álava**, que siguen sin estar en `sources/` ni en `legalize-es` (`sources/README.md`, «Regímenes forales»); sus dudas irían a `docs/ADR/ADR_2C_gipuzkoa_alava.md`.
- **No ratifica ninguna de las 46 entradas.** La primera que se cierre aquí se fecha y se firma; mientras tanto los dos fragmentos quedan tal como están congelados, con sus huellas intactas.

## Cierre

Este ADR se puede sembrar con los fragmentos: no cambia ninguna `catala-metadata` ni ninguna huella, y da destino escrito a las dudas que ya venían declaradas. Lo que sigue abierto es la decisión, no el registro.
