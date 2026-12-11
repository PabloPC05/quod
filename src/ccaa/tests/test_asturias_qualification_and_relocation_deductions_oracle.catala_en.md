> Using Asturias_qualification_and_relocation_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AS-13 Gastos de formación de trabajos cualificados y traslado del domicilio fiscal por motivos laborales (arts. 14 septies y 14 octies)

Oracle ciego del ticket `W2-AS-13` (arts. 14 septies y 14 octies del texto refundido de las
disposiciones legales del Principado de Asturias en materia de tributos cedidos, aprobado por
Decreto Legislativo 1/1999, de 26 de febrero). Los valores esperados de este fichero están
deducidos **a mano** del texto fijado, con la aritmética escrita junto a cada caso, y no proceden
de ninguna ejecución del módulo (`AGENTS.md` §5.2). Texto fijado:
`sources/ccaa/2026/asturias/BOE-A-2015-945.md` (BOE-A-2015-945, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), artículos 14 septies (líneas 561–613) y 14 octies
(líneas 615–647). La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/asturias.json`, con huella
`cac4c6df18742139a4095daaec1f8209975db0a841e9d17953b08745de8d5bed`.

## 0. El texto que fija las dos deducciones

### Artículo 14 septies

###### Artículo 14 septies. Deducción por gastos de formación en que hayan incurrido los contribuyentes que desarrollen trabajos especialmente cualificados, relacionados directa y principalmente con actividades de investigación y desarrollo, científicas o de carácter técnico.

1\. Los contribuyentes que hayan incurrido en gastos de formación para el desarrollo de trabajos especialmente cualificados, relacionados directa y principalmente con actividades de investigación y desarrollo, científicas o de carácter técnico, podrán practicar en la cuota íntegra autonómica una deducción por el importe de los gastos de formación satisfechos, con el límite máximo de 2.000 euros, siempre que se cumplan las siguientes condiciones:

a) Que no hayan transcurrido más de tres años desde que el contribuyente finalizase su formación académica.

b) Que el contribuyente tenga su residencia habitual en el Principado de Asturias y la misma se mantenga durante al menos tres años.

c) Que, si la actividad se desarrolla por cuenta ajena, exista un contrato de trabajo. Si la actividad se desarrolla por cuenta propia, el contribuyente deberá figurar de alta en el régimen especial de la Seguridad Social o en la mutualidad de previsión social correspondiente.

2\. Esta deducción se aplicará una sola vez, por todos los gastos en que hayan incurrido los contribuyentes durante la formación, en el período impositivo en el que se produzca la incorporación al mercado laboral, entendiendo por tal, para el supuesto de inicio de actividades por cuenta ajena, la fecha de firma del contrato de trabajo y, para el inicio de actividades por cuenta propia, la fecha del alta en el régimen especial de la Seguridad Social o en la mutualidad de previsión social correspondiente. En este último supuesto, la situación de alta habrá de mantenerse durante un período mínimo de un año, salvo fallecimiento dentro de dicho período.

3\. A los efectos de la presente deducción, tendrán la consideración de trabajos especialmente cualificados aquellos realizados por personas trabajadoras con una categoría profesional comprendida en el Grupo de Cotización 1 del Régimen General de la Seguridad Social, conforme a lo dispuesto por la normativa vigente al efecto, relacionados, directa y principalmente, con las siguientes actividades:

a) Actividades de investigación y desarrollo, comprendiendo:

1.º La “investigación básica” o la indagación original y planificada que persiga descubrir nuevos conocimientos y una superior comprensión en el ámbito científico o tecnológico, desvinculada de fines comerciales o industriales.

2.º La “investigación aplicada” o la indagación original y planificada que persiga la obtención de nuevos conocimientos con el propósito de que los mismos puedan ser utilizados en el desarrollo de nuevos productos, procesos o servicios, o en la mejora significativa de los ya existentes.

3.º El “desarrollo experimental” o la materialización de los resultados de la investigación aplicada en un plan, esquema o diseño de nuevos productos, procesos o servicios, o su mejora significativa, así como la creación de prototipos no comercializables y los proyectos de demostración inicial o proyectos piloto, siempre que los mismos no puedan convertirse o utilizarse para aplicaciones industriales o para su explotación comercial.

4.º La concepción de “software” avanzado, entendiendo como tal el que suponga la implementación de soluciones innovadoras. No se incluyen a estos efectos las actividades habituales o rutinarias relacionadas con el “software”. En cualquier caso, este supuesto deberá contar con informe favorable por parte de los órganos de la Administración del Principado de Asturias con competencias en este ámbito.

b) Actividades científicas y de carácter técnico, comprendiendo:

1.º La “innovación tecnológica” entendida como aquella actividad cuyo resultado sea un avance tecnológico en la obtención de nuevos productos o procesos de producción o mejoras sustanciales de los ya existentes. Se considerarán nuevos aquellos productos o procesos cuyas características o aplicaciones, desde el punto de vista tecnológico, difieran sustancialmente de las existentes con anterioridad. Esta actividad incluirá la materialización de los nuevos productos o procesos en un plan, esquema o diseño, así como la elaboración de estudios de viabilidad y la creación de prototipos y los proyectos de demostración inicial o proyectos piloto, incluso los que puedan convertirse o utilizarse para aplicaciones industriales o para su explotación comercial. También se incluyen las actividades de diagnóstico tecnológico tendentes a la identificación, la definición y la orientación de soluciones tecnológicas avanzadas.

2.º Las actividades relacionadas con proyectos dentro del ámbito del desarrollo sostenible y de la protección y mejora medioambiental que tengan como objeto:

La minimización, reutilización y valoración de residuos.

La movilidad y el transporte sostenible.

La regeneración medioambiental de espacios naturales consecuencia de la ejecución de medidas compensatorias o de otro tipo de actuaciones voluntarias.

La minimización del consumo de agua y su depuración.

El empleo de energías renovables y eficiencia energética.

3.º Las actividades que se presten para entidades que se consideren “empresas innovadoras” por cumplir los requisitos establecidos en la normativa comunitaria.

4.º Las actividades que se presten a entidades que cumplan con la finalidad de promoción empresarial y reforzamiento de la actividad productiva. Se entenderá que cumplen dicha finalidad las empresas que implementen proyectos empresariales relevantes que supongan el desarrollo de nuevas actividades, productos o mercados, la ampliación o consolidación de otros existentes o la creación de empleos estables. A estos efectos, la entidad para la que preste servicios la persona trabajadora deberá justificar el cumplimiento de la finalidad de promoción empresarial y reforzamiento de la actividad productiva resultante de su actividad.

5.º Las actividades que se presten para entidades que se encuentren en la etapa inicial de desarrollo de un nuevo proyecto empresarial o en su fase de desarrollo, siempre que se trate de microempresas y pequeñas y medianas empresas con alto potencial de crecimiento.

4\. La presente deducción será incompatible con la prevista en el artículo 14 octies del presente texto refundido.

### Artículo 14 octies

###### Artículo 14 octies. Deducción para contribuyentes que trasladen su domicilio fiscal al Principado de Asturias por motivos laborales.

1\. Los contribuyentes que trasladen su domicilio fiscal al Principado de Asturias por motivos laborales, podrán practicar en la cuota íntegra autonómica una deducción del 15 por ciento de los gastos que se generen como consecuencia del citado traslado, con el límite de 1000 euros, siempre que se cumplan las siguientes condiciones:

a) Que el contribuyente no haya tenido su residencia habitual en el Principado de Asturias durante los cuatro años anteriores a la fecha del traslado por motivos laborales.

b) Que el contribuyente fije su residencia habitual en el Principado de Asturias y la misma se mantenga durante al menos tres años adicionales al del propio traslado.

c) Que, en el supuesto de trabajos por cuenta ajena, exista un contrato de trabajo.

d) Que, en el supuesto de trabajos por cuenta propia, el contribuyente se encuentre en situación de alta en el régimen especial de la Seguridad Social o en la mutualidad de previsión social correspondiente.

En el supuesto en que el contribuyente desarrolle trabajos especialmente cualificados, relacionados directa y principalmente con actividades de investigación y desarrollo, científicas o de carácter técnico, el límite de la deducción será de 2000 euros.

2\. Esta deducción se aplicará en el período impositivo en el que se produzca el traslado de domicilio por motivos laborales y durante los tres ejercicios posteriores.

3\. A los efectos de la presente deducción, se considerarán gastos generados como consecuencia del traslado de domicilio los siguientes:

a) Gastos de viaje y mudanza necesarios para el establecimiento del contribuyente y los miembros de su unidad familiar en el Principado de Asturias.

b) Gastos derivados de la escolarización en el Principado de Asturias de los descendientes del contribuyente.

c) Gastos por adquisición o arrendamiento de vivienda habitual del contribuyente en el Principado de Asturias, incluyéndose a estos efectos los gastos originados por la contratación de servicios o suministros vinculados a la misma.

4\. A los efectos de la presente deducción, tendrán la consideración de trabajos especialmente cualificados los definidos en el apartado 3 del artículo 14 septies.

5\. Para los trabajadores que desarrollen trabajos especialmente cualificados, relacionados directa y principalmente con actividades de investigación y desarrollo, científicas o de carácter técnico, la presente deducción será incompatible con la prevista en el artículo 14 septies del presente texto refundido.

## 1. Cómo se deducen los valores esperados

La `catala-metadata` congelada publica dos `scopes` y una sola magnitud `internal` (`annual_cap`
en `AsturiasRelocationDeduction`). Un test de Catala **no puede** definir ni aseverar un `internal`
del subscope («Invalid assignment to a variable that is not an input»), de modo que el tope se
comprueba **por la salida**, que es lo único que el consumidor ve.

### 1.1 `AsturiasTrainingExpensesDeduction` — el 100 % de los gastos, con tope de 2.000 euros

El art. 14 septies.1 no fija un porcentaje: «una deducción **por el importe** de los gastos de
formación satisfechos, con el límite máximo de 2.000 euros». La deducción es, por tanto, el importe
íntegro de los gastos y el tope solo recorta por arriba:

`training_expenses_deduction = min(qualifying_training_expenses; 2.000,00)`

si `training_requirements_met` y `$0.00` si no. Las letras a) a c) (tres años desde el fin de la
formación académica, residencia habitual mantenida tres años y contrato de trabajo o alta en el
régimen especial) **no son superficie del modelo**: llegan ya calificadas en el booleano
`training_requirements_met`, según la spec congelada, y por eso el único caso que puede probarse de
ellas es que un hecho no acreditado deja la deducción en cero. El apartado 2 («se aplicará una sola
vez … en el período impositivo en el que se produzca la incorporación al mercado laboral») es
también un hecho del llamador: el scope no recibe el ejercicio, así que la «una sola vez» no tiene
estructura aquí y se documenta como tal, no como caso.

### 1.2 `AsturiasRelocationDeduction` — el 15 % de los gastos, con tope de 1.000 o de 2.000 euros

El art. 14 octies.1 fija un tipo: «una deducción del 15 por ciento de los gastos que se generen
como consecuencia del citado traslado, con el límite de 1000 euros», y su párrafo segundo lo eleva:
«el límite de la deducción será de 2000 euros» cuando el contribuyente desarrolle trabajos
especialmente cualificados del art. 14 septies.3 (art. 14 octies.4). El tope es sobre la
**deducción**, no sobre los gastos («el límite de la deducción»):

`relocation_deduction = min(15 % × relocation_expenses; annual_cap)`

con `annual_cap = $2,000.00` si `highly_qualified_work` y `$1,000.00` si no, y `$0.00` cuando
`relocation_period_applies` es falso (art. 14 octies.2: el período del traslado y los tres
ejercicios posteriores; el ejercicio concreto lo acredita el llamador).

### 1.3 Convenciones de cálculo

- **Un solo redondeo** (ADR 003 §3.d.1): la cadena `15 % × E` se arrastra en `decimal` y se
  convierte a `money` una sola vez, redondeando al céntimo más próximo y mitad al alza (es la
  convención del núcleo, `src/core/fiscal_types.catala_en.md` §4). El tope se aplica sobre ese
  `money` ya redondeado, porque la deducción topada es ella misma un importe legal (ADR 003
  §3.c.2). Ningún caso de este fichero cae justo en medio céntimo, así que ninguno depende de la
  regla del empate: la aritmética escrita junto a cada caso basta para reproducirlo.
- **Suelo en `$0`** (ADR 003 §4.1): ni una deducción ni ninguno de sus sumandos pueden ser
  negativos. Los gastos negativos —entradas fuera de dominio que el texto no regula— se acotan en
  cero; no hay arrastre ni devolución que el precepto prevea.
- **El límite pertenece al tramo inferior** (ADR 003 §1.2): «con el límite máximo de 2.000 euros»
  y «con el límite de 1000 euros» son topes cerrados, de modo que un importe exactamente igual al
  tope se deduce íntegro y solo el exceso se pierde.
- **Escala autonómica: no es superficie de este ticket.** Ni el art. 14 septies ni el 14 octies
  transcriben un cuadro de tramos ni reciben una base liquidable; el 15 por ciento del art. 14
  octies.1 es un **tipo de deducción**, no un tramo de la escala del art. 2. Los tramos del art. 2
  y la coherencia de su columna «cuota íntegra» se prueban en `Asturias_scale`/`Asturias_tax_liability`
  (`W2-AS-01`, con el caso de control del ADR 007 §5: `$11,377.61` para una base de `$70,000.00`,
  no los `$11,377.62` de la columna publicada). Aquí solo se fija que el tipo aplicado a los gastos
  es el 15 por ciento y no otro: los casos 21 y 22 lo discriminan.
- **Los dos umbrales de tres años** del art. 14 septies.1.a) y .1.b) (y el de tres años adicionales
  del art. 14 octies.1.b), y los cuatro años del art. 14 octies.1.a), y el año de alta del art. 14
  septies.2) **no tienen superficie en el modelo**: no hay entrada de fechas ni de duración, llegan
  absorbidos por `training_requirements_met` y `relocation_period_applies`. Se prueban por su
  consecuencia binaria (hecho acreditado / no acreditado), que es lo único que el scope expone.
- **Clases de entrada del ticket.** El backlog declara `edge_classes: ["negative_money"]` y
  `zero_divisor_fields` vacío. `negative_money` se cubre con importes negativos literales en los dos
  `scopes` (casos 12 a 15 y 41 a 44). `zero_divisor`, `empty_and_singleton_list` y `boundary_dates`
  **no tienen estructura** en este módulo: ningún precepto divide por una magnitud, y la interfaz no
  recibe listas ni fechas, así que no hay evidencia que aportar para ellas. Aun así el fichero deja
  el importe cero por las dos vías (casos 01, 16, 29), el tope efectivo en su valor mínimo y el
  tope de 2.000 euros en su frontera, para que un tope degenerado no pueda pasar inadvertido.

### 1.4 Cadena de excepciones: ninguna

Ni el art. 14 septies ni el art. 14 octies contienen supuestos de prelación, y la `catala-metadata`
congelada **no declara ningún `label` ni `exception`**: los dos `scopes` tienen exactamente una
entrada booleana de hecho acreditado y una salida. La incompatibilidad que el texto sí declara —art.
14 septies.4 («será incompatible con la prevista en el artículo 14 octies») y art. 14 octies.5 («para
los trabajadores que desarrollen trabajos especialmente cualificados … será incompatible con la
prevista en el artículo 14 septies»)— se resuelve **fuera** de los dos `scopes`: el fragmento del
Planner la declara en `incompatibilities` con `chooser: contribuyente` (Manual práctico de Renta
2025: se determina «por contribuyente, no por declaración»). Por eso aquí no hay nada que encadenar
y sí una consecuencia comprobable: los dos `scopes` calculan **independientemente**, sin que uno
silencie al otro por una condición negativa (`AGENTS.md` §1.2). Los casos 45 y 46 fijan que el scope
de formación no se anula por ser el traslado aplicable, ni al revés, y que la cuantía máxima que el
`chooser` recorta son 4.000,00 euros (2.000 + 2.000).

### 1.5 Umbrales y casos que los fijan

| Umbral (BOE) | Artículo | Casos |
| :--- | :--- | :--- |
| `$2,000.00` (tope de los gastos de formación) | 14 septies.1 | 03–07, 11, 46 |
| `$1,000.00` (tope del traslado) | 14 octies.1 | 24–28 |
| `$2,000.00` (tope del traslado cualificado) | 14 octies.1, párrafo 2.º | 33–37, 46 |
| `15 %` (tipo de la deducción) | 14 octies.1 | 17–23, 31, 32 |
| `$0.00` (suelo de toda deducción) | ADR 003 §4.1 | 01, 12–15, 16, 29, 41–44 |

## 2. Art. 14 septies — tope de 2.000 euros y suelo de la deducción

### 01. Gastos de formación nulos (suelo y primer punto)

`training_requirements_met = true` con gastos `$0.00`: el importe de los gastos es cero y el tope
de 2.000 euros no actúa. `min(0,00; 2.000,00) = $0.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Gastos_Cero:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Gastos_Cero:
  # Art. 14 septies.1: «por el importe de los gastos de formación satisfechos» sin gasto alguno.
  definition result.qualifying_training_expenses equals $0.00
  definition result.training_requirements_met equals true
  assertion result.training_expenses_deduction = $0.00
