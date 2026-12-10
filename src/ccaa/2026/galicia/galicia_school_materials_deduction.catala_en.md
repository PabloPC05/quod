> Module Galicia_school_materials_deduction

# Decreto Legislativo 1/2011 (Galicia) — Artículo 5.Veinticinco. Deducción por la adquisición de libros de texto y material escolar

Deducción de la cuota íntegra autonómica gallega que retribuye el gasto de las familias en los
libros de texto y el material escolar de sus descendientes matriculados en centros sostenidos con
fondos públicos. La regla se compone en tres pasos, y este `scope` los reproduce en el orden del
precepto: el porcentaje del apartado 1 sobre las cantidades satisfechas, el tope por descendiente
matriculado del mismo apartado y las dos condiciones de acceso —la renta per cápita de la unidad
familiar del apartado 4 y la incompatibilidad con becas o ayudas públicas del mismo curso escolar
del apartado 5.

Ticket `W2-GA-14`. Texto literal copiado sin modificar de
`sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma `CCAA_GALICIA` del `sources/MANIFEST.json`,
BOE-A-2011-18161, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`, líneas 683 a 699). El
artículo no lleva ninguna nota de consolidación `<small>` propia: las que el BOE publica a
continuación pertenecen a los apartados dieciséis, veintidós, veinticuatro y veintiséis, y la
que declara efectos desde el 1 de enero de 2025 afecta a este apartado veinticinco, de modo que la
redacción copiada ya es la vigente en el ejercicio 2026 (no hay redacción con efectos 2027 que
excluir, AGENTS.md §5.10).

Las decisiones de modelado que la letra del artículo no escribe están al final, en las notas de
modelado; las que más pesan son el reparto entre el tope del apartado 1 y la base (nota 1), la
forma del tope cuando hay varios descendientes (nota 2) y la resolución del umbral de renta per
cápita en `decimal` (nota 3).

## Artículo 5.Veinticinco. Deducción por la adquisición de libros de texto y material escolar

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

```catala-metadata
declaration scope GaliciaSchoolMaterialsDeduction:
  # Art. 5.Veinticinco.1: «el 15 % de las cantidades satisfechas en el periodo impositivo
  # para la adquisición de libros de texto [...] y del material escolar», con un límite de
  # 105 euros por descendiente matriculado.
  input school_materials_deduction_base content money
  input qualifying_descendants_count content integer
  # Art. 5.Veinticinco.4: «la renta per cápita de la unidad familiar sea igual o inferior a
  # 30.000 euros», calculada dividiendo la renta de la unidad familiar del ejercicio
  # anterior entre el número de miembros computables (los que acrediten discapacidad
  # igual o superior al 33 % computan por dos).
  input family_income content money
  # El cociente se calcula en `decimal` y se compara con 30.000 euros en `decimal`
  # (ADR 003 §3.a); precondición: número de miembros computables >= 1.
  input computable_family_members content decimal
  # Art. 5.Veinticinco.5: incompatibilidad con becas o ayudas públicas del mismo curso.
  input public_scholarship_for_same_school_year content boolean
  internal per_capita_family_income content money
  internal maximum_deduction content money
  internal coefficient content decimal
  output school_materials_deduction content money
```

## Reglas de decisión

El apartado 1 fija el porcentaje y el tope; el apartado 4 es un requisito de aplicación («se
exigirá») y el apartado 5 una incompatibilidad. Las tres reglas se encadenan con `label` y
`exception` en el orden de prelación que el propio texto marca —primero la beca, después el
requisito de renta— de modo que en ningún momento hay dos reglas aplicables sin prioridad entre
ellas y no hace falta ninguna condición negativa (`AGENTS.md` §1.2). La regla base deja la
deducción en `$0`: es el supuesto que el precepto no ampara, no una negación del supuesto
positivo.

