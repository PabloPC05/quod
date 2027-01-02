# Dudas — La Rioja (declaraciones tipo 2026, formato v2)

Fuente única: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (Ley 10/2017, de 27 de octubre, por la que se
consolidan las disposiciones legales de la Comunidad Autónoma de La Rioja en materia de impuestos propios y
tributos cedidos; id de fuente `la_rioja` en `fuentes.json`, SHA-256 `5ba12b8f…ee16`, fijada con
`last_updated` 2026-10-29).

Convención de importes: céntimos (100 céntimos = 1 €). Las lecturas adoptadas («primarias») están marcadas en
el paso correspondiente de cada JSON; las alternativas se cuantifican aquí. Ninguna ambigüedad se ha resuelto
en silencio. Este archivo no edita `DUDAS.md` ni `README.md` (lo hacen otros agentes en paralelo).

## Vigencia de la redacción aplicada en 2026

- El snapshot fijado (`last_updated` 2026-10-29) incorpora la Ley 9/2025, de 29 de diciembre (Ref.
  BOE-A-2026-991), que añade el art. 31 ter (deflactación condicionada), modifica los arts. 32.7 y 32.14 y añade
  el art. 32.20 (enfermedad celiaca) **con efectos retroactivos desde el 1-1-2025** según su disposición final
  única.2; también recoge la Sentencia del TC 63/2026, de 22 de septiembre (BOE-A-2026-22714), que declara la
  inconstitucionalidad y nulidad del art. 32.8 (que queda «Anulado» y no se aplica).
- No contiene ninguna nota «Téngase en cuenta» con efectos 1-1-2027 en el capítulo del IRPF (arts. 31 a 32 y
  DT 1.ª a 3.ª): la redacción que rige en 2026 es la transcrita.
- **Riesgo de cobertura (no es una lectura):** normas autonómicas posteriores al 2026-10-29 con efectos en 2026
  no constan en `sources/`. Efecto en euros: no cuantificable con la información disponible.
- Comprobación del método de escala: en todas las bases de esta comunidad (P1 a P8, mínimas incluidas) el método
  de la cuota publicada y el acumulativo desde los tipos dan el **mismo resultado (0 céntimos de diferencia)**.

## 1. Art. 31 bis: ¿el +10 % del mínimo por discapacidad alcanza solo a descendientes o también a ascendientes? (P5) — 4.080 céntimos

**Texto literal (art. 31 bis Ley 10/2017):** «se incrementa en un 10 % el mínimo por discapacidad de
descendientes establecido en el artículo 60.2 de la Ley 35/2006… Así, el mínimo por discapacidad de
descendientes será de 3.300 euros anuales. Dicho importe será de 9.900 euros anuales cuando se acredite un grado
de discapacidad igual o superior al 65 %. No se modifica la cuantía del concepto "gastos de asistencia"».

**Contexto:** el art. 60.2 LIRPF que desarrolla lleva por rúbrica «mínimo por discapacidad de ascendientes o
descendientes» y fija 3.000 € «por cada uno de los descendientes o ascendientes que generen derecho».

**Lecturas (P5: la persona con discapacidad es el ABUELO, 78 años, 45 %, que genera mínimo por ascendientes y
mínimo por discapacidad de ascendientes):**
- **A (primaria): literal** — el incremento solo alcanza a los descendientes; en P5 no hay descendiente con
  discapacidad, por lo que el mínimo autonómico coincide con el estatal: **2.020.000 céntimos**.
- **B: extensiva** — el art. 31 bis desarrolla el art. 60.2 completo y «descendientes» sería una lapsus que
  abarca también a los ascendientes: mínimo por discapacidad del abuelo 300.000 × 1,10 = 330.000, total
  **2.050.000 céntimos**.

**Efecto en euros:** con la lectura B la cuota íntegra autonómica de P5-La Rioja bajaría de 187.149 a 183.069 y
la cuota diferencial pasaría de −369.904 a **−365.824** (efecto **4.080 céntimos**: la escala marginal del
tramo del 13,60 % sobre los 30.000 de mínimo adicional).

