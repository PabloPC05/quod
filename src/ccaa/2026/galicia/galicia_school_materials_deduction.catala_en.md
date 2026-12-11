> Module Galicia_school_materials_deduction

# Decreto Legislativo 1/2011 (Galicia) — Artículo 5.Veinticinco. Deducción por la adquisición de libros de texto y material escolar

Deducción de la cuota íntegra autonómica gallega por los libros de texto y el material escolar de
los descendientes matriculados en centros docentes sostenidos con fondos públicos. El precepto
tiene seis apartados: el primero fija el porcentaje y el tope por descendiente, el segundo limita
los descendientes que computan, el tercero remite al prorrateo de la normativa estatal, el cuarto
exige una renta per cápita máxima de la unidad familiar, el quinto declara la incompatibilidad con
las becas que cubran el mismo curso escolar y el sexto regula la acreditación del gasto.

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`,
SHA-256 `d2a2c3753bc64c70008ab255b94021e42ac40ed934efca47a6aaf03e4c9504c3`, líneas 683 a 699). El
precepto entró en el texto refundido por el art. 2 de la Ley 5/2025, de 23 de diciembre, con
efectos desde el 1 de enero de 2025, según la nota de consolidación que cierra el artículo; esa
misma nota remite a la disposición adicional quinta de la Ley 5/2025 la aplicación de la deducción
a la declaración de 2025, regla transitoria que no está fijada en `sources/` y que este módulo no
modela: el cálculo se hace con el texto del cuerpo para el período impositivo de 2026.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **El tope y la beca son por descendiente (ADR 004 §8).** El apartado 1 fija el límite «por
   descendiente matriculado» y el apartado 5 excluye los gastos del descendiente que disfruta una
   beca del mismo curso. Por eso la entrada es una lista con un elemento por descendiente y no una
   base agregada con un contador: con dos descendientes y gastos de 1.000,00 y 100,00 euros la
   deducción es 105,00 + 15,00 = 120,00 euros, mientras que un tope único sobre el total daría
   165,00 euros. Los dos contratos se distinguen en los tests del ticket.
2. **La renta per cápita se calcula y se compara en `decimal` (ADR 003 §3.c.2 y ADR 004 §8).** El
   cociente del apartado 4 no se redondea a `money` antes de comparar: 90.000,01 / 3 es
   30.000,003… y no concede la deducción, mientras que el cociente redondeado a céntimos sería
   30.000,00 y sí la concedería. «Igual o inferior a 30.000 euros» es `<=` y el valor exacto queda
   dentro (ADR 003 §1.1).
3. **Un solo redondeo por sumando (ADR 003 §3.d.1, AGENTS.md §5.4 y ADR 004 §8).** El 15 % del
   gasto de cada descendiente se compone en `decimal` y se convierte a `money` una sola vez, con
   `$1.00 * (…)`; el tope de 105 euros entra **después**, con `Money.min` sobre ese producto ya
   redondeado. La suma de los sumandos se hace con `Money.sum` sobre importes que ya son céntimos
   exactos, de modo que no hay un segundo redondeo. La lectura contraria —componer el tope en
   `decimal` y convertir a `money` una sola vez al cerrar la suma— no es la del ADR 004 §8, que fija
   un redondeo por cada sumando; la diferencia solo aparece con fracciones de céntimo y está
   documentada en la duda 1 del cierre (dos descendientes de 0,10 euros: 0,04 frente a 0,03).
4. **Suelo en `$0` (ADR 003 §4.1).** Una deducción en cuota nunca es una minoración negativa: cada
   sumando se acota con `Money.max of $0, (Money.min of …)` y el total vuelve a acotarse con
   `Money.max of $0, (…)`, de modo que un gasto de entrada negativo ni resta de los demás
   descendientes ni deja la salida por debajo de cero.
5. **Los límites de la base y el prorrateo son del llamador (ADR 003 §4.2 y §4.4, ADR 004 §8).**
   `GaliciaSchoolMaterialsExpense.deductible_expense` es el gasto **ya acotado y atribuido**: el
   llamador aplica antes los topes de gasto de la Orden de la Consellería de Hacienda de 26 de
   marzo de 2026 (300 euros por período impositivo y 150 euros en material escolar deportivo) y el
   prorrateo del apartado 3 entre los contribuyentes con derecho. El módulo no los recalcula ni
   los reconstruye.
6. **Solo llegan los descendientes del apartado 2.** La lista `descendants` contiene únicamente
   los descendientes que dan derecho al mínimo por descendientes del art. 58 LIRPF —la salvedad del
   pago de las facturas por el progenitor sin derecho a ese mínimo la resuelve el llamador, que es
   quien conoce la factura—, como advierte el comentario del campo en la `catala-metadata`
   congelada. El módulo no vuelve a filtrar por esa condición.
7. **Los miembros computables y el 33 % son un hecho acreditado del llamador (ADR 003 §4.4).**
   `computable_family_members` llega ya contado, con los miembros que acreditan una discapacidad
   igual o superior al 33 % o una pensión por incapacidad permanente computando por dos: el umbral
   del 33 % y la duplicación no se reconstruyen aquí, y el módulo solo prueba su efecto sobre el
   cociente en los tests. La precondición es «miembros >= 1»; el divisor se acota con
   `Decimal.max of …, 1.0` para que un dato fuera de contrato no llegue nunca al denominador
   (clase `zero_divisor` del ticket).
8. **La beca excluye el gasto del descendiente, no la deducción entera (art. 5.Veinticinco.5,
   párrafo segundo, y ADR 004 §8).** El Manual práctico de Renta 2025 particulariza la exclusión
   «para cada descendiente», y el párrafo segundo del apartado habla de los gastos del mismo curso
   escolar. Se modela como un filtro de la lista y no como un `label`/`exception`: no hay dos
   reglas que concurran sobre la misma salida, porque la beca no deroga la deducción de los demás
   descendientes.
9. **El apartado 6 es un requisito documental del llamador.** La factura detallada y el justificante
   de pago por medios electrónicos (o cheque nominativo o ingreso en cuenta) no se reconstruyen: la
   entrada supone el gasto acreditado, y las cantidades satisfechas en efectivo no llegan a la
   lista.

## Artículo 5.Veinticinco. Deducción por la adquisición de libros de texto y material escolar.

Veinticinco. Deducción por la adquisición de libros de texto y material escolar.

1\. Los contribuyentes podrán deducir de la cuota íntegra autonómica el 15 % de las cantidades satisfechas en el periodo impositivo para la adquisición de libros de texto editados para educación primaria y educación secundaria obligatoria y educación especial, así como del material escolar para dichos niveles educativos, para sus descendientes matriculados en centros docentes sostenidos con fondos públicos. La deducción tendrá como límite 105 euros por descendiente matriculado.

Se entenderá por material escolar el conjunto de medios y recursos fungibles que facilitan la enseñanza y el aprendizaje escolar, tales como cuadernos, lápices o bolígrafos, así como la ropa y el calzado deportivo para la materia de educación física, destinados a ser utilizados por el alumnado para el desarrollo y la aplicación de los contenidos determinados por el currículo de las enseñanzas de régimen general establecidas por la normativa académica vigente. Mediante orden de la persona titular de la consejería competente en materia de hacienda se concretarán las categorías o los elementos de material escolar y los límites aplicables que podrán incluirse en la deducción.

2\. Para la aplicación de esta deducción solo se tendrán en cuenta aquellos descendientes que den derecho a la aplicación del mínimo por descendientes establecido por la normativa reguladora del impuesto, salvo que el pago de las facturas justificativas lo realice la persona progenitora que no tenga derecho a aplicar ese mínimo.

3\. En caso de que más de un contribuyente tenga derecho a la aplicación de la deducción, se aplicarán las reglas de prorrateo, convivencia y demás límites previstos en la normativa estatal del impuesto sobre la renta de las personas físicas.

4\. Para la aplicación de esta deducción se exigirá que la renta per cápita de la unidad familiar sea igual o inferior a 30.000 euros. Se entenderá por renta per cápita de la unidad familiar el resultado de dividir la renta de la unidad familiar del ejercicio fiscal inmediatamente anterior entre el número de miembros computables, teniendo en cuenta que computarán por dos los miembros que acrediten una discapacidad igual o superior al 33 % o la percepción de una pensión de la Seguridad Social por incapacidad permanente en los grados de total, absoluta o gran invalidez, o la equivalente de clases pasivas.

5\. Esta deducción será incompatible con cualquier beca o ayuda pública percibida en el periodo impositivo del que se trate que cubra la adquisición de libros de texto y material escolar señalados en el número 1 y que se refieran al mismo curso escolar.

En particular, las personas beneficiarias de la participación en el fondo solidario de libros de texto y de la percepción de ayudas para la adquisición de libros de texto y material escolar de la consejería competente en materia de educación no podrán aplicar esta deducción con respecto a los gastos correspondientes al mismo curso escolar.

6\. La acreditación del gasto por la adquisición de los libros de texto y del material escolar se realizará mediante la factura detallada de los bienes adquiridos y los justificantes del pago efectuado mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo, ingreso en cuenta en entidades de crédito o a través de plataformas de servicios de pagos electrónicos instantáneos autorizadas en España. En ningún caso darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero de curso legal.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/galicia.json`, ticket `W2-GA-14`,
huella `3e7e1378b8a3848c55fb11dc311affa60ea29c16612526d87cd26118597d6825`) fija las entradas y las
tres salidas internas. El `scope` las define así:

- `coefficient` es el 15 % del apartado 1, en `decimal`.
- `maximum_deduction` es el tope de 105 euros por descendiente del apartado 1, en `money`.
- `per_capita_family_income` es el cociente del apartado 4, en `decimal` y sin redondear.

La deducción se encadena con dos reglas y sin condiciones negativas: la regla base es la ausencia
del requisito del apartado 4 (renta per cápita por encima del límite, sin deducción) y la excepción
es el supuesto con derecho, que además excluye de la suma los descendientes con beca del mismo
curso escolar. Los gastos de un descendiente con beca no restan a los demás: el apartado 5 solo
alcanza a «los gastos correspondientes al mismo curso escolar» de las personas beneficiarias.

```catala-metadata
declaration structure GaliciaSchoolMaterialsExpense:
  # Art. 5.Veinticinco.1 y 5.Veinticinco.3: parte del gasto del descendiente que corresponde al
  # contribuyente. El llamador aplica antes los topes de gasto de la Orden de la Consellería de
  # Hacienda de 26 de marzo de 2026 (300 euros por periodo impositivo y 150 euros en material
  # escolar deportivo) y el prorrateo del apartado 3: la base es un gasto ya acotado y atribuido,
  # no el gasto bruto de las facturas.
  data deductible_expense content money
  # Art. 5.Veinticinco.5: «las personas beneficiarias [...] no podrán aplicar esta deducción con
  # respecto a los gastos correspondientes al mismo curso escolar». La beca se declara por
  # descendiente, que es como la lee el Manual (ADR 004 §8).
  data public_scholarship_for_same_school_year content boolean

declaration scope GaliciaSchoolMaterialsDeduction:
  # Art. 5.Veinticinco.1: «el 15 % de las cantidades satisfechas en el periodo impositivo para la
  # adquisición de libros de texto [...] y del material escolar [...] para sus descendientes
  # matriculados en centros docentes sostenidos con fondos públicos. La deducción tendrá como
  # límite 105 euros por descendiente matriculado». Un elemento por descendiente, porque el tope y
  # la beca del apartado 5 son por descendiente (ADR 004 §8); solo llegan los descendientes del
  # apartado 2, los que dan derecho al mínimo por descendientes.
  input descendants content list of GaliciaSchoolMaterialsExpense
  # Art. 5.Veinticinco.4: renta de la unidad familiar del ejercicio inmediatamente anterior y
  # número de miembros computables (los que acrediten discapacidad igual o superior al 33 % o
  # pensión por incapacidad permanente computan por dos). Precondición: miembros >= 1.
  input family_income content money
  input computable_family_members content decimal
  # El cociente se calcula en `decimal` y se compara exacto con 30.000 euros, sin redondearlo a
  # `money` (ADR 003 §3.c.2 y ADR 004 §8).
  internal per_capita_family_income content decimal
  internal maximum_deduction content money
  internal coefficient content decimal
  output school_materials_deduction content money
```

