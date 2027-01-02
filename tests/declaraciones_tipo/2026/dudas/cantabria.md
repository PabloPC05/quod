# Dudas de Cantabria — declaraciones tipo Renta 2026

Ambigüedades jurídicas de los ficheros `cantabria/P1.json` a `P8.json` y `parametros/cantabria.json`,
con texto literal, lecturas, efecto en euros sobre las declaraciones entregadas y lectura adoptada
(«primaria») en los JSON. Importes en céntimos (100 céntimos = 1 €). Ninguna lectura se ha elegido
en silencio: la primaria queda marcada en el paso correspondiente y las alternativas están aquí
cuantificadas. Fuente única: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (DL 62/2008,
consolidado a 2026-05-01) y su instantánea `pre20260501/`.

## 1. Redacción aplicable en 2026 de los apartados modificados por la Ley 5/2026, de 28 de abril — 0 céntimos en los 8 perfiles

**Texto literal (nota del fijado):** «Se modifican los apartados 1.a), 7, 10, 14, 15 y se añaden los
apartados 18 a 20 por el art. 2.1 a 8 de la Ley 5/2026, de 28 de abril. [Ref. BOE-A-2026-10431]».
El fichero fijado está consolidado a 2026-05-01; existe la instantánea `pre20260501/BOCT-c-2008-90028.md`
(consolidada a 2025-01-01) con la redacción anterior.

**Lecturas:**
- **A (primaria): el texto consolidado a 2026-05-01 rige el ejercicio 2026.** Es la fuente que
  `sources/README.md` fija como «Vigente 2026: Sí» para Cantabria y la que `fuentes.json` registra
  con su SHA-256.
- **B: la instantánea pre20260501** (si la Ley 5/2026 no tuviera efectos en el período 2026).

**Efecto en euros: 0 céntimos en los ocho perfiles**, comprobado apartado a apartado contra el diff
de las dos instantáneas:
- **Art. 2.10 (nacimiento):** las cuantías son idénticas en ambas redacciones (1.400 €; 1.600 € con
  discapacidad ≥ 33 %); solo cambia la colocación de la frase de compatibilidad. P4 no cambia.
- **Art. 2.14 (ayuda doméstica):** mismos importes (20 %, tope 300 €) y el supuesto a) es
  sustantivamente idéntico (familia monoparental con hijo menor y progenitor que percibe rentas del
  trabajo); la redacción nueva añade la letra c) (discapacidad ≥ 65 % en el hogar), que P4 y P5 no
  cumplen en ninguna redacción (45 %). P4 y P5 no cambian.
- **Art. 2.1.a) (alquiler):** la redacción nueva añade «menos de 40 años y tener dos o más hijos»;
  P6 tiene 29 años y cumple el requisito en ambas redacciones.
- **Art. 2.7 (enfermedad):** se reestructura en tres supuestos (10 %/20 %/50 %); ningún perfil
  declara gastos de enfermedad.
- **Arts. 2.18 a 2.20 (nuevos):** deporte, vivienda para menores de 36 años y compromiso
  medioambiental; P7 tiene 47 años (no cumple el de vivienda) y ningún perfil declara gastos de
  deporte ni actuaciones medioambientales.

**Lo que no se ha podido comprobar:** el texto de la Ley 5/2026 (BOE-A-2026-10431) no está fijado en
`sources/`, por lo que no se ha podido leer su disposición final de entrada en vigor y efectos. Si el
revisor dispone de ella, debe confirmar que sus efectos alcanzan al período impositivo 2026; con los
hechos de esta tanda el resultado no cambiaría en ningún perfil.

## 2. «Base liquidable del período después de las reducciones por mínimo personal y familiar» (arts. 2.7, 2.9, 2.13, 2.18 y 2.19) — 20.000 céntimos en P5

**Texto literal (art. 2.9):** «El titular de familia monoparental podrá deducirse 200 euros anuales
en su declaración del IRPF, siempre que la base liquidable del periodo impositivo después de las
reducciones por mínimo personal y familiar sea inferior a 31.485 euros». La LIRPF no contempla
«reducciones por mínimo personal y familiar» de la base liquidable: el mínimo opera a través de la
escala (arts. 56 a 63).

