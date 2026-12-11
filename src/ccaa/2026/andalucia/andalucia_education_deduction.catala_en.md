> Module Andalucia_education_deduction
> Using Fiscal_types

# Ley 5/2021, de 20 de octubre (Andalucía) — Artículos 15 y 60: deducción autonómica por gastos
# educativos y obligaciones formales

Texto literal copiado sin modificar de `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`
(`BOE-A-2021-17915`, commit `feeb17585f1e3df312b83aae43ad8f81ce6f41f2`, fijado en
`sources/MANIFEST.json`): Ley 5/2021, de 20 de octubre, de Tributos Cedidos de la Comunidad Autónoma
de Andalucía. Se copia la redacción vigente en 2026 y se omite la nota `<small>` de consolidación que
documenta la entrada del apartado 2 bis (disposición final 11.2 de la Ley 1/2022, de 27 de diciembre),
que no forma parte del texto articulado; `sources/README.md` confirma que el fichero está consolidado
a 2026-01-01 y que la norma no contiene redacción con efectos 1 de enero de 2027.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-06`, huella
`69dd1ecaa044a308ad124a38416851cd69d0eef14802f31c8416f0701b124587`) y se reproduce aquí sin cambios:

```catala-metadata
declaration scope AndaluciaEducationExpensesDeduction:
  # Art. 15.1: 15 % de las cantidades satisfechas en el período por gastos de enseñanza
  # escolar o extraescolar de idiomas, de informática o de ambas, con un máximo de 150
  # euros anuales por cada descendiente. Un elemento por descendiente con derecho al
  # mínimo por descendientes (art. 15.3) y por el gasto que este declarante ha satisfecho
  # (art. 15.5), porque el tope es por descendiente (ADR 004 §8).
  input descendant_education_expenses content list of money
  # Art. 15.4: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal coefficient content decimal
  internal maximum_deduction_per_descendant content money
  # Cada sumando se acota en $0 y en su tope antes de sumar (ADR 003 §4.1 y §3.d.1).
  internal deduction_per_descendant content list of money
  output education_expenses_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **La cualificación del gasto es del llamador (art. 15.2 y 15.2 bis).** El apartado 2 define los
   gastos de enseñanza escolar como las cantidades satisfechas a los centros docentes «en la
   proporción correspondiente a dichas materias o asignaturas», proporción que se determina «en
   función del número total de horas lectivas»; el 2 bis hace lo propio con los gastos
   extraescolares (academias, escuelas oficiales de idiomas y clases particulares de personas dadas
   de alta en el IAE). Ni el número de horas lectivas ni el alta en el IAE están en `sources/`: cada
   elemento de `descendant_education_expenses` es el importe **que ya da derecho a la deducción**
   tras aplicar esa proporción y esa calificación (ADR 003 §4.2), y el módulo no lo reparte ni lo
   recalifica.

2. **Un elemento por descendiente, no un importe agregado (art. 15.1 y 15.3).** El tope de 150 euros
   es «por cada descendiente», así que la lista trae un elemento por descendiente con derecho al
   mínimo por descendientes del art. 58 LIRPF, tal como exige el apartado 3. Con un único importe
   agregado no se podría aplicar el tope a cada descendiente por separado: con gastos de 1.000,00 y
   100,00 euros el agregado acotaría en 150,00 y el reparto por descendiente da 150,00 + 15,00 =
   165,00 (ADR 004 §8, misma cuestión en el art. 5.Veinticinco de Galicia). La lista llega ya
   depurada: el llamador excluye a los descendientes que no generan el mínimo estatal.

3. **El tope se aplica a lo que ha satisfecho este declarante (art. 15.5).** «Tendrá derecho a aplicar
   esta deducción quien satisfaga de forma efectiva los gastos. Cuando haya más de un contribuyente
   con derecho […], la misma se aplicará sobre la base de las cantidades que cada declarante hubiera
   satisfecho, con el límite máximo de deducción previsto en el apartado 1»: cada declarante aplica
   el tope entero de 150 euros sobre el gasto que él ha pagado de cada descendiente, sin repartir el
   tope entre los declarantes (ADR 005 §3, con la misma redacción en el art. 10.4). El reparto de los
   pagos con dinero ganancial es un hecho del llamador.

4. **Redondeo único por sumando (ADR 003 §3.c.1, §3.d.1 y `AGENTS.md` §5.4).** El 15 % de cada gasto
   se compone en `decimal` y se convierte a `money` una sola vez, con `$1.00 * (…)`; la suma de la
   lista la hace `Money.sum` sobre céntimos ya exactos, de modo que no hay dos productos ni dos
   divisiones encadenadas sobre `money`.

