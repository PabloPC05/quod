# ADR-011: Dudas del Planner de la Oleada 4B (Impuesto sobre Sociedades, LIS 27/2014)

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Planner de la Oleada 4B; `W4-IS-01` a `W4-IS-08`)
- **Ámbito:** LIS 27/2014 arts. 10 a 18, 26, 28, 29, 40, 101 y disposición transitoria 44.ª; LIRPF art. 41
- **Fuentes:**
  - LIS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIS_27_2014`: `BOE-A-2014-12328`, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`, SHA-256
    `6c1ea52f09b6b3806f44d1b93253add103d9fa161d2a67f77d51b696bb9e17ba`, 941.607 bytes, consolidado con
    última actualización de 2026-11-21. Todas las citas de este ADR están comprobadas contra ese fichero,
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`.
  - LIRPF fijada como `LIRPF_35_2006`: `BOE-A-2006-20764`, commit
    `688dc2066620c95c604b1d2673bcc8e1b8c5386b`, SHA-256
    `37c43499c50d45cb82a18330281d91de82840cc4073a2faac854fadf1db07347`.
  - `docs/ADR/003-convenciones-de-modelado.md`: desigualdades (§1), cómputo de plazos (§2), `money` frente a
    `decimal` (§3), conservación del signo y precondiciones del llamador (§4).
  - `sources/README.md`: patrón de instantáneas históricas `pre2027/` (§ «`pre2027/`: redacción vigente
    durante 2026 de los preceptos reformados en 2027»).
  - `sources/aux/2026/`: normas auxiliares disponibles hoy (Código Civil `BOE-A-1889-4763`, Ley 49/2002
    `BOE-A-2002-25039`, RDLeg 1/2002 de planes y fondos de pensiones `BOE-A-2002-24252`, Ley 31/2022 con la
    cuantía del IPREM de 2023 `BOE-A-2022-22128`).

## Contexto y ambigüedad detectada

El Planner de la Oleada 4B congela la spec de ocho módulos (`docs/wave4_backlog/sociedades.json`). Al leer el
texto fijado aparecen seis clases de ambigüedad que ningún módulo puede resolver por su cuenta: la redacción
del tipo de gravamen aplicable a 2026 no está en el cuerpo del art. 29, dos preceptos combinan un límite
porcentual con un umbral en importe sin decir cómo se relacionan, una instrucción de la tanda citaba un
precepto que no existe, la remisión del IRPF a la LIS apunta a un artículo de un texto refundido derogado, el
art. 26 no fija el orden de aplicación de las bases negativas y el art. 40.3 usa una expresión de redondeo
que admite dos lecturas. Las siete dudas se cierran aquí; ninguna queda con `needs_adr` y ninguna con
severidad alta en los cierres de los tickets.

## Decisiones

### 1. La redacción aplicable a los períodos que empiecen en 2026 no es la del cuerpo del art. 29

El cuerpo del art. 29.1 (`sources/…/BOE-A-2014-12328.md:1544-1568`) fija el tipo general del 25 por ciento,
una escala del 17 y el 20 por ciento para las entidades con cifra de negocios inferior a 1 millón de euros y
un 20 por ciento para las entidades del art. 101, con la redacción de la disposición final 8.3 de la
**Ley 7/2024** y efectos «para los períodos impositivos que se inicien a partir de 1 de enero de 2025»
(`:1624`). Pero la **disposición transitoria 44.ª**, añadida por la disposición final 8.8 de la misma
Ley (`:4900-4934`), contiene tres escalones temporales que desplazan esas cifras:

| Períodos que se inicien en | Micropymes (cifra de negocios < 1 M €) | Entidades del art. 101 | Norma |
| :--- | :--- | :--- | :--- |
| 2025 | 21 % hasta 50.000 € y 22 % el resto | 24 % | DT 44.ª.1 (`:4902-4914`) |
| **2026** | **19 % hasta 50.000 € y 21 % el resto** | **23 %** | **DT 44.ª.2 (`:4916-4928`)** |
| 2027 | igual que el cuerpo del art. 29.1 | 22 % | DT 44.ª.3 (`:4930`) |
| 2028 | igual que el cuerpo del art. 29.1 | 21 % | DT 44.ª.4 (`:4932`) |

**Decisión.** El módulo `Lis_tax_rate` (`W4-IS-06`) transcribe el art. 29.1 **con** las especialidades de la
DT 44.ª.2, que son las que rigen los períodos que se inicien dentro de 2026: 19 por ciento hasta 50.000 euros
de base imponible, 21 por ciento por el resto, 23 por ciento para las entidades que cumplen el art. 101, 25
por ciento general y 15 por ciento de las entidades de nueva creación. Se excluyen, citándolas, la DT 44.ª.1
(2025) y la DT 44.ª.3 y 4 (2027 y 2028). **No se crea una instantánea histórica**: la redacción de 2026 es la
que el texto consolidado expresa, porque el BOE no ha sustituido el cuerpo del artículo —lo que hay son
tres apartados transitorios con efectos escalonados— y la DT 44.ª está en el cuerpo fijado con el commit
`c6bcc005`. El patrón `pre2027/` de `sources/README.md` sirve para los preceptos cuyo **cuerpo** se reforma
con efectos posteriores (LIRPF art. 24, RIRPF art. 85); aquí la redacción futura no ha entrado en el cuerpo.

**Comprobación de vigencia del resto del alcance.** Se ha revisado todo el texto fijado: las únicas menciones
a 2027 y a 2028 de la LIS son las de la DT 44.ª.3 y 44.ª.4 (`grep -n "2027\|2028"`, dos resultados). No hay
ninguna nota «Téngase en cuenta» con efectos posteriores a 2026 en los artículos del alcance: las del art. 12
y el art. 13 (`:550`, `:574`, `:616`) fijan la aplicación a los ejercicios que comiencen a partir del 1 de
enero de 2016 y están ya incorporadas al cuerpo; las que afectan a la letra j) del art. 15 (`:726`) declaran
una derogación ya consumada. La **disposición adicional 20.ª** (`:4224-4228`) sí tiene efectos para «los
períodos impositivos iniciados a partir del 1 de enero de 2026», pero regula los pagos fraccionados de las
rentas de Ceuta y Melilla y queda fuera del alcance de la oleada por razón de la materia.

### 2. La escala de micropymes del art. 29.1 prevalece sobre el tipo del art. 101 cuando concurren

El art. 29.1 dice, en el mismo apartado, que «El tipo general de gravamen … será el 25 por ciento, excepto
para las entidades cuyo importe neto de la cifra de negocios del período impositivo inmediato anterior sea
inferior a 1 millón de euros que aplicarán los tipos que se indican en la siguiente escala, salvo que de
acuerdo con lo previsto en este artículo deban tributar a un tipo diferente del general» (`:1546`) y, dos
párrafos después, que «No obstante, las entidades que cumplan las previsiones previstas en el artículo 101 de
esta ley tributarán al tipo del 20 por ciento, excepto si de acuerdo con lo previsto en este artículo deban
tributar a un tipo diferente del general» (`:1556`). Como el art. 101.1 delimita las entidades de reducida
dimensión por una cifra de negocios «inferior a 10 millones de euros» (`:3246`), toda micropyme es también
entidad del art. 101: la conjunción literal del «No obstante» con la escala dejaría a la escala sin ningún
supuesto de aplicación, porque la única entidad con cifra de negocios inferior a 1 millón que no cumple el
art. 101 es la patrimonial, y el propio art. 29.1 la excluye de los tipos reducidos en su último párrafo
(`:1568`).

**Decisión.** Las dos reglas se leen como una cadena ordenada por tamaño, que es la única lectura que no vacía
una de ellas: la escala de la DT 44.ª.2.a) para las entidades con cifra de negocios inferior a 1 millón de
euros y el tipo único de la DT 44.ª.2.b) para las demás entidades del art. 101 (de 1 a 10 millones). El
módulo publica las dos formas —`applicable_scale` con `scale_applies` y `single_tax_rate` con
`single_tax_rate_applies`— para que el llamador vea cuál se aplicó y el Oracle pueda probar las dos. La
precedencia del 15 por ciento de nueva creación se resuelve con la propia cláusula del texto («excepto si …
deban tributar a un tipo inferior»): en 2026 los otros tipos son 19, 21, 23 y 25 por ciento, todos superiores
al 15, de modo que el 15 por ciento se aplica aunque la entidad sea micropyme o de reducida dimensión.

### 3. El art. 28.2 no existe: la justificación del gasto no está en la LIS fijada

La instrucción de la tanda pedía modelar la «justificación del gasto (arts. 15 y 28.2)». El art. 28 de la LIS
titulado «Devengo del impuesto» tiene **un solo párrafo**, que se reproduce completo: «El impuesto se
devengará el último día del período impositivo» (`:1538`). No hay art. 28.2 ni ningún otro apartado, y la LIS
fijada tampoco contiene una regla general de justificación del gasto: las únicas apariciones de la familia
«justific-» en el texto fijado son el art. 12.1.e) («El contribuyente justifique su importe», `:542`), el
art. 18.3 («con objeto de justificar que las operaciones efectuadas se han valorado por su valor de mercado»,
`:960`), el art. 19.11 (garantías, `:1114`), el art. 66.1… y la exposición de motivos, que menciona «las
reglas generales de registro, justificación e imputación temporal» (`:140`) sin fijar ninguna.

**Decisión.** No se modela ninguna regla de justificación. El precepto que la regula es el **art. 106.4 de la
Ley 58/2003, General Tributaria** («Los elementos de prueba … se valorarán … según los criterios de la sana
crítica»), que **no está fijado en `sources/`** y que, además, no es una regla de cuantificación: la
justificación es un hecho probatorio, no un cálculo. Lo que sí se modela del «registro» es lo único que el
texto fijado impone: el **art. 11.3.1.º** («No serán fiscalmente deducibles los gastos que no se hayan
imputado contablemente en la cuenta de pérdidas y ganancias o en una cuenta de reservas …, a excepción de lo
previsto en esta Ley respecto de los elementos patrimoniales que puedan amortizarse libremente o de forma
acelerada», `:406`), en `LisAccountingImputation` (`W4-IS-07`), más la relación del art. 15 en
`LisNonDeductibleExpenses` (`W4-IS-03`). La exigencia de prueba entra como hecho del llamador, con el
contrato escrito al lado del campo.

### 4. Un límite porcentual con suelo en importe: el mayor de los dos

Dos preceptos del alcance combinan un límite porcentual con un umbral en importe encabezado por «en todo
caso»:

- Art. 16.1: «Los gastos financieros netos serán deducibles con el límite del 30 por ciento del beneficio
  operativo del ejercicio» y «En todo caso, serán deducibles gastos financieros netos del período impositivo
  por importe de 1 millón de euros» (`:832`, `:838`).
- Art. 26.1: «podrán ser compensadas con las rentas positivas de los períodos impositivos siguientes con el
  límite del 70 por ciento de la base imponible previa …» y «En todo caso, se podrán compensar en el período
  impositivo bases imponibles negativas hasta el importe de 1 millón de euros» (`:1480`, `:1482`).

**Decisión.** El límite aplicable es **el mayor de los dos**: `Money.max of (porcentaje × magnitud), millón
prorrateado`. La lectura alternativa —acumularlos— no tiene encaje literal («en todo caso» introduce un
supuesto de deducibilidad incondicional, no una ampliación del techo) y produciría un resultado absurdo con
beneficio operativo cero, en el que el límite porcentual valdría cero y el «en todo caso» quedaría sin
efecto. Los dos importes son legales y ya están redondeados, así que el máximo no añade redondeo (ADR 003
§3.c.2). Los módulos conservan el detalle por separado (`thirty_percent_limit`, `million_euro_limit`,
`percentage_limit`) para que el Oracle pueda probar los dos regímenes en la frontera del millón.

### 5. Orden de aplicación de las bases imponibles negativas pendientes

El art. 26 no dice qué hacer cuando el límite no alcanza a todas las bases negativas de ejercicios distintos.
El art. 26.5 sí obliga a acreditar las bases «cuya compensación pretenda» y fija la prescripción a los 10
años (`:1508`), y el art. 11.12 resuelve un problema idéntico para las dotaciones por deterioro con un
criterio explícito: «se integrarán en primer lugar las dotaciones correspondientes a los períodos impositivos
más antiguos» (`:452`).

**Decisión.** Se aplican primero las bases de generación más antigua (FIFO por año de generación), y el scope
devuelve `remaining_negative_bases` con el saldo por año. No es una regla que el art. 26 imponga —no la
impone— sino la única que evita un resultado arbitrario y la que el propio contribuyente necesita para
acreditar la antigüedad que el apartado 5 le exige.

### 6. La remisión del art. 41 LIRPF apunta al art. 16 del texto refundido derogado

El art. 41 LIRPF fijado dice, completo: «La valoración de las operaciones entre personas o entidades
vinculadas se realizará por su valor normal de mercado, en los términos previstos en el artículo 16 del texto
refundido de la Ley del Impuesto sobre Sociedades»
(`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:1692`). Ese «texto refundido» es el **Real Decreto
Legislativo 4/2004**, derogado por la disposición derogatoria de la LIS 27/2014, y su art. 16 era el de
operaciones vinculadas. En la LIS vigente el art. 16 es la **limitación de la deducibilidad de gastos
financieros** y la valoración de operaciones vinculadas es el **art. 18** (con las reglas de valoración del
art. 17).

**Decisión.** La remisión se lee por su contenido y no por su número: el IRPF se remite a la valoración de las
operaciones vinculadas de la LIS, hoy arts. 17 y 18. El módulo `Lis_related_party_transactions` (`W4-IS-04`)
recibe el valor de mercado como entrada del llamador y publica la diferencia y su reparto del art. 18.11, que
son los dos importes que el IRPF necesita. La Oleada 1 no tiene módulo del art. 41 LIRPF ni del art. 25.1.d)
LIRPF, así que las dos interfaces quedan en `consumes`/`produces` con `from: null` y `status: "pending"`
hasta que existan.

### 7. Prorrateo por duración del período impositivo: 365 días

Cuatro preceptos del alcance prorratean un importe por la duración del período: el art. 12.3.e) («multiplicar
25.000 euros por la proporción existente entre la duración del período impositivo respecto del año», `:568`),
el art. 16.4 (`:846`), el art. 26.2 (`:1488`) y el art. 29.1 con la DT 44.ª.2.a) («el número de días del
período impositivo entre 365 días», `:1552`). Solo el último dice el denominador; los otros tres dicen «el
año».

**Decisión.** Los cuatro usan **365 días** como denominador, que es el que el art. 29.1 declara expresamente,
y el número de días del período entra como `tax_period_days` (`integer`). Un mismo concepto del texto no
puede tener dos denominadores distintos en la misma Ley, y el que la Ley escribe es 365; usar 366 en los años
bisiestos no lo autoriza ningún precepto del texto fijado.

### 8. Art. 40.3: el «tipo de gravamen redondeado por defecto» y las minoraciones del pago

El art. 40.3, párrafo quinto, dice: «La cuantía del pago fraccionado previsto en este apartado será el
resultado de aplicar a la base el porcentaje que resulte de multiplicar por cinco séptimos el tipo de
gravamen redondeado por defecto. De la cuota resultante se deducirán las bonificaciones del Capítulo III del
presente título, otras bonificaciones que le fueren de aplicación al contribuyente, las retenciones e ingresos
a cuenta practicados sobre los ingresos del contribuyente, y los pagos fraccionados efectuados
correspondientes al período impositivo» (`:2230`).

**Decisiones.**

1. **Interpretación inicial sustituida por la adenda al §8.1.** El participio «redondeado
   por defecto» concierta con «el tipo de gravamen» (masculino singular) y no con «el porcentaje»: la
   operación del texto es `5/7 × truncar(tipo)`. Y es **inmaterial** con los tipos del art. 29 vigentes en
   2026, que son enteros (19, 21, 23, 25 y 15 por ciento): el módulo aplica el tipo tal cual y no implementa
   el truncamiento como operación separada, que sería una precisión inventada sobre una cifra que no tiene
   decimales.
2. **El pago del art. 40.2 y el del art. 40.3 no minoran lo mismo.** El 40.2 parte de la cuota íntegra
   «minorado en las deducciones y bonificaciones que le fueren de aplicación al contribuyente, así como en las
   retenciones e ingresos a cuenta correspondientes a aquél» (`:2214`); el 40.3 deduce solo bonificaciones,
   retenciones e ingresos a cuenta y pagos previos, **no las deducciones de la cuota**. Los dos scopes tienen
   por eso entradas distintas y ninguno acepta la entrada del otro.
3. **La escala de micropymes no se traslada al art. 40.3 como un tipo único.** Cuando la entidad tributa por
   la escala de la DT 44.ª.2.a), el llamador aporta el tipo del tramo que corresponda a la base del período; el
   scope no reconstruye la escala porque el art. 40.3 habla de «el tipo de gravamen» en singular y la base del
   pago es una parte de la base imponible del período, no la base anual.

#### Adenda al §8.1 (2026-12-28)

La [clave 17 del modelo 202 de la AEAT](https://sede.agenciatributaria.gob.es/Sede/todas-gestiones/impuestos-tasas/impuesto-sobre-sociedades/modelo-202-is-i_____resencia-territorio-fraccionado_/instrucciones.html)
resuelve la duda D-6 para entidades con INCN inferior a 10 millones de euros. Se multiplica el tipo
en puntos porcentuales por 5/7 y se toma la parte entera del producto. Así, el 23 % da un 16 %
y el 25 % da un 17 %. Sobre 70.000 € al 16 % resultan 11.200 € antes de las minoraciones.
La conversión a céntimos se hace una sola vez al calcular la cuota bruta (ADR 003 §3.d).

### 9. Las remisiones que no se pueden formalizar entran como entradas del llamador

Ninguna remisión del alcance se resuelve dentro del módulo. El reparto, con el motivo:

| Remisión del texto | Estado en `sources/` | Cómo entra |
| :--- | :--- | :--- |
| Reglamento del Impuesto (RIS, RD 634/2015) | **No disponible** en `legalize-es` | Entrada del llamador: `operating_profit` (art. 16.1), el procedimiento de los planes de amortización (art. 12.1.d), las normas de documentación de operaciones vinculadas (art. 18.3) y las de comprobación (art. 18.12) |
| Código de Comercio | **No disponible** | Entrada del llamador: `accounting_result` (art. 10.3), `operating_profit` (art. 16.1), los hechos de grupo del art. 42 CC |
| Ley 58/2003, General Tributaria | **No disponible** | Entrada del llamador: la prueba del gasto (art. 106.4, §3) y la estimación indirecta del art. 10.2 |
| Estatuto de los Trabajadores | **No disponible** | Entrada del llamador: `mandatory_employment_statute_amount` (art. 15.i) 2.º) |
| IPREM del ejercicio | Solo la cuantía de **2023** (Ley 31/2022, DA 90.ª: 7.200 € anuales) | Entrada del llamador: `public_multiple_income_indicator` (art. 18.6.c) 2.º); la cuantía de 2026 no se deriva del texto fijado |
| Ley de Presupuestos Generales del Estado | No disponible | Fuera de alcance: art. 40.4 permite modificar los porcentajes del pago fraccionado |
| Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones | **Disponible** (`RDL_1_2002_PLANES_PENSIONES`) | Se cita; el módulo no calcula con él (§10) |
| Ley 49/2002 (mecenazgo) | **Disponible** (`LEY_49_2002_MECENAZGO`) | Se cita; el tipo del art. 29.3 queda fuera de alcance |

Ningún módulo inventa una cifra que no esté en `sources/`: cuando el dato falta, es una entrada y el contrato
se escribe al lado del `scope` (ADR 003 §4.2 y §4.4).

### 10. Alcance exacto de los artículos que se modelan parcialmente

El Planner congela qué parte de cada artículo se modela, para que el Coder no elija y el Oracle no pruebe
supuestos que la spec no cubre.

- **Art. 12 (amortizaciones).** Se modela la tabla del art. 12.1.a) **completa**: 33 filas con cifras, como
  enumeración `LisDepreciationAssetClass`, más el coeficiente y el período máximo de cada fila. Las filas de
  cabecera («Obra civil», «Centrales», «Edificios», «Instalaciones», «Elementos de transporte», «Mobiliario y
  enseres», «Equipos electrónicos e informáticos. Sistemas y programas») no llevan cifras y no son elementos
  amortizables: no generan constructor. Se modelan también el porcentaje constante con su suelo del 11 por
  ciento (12.1.b), el método de números dígitos (12.1.c), el límite de la veinteava parte (12.2) y la libertad
  de amortización con sus dos topes (12.3.e). **Fuera:** 12.1.d) (plan aceptado por la Administración: acto
  administrativo) y 12.1.e) (precondición de prueba), 12.3.a) a d) (libertades de amortización con
  calificación previa —sociedades laborales, I+D, explotaciones asociativas—), el procedimiento reglamentario
  de la letra d) y la aplicación del art. 12 a los elementos adquiridos antes de la Ley por la DT 13.ª.
- **Art. 13 (deterioro).** Se modelan el régimen de deducibilidad de las pérdidas por deterioro de créditos
  (13.1, con sus cuatro circunstancias y sus tres exclusiones) y la lista de no deducibles (13.2.a a c). La
  deducibilidad diferida de las pérdidas del apartado 2 «en los términos establecidos en el artículo 20»
  (13.2, párrafo final) y el desarrollo reglamentario sobre entidades financieras y fondos de titulización
  (13.1, párrafo penúltimo) quedan fuera.
- **Art. 14 (provisiones).** Se modelan 14.1 a 14.6 y el límite del 14.9. **Fuera:** 14.7 (provisiones
  técnicas de aseguradoras, con remisión a «las cuantías mínimas establecidas por las normas aplicables») y
  14.8 (fondo de provisiones técnicas de las sociedades de garantía recíproca, con su 75 por ciento y la
  remisión a la Ley 1/1994): son regímenes sectoriales cuya magnitud de referencia no está en `sources/`.
- **Art. 15 (gastos no deducibles).** Se modelan las catorce letras y los dos límites cuantitativos (15.e al 1
  por ciento de la cifra de negocios y 15.i al mayor del millón y del importe obligatorio del Estatuto). Las
  letras que remiten a otro precepto (15.k y l al art. 21, 15.n al art. 38 bis) se modelan como clase del
  gasto, con los requisitos del precepto remitido como hechos.
- **Art. 16 (gastos financieros).** Se modelan 16.1 a 16.6 salvo el límite adicional del 16.5 cuando la
  adquisición se financia con deuda en más del 70 por ciento del precio: el booleano dice que el límite no se
  aplica, pero el importe del límite adicional por la parte que sí se financia con deuda de terceros no se
  reconstruye, porque el texto lo refiere al «beneficio operativo de la propia entidad que realizó dicha
  adquisición» y ese beneficio es un dato. Los hechos del 16.6 (entidad de crédito, aseguradora, extinción)
  entran como booleanos.
- **Art. 17 (valoración).** Se modelan las magnitudes de 17.5 (diferencia entre valor de mercado y valor
  fiscal), 17.6 (exceso en la reducción de capital y en la prima de emisión) y 17.10 (reducción que no es
  devolución de aportaciones). El régimen del capítulo VII del título VII y el valor razonable del 17.1 son
  hechos del llamador.
- **Art. 18 (operaciones vinculadas).** Se modelan 18.3 (documentación: 45 millones y 250.000 euros), 18.6
  (socio profesional: 75, 75, 1,5 y 5 veces el IPREM) y 18.11 (reparto de la diferencia por el porcentaje de
  participación). **Fuera:** 18.1 y 18.2 (definición de vinculación: hecho), 18.4 y 18.5 (métodos: el valor de
  mercado entra ya determinado), 18.7 (acuerdos de reparto de costes), 18.8 (establecimientos permanentes),
  18.9 (acuerdos previos de valoración), 18.12 (comprobación), 18.13 (infracciones y sanciones, que además son
  materia de la LGT) y 18.14 (eficacia en otros impuestos).
- **Arts. 10 y 11.** Se modela la base imponible de la estimación directa (10.1 y 10.3) y los apartados del
  art. 11 que fijan cuándo un gasto o un ingreso entra en la base (11.3.1.º, 11.4, 11.5 y 11.6). **Fuera:**
  10.2 y 10.4 (métodos objetivo e indirecto), 11.2 (criterios excepcionales sujetos a aprobación), 11.3.2.º
  (cambios de criterio contable), 11.8, 11.9 y 11.10 (seguros y rentas negativas intragrupo), 11.12 (límite
  del 70 por ciento de las dotaciones con activos por impuesto diferido) y 11.13 (quitas y esperas
  concursales).
- **Art. 26 (compensación).** Se modelan 26.1 a 26.4; el 26.5 (prescripción) se cita y no se calcula.

### 11. El plazo de seis meses del art. 13.1.a) se computa desde el vencimiento

El art. 13.1.a) exige «Que haya transcurrido el plazo de 6 meses desde el vencimiento de la obligación»
(`:580`). El plazo es de meses, así que se computa «de fecha a fecha» y vence el día del sexto mes
equivalente o, si no existe, el último del mes (ADR 003 §2.1 y §2.2); «haya transcurrido» exige que el día
de vencimiento haya quedado atrás, de modo que la condición es `accrual_date > Date.add_round_down of
due_date, 6 month`. El módulo recibe las dos fechas y no el número de meses, para que el 31 de enero y el 29
de febrero se prueben en la frontera.

## Consecuencias

1. **Los ocho módulos de la oleada quedan congelados** en `docs/wave4_backlog/sociedades.json`, con la
   `catala-metadata` de cada ticket, la unión de las ocho en `planner_freeze.catala_metadata` y su SHA-256
   `abd3ffc1d98cfff2f451c6ab13d3530e2f16904dedf6283ecc3aeb57db2e779b`. La metadata de la unión y la de cada
   ticket se han pasado por `catala typecheck -I src/core` (Catala 1.3.2) y tipan.
2. **Ningún ticket arrastra una duda con `needs_adr` ni de severidad alta**: las seis dudas del fragmento
   (`D-1` a `D-6`) se resuelven en los apartados §3, §6, §1, §4, §5 y §8 de este ADR, y cada una lo dice en
   `open_doubts[].resolution` y en el cierre JSON del ticket.
3. **No hace falta ninguna instantánea histórica nueva.** `sources/MANIFEST.json` gana una sola entrada,
   `LIS_27_2014`, cuya redacción consolidada sirve para los períodos que empiecen en 2026 porque la
   redacción 2027 y 2028 vive en apartados transitorios que se excluyen citándolos (§1).
4. **Deuda documental abierta:** el RIS (RD 634/2015) no está en `legalize-es` y el Código de Comercio y la
   LGT 58/2003 no están en `sources/`. Mientras no se fijen, las magnitudes que dependen de ellos son entradas
   del llamador y ningún módulo de la oleada puede pasar a `validado_aeat` por sí solo (§9).
5. **Riesgo asumido:** la precedencia de la escala de micropymes sobre el tipo del art. 101 (§2) y el orden de
   aplicación de las bases negativas (§5) son lecturas, no texto literal. Si la AEAT publica un criterio
   distinto en el Manual del Impuesto sobre Sociedades, se enmienda este ADR y se recongelan los dos tickets
   afectados (`W4-IS-06` y `W4-IS-05`).
