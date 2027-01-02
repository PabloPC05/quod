# Dudas — Región de Murcia (declaraciones tipo 2026, formato v2)

Fuente única: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (Decreto Legislativo 1/2010, de 5 de noviembre,
Texto Refundido de las disposiciones legales vigentes en la Región de Murcia en materia de tributos cedidos; id
de fuente `murcia` en `fuentes.json`, SHA-256 `8569e361…17f0`, fijado con `last_updated` 2025-07-25 y
actualizado en origen el 2026-03-17 según `sources/MANIFEST.json`).

Convención de importes: céntimos (100 céntimos = 1 €). Las lecturas adoptadas («primarias») están marcadas en
el paso correspondiente de cada JSON; las alternativas se cuantifican aquí. Ninguna ambigüedad se ha resuelto
en silencio. Este archivo no edita `DUDAS.md` ni `README.md` (lo hacen otros agentes en paralelo).

## Vigencia de la redacción aplicada en 2026

- El snapshot fijado (`last_updated` 2025-07-25) no contiene ninguna nota «Téngase en cuenta» con efectos
  1-1-2027 en el capítulo del IRPF (arts. 1 y 2): la redacción que rige en 2026 es la transcrita. El art. 1
  recoge modificaciones con efectos desde 1-1-2011 a 1-1-2025, todas ya vigentes en 2026.
- **El DL 1/2010 no contiene precepto que modifique las cuantías de los mínimos** personales y familiares: su
  capítulo del IRPF (arts. 1 y 2) solo regula deducciones y escala. El mínimo autonómico coincide con el
  estatal (arts. 57 a 61 LIRPF) en toda la tanda.
- **Riesgo de cobertura (no es una lectura):** normas autonómicas posteriores a la fecha de fijación con
  efectos en 2026 no constan en `sources/`. Efecto en euros: no cuantificable con la información disponible.
- Comprobación del método de escala: en todas las bases de esta comunidad (P1 a P8, mínimas incluidas) el método
  de la cuota publicada y el acumulativo desde los tipos dan el **mismo resultado (0 céntimos de diferencia)**.

## 1. Art. 1.Once.1: base de la deducción por conciliación, ¿cuotas totales ingresadas o solo las de la empleadora? (P4) — 3.154 céntimos brutos; 0 netos en la CD

**Texto literal (art. 1.Once.1 DL 1/2010):** «Los contribuyentes que tengan contratada a una persona para atender
o cuidar a descendientes menores por razones de conciliación por la que se efectúen cotizaciones por el Sistema
Especial de Empleados de Hogar del Régimen General de la Seguridad Social podrán deducir el 20 por ciento de las
cuotas ingresadas por tales cotizaciones con el límite de deducción de 400 euros anuales».

**Lecturas (P4: cuotas ingresadas totales 2.154,44 €, de las que 1.842,30 € a cargo de la empleadora; cuidadora
de abril a diciembre, todos los meses con hijo menor de 12 años):**
- **A (primaria): cuotas totales ingresadas** (2.154,44 €), por el tenor literal «cuotas ingresadas por tales
  cotizaciones» —el empleador ingresa ambas cuotas, la suya y la del empleado que retiene—; es la misma lectura
  que la primera tanda aplicó al art. 11 bis de Madrid, de idéntico tenor. 20 % × 2.154,44 € = 430,89 € >
  400 € de límite → **40.000 céntimos**.
- **B: solo las cuotas a cargo de la empleadora** (1.842,30 €): 20 % × 1.842,30 € = 368,46 € → **36.846
  céntimos**.

**Efecto en euros:** bruto **3.154 céntimos** de deducción. **Neto sobre la cuota diferencial: 0 céntimos**,
por la insuficiencia de cuota de la duda 3: con 36.846 en lugar de 40.000 las deducciones sumarían 145.386,
siguen por encima de la cuota íntegra autonómica (135.382) y la cuota líquida autonómica sigue en 0.

**Lectura adoptada:** A, marcada en la nota `nota_base_cuotas` del paso `mu_1_once_conciliacion` de P4-Murcia.

