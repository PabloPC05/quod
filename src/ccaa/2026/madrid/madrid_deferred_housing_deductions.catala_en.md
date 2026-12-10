> Module Madrid_deferred_housing_deductions

# W2-M-10 — Deducción por adquisición de vivienda habitual en municipios en riesgo de despoblación y por adquisición de vivienda habitual por nacimiento o adopción de hijos (arts. 10 ter y 13)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado.
El art. 10 ter se añade por el art. único.7 de la Ley 5/2024, de 20 de noviembre, y el art. 13 se
modifica por el art. único.3 de la Ley 4/2024, de 20 de noviembre, ambos con efectos desde el 1 de
enero de 2024; el fichero no contiene texto posterior en el cuerpo (`sources/README.md`).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-10`, huella
`d14afb12916bf534333faaa15687ed2ff7afdafa921574bee38c818dc7344757`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope MadridDepopulationHousingAcquisitionDeduction:
  # Art. 10 ter: 10 % del precio de adquisición, prorrateado por décimas
  # partes en el período y los nueve siguientes, con el límite anual de
  # 1.546,50 euros.
  input taxpayer_age content integer
  input acquisition_price content money
  input municipality_population content integer
  input residence_maintained content boolean
  input articles_10_to_13_bis_income_limit_met content boolean
  internal deduction_tenths content integer
  internal deduction_amount content decimal
  output depopulation_housing_acquisition_deduction content money

declaration scope MadridBirthOrAdoptionHousingDeduction:
  # Art. 13.1: 10 % del precio de adquisición, prorrateado por décimas partes
  # en el período y los nueve siguientes, con el límite anual de 1.546,50 euros.
  input acquisition_price content money
  input articles_10_to_13_bis_income_limit_met content boolean
  internal deduction_tenths content integer
  internal deduction_amount content decimal
  output birth_or_adoption_housing_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **«Menores de treinta y cinco años» es `taxpayer_age < 35`.** La tabla de
   `docs/ADR/003-convenciones-de-modelado.md` §1.1 traduce «menor de N años» al operador estricto:
   35 años cumplidos quedan fuera y 34 dentro. El anclaje temporal de la edad no es opcional
   (ADR 003 §1.3): el llamador calcula `taxpayer_age` con `Fiscal_types.CompletedAge` a la **fecha de
   devengo**, y la `catala-metadata` congelada no lleva fecha de nacimiento, así que el *scope*
   recibe la edad ya cumplida.
2. **«Población inferior a 2.500 habitantes» es `municipality_population < 2500`.** «Inferior a» es
   el operador estricto de la tabla del ADR 003 §1.1, de modo que un municipio con 2.500 habitantes
   exactos a 1 de enero del ejercicio anterior al del devengo queda fuera de la deducción. El dato
   del INE que la ley manda consultar no está en `sources/` y entra como `input` ya resuelto
   (ADR 003 §4.2): el *scope* no reconstruye la población ni elige el ejercicio de referencia.
3. **El tope de 1.546,50 euros es anual y recae sobre la décima parte, no sobre la deducción total.**
   El párrafo segundo del art. 10 ter.1 y el segundo del art. 13.1 dicen «sin que la deducción anual
   aplicable pueda superar los 1.546,50 euros», y el Manual práctico de Renta 2025 de la AEAT lo
   confirma para los dos preceptos con la fórmula «límite máximo anual de 1.546,50 euros, tanto en
   tributación individual como en conjunta» (apartados «Por adquisición de vivienda habitual en
   municipios en riesgo de despoblación» y «Por adquisición de vivienda habitual por nacimiento o
   adopción de hijos» de las deducciones autonómicas de la Comunidad de Madrid). Se aplica, por
   tanto, **después** del prorrateo: la deducción de cada ejercicio es el 10 % del precio dividido
   en diez partes, acotado a 1.546,50 euros. Leer el tope como un límite de la deducción total—que
   luego se repartiría en diez años— daría 154,65 euros anuales y multiplicaría por diez la
   restricción que la AEAT publica; es la lección del ADR 004 §6, donde un tope «de la deducción»
   acabó acotando el total contra el criterio del Manual.
4. **El divisor de las décimas partes es el interno `deduction_tenths`, con valor 10.** «Se
   prorrateará por décimas partes» reparte la deducción en diez partes iguales: el coeficiente es
   `1 / 10`, literal del texto, y por eso el divisor es un entero con valor 10 y no una constante
   incrustada en la fórmula. La división se protege con `Integer.max of (…, 1)`, igual que
   `Madrid_birth_and_adoption_deductions` y `Minimo_personal`, para que un valor fuera de contrato
   no divida por cero. La spec congelada declara `deduction_tenths` como `internal`, y en Catala
   1.3.2 un `internal` **no puede fijarlo el llamador** (solo `input` y `context` admiten una
   definición externa: `catala interpret` responde «Invalid assignment to a subscope variable that
   is not tagged as input or context»), de modo que con la spec vigente el divisor vale siempre 10
   y la clase de entrada `zero_divisor` del ticket no es alcanzable desde un test. Se deja la
   guarda —es la precondición «entero ≥ 1» del divisor, documentada y no ejecutable mientras el
   campo sea `internal`— y la duda se escala en el cierre del ticket: con `context` en lugar de
   `internal` el llamador y los tests podrían fijar el divisor y la clase quedaría cubierta, como
   ya hace `Madrid_birth_and_adoption_deductions` con `taxpayers_sharing_deduction`. No se edita la
   `catala-metadata` congelada (`AGENTS.md` §5.1).
5. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** Cada deducción es una sola magnitud —«el 10 por
   ciento del precio de adquisición» repartido en décimas—, así que el porcentaje y el reparto se
   componen **en `decimal`** en el interno `deduction_amount` y la conversión a `money` se hace una
   única vez con `$1.00 * deduction_amount`. Encadenar dos productos o divisiones sobre `money`
   redondearía en cada paso y se apartaría del céntimo de la AEAT (el ADR 003 §3.d.1 documenta el
   caso del capítulo 18 del Manual: 18.698,68 frente a 18.698,63). El tope se aplica **después**, con
   `Money.min` sobre el importe ya expresado en euros con dos decimales (ADR 003 §3.b), con el
   segundo argumento entre paréntesis (`docs/CATALA_1X_SPEC.md` §6).
6. **El precio de adquisición entra ya formado.** El art. 10 ter.2 y el art. 13.2 definen el precio
   como «el importe real por el que se efectúe tal adquisición más los gastos y tributos inherentes,
   excluidos los intereses»: los gastos y tributos inherentes forman parte de la base y los
   intereses no. La spec congelada tiene una sola entrada de importe (`acquisition_price`), que el
   llamador aporta con ese contenido; el *scope* no recompone la base ni separa conceptos que el
   texto no cuantifica.
7. **Los requisitos son una excepción acumulativa, nunca una condición negativa.** La regla general
   de cada *scope* es «sin derecho no hay deducción» y una única `exception` exige juntos los
   requisitos que el texto enumera: edad, población del municipio, mantenimiento de la residencia
   (art. 10 ter.1) y el límite de base imponible del art. 18.2. No hay dos excepciones hermanas que
   puedan concurrir sobre la misma salida (ADR 003 §4.3) ni un `not` que esquive un `Conflict`
   (`AGENTS.md` §1.2): los requisitos son acumulativos y el booleano de entrada es, por su nombre y
   por su contrato, el resultado del test del precepto.
8. **El límite de base imponible es el del art. 18.2 y no se recalcula aquí.** El art. 18.2 somete a
   límite las deducciones «de los artículos 10, 10 bis, 10 ter, 11, 11 bis, 13, y 13 bis» —las dos de
   este módulo entre ellas— y lo hace con una fórmula propia (30.930 euros por cada miembro de la
   unidad familiar). Llega resuelto como `articles_10_to_13_bis_income_limit_met` de
   `Madrid_deduction_limits.MadridDeductionsIncomeLimits` (ticket W2-M-17) y se exige como requisito
   de la deducción, no se reconstruye.
9. **Compatibilidad y pérdida del derecho no son reglas de cálculo.** El art. 10 ter.4 declara la
   deducción compatible «para las mismas inversiones» con las de los arts. 10 bis y 12, y el art. 13
   no establece incompatibilidad alguna: la suma la hace el integrador autonómico y aquí no hay
   `label`, `exception` ni exclusión que modelar. El incumplimiento del art. 10 ter.3 y los arts.
   13.3 y 13.4 —transmitir la vivienda, no habitarla en el plazo de doce meses o no habitarla tres
   años continuados— originan la pérdida del derecho y su regularización, no un importe: quedan como
   requisito documentado del llamador.
10. **Los plazos del art. 13.2.a) llegan resueltos.** «Los tres años siguientes, contados de fecha a
    fecha, desde que se produzca el nacimiento o adopción» y «habitarse efectivamente en el plazo de
    doce meses desde su adquisición» son requisitos sobre fechas que la `catala-metadata` congelada no
    recibe (no hay fecha de nacimiento ni de adquisición), de modo que el módulo no los compara y los
    doce meses no son un umbral que este *scope* pueda probar. El art. 13.3 —transmisión dentro del
    período de diez años del párrafo segundo— opera igual sobre el historial del contribuyente y lo
    controla el llamador (ADR 003 §4.2).
11. **Una deducción en cuota nunca es negativa (ADR 003 §4.1, regla de las deducciones).** El
    resultado se acota en `$0` con `Money.max of $0, (…)`: un precio de adquisición negativo es un
    dato fuera de dominio del llamador y el *scope* no lo enmascara (ADR 003 §4.4), pero la
    minoración que devuelve no puede ser negativa.

## Artículo 10 ter. Deducción por adquisición de vivienda habitual en municipios en riesgo de despoblación.

1\. Los contribuyentes menores de treinta y cinco años que adquieran un inmueble que vaya a constituir su vivienda habitual, siempre que dicho inmueble esté situado en un municipio de la Comunidad de Madrid que cuente con una población inferior a 2.500 habitantes a fecha 1 de enero del ejercicio anterior al del devengo de la deducción, de acuerdo con los datos publicados por el INE, podrán deducir en la cuota íntegra autonómica el 10 por ciento del precio de adquisición de la vivienda adquirida, siempre que el contribuyente mantenga la residencia habitual en dicho municipio y su vivienda durante el período impositivo en el que se produzca la adquisición y en los 3 períodos impositivos siguientes.

El importe de la deducción se prorrateará por décimas partes y se aplicará en el período impositivo en el que se produzca la adquisición y los nueve períodos impositivos siguientes, sin que la deducción anual aplicable pueda superar los 1.546,50 euros.

A tal efecto, se considerará vivienda habitual la que se ajusta a la definición y requisitos establecidos en la disposición adicional vigésima tercera de la Ley 35/2006, de 28 de noviembre, y en el artículo 41 del Real Decreto 439/2007, de 30 de marzo, por el que se aprueba el Reglamento del Impuesto sobre la Renta de las Personas Físicas y se modifica el Reglamento de Planes y Fondos de Pensiones, aprobado por Real Decreto 304/2004, de 20 de febrero.

2\. A efectos de lo dispuesto en este artículo, se considerará como precio de adquisición de la vivienda el importe real por el que se efectúe tal adquisición más los gastos y tributos inherentes, excluidos los intereses, que hubieran sido satisfechos por el contribuyente.

3\. El incumplimiento de cualquiera de los requisitos exigidos originará la pérdida del derecho a la deducción, procediéndose a la regularización de acuerdo con lo establecido en la normativa estatal del Impuesto sobre la Renta de las Personas Físicas.

4\. Esta deducción será compatible, para las mismas inversiones, con las deducciones reguladas en los artículos 10 bis y 12 de esta ley.

El apartado 1 fija tres requisitos subjetivos y objetivos —edad, población del municipio y
mantenimiento de la residencia—, el tipo de la deducción —el 10 por ciento del precio de
adquisición— y, en su párrafo segundo, el reparto en diez ejercicios con un tope anual. El apartado 2
define el precio de adquisición, el 3 remite la pérdida del beneficio a la regularización estatal y el
4 declara la compatibilidad con las deducciones de los arts. 10 bis y 12. La cuarta entrada booleana
no es de este artículo: es el límite de base imponible del art. 18.2, que grava esta deducción y la
del art. 13 (nota 8). La definición de vivienda habitual se remite a la disposición adicional
vigésima tercera de la Ley 35/2006 y al art. 41 RIRPF y no se modela: `sources/` no contiene esos
preceptos y el *scope* recibe un inmueble que ya lo es.

```catala
scope MadridDepopulationHousingAcquisitionDeduction:
  # Art. 10 ter.1, párrafo segundo: «El importe de la deducción se prorrateará por décimas
  # partes», diez partes iguales (nota 4). La spec congelada lo declara `internal`, así que el
  # valor está fijado aquí y el llamador no puede cambiarlo; con `context` podría, y entonces la
  # guarda `Integer.max of (…, 1)` —la precondición «entero ≥ 1»— sería la que evitara la
  # división por cero, igual que en `Madrid_birth_and_adoption_deductions` (clase `zero_divisor`
  # del ticket, hoy no alcanzable: nota 4).
  definition deduction_tenths equals 10

  # Art. 10 ter.1: «el 10 por ciento del precio de adquisición de la vivienda adquirida»,
  # repartido en las décimas partes del párrafo segundo (nota 5). Toda la cadena —porcentaje y
  # reparto— se compone en `decimal`: es el único modo de que el importe se redondee al céntimo
  # una sola vez, en la conversión a `money` de la salida (ADR 003 §3.c.1 y §3.d.1). El precio
  # entra con los gastos y tributos inherentes ya incluidos y sin intereses (art. 10 ter.2,
  # nota 6).
  definition deduction_amount equals
    10% * (decimal of acquisition_price)
      / (decimal of (Integer.max of (deduction_tenths, 1)))

  # Regla general de los arts. 10 ter.1 y 18.2: sin los requisitos del precepto no hay deducción
  # (nota 7).
  label no_right_to_depopulation_housing_acquisition_deduction_art_10_ter
  definition depopulation_housing_acquisition_deduction equals $0

  # Art. 10 ter.1, párrafo primero, y art. 18.2. Los cuatro requisitos son acumulativos:
  # «menores de treinta y cinco años» (operador estricto, ADR 003 §1.1), el inmueble «situado en
  # un municipio … con una población inferior a 2.500 habitantes a fecha 1 de enero del ejercicio
  # anterior al del devengo», el mantenimiento de la residencia habitual en el municipio y su
  # vivienda «durante el período impositivo en el que se produzca la adquisición y en los 3
  # períodos impositivos siguientes» y el límite de base imponible del art. 18.2, que llega
  # resuelto de `Madrid_deduction_limits.MadridDeductionsIncomeLimits` (W2-M-17). No hay
  # condición negativa: la excepción es el supuesto con derecho y la regla general, el sin
  # derecho (AGENTS.md §1.2).
  label depopulation_housing_acquisition_deduction_art_10_ter
  exception no_right_to_depopulation_housing_acquisition_deduction_art_10_ter
  definition depopulation_housing_acquisition_deduction
  under condition
    taxpayer_age < 35
    and municipality_population < 2500
    and residence_maintained
    and articles_10_to_13_bis_income_limit_met
  # Art. 10 ter.1, párrafo segundo: «sin que la deducción anual aplicable pueda superar los
  # 1.546,50 euros». El tope es anual y recae sobre la décima parte ya calculada (nota 3); se
  # aplica con `Money.min` sobre el importe en `money`, después del único redondeo, y con el
  # segundo argumento entre paréntesis (ADR 003 §3.b). La minoración no puede ser negativa
  # (ADR 003 §4.1).
  consequence equals
    Money.max of $0, (Money.min of $1,546.50, ($1.00 * deduction_amount))
