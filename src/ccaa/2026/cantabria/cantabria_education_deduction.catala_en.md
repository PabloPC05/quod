> Module Cantabria_education_deduction
> Using Fiscal_types

# W2-CB-07 — Deducción por gastos de educación: libros de texto y enseñanza de idiomas extraescolar (art. 2.13 [Sic])

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md`
(`BOCT-c-2008-90028`, commit `b0a707d5bcda0b0fbd8c44276ecee5cce047b603`, fijado en
`sources/MANIFEST.json`), líneas 342-353: Decreto Legislativo 62/2008, de 19 de junio, por el que se
aprueba el texto refundido de la Ley de Medidas Fiscales en materia de Tributos cedidos por el Estado.

El fichero fijado numera dos apartados consecutivos con el mismo «13»: el primero —«13.» de las
líneas 338-340— es la deducción para mitigar el impacto de la inflación en la adquisición de
productos básicos, que solo rige en el período impositivo 2022 y queda fuera del ejercicio 2026 que
modela este módulo; el segundo —«13 [Sic].» de las líneas 342-353— es el que el ticket fija. La
consolidación del BOCT marca el segundo con «[Sic]» y la cita del ticket conserva la marca para no
confundir los dos apartados.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-07`, huella
`4d6f47d63544d0ee84519ac82aff04c6f5eec5c6b0150baf56e0c1ab558e7797`) y se reproduce aquí sin cambios:

```catala-metadata
declaration scope CantabriaEducationDeduction:
  # Art. 2.13 [Sic]: «El 100 por ciento de las cantidades satisfechas por los gastos destinados a
  # la adquisición de libros de texto editados para las enseñanzas obligatorias» y «El 15 por
  # cien de las cantidades satisfechas [...] por la enseñanza de idiomas como actividad
  # extraescolar». La suma de las dos deducciones no puede ser superior a 200 euros por unidad
  # familiar.
  input textbook_expenses_paid content money
  input extracurricular_language_expenses_paid content money
  # Art. 2.13 [Sic]: «prorrateándose por mitad para cada progenitor en caso de declaración
  # individual». Fracción acotada en [0, 1].
  input prorated_share content decimal
  internal education_deduction_before_cap content decimal
  internal deduction_amount content decimal
  output education_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Los dos tipos se arrastran en `decimal` y la conversión a `money` es única.** El precepto
   describe una sola magnitud —la suma de las dos cantidades deducidas, acotada y repartida—, así
   que la cadena entera se compone en `decimal` y se redondea una sola vez en el último paso
   (ADR 003 §3.c.1 y §3.d.1). El 100 por ciento de los libros no necesita producto: el importe
   satisfecho entra en la suma tal cual, ya expresado en céntimos por ser `money`.

2. **El tope de 200 euros es conjunto, por unidad familiar y se aplica a la suma.** «La suma de las
   dos deducciones anteriores no podrá ser superior a 200 euros por unidad familiar»: hay un solo
   techo para el 100 por ciento de los libros y el 15 por ciento de los idiomas, no uno por cada
   deducción ni uno por cada hijo o descendiente. Se aplica sobre la suma de los dos sumandos, que
   es el orden del párrafo, y antes del reparto.

3. **El reparto por mitad es una fracción en `[0, 1]` que llega resuelta.** «prorrateándose por
   mitad para cada progenitor en caso de declaración individual»: el *scope* recibe la fracción que
   corresponde a este declarante —`1.0` en tributación conjunta y para el progenitor que declara
   solo, `0.5` en la declaración individual de cada progenitor— sin decidir la modalidad de
   tributación ni el número de contribuyentes con derecho. La fracción se acota en `[0, 1]` para que
   un dato fuera de dominio no eleve la deducción por encima de sus 200 euros ni la vuelva negativa
   (ADR 003 §4.4).

4. **Suelo en `$0` para cada sumando por separado.** Toda deducción en cuota es una minoración y su
   importe nunca es negativo (ADR 003 §4.1): un gasto negativo —la clase de entrada `negative_money`
   del ticket— aporta `$0` en lugar de restar de la otra deducción, y el suelo se aplica a cada
   sumando antes de la suma, no solo al resultado.

5. **La base son las cantidades justificadas y pagadas por medios distintos del efectivo.** El
   párrafo tercero exige factura y pago mediante tarjeta de crédito o débito, transferencia
   bancaria, cheque nominativo o ingreso en cuenta, y excluye en todo caso las entregas de dinero en
   efectivo: es un hecho acreditado del llamador, que entrega los importes ya depurados (ADR 003
   §4.2).

6. **La calificación del gasto es del llamador.** El guion segundo del párrafo segundo exige que la
   enseñanza de idiomas sea «actividad extraescolar», que se reciba «durante las etapas
   correspondientes a la enseñanza obligatoria» por hijos o descendientes y que se preste en centros
   docentes, en otros centros públicos o privados o por personas físicas dadas de alta en el epígrafe
   del IAE. Ni la etapa educativa ni el alta en el IAE están en el texto fijado como datos del
   contribuyente: cada importe entra en el *scope* ya calificado y atribuido a este declarante
   (ADR 003 §4.2).

7. **Sin regla base ni excepción: el artículo no somete la deducción a ningún requisito de renta.**
   A diferencia de la deducción por familia monoparental del art. 2.9, el art. 2.13 [Sic] no fija un
   límite de base liquidable ni un supuesto que retire el derecho, de modo que no hay `label` ni
   `exception` que encadenar (`AGENTS.md` §1.2) y la deducción se define con una sola regla.

## Artículo 2.13 [Sic]. Deducción por gastos de educación.

13 [Sic]. Deducción por gastos de educación.

El contribuyente podrá deducirse:

– El 100 por ciento de las cantidades satisfechas por los gastos destinados a la adquisición de libros de texto editados para las enseñanzas obligatorias cursada por sus hijos o descendientes.

– El 15 por cien de las cantidades satisfechas durante el período impositivo, por la enseñanza de idiomas como actividad extraescolar, recibida por sus hijos o descendientes durante las etapas correspondientes a la enseñanza obligatoria en centros docentes, u otros centros públicos o privados o por personas físicas dadas de alta en el correspondiente epígrafe del impuesto sobre actividades económicas.

La suma de las dos deducciones anteriores no podrá ser superior a 200 euros por unidad familiar, prorrateándose por mitad para cada progenitor en caso de declaración individual.

La base de esta deducción estará constituida por las cantidades justificadas con factura y satisfechas mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que presten los servicios. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

```catala
scope CantabriaEducationDeduction:
  # Art. 2.13 [Sic], párrafo segundo, guiones primero y segundo: «El 100 por ciento de las cantidades
  # satisfechas por los gastos destinados a la adquisición de libros de texto editados para las
  # enseñanzas obligatorias» y «El 15 por cien de las cantidades satisfechas durante el período
  # impositivo, por la enseñanza de idiomas como actividad extraescolar». Cada sumando se acota en
  # `$0` por separado —un gasto negativo no resta de la otra deducción (ADR 003 §4.1)— y los dos se
  # componen en `decimal` para que la conversión a `money` sea única (ADR 003 §3.c.1 y §3.d.1). El
  # 100 por ciento de los libros no lleva producto: el importe satisfecho entra en la suma tal cual,
  # ya en céntimos por ser `money`.
  definition education_deduction_before_cap equals
    (decimal of (Money.max of $0, textbook_expenses_paid))
    + (15% * (decimal of (Money.max of $0, extracurricular_language_expenses_paid)))

  # Art. 2.13 [Sic], párrafo cuarto: «La suma de las dos deducciones anteriores no podrá ser superior
  # a 200 euros por unidad familiar, prorrateándose por mitad para cada progenitor en caso de
  # declaración individual». El tope es uno solo y se aplica sobre la suma —no a cada deducción por
  # separado ni a cada hijo— y va antes del reparto, que es el orden del párrafo. La fracción de
  # reparto se acota en `[0, 1]` para que un dato fuera de dominio no eleve la deducción por encima
  # de sus 200 euros ni la vuelva negativa (ADR 003 §4.4): con el suelo de cada sumando y la fracción
  # no negativa, `deduction_amount` nunca es negativo (ADR 003 §4.1).
  definition deduction_amount equals
    (Decimal.min of 200.00, (education_deduction_before_cap))
    * (Decimal.min of 1.00, (Decimal.max of prorated_share, 0.00))

  # Art. 2.13 [Sic], párrafos segundo a cuarto: el importe ya acotado y repartido se convierte a
  # `money` una sola vez, en el último paso de la cadena (ADR 003 §3.c.1 y §3.d.1), con el redondeo
  # al céntimo alejándose de cero de `money` (`src/core/fiscal_types.catala_en.md` §4).
  definition education_deduction equals $1.00 * deduction_amount
```