## 2. Tramo autonómico de la DT 18.ª cuando la CCAA aprueba una deducción condicionada (art. 1.Uno) (P7) — 67.800 céntimos

**Textos literales.** DT 18.ª.2 LIRPF y arts. 78.1 y 78.2 LIRPF (redacción 31-12-2012), citados en
`dudas/la_rioja.md` duda 2. Art. 1.Uno.1 DL 1/2010: «se establece una deducción por inversión en vivienda
habitual del 5 por 100 sobre la base de deducción, que podrán aplicar los contribuyentes con residencia habitual
en la Región de Murcia cuya edad sea igual o inferior a 40 años… y cuya base imponible sea inferior a 40.000
euros, siempre que la base imponible del ahorro no supere los 1.800 euros»; ap. 3: vivienda de nueva
construcción; ap. 6: base máxima = límite estatal minorado en la base de la deducción estatal e importe máximo
de 300 €.

**Lecturas (P7: 47 años, vivienda adquirida en 2011, base estatal DT 18.ª topada en 9.040 €):**
- **A (primaria): supletorio para quienes quedan fuera del colectivo condicionado.** El art. 1.Uno aprueba un
  porcentaje (5 %), pero solo para <= 40 años, BI < 40.000 €, vivienda nueva y con base minorada en la estatal;
  para este contribuyente no consta porcentaje aprobado aplicable, así que opera el art. 78.2.a): 7,5 % ×
  9.040 € = **67.800 céntimos**.
- **B: la aprobación desplaza al supletorio para todos.** Al haber aprobado la CCAA una deducción del 5 %
  (aunque condicionada), el art. 78.2 no se activaría y el tramo autonómico de P7 sería **0**.

**Efecto en euros:** la lectura B supondría **+67.800 céntimos** en la cuota diferencial de P7-Murcia (de
131.348 a 199.148). Nótese que incluso dentro del colectivo el art. 1.Uno daría 0 para estos hechos: la base
quedaría en 9.040 − 9.040 = 0 (ap. 6) y el importe máximo es de 300 €.

**Lectura adoptada:** A, marcada en la nota del paso `deduccion_vivienda_habitual_dt18_autonomica` de P7-Murcia
y en el parámetro `dt18_tipo_autonomico` de `parametros/murcia.json`.

## 3. Insuficiencia de cuota íntegra autonómica en P4-Murcia y ausencia de orden legal entre las deducciones concurrentes — 0 céntimos de efecto neto en la CD; 13.158 céntimos no aplicados

**Hechos de la declaración P4-Murcia:** cuota íntegra autonómica total **135.382**; deducciones autonómicas
declaradas: art. 1.Nueve **10.000** + art. 1.Tres **68.240** + art. 1.Once **40.000** + art. 1.Dieciseis
**30.300** = **148.540**.

**Texto literal:** art. 77.2 LIRPF (la cuota líquida autonómica no puede ser negativa). El DL 1/2010 **no fija
orden de aplicación** entre estos cuatro apartados (solo el art. 1.Cinco.6 dice que la deducción por
renovables «se aplicará en último lugar», no concurrente aquí) y ninguno de los cuatro prevé arrastre del
exceso (el arrastre de dos años del art. 1.Cinco.6 es solo para renovables).

**Lectura adoptada (marcada en las notas de los pasos):** cada deducción se declara por su importe legal,
`deducciones_autonomicas_total` los suma (148.540) y `cuota_liquida_autonomica = max(0, 135.382 − 148.540) = 0`.
Quedan **13.158 céntimos** de deducción sin aplicar, sin que la ley determine cuál de las cuatro se recorta.

**Efecto en euros:** sobre la cuota diferencial de 2026, **0 céntimos bajo cualquier orden** (la cuota líquida
autonómica es 0 en todos); lo incierto es únicamente qué deducción queda sin aplicar y en qué medida, sin
trascendencia aritmética en esta declaración. (Casualidad documentada: la CD de P4-Murcia, −318.396, coincide
con la de P4-Illes Balears porque en ambas la cuota líquida autonómica queda en 0 y la cadena estatal es
idéntica.)

