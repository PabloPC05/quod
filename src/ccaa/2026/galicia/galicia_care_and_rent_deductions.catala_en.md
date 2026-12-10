> Module Galicia_care_and_rent_deductions
> Using Fiscal_types

# Decreto Legislativo 1/2011 (Galicia) — Artículos 5.Cinco y 5.Siete. Deducción por cuidado de hijos menores y deducción por alquiler de vivienda habitual

Las dos deducciones de la cuota íntegra autonómica gallega que dependen de un gasto de la unidad
familiar: el cuidado de los hijos menores (art. 5.Cinco) y el alquiler de la vivienda habitual
(art. 5.Siete). Cada `scope` calcula y publica su propio importe; la aplicación a la cuota líquida
autonómica, las incompatibilidades del art. 5 y su suma son del ticket de cierre `W2-GA-15`
(ADR 004 §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **Los requisitos son derecho a la deducción, no datos del cálculo.** Las letras a) a d) de los
   dos artículos condicionan la deducción entera, no un tramo de su importe: se modelan con una
   regla general de importe `$0` y una `exception` con la conjunción de los requisitos, sin
   condiciones negativas en la regla general (AGENTS.md §1.2 y ADR 003 §4.3). Una sola excepción
   por `scope` basta porque el texto no establece prelación entre las letras: se exigen todas a la
   vez.
2. **El tope se aplica antes del prorrateo.** El art. 5.Cinco limita el importe del contribuyente
   y solo después manda prorratearlo «entre ellos»; el art. 5.Siete prorratea «el importe total de
   esta, sin exceder el límite establecido por contrato de arrendamiento». Meter la parte del
   prorrateo dentro del coeficiente del porcentaje aplicaría el tope a cada cotitular y les dejaría
   deducir dos veces el límite legal. Por eso el tope y la parte del prorrateo se combinan en
   `decimal` con `Decimal.min` —`Decimal.min of (tope × parte, base × coeficiente × parte)` es el
   tope legal repartido sin ninguna división intermedia— y la conversión a `money` es única
   (ADR 003 §3.c.1 y §3.d.1). Esa cadena se acota además por abajo con `Decimal.max of (0.0, …)`:
   el importe de una deducción en cuota nunca es negativo (ADR 003 §4.1) y, sin el suelo, una base
   negativa del llamador vencería al tope positivo del artículo y devolvería un importe negativo que
   la cuota líquida tendría que sumar.
3. **Redondeo único en las dos cadenas.** El porcentaje, la duplicación por discapacidad y la parte
   del prorrateo se componen en `decimal` y sobre la base hay un solo producto por rama del tope,
   con la conversión a `money` una sola vez (AGENTS.md §5.4 y ADR 003 §3.d.1). El único importe
   legal en `money` es el tope de los artículos (400, 600, 300 y sus duplicados).
4. **`children_aged_three_or_less` es un número de hijos, no una edad.** Es el único contador de
   hijos del contrato congelado: la letra a) del art. 5.Cinco selecciona a los hijos de tres años o
   menos y el tope de 600 euros se aplica con dos o más. La edad de cada hijo la depura el llamador
   a la fecha de devengo (art. 61.3.ª LIRPF) y el módulo solo recibe cuántos cumplen el requisito.
5. **`household_employee_registered_in_social_security` es un requisito condicionado.** La letra c)
   del art. 5.Cinco solo se exige «en el caso de que la deducción sea aplicable por gastos de una
   persona empleada del hogar»; el llamador pasa `true` cuando la base son gastos de escuela
   infantil de 0-3 años y, cuando hay persona empleada, el hecho del alta.
6. **`filing_mode` en el art. 5.Siete no añade ninguna condición.** La letra d) no distingue
   modalidad —su límite son 22.000 euros en los dos casos, a diferencia del art. 5.Cinco.d)— y la
   regla del último párrafo (en tributación conjunta la edad la cumple al menos uno de los cónyuges)
   la resuelve el llamador eligiendo la fecha de nacimiento que la cumple, como fija la nota del
   backlog. El dato se recibe porque forma parte del contrato congelado del `scope`.
7. **`deposit_or_denunciation_evidence` es un hecho acreditado.** El módulo no puede comprobar el
   depósito de la fianza en el Instituto Gallego de la Vivienda y Suelo ni la copia compulsada de la
   denuncia: entra como dato ya resuelto por el llamador (ADR 003 §4.2).