```

### 02. Primer céntimo de gasto (`$0.00 + 0.01`)

El art. 14 septies.1 deduce el importe íntegro, así que el primer céntimo entra entero:
`min(0,01; 2.000,00) = $0.01`. Es la prueba de que no hay porcentaje en este precepto.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Gastos_Un_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Gastos_Un_Centimo:
  definition result.qualifying_training_expenses equals $0.01
  definition result.training_requirements_met equals true
  assertion result.training_expenses_deduction = $0.01
```

### 03. Gastos por debajo del tope: se deducen íntegros

`$1,000.00`: `min(1.000,00; 2.000,00) = $1,000.00`. Si el modelo aplicara un porcentaje (por
ejemplo el 15 por ciento del art. 14 octies, o un 100 por cien mal expresado como 1 %) el resultado
sería otro; este caso y el 02 fijan el 100 por cien.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Gastos_Mil:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Gastos_Mil:
  definition result.qualifying_training_expenses equals $1,000.00
  definition result.training_requirements_met equals true
  assertion result.training_expenses_deduction = $1,000.00
```

### 04. Frontera inferior del tope: `u - 0.01 = $1,999.99`

`min(1.999,99; 2.000,00) = $1,999.99`: un céntimo por debajo del tope todavía se deduce íntegro y
el tope no redondea hacia arriba.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Umbral_Menos_Un_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Umbral_Menos_Un_Centimo:
  # 1.999,99 < 2.000,00 → no hay recorte.
  definition result.qualifying_training_expenses equals $1,999.99
  definition result.training_requirements_met equals true
  assertion result.training_expenses_deduction = $1,999.99
```