5. **Acotación en `$0` y en el tope antes de sumar (ADR 003 §4.1 y §3.d.1).** Toda deducción en cuota
   es una minoración y nunca es negativa, de modo que un gasto negativo —entrada fuera de dominio
   que el ticket declara con la clase `negative_money`— aporta `$0` en lugar de restar del resto de
   los descendientes. El orden de los dos acotados reproduce el del precepto: primero el 15 % de lo
   satisfecho y después el máximo por descendiente.

6. **El límite de renta del art. 15.4 se mide sobre la suma de las dos bases y depende de la
   modalidad.** «No sea superior a 80.000 euros en caso de tributación individual o a 100.000 euros en
   caso de tributación conjunta»: «no sea superior» es `<=` (ADR 003 §1.1), así que 80.000,00 euros
   exactos en individual y 100.000,00 en conjunta dan derecho, y un céntimo más lo retira. Una base
   imponible general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): el
   límite se cumple igual y no se recorta.

7. **Sin derecho, importe cero: regla base y excepción positiva.** La deducción se modela como las de
   `Andalucia_housing_deductions` y `Andalucia_birth_and_adoption_deductions`: una regla base de
   importe cero —el supuesto en que no se cumple el límite de renta del art. 15.4— y la concesión
   como excepción de la anterior bajo la condición positiva `income_limit_met`. Así no aparece ningún
   `not` en `under condition` (`AGENTS.md` §1.2 y `docs/CATALA_1X_SPEC.md` §3.3).

8. **La justificación documental del art. 15.6 no se modela.** El apartado remite al art. 60, que
   obliga a conservar los justificantes y habilita a la Consejería para establecer obligaciones
   específicas: es un hecho acreditado del llamador y ningún precepto fijado convierte la tenencia del
   justificante en un requisito cuyo incumplimiento reduzca el importe. El art. 60 se transcribe
   abajo por ser el precepto al que remite el ticket.

## Artículo 15. Deducción autonómica por gastos educativos.

1\. Los contribuyentes tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción del 15% de las cantidades satisfechas en el periodo impositivo por los gastos de enseñanza escolar o extraescolar de idiomas, de informática o de ambas, con un máximo de 150 euros anuales por cada descendiente.

2\. Se considerarán gastos de enseñanza escolar de idiomas, de informática, o de ambas, las cantidades satisfechas a los centros docentes en concepto de gastos de escolaridad, en la proporción correspondiente a dichas materias o asignaturas, así como a aquellas que sean impartidas en un idioma extranjero. Dicha proporción se determinará en función del número total de horas lectivas que dichas materias o asignaturas representen en el conjunto de horas lectivas del curso escolar.

2 bis. Se considerarán gastos de enseñanza extraescolar de idiomas, de informática, o de ambas, las cantidades satisfechas en contraprestación por los servicios de enseñanza de dichas materias prestados por otro tipo de centros no comprendidos en el apartado 2, ya sean privados o públicos, oficiales o no, tales como las academias y las escuelas oficiales de idiomas. También tendrán dicha consideración las cantidades abonadas a personas físicas, dadas de alta en el correspondiente epígrafe del impuesto sobre actividades económicas (IAE), en contraprestación por clases particulares que se impartan sobre dichas materias en domicilios particulares o en lugares no destinados u organizados específicamente a tal fin.

3\. Esta deducción se aplicará respecto de aquellos descendientes por los que se tenga derecho al mínimo por descendiente regulado en la normativa estatal del impuesto sobre la renta de las personas físicas.

4\. Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases imponibles general y del ahorro no sea superior a 80.000 euros en caso de tributación individual o a 100.000 euros en caso de tributación conjunta.

5\. Tendrá derecho a aplicar esta deducción quien satisfaga de forma efectiva los gastos. Cuando haya más de un contribuyente con derecho a la aplicación de la deducción, la misma se aplicará sobre la base de las cantidades que cada declarante hubiera satisfecho, con el límite máximo de deducción previsto en el apartado 1.

6\. El derecho a disfrutar de la deducción se justificará de acuerdo con lo previsto en el artículo 60.