```catala
scope GaliciaSchoolMaterialsDeduction:
  # Art. 5.Veinticinco.1: «el 15 % de las cantidades satisfechas en el periodo impositivo
  # para la adquisición de libros de texto [...] y del material escolar [...] para sus
  # descendientes matriculados en centros docentes sostenidos con fondos públicos». Se
  # arrastra en `decimal` hasta el producto final (ADR 003 §3.d.1).
  definition coefficient equals 15%

  # Art. 5.Veinticinco.1: «La deducción tendrá como límite 105 euros por descendiente
  # matriculado». Es un tope por descendiente y no por declaración (ADR 004 §8): por eso
  # se aplica dentro del recorrido de la lista y no sobre el total.
  definition maximum_deduction equals $105

  # Art. 5.Veinticinco.4: renta per cápita de la unidad familiar, «el resultado de dividir
  # la renta de la unidad familiar del ejercicio fiscal inmediatamente anterior entre el
  # número de miembros computables». El cociente se mantiene en `decimal` y no se redondea
  # a `money` para compararlo (ADR 003 §3.c.2 y ADR 004 §8). El divisor se acota en 1 antes
  # de dividir: el número de miembros computables es al menos 1 y un dato fuera de contrato
  # no puede llegar al denominador (ADR 003 §4.4).
  definition per_capita_family_income equals
    (decimal of family_income) / (Decimal.max of computable_family_members, 1.0)

  # Art. 5.Veinticinco.4: «Para la aplicación de esta deducción se exigirá que la renta per
  # cápita de la unidad familiar sea igual o inferior a 30.000 euros». Sin el requisito no
  # hay deducción, y esa es la regla base del `scope`. «Igual o inferior» es `<=` y el valor
  # exacto queda dentro (ADR 003 §1.1): con un cociente de 30.000,00 euros la deducción se
  # aplica, y con 30.000,01 no.
  label per_capita_family_income_over_30000_art_5_veinticinco_4
  definition school_materials_deduction equals $0

  # Art. 5.Veinticinco.1, 4 y 5: con la renta per cápita dentro del límite, la deducción es
  # el 15 % del gasto de cada descendiente, acotado en 105 euros por descendiente, y no
  # computan los gastos de los descendientes con beca o ayuda pública del mismo curso
  # escolar. Cada sumando se compone en `decimal` —15 % por gasto— y se convierte a `money`
  # una sola vez; el tope entra después con `Money.min` sobre ese producto ya redondeado y
  # la suma se hace con `Money.sum`, que no vuelve a redondear porque los sumandos ya son
  # céntimos exactos (ADR 003 §3.c.1 y §3.d.1; ADR 004 §8). Cada sumando se acota en `$0` y el
  # total también, que es la regla de las deducciones en cuota (ADR 003 §4.1).
  #
  # El filtro de la beca es el literal del apartado 5 —«las personas beneficiarias [...]
  # no podrán aplicar esta deducción con respecto a los gastos correspondientes al mismo
  # curso escolar»— leído por descendiente (ADR 004 §8). No es una condición negativa que
  # silencie un `Conflict` (AGENTS.md §1.2): la beca excluye el gasto de su descendiente y
  # no deroga la deducción de los demás, así que no hay dos reglas que concurran sobre esta
  # salida.
  label per_capita_family_income_up_to_30000_art_5_veinticinco_4
  exception per_capita_family_income_over_30000_art_5_veinticinco_4
  definition school_materials_deduction
  under condition per_capita_family_income <= decimal of $30,000
  consequence equals
    Money.max of $0,
      (Money.sum of (map each d among
         (list of d among descendants such that
           d.public_scholarship_for_same_school_year = false)
       to let per_descendant_deduction equals
            $1.00 * (coefficient * (decimal of d.deductible_expense))
          in Money.max of $0,
               (Money.min of maximum_deduction, per_descendant_deduction)))
```
