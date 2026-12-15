> Module LaRioja_sport_and_ela_deductions
> Using Fiscal_types

# W2-LR-12 — La Rioja: deducción por el ejercicio físico y la práctica deportiva y deducción
# destinada a los enfermos de ELA (art. 32.17 y 32.18)

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md`
(`BOE-A-2017-13750`, commit `6342b51e829deabc0e0147bf848b84ec08e7c152`, fijado en
`sources/MANIFEST.json`): Ley 10/2017, de 27 de octubre, por la que se consolidan las disposiciones
legales de la Comunidad Autónoma de La Rioja en materia de impuestos propios y tributos cedidos. Se
copian los dos preceptos en la redacción vigente en 2026 y se omiten las notas de consolidación, que
no forman parte del texto articulado y que el intérprete de Catala 1.3.2 leería como directiva de
módulo porque empiezan por `>`.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-12`, huella
`ad7d47586da417dd3d6d469be2cb9d30ddf65f718bd7754e3990fe9d003139be`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration structure LaRiojaSportExpense:
  # Art. 32.17: «los gastos del contribuyente, del cónyuge y de aquellas personas que den derecho a
  # la aplicación del mínimo personal y familiar en servicios relativos al ejercicio físico y la
  # práctica deportiva»: un importe por cada una de esas personas.
  data amounts_paid content money
  # Art. 32.17: «una deducción del 30 % o del 100 % en el caso de mayores de 65 años y de quienes
  # acrediten un grado de discapacidad igual o superior al 33 %».
  data beneficiary_over_65 content boolean
  data beneficiary_disability_level content Fiscal_types.DisabilityLevel

declaration scope LaRiojaSportDeduction:
  # Art. 32.17: «El límite máximo de esta deducción será 300 euros anuales. Cuando varios
  # contribuyentes tengan derecho a la aplicación de esta deducción, las cantidades satisfechas y
  # el límite de la misma se prorratearán por partes iguales».
  input expenses content list of LaRiojaSportExpense
  input accrual_date content date
  # Contribuyentes con derecho a la deducción. Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal expense_amounts content list of decimal
  output sport_deduction content money

declaration scope LaRiojaElaDeduction:
  # Art. 32.18: «Los gastos del contribuyente, del cónyuge, y de aquellas personas que den derecho
  # a la aplicación del mínimo personal y familiar relacionados con el diagnóstico y tratamiento
  # de la esclerosis lateral amiotrófica darán derecho a una deducción del 50 %. El límite máximo
  # de esta deducción será 2.000 euros anuales»; «las cantidades satisfechas y el límite de la
  # misma se prorratearán por partes iguales».
  input amounts_paid content money
  # Contribuyentes con derecho a la deducción. Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal deduction_before_proration content decimal
  output ela_deduction content money