El apartado 1 fija la magnitud —el 15 % de las cantidades satisfechas en el período por gastos de
enseñanza escolar o extraescolar de idiomas, de informática o de ambas— y su techo de 150 euros
anuales por descendiente; el apartado 2 y el 2 bis califican el gasto y fijan la proporción por horas
lectivas, que el llamador aporta resuelta; el apartado 3 limita el universo de descendientes a los que
generan el mínimo estatal por descendientes; el apartado 4 somete el derecho a la suma de las bases
imponibles; el apartado 5 atribuye la deducción a quien paga y confirma que el tope del apartado 1
opera sobre lo que cada declarante ha satisfecho; y el apartado 6 remite la justificación al art. 60.
El tipo del 15 % se aplica sobre el gasto y el tope se aplica después, ya en céntimos: el techo es un
importe legal en `money`, no un umbral de comparación con una base.

```catala
scope AndaluciaEducationExpensesDeduction:
  # Art. 15.4: «cuando la suma de las bases imponibles general y del ahorro no sea superior a 80.000
  # euros en caso de tributación individual o a 100.000 euros en caso de tributación conjunta». «No
  # sea superior» es `<=` (ADR 003 §1.1): 80.000,00 euros exactos en individual y 100.000,00 en
  # conjunta dan derecho a la deducción, y un céntimo más la retira. El precepto fija un umbral
  # distinto para cada modalidad, así que no se aplica un único tope por declaración. Una base
  # imponible general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la
  # suma se cumple igual y no se recorta.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $80,000.00
    else (general_tax_base + savings_tax_base) <= $100,000.00

  # Art. 15.1: «una deducción del 15% de las cantidades satisfechas en el periodo impositivo por los
  # gastos de enseñanza escolar o extraescolar de idiomas, de informática o de ambas». El tipo se
  # arrastra en `decimal` para que el único redondeo sea el del producto de cada descendiente.
  definition coefficient equals 15%

  # Art. 15.1: «con un máximo de 150 euros anuales por cada descendiente». Es el techo de cada
  # sumando, no el de la deducción entera: con dos descendientes que agoten su tope la deducción es de
  # 300 euros (ADR 004 §8).
  definition maximum_deduction_per_descendant equals $150.00

  # Art. 15.1, 15.3 y 15.5: el 15 % del gasto satisfecho por este declarante en cada descendiente con
  # derecho al mínimo estatal, acotado en `$0` y en su tope antes de sumar (ADR 003 §4.1 y §3.d.1).
  # La cadena se compone en `decimal` y se convierte a `money` una sola vez con `$1.00 * (…)`, de modo
  # que no hay dos productos encadenados sobre `money`. El `Money.max` deja en `$0` un gasto negativo
  # —entrada fuera de dominio, clase `negative_money` del ticket— para que no reste de los demás
  # descendientes, y el `Money.min` aplica el tope del apartado 1 a cada descendiente por separado,
  # nunca a la suma (art. 15.5 y ADR 005 §3).
  definition deduction_per_descendant equals
    map each expense among descendant_education_expenses to
      Money.min of maximum_deduction_per_descendant,
        (Money.max of $0, ($1.00 * (coefficient * (decimal of expense))))

  # Art. 15.4: sin bases imponibles dentro del límite no hay derecho a la deducción. Es la regla base
  # del importe y la concede la excepción positiva de abajo, sin ningún `not` (AGENTS.md §1.2).
  label no_right_to_education_expenses_deduction_art_15_4
  definition education_expenses_deduction equals $0

  # Art. 15.1 a 15.5: la deducción es la suma de los importes por descendiente, cada uno ya acotado en
  # `$0` y en sus 150 euros. La suma se hace sobre céntimos exactos (ADR 003 §3.d.1) y no puede ser
  # negativa porque ningún sumando lo es (ADR 003 §4.1).
  label education_expenses_deduction_art_15_1
  exception no_right_to_education_expenses_deduction_art_15_4
  definition education_expenses_deduction
  under condition income_limit_met
  consequence equals Money.sum of deduction_per_descendant
```

## Artículo 60. Obligaciones formales.

1\. Los contribuyentes del impuesto sobre la renta de las personas físicas estarán obligados a conservar durante el plazo máximo de prescripción los justificantes y documentos que acrediten el derecho a disfrutar de las deducciones de la cuota íntegra autonómica que se contemplan en la presente Ley y que hayan aplicado en sus declaraciones por dicho impuesto.

2\. Mediante orden del titular de la Consejería competente en materia de Hacienda podrán establecerse obligaciones específicas de justificación, destinadas al control de las deducciones a que se refiere el apartado anterior.

El artículo no fija ningún importe ni condición cuyo incumplimiento reduzca la deducción del art. 15:
impone conservar los justificantes y habilita a la Consejería para desarrollar la justificación por
orden. Por eso no tiene *scope* propio y la acreditación documental entra como hecho del llamador, en
los términos de la decisión 8.
