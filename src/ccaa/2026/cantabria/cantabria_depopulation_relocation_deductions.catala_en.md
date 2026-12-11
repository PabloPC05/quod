> Module Cantabria_depopulation_relocation_deductions
> Using Fiscal_types

# W2-CB-14 — Deducciones por traslado de residencia y por traslado por razón de estudios a municipios en riesgo de despoblamiento (arts. 2.11.3 y 2.11.4)

Las dos deducciones de la cuota íntegra autonómica cántabra que premian el asentamiento en
municipios con riesgo de despoblamiento. La del art. 2.11.3 abona 500 euros al contribuyente que
traslada su residencia habitual por motivos laborales, otros 500 en el ejercicio siguiente y el
importe se acumula por cada contribuyente que traslada la suya en tributación conjunta, con el tope
de la parte autonómica de la cuota íntegra procedente del trabajo y de las actividades económicas.
La del art. 2.11.4 abona 200 euros por cada hijo estudiante que curse sus estudios fuera del
municipio y se prorratea por mitad entre los progenitores en declaración individual. Cada `scope`
publica su propio importe; la aplicación a la cuota líquida autonómica y la suma con el resto de
deducciones son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (norma
`CCAA_CANTABRIA` del `sources/MANIFEST.json`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), líneas 274 a 287 para el art. 2.11.3 y 288 a 291 para
el art. 2.11.4. Se omiten las notas `<small>` de consolidación (historial de reformas), que no
forman parte del texto articulado (`sources/README.md`). El Manual práctico de Renta 2025 confirma
los dos importes, los requisitos del art. 2.11.4 y la lectura del tope del art. 2.11.3 en
declaración conjunta, y no introduce ninguna cuantía nueva para 2026.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El motivo laboral del traslado es un hecho que entrega el llamador, no una condición que el
   módulo reconstruya.** El art. 2.11.3 exige que el cambio de residencia «venga motivado» por una
   actividad por cuenta ajena o propia, y ese juicio —junto con la residencia en un municipio
   afectado por riesgo de despoblamiento, que no es un dato del artículo sino del catálogo
   autonómico— entra agregado en `moved_to_depopulation_municipality_for_work` (ADR 003 §4.2).
   Cuando llega `false`, la deducción es 0,00 porque no hay supuesto de hecho; no se modela con
   `exception` ni con una condición negativa artificial, que es lo que prohíbe `AGENTS.md` §1.2.
2. **El ejercicio de la deducción lo resuelve el llamador.** «En el periodo impositivo en el que se
   produzca el cambio de residencia y en el siguiente» son dos devengos del mismo derecho: quien
   llama entrega el booleano a `true` en los dos ejercicios y a `false` después. El `scope` no
   recibe la fecha del traslado y por eso no comprueba el período.
3. **La permanencia de cuatro años no es una condición de devengo.** El art. 2.11.3 no reduce la
   cuantía por incumplirla: obliga a añadir a la cuota líquida autonómica las deducciones
   practicadas más los intereses de demora del art. 26.6 de la Ley 58/2003. Esa regularización
   opera en un ejercicio posterior, con la liquidación ya cerrada y con intereses que este módulo
   no calcula, así que la spec congelada no la modela y aquí no se condiciona el importe.
4. **La cuantía se acumula por contribuyente, pero el tope es uno solo para la declaración.** El
   párrafo final del art. 2.11.3 aplica los 500 euros «por cada uno de los contribuyentes que
   traslade su residencia», y el Manual 2025 precisa que en conjunta el límite «es único para la
   declaración en su conjunto [...] y se aplicará al importe total de la deducción (1.000 euros)».
   De ahí que el producto se haga por el contador y el `Money.min` se aplique una sola vez, sobre
   el total, y no contribuyente a contribuyente.
5. **El tope se acota por abajo en `$0` y el contador también (ADR 003 §4.1 y §4.4).** Una cuota
   íntegra negativa es un dato fuera de dominio del llamador: la deducción en cuota nunca es
   negativa y se queda en 0,00. Un contador de contribuyentes negativo se acota con
   `Integer.max of (…, 0)` para que no reste cuantía a los contribuyentes que sí trasladan su
   residencia.
6. **Los 500 euros por contribuyente se suman en `money`, sin redondeo intermedio (ADR 003 §3.b).**
   El importe legal tiene dos decimales y el producto por un entero es exacto: no hay cadena que
   arrastrar en `decimal`, y el único cierre es el tope de la cuota.
7. **Los requisitos del art. 2.11.4 llegan ya depurados.** La residencia del contribuyente en un
   municipio afectado, la edad menor de veinticinco años del hijo en la fecha de devengo, el límite
   de rentas anuales de 8.000 euros y la circunstancia de cursar bachillerato, formación
   profesional o enseñanzas universitarias fuera del municipio son derecho a la deducción, no datos
   del importe: entran resueltos en `eligible_studying_children`, que cuenta solo los hijos que los
   cumplen (ADR 003 §4.2). Las edades se anclan al devengo del impuesto (ADR 003 §1.3), de modo que
   el cómputo de los veinticinco años no se rehace aquí.