**Lecturas:**
- **A (primaria): BLG + BIA menos el mínimo personal y familiar.** Es la lectura que da sentido a la
  expresión y la usada en los requisitos `bl_reducida_dentro_limite` de los JSON.
- **B: BLG + BIA sin minorar.**

**Efecto en euros:**
- **P5 (art. 2.9, monoparental):** con A, 33.960,94 − 20.200 = 13.760,94 € < 31.485 € → se aplican
  20.000 céntimos; con B, 33.960,94 € > 31.485 € → 0. **Efecto de la lectura: 20.000 céntimos.**
- **P4 (art. 2.9):** con A, 11.888,47 €; con B, 22.638,47 €; ambas < 31.485 € → 0 € de efecto.
- **P1, P2, P3, P6, P7, P8:** los apartados con este requisito (2.7, 2.13, 2.18, 2.19) no tienen
  hechos que los activen en ningún perfil (sin gastos de enfermedad, deporte, educación; P7 tiene 47
  años para el 2.19) → 0 € de efecto. En P1 la lectura A da 22.804,47 € < 22.946 € y la B da
  28.354,47 € > 22.946 €, pero no hay gasto alguno que deduction.

## 3. Art. 2.2.b): límite de rentas del familiar (6.000 € frente a 1,5 veces el IPREM) — 10.000 céntimos en P5

**Texto literal:** «b) No tener rentas brutas anuales superiores a 6.000 euros. En los supuestos de
discapacidad el límite será de 1,5 veces el IPREM», dentro del apartado 2 que da derecho a 100 €
«por cada descendiente menor de tres años, por cada ascendiente mayor de setenta, y por cada
ascendiente, descendiente, cónyuge o hermano con discapacidad [...] igual o superior al 65 por ciento»,
tras la frase «Para dar lugar a la deducción, el descendiente, ascendiente o familiar con
discapacidad deberá, además, reunir los siguientes requisitos».

**Lecturas (P5: abuelo de 78 años con pensión de 7.200 € y discapacidad del 45 %):**
- **A (primaria): el límite de 6.000 € rige para todas las categorías** y el de 1,5 × IPREM solo para
  los supuestos de discapacidad del propio apartado (grado ≥ 65 %). La frase «en los supuestos de
  discapacidad» solo tiene sentido si el límite general de 6.000 € aplica a las demás categorías.
  Resultado: 7.200 € > 6.000 € → la deducción de 100 € no aplica (0 céntimos).
- **B: 1,5 × IPREM por tratarse de persona con discapacidad reconocida** (45 %): con el IPREM de 2025
  (7.200 €/año) el límite sería 10.800 € > 7.200 € → aplicarían 10.000 céntimos.
- **C: los requisitos a) y b) solo se exigen a la categoría de discapacidad** (lectura gramatical de
  «el descendiente, ascendiente o familiar con discapacidad deberá [...] reunir»), pero entonces la
  excepción de convivencia de los menores de 3 años del requisito a) carecería de sentido. Con C
  aplicarían 10.000 céntimos.

**Efecto en euros: 10.000 céntimos** en P5 (0 con la primaria A frente a 10.000 con B o C). El paso
`can_art2_2_cuidado_familiares` de P5 lleva la condición `rentas_no_superiores_6000` con
`cumplido: false` y esta nota.

**Lo que no se ha podido comprobar:** el valor del IPREM 2026 no consta en las fuentes fijadas; la
cuantificación de la lectura B usa el IPREM de 2025 (600 €/mes × 12 = 7.200 €/año; 1,5 × IPREM =
10.800 €), que con toda seguridad no baja en 2026.

## 4. Art. 2.10: prorrateo «por mitad a cada progenitor» en declaración individual — 70.000 céntimos en P4

**Texto literal:** «El contribuyente se podrá deducir 1.400 euros por nacimiento o adopción de hijos,
en el ejercicio en que se produzca y los dos siguientes, prorrateándose por mitad a cada progenitor o
adoptante en caso de declaración individual».

**Lecturas (P4: madre soltera, el otro progenitor no consta):**
- **A (primaria): importe íntegro (1.400 €) para el progenitor con derecho exclusivo.** El
  prorrateo solo opera cuando ambos progenitores tienen derecho y tributan individual (coherente con
  el art. 61.1 LIRPF, que prorratea entre quienes tienen derecho, y con lo adoptado en las
  comunidades ya entregadas —madrid, galicia y andalucia— para este mismo perfil).