```catala
scope GaliciaSchoolMaterialsDeduction:
  # Art. 5.Veinticinco.1: «el 15 % de las cantidades satisfechas en el periodo impositivo para la
  # adquisición de libros de texto [...] y del material escolar». Es el único porcentaje de la
  # deducción y se aplica en un solo producto sobre la base (ADR 003 §3.d.1).
  definition coefficient equals 15%

  # Art. 5.Veinticinco.1, última frase: «La deducción tendrá como límite 105 euros por
  # descendiente matriculado». El tope es un importe legal por descendiente, así que se compone
  # como 105,00 € × número de descendientes en `decimal`: un recuento negativo no tiene sentido
  # legal y se acota en cero antes de multiplicar (ADR 003 §4.4).
  definition maximum_deduction equals
    $105.00 * decimal of (Integer.max of (qualifying_descendants_count, 0))

  # Art. 5.Veinticinco.4: «la renta per cápita de la unidad familiar» expresada en euros,
  # redondeada una sola vez al céntimo (ADR 003 §3.d.1). El divisor se blinda con `Decimal.max`
  # en 1 antes de dividir, que es la precondición del llamador (ADR 003 §4.4). Atención: esta
  # cifra NO es la que resuelve el umbral del apartado 4; ver la nota 3.
  definition per_capita_family_income equals
    $1.00 * (decimal of family_income / (Decimal.max of (computable_family_members, 1.0)))

  # Art. 5.Veinticinco.4: el requisito de renta per cápita. Es la regla base del `scope` porque
  # es el supuesto que el precepto deja sin deducción: sin renta per cápita igual o inferior a
  # 30.000 euros no hay derecho, y eso se escribe como `$0`, no como la negación de la regla
  # positiva (AGENTS.md §1.2).
  label family_income_limit_not_met_art_5_veinticinco_4
  definition school_materials_deduction equals $0

  # Art. 5.Veinticinco.1: cuantía de la deducción. El 15 % se aplica en un solo producto sobre la
  # base —el único redondeo de la cadena (ADR 003 §3.d.1)—, el resultado se acota en $0 porque es
  # una minoración de cuota y no puede ser negativa (ADR 003 §4.1) y después se limita con el tope
  # por descendiente matriculado, que es una comparación entre importes y se hace en `money`
  # (ADR 003 §3.b). «Igual o inferior a 30.000 euros» es `<=` por la tabla del ADR 003 §1.1 y la
  # comparación se evalúa en `decimal`, sobre el cociente exacto y no sobre el redondeado
  # (ADR 003 §3.a; nota 3).
  label school_materials_deduction_art_5_veinticinco_1
  exception family_income_limit_not_met_art_5_veinticinco_4
  definition school_materials_deduction
  under condition
    ((decimal of family_income) / (Decimal.max of (computable_family_members, 1.0)))
    <= (decimal of $30,000.00)
  consequence equals
    Money.min of (Money.max of $0, (school_materials_deduction_base * coefficient)), (maximum_deduction)

  # Art. 5.Veinticinco.5: «Esta deducción será incompatible con cualquier beca o ayuda pública
  # percibida en el periodo impositivo del que se trate que cubra la adquisición de libros de
  # texto y material escolar [...] y que se refieran al mismo curso escolar». Es la regla de
  # mayor prioridad del artículo: se encadena como excepción de la anterior —no como hermana—
  # para que una beca concurrente con una renta per cápita fuera de límite no abra un `Conflict`
  # por dos consecuencias que, además, valen lo mismo (`docs/CATALA_1X_SPEC.md` §6).
  label incompatible_with_public_scholarship_art_5_veinticinco_5
  exception school_materials_deduction_art_5_veinticinco_1
  definition school_materials_deduction
  under condition public_scholarship_for_same_school_year
  consequence equals $0
```

## Notas de modelado

1. **El tope del apartado 1 limita la deducción, no el gasto.** «La deducción tendrá como límite
   105 euros por descendiente matriculado» admite dos lecturas: (a) el tope se aplica al importe
   que resulta de aplicar el 15 %, y (b) el tope se aplica a la base y el 15 % se calcula después.
   La segunda dejaría la deducción en 15,75 euros por descendiente como máximo y la primera en
   105. Contraste con la AEAT: el Manual práctico de Renta 2025, Parte 2, deducciones autonómicas,
   Galicia, «Por la adquisición de libros de texto y material escolar»
   (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-galicia/adquisicion-libros-texto-material-escolar.html>)
   dice «Se establece un límite máximo de la deducción de 105 euros por cada descendiente
   matriculado», es decir la lectura (a), que es la que este módulo implementa con
   `Money.min`. La Orden de la Consellería de Facenda de 26 de marzo de 2026
   (DOG 58, de 27 de marzo de 2026) lo confirma desde el otro lado al describir la deducción como
   un gasto con «un límite conjunto de 105 €» para sus dos componentes —libros de texto y material
   escolar—: si el tope fuera de base, el límite conjunto no tendría sentido, porque cada
   componente ya está sumado en la base. Esa orden concreta los elementos y límites del material
   escolar al amparo del párrafo segundo del apartado 1 y no está fijada en `sources/`: el módulo
   no la reproduce y recibe las cantidades ya depuradas en `school_materials_deduction_base`.

2. **El tope con varios descendientes.** El dato congelado del ticket es una base agregada y un
   recuento, así que el tope se aplica de una vez: `min(15 % × base, 105 € × n)`. La AEAT pide el
   detalle por descendiente («Para cada descendiente consignará el importe satisfecho con derecho
   a deducción y el número de personas con derecho a aplicarla») y su suma es
   `Σ min(15 % × base_i, 105 €)`, que nunca supera la fórmula agregada y coincide con ella cuando
   el gasto de cada descendiente llega a los 105 euros de deducción. La diferencia solo aparece
   si un descendiente concentra todo el gasto y otro no gasta nada; queda registrada como duda en
   el cierre del ticket porque el reparto por descendiente exigiría una lista de bases que la
   `catala-metadata` congelada no tiene.

