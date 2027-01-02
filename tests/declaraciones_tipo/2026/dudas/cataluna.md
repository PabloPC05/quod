# Dudas y constancias — Cataluña (declaraciones tipo Renta 2026)

Comunidad: `cataluna`. Fuente citada en `fuentes.json`: instantánea `pre2027` del
Decreto Legislativo 1/2024, de 12 de marzo (libro sexto del Código tributario de
Catalunya), `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md`.

Los importes se dan en céntimos (100 céntimos = 1 €). Ninguna lectura se ha elegido
en silencio: la lectura adoptada («primaria») queda marcada en el paso correspondiente
del JSON y las alternativas están aquí cuantificadas.

## 0. Elección de la instantánea de la fuente (constancia, efecto 0 €)

El fichero principal de la carpeta (`BOE-A-2024-6951.md`, `last_updated` 2027-02-01)
aplica en el cuerpo la derogación del **art. 684-2** con efectos de 1 de febrero de 2027
(Ley 11/2026, de 9 de julio), por lo que ese artículo aparece como derogado. El art. 684-2
regula la obligación de suministro de datos de Loteries de Catalunya respecto a cartones de
bingo: es ajeno al IRPF. Se ha verificado por `diff` que el **título I de IRPF (arts. 611-1 a
613-1) es idéntico en el fichero principal y en la instantánea pre2027** (coincide con la
razón del MANIFEST, entrada `CCAA_CATALUNA_PRE2027_A`). Se cita la instantánea `pre2027`
conforme al encargo y al MANIFEST. Efecto en euros: 0 (los preceptos de IRPF usados son
idénticos en ambas versiones).

Asimismo, la Ley 11/2026 añade los arts. 612-13 (talidomida), 612-14 (forestal) y 612-15
(enfermedad celiaca). El art. 612-15 trae nota «Téngase en cuenta»: entra en vigor solo si el
Gobierno no ha aprobado a 31-12-2026 el sistema específico de ayudas por enfermedad celiaca.
Ninguno de los ocho perfiles percibe ayudas de talidomida, es titular de terrenos forestales
ni tiene enfermedad celiaca diagnosticada, por lo que **efecto 0 €** y no se transcriben
parámetros de estos preceptos.

## 1. Ámbito temporal de la deducción por nacimiento del art. 612-1 — efecto 0 € en los perfiles

**Texto literal (art. 612-1.1, instantánea pre2027):** «Los contribuyentes pueden aplicarse una
deducción por nacimiento o adopción de un hijo o de una hija, en los siguientes términos:
a) En la declaración conjunta de los progenitores, la deducción es de 300 euros. b) En la
declaración individual, la deducción de cada uno de los progenitores es de 150 euros. c) En la
declaración del progenitor o progenitora de una familia monoparental, la deducción es de
300 euros.». El precepto **no fija expresamente** el período impositivo de aplicación (a
diferencia de la Ley 13/1997 valenciana y del texto refundido extremeño, que la extienden
expresamente al período del nacimiento y a los dos siguientes).

**Lecturas:**
- **A (primaria): período impositivo del nacimiento o adopción.** Es la lectura literal de una
  deducción «por nacimiento» y la aplicada por la Agencia Tributaria de Cataluña.
- **B: período del nacimiento y los dos siguientes** (por analogía con otras comunidades).

**Efecto en euros: 0 € en los perfiles de esta tanda.** P3 declara hijos nacidos el 14-03-2018
y el 02-07-2021: bajo la lectura A la deducción no aplica en 2026, y bajo la B tampoco
(ventanas 2018-2020 y 2021-2023). P4 declara un hijo nacido el 15-03-2026: aplica en 2026 bajo
cualquier lectura. El paso `cat_612_1_nacimiento_descartada` de P3 documenta el descarte.

## 2. Concepto de «familia monoparental» en el art. 612-1.1.c) (P4) — efecto 15.000 céntimos

**Texto literal:** «c) En la declaración del progenitor o progenitora de una familia
monoparental, la deducción es de 300 euros.» El libro sexto **no define** familia monoparental
(a diferencia de la Ley 13/1997 valenciana, que remite al Decreto 19/2018 del Consell).

**Lecturas (P4: madre soltera, hijo nacido el 15-03-2026 conviviente, el otro progenitor no
consta):**
- **A (primaria): lectura finalista** — familia formada por uno o más hijos que conviven con un
  solo progenitor. P4 cumple: deducción de **300 € (30.000 céntimos)**, aplicada en el paso
  `cat_612_1_monoparental`.
- **B: lectura estricta** — al no existir definición legal en la norma, no puede acreditarse la
  condición y aplicaría la letra b) (deducción individual de cada progenitor): **150 €**.

