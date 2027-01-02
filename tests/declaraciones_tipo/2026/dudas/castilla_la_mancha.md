# Dudas de Castilla-La Mancha — declaraciones tipo Renta 2026

Ambigüedades jurídicas de los ficheros `castilla_la_mancha/P1.json` a `P8.json` y
`parametros/castilla_la_mancha.json`, con texto literal, lecturas, efecto en euros y lectura
adoptada («primaria»). Importes en céntimos (100 céntimos = 1 €). Fuente única:
`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md` (Ley 8/2013, de 21 de noviembre, de
Medidas Tributarias, consolidada a 2026-03-31 por la Ley 1/2026, de 26 de marzo). La Ley 9/2008 está
derogada por la disposición derogatoria de la propia Ley 8/2013 (véanse `sources/README.md` y
`AGENTS.md` §5.10): sus deducciones se recastaron en los arts. 1 a 12 nonies de la Ley 8/2013.

## 1. Vigencia en 2026 del texto consolidado a 2026-03-31 — 0 céntimos (constancia)

**Texto literal (notas del fijado):** «Téngase en cuenta que las deducciones fiscales sobre el
Impuesto sobre la Renta de las Personas Físicas se aplicarán a hechos imponibles producidos a partir
del periodo impositivo iniciado el 1 de enero de 2025, según establece la disposición final 6 de la
[citada Ley 1/2026, de 26 de marzo]», en los arts. 9, 9 bis, 9 ter, 9 quáter, 9 quinquies, 12 octies,
12 nonies y 13.

**Lectura adoptada:** el texto fijado (consolidado a 2026-03-31) rige el ejercicio 2026; las reformas
de la Ley 1/2026 se aplican a hechos imponibles desde el período iniciado el 1-1-2025, por lo que
alcanzan sin duda al devengado el 31-12-2026. No hay lectura alternativa con efecto: es constancia de
vigencia, no ambigüedad. **Efecto: 0 céntimos.**

**Lo que no se ha podido comprobar:** el texto independiente de la Ley 1/2026 (BOE-A-2026-23387) no
está fijado en `sources/`; solo su consolidación en la Ley 8/2013.

## 2. Art. 3 bis: base de la deducción por guardería («gastos de custodia [...] por meses completos») — 0 céntimos con los hechos

**Texto literal:** «De las cantidades satisfechas se deben minorar el importe de las becas o ayudas
[...] A estos efectos se entenderán por gastos de custodia las cantidades satisfechas a guarderías y
centros de educación infantil por la preinscripción y matrícula de dichos menores, la asistencia, en
horario general y ampliado, y la alimentación, siempre que se hayan producido por meses completos [...]».

**Lecturas (P4: 3.412,00 € satisfechos de abril a diciembre, todos en meses completos):**
- **A (primaria): base = los 3.412,00 € íntegros**, por haberse abonado todos en meses completos.
- **B: solo los meses completos computan**, lectura que con estos hechos da la misma base (no hubo
  gasto en marzo, mes incompleto).

**Efecto en euros: 0 céntimos** (ambas lecturas dan 30 % × 3.412 = 1.023,60 €, recortado por el
máximo de 500 € del art. 3 bis.1 → 50.000 céntimos). Adoptada la A en el paso
`clm_art3bis_guarderia`, con la nota `base_meses_completos`.

## 3. Art. 9.3.b): «la suma de la base imponible general y la del ahorro [...] menos el mínimo por descendientes» — 0 céntimos

**Texto literal:** «b) Que la suma de la base imponible general y la del ahorro del contribuyente
menos el mínimo por descendientes no supere la cuantía de 12.500 euros en tributación individual y
25.000 euros en tributación conjunta» (art. 9; idéntica remisión en los arts. 9 bis, 9 ter, 9 quáter
y 9 quinquies).

**Lecturas (P6: BIG 21.876,54 €, sin hijos):**
- **A (primaria, literal): se resta solo el mínimo por descendientes**, nulo al no tener hijos →
  21.876,54 € > 12.500 € → la deducción no aplica.
- **B: se resta el mínimo personal y familiar completo** (5.550 €) → 16.326,54 € > 12.500 € →
  tampoco aplica.

**Efecto en euros: 0 céntimos** (con ambas lecturas el requisito falla en P6). Adoptada la A en el
paso `clm_art9_alquiler_menores36`, con la nota `minimo_por_descendientes`. La consecuencia práctica
(es la única comunidad de la tanda donde P6 no obtiene deducción autonómica de alquiler) queda
documentada en el propio paso y en la entrega.