### 05. Frontera exacta del tope: `u = $2,000.00`

`min(2.000,00; 2.000,00) = $2,000.00`. El límite pertenece al tramo inferior (ADR 003 §1.2): el
importe igual al tope se deduce íntegro.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Umbral_Exacto:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Umbral_Exacto:
  definition result.qualifying_training_expenses equals $2,000.00
  definition result.training_requirements_met equals true
  assertion result.training_expenses_deduction = $2,000.00
```

### 06. Frontera superior del tope: `u + 0.01 = $2,000.01`

`min(2.000,01; 2.000,00) = $2,000.00`: el céntimo que excede el tope se pierde, sin arrastre.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Umbral_Mas_Un_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Umbral_Mas_Un_Centimo:
  definition result.qualifying_training_expenses equals $2,000.01
  definition result.training_requirements_met equals true
  assertion result.training_expenses_deduction = $2,000.00
```

### 07. Gastos muy por encima del tope

`$5,000.00`: `min(5.000,00; 2.000,00) = $2,000.00`. El tope es un importe fijo, no un porcentaje
del gasto.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Gastos_Cinco_Mil:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Gastos_Cinco_Mil:
  definition result.qualifying_training_expenses equals $5,000.00
  definition result.training_requirements_met equals true
  assertion result.training_expenses_deduction = $2,000.00