8. **Una sola conversión a `money` (ADR 003 §3.d.1).** La cuantía por hijo y el prorrateo del
   art. 2.11.4 se componen en `decimal` y se convierten a `money` una única vez, al final: dos
   productos encadenados sobre `money` redondearían dos veces y desviarían un céntimo el importe que
   la AEAT calcula de una sola vez.
9. **La fracción de reparto se acota en `[0, 1]` por los dos extremos (ADR 003 §3.e.2 y §4.1).**
   Por abajo con `Decimal.max of 0.0, …`, que es además el suelo del resultado; por arriba con un
   `if` explícito, porque la biblioteca estándar de Catala 1.3.2 solo documenta `Decimal.max`, no
   `Decimal.min` (`docs/CATALA_1X_SPEC.md` §2). Una fracción de 1,5 no duplica la deducción y una
   negativa deja el importe en 0,00. La mitad del texto legal es una lectura del llamador: en
   declaración individual entrega `0.5` y en conjunta `1.0`, y el art. 2.11.4 no precisa que el otro
   progenitor tenga derecho a la deducción para que el reparto proceda.

## Texto literal

### Artículo 2. Apartado 11.3. Deducción por traslado de la residencia habitual a un municipio afectado por riesgo de despoblamiento por motivos laborales.

11.3 Por los gastos ocasionados al trasladar la residencia habitual a un municipio afectado por riesgo de despoblamiento por motivos laborales por cuenta ajena o por cuenta propia.

El contribuyente podrá deducirse 500 euros en el periodo impositivo en el que se produzca el cambio de residencia y en el siguiente.

El traslado de la residencia habitual desde cualquier punto de España a un municipio afectado por riesgo de despoblamiento debe venir motivado por la realización de una actividad laboral bien por cuenta ajena o bien por cuenta propia.

Para consolidar el derecho a la deducción, es preciso que el contribuyente permanezca en la nueva residencia habitual durante el año en que se produce el traslado y los tres siguientes.

El incumplimiento de cualquiera de los dos requisitos anteriores dará lugar a la aplicación de lo dispuesto en el artículo 59.2.c) del Reglamento del Impuesto sobre la Renta de las Personas Físicas, aprobado por Real Decreto 439/2007, de 30 de marzo, debiendo el contribuyente añadir a la cuota líquida autonómica o complementaria devengada en el ejercicio en que se hayan incumplido los requisitos, la totalidad de las deducciones indebidamente practicadas, más los intereses de demora a que se refiere el artículo 26.6 de la Ley 58/2003, de 17 de diciembre, General Tributaria.

El importe de la deducción no podrá exceder de la parte autonómica de la cuota íntegra procedente de los rendimientos del trabajo y de actividades económicas del ejercicio en que resulte aplicable la deducción.

Particularidades en caso de tributación conjunta. En el supuesto de tributación conjunta, la deducción de 500 euros se aplicará, en cada uno de los periodos impositivos en que sea aplicable la deducción, por cada uno de los contribuyentes que traslade su residencia en los términos anteriormente contemplados, con el límite de la parte autonómica de la cuota íntegra procedente de rendimientos del trabajo y de actividades económicas que corresponda a los contribuyentes que generen derecho a la aplicación de la deducción.

### Artículo 2. Apartado 11.4. Deducción por gastos de traslado por razón de estudios en municipios afectados por riesgo de despoblamiento.

11.4 Por gastos de traslado por razón de estudios en municipios afectados por riesgo de despoblamiento.

El contribuyente con residencia habitual en municipios afectados por riesgo de despoblamiento podrá deducirse 200 euros por cada hijo estudiante menor de 25 años, que no tenga rentas anuales iguales o superiores a 8.000 euros, que curse estudios de bachillerato, formación profesional o enseñanzas universitarias fuera del municipio. En el caso de tributación individual esta deducción se prorrateará por mitad a cada progenitor.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cantabria.json`, ticket
`W2-CB-14`, huella `37449a8d1883da3ec2b30cc0140cc11266e06e153c2ee54e5932202f9677db55`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CantabriaDepopulationRelocationDeduction:
  # Art. 2.11.3: «El contribuyente podrá deducirse 500 euros en el periodo impositivo en el que se
  # produzca el cambio de residencia y en el siguiente», cuando el traslado a un municipio
  # afectado por riesgo de despoblamiento venga motivado por una actividad laboral por cuenta
  # ajena o propia.
  input moved_to_depopulation_municipality_for_work content boolean
  # Art. 2.11.3, párrafo final: «la deducción de 500 euros se aplicará [...] por cada uno de los
  # contribuyentes que traslade su residencia» en tributación conjunta.
  input relocating_contributors content integer
  # Art. 2.11.3: «El importe de la deducción no podrá exceder de la parte autonómica de la cuota
  # íntegra procedente de los rendimientos del trabajo y de actividades económicas del ejercicio».
  # El Manual 2025 precisa que en declaración conjunta el límite «es único para la declaración en
  # su conjunto [...] y se aplicará al importe total de la deducción (1.000 euros)».
  input regional_gross_tax_from_employment_and_business_income content money
  internal deduction_before_limit content money
  output depopulation_relocation_deduction content money

declaration scope CantabriaDepopulationStudiesDeduction:
  # Art. 2.11.4: «El contribuyente con residencia habitual en municipios afectados por riesgo de
  # despoblamiento podrá deducirse 200 euros por cada hijo estudiante menor de 25 años, que no
  # tenga rentas anuales iguales o superiores a 8.000 euros, que curse estudios de bachillerato,
  # formación profesional o enseñanzas universitarias fuera del municipio».
  input eligible_studying_children content integer
  # Art. 2.11.4: «En el caso de tributación individual esta deducción se prorrateará por mitad a
  # cada progenitor». Fracción acotada en [0, 1].
  input prorated_share content decimal
  internal deduction_amount content decimal
  output depopulation_studies_deduction content money
```