8. **Discapacidad.** «Grado de discapacidad igual o superior al 33 %» es acreditar la condición de
   persona con discapacidad, que es `Fiscal_types.DisabilityLevel` distinto de `None` (art. 60.3
   LIRPF); el mismo umbral se aplica en los dos artículos.
9. **Divisor del prorrateo acotado a 1.** El número de contribuyentes con derecho a la deducción lo
   aporta el llamador y es su precondición (ADR 003 §4.4); el módulo acota el divisor con
   `Integer.max` para no dividir por cero.

## Los dos `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/galicia.json`, huella
`da98485406d42a30059639f00a588ab3b0ec02b596f84f5a7bfc22318637fedf`). No se modifica sin pasar por
el Planner.

```catala-metadata
declaration scope GaliciaChildcareDeduction:
  # Art. 5.Cinco: «el 30 % de las cantidades satisfechas en el período, con el límite
  # máximo de 400 euros, y 600 euros si tienen dos o más hijos».
  input childcare_deduction_base content money
  input children_aged_three_or_less content integer
  # Art. 5.Cinco.b) y c): altas en la Seguridad Social de los progenitores y de la
  # persona empleada del hogar.
  input both_parents_registered_in_social_security content boolean
  input household_employee_registered_in_social_security content boolean
  # Art. 5.Cinco.d): «la base imponible total menos los mínimos personal y familiar para
  # efectos del IRPF no exceda 22.000 euros en tributación individual o 31.000 euros en
  # tributación conjunta».
  input tax_base_minus_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 5.Cinco, párrafo final: prorrateo entre los contribuyentes con derecho.
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction content money
  internal coefficient content decimal
  internal sharing_share content decimal
  output childcare_deduction content money

declaration scope GaliciaPrimaryResidenceRentDeduction:
  # Art. 5.Siete: «el 10 %, con un límite de 300 euros por contrato de arrendamiento, que
  # será del 20 % con un límite de 600 euros si tiene dos o más hijos menores de edad».
  input rent_deduction_base content money
  input minor_children_count content integer
  # Art. 5.Siete.a) y del último párrafo: edad «igual o inferior a 35 años» en la fecha
  # de devengo (en tributación conjunta basta uno de los cónyuges).
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 5.Siete.b): «la fecha del contrato de arrendamiento sea posterior al 1 de enero
  # de 2003».
  input lease_contract_date content date
  # Art. 5.Siete.c): depósito de la fianza en el Instituto Gallego de la Vivienda y Suelo
  # o copia compulsada de la denuncia.
  input deposit_or_denunciation_evidence content boolean
  # Art. 5.Siete.d): «la base imponible del período, antes de la aplicación de las
  # reducciones por mínimo personal o familiar, no sea superior a 22.000 euros».
  input tax_base_before_minimum_reductions content money
  # Art. 5.Siete, párrafo quinto: «Las cuantías [...] se duplicarán en el caso de que el
  # arrendatario tenga reconocido un grado de discapacidad igual o superior al 33 %».
  input tenant_disability_level content Fiscal_types.DisabilityLevel
  input filing_mode content Fiscal_types.FilingMode
  # Art. 5.Siete, párrafo sexto: prorrateo por partes iguales entre dos contribuyentes.
  input taxpayers_sharing_deduction content integer
  internal taxpayer_age content integer
  internal maximum_deduction content money
  # Porcentaje, duplicación por discapacidad y prorrateo en un solo coeficiente `decimal`
  # y un solo producto sobre la base (ADR 003 §3.d.1). Duplicar el resultado y duplicar
  # porcentaje y tope dan el mismo importe.
  internal coefficient content decimal
  internal disability_coefficient content decimal
  internal sharing_share content decimal
  output primary_residence_rent_deduction content money
```

## Artículo 5.Cinco. Deducción por cuidado de hijos menores

Los contribuyentes que por motivos de trabajo, por cuenta propia o ajena, tengan que dejar a sus hijos menores al cuidado de una persona empleada del hogar o en escuelas infantiles de 0-3 años podrán deducir de la cuota íntegra autonómica el 30 % de las cantidades satisfechas en el período, con el límite máximo de 400 euros, y 600 euros si tienen dos o más hijos, siempre que concurran los siguientes requisitos:

a) Que en la fecha de devengo del impuesto los hijos tengan tres o menos años de edad.

b) Que ambos padres realicen una actividad por cuenta propia o ajena por la que estén dados de alta en el régimen correspondiente de la Seguridad Social o mutualidad.

c) Que, en el caso de que la deducción sea aplicable por gastos de una persona empleada del hogar, esta esté dada de alta en el régimen correspondiente de la Seguridad Social.

d) Que la base imponible total menos los mínimos personal y familiar para efectos del IRPF no exceda 22.000 euros en tributación individual o 31.000 euros en tributación conjunta.

Cuando más de un contribuyente tenga derecho a la aplicación de esa deducción con respecto a los mismos descendientes, su importe será prorrateado entre ellos.

El 30 % de las cantidades satisfechas, con el tope de 400 euros —600 con dos o más hijos—, si se
cumplen los cuatro requisitos de las letras a) a d), y prorrateado entre los contribuyentes con
derecho. El tope legal se lee de `maximum_deduction` y la cadena se resuelve en `decimal` (notas 2
y 3).

```catala
scope GaliciaChildcareDeduction:
  # Art. 5.Cinco, párrafo final: prorrateo entre los contribuyentes con derecho a la deducción con
  # respecto a los mismos descendientes. El divisor se acota a 1 para que un dato fuera de dominio
  # no divida por cero (ADR 003 §4.4: la precondición es del llamador).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 5.Cinco, párrafo primero: «el 30 % de las cantidades satisfechas en el período». El
  # porcentaje se queda en `decimal` hasta el único redondeo de la conversión a `money`.
  definition coefficient equals 30%

  # Art. 5.Cinco, párrafo primero: «con el límite máximo de 400 euros, y 600 euros si tienen dos o
  # más hijos» (nota 4 para el contador de hijos).
  definition maximum_deduction equals
    if children_aged_three_or_less >= 2 then $600 else $400

  # Regla general del art. 5.Cinco: sin los requisitos de las letras a) a d) no hay deducción.
  label no_right_to_childcare_deduction_art_5_cinco
  definition childcare_deduction equals $0

  # Art. 5.Cinco, párrafo primero y letras a) a d). La letra a) exige hijos de tres años o menos en
  # la fecha de devengo (art. 61.3.ª LIRPF), la b) el alta de los dos progenitores, la c) el alta de
  # la persona empleada del hogar cuando la base son sus gastos (nota 5) y la d) el límite de base
  # imponible, que es de 22.000 euros en tributación individual y de 31.000 en conjunta.
  label childcare_deduction_art_5_cinco
  exception no_right_to_childcare_deduction_art_5_cinco
  definition childcare_deduction
  under condition
    children_aged_three_or_less >= 1
    and both_parents_registered_in_social_security
    and household_employee_registered_in_social_security
    and (if filing_mode = Individual
         then tax_base_minus_personal_and_family_allowance <= $22,000
         else tax_base_minus_personal_and_family_allowance <= $31,000)
  # El tope del párrafo primero se aplica al importe del contribuyente y el prorrateo del párrafo
  # final después, así que los dos van en `decimal` y la conversión a `money` es única
  # (nota 2 y ADR 003 §3.c.1). El suelo en `0.0` es de la nota 2: una base negativa del llamador no
  # puede producir una deducción negativa ni vencer al tope positivo de 400 o 600 euros (ADR 003
  # §4.1).
  consequence equals
    $1.00 * (Decimal.max of
               (0.0, Decimal.min of
                       ((decimal of maximum_deduction) * sharing_share),
                       ((decimal of childcare_deduction_base) * coefficient * sharing_share)))
```

## Artículo 5.Siete. Deducción por alquiler de vivienda habitual

El contribuyente podrá deducir de la cuota íntegra autonómica el 10 %, con un límite de 300 euros por contrato de arrendamiento, que será del 20 % con un límite de 600 euros si tiene dos o más hijos menores de edad, de las cantidades que hubiese satisfecho durante el período impositivo en concepto de alquiler de su vivienda habitual, con la condición de que concurran los siguientes requisitos:

a) Que su edad, en la fecha de devengo del impuesto, sea igual o inferior a 35 años.

b) Que la fecha del contrato de arrendamiento sea posterior al 1 de enero de 2003.