```

### 08. Requisitos de las letras a) a c) no acreditados, sin gasto

El art. 14 septies.1 condiciona la deducción a las letras a) a c): sin el hecho acreditado no hay
deducción aunque el importe sea cero. `$0.00` por las dos vías (suelo y requisito).

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Requisitos_No_Cumplidos_Cero:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Requisitos_No_Cumplidos_Cero:
  definition result.qualifying_training_expenses equals $0.00
  definition result.training_requirements_met equals false
  assertion result.training_expenses_deduction = $0.00
```

### 09. Requisitos no acreditados con gasto por debajo del tope

`training_requirements_met = false` con `$1,999.99` de gastos: la deducción es `$0.00`. El hecho
acreditado no es un modulador de la cuantía, es la puerta de la deducción.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Requisitos_No_Cumplidos_Bajo_Tope:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Requisitos_No_Cumplidos_Bajo_Tope:
  definition result.qualifying_training_expenses equals $1,999.99
  definition result.training_requirements_met equals false
  assertion result.training_expenses_deduction = $0.00
```

### 10. Requisitos no acreditados con gasto por encima del tope

`training_requirements_met = false` con `$2,000.01`: `$0.00`, ni siquiera el tope. Un `Money.min`
mal colocado (tope aplicado antes de la condición) daría `$2,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Requisitos_No_Cumplidos_Sobre_Tope:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Requisitos_No_Cumplidos_Sobre_Tope:
  definition result.qualifying_training_expenses equals $2,000.01
  definition result.training_requirements_met equals false
  assertion result.training_expenses_deduction = $0.00