```

Cada *scope* publica el importe de **su** deducción y no la suma de las dos. La compatibilidad entre
deducciones autonómicas, la suma y su aplicación a la cuota líquida autonómica son del ticket de
cierre de la comunidad (ADR 004 §2); el llamador entrega a cada *scope* sus propios importes.

Decisiones de modelado que la letra del precepto no cierra y que se aplican aquí:

1. **El porcentaje es de cada persona, no de la declaración (art. 32.17).** El precepto enumera tres
   sujetos cuyos gastos dan derecho —el contribuyente, el cónyuge y quienes dan derecho al mínimo
   personal y familiar— y predica de esos gastos el «30 % o el 100 %». Por eso `expenses` es una
   lista con un importe por persona y la condición que eleva el porcentaje se declara por persona,
   mientras que el tope de 300 euros es único por declaración y se prorratea, como dice el párrafo
   segundo.

2. **«Mayores de 65 años» es `completed_age >= 65` a la fecha de devengo (ADR 002).** La
   `catala-metadata` congelada no recibe fecha de nacimiento: entrega el booleano
   `beneficiary_over_65` ya resuelto por el llamador con la edad cumplida a la fecha de devengo del
   período. El *scope* no recalcula la edad y documenta el contrato en el comentario de la entrada.

3. **«Grado de discapacidad igual o superior al 33 %» es `Fiscal_types.DisabilityLevel` distinto de
   `None`.** La enumeración del art. 60.3 LIRPF es la que usa todo Quod: `None` es el grado que no
   llega al 33 %, `Between33And65` el primero que lo alcanza y `AtLeast65` el siguiente. El precepto
   riojano no distingue escalones por encima del 33 %, así que los dos grados acreditados cobran el
   100 %.

4. **Porcentaje y prorrateo se arrastran en `decimal` y se convierten a `money` una sola vez (ADR 003
   §3.d.1).** El producto del porcentaje, el prorrateo «por partes iguales» del importe y el del
   tope se hacen en `decimal`; encadenarlos sobre `money` redondearía dos veces y se apartaría del
   céntimo de la AEAT. Las dos magnitudes del `Money.min`, el tope de 300 (o 2.000) euros por la
   fracción de reparto y el importe prorrateado, comparten la misma fracción `share` y cada una se
   convierte a `money` una sola vez, de modo que el reparto no añade ningún redondeo previo a la
   comparación. Las dos formulaciones coinciden al céntimo —`Money.min` y el redondeo son monótonos,
   así que `min(redondeo(T ÷ n); redondeo(D ÷ n))` es `redondeo(min(T; D) ÷ n)`—, como comprueban los
   casos de reparto entre tres y siete contribuyentes del test del Coder; se adopta esta porque no
   deja ningún importe intermedio de reparto en `money` y usa la misma fracción `share` para las dos
   magnitudes.

5. **El tope es un importe legal en `money` y se aplica con `Money.min`, no con una comparación (ADR
   003 §3.b).** Por debajo del tope la deducción es el porcentaje exacto del gasto —el 30 % de 999,90
   euros son 299,97 y se cobran íntegros— y a partir de él la deducción es el tope: el 30 % de 1.000,10
   euros serían 300,03 y la deducción es 300,00. El tope se prorratea igual que las cantidades
   satisfechas porque el párrafo segundo manda prorratear «las cantidades satisfechas y el límite de
   la misma».

6. **Suelo `$0` en cada sumando y en la salida (ADR 003 §4.1).** Una cantidad satisfecha negativa es
   un dato fuera de dominio del llamador y no puede producir ni un sumando negativo ni una deducción
   negativa en la cuota. El importe de cada persona se acota antes de aplicar el porcentaje y la
   salida se acota después del tope.

7. **Divisor a salvo de cero (ADR 003 §4.4).** `taxpayers_sharing_deduction` tiene la precondición
   `>= 1`; el *scope* la blinda con `Integer.max of (…, 1)` para que un cero fuera de contrato no
   divida por cero (clase `zero_divisor` del ticket) en lugar de enmascarar la precondición.

8. **«Con efectos desde el 1 de enero de 2023» es un umbral de fecha, no una nota (art. 32.17).** La
   deducción no existe en los períodos anteriores, así que la regla base del importe es cero y la
   concede una `exception` bajo la condición positiva `accrual_date >= |2023-01-01|`, sin ningún
   `not` (`AGENTS.md` §1.2). El 1 de enero de 2023 es el primer día con derecho (ADR 003 §1.1).

9. **Los hechos del art. 32.17 que no son magnitudes del impuesto son del llamador (ADR 003 §4.2).**
   Que los servicios sean de las letras a) a d), que estén originados en el período impositivo, que
   se hayan prestado en La Rioja y que estén justificados con factura completa u ordinaria —nunca
   simplificada— no se comprueba aquí: llegan depurados en `amounts_paid`.

10. **El art. 32.18 no tiene límite de renta, ni de edad, ni escala de grado.** Sus dos únicos
    parámetros son el 50 % del gasto y el tope de 2.000 euros, los dos prorrateados «por partes
    iguales». Los conceptos de las letras a) a c) y la factura completa u ordinaria son, otra vez,
    hechos que el llamador entrega ya resueltos.

## Artículo 32.17. Deducción para fomentar el ejercicio físico y la práctica deportiva.

17\. Deducción para fomentar el ejercicio físico y la práctica deportiva.

Con efectos desde el 1 de enero de 2023, los gastos del contribuyente, del cónyuge y de aquellas personas que den derecho a la aplicación del mínimo personal y familiar en servicios relativos al ejercicio físico y la práctica deportiva darán derecho a una deducción del 30 % o del 100 % en el caso de mayores de 65 años y de quienes acrediten un grado de discapacidad igual o superior al 33 %. El límite máximo de esta deducción será 300 euros anuales.

Cuando varios contribuyentes tengan derecho a la aplicación de esta deducción, las cantidades satisfechas y el límite de la misma se prorratearán por partes iguales.

Exclusivamente darán derecho a esta deducción las cantidades desembolsadas por los siguientes servicios relativos al ejercicio físico y la práctica deportiva:

a) Los prestados en gimnasios e instalaciones deportivas.

b) Los prestados por las entidades inscritas en el Registro del Deporte de La Rioja.

c) Las clases para la práctica del deporte o la educación física.

d) Las licencias federativas emitidas por una federación riojana.

Asimismo, será necesario que los servicios estén originados en el periodo impositivo y sean realizados en el ámbito territorial de La Rioja.

Esta deducción quedará condicionada a su justificación documental mediante la correspondiente factura completa u ordinaria, en los términos previstos por la legislación sobre las obligaciones de facturación, sin que en ningún caso tenga tal condición la factura simplificada.

El apartado fija un porcentaje alternativo sobre el gasto de cada uno de los tres sujetos
—contribuyente, cónyuge y personas que dan derecho al mínimo personal y familiar—, sin acumular las
dos circunstancias que lo elevan al 100 %, y un tope anual único por declaración. El párrafo segundo
reparte por partes iguales tanto las cantidades satisfechas como el límite cuando varios
contribuyentes tienen derecho a la misma deducción; el reparto de los gastos entre ellos y la
identificación de los servicios que dan derecho son del llamador. La entrada en vigor del precepto
el 1 de enero de 2023 se modela como condición de la fecha de devengo, porque ningún período
anterior devenga la deducción.

```catala
scope LaRiojaSportDeduction:
  # Art. 32.17, párrafo primero: «los gastos del contribuyente, del cónyuge y de aquellas personas
  # que den derecho a la aplicación del mínimo personal y familiar en servicios relativos al
  # ejercicio físico y la práctica deportiva». Contrato de `expenses`: un elemento por cada una de
  # esas personas, con `amounts_paid` ya depurado por el llamador —solo los servicios de las letras
  # a) a d), originados en el período impositivo, prestados en el ámbito territorial de La Rioja y
  # justificados con factura completa u ordinaria— y con la condición de edad y el grado de
  # discapacidad acreditados de esa misma persona.
  #
  # «una deducción del 30 % o del 100 % en el caso de mayores de 65 años y de quienes acrediten un
  # grado de discapacidad igual o superior al 33 %»: el 100 % se concede con
  # `beneficiary_over_65` —la edad cumplida a la fecha de devengo la resuelve el llamador con el
  # ADR 002, `completed_age >= 65`— o con cualquier grado acreditado, porque `DisabilityLevel.None`
  # es precisamente el grado que no llega al 33 % y `Between33And65` el primero que lo alcanza. Las
  # dos circunstancias son alternativas y no se suman: quien cumple las dos cobra el 100 % una sola
  # vez, como en el art. 32.10 de la misma ley (ADR 006 §10).
  #
  # El importe de cada persona se queda en `decimal`, con el suelo `$0` sobre la cantidad satisfecha
  # (ADR 003 §4.1) para que el único redondeo de la deducción sea el de la conversión final en la
  # salida (ADR 003 §3.d.1).
  definition expense_amounts equals
    map each expense among expenses to
      ((if expense.beneficiary_over_65
            or expense.beneficiary_disability_level = Between33And65
            or expense.beneficiary_disability_level = AtLeast65
        then 1.00
        else 0.30)
       * (decimal of (Money.max of $0, expense.amounts_paid)))

  # Art. 32.17, párrafo primero: «Con efectos desde el 1 de enero de 2023, los gastos … darán derecho
  # a una deducción». En los períodos que se devengan antes de ese día la deducción no existe, de
  # modo que la regla base del importe es cero y la concede la excepción positiva de abajo, sin
  # ningún `not` (AGENTS.md §1.2). El 1 de enero de 2023 es el primer día con derecho
  # (ADR 003 §1.1) y la fecha de devengo del período la publica `TaxPeriod` (W1-01).
  label no_right_to_sport_deduction_before_2023_01_01
  definition sport_deduction equals $0

  # Art. 32.17, párrafos primero y segundo: la suma de los importes de cada persona ya compuestos en
  # `expense_amounts`, prorrateada «por partes iguales» cuando varios contribuyentes tienen derecho a
  # esta misma deducción, y el tope de 300 euros, prorrateado igual y aplicado después del reparto
  # con `Money.min` (ADR 003 §3.b): por debajo del tope se cobra el porcentaje exacto del gasto y a
  # partir de él la deducción es el tope. Las dos magnitudes que se comparan —el tope prorrateado y
  # el importe prorrateado— se componen en `decimal` sobre la misma fracción de reparto y se
  # convierten a `money` una sola vez cada una (ADR 003 §3.d.1 y decisión 4): el tope no se reparte en
  # `money`, porque el producto sobre `money` redondearía a céntimos antes del `Money.min`. El
  # divisor se acota a 1 porque el contrato garantiza `>= 1` y un cero fuera de dominio no debe
  # dividir por cero (clase `zero_divisor`, ADR 003 §4.4). El suelo `$0` cubre una cantidad
  # satisfecha negativa (ADR 003 §4.1).
  label sport_deduction_art_32_17
  exception no_right_to_sport_deduction_before_2023_01_01
  definition sport_deduction
  under condition accrual_date >= |2023-01-01|
  consequence equals
    let share equals
      1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1))) in
    Money.max of $0,
      (Money.min of
        ($1.00 * (300.00 * share)),
        ($1.00 * ((Decimal.sum of expense_amounts) * share)))