**Lectura adoptada:** A, marcada en la nota `nota_31bis_alcance` del paso
`minimo_personal_y_familiar_autonomico` de P5-La Rioja.

## 2. Tramo autonómico de la DT 18.ª cuando la CCAA aprueba porcentajes condicionados a un colectivo (DT 1.ª.b), solo «jóvenes») (P7) — 67.800 céntimos

**Textos literales.** DT 18.ª.2 LIRPF (snapshot pre2027): la deducción «se aplicará conforme a lo dispuesto en
los artículos 67.1, 68.1, 70.1, 77.1 y 78 de la Ley… en su redacción en vigor a 31 de diciembre de 2012, sin
perjuicio de los porcentajes de deducción que conforme a lo dispuesto en la Ley 22/2009 hayan sido aprobados por
la Comunidad Autónoma». Art. 78.1 LIRPF (redacción 2012): el tramo autonómico son «los porcentajes que… hayan
sido aprobados por la Comunidad Autónoma»; art. 78.2: «Si la Comunidad Autónoma no hubiese aprobado los
porcentajes a que se refiere el apartado anterior, serán de aplicación los siguientes: a) Con carácter general el
7,5 por ciento». DT 1.ª.b) Ley 10/2017: deducción por adquisición de vivienda habitual del **3 %** (jóvenes) y
del **5 %** (jóvenes con BLG ≤ 18.030 €), para quienes adquirieran antes de 1-1-2013 y practicaran la deducción
estatal antes de 2013; DT 2.ª.4: «joven» = no haber cumplido 36 años a 31-12 del período; DT 2.ª.2: la base
máxima se minorará en la base de la deducción estatal DT 18.ª.

**Lecturas (P7: adquirió en 2011, practicó la deducción en 2011-2012, paga 10.536,48 € en 2026 —base estatal
topada en 9.040 €—, pero tiene 47 años):**
- **A (primaria): supletorio para quienes quedan fuera del colectivo aprobado.** La Rioja ha aprobado
  porcentajes, pero condicionados a los «jóvenes» (< 36 años); para un contribuyente de 47 años no consta
  porcentaje aprobado aplicable, así que opera el art. 78.2.a): 7,5 % × 9.040 € = **67.800 céntimos**.
- **B: la aprobación desplaza al supletorio para todos.** Al haber aprobado la CCAA porcentajes (aunque
  condicionados), el art. 78.2 no se activaría y el tramo autonómico de P7 sería **0** (no cumple lo de joven).
- **C: la DT 1.ª.b) como deducción adicional compatible con el supletorio.** Irrelevante para P7: no es joven y,
  además, la DT 2.ª.2 minoraría su base a 9.040 − 9.040 = 0.

**Efecto en euros:** la lectura B supondría **+67.800 céntimos** en la cuota diferencial de P7-La Rioja (de
115.192 a 182.992). Nótese que incluso para un joven riojano con los mismos hechos la DT 1.ª.b) daría 0 por la
minoración de base de la DT 2.ª.2.

**Lectura adoptada:** A, marcada en la nota del paso `deduccion_vivienda_habitual_dt18_autonomica` de P7-La Rioja
y en el parámetro `dt18_tipo_autonomico` de `parametros/la_rioja.json`.

## 3. Art. 31 ter: deflactación de la escala y de los mínimos — 0 céntimos con la información disponible

**Texto literal (art. 31 ter Ley 10/2017, añadido por la Ley 9/2025):** la escala del art. 31 «será objeto de
deflactación cuando la tasa de variación interanual del IPC de La Rioja correspondiente al mes de diciembre… sea
superior al 3 %», mediante proyecto de ley del Gobierno antes de que finalice el tercer trimestre del ejercicio
siguiente; idem para las cuantías de los mínimos (arts. 57 a 60 LIRPF) con el límite del 10 % por concepto del
art. 46 Ley 22/2009.

**Lectura adoptada:** en el texto fijado (last_updated 2026-10-29) **no consta ley de deflactación alguna** que
haya actualizado la escala del art. 31 o los mínimos para 2026 (la escala vigente es la de la Ley 13/2023), por
lo que se aplica la escala y los mínimos sin deflactar. Si existiera una norma de deflactación no fijada en
`sources/`, escala y mínimos cambiarían: **riesgo de cobertura, efecto no cuantificable** con la información
disponible (no es una elección silenciosa: queda constancia aquí y en las notas de los pasos de mínimo).