```

### 11. Requisitos acreditados y gastos de un importe corriente

`$2,750.00`: `min(2.750,00; 2.000,00) = $2,000.00`. Cierra la tabla del tope por arriba con un
importe que no es frontera.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Gastos_Dos_Mil_Setecientos:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Gastos_Dos_Mil_Setecientos:
  definition result.qualifying_training_expenses equals $2,750.00
  definition result.training_requirements_met equals true
  assertion result.training_expenses_deduction = $2,000.00
```

### 12. Gastos negativos: un céntimo (`negative_money`)

El texto no regula gastos negativos y una deducción no puede minorar la cuota al revés (ADR 003
§4.1): `-$0.01` → `$0.00`. Sin el suelo, `min(-0,01; 2.000,00) = -$0.01`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Gastos_Negativos_Un_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Gastos_Negativos_Un_Centimo:
  definition result.qualifying_training_expenses equals -$0.01
  definition result.training_requirements_met equals true
  assertion result.training_expenses_deduction = $0.00
```

### 13. Gastos negativos: importe grande (`negative_money`)

`-$1,500.00` → `$0.00` por el suelo (ADR 003 §4.1), no por el tope de 2.000 euros.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Gastos_Negativos_Mil_Quinientos:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Gastos_Negativos_Mil_Quinientos:
  definition result.qualifying_training_expenses equals -$1,500.00
  definition result.training_requirements_met equals true
  assertion result.training_expenses_deduction = $0.00
```

### 14. Gastos negativos por encima del tope en valor absoluto (`negative_money`)

`-$2,000.01`: en valor absoluto excede el tope, y también cae en el suelo. Debe dar `$0.00`; un
modelo que acotara con `Money.min` en valor absoluto daría `$2,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Gastos_Negativos_Sobre_Tope:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Gastos_Negativos_Sobre_Tope:
  # Suelo de la deducción ANTES del tope: −2.000,01 no se convierte en 2.000,00.
  definition result.qualifying_training_expenses equals -$2,000.01
  definition result.training_requirements_met equals true
  assertion result.training_expenses_deduction = $0.00
```

### 15. Gastos negativos sin requisitos acreditados (`negative_money`)

`-$1,500.00` con `training_requirements_met = false`: `$0.00`. Las dos causas —suelo y requisito—
convergen en cero sin contradicción (no hay `Conflict` que encadenar).

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Gastos_Negativos_Sin_Requisitos:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Gastos_Negativos_Sin_Requisitos:
  definition result.qualifying_training_expenses equals -$1,500.00
  definition result.training_requirements_met equals false
  assertion result.training_expenses_deduction = $0.00
```

## 3. Art. 14 octies — el 15 por ciento y el tope de 1.000 euros

### 16. Gastos de traslado nulos (suelo y tope)

`relocation_period_applies = true`, `highly_qualified_work = false`, gastos `$0.00`:
`15 % × 0,00 = 0,00` → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Gastos_Cero:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Gastos_Cero:
  definition result.relocation_expenses equals $0.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $0.00
```

### 17. Un céntimo de gasto: el 15 por ciento redondea a cero

`15 % × 0,01 = 0,0015` → `$0.00` (un solo redondeo en `decimal`, ADR 003 §3.d.1: 0,0015 está más
cerca de 0,00 que de 0,01).

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Gastos_Un_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Gastos_Un_Centimo:
  definition result.relocation_expenses equals $0.01
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $0.00
```

### 18. Tres céntimos de gasto (0,0045: sigue en cero)

`15 % × 0,03 = 0,0045` → `$0.00`. Junto con el caso 19 fija el primer céntimo de deducción.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Gastos_Tres_Centimos:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Gastos_Tres_Centimos:
  definition result.relocation_expenses equals $0.03
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $0.00
```

### 19. Seis céntimos de gasto: primer céntimo de deducción

`15 % × 0,06 = 0,009` → `$0.01` (0,009 está más cerca de 0,01 que de 0,00). Es el primer importe
de gasto que produce deducción positiva en este `scope`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Gastos_Seis_Centimos:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Gastos_Seis_Centimos:
  definition result.relocation_expenses equals $0.06
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $0.01
```

### 20. Siete céntimos de gasto (0,0105: un céntimo)

`15 % × 0,07 = 0,0105` → `$0.01` (0,0105 está más cerca de 0,01 que de 0,02).

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Gastos_Siete_Centimos:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Gastos_Siete_Centimos:
  definition result.relocation_expenses equals $0.07
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $0.01
```

### 21. El tipo es exactamente el 15 por ciento

`$1.20` de gastos → `0,15 × 1,20 = 0,18` → `$0.18`. Discrimina el tipo: al 14 por ciento daría
`0,168 → $0.17`; al 16 por ciento, `0,192 → $0.19`; al 20 por ciento, `$0.24`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Tipo_Quince_Por_Ciento:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Tipo_Quince_Por_Ciento:
  # 0,15 × 1,20 = 0,18 exacto.
  definition result.relocation_expenses equals $1.20
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $0.18
```

### 22. El 15 por ciento de cien euros

`0,15 × 100,00 = 15,00` → `$15.00`. Un modelo que dedujera el importe íntegro (confundiendo este
precepto con el art. 14 septies) daría `$100.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Gastos_Cien:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Gastos_Cien:
  definition result.relocation_expenses equals $100.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $15.00