## Implementación

```catala
scope CantabriaDepopulationRelocationDeduction:
  # Art. 2.11.3, párrafo primero y segundo: «500 euros en el periodo impositivo en el que se
  # produzca el cambio de residencia y en el siguiente», acumulados «por cada uno de los
  # contribuyentes que traslade su residencia» en tributación conjunta. El llamador entrega el
  # booleano ya resuelto —traslado motivado por una actividad por cuenta ajena o propia y residencia
  # en un municipio afectado por riesgo de despoblamiento— y lo repite en el ejercicio del cambio y
  # en el siguiente, que son los dos devengos del derecho. Sin supuesto de hecho no hay deducción y
  # se publica 0,00: la regla general no lleva condición negativa (AGENTS.md §1.2).
  #
  # ADR 003 §3.b: 500 euros es un importe legal con dos decimales y el producto por un entero es
  # exacto, así que la suma se hace en `money` sin redondeo intermedio. ADR 003 §4.1 y §4.4: el
  # contador se acota en 0 por abajo para que un valor fuera de dominio no reste cuantía a los
  # contribuyentes que sí trasladan su residencia.
  definition deduction_before_limit equals
    if moved_to_depopulation_municipality_for_work then
      $500.00 * (decimal of Integer.max of (relocating_contributors, 0))
    else
      $0.00

  # Art. 2.11.3, párrafo sexto: «El importe de la deducción no podrá exceder de la parte autonómica
  # de la cuota íntegra procedente de los rendimientos del trabajo y de actividades económicas del
  # ejercicio». El Manual 2025 precisa que en conjunta el límite es único para la declaración en su
  # conjunto, de modo que el tope se aplica una sola vez sobre el total acumulado y no contribuyente
  # a contribuyente. ADR 003 §4.1: el tope se acota por abajo en `$0`, así que una cuota íntegra
  # negativa —dato fuera de dominio del llamador— deja la deducción en 0,00 y nunca la convierte en
  # un importe a ingresar.
  definition depopulation_relocation_deduction equals
    Money.min of
      (deduction_before_limit,
       (Money.max of $0.00, regional_gross_tax_from_employment_and_business_income))
```

```catala
scope CantabriaDepopulationStudiesDeduction:
  # Art. 2.11.4: «200 euros por cada hijo estudiante». Los requisitos —residencia del contribuyente
  # en un municipio afectado, hijo menor de veinticinco años a la fecha de devengo, sin rentas
  # anuales iguales o superiores a 8.000 euros y estudiando bachillerato, formación profesional o
  # enseñanzas universitarias fuera del municipio— llegan ya depurados en el contador (ADR 003
  # §4.2); el módulo no recibe fechas ni rentas y no los rehace.
  #
  # Art. 2.11.4, párrafo segundo: «En el caso de tributación individual esta deducción se
  # prorrateará por mitad a cada progenitor». La fracción se acota en [0, 1] por los dos extremos
  # (ADR 003 §3.e.2): por abajo con `Decimal.max of 0.0, …` y por arriba con un `if`, porque Catala
  # 1.3.2 solo documenta `Decimal.max` (`docs/CATALA_1X_SPEC.md` §2); una fracción de 1,5 no duplica
  # la deducción y una negativa deja el importe en 0,00.
  #
  # ADR 003 §3.d.1: la cuantía por hijo y el prorrateo se componen en `decimal` y la conversión a
  # `money` es única, al final; dos productos encadenados sobre `money` redondearían dos veces.
  definition deduction_amount equals
    (200.00 * (decimal of Integer.max of (eligible_studying_children, 0)))
    * (Decimal.max of 0.0,
       (if prorated_share > 1.0 then 1.0 else prorated_share))

  # Art. 2.11.4: el único redondeo de la cadena, al convertir el importe ya prorrateado a `money`.
  # El suelo en `$0` cubre un contador y una fracción negativos fuera de dominio (ADR 003 §4.1): la
  # deducción en cuota nunca es negativa y se queda en 0,00.
  definition depopulation_studies_deduction equals
    $1.00 * (Decimal.max of 0.0, deduction_amount)
```