**Efecto en euros:** la lectura B minoraría la deducción en **15.000 céntimos** (de 30.000 a
15.000) en la cuota diferencial de P4-Cataluña. Lectura adoptada: A, marcada en los
`requisitos` del paso (`familia_monoparental`).

## 3. Deducción del art. 612-10 en P2: la diferencia de cuotas íntegras es cero (constancia, efecto 0 €)

**Texto literal (art. 612-10.1):** «Los contribuyentes que, como consecuencia de tener más de
un pagador de rendimientos del trabajo, resulten obligados a presentar la declaración […]
se pueden aplicar una deducción por el importe que resulte de restar de la cuota íntegra
autonómica la cuota íntegra estatal, siempre que la diferencia sea positiva.»

P2 cumple el supuesto de hecho (obligado por el art. 96.3.a) LIRPF: RIT 18.500,00 € > 15.876 €
y segundo pagador 1.700,00 € > 1.500 €; no acogido al art. 89.A) RIRPF). Pero con los hechos de
P2 la base liquidable general (12.300,56 €) cae en el **primer tramo de ambas escalas** (estatal:
hasta 12.450 € al 9,5 %; catalana: hasta 12.500 € al 9,5 %) y el mínimo personal es el mismo
(5.550 €), por lo que **cuota íntegra autonómica = cuota íntegra estatal = 64.130 céntimos** y la
diferencia no es positiva: **deducción 0 €**. No es una ambigüedad jurídica, sino el resultado
aritmético de la ley con estos hechos; queda documentado en el paso `cat_612_10_mas_de_un_pagador`
con el requisito aritmético `diferencia_positiva` (cumplido: false). Efecto de una lectura
alternativa (por ejemplo, comparar solo las cuotas del tramo general sin el mínimo): no se ha
adoptado ninguna; la ley dice «cuota íntegra», que es la magnitud de los arts. 62 y 73 LIRPF.

## 4. Mínimo autonómico coincidente con el estatal (constancia de lectura, efecto 0 €)

**Texto literal (art. 611-2):** «El importe del mínimo personal del contribuyente es, con
carácter general, de 5.550 euros anuales.» El libro sexto **no aprueba cuantías propias** para
el mínimo por descendientes, ascendientes o discapacidad. Conforme al art. 56.3 LIRPF, el mínimo
se incrementa o disminuye solo «en los importes que […] hayan sido aprobados por la Comunidad
Autónoma», por lo que las partidas no aprobadas aplican con las **cuantías estatales** de los
arts. 57 a 60 LIRPF. Como además la cuantía aprobada del mínimo personal (5.550 €) es idéntica a
la estatal (art. 57.1 LIRPF), el **mínimo autonómico coincide con el estatal en los ocho
perfiles**; así se declara en el paso `minimo_personal_y_familiar_autonomico` (cuyo árbol
referencia el paso estatal). No se ha identificado lectura alternativa plausible; se deja
constancia expresa para que el motor no deduzca en silencio una minoración inexistente.

## 5. Revisión de TODAS las deducciones autonómicas frente a cada perfil

Textos en la instantánea pre2027 citada. «Roza» = el perfil toca la materia de la deducción
(familia, alquiler, vivienda, discapacidad, guardería, donativos, multipagador); las descartadas
constan con su motivo en el paso del JSON cuando el perfil las roza y en esta tabla en todo caso.