```

### 23. El 15 por ciento con céntimos (18,5175 → 18,52)

`0,15 × 123,45 = 18,5175` → `$18.52`. Un solo redondeo al final (ADR 003 §3.d.1). Si el modelo
redondeara por pasos —truncar el gasto a euros antes de aplicar el tipo— daría `0,15 × 123 = 18,45`
→ `$18.45`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Gastos_Ciento_Veintitres:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Gastos_Ciento_Veintitres:
  definition result.relocation_expenses equals $123.45
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $18.52
```

### 24. Frontera inferior del tope de 1.000: `u - 0.01`

Con gastos de `$6,666.60`, `0,15 × 6.666,60 = 999,99` → `$999.99` (exacto: `6.666,60 × 15 =
99.999,00`, entre 100). Un céntimo por debajo del tope y todavía sin recorte.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Umbral_Mil_Menos_Un_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Umbral_Mil_Menos_Un_Centimo:
  definition result.relocation_expenses equals $6,666.60
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $999.99
```

### 25. El tope de 1.000 se alcanza: `0,15 × 6.666,66 = 999,999 → 1.000,00`

`$6,666.66` de gastos: `0,15 × 6.666,66 = 999,999`, que redondeado al céntimo es `1.000,00`; el
tope de 1.000,00 lo admite íntegro. Primer gasto del fichero en el que la deducción toca el tope.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Umbral_Mil_Alcanzado:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Umbral_Mil_Alcanzado:
  # 0,15 × 6.666,66 = 999,999 → 1.000,00 (mitad al alza solo si hiciera falta; aquí no es empate).
  definition result.relocation_expenses equals $6,666.66
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $1,000.00
```

### 26. Frontera superior del tope de 1.000: `u + 0.01` del gasto que ya lo excede

`$6,667.00` de gastos: `0,15 × 6.667,00 = 1.000,05` → el tope recorta a `$1,000.00`. Se pierden
cinco céntimos, sin arrastre a ejercicios siguientes (el art. 14 octies no lo prevé).

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Umbral_Mil_Sobrepasado:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Umbral_Mil_Sobrepasado:
  definition result.relocation_expenses equals $6,667.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $1,000.00
```

### 27. Diez mil euros de gastos con tope de 1.000

`0,15 × 10.000,00 = 1.500,00` → tope `$1,000.00`. Es el caso que discrimina el tope: el mismo
importe en el caso 30 (trabajo cualificado) da `$1,500.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Gastos_Diez_Mil_Sin_Cualificar:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Gastos_Diez_Mil_Sin_Cualificar:
  definition result.relocation_expenses equals $10,000.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $1,000.00
```

### 28. Gastos enormes con tope de 1.000

`$1,000,000.00`: `0,15 × 1.000.000,00 = 150.000,00` → tope `$1,000.00`. El tope es un importe
fijo y no se desborda con importes grandes.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Gastos_Un_Millon:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Gastos_Un_Millon:
  definition result.relocation_expenses equals $1,000,000.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $1,000.00
```

## 4. Art. 14 octies.1, párrafo segundo — el tope de 2.000 para trabajos cualificados

### 29. Trabajo cualificado con gastos nulos

`highly_qualified_work = true` y gastos `$0.00`: el tope alto no crea deducción;
`0,15 × 0,00 = 0,00` → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Cualificado_Gastos_Cero:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Cualificado_Gastos_Cero:
  definition result.relocation_expenses equals $0.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $0.00
```

### 30. El tope alto se aplica por encima del millar: 1.500,00

`0,15 × 10.000,00 = 1.500,00` → `$1,500.00`, porque el tope es 2.000 (art. 14 octies.1, párrafo
segundo). Este es el caso que fija la elevación del tope: el caso 27, idéntico salvo
`highly_qualified_work`, da `$1,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Cualificado_Gastos_Diez_Mil:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Cualificado_Gastos_Diez_Mil:
  definition result.relocation_expenses equals $10,000.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $1,500.00
```

### 31. El tipo no cambia con el trabajo cualificado: solo el tope

`$1.20` de gastos con `highly_qualified_work = true`: `0,15 × 1,20 = 0,18` → `$0.18`, igual que el
caso 21. El párrafo segundo del art. 14 octies.1 mueve el límite, no el porcentaje.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Cualificado_Tipo_Quince:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Cualificado_Tipo_Quince:
  definition result.relocation_expenses equals $1.20
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $0.18
```

### 32. Cualificado: el mismo gasto del caso 24, mismo resultado

`$6,666.60` → `0,15 × 6.666,60 = 999,99` → `$999.99`, por debajo de los dos topes. Fija que la
elevación del tope no altera la parte baja de la escala.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Cualificado_Umbral_Mil_Menos_Un_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Cualificado_Umbral_Mil_Menos_Un_Centimo:
  definition result.relocation_expenses equals $6,666.60
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $999.99
```

### 33. Cualificado: 1.999,95, un céntimo por debajo del tope de 2.000

`0,15 × 13.333,00 = 1.999,95` (exacto) → `$1,999.95`. Es el `u - 0.01` del tope de 2.000 euros
expresado en deducción: se deduce íntegro.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Cualificado_Dos_Mil_Menos_Un_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Cualificado_Dos_Mil_Menos_Un_Centimo:
  # 13.333,00 × 15 = 199.995,00 → entre 100 = 1.999,95 exacto.
  definition result.relocation_expenses equals $13,333.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $1,999.95
```