## 4. Revisión completa de las deducciones autonómicas del DL 1/2010 frente a cada perfil

Estado: **A** = aplicada (importe en céntimos); **D** = descartada con motivo (consta en el JSON como paso en 0
con sus requisitos y/o en esta tabla). «–» = el perfil no roza la categoría. Los límites de BI de los apartados
de Murcia se refieren a la **suma de base imponible general y del ahorro** (BIG + BIA), no a la base liquidable.

| Apartado del art. 1 | Contenido | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Art. 2 | Escala autonómica | A | A | A | A | A | A | A | A |
| Uno | Inversión vivienda habitual 5 % (<=40 años, BI < 40.000 €, vivienda nueva, máx. 300 €) | – | – | – | – | – | – | D (47 años; vivienda 2011 no nueva; base = 9.040 − 9.040 = 0; duda 2) | – |
| Dos | Donaciones (50 % mecenazgo/biosanitaria; 15 % bienes culturales) | – | – | – | – | – | – | – | D (entidad no elegible; además base minorada en la estatal = 0) |
| Tres | Guardería 0-3 años (20 %, máx. 1.000 €/hijo; BI <= 30.000 €) | – | – | – | **A 68.240** | – | – | – | – |
| Cuatro | Dispositivos de ahorro de agua (20 %, máx. 60 €) | – | – | – | – | – | – | – | – |
| Cinco | Instalaciones de energías renovables | – | – | – | – | – | – | – | – |
| Seis | Inversión en entidades nuevas | – | – | – | – | – | – | – | – |
| Siete | Inversión en acciones MAB | – | – | – | – | – | – | – | – |
| Ocho | Material escolar y libros (120 €/descendiente) | – | – | D (sin gasto; en individual_a además BI 26.627,83 > 20.000; efecto si no: 24.000) | – | D (BI FN 33.960,94 > 33.000; sin gasto; efecto si no: 36.000) | – | – | – |
| Nueve | Nacimiento/adopción (100/200/300 €; BI <= 30.000 €) | – | – | D (sin nacimiento en 2026) | **A 10.000** (primer hijo; monoparental) | D (sin nacimiento en 2026) | – | – | – |
| Diez | Discapacidad del contribuyente (150 €; BI <= 40.000 €) | – | – | – | – | D (la discapacidad es del ascendiente, no del contribuyente; efecto si no: 15.000) | – | – | – |
| Once.1 | Conciliación: cuidado de menores (20 % cuotas, máx. 400 €) | – | – | – | **A 40.000** (duda 1: base cuotas totales) | – | – | – | – |
| Once.3 | Cuidado de mayores de 65 años (20 % cuotas, máx. 400 €) | – | – | – | – | D (sin persona contratada declarada; efecto si no: 40.000) | – | – | – |
| Doce | Acogimiento no remunerado de >65/discapacidad (600 €) | – | – | – | – | D (el abuelo es su padre: parentesco de 1.er grado excluido por el ap. 2; además no es acogimiento) | – | – | – |
| Trece | Alquiler vivienda habitual (10 %, máx. 300 €; <=40 años o FN o discapacidad >=65 %) | – | – | – | – | – | **A 30.000** (29 años; BIG−mínimo 16.326,54 < 40.000) | – | – |
| Catorce | Mujeres trabajadoras (300/350/400 € por hijo; 400 € por dependiente; BI <= 20.000 €) | – | – | – | D (BI 22.638,47 > 20.000; efecto si no: 30.000) | D (BI 33.960,94 > 20.000; efecto si no: 145.000) | – | – | – |
| Quince | Nueva vivienda habitual por familia numerosa (10/15 %) | – | – | – | – | D (sin adquisición en los 5 años desde 15-01-2026) | – | D (no es familia numerosa) | – |
| Dieciseis | Familia monoparental (303 €; BI + anualidades <= 35.240 €) | – | – | – | **A 30.300** | **A 30.300** (excepción expresa de ascendientes con mínimo) | – | – | – |
| Diecisiete | Idiomas extraescolares (15 %, máx. 300 €/hijo; BI < 25.000 €) | – | – | D (sin gasto; en individual_a además BI 26.627,83 > 25.000; efecto si no: 60.000) | – | – | – | – | – |
| Dieciocho | Acceso a Internet (30 %, máx. 300 €; municipio < 15.000 hab.) | – | – | – | – | – | D (sin contrato declarado; sin municipio < 15.000 hab.) | – | – |
| Diecinueve | Vehículos eléctricos | – | – | – | – | – | – | – | – |
| Veinte | Infraestructuras de recarga de vehículo eléctrico | – | – | – | – | – | – | – | – |
| Veintidós | Deporte y actividades saludables | – | – | – | – | – | – | – | – |
| Veintitrés | Enfermedades raras | – | – | – | – | – | – | – | – |
| Veinticuatro | Inversión en entidades de economía social | – | – | – | – | – | – | – | – |
| Veinticinco | Gastos veterinarios | – | – | – | – | – | – | – | – |
| DT 18.ª (estatal) | Tramo autonómico 7,5 % supletorio | – | – | – | – | – | – | **A 67.800** (duda 2) | – |