## 4. Art. 13.2: límite de base imponible para los arts. 1, 2, 2 bis, 3 bis, 4, 5 y 6 — efecto documentado de 35.000 céntimos en P5

**Texto literal:** «2. La aplicación de las deducciones a que se refieren los artículos 1, 2, 2 bis,
3 bis, 4, 5 y 6 de esta ley sólo podrá realizarse por aquellos contribuyentes cuya base imponible,
entendiendo como tal la suma de la base imponible general y la del ahorro, no sea superior a 27.000
euros en tributación individual o a 36.000 euros en tributación conjunta».

No es ambigua, pero se documenta su efecto por ser el motivo de descarte en P5:
- **P5:** BIG 33.960,94 € > 27.000 € → quedan bloqueadas la deducción por familia numerosa del art. 2.1.a)
  (200 €) y la del art. 6.2 por cuidado del ascendiente mayor de 75 años (150 €), que en otro caso
  cumplirían todos sus requisitos. **Efecto del límite: 35.000 céntimos** respecto de un perfil con
  base imponible inferior. Los pasos `clm_art2_familia_numerosa` y `clm_art6_2_cuidado_ascendiente75`
  llevan la condición `bi_dentro_limite_art13_2` con `cumplido: false` y valor/limite recalculables.
- **P4:** BIG 22.638,47 € ≤ 27.000 € → no bloquea (arts. 1, 2 bis y 3 bis aplicados: 80.000 céntimos).
- **P3 conjunta:** BIG 38.410,51 € > 36.000 € → bloquearía las del art. 13.2, pero ninguna aplica por
  otros motivos (sin nacimientos, sin familia numerosa, matrimonio, sin gastos de educación ni
  guardería).

## 5. DT 18.ª: porcentaje del tramo autonómico cuando la CCAA no ha aprobado uno propio (P7) — 9.040 céntimos por punto

**Texto literal (art. 78.2.a) LIRPF redacción 2012, vía DT 18.ª.2):** «Si la Comunidad Autónoma no
hubiese aprobado los porcentajes a que se refiere el apartado anterior, serán de aplicación los
siguientes: a) Con carácter general el 7,5 por ciento».

**Lecturas:**
- **A (primaria): 7,5 % supletorio.** Los arts. 12 (intereses de préstamo a tipo variable para
  menores de 40 años), 12 ter (adquisición en zona rural posterior a 2021) y 12 octies (cuenta
  ahorro-inversión para menores de 36) son deducciones propias con requisitos que P7 no cumple
  (47 años, préstamo a tipo fijo, adquisición en 2011, municipio de más de 5.000 habitantes); ninguno
  fija el porcentaje del art. 78.2 LIRPF redacción 2012.
- **B: un porcentaje propio aprobado por norma no fijada en `sources/`.**

**Efecto en euros:** cada punto porcentual sobre la base de 9.040 € son **9.040 céntimos** en P7.
Es la misma duda que la 7 de `DUDAS.md` para madrid, galicia y andalucia.

## 6. Mínimo personal y familiar: ausencia de importes propios — constancia, no lectura

La Ley 8/2013 no contiene ningún precepto que apruebe importes propios del mínimo personal y
familiar; por el art. 56.3 LIRPF se aplican las cuantías estatales de los arts. 57 a 61 en el tramo
autonómico (nota `regla_minimo_ccaa` del paso `minimo_personal_y_familiar_autonomico` de cada
perfil). Consecuencia visible: la escala del art. 13 bis coincide con la estatal hasta 60.000 € de
base liquidable (difiere solo en el tramo superior, que ningún perfil alcanza), de modo que la cuota
íntegra autonómica coincide con la estatal en los ocho perfiles. Riesgo de cobertura (misma
naturaleza que la duda 14 de `DUDAS.md`) si una norma posterior no fijada hubiera aprobado importes
con efectos en 2026.

## 7. Hechos declarados en la descripción que la ley remite a normas no fijadas

- **Zonas rurales y municipios (arts. 12 bis, 12 ter, 12 quater y 9.2):** la ley remite a los
  municipios incluidos en las zonas de la Ley 2/2021, de 7 de mayo, y a su padrón de habitantes, no
  fijados en `sources/`. Se declara en la descripción de P4, P6 y P7 que la vivienda está en Toledo
  (municipio de más de 5.000 habitantes); si el revisor dispone de la delimitación debe confirmarlo.
- **Texto de la Ley 1/2026:** véase la duda 1.