### 34. Cualificado: 1.999,98, dos céntimos por debajo del tope

`0,15 × 13.333,20 = 1.999,98` (exacto) → `$1,999.98`. Cierra la aproximación al tope de 2.000 sin
tocarlo.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Cualificado_Dos_Mil_Menos_Dos_Centimos:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Cualificado_Dos_Mil_Menos_Dos_Centimos:
  definition result.relocation_expenses equals $13,333.20
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $1,999.98
```

### 35. Cualificado: frontera superior del tope de 2.000

`0,15 × 13.333,40 = 2.000,01` → tope `$2,000.00`. El céntimo que excede el tope se pierde. Un tope
de 1.000 (sin el párrafo segundo) daría `$1,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Cualificado_Dos_Mil_Mas_Un_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Cualificado_Dos_Mil_Mas_Un_Centimo:
  definition result.relocation_expenses equals $13,333.40
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $2,000.00
```

### 36. Cualificado: 2.001,00 de deducción antes del tope

`0,15 × 13.340,00 = 2.001,00` → `$2,000.00`. Fija que el tope del párrafo segundo es exactamente
2.000 euros y no 2.100 ni 2.500.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Cualificado_Dos_Mil_Un_Euro:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Cualificado_Dos_Mil_Un_Euro:
  definition result.relocation_expenses equals $13,340.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $2,000.00
```

### 37. Cualificado con gastos enormes

`0,15 × 20.000,00 = 3.000,00` → `$2,000.00`. El tope alto también es un importe fijo.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Cualificado_Veinte_Mil:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Cualificado_Veinte_Mil:
  definition result.relocation_expenses equals $20,000.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $2,000.00
```

## 5. Art. 14 octies.2 — el ejercicio del traslado y los tres posteriores

### 38. Fuera del período: no hay deducción aunque haya gastos

`relocation_period_applies = false` con `$100.00` de gastos (que en el caso 22 daban `$15.00`):
`$0.00`. Es el cuarto ejercicio posterior al traslado, o un ejercicio sin traslado.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Fuera_De_Periodo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Fuera_De_Periodo:
  definition result.relocation_expenses equals $100.00
  definition result.relocation_period_applies equals false
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $0.00
```

### 39. Fuera del período con trabajo cualificado

`relocation_period_applies = false`, `highly_qualified_work = true`, gastos `$10,000.00`: `$0.00`
(no `$1,500.00`). El período no se suple con la cualificación: el art. 14 octies.2 acota el
ejercicio y el párrafo segundo del apartado 1 solo mueve el tope.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Fuera_De_Periodo_Cualificado:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Fuera_De_Periodo_Cualificado:
  definition result.relocation_expenses equals $10,000.00
  definition result.relocation_period_applies equals false
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $0.00
```

### 40. Fuera del período en el borde del tope

`relocation_period_applies = false` con `$6,666.60`, que en el caso 24 daba `$999.99`: `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Fuera_De_Periodo_Borde_Tope:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Fuera_De_Periodo_Borde_Tope:
  definition result.relocation_expenses equals $6,666.60
  definition result.relocation_period_applies equals false
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $0.00
```

## 6. Gastos de traslado negativos (`negative_money`) y suelo

### 41. Un céntimo negativo

`0,15 × (−0,01) = −0,0015` → `−0,00`, acotado en `$0.00` por el suelo (ADR 003 §4.1).

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Gastos_Negativos_Un_Centimo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Gastos_Negativos_Un_Centimo:
  definition result.relocation_expenses equals -$0.01
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $0.00
```

### 42. Cien euros negativos

`0,15 × (−100,00) = −15,00` → `$0.00`. Un `Money.min` sin suelo daría `−$15.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Gastos_Negativos_Cien:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Gastos_Negativos_Cien:
  definition result.relocation_expenses equals -$100.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $0.00
```

### 43. Gastos negativos en valor absoluto sobre el tope alto

`0,15 × (−13.333,40) = −2.000,01` → `$0.00`. El suelo actúa sobre el importe ya firmado: no se
toma el valor absoluto y no se aplica el tope de 2.000.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Gastos_Negativos_Sobre_Tope:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Gastos_Negativos_Sobre_Tope:
  definition result.relocation_expenses equals -$13,333.40
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $0.00
```

### 44. Gastos negativos sin período

`-$5,000.00` con `relocation_period_applies = false`: `$0.00`. las dos causas convergen en cero
sin `Conflict`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Gastos_Negativos_Fuera_De_Periodo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Gastos_Negativos_Fuera_De_Periodo:
  definition result.relocation_expenses equals -$5,000.00
  definition result.relocation_period_applies equals false
  definition result.highly_qualified_work equals false
  assertion result.relocation_deduction = $0.00
```

## 7. Los dos `scopes` calculan independientemente (arts. 14 septies.4 y 14 octies.5)

La incompatibilidad se decide **por contribuyente y fuera de los dos `scopes`** (§1.4). Lo que sí
puede fijarse desde aquí es que el mismo contribuyente cualificado obtiene la cuantía íntegra en
cada `scope` por separado, sin que ninguno de los dos se anule con una condición negativa sobre el
otro (`AGENTS.md` §1.2), y que ningún `scope` consulta al otro para calcular su salida.

### 45. Un trabajador cualificado con traslado válido: cada scope da lo suyo

