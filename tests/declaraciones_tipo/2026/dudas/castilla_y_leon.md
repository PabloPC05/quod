# Dudas de Castilla y León — declaraciones tipo Renta 2026

Ambigüedades jurídicas de los ficheros `castilla_y_leon/P1.json` a `P8.json` y
`parametros/castilla_y_leon.json`, con texto literal, lecturas, efecto en euros y lectura adoptada
(«primaria»). Importes en céntimos (100 céntimos = 1 €). Fuente única:
`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (Decreto Legislativo 1/2013, texto
refundido de los tributos propios y cedidos de Castilla y León, consolidado a 2024-05-15; según
`sources/README.md` no existe ninguna reforma con efectos 2025 ni 2026).

## 1. Art. 5.1.b): por qué cantidad se minora la deducción por guardería (incremento del art. 81.2 frente a toda la deducción del art. 81) — 57.000 céntimos en P4

**Texto literal:** «En el supuesto de que el contribuyente tuviera derecho al incremento de la
deducción estatal por maternidad a que se refiere el artículo 81.2 de la Ley 35/2006 [...], el importe
de la misma minorará la cuantía determinada conforme al párrafo anterior. En este supuesto, el límite
de 1.320 euros se verá reducido en la cantidad a que el contribuyente tuviera derecho por la
deducción estatal».

**Lecturas (P4: gasto de guardería 3.412 €; deducción estatal por maternidad: base 1.000 € +
incremento de guardería 750 €):**
- **A (primaria): se minora por el incremento del art. 81.2 (750 €)**, que es el sujeto de la
  primera oración («el incremento de la deducción estatal por maternidad a que se refiere el artículo
  81.2») y el referente natural de «la deducción estatal» de la segunda. Cuantía: 3.412 − 750 =
  2.662 €; límite: 1.320 − 750 = 570 €; deducción = **570 € (57.000 céntimos)**.
- **B: se minora por toda la deducción estatal del art. 81 (1.000 + 750 = 1.750 €)**: límite
  1.320 − 1.750 < 0 → deducción 0 €.

**Efecto en euros: 57.000 céntimos** en P4 (57.000 con A frente a 0 con B). Marcado en la nota
`minoracion_incremento_estatal` del paso `cyl_art5_1b_guarderia`.

## 2. Art. 5.2: base de las cuotas a la Seguridad Social de la persona empleada del hogar — 2.365 céntimos en P4

**Texto literal:** «podrán deducirse el 15 por 100 de las cantidades que hayan satisfecho en el
período impositivo por las cuotas a la Seguridad Social de un trabajador incluido en el Sistema
Especial de Empleados de Hogar [...], con el límite máximo de 300 euros».

**Lecturas (P4: cuotas totales ingresadas 2.154,44 €; de ellas 1.842,30 € a cargo de la empleadora):**
- **A (primaria): cuotas totales satisfechas por la empleadora** (2.154,44 €; el empleador ingresa el
 total de la cuota, incluido el tramo del trabajador) → 15 % = 323,17 € → tope de 300 € →
  **30.000 céntimos**.
- **B: solo la cuota a cargo de la empleadora** (1.842,30 €) → 15 % = 276,35 € → **27.635 céntimos**.

**Efecto en euros: 2.365 céntimos** en P4. Marcado en la nota `base_cuotas` del paso
`cyl_art5_2_cuotas_empleada_hogar`.

## 3. Compatibilidad entre las deducciones de los apartados 1.b) y 2 del art. 5 — 30.000 céntimos en P4 si fueran incompatibles

**Texto literal:** el art. 5.1 permite «optar por deducirse una de las siguientes cantidades» (a:
empleada del hogar; b: guardería), y el art. 5.2 regula aparte el 15 % de las cuotas de la Seguridad
Social. El art. 10.3 solo declara incompatibles las deducciones de los arts. 4 y 5 con «las ayudas y
prestaciones públicas otorgadas por la Junta de Castilla y León de análoga naturaleza» (letra c), y
no declara incompatibilidad entre los apartados del art. 5.

**Lecturas (P4, que tiene gastos de guardería y empleada del hogar):**
- **A (primaria): son compatibles y se aplican ambas** (5.1.b): 57.000 + 5.2: 30.000 céntimos); la
  opción del art. 5.1 es solo entre sus letras a) y b), y se ejercita la b) por constar los gastos de
  guardería (la letra a) exigiría hechos de salarios satisfechos a la empleada, no declarados).
- **B: el art. 5 en su conjunto es una sola deducción con opción**, de modo que 5.2 sería
  incompatible con 5.1.b) → se perderían 30.000 céntimos.

**Efecto en euros: 30.000 céntimos** en P4 si se adoptara B. Marcado en la nota
`compatibilidad_5_1b` del paso `cyl_art5_2_cuotas_empleada_hogar` y en el paso
`cyl_art5_1a_empleada_hogar` (opción no ejercitada).

## 4. Art. 5.1.b): requisito de actividad de «los progenitores» en familia monoparental — 57.000 céntimos en P4

**Texto literal:** «b) Que los progenitores que tienen derecho a la aplicación del mínimo por
descendiente respecto de los hijos que cumplen los requisitos de la letra a) realicen una actividad
por cuenta propia o ajena, por la cual estén dados de alta en el régimen correspondiente de la
Seguridad Social o Mutualidad».

**Lecturas (P4: madre soltera, único progenitor con derecho, trabajadora todo el año):**
- **A (primaria, finalista): solo se exigen actividad y alta a los progenitores que tienen derecho al
  mínimo**; la madre lo tiene en exclusiva y trabaja todo el año → se cumple. Es la misma lectura
  adoptada en `DUDAS.md` (duda 6) para el requisito equivalente de Galicia.
- **B (literal estricta): se exigen dos progenitores trabajadores** → en familia monoparental la
  deducción del art. 5.1 no aplicaría.

**Efecto en euros: 57.000 céntimos** en P4 (la deducción del art. 5.1.b) dejaría de aplicar con B; el
art. 5.2 no tiene este requisito). Marcado en la condición `progenitor_trabajador` del paso
`cyl_art5_1b_guarderia`.

## 5. Art. 4 con el art. 10.3.a): prorrateo de la deducción por nacimiento entre progenitores — 50.500 céntimos en P4

**Texto literal (art. 10.3.a)):** «Cuando exista más de un contribuyente con derecho a practicar las
deducciones establecidas en los artículos 3 a 5, ambos incluidos, el importe de las mismas se
prorrateará en la declaración de cada uno de ellos».

**Lecturas (P4: madre soltera, el otro progenitor no consta):**
- **A (primaria): importe íntegro (1.010 €)**, porque no existe más de un contribuyente con derecho
  (el otro progenitor no consta y no tiene derecho al mínimo).
- **B: mitad (505 €) por declaración individual**, lectura extensiva del prorrateo.

**Efecto en euros: 50.500 céntimos** en P4. Marcado en la nota `prorrateo` del paso
`cyl_art4_1_nacimiento`.

## 6. Art. 10.1: límite de «base imponible total menos el mínimo personal y familiar» — efecto documentado

**Texto literal:** «1. Las deducciones reguladas en este capítulo, salvo las previstas en los
artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de
aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar,
supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación
conjunta», con el art. 10.2.h) e i): la base imponible total es BIG + BIA y «el mínimo personal y
familiar será el establecido por la normativa estatal».

No es ambigua, pero se documenta su efecto:
- **P3 individual_a:** 26.627,83 − 8.100 = 18.527,83 € ≤ 18.900 € → pasa el límite por 372,17 € (la
  deducción del art. 5 no aplica de todos modos por la edad de los hijos).
- **P8:** 39.214,37 − 5.550 = 33.664,37 € > 18.900 € → bloquea las letras a) a e) del art. 9 (las
  letras f) y g) están exentas, pero no se cumplen sus hechos). **Efecto del límite: bloquea las
  deducciones de donativos de las letras a)-e)** (sin cuantía aplicable con los hechos).
- **P4 y P6:** dentro del límite (11.888,47 € y 16.326,54 €), por lo que las deducciones de los arts.
  5 y 7.4 aplican.

## 7. DT 18.ª: porcentaje del tramo autonómico cuando la CCAA no ha aprobado uno propio (P7) — 9.040 céntimos por punto

**Texto literal (art. 78.2.a) LIRPF redacción 2012, vía DT 18.ª.2):** «Si la Comunidad Autónoma no
hubiese aprobado los porcentajes a que se refiere el apartado anterior, serán de aplicación los
siguientes: a) Con carácter general el 7,5 por ciento».

**Lecturas:**
- **A (primaria): 7,5 % supletorio.** El art. 7.1 DL 1/2013 (15 %) es una deducción propia para
  menores de 36 años en el medio rural con adquisición posterior al 1-01-2023, que P7 no cumple
  (47 años, adquisición en 2011, Valladolid); no es el porcentaje del art. 78.2 LIRPF redacción 2012.
- **B: un porcentaje propio aprobado por norma no fijada en `sources/`.**

**Efecto en euros:** cada punto porcentual sobre la base de 9.040 € son **9.040 céntimos** en P7.
Es la misma duda que la 7 de `DUDAS.md` para madrid, galicia y andalucia.

## 8. Escala del art. 1: errata tipográfica en el tipo del último tramo — 0 céntimos

**Texto literal del fijado:** la última fila de la tabla del art. 1 reza «53.407,20 | 7.518,83 | En
adelante | 21,5»** (con una comilla de cierre tras el porcentaje). Se toma el tipo como **21,5 %**,
única lectura posible; la cuota publicada en el techo del tramo anterior (7.518,83 €) es internamente
consistente con el 18,5 % del tramo anterior (415,05 + 18,5 % × 18.207,20 = 7.518,832 → 7.518,83 €),
comprobación que `verificar.py` recalcula. **Efecto: 0 céntimos** (ningún perfil supera 53.407,20 €
de base liquidable; el mayor es P8 con 39.214,37 €).

## 9. Mínimo personal y familiar: el art. 1 bis reproduce los importes estatales — constancia, no lectura

El art. 1 bis del DL 1/2013 establece los mismos importes que los arts. 57 a 60 LIRPF (5.550 €;
2.400/2.700/4.000/4.500 € por descendientes; +2.800 € por menor de 3 años; 1.150 € + 1.400 € por
ascendiente mayor de 75; 3.000/9.000 € por discapacidad), de modo que el mínimo autonómico coincide
con el estatal en los ocho perfiles (nota `regla_minimo_ccaa` del paso
`minimo_personal_y_familiar_autonomico`). Además el art. 10.2.i) remite a la normativa estatal para
el mínimo a efectos de los límites. Riesgo de cobertura (misma naturaleza que la duda 14 de
`DUDAS.md`) si una norma posterior no fijada hubiera modificado estos importes con efectos en 2026;
`sources/README.md` constata que no hay reformas con efectos 2025 ni 2026.

## 10. Hechos declarados en la descripción que la ley remite a normas no fijadas

- **Municipios del medio rural (arts. 4.2, 7.1.c), 7.5):** la ley remite al padrón de habitantes y a
  las entidades locales menores, no fijados en `sources/`. Se declara en la descripción de P4, P6 y
  P7 que la vivienda está en Valladolid (municipio de más de 10.000 habitantes y de más de 5.000);
  si el revisor dispone del padrón debe confirmarlo.
- **Registro de centros para la conciliación (art. 5.1.b)):** se declara en la descripción de P4 que
  la guardería está inscrita en el registro de Castilla y León; el registro no está fijado en
  `sources/`.