```

## Artículo 13. Deducción por adquisición de vivienda habitual por nacimiento o adopción de hijos.

1\. Los contribuyentes que adquieran, como consecuencia del nacimiento o adopción de hijos, una vivienda que constituye la vivienda habitual de su unidad familiar podrán deducirse el 10 por ciento de su precio de adquisición de acuerdo con lo dispuesto en el apartado 2 de este artículo.

El importe de la deducción se prorrateará por décimas partes y se aplicará en el período impositivo en que se produzca la adquisición los nueve siguientes, sin que la deducción anual aplicable pueda superar los 1.546,50 euros.

2\. A efectos de lo dispuesto en este artículo se considerará como precio de adquisición de la vivienda al importe real por el que se efectúe, más los gastos y tributos inherentes a dicha adquisición, y deberán cumplirse los siguientes requisitos:

a) La vivienda deberá adquirirse en los tres años siguientes, contados de fecha a fecha, desde que se produzca el nacimiento o adopción de un hijo del contribuyente por el que tenga derecho a la aplicación del mínimo por descendientes y habitarse efectivamente en el plazo de doce meses desde su adquisición.

b) La vivienda adquirida deberá constituir la vivienda habitual de la unidad familiar del contribuyente, de acuerdo con la definición y requisitos establecidos en la disposición adicional vigésima tercera de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, y en su normativa de desarrollo, en su redacción vigente desde el 1 de enero de 2013.

3\. Si el contribuyente transmitiese la vivienda durante el período indicado en el párrafo segundo del apartado 1, perderá el derecho a la deducción restante en el período impositivo en que se produzca dicha transmisión y los siguientes.

4\. En el caso de que la vivienda por la que se aplique la presente deducción no llegue a habitarse efectivamente en el plazo de doce meses desde su adquisición o construcción o no se habite efectivamente durante un plazo mínimo continuado de tres años, salvo que concurran las circunstancias indicadas en la disposición adicional vigésima tercera de la Ley 35/2006, de 28 de noviembre y en su normativa de desarrollo, el adquirente perderá el derecho a la deducción, procediéndose a la regularización de acuerdo con lo establecido en la normativa estatal del Impuesto sobre la Renta de las Personas Físicas.

El apartado 1 fija el tipo —el 10 por ciento del precio de adquisición— y el reparto en diez
ejercicios con el mismo tope anual de 1.546,50 euros del art. 10 ter, y el apartado 2 define el precio
de adquisición y los requisitos: adquirir la vivienda en los tres años siguientes, contados de fecha a
fecha, desde el nacimiento o la adopción, y habitarla efectivamente en los doce meses siguientes, en
los términos de la disposición adicional vigésima tercera de la Ley 35/2006. Los tres plazos y la
calificación de la vivienda como habitual son datos del expediente del contribuyente que la
`catala-metadata` congelada no recibe (nota 10), y la pérdida del derecho de los apartados 3 y 4
genera una regularización, no un importe (nota 9). El único requisito cuantitativo que el *scope*
puede exigir es el límite de base imponible del art. 18.2, que la ley enumera para el art. 13 igual
que para el art. 10 ter.

```catala
scope MadridBirthOrAdoptionHousingDeduction:
  # Art. 13.1, párrafo segundo: «El importe de la deducción se prorrateará por décimas partes»,
  # diez partes iguales (nota 4). La spec congelada lo declara `internal` y el valor queda fijado
  # aquí; la guarda `Integer.max of (…, 1)` documenta la precondición «entero ≥ 1» del divisor
  # del ticket, que solo sería ejecutable si el campo pasara a `context`.
  definition deduction_tenths equals 10

  # Art. 13.1: «el 10 por ciento de su precio de adquisición», repartido en las décimas partes
  # del párrafo segundo. La cadena se compone en `decimal` y se convierte a `money` una sola vez
  # en la salida (ADR 003 §3.c.1 y §3.d.1). El precio entra con los gastos y tributos inherentes
  # ya incluidos (art. 13.2, nota 6).
  definition deduction_amount equals
    10% * (decimal of acquisition_price)
      / (decimal of (Integer.max of (deduction_tenths, 1)))

  # Regla general de los arts. 13.1 y 18.2: sin el requisito del precepto no hay deducción
  # (nota 7).
  label no_right_to_birth_or_adoption_housing_deduction_art_13
  definition birth_or_adoption_housing_deduction equals $0

  # Art. 18.2: el límite de base imponible del art. 13 —30.930 euros por cada miembro de la
  # unidad familiar— llega resuelto de `Madrid_deduction_limits.MadridDeductionsIncomeLimits`
  # (W2-M-17). Es el único requisito que la spec congelada de este *scope* aporta como entrada
  # booleana además del precio (nota 8); el resto de requisitos del art. 13.2 son del llamador
  # (nota 10).
  label birth_or_adoption_housing_deduction_art_13
  exception no_right_to_birth_or_adoption_housing_deduction_art_13
  definition birth_or_adoption_housing_deduction
  under condition articles_10_to_13_bis_income_limit_met
  # Art. 13.1, párrafo segundo: «sin que la deducción anual aplicable pueda superar los 1.546,50
  # euros». El tope es anual y recae sobre la décima parte ya calculada (nota 3); se aplica con
  # `Money.min` sobre el importe en `money`, después del único redondeo, y con el segundo
  # argumento entre paréntesis (ADR 003 §3.b). La minoración no puede ser negativa (ADR 003
  # §4.1).
  consequence equals
    Money.max of $0, (Money.min of $1,546.50, ($1.00 * deduction_amount))
```
