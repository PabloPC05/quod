> Module Murcia_rent_deduction
> Using Fiscal_types

# Decreto Legislativo 1/2010 (Murcia) — Artículo 1.Trece. Deducción autonómica por arrendamiento de vivienda habitual

La deducción del 10 % de las cantidades no subvencionadas satisfechas por el alquiler de la vivienda
habitual, con el límite de 300 euros anuales por contrato de arrendamiento, condicionada a los seis
requisitos del apartado 3 y prorrateada por partes iguales entre los contribuyentes con derecho
(apartado 4). La aplicación a la cuota líquida autonómica, las incompatibilidades del art. 1 y su
suma con el resto de deducciones murcianas son del ticket de cierre `W2-MU-15`.

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (norma
`CCAA_MURCIA` del `sources/MANIFEST.json`, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`).

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Los requisitos son derecho a la deducción, no datos del cálculo.** Los seis números del
   apartado 3 condicionan la deducción entera, no un tramo de su importe: se modelan con una regla
   general de importe `$0` y una `exception` con la conjunción de los requisitos, sin condiciones
   negativas en la regla general (AGENTS.md §1.2 y ADR 003 §4.3). Una sola excepción basta porque el
   texto no establece prelación entre los números: se exigen todos a la vez, y las dos
   incompatibilidades (3.5 y 3.6) entran como hechos ya acreditados del llamador (ADR 003 §4.2).
2. **El requisito subjetivo del 3.1) es una disyunción.** «Alguna de las siguientes circunstancias»
   une la edad de cuarenta años o menos, la familia numerosa y la discapacidad igual o superior al
   65 %: basta una, y por eso la condición es un `or` de las tres (nunca una cadena de excepciones
   hermanas). En tributación conjunta basta que uno de los cónyuges cumpla la edad, y el llamador lo
   resuelve entregando la fecha de nacimiento de quien la cumple, como fija el contrato congelado.
3. **La edad se computa en años cumplidos a la fecha de devengo** con `Fiscal_types.CompletedAge`
   (art. 61.3.ª LIRPF y ADR 002). «Cuarenta años o menos» es `<= 40`, de modo que el día del
   cuadragésimo aniversario sigue teniendo derecho.
4. **Los dos umbrales del 3.4) usan los operadores de su texto.** «Sea inferior a 40.000 euros» es
   `< $40,000` —el valor exacto queda fuera— y «no supere los 1.800 euros» es `<= $1,800` —el valor
   exacto queda dentro— (ADR 003 §1.1). Los dos se comparan en `money` contra `money`, sin conversión
   a `decimal`, porque son importes legales y no porcentajes (ADR 003 §3.b).
5. **Discapacidad del 3.1).c).** «Un grado reconocido igual o superior al 65 %» es exactamente
   `Fiscal_types.DisabilityLevel.AtLeast65`; el grado entre el 33 % y el 65 % no abre el requisito,
   aunque sí el del mínimo por discapacidad del art. 60.3 LIRPF.
6. **El tope se aplica antes del prorrateo y la cadena se compone en `decimal`.** El apartado 4
   prorratea «el importe total, sin exceder del límite establecido por contrato de arrendamiento»,
   así que el límite de 300 euros reparte y no se aplica a cada cotitular (que deduciría dos veces el
   tope legal). `Decimal.min of (tope × parte, base × coeficiente × parte)` es el tope legal
   repartido sin ninguna división intermedia y con un solo redondeo, el de la conversión a `money`
   (ADR 003 §3.c.1 y §3.d.1). La cadena se acota por abajo en `0.0` porque el importe de una
   deducción en cuota nunca es negativo y una base negativa del llamador no puede vencer al tope
   positivo del artículo (ADR 003 §4.1).
7. **Divisor del prorrateo acotado a 1.** El número de contribuyentes con derecho a la deducción lo
   aporta el llamador —el Manual 2025 precisa que no se prorratea si el otro arrendatario no puede
   aplicar la deducción (duda D-8)— y es su precondición (ADR 003 §4.4); el módulo acota el divisor
   con `Integer.max` para no dividir por cero.
8. **Los hechos que el contrato congelado no transporta son precondiciones del llamador.** El
   apartado 2 (factura o recibo y pago por tarjeta, transferencia, cheque nominativo o ingreso, nunca
   en efectivo), el 3.2) (vivienda habitual ocupada efectivamente y situada en la Región de Murcia)
   y el 3.3) (presentación del modelo del ITPAJD del contrato de arrendamiento) no tienen campo en la
   `catala-metadata` congelada: quien invoca el `scope` solo lo hace cuando concurren, y la deducción
   no los comprueba (ADR 003 §4.2).

## El `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/murcia.json`, huella
`769a936808c7608c935c33f11572dc2e7dc286385088be137291f0f1a366bbb5`). No se modifica sin pasar por
el Planner.

```catala-metadata
declaration scope MurciaPrimaryResidenceRentDeduction:
  # Art. 1.Trece.1: deducción del 10 por 100 de «las cantidades no subvencionadas
  # satisfechas en el ejercicio» por el alquiler de la vivienda habitual, con el límite de
  # 300 euros anuales por contrato de arrendamiento.
  input rent_amounts content money
  # Art. 1.Trece.3.1): cuarenta años o menos a la fecha de devengo, familia con la
  # consideración legal de numerosa o discapacidad reconocida igual o superior al 65 por
  # 100. El llamador entrega la fecha de nacimiento de quien cumple el requisito de edad.
  input taxpayer_birth_date content date
  input accrual_date content date
  input large_family_title content boolean
  input disability_level content Fiscal_types.DisabilityLevel
  # Art. 1.Trece.3.4): «la base imponible general menos el mínimo personal y familiar del
  # contribuyente sea inferior a 40.000 euros, siempre que la base imponible del ahorro no
  # supere los 1.800 euros».
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  # Art. 1.Trece.3.5) y 3.6): no ser titular de más del 50 por 100 de otra vivienda y no
  # tener derecho a deducción alguna por inversión en vivienda habitual (hechos acreditados
  # del llamador; el segundo es la incompatibilidad declarada en el fragmento).
  input owns_over_half_of_another_dwelling content boolean
  input entitled_to_home_investment_deduction content boolean
  # Art. 1.Trece.4: «el importe total [...] se prorrateará por partes iguales en la
  # declaración de cada uno de ellos»; el Manual 2025 precisa que el prorrateo no se hace
  # si el otro arrendatario no puede aplicar la deducción (duda D-8).
  input taxpayers_sharing_deduction content integer
  internal taxpayer_age content integer
  internal subjective_requirement_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output primary_residence_rent_deduction content money
```

## Artículo 1.Trece. Deducción autonómica por arrendamiento de vivienda habitual

Trece. Deducción autonómica por arrendamiento de vivienda habitual.

1\. Los contribuyentes que durante el periodo impositivo satisfagan cantidades en concepto de alquiler de su vivienda habitual situada en la Comunidad Autónoma de la Región de Murcia podrán aplicar sobre la cuota íntegra autonómica una deducción del 10 % de las cantidades no subvencionadas satisfechas en el ejercicio, con el límite de 300 euros anuales por contrato de arrendamiento, tanto en tributación individual como en conjunta.

2\. La base de esta deducción estará constituida por las cantidades justificadas con factura o recibo satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que sean arrendadores de la vivienda. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

3\. Para la aplicación de esta deducción deberán cumplirse los siguientes requisitos:

1\) Que concurra en el contribuyente alguna de las siguientes circunstancias:

a) Que el contribuyente tenga cuarenta años o menos a la fecha de devengo del impuesto.

b) Que forme parte de una familia que tenga la consideración legal de numerosa.

c) Que padezca una discapacidad con un grado reconocido igual o superior al 65 %.

2\) Que se trate del arrendamiento de la vivienda habitual del contribuyente, ocupada efectivamente por el mismo y localizada en el territorio de la Comunidad Autónoma de la Región de Murcia. El concepto de vivienda habitual será el contenido en la normativa del impuesto sobre la renta de las personas físicas.

3\) Que el contribuyente sea titular de un contrato de arrendamiento por el cual se haya presentado, a fecha de devengo del impuesto sobre la renta de las personas físicas, el correspondiente modelo del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados. En el caso de que a esta fecha no hubiera finalizado el plazo de declaración por el del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados, la presentación podrá realizarse antes de la finalización de dicho plazo. En el supuesto de matrimonios en régimen de gananciales, la deducción corresponderá a los cónyuges por partes iguales, aunque el contrato de arrendamiento conste sólo a nombre de uno de ellos.

4\) Que la base imponible general menos el mínimo personal y familiar del contribuyente sea inferior a 40.000 euros, siempre que la base imponible del ahorro no supere los 1.800 euros.

En caso de tributación conjunta, el requisito de la edad debe cumplirlo al menos uno de los cónyuges.

5\) Que ni el contribuyente ni ninguno de los miembros de su unidad familiar sean titulares de más del 50 % del pleno dominio o de un derecho real de uso o disfrute de otra vivienda.

6\) Que el contribuyente no tenga derecho durante el mismo período impositivo a deducción alguna por inversión en vivienda habitual.

4\. Cuando dos contribuyentes tengan derecho a la aplicación de la deducción, el importe total, sin exceder del límite establecido por contrato de arrendamiento, se prorrateará por partes iguales en la declaración de cada uno de ellos.

El 10 % de las cantidades no subvencionadas satisfechas, con el tope de 300 euros por contrato —que
se aplica al importe total antes de repartirlo—, condicionado a los seis requisitos del apartado 3 y
prorrateado por partes iguales entre los contribuyentes con derecho (notas 1 a 8).

```catala
scope MurciaPrimaryResidenceRentDeduction:
  # Art. 1.Trece.3.1).a), con el art. 61.3.ª LIRPF: la edad se computa en años cumplidos a la
  # fecha de devengo (ADR 002 y ADR 003 §1.3).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 1.Trece.3.1): «alguna de las siguientes circunstancias» —cuarenta años o menos, familia
  # con la consideración legal de numerosa o discapacidad igual o superior al 65 %—. Basta una,
  # así que las tres se unen con `or` y no con excepciones encadenadas.
  definition subjective_requirement_met equals
    taxpayer_age <= 40
    or large_family_title
    or disability_level = AtLeast65

  # Art. 1.Trece.3.4): «la base imponible general menos el mínimo personal y familiar del
  # contribuyente sea inferior a 40.000 euros, siempre que la base imponible del ahorro no supere
  # los 1.800 euros» (ADR 003 §1.1: «inferior a» es `<` y «no supere» es `<=`).
  definition income_limit_met equals
    general_tax_base - state_personal_and_family_allowance < $40,000
    and savings_tax_base <= $1,800

  # Art. 1.Trece.1: «una deducción del 10 % de las cantidades no subvencionadas satisfechas en el
  # ejercicio». El porcentaje se queda en `decimal` hasta la única conversión a `money`.
  definition coefficient equals 10%

  # Art. 1.Trece.1: «con el límite de 300 euros anuales por contrato de arrendamiento». Es el único
  # importe legal en `money` de la cadena.
  definition maximum_deduction equals $300

  # Regla general del art. 1.Trece: sin los requisitos del apartado 3 no hay deducción.
  label no_right_to_rent_deduction_art_1_trece
  definition primary_residence_rent_deduction equals $0

  # Art. 1.Trece.3, requisitos 1), 4), 5) y 6), y apartado 4. Los requisitos 2) y 3) del apartado 3
  # y el apartado 2 son hechos acreditados del llamador (nota 8).
  label rent_deduction_art_1_trece
  exception no_right_to_rent_deduction_art_1_trece
  definition primary_residence_rent_deduction
  under condition
    subjective_requirement_met
    and income_limit_met
    and not (owns_over_half_of_another_dwelling)
    and not (entitled_to_home_investment_deduction)
  # Tope del apartado 1 repartido por partes iguales según el apartado 4: el mínimo entre el límite
  # legal y el 10 % de la base, multiplicado por la parte de cada contribuyente, todo en `decimal`
  # con una sola conversión a `money` (nota 6 y ADR 003 §3.c.1). El divisor del apartado 4 se acota
  # a 1 (nota 7 y ADR 003 §4.4) y el suelo en `0.0` impide una deducción negativa (ADR 003 §4.1).
  consequence equals
    let sharing_share equals
      1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))
    in
    $1.00 * (Decimal.max of
               (0.0, Decimal.min of
                       ((decimal of maximum_deduction) * sharing_share),
                       ((decimal of rent_amounts) * coefficient * sharing_share)))
```