| Precepto | Materia | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
|---|---|---|---|---|---|---|---|---|---|
| 612-1 nacimiento/adopción/acogimiento | familia | no roza | no roza | **roza: descartada** (hijos nacidos 2018/2021; duda 1) | **aplicada** 30.000 (monoparental; duda 2) | no roza (hijos nacidos años atrás) | no roza | no roza | no roza |
| 612-2 viudedad | familia | no roza (soltero) | no roza | no roza | no roza (soltera, no viuda) | no roza (divorciada) | no roza | no roza | no roza (divorciada) |
| 612-3 alquiler vivienda habitual | alquiler | no roza (no arrienda) | no roza | no roza | no roza | **roza: descartada** (no arrienda vivienda; el apartado 2 exige alquiler y FN/mp) | **aplicada** 50.000 (apartado 1: 29 años, BI−mínimo 16.326,54 € ≤ 30.000 €) | no roza (no arrienda; es propietario) | no roza |
| 612-4 rehabilitación vivienda | vivienda | no roza | no roza | no roza | no roza | no roza | no roza | **roza: descartada** (no constan cantidades de rehabilitación) | no roza |
| 612-5 intereses préstamos máster/doctorado | estudios | no roza | no roza | no roza | no roza | no roza | no roza | no roza | no roza |
| 612-6 donativos lengua catalana/occitana | donativos | no roza | no roza | no roza | no roza | no roza | no roza | no roza | **roza: descartada** (entidad no censada) |
| 612-7 donativos investigación | donativos | no roza | no roza | no roza | no roza | no roza | no roza | no roza | **roza: descartada** (no es universidad/centro de investigación catalán) |
| 612-8 donativos medio ambiente | donativos | no roza | no roza | no roza | no roza | no roza | no roza | no roza | **roza: descartada** (no figura en el censo ambiental) |
| 612-9 ángel inversor | inversión | no roza | no roza | no roza | no roza | no roza | no roza | no roza | no roza (no inversionista) |
| 612-10 más de un pagador | multipagador | no roza (un pagador) | **roza: aplicada con resultado 0** (diferencia de cuotas = 0; constancia 3) | no roza (un pagador cada cónyuge; la conjunta acumula pero no es «más de un pagador» del contribuyente) | no roza | no roza | no roza | no roza | no roza |
| 612-11 alquiler víctimas violencia machista | alquiler | no roza | no roza | no roza | no roza | no roza | no roza (no consta la condición) | no roza | no roza |
| 612-12 cooperativas agrarias/vivienda | inversión | no roza | no roza | no roza | no roza | no roza | no roza | no roza | no roza |
| 612-13 talidomida | ayudas públicas | no roza | no roza | no roza | no roza | no roza | no roza | no roza | no roza |
| 612-14 inversiones forestales | medio ambiente | no roza | no roza | no roza | no roza | no roza | no roza | no roza | no roza |
| 612-15 enfermedad celiaca | salud | no roza | no roza | no roza | no roza | no roza | no roza | no roza | no roza (además, entrada en vigor condicionada; constancia 0) |
| 613-1 DT 18.ª tramo autonómico | vivienda | no roza | no roza | no roza | no roza | no roza | no roza (no tiene derecho a DT 18.ª) | **aplicada** 67.800 (7,5 % general del art. 613-1.1.a); el 9 % del apartado 2 no aplica (47 años, sin hijos, sin paro, sin discapacidad; y BI−mínimo 31.009,44 € > 30.000 €) | no roza |

Notas de la tabla:
- P3-conjunta y el art. 612-10: la tributación conjunta acumula rentas de dos pagadores, pero el
  precepto se refiere a contribuyentes obligados «como consecuencia de tener más de un pagador»;
  en la conjunta cada cónyuge tiene un único pagador y la obligación de declarar de la unidad no
  deriva del número de pagadores (RIT conjunto 46.846,90 € > 22.000 € con la regla general del
  art. 96.2). No se ha identificado lectura alternativa que la hiciera aplicable; queda como
  constancia.
- Guardería y empleada del hogar (P4): Cataluña **no regula** deducción autonómica por estos
  conceptos (revisados los arts. 612-1 a 612-15); consta en la nota del paso
  `cat_612_1_monoparental`. Esos gastos solo dan lugar a las deducciones estatales de los arts. 81
  y 81 bis LIRPF, ya recogidas en los pasos estatales.
- Discapacidad (P5): las deducciones catalanas por discapacidad (612-3.1.a), 613-1.2.c)) exigen
  grado **igual o superior al 65 %**; el ascendiente conviviente de P5 tiene el 45 %. Constan en el
  paso `cat_familia_discapacidad_revisadas`.

## 6. Lo que no se ha podido comprobar

- El Manual práctico de Renta de la AEAT (2025 o 2026) y el manual de deducciones autonómicas de
  la ATC no se han podido contrastar con las herramientas disponibles en esta sesión; ninguna
  cifra de esta comunidad se apoya en ellos (igual que en la tanda de Madrid/Galicia/Andalucía,
  ver `DUDAS.md`).
- No consta en `sources/` ninguna norma catalana posterior a la instantánea pre2027
  (`last_updated` 2026-07-14) con efectos en 2026 para los preceptos de IRPF usados; el fichero
  principal (`last_updated` 2027-02-01) solo añade la derogación 2027 del art. 684-2 (ajeno al
  IRPF) y las adiciones de la Ley 11/2026 ya presentes en la instantánea. Riesgo de cobertura
  análogo a la duda 14 de `DUDAS.md`: normas autonómicas posteriores no fijadas en `sources/`
  no constan.
- La condición de familia monoparental a efectos del art. 612-1.1.c) no tiene definición en la
  norma fijada ni se ha podido contrastar con criterio administrativo de la ATC (duda 2).