c) Que hubiese constituido el depósito de la fianza a que se refiere el artículo 36.1 de la Ley 29/1994, de arrendamientos urbanos, en el Instituto Gallego de la Vivienda y Suelo, o bien se posea copia compulsada de la denuncia presentada ante dicho organismo por no entregarle dicho justificante la persona arrendadora.

d) Que la base imponible del período, antes de la aplicación de las reducciones por mínimo personal o familiar, no sea superior a 22.000 euros.

Las cuantías fijadas por esta deducción se duplicarán en el caso de que el arrendatario tenga reconocido un grado de discapacidad igual o superior al 33 %.

Cuando, cumpliendo estos requisitos, dos contribuyentes tengan derecho a la aplicación de esta deducción, el importe total de esta, sin exceder el límite establecido por contrato de arrendamiento, se prorrateará por partes iguales en la declaración de cada uno de ellos.

En caso de tributación conjunta, el requisito de la edad deberá de cumplirlo, por lo menos, uno de los cónyuges o, en su caso, el padre o la madre.

El 10 % de las cantidades satisfechas, con el tope de 300 euros por contrato —20 % y 600 euros con
dos o más hijos menores de edad—, duplicado si el arrendatario acredita el 33 % de discapacidad,
prorrateado por partes iguales entre los dos contribuyentes con derecho y condicionado a las cuatro
letras del artículo más la edad del último párrafo.

```catala
scope GaliciaPrimaryResidenceRentDeduction:
  # Art. 5.Siete.a) y último párrafo, con el art. 61.3.ª LIRPF: la edad se computa a la fecha de
  # devengo en años cumplidos («igual o inferior a 35 años», ADR 002 y ADR 003 §1.3).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 5.Siete, párrafo quinto: «Las cuantías [...] se duplicarán en el caso de que el
  # arrendatario tenga reconocido un grado de discapacidad igual o superior al 33 %» (nota 8).
  definition disability_coefficient equals
    if tenant_disability_level != None then 2.0 else 1.0

  # Art. 5.Siete, párrafo sexto: prorrateo por partes iguales entre los contribuyentes con derecho,
  # con el divisor acotado a 1 (nota 9 y ADR 003 §4.4).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 5.Siete, párrafo primero: el 10 % de las cantidades satisfechas, y el 20 % «si tiene dos o
  # más hijos menores de edad», con la duplicación del párrafo quinto.
  definition coefficient equals
    (if minor_children_count >= 2 then 20% else 10%) * disability_coefficient

  # Art. 5.Siete, párrafo primero: 300 euros por contrato de arrendamiento y 600 euros con dos o más
  # hijos menores de edad, duplicados por el párrafo quinto. Duplicar el porcentaje y el tope da el
  # mismo importe que duplicar el resultado.
  definition maximum_deduction equals
    (if minor_children_count >= 2 then $600 else $300) * disability_coefficient

  # Regla general del art. 5.Siete: sin los requisitos de las letras a) a d) no hay deducción.
  label no_right_to_rent_deduction_art_5_siete
  definition primary_residence_rent_deduction equals $0

  # Art. 5.Siete, primer párrafo y letras a) a d): edad de 35 años o menos en la fecha de devengo,
  # contrato posterior al 1 de enero de 2003, fianza depositada o denuncia compulsada (nota 7) y base
  # imponible del período, antes de las reducciones por mínimo, que no pase de 22.000 euros.
  label rent_deduction_art_5_siete
  exception no_right_to_rent_deduction_art_5_siete
  definition primary_residence_rent_deduction
  under condition
    taxpayer_age <= 35
    and lease_contract_date > |2003-01-01|
    and deposit_or_denunciation_evidence
    and tax_base_before_minimum_reductions <= $22,000
  # Tope por contrato antes del prorrateo del párrafo sexto, todo en `decimal` con una sola
  # conversión a `money` (nota 2 y ADR 003 §3.c.1). El suelo en `0.0` es de la nota 2: una base
  # negativa del llamador no puede producir una deducción negativa ni vencer al tope positivo de
  # 300 o 600 euros (ADR 003 §4.1).
  consequence equals
    $1.00 * (Decimal.max of
               (0.0, Decimal.min of
                       ((decimal of maximum_deduction) * sharing_share),
                       ((decimal of rent_deduction_base) * coefficient * sharing_share)))
```
