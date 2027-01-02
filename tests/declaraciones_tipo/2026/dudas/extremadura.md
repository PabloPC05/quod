# Dudas y constancias — Extremadura (declaraciones tipo Renta 2026)

Comunidad: `extremadura`. Fuente citada en `fuentes.json`:
`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (Decreto Legislativo 1/2018, de 10 de
abril, texto refundido de las disposiciones legales de la Comunidad Autónoma de Extremadura
en materia de tributos cedidos por el Estado; instantánea con `last_updated` 2026-08-05),
SHA-256 `32d85e9cd1543a103b41f7a8e589a68395f148977a01e937cb000270b31eac54`. Capítulo I
(IRPF), arts. 1 a 13.

Los importes se dan en céntimos (100 céntimos = 1 €). Ninguna lectura se ha elegido en
silencio: la lectura adoptada («primaria») queda marcada en el paso correspondiente del JSON
y las alternativas están aquí cuantificadas. La revisión de **todos** los artículos del
capítulo I contra los ocho perfiles está en la sección 9.

## 0. Vigencia de la redacción aplicada (constancia)

La instantánea fijada incorpora la **Ley 2/2026, de 3 de agosto**, cuyas modificaciones del
capítulo I tienen **efectos desde 1-1-2026** (su disposición final 7), por lo que rigen en
2026 y se han aplicado: escala del art. 1 (disp. final 2.1), art. 3 (2.2), art. 3 bis
**añadido** (2.3), art. 5.1.b) (2.4), art. 6.f) (2.5), art. 7.1 (2.6), art. 8 (2.7),
art. 9.1.f) (2.8), art. 10 (2.9), art. 11 ter.2 (2.10), art. 11 quater.1.d) (2.11),
art. 11 sexies.1 (2.12), art. 11 octies.1 (2.13), art. 12 bis (2.15) y art. 13.1.g)-h)
(2.16). También se aplican las redacciones de la Ley 1/2024 (arts. 5 y 9.1.c)), la Ley
5/2022 (arts. 8.4, 9.2, 11 quater, 12), la Ley 3/2022 (arts. 11 bis, 11 ter, 12 bis), el
Decreto-ley 4/2023 (arts. 1 y 9) y la Ley 1/2025 (arts. 11 quinquies a 11 nonies), todas con
efectos anteriores a 2026. No se ha encontrado en la fuente ninguna nota «Téngase en cuenta»
con redacción de 2027 que afecte al capítulo I.

**Mínimo personal y familiar:** el capítulo I no aprueba cuantías propias (sus arts. 1 a 13
regulan escala y deducciones; el art. 14, «mínimo exento», pertenece al Impuesto sobre el
Patrimonio), por lo que el mínimo autonómico coincide con el estatal en los ocho perfiles
(art. 56.3 LIRPF); el paso `minimo_personal_y_familiar_autonomico` referencia el estatal.

**DT 18.ª (tramo autonómico):** la ley no fija porcentaje propio (revisados los arts. 8,
11 bis y 11 quater, que son deducciones de vivienda distintas), por lo que aplica el **7,5 %
supletorio** del art. 78.2.a) LIRPF en su redacción de 31-12-2012 (DUDAS.md, duda 7). P7:
base min(10.536,48 €, 9.040 €) = 9.040 € → **67.800 céntimos**.

**Límites de renta:** los arts. 3, 3 bis, 5, 6, 7, 8, 9, 10, 11 ter y 11 quater refieren sus
límites a las **bases imponibles** general y del ahorro (30.000 € individual / 55.000 €
conjunta), no a las liquidables. La exclusión de esos límites del **art. 12 bis** (residentes
en municipios de menos de 3.000 habitantes que además sean familia numerosa o ascendiente
separado con dos hijos) **no aplica en ningún perfil**: ninguno declara residencia en municipio
de menos de 3.000 habitantes (P5 ostenta el título de familia numerosa, pero sin ese hecho de
municipio los límites siguen operando).

## 1. Desviación de la cadena de la escala del art. 1 (techo de 20.200 €) — **efecto de 1 céntimo en P5; 0 en el resto**

**Texto literal (art. 1, tabla):** primer tramo 0–12.450 € al 7,75 % (cuota en 12.450 €:
964,88 €); segundo tramo 12.450–20.200 € al 9,75 % (cuota en 20.200 €: **1.720,50 €**);
tercer tramo 20.200–24.200 € al 16 % (cuota en 24.200 €: 2.360,50 €); etc.

**El artefacto:** 12.450 € × 7,75 % = 964,875 € = 96.487,50 céntimos, que la tabla muestra
redondeado a 964,88 € (96.488 cts). La cadena que el verificador comprueba redondea HALF_UP
**en cada techo de tramo**: 96.487,50 → 96.488 y, arrastrando ese redondeo, 96.488 +
975 × 775.000 / 10.000 = 172.050,50 → **172.051**, frente a los **172.050** publicados en el
techo de 20.200 €. Sin embargo, la **acumulación exacta desde los tipos** (sin redondeos
intermedios) da 96.487,50 + 75.562,50 = **172.050,00**, idéntico a lo publicado: la tabla
legal es consistente con la acumulación exacta y la desviación solo aparece al redondear por
tramo. El resto de techos cierra exacto por ambos métodos.

**Tratamiento adoptado:** se transcribe la tabla **literal** (no se altera la cuota publicada
para hacer cerrar la cadena) y se declara la desviación explícitamente en
`parametros/extremadura.json`, clave `desviaciones_cadena_admitidas`. Para que el verificador
la admita sin debilitar el control se ha hecho una **adaptación mínima e imprescindible de
`verificar.py`**: `verificar_escala` acepta ahora una lista opcional de desviaciones
declaradas ({tramo, calculada, publicada, motivo}) solo cuando coinciden exactamente con el
recálculo y con la tabla; cualquier otra disparidad sigue siendo error, y una desviación
declarada que no exista o con valores que no coinciden también lo es. Sin declaración el
comportamiento es idéntico al anterior. Justificación: la referencia debe transcribir la ley
literal y el control de cadena rechazaría la tabla legal tal cual; alterar la cuota publicada
a 172.051 falsificaría la ley. Comprobado: sin la declaración el verificador falla (exit 1,
«cuota en el techo del tramo 1 recalculada 172051 != publicada 172050»); con valores falsos
en la declaración también falla (exit 1); con la declaración correcta pasa con una NOTA
explícita.

**Efecto materializado en esta tanda:** la aplicación de la escala usa la cuota publicada de
cada tramo con el límite al tramo inferior (regla uniforme del repo, README). En las bases
liquidable de los perfiles, el método de la cuota publicada y la acumulación exacta **coinciden**
(segundo camino de cálculo: 0 diferencias). La única materialización es **P5**, cuyo mínimo
autonómico (2.020.000 cts = 20.200 €, idéntico al estatal) cae **exactamente en ese techo**:
la escala en el mínimo da 172.051 (regla adoptada) frente a 172.050 (acumulación exacta /
cuota mostrada en la tabla), por lo que la cuota íntegra autonómica de P5 es **234.815
céntimos** en lugar de 234.816 (−1 céntimo; cuota diferencial −322.238 en lugar de −322.239).
Lectura alternativa (asignar el techo al tramo superior o usar la acumulación exacta en el
mínimo): +1 céntimo en P5. No se ha elegido en silencio: queda declarada aquí y en el motivo
de `desviaciones_cadena_admitidas`.

## 2. Art. 6.b): «ambos padres» en familia monoparental (P4) — **efecto 40.000 céntimos**

**Texto literal:** «Art. 6. Los contribuyentes que por motivos de trabajo […] tengan que dejar
a sus hijos menores de hasta 14 años inclusive al cuidado de una persona empleada del hogar o
en guarderías […] podrán deducir […] el 10 % de las cantidades satisfechas en el período, con
el límite máximo de 400 euros por unidad familiar, siempre que concurran los siguientes
requisitos: […] b) Que **ambos padres** realicen una actividad por cuenta propia o ajena por la
que estén dados de alta en el régimen correspondiente de la Seguridad Social o mutualidad.».

**Lecturas (P4: madre soltera de 32 años, trabajadora todo el año; su hijo nació el
15-03-2026 y convive con ella; el otro progenitor no consta):**
- **A (primaria, adoptada): lectura extensiva o finalista.** La deducción remunera el gasto de
  cuidado que permite al contribuyente trabajar; exigir literalmente dos padres la haría
  inaplicable precisamente a las familias monoparentales, contra esa finalidad. En monoparental
  se entiende cumplido con la actividad y alta de la madre. Coherente con la duda 6 de
  DUDAS.md (Galicia), que adopta la misma lectura extensiva para su deducción de cuidado.
  Resultado: **40.000 céntimos** (el 10 % de 5.254,30 € = 525,43 € liga el tope de 400 € por
  unidad familiar).
- **B (alternativa): lectura literal.** Exige actividad y alta de ambos padres; al no
constar el otro progenitor, la deducción sería **0 €**. Efecto de B frente a A: **−40.000
  céntimos** en la cuota diferencial de P4.

## 3. Art. 6: base de la deducción en P4 (qué «cantidades satisfechas» computan) — lectura adoptada, alternativas cuantificadas

**Texto literal:** «el 10 % de las **cantidades satisfechas en el período**, con el límite
máximo de 400 euros por unidad familiar», con los requisitos c) (empleada del hogar dada de
alta en la SS) y d) (factura de guardería).

**Lectura adoptada:** computan la guardería (3.412,00 €) **más las cuotas de la empleada del
hogar a cargo de la empleadora** (1.842,30 €) = 5.254,30 €; 10 % = 525,43 € → liga el tope de
400 € por unidad familiar → **40.000 céntimos**.
**Alternativas:** (i) solo la guardería: 10 % × 3.412,00 € = 341,20 € → **34.120 céntimos**
(efecto −5.880); (ii) guardería + cuotas **totales** (2.154,44 €): 10 % = 556,64 € → también
liga el tope de 400 € → **mismo resultado (40.000)**. La lectura adoptada es la que computa lo
satisfecho por la contribuyente en ambos frentes de cuidado declarados; como el tope liga en
las lecturas (i) no y (ii) sí, el resultado solo es sensible a la alternativa (i).

## 4. Art. 10: «edad escolar obligatoria» y prorrateo en P3 — lectura adoptada, alternativa cuantificada

**Texto literal:** «Los contribuyentes que tengan a su cargo hijos o descendientes **en edad
escolar obligatoria** podrán deducir 30 euros […] por la compra de material escolar […]. Se
podrá aplicar la deducción por cada hijo o descendiente por los que tengan derecho al mínimo
por descendientes […]. Solo tendrán derecho a practicar la deducción los padres o ascendientes
que **convivan** con sus hijos o descendientes escolarizados. Cuando un hijo o descendiente
conviva con ambos padres o ascendientes el importe de la deducción se **prorrateará por partes
iguales** en la declaración de cada uno de ellos, **en el caso de que optaran por tributación
individual**.».

**Lectura adoptada:** la educación obligatoria en 2026 comprende primaria y ESO (6 a 16 años);
la educación infantil (0-6) no es obligatoria. P3 declara que el hijo de 8 años cursa
**primaria** (computa) y el de 5 años **educación infantil** (no computa): 1 hijo × 30 €.
Prorrateo: en las individuales, al convivir con ambos padres, 50 % cada una → **1.500
céntimos** por declaración; en la conjunta no hay prorrateo (el texto lo limita a la
tributación individual) → **3.000 céntimos**. Los límites de bases imponibles se cumplen en
las tres modalidades (26.627,83 € y 6.459,37 € ≤ 30.000 €; 38.410,51 € ≤ 55.000 €).
**Alternativa** (computar también al hijo de 5 años por estar escolarizado): 2 hijos → 3.000
céntimos en cada individual y 6.000 en la conjunta (efecto +1.500 / +1.500 / +3.000). No se ha
localizado criterio administrativo que defina «edad escolar obligatoria» a estos efectos.

**Constancia (art. 12.2) materializada en P3 individual_b:** la cuota íntegra autonómica de esa
declaración es 0 (base liquidable de 6.459,37 € inferior al mínimo de 8.100 €), por lo que la
cuota líquida autonómica queda en 0 por el art. 12.2 («la parte autonómica de la cuota líquida
no podrá ser negativa») y la deducción de 1.500 céntimos **no llega a minorar la cuota
diferencial** en esa declaración (su CD es −89.012 céntimos, idéntico al de las otras
comunidades). En individual_a y en la conjunta la deducción sí minora la cuota.

## 5. Art. 9.1: requisitos declarados como hechos en P6 (ITP/AJD, 75 km, municipio) — **efecto 100.000 céntimos**

**Texto literal (art. 9.1):** deducción del 30 % del alquiler de la vivienda habitual con
límite de 1.000 € anuales, con requisitos entre otros: «c) Que se haya satisfecho por el
arrendamiento […] el Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados,
o, en su caso, **se justifique la exención** de dicho impuesto»; «e) Que ni el contribuyente ni
ninguno de los miembros de su unidad familiar sean titulares […] de otra vivienda situada a
menos de **75 kilómetros** de la vivienda arrendada»; «f) Que la suma de las bases imponibles
general y del ahorro no sea superior a 30.000 euros en tributación individual […]». Apartado 2:
límite de **1.500 €** en el **medio rural** (municipios de menos de 3.000 habitantes).

**Hechos añadidos y declarados en la descripción de P6** (el perfil estatal solo fijaba «otra
vivienda a menos de 50 km», suficiente para Galicia pero no para el art. 9.1.e) extremeño):
exención del ITP/AJD justificada; ni la contribuyente ni su unidad familiar son titulares de
otra vivienda a **menos de 75 km**; vivienda en municipio de **más de 3.000 habitantes** (no
medio rural). Con ellos se aplican todos los requisitos y resulta **100.000 céntimos**
(30 % × 8.400 € = 2.520 € → liga el tope de 1.000 €) en las declaraciones de los criterios A y B.
**Efectos de las alternativas:** sin el hecho del ITP/AJD o sin el de los 75 km, la deducción
sería 0 (−100.000 céntimos); si la vivienda estuviera en medio rural, el tope sería de 1.500 €
y el resultado **150.000 céntimos** (+50.000). La distancia de 50 km del perfil estatal no
acredita por sí sola el requisito de 75 km, por lo que el hecho se ha declarado expresamente.

## 6. Art. 3 bis: ventana temporal (P3 descartada; P4 aplicada) — constancia, efecto 0 € en P3

**Texto literal:** «Art. 3 bis.1. Por cada hijo nacido o adoptado **en el período impositivo**,
los contribuyentes podrán deducir de la cuota íntegra autonómica **de dicho año y de los dos
siguientes**: a) 500 euros por el primer hijo. b) 1.000 euros por el segundo. c) 1.200 euros
por el tercero y siguientes.» (añadido por la disp. final 2.3 de la Ley 2/2026, efectos
1-1-2026).

A diferencia del art. 612-1 catalán (sin cláusula temporal expresa), aquí la ventana está
fijada por la ley. **P3:** hijos de 8 y 5 años a devengo (nacidos en 2018 y 2021) → ventanas
2018-2020 y 2021-2023 → 2026 fuera **bajo cualquier lectura** → 0 € (paso documentado). **P4:**
hijo nacido el 15-03-2026 → aplica en 2026 (año del nacimiento) con 500 € por ser el primer
hijo → **50.000 céntimos**, con el límite de bases imponibles cumplido (22.638,47 € ≤ 30.000 €)
y sin prorrateo (el otro progenitor no consta). La deducción es compatible con la del art. 3
(parto o adopción múltiple), que no concurre en ningún perfil.

## 7. Arts. 8, 11 bis y 11 quater frente a P7 (vivienda) — constancias, efecto 0 €

- **Art. 8** (6 % por adquisición de vivienda protegida para menores de 36 años; 10 % en
  municipios < 3.000 habitantes; víctimas del terrorismo sin límite de edad): P7 tiene 47 años,
  adquirió en 2011 (no en el período), no consta vivienda protegida ni municipio < 3.000
  habitantes y su base imponible (36.559,44 €) supera 30.000 € → 0 € (paso documentado).
- **Art. 11 bis** (10 % por adquisición/rehabilitación de vivienda habitual en zonas rurales):
  exige municipio < 3.000 habitantes **y** que la adquisición se haya producido desde la entrada
  en vigor de la Ley 3/2022 (hechos imponibles desde 1-1-2022); P7 adquirió en **2011** → 0 €
  (paso documentado). Base máxima de 9.040 € por ejercicio: no llega a aplicar.
- **Art. 11 quater** (25 % de los intereses con base máxima de 1.000 € para menores de 36
  años): P7 tiene 47 años y base imponible de 36.559,44 € > 30.000 € → 0 € (paso documentado).
- **Art. 12.1:** los arts. 8 y 11 quater no pueden simultanearse con el 11 bis (constancia; en
  P7 ninguno aplica). **Art. 12.2:** cuota líquida autonómica no negativa, garantizada por el
  max(0, …) de la cadena (véanse también las secciones 1 y 4).

## 8. Art. 2 (trabajo dependiente) frente a P2 — descartada, efecto si cupiera 7.500 céntimos

**Texto literal:** «Los contribuyentes que perciban rendimientos del trabajo cuyo importe
íntegro no supere la cantidad de **12.000 euros** anuales tendrán derecho a una deducción de
**75 euros** sobre la cuota íntegra autonómica, siempre que la suma del resto de los
rendimientos netos, ganancias y pérdidas patrimoniales e imputaciones de renta no exceda de
**300 euros**.».

P2 percibe 18.500,00 € íntegros del trabajo (dos pagadores) > 12.000 € → **0 €** (paso
documentado con el recálculo mecánico de la condición). El segundo requisito se cumpliría (sin
otras rentas: 0 € ≤ 300 €). Efecto si cupiera: **7.500 céntimos**. El art. 7 (viudos, 100/200 €)
es incompatible con el art. 2 y tampoco concurre en ningún perfil (P8 es divorciada, no viuda).
En el resto de perfiles el art. 2 tampoco aplica por superar ampliamente los 12.000 € de
rendimientos íntegros del trabajo (tabla de la sección 9).

## 9. Revisión de TODOS los artículos del capítulo I contra los ocho perfiles

Códigos: **A** = aplicada (importe en céntimos en el JSON); **D** = descartada y documentada
con paso propio en el JSON; **—** = no roce, con el motivo en la leyenda. Perfiles: P1 soltera
38 s/hijos (RIT 32.456,78 €); P2 soltera 34 s/hijos, dos pagadores (RIT 18.500 €); P3 matrimonio,
hijos 8 y 5, ambos trabajan; P4 madre soltera 32, hijo nacido 15-03-2026, guardería y cuidadora;
P5 madre divorciada 40, tres hijos (12/9/7), título de familia numerosa general, padre
conviviente de 78 años con discapacidad del 45 %; P6 soltera 29 en alquiler; P7 soltera 47,
vivienda adquirida en 2011 con hipoteca (DT 18.ª); P8 divorciada 52, plan de pensiones,
donativo de 400 €, anualidades a hijos de 17 y 20 que viven con su madre.

| Artículo (capítulo I, DL 1/2018) | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
|---|---|---|---|---|---|---|---|---|
| 1. Escala autonómica | A | A | A | A | A | A | A | A |
| 2. Trabajo dependiente (75 €) | — | D | — | — | — | — | — | — |
| 3. Parto o adopción múltiple (300 €) | — | — | — | — | — | — | — | — |
| 3 bis. Nacimiento/adopción (500/1.000/1.200 €) | — | — | D | A 50.000 | — | — | — | — |
| 4. Acogimiento de menores (250/125 €) | — | — | — | — | — | — | — | — |
| 5. Cuidado de familiares con discapacidad ≥ 65 % (150/220 €) | — | — | — | — | D | — | — | — |
| 6. Cuidado de hijos ≤ 14 años (10 %, tope 400 €) | — | — | D | A 40.000 | D | — | — | — |
| 7. Viudos (100/200 €) | — | — | — | — | — | — | — | — |
| 8. Adquisición vivienda jóvenes < 36 / víctimas terrorismo | — | — | — | — | — | — | D | — |
| 9. Arrendamiento vivienda habitual (30 %, tope 1.000/1.500 €) | — | — | — | — | — | A 100.000 | — | — |
| 9 bis. Arrendadores de viviendas vacías | — | — | — | — | — | — | — | — |
| 9 ter. Rehabilitación rural para alquiler (15 %) | — | — | — | — | — | — | — | — |
| 9 quater. Censo de núcleos de población | — | — | — | — | — | — | — | — |
| 10. Material escolar (30 €/hijo) | — | — | A 1.500/1.500/3.000 | — | D | — | — | D |
| 11. Inversión en acciones/participaciones (20 %, tope 4.000 €) | — | — | — | — | — | — | — | — |
| 11 bis. Vivienda habitual en zonas rurales (10 %) | — | — | — | — | — | — | D | — |
| 11 ter. Residencia en municipio < 3.000 habitantes (15 % CI) | — | — | — | — | — | — | — | — |
| 11 quater. Intereses de financiación para jóvenes (25 %, base 1.000 €) | — | — | — | — | — | — | D | — |
| 11 quinquies. Donativos culturales/artísticos/deportistas (20 %, tope 500 €) | — | — | — | — | — | — | — | D |
| 11 sexies. Traslado de residencia a Extremadura (50/75 % CI) | — | — | — | — | — | — | — | — |
| 11 septies. Ayudas públicas por ELA | — | — | — | — | — | — | — | — |
| 11 octies. Enfermos de ELA y familiares (4.000 €) | — | — | — | — | — | — | — | — |
| 11 nonies. Gastos veterinarios (30 %, tope 100/200 €) | — | — | — | — | — | — | — | — |
| 12. Incompatibilidades y cuota líquida no negativa | constancia (secciones 1, 4 y 7) | | | | | | | |
| 12 bis. Exclusión de límites de renta (municipios < 3.000) | — | — | — | — | — | — | — | — |
| 13. Aplicación y definiciones | constancia (definiciones aplicadas: familia numerosa = Ley 40/2003, vivienda habitual = normativa IRPF, etc.) | | | | | | | |
| DT 18.ª (tramo autonómico) | — | — | — | — | — | — | A 67.800 | — |

**Leyenda de los «—» (motivo por artículo):**
- **2:** en P1 y P3-P8 los rendimientos íntegros del trabajo superan ampliamente los 12.000 €
  (P1: 32.456,78 €; P3: 30.612,34 € y 16.234,56 €; P4: 26.345,67 €; P5: 38.456,78 €; P6:
  25.312,34 €; P7: 41.234,56 €; P8: 45.678,90 €). En P2 véase la sección 8.
- **3:** ningún perfil declara parto o adopción múltiple (los hijos de P3 nacieron en años
  distintos; P4 tiene un solo hijo).
- **3 bis:** P1/P2/P6/P7 sin hijos; P5 sin nacimiento ni adopción en 2024-2026 (hijos de 12, 9
  y 7 años: nacimientos de 2014/2017/2019, ventanas ya cerradas); P8 sin nacimiento y sin
  mínimo por descendientes. P3 y P4: sección 6.
- **4:** ningún perfil declara acogimiento familiar de menores.
- **5:** solo P5 declara un familiar con discapacidad (el abuelo, 45 % < 65 % exigido); el
  resto de perfiles no declara ascendientes o descendientes con discapacidad ≥ 65 %, ni
  incapacitación judicial ni curatela. P5: paso documentado.
- **6:** P1/P2/P6/P7/P8 sin hijos de hasta 14 años a cargo con gastos de cuidado (P8: hijos de
  17 y 20 años, fuera del límite de 14, sin mínimo y sin convivencia); P3 y P5: pasos
  documentados; P4: sección 2 y 3.
- **7:** ningún perfil es viudo (P8 es divorciada).
- **8:** P6 (29 años) y P2 (34) están dentro del límite de edad pero no constan cantidades
  satisfechas por adquisición de vivienda (P6 vive de alquiler); P1/P3/P4/P5/P8 sin adquisición
  en el período; P7: paso documentado (sección 7).
- **9:** P7 es propietaria ocupante (no arrendataria); P1/P2/P3/P4/P5/P8 no declaran
  arrendamiento de vivienda habitual. P6: sección 5.
- **9 bis y 9 ter:** ningún perfil es arrendador de viviendas vacías ni realiza rehabilitaciones
  de viviendas rurales destinarlas al alquiler.
- **9 quater:** precepto de censo (sin deducción propia).
- **10:** P1/P2/P6/P7 sin hijos en edad escolar obligatoria; P4 tiene un hijo de 0 años (no
  escolarizado). P3: sección 4; P5 y P8: pasos documentados.
- **11:** ningún perfil declara inversión en acciones o participaciones sociales.
- **11 bis:** solo P7 tiene vivienda habitual en propiedad; no consta municipio < 3.000
  habitantes ni adquisición desde la Ley 3/2022 (sección 7). El resto de perfiles no declara
  adquisición o rehabilitación de vivienda habitual.
- **11 ter:** ningún perfil declara residencia habitual en municipio o entidad local menor de
  menos de 3.000 habitantes (requisito previo del 15 % de la cuota íntegra autonómica); en los
  perfiles con base imponible dentro del límite (P1, P2, P3, P4, P6) el único requisito que
  fallaría es el del municipio. Por uniformidad con el criterio aplicado en las otras
  comunidades (objeto ausente → tabla, sin inventar hechos de municipio), no se ha añadido
  ningún paso ni hecho al respecto.
- **11 quater:** solo P7 tiene préstamo hipotecario vigente; no cumple la edad ni la renta
  (sección 7). P6 no tiene préstamo (vive de alquiler); el resto de perfiles tampoco declara
  préstamo hipotecario.
- **11 quinquies:** solo P8 declara donativos (400 €); la entidad no concurre en los supuestos
  del artículo (sección 9, paso documentado; efecto si cupiera 8.000 céntimos). El resto de
  perfiles no declara donativos.
- **11 sexies:** todos los perfiles declaran residencia **todo el año** en la comunidad, sin
  traslado a Extremadura en 2024-2026.
- **11 septies, 11 octies, 11 nonies:** ningún perfil declara ayudas por ELA, diagnóstico de
  esclerosis lateral amiotrófica (propia o de familiares) ni gastos veterinarios por animales
  de compañía o perros de asistencia.
- **12 bis:** ningún perfil declara residencia en municipio de menos de 3.000 habitantes (P5 es
  familia numerosa pero sin ese hecho de municipio); por tanto la exclusión de límites no opera
  y los límites de renta de los arts. 3, 5, 6, 7, 8, 9, 10, 11 ter y 11 quater se aplican con
  normalidad (sección 0).
- **DT 18.ª:** solo P7 tiene derecho a la deducción por inversión en vivienda habitual
  (adquisición en 2011, anterior a 2013); aplica el 7,5 % supletorio por no haber porcentaje
  propio (sección 0).

## 10. Lo no comprobado

- **Manual práctico de la AEAT y manual/autoliquidación de la Junta de Extremadura:** no se han
  podido localizar con las herramientas disponibles en esta sesión; todos los importes salen del
  texto de la ley fijado en `sources/` (origen `boe_statutory_reference`).
- **Criterios administrativos no contrastados:** definición de «edad escolar obligatoria» a
  efectos del art. 10 (sección 4), lectura del «ambos padres» del art. 6.b) en monoparental
  (sección 2), concepto de medio rural y censo de núcleos de población diferenciados (art. 9
  quater), calificación de vivienda protegida (art. 8 y art. 13.1.g)), justification de la
  exención del ITP/AJD (art. 9.1.c)) y comunicación CNAE de las entidades donatarias
  (art. 11 quinquies.6).
- **Normas posteriores a la instantánea:** la fuente fijada tiene `last_updated` 2026-08-05; no
  se ha podido contrastar si existe reforma con efectos en 2026 publicada después de esa fecha.
- **IPREM 2026:** no se ha fijado en `sources/` el valor del IPREM de 2026, relevante solo para
  el requisito c) del art. 5.1 (renta del discapacitado ≤ doble IPREM), no determinante en P5
  porque la deducción ya falla por el grado de discapacidad y por el límite de renta.
- **Adaptación de `verificar.py`:** la clave `desviaciones_cadena_admitidas` no está documentada
  en el README (no se ha editado por trabajar otras comunidades en paralelo); queda documentada
  aquí (sección 1) y en el docstring de `verificar_escala`.