## 4. Revisión completa de las deducciones autonómicas de la Ley 10/2017 frente a cada perfil

Estado: **A** = aplicada (importe en céntimos); **D** = descartada con motivo (consta en el JSON como paso en 0
con sus requisitos y/o en esta tabla). «–» = el perfil no roza la categoría (sin familia, alquiler, vivienda,
discapacidad, guardería ni donativos declarados).

| Precepto | Contenido | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Art. 31 | Escala autonómica | A | A | A | A | A | A | A | A |
| Art. 31 bis | +10 % discapacidad de descendientes | – | – | – | – | D (la discapacidad es del ascendiente; duda 1) | – | – | – |
| Art. 31 ter | Deflactación condicionada | D (duda 3: sin ley de deflactación fijada) | ídem | ídem | ídem | ídem | ídem | ídem | ídem | ídem |
| 32.1 | Nacimiento/adopción (600/750/900 €) | – | – | D (sin nacimiento en 2026; hijos de 8 y 5) | **A 60.000** (primer hijo; monoparental, sin prorrateo) | D (sin nacimiento en 2026; hijos de 12, 9 y 7) | – | – | – |
| 32.2 | Vivienda habitual en pequeños municipios (5 %, máx. 452 €) | – | – | – | – | – | – | D (adquisición 2011 < 1-1-2017; sin municipio del anexo I) | – |
| 32.3 | Guardería 0-3 en pequeños municipios (30 %, máx. 600 €) | – | – | – | D (BLG 22.638,47 > 18.030; sin municipio del anexo I; efecto si no: 60.000) | – | – | – | – |
| 32.4 | Acogimiento familiar de menores (300 €) | – | – | – | – | – | – | – | – |
| 32.5 | 100 €/mes por hijo 0-3 en pequeños municipios | – | – | – | D (sin municipio del anexo I ni permanencia 3 años; efecto si no: 100.000) | – | – | – | – |
| 32.6 | Guardería 0-3 cualquier municipio (20 %, máx. 600 €) | – | – | – | D (BLG 22.638,47 > 18.030; efecto si no: 60.000) | – | – | – | – |
| 32.7 | Vehículos eléctricos | – | – | – | – | – | – | – | – |
| 32.8 | **Anulado** (STC 63/2026) | – | – | – | – | – | – | – | – |
| 32.9 | Internet jóvenes < 36 (30 %/40 %) | D (38 años, no joven) | D (34 años y BLG 15.306,75 ≤ 18.030 pasarían, pero no consta contrato) | – | – | – | D (BLG 21.876,54 > 18.030; sin contrato; efecto si no: 30 % del gasto no declarado) | – | – |
| 32.10 | Luz y gas jóvenes < 36 (15/20/25 %) | D (38 años) | D (ídem 32.9: sin contrato) | – | – | – | D (ídem 32.9) | – | – |
| 32.11 | Inversión vivienda jóvenes < 36 (15 %, base 9.000 €) | – | – | – | – | – | – | D (47 años; BLG 36.559,44 > 18.030; efecto si no: 135.000) | – |
| 32.12 | Alquiler vivienda < 36 (10 % máx. 300 €; 20 %/400 € en anexo I) | – | – | – | – | – | D (BLG 21.876,54 > 18.030; efecto si no: 30.000) | – | – |
| 32.13 | Bicicletas de pedaleo | – | – | – | – | – | – | – | – |
| 32.14 | Mecenazgo (15/20 %, máx. 500 €, tope 30 % CIA) | – | – | – | – | – | – | – | D (entidad no acogida a la Ley 3/2021 LR; efecto si no: 6.000) |
| 32.15 | Patrimonio histórico de La Rioja (15 %, máx. 500 €) | – | – | – | – | – | – | – | D (sin bienes propios inscritos declarados) |
| 32.16 | Límite e incompatibilidad de 32.14/32.15 | – | – | – | – | – | – | – | – |
| 32.17 | Deporte (30 %/100 %, máx. 300 €) | – | – | – | – | D (sin gasto declarado; efecto si no: 30.000) | – | – | – |
| 32.18 | Enfermedad ELA (50 %, máx. 2.000 €) | – | – | – | – | – | – | – | – |
| 32.19 | Cuotas a organizaciones profesionales agrarias (100 €) | – | – | – | – | – | – | – | – |
| 32.20 | Enfermedad celiaca (250 €/persona) | – | – | – | – | D (sin diagnóstico declarado; efecto si no: 25.000 por persona) | – | – | – |
| DT 1.ª.a) | Rehabilitación vivienda (5/7/2 %) | – | – | – | – | – | – | D (no constan obras de rehabilitación satisfechas antes de 2013) | – |
| DT 1.ª.b) | Adquisición vivienda jóvenes (3/5 %) | – | – | – | – | – | – | D (47 años, no joven; base DT 2.ª.2 = 0; duda 2) | – |
| DT 1.ª.c) | Segunda vivienda medio rural (8 %, máx. 450,76 €) | – | – | – | – | – | – | D (no consta segunda vivienda) | – |
| DT 1.ª.d) | Adecuación vivienda discapacidad (15 %) | – | – | – | – | D (sin DT 18.ª.1.c) estatal practicada antes de 2013) | – | – | – |
| DT 18.ª (estatal) | Tramo autonómico 7,5 % supletorio | – | – | – | – | – | – | **A 67.800** (duda 2) | – |