3. **El umbral de renta per cápita se resuelve en `decimal`.** El apartado 4 exige que la renta
   per cápita «sea igual o inferior a 30.000 euros», y la renta per cápita es un cociente. Se
   compara el cociente exacto —`decimal of family_income / computable_family_members`, con el
   divisor blindado en 1— contra 30.000 euros en `decimal` (ADR 003 §3.a): redondear antes de
   comparar desplaza el límite hasta medio céntimo y podría admitir a quien no cumple, porque
   90.000,03 euros entre tres miembros son 30.000,01 y en `money` se redondean a 30.000,00. La
   cifra en euros —`per_capita_family_income`— se publica igualmente redondeada una sola vez
   porque es la magnitud que nombra la norma y la que el Integrador necesitará al componer la
   casilla, pero no es la que decide. Por eso el compilador avisa de que
   `per_capita_family_income` no contribuye a la salida: el `internal` lo congela la
   `catala-metadata` del ticket y este módulo no lo quita, pero tampoco lo usa como umbral, porque
   usarlo cambiaría el resultado en el céntimo que describe la frase anterior. Queda anotado en el
   cierre del ticket como duda de contrato para el Planner.

4. **Los 33 % del apartado 4 los resuelve el llamador.** «Computarán por dos los miembros que
   acrediten una discapacidad igual o superior al 33 % o la percepción de una pensión de la
   Seguridad Social por incapacidad permanente en los grados de total, absoluta o gran invalidez,
   o la equivalente de clases pasivas» no cambia el cociente: cambia el denominador. El módulo
   recibe `computable_family_members` ya contado con la duplicación —cuatro para una familia de
   tres con un miembro que acredita el grado—, de modo que el grado acreditado, la pensión y su
   equivalente de clases pasivas no se modelan aquí. Los tests de frontera prueban el efecto del
   33 % desde los dos lados del umbral (nota de los tests §4).

5. **La incompatibilidad del apartado 5 es por descendiente en la lectura de la AEAT, y el dato
   congelado es un solo booleano.** El Manual de ayuda de Renta 2025 (Modelo 100, 10.11.24)
   publica la incompatibilidad «para el mismo descendiente» y añade «La incompatibilidad es por
   descendiente», mientras que el BOE fijado no lo precisa. Con un único
   `public_scholarship_for_same_school_year` el módulo no puede excluir la deducción de un
   descendiente y mantener la del otro: el llamador debe marcarlo verdadero solo cuando la beca o
   ayuda cubra, para el mismo curso escolar, el gasto de todos los descendientes cuya cantidad está
   incluida en la base. Queda registrado como duda en el cierre del ticket.

6. **El prorrateo del apartado 3 no se calcula aquí.** El precepto remite a «las reglas de
   prorrateo, convivencia y demás límites previstos en la normativa estatal», que en la LIRPF son
   los arts. 58 y 61 y que la Oleada 1 ya modela en `Minimo_personal` y `Joint_filing`. La AEAT
   añade que «el prorrateo está referido únicamente al límite de 105 euros respecto a un mismo
   descendiente»: el llamador entrega la base y el recuento ya atribuidos al contribuyente y este
   `scope` no reparte nada.

7. **Redondeo único (ADR 003 §3.d.1 y AGENTS.md §5.4).** La única magnitud compuesta es el 15 %
   de la base, que es un solo producto sobre `money`; el tope se compone en `decimal` a partir de
   un importe legal y un entero, y la cifra en euros de la renta per cápita se convierte una sola
   vez con `$1.00 * (…)`. No hay dos productos ni dos divisiones encadenados sobre `money`.

8. **Precondiciones del llamador (ADR 003 §4.4).** `computable_family_members` es al menos 1 —el
   módulo lo acota con `Decimal.max` antes de dividir—, `qualifying_descendants_count` no es
   negativo —se acota con `Integer.max`— y `school_materials_deduction_base` es el importe
   satisfecho con derecho a deducción, ya depurado de los gastos que el apartado 6 excluye (los
   pagados en efectivo) y de los que cubre una beca del apartado 5. Un dato fuera de estos
   dominios es un error de quien llama, no un supuesto regulado.

9. **La disposición adicional quinta de la Ley 5/2025 no se modela.** La nota de consolidación del
   BOE remite a esa disposición la aplicación del apartado veinticinco a la declaración de 2025
   —solo facturas emitidas entre el 1 de julio y el 31 de diciembre de 2025—, y establece efectos
   desde el 1 de enero de 2025 para el apartado. No está fijada en `sources/` y no es la regla del
   ejercicio 2026: el cuerpo del artículo es el que rige y el módulo no incorpora ninguna ventana
   temporal de facturación.