- **B: mitad (700 €) siempre que se tribute individual**, lectura literal del «prorrateándose por
  mitad [...] en caso de declaración individual».

**Efecto en euros: 70.000 céntimos** en P4 (140.000 con A frente a 70.000 con B). Marcado en la nota
`prorrateo` del paso `can_art2_10_nacimiento`.

## 5. Art. 2.1.b): «la renta del contribuyente» a efectos del requisito del 10 % — 0 céntimos

**Texto literal:** «b) Que las cantidades satisfechas en concepto de alquiler excedan del 10 por
ciento de la renta del contribuyente».

**Lecturas (P6: alquiler 8.400 €):** base imponible (21.876,54 €; 10 % = 2.187,65 €), rendimiento
neto del trabajo (21.876,54 €) o rendimiento íntegro (25.312,34 €; 10 % = 2.531,23 €).

**Efecto en euros: 0 céntimos**: el alquiler de 8.400 € supera el 10 % con cualquier lectura.
Adoptada la de base imponible en el paso `can_art2_1_alquiler_vivienda`.

## 6. Art. 2.14: base de la cotización de la persona empleada del hogar — 0 céntimos

**Texto literal:** «el 20 % del importe satisfecho en el período impositivo por cuenta del empleador
o empleadora a la Seguridad Social correspondiente a la cotización anual de un empleado o empleada
del hogar familiar, con un límite de 300 euros».

**Lecturas (P4):** cuota a cargo de la empleadora (1.842,30 €; 20 % = 368,46 €) o cuota total
ingresada (2.154,44 €; 20 % = 430,89 €).

**Efecto en euros: 0 céntimos**: en ambas lecturas el 20 % supera el tope de 300 € y la deducción es
de 30.000 céntimos. Adoptada la cuota a cargo de la empleadora.

## 7. DT 18.ª: porcentaje del tramo autonómico cuando la CCAA no ha aprobado uno propio (P7) — 9.040 céntimos por punto

**Texto literal (art. 78.2.a) LIRPF redacción 2012, vía DT 18.ª.2):** «Si la Comunidad Autónoma no
hubiese aprobado los porcentajes a que se refiere el apartado anterior, serán de aplicación los
siguientes: a) Con carácter general el 7,5 por ciento».

**Lecturas:**
- **A (primaria): 7,5 % supletorio.** Ningún precepto del DL 62/2008 aprueba un porcentaje para este
  tramo; el art. 2.19 (15 %) es una deducción propia para menores de 36 años por adquisición o
  rehabilitación de vivienda habitual, con requisito de base liquidable reducida, no el porcentaje
  del art. 78.2 LIRPF redacción 2012.
- **B: un porcentaje propio aprobado por norma no fijada en `sources/`.**

**Efecto en euros:** cada punto porcentual sobre la base de 9.040 € son **9.040 céntimos** en la
cuota diferencial de P7. Es la misma duda que la 7 de `DUDAS.md` para madrid, galicia y andalucia.

## 8. Mínimo personal y familiar: ausencia de importes propios — constancia, no lectura

El DL 62/2008 no contiene ningún precepto que apruebe importes propios del mínimo personal y
familiar; por el art. 56.3 LIRPF se aplican las cuantías estatales de los arts. 57 a 61 en el tramo
autonómico (así se declara en `parametros/cantabria.json` y en el paso
`minimo_personal_y_familiar_autonomico` de cada perfil, con la nota `regla_minimo_ccaa`). No es una
ambigüedad sino una constancia de ausencia; queda como riesgo de cobertura (misma naturaleza que la
duda 14 de `DUDAS.md`) si una norma posterior no fijada en `sources/` hubiera aprobado importes con
efectos en 2026.

## 9. Hechos declarados en la descripción que la ley remite a normas no fijadas

- **Municipios en riesgo de despoblamiento (arts. 2.11.1 a 2.11.5):** la ley remite a la orden de
  delimitación de la consejería competente, no fijada en `sources/`. Se declara en la descripción de
  P4, P6 y P7 que la vivienda está en Santander, municipio no incluido en esa delimitación; si el
  revisor dispone de la orden debe confirmarlo.
- **IPREM 2026:** véase la duda 3.
- **Texto de la Ley 5/2026:** véase la duda 1.