Notas a la tabla:
- En P1 y P2 no roza ninguna categoría con hechos declarados; la revisión queda constancia en esta tabla. En P2
  (34 años, BLG 15.306,75 €) los arts. 32.9/32.10 superarían el límite de BLG, pero los hechos no declaran
  contrato de Internet ni de suministros: descartados por falta de hecho, no por límite.
- En P3 los pasos en 0 se incluyen en las tres declaraciones (individual_a, individual_b y conjunta).
- El art. 32.1 de P4 se aplica íntegro (60.000): el prorrateo por mitad del párrafo segundo solo procede cuando
  el hijo convive con AMBOS progenitores, y aquí el otro progenitor no consta (consta en la nota del paso; la
  lectura alternativa —30.000— quedaría sin soporte textual).
- P6-La Rioja ejercita la deducción del art. 32.12 en ninguno de sus dos criterios (A y B del art. 68.6
  estatal, pendiente en `DUDAS.md` duda 1) por el límite de BLG. Cuotas diferenciales P6-La Rioja: criterio A
  **128.171**, criterio B **44.171**, efecto **84.000** (idéntico al estatal).
- Hechos añadidos a las descripciones solo donde los exige la ley autonómica o corrigen referencias ajenas: P6
  (frase de BLG referida al límite del art. 32.12 de La Rioja en lugar del de Galicia; residente todo el año en
  La Rioja) y P8 (entidad no acogida a la Ley 3/2021 de Mecenazgo de La Rioja en lugar del registro de
  fundaciones de Madrid). En P4 la plantilla ya declaraba «municipio de más de 5.000 habitantes y sin problemas
  de despoblación», hecho que sustenta los descartes de los arts. 32.3 y 32.5 (anexo I).

## 5. Doble camino de cálculo realizado

1. **Cálculo a mano sobre el texto de la ley** (escala art. 31 con cuota publicada, mínimos estatales por remisión
   del art. 31 bis, deducciones art. 32.1): todos los resultados clave reproducidos en los `operacion` de los JSON.
2. **Generador con `Decimal`** que reevalúa cada árbol de cálculo desde los hechos y parámetros.
3. **`verificar.py`** (evaluador independiente del repo): TODO CORRECTO con las 8 declaraciones de `la_rioja/`
   (40 ficheros, 55 declaraciones y 1.733 pasos en total con las comunidades anteriores).
4. **Cruce del método de escala** (cuota publicada vs. acumulativa): 0 céntimos de diferencia en todas las bases
   de esta comunidad.

Todos los caminos coinciden sin diferencias que resolver.