Notas a la tabla:
- No existe apartado «Veintiuno» en el texto refundido (la numeración salta de Veinte a Veintidós).
- En P1 y P2 no roza ninguna categoría con hechos declarados; la revisión queda constancia en esta tabla. P1
  (38 años) quedaría dentro del colectivo de edad del apartado Uno, pero no declara vivienda en propiedad.
- En P3 los pasos en 0 se incluyen en las tres declaraciones, con contenido distinto según la declaración: en individual_a
  los límites de BI de los apartados Ocho y Diecisiete también fallan (requisito legible por máquina); en
  individual_b y conjunta la BI sí pasaría y el único motivo es la falta de hecho de gasto.
- El apartado Dieciseis se aplica en P4 y P5: en P4 la descripción añade que no convive con ninguna otra
  persona; en P5 la convivencia con el abuelo está expresamente exceptuada por el propio precepto («salvo que se
  trate de ascendientes que generen el derecho a la aplicación del mínimo por ascendientes»), y el límite del
  ap. 5 computa la BI del contribuyente (33.960,94 € <= 35.240 €), no la pensión del abuelo.
- P6-Murcia ejercita el apartado Trece en sus dos criterios (A y B del art. 68.6 estatal, pendiente en
  `DUDAS.md` duda 1): la deducción autonómica no depende de ese criterio. Cuotas diferenciales P6-Murcia:
  criterio A **112.668**, criterio B **28.668**, efecto **84.000** (idéntico al estatal).
- Hechos añadidos a las descripciones solo donde los exige la ley autonómica o corrigen referencias ajenas: P4
  (centro inscrito por la Consejería; no convivencia con otra persona, apartado Dieciseis; residente todo el
  año en la Región de Murcia), P5 (excepción de ascendientes del apartado Dieciseis; residente todo el año), P6
  (modelo ITP/AJD presentado, requisito 3; titularidad de otra vivienda limitada al 50 %, requisito 5, en lugar
  de la referencia de 50 km; BIG menos mínimo frente al límite de 40.000 €; residente todo el año) y P8
  (entidad no acogida a los supuestos del apartado Dos en lugar del registro de fundaciones de Madrid).

## 5. Doble camino de cálculo realizado

1. **Cálculo a mano sobre el texto de la ley** (escala art. 2 con cuota publicada, mínimos estatales por ausencia
   de precepto propio, deducciones de los apartados Nueve, Tres, Once, Dieciseis y Trece): todos los resultados
   clave reproducidos en los `operacion` de los JSON.
2. **Generador con `Decimal`** que reevalúa cada árbol de cálculo desde los hechos y parámetros.
3. **`verificar.py`** (evaluador independiente del repo): TODO CORRECTO con las 8 declaraciones de `murcia/`
   (48 ficheros, 66 declaraciones y 2.093 pasos en total con las cinco comunidades).
4. **Cruce del método de escala** (cuota publicada vs. acumulativa): 0 céntimos de diferencia en todas las bases
   de esta comunidad.

Todos los caminos coinciden sin diferencias que resolver.