Formación: `min(1.500,00; 2.000,00) = $1,500.00`. Traslado: `0,15 × 10.000,00 = 1.500,00` → tope de
2.000 por cualificación → `$1,500.00`. El solapamiento lo resuelve el `chooser` del llamador, no
los `scopes`: aquí se fija que cada uno calcula sin silenciar al otro.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Y_Traslado_Independientes_Formacion:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Y_Traslado_Independientes_Formacion:
  definition result.qualifying_training_expenses equals $1,500.00
  definition result.training_requirements_met equals true
  assertion result.training_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Y_Traslado_Independientes_Traslado:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Formacion_Y_Traslado_Independientes_Traslado:
  definition result.relocation_expenses equals $10,000.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $1,500.00
```

### 46. Tope conjunto de los dos topes: 4.000 euros

Los dos `scopes` en su máximo: formación `min(5.000,00; 2.000,00) = $2,000.00` y traslado
cualificado `0,15 × 20.000,00 = 3.000,00` → `$2,000.00`: 4.000,00 euros si el llamador no aplicara
el `chooser`. Es la magnitud que el `chooser: contribuyente` del backlog recorta, y por eso se deja
fijada: 2.000 + 2.000 = 4.000.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Formacion_Maximo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasTrainingExpensesDeduction

scope Test_Oracle_Asturias_Formacion_Maximo:
  definition result.qualifying_training_expenses equals $5,000.00
  definition result.training_requirements_met equals true
  assertion result.training_expenses_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_Traslado_Maximo:
  output result scope Asturias_qualification_and_relocation_deductions.AsturiasRelocationDeduction

scope Test_Oracle_Asturias_Traslado_Maximo:
  definition result.relocation_expenses equals $20,000.00
  definition result.relocation_period_applies equals true
  definition result.highly_qualified_work equals true
  assertion result.relocation_deduction = $2,000.00
```

## 8. Resumen de los valores esperados

| Caso | `AsturiasTrainingExpensesDeduction` | `relocation_expenses` | período | cualificado | Esperado |
| :--- | :--- | :--- | :--- | :--- | ---: |
| 01 | gastos $0.00, requisitos sí | — | — | — | $0.00 |
| 02 | gastos $0.01, requisitos sí | — | — | — | $0.01 |
| 03 | gastos $1,000.00, requisitos sí | — | — | — | $1,000.00 |
| 04 | gastos $1,999.99, requisitos sí | — | — | — | $1,999.99 |
| 05 | gastos $2,000.00, requisitos sí | — | — | — | $2,000.00 |
| 06 | gastos $2,000.01, requisitos sí | — | — | — | $2,000.00 |
| 07 | gastos $5,000.00, requisitos sí | — | — | — | $2,000.00 |
| 08 | gastos $0.00, requisitos no | — | — | — | $0.00 |
| 09 | gastos $1,999.99, requisitos no | — | — | — | $0.00 |
| 10 | gastos $2,000.01, requisitos no | — | — | — | $0.00 |
| 11 | gastos $2,750.00, requisitos sí | — | — | — | $2,000.00 |
| 12 | gastos −$0.01, requisitos sí | — | — | — | $0.00 |
| 13 | gastos −$1,500.00, requisitos sí | — | — | — | $0.00 |
| 14 | gastos −$2,000.01, requisitos sí | — | — | — | $0.00 |
| 15 | gastos −$1,500.00, requisitos no | — | — | — | $0.00 |
| 16 | — | $0.00 | sí | no | $0.00 |
| 17 | — | $0.01 | sí | no | $0.00 |
| 18 | — | $0.03 | sí | no | $0.00 |
| 19 | — | $0.06 | sí | no | $0.01 |
| 20 | — | $0.07 | sí | no | $0.01 |
| 21 | — | $1.20 | sí | no | $0.18 |
| 22 | — | $100.00 | sí | no | $15.00 |
| 23 | — | $123.45 | sí | no | $18.52 |
| 24 | — | $6,666.60 | sí | no | $999.99 |
| 25 | — | $6,666.66 | sí | no | $1,000.00 |
| 26 | — | $6,667.00 | sí | no | $1,000.00 |
| 27 | — | $10,000.00 | sí | no | $1,000.00 |
| 28 | — | $1,000,000.00 | sí | no | $1,000.00 |
| 29 | — | $0.00 | sí | sí | $0.00 |
| 30 | — | $10,000.00 | sí | sí | $1,500.00 |
| 31 | — | $1.20 | sí | sí | $0.18 |
| 32 | — | $6,666.60 | sí | sí | $999.99 |
| 33 | — | $13,333.00 | sí | sí | $1,999.95 |
| 34 | — | $13,333.20 | sí | sí | $1,999.98 |
| 35 | — | $13,333.40 | sí | sí | $2,000.00 |
| 36 | — | $13,340.00 | sí | sí | $2,000.00 |
| 37 | — | $20,000.00 | sí | sí | $2,000.00 |
| 38 | — | $100.00 | no | no | $0.00 |
| 39 | — | $10,000.00 | no | sí | $0.00 |
| 40 | — | $6,666.60 | no | sí | $0.00 |
| 41 | — | −$0.01 | sí | no | $0.00 |
| 42 | — | −$100.00 | sí | no | $0.00 |
| 43 | — | −$13,333.40 | sí | sí | $0.00 |
| 44 | — | −$5,000.00 | no | no | $0.00 |
| 45 | gastos $1,500.00 | $10,000.00 (cualificado) | sí | sí | $1,500.00 y $1,500.00 |
| 46 | gastos $5,000.00 | $20,000.00 (cualificado) | sí | sí | $2,000.00 y $2,000.00 |