```

## Artículo 32.18. Deducción destinada a los enfermos de ELA.

18\. Deducción destinada a los enfermos de ELA.

Los gastos del contribuyente, del cónyuge, y de aquellas personas que den derecho a la aplicación del mínimo personal y familiar relacionados con el diagnóstico y tratamiento de la esclerosis lateral amiotrófica darán derecho a una deducción del 50 %. El límite máximo de esta deducción será 2.000 euros anuales.

Cuando varios contribuyentes tengan derecho a la aplicación de esta deducción, las cantidades satisfechas y el límite de la misma se prorratearán por partes iguales.

Exclusivamente darán derecho a esta deducción las cantidades desembolsadas por los siguientes conceptos:

a) Los servicios prestados por profesionales sanitarios.

b) Los tratamientos sanitarios prescritos por profesionales sanitarios.

c) Los destinados a paliar los síntomas de la enfermedad.

Esta deducción quedará condicionada a su justificación documental mediante la correspondiente factura completa u ordinaria, en los términos previstos por la legislación sobre las obligaciones de facturación, sin que en ningún caso tenga tal condición la factura simplificada.

El apartado concede la mitad de los gastos del contribuyente, del cónyuge y de las personas que dan
derecho al mínimo personal y familiar, con un tope anual de 2.000 euros y el mismo reparto por partes
iguales del párrafo segundo del art. 32.17. No hay límite de renta ni exigencia de grado de
discapacidad. El precepto limita los conceptos que dan derecho y exige factura completa u ordinaria:
las dos cosas llegan depuradas en `amounts_paid` y el *scope* solo aplica el porcentaje, el
prorrateo y el tope, con el suelo en cero.

```catala
scope LaRiojaElaDeduction:
  # Art. 32.18, párrafo primero: «Los gastos del contribuyente, del cónyuge, y de aquellas personas
  # que den derecho a la aplicación del mínimo personal y familiar relacionados con el diagnóstico y
  # tratamiento de la esclerosis lateral amiotrófica darán derecho a una deducción del 50 %».
  # Contrato de `amounts_paid`: el gasto del período ya depurado por el llamador —solo los servicios
  # de profesionales sanitarios, los tratamientos prescritos por ellos y lo destinado a paliar los
  # síntomas, con factura completa u ordinaria— y sin el reparto entre los contribuyentes con
  # derecho, que lo hace el prorrateo de abajo. Se acota en `$0` porque un gasto negativo es un dato
  # fuera de dominio y no resta (ADR 003 §4.1), y el 50 % se queda en `decimal` para que la
  # conversión a `money` sea única (ADR 003 §3.d.1).
  definition deduction_before_proration equals
    0.50 * (decimal of (Money.max of $0, amounts_paid))

  # Art. 32.18, párrafos primero y segundo: «El límite máximo de esta deducción será 2.000 euros
  # anuales» y «las cantidades satisfechas y el límite de la misma se prorratearán por partes
  # iguales», con el mismo reparto del art. 32.17. El tope es un importe legal en `money` y se
  # aplica con `Money.min` después del reparto (ADR 003 §3.b), con las dos magnitudes —el tope de
  # 2.000 euros y la mitad de los gastos— compuestas en `decimal` sobre la misma fracción de reparto
  # y convertidas a `money` una sola vez cada una (ADR 003 §3.d.1 y decisión 4); el divisor se acota
  # a 1 porque el contrato garantiza `>= 1` (clase `zero_divisor`, ADR 003 §4.4) y la salida se acota
  # en `$0` (ADR 003 §4.1).
  definition ela_deduction equals
    let share equals
      1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1))) in
    Money.max of $0,
      (Money.min of
        ($1.00 * (2000.00 * share)),
        ($1.00 * (deduction_before_proration * share)))
```
