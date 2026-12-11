> Module Andalucia_housing_deductions
> Using Fiscal_types

# Ley 5/2021 (Andalucía) — Artículos 9 y 10. Deducciones por vivienda habitual: inversión (protegida y jóvenes) y alquiler

Las dos deducciones de la cuota íntegra autonómica andaluza que recaen sobre la vivienda habitual: la
del art. 9, por las cantidades satisfechas por la adquisición o rehabilitación de la vivienda habitual
cuando la vivienda sea protegida o el adquirente sea menor de 35 años, y la del art. 10, por las
cantidades satisfechas por el alquiler de la vivienda habitual de los menores de 35 años, los mayores
de 65 años, las víctimas de violencia doméstica o de terrorismo y las personas con discapacidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (norma
`CCAA_ANDALUCIA` del `sources/MANIFEST.json`, commit `feeb17585f1e3df312b83aae43ad8f81ce6f41f2`,
SHA-256 `dc52bd9a0cea483fe84f9c78c4b146be5370a84d4c6398db0dd98f5bec6097de`, líneas 243 a 288). Los
dos artículos llevan notas `<small>` de consolidación —la del apartado 1 del art. 9, de la Ley 7/2024,
de 23 de diciembre, y las cuatro del art. 10, de las leyes 1/2022, 7/2024 y 8/2025—, que se excluyen
como notas conforme a `sources/README.md`: el cuerpo transcrito es el vigente en 2026. El fichero
fijado no contiene ninguna redacción con efectos 1 de enero de 2027 (`AGENTS.md` §5.10; cero
coincidencias de «2027» en el fichero, `sources/README.md` § «Riesgos por comunidad»).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **La base máxima de 9.040 euros es una cota de la base, no de la deducción (art. 9.3).** El
   apartado 3 dice «La base máxima de esta deducción será de 9.040 euros anuales», y la redacción
   estatal a 31 de diciembre de 2012 que el propio apartado invoca —art. 68.1 LIRPF,
   `sources/aux/2012/BOE-A-2006-20764.pre2013-898f5be7b355.md`, entrada `LIRPF_35_2006_PRE2013` del
   `MANIFEST`— solo fija esa base máxima, sin un límite en euros distinto de ella. La salida es, por
   tanto, `6 % × min(cantidades satisfechas; 9.040)` —542,40 euros como máximo—, y la spec congelada
   llama al campo `maximum_deduction_base` y no `maximum_deduction`, que es el nombre que el art. 10
   usa para su tope. Es la duda D-4 del Planner, resuelta así en el backlog.
2. **El tramo estatal del art. 78 LIRPF no se suma.** La cláusula de apertura del art. 9.1 («Sin
   perjuicio de la aplicación del tramo autonómico de la deducción por inversión en vivienda habitual
   establecida en la normativa estatal … en los casos que proceda») no tiene contenido en 2026: el
   art. 78 LIRPF quedó suprimido con efectos 1 de enero de 2013 y no queda tramo estatal que sumar a
   la deducción autonómica. Lo fija el ticket W2-AN-01 (`Andalucia_scale`, art. 23) y aquí solo se
   hereda: el *scope* devuelve la deducción autonómica y nada más.
3. **Las letras a) y b) del art. 9.1 son alternativas, y el art. 10.2 también.** «Siempre que
   concurra alguna de las siguientes condiciones» (art. 9.1) se modela con una sola condición
   disyuntiva: dos `exception` hermanas del mismo `label` harían saltar `Conflict` cuando un mismo
   contribuyente es joven y tiene vivienda protegida, y encadenarlas describiría una prelación que el
   texto no fija (`AGENTS.md` §1.2 y §5; `docs/CATALA_1X_SPEC.md` §6). En el art. 10 el apartado 2
   («No obstante, cuando … tenga la consideración de persona con discapacidad, siempre que concurran
   los requisitos de los párrafos a) y b) del apartado anterior») es una situación subjetiva más, que
   sustituye a las del apartado 1 —no exige la edad ni la condición de víctima, solo la base
   imponible y el NIF del arrendador— y eleva el tope a 1.500 euros. Por eso
   `subjective_requirement_met` incluye la discapacidad y `maximum_deduction` elige el tope.
4. **«Menor de 35 años» es `completed_age < 35` y «mayores de 65 años» es `completed_age >= 65`**
   (ADR 003 §1.1 y §1.3, que integra el ADR 002). La edad se computa en años cumplidos a la fecha de
   devengo del Impuesto con `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF y ADR 001): el aniversario
   se recorta al último día del mes cuando el día de nacimiento no existe en el año de referencia, de
   modo que quien nace el 29 de febrero cumple el 28 de febrero en los años no bisiestos. 35 años
   exactos no dan derecho al art. 9.1.b) ni al art. 10.1; 65 años exactos sí dan derecho al art.
   10.1.
5. **Los límites de base imponible son `<=`** (art. 9.2 y art. 10.1.a): «no sea superior a 25.000
   euros, en tributación individual, o a 30.000 euros, en caso de tributación conjunta» es la fila «no
   supere U» de la tabla del ADR 003 §1.1. La suma es la de las bases imponibles general (art. 48
   LIRPF) y del ahorro (art. 49 LIRPF), que entran como dos `money` separados; una base general
   negativa es un supuesto legal y se conserva con su signo (ADR 003 §4.1). En tributación conjunta el
   límite de 30.000 euros se aplica a la suma de las bases imponibles de la unidad familiar de los
   arts. 82 a 84 LIRPF, así que el contrato exige que el llamador pase esas bases ya sumadas: el
   *scope* no reconstruye la composición de la unidad ni prorratea el límite entre sus miembros.
6. **Un solo redondeo en cada deducción (AGENTS.md §5.4 y ADR 003 §3.c.1 y §3.d.1).** El porcentaje se
   compone en `decimal` sobre la base —acotada antes en su máximo legal cuando lo hay— y la conversión
   a `money` se hace una sola vez con `$1.00 * (…)`. El importe se acota después en `$0`, porque toda
   deducción en cuota es una minoración y no puede ser negativa (ADR 003 §4.1, regla de las
   deducciones), y en nada más.
7. **El tope de 1.200 euros del art. 10.1 y el de 1.500 del art. 10.2 son cotas de la deducción, no
   de la base.** El texto dice «una deducción del 15% … de las cantidades satisfechas …, con un límite
   máximo de 1.200 euros anuales», es decir, un límite del importe deducible: se aplica con
   `Money.min` sobre el producto ya expresado en euros (ADR 003 §3.b), a diferencia del art. 9.3, que
   acota la base. El tope del apartado 2 no es adicional al del apartado 1: lo sustituye.
8. **El art. 10.4 no prorratea.** «Cuando haya más de un contribuyente con derecho … la misma se
   aplicará sobre la base de las cantidades que cada declarante hubiera satisfecho, con los límites
   máximos de deducción previstos en los apartados 1 y 2, para cada caso»: cada declarante aplica el
   tope entero sobre lo que ha pagado él (ADR 005 §3, que confirma la lectura congelada para el art.
   10.4). El reparto de los pagos gananciales por mitades es del llamador, y por eso el *scope* no
   recibe el número de declarantes ni divide por él.
9. **La tributación conjunta la resuelve el llamador.** En el art. 9.1.b) el requisito de la edad
   «deberá cumplirlo, al menos, uno de los cónyuges o, en su caso, el padre o la madre en el supuesto de
   familias monoparentales», y el art. 10.3 repite la regla para el alquiler: el contrato recibe una
   única fecha de nacimiento, la de quien cumple el requisito, y el *scope* no reconstruye la
   composición de la unidad familiar (ADR 003 §4.4).
10. **Los hechos acreditados entran como booleanos y no se comprueban (ADR 003 §4.2 y §4.4).** La
    calificación de vivienda protegida conforme a la normativa andaluza (art. 9.1.a), la identificación
    del arrendador con su NIF en la autoliquidación (art. 10.1.b) y la consideración de víctima de
    violencia doméstica (art. 6) o de víctima del terrorismo y persona afectada (art. 7) son hechos que
    el contribuyente acredita y el llamador aporta ya depurados.
11. **El concepto de vivienda habitual y los supuestos de los apartados 4 a 6 del art. 9 no se
    modelan.** El art. 2 remite el concepto a la normativa estatal vigente a 31 de diciembre de 2012 y
    el art. 9.6 hace lo propio con el de rehabilitación; los supuestos de nulidad matrimonial,
    divorcio o separación judicial (art. 9.4) y de adquisición de una vivienda habiendo disfrutado de
    la deducción por otras anteriores, con o sin reinversión (art. 9.5), son hechos y circunstancias
    que el llamador aporta ya resueltos. El *scope* recibe únicamente las cantidades que dan derecho a
    la deducción.
12. **Ninguna condición negativa (AGENTS.md §1.2).** La regla general de los dos *scope* es «sin los
    requisitos del precepto no hay deducción» y el derecho entra como `exception` con la condición
    positiva completa; no hay dos supuestos que puedan concurrir sobre la misma salida, así que no
    hace falta ningún `not` para esquivar un `Conflict`.

## La `catala-metadata` congelada por el Planner

Es la de `docs/wave2_backlog/andalucia.json`, ticket `W2-AN-03`, huella
`9a42a0f14067f8b3914c6cc4b78860a68becdd825a5220539b06dc8f013eb32f`, reproducida aquí completa y sin
cambios. No se modifica sin pasar por el Planner (`AGENTS.md` §5.1 y §5.8).

```catala-metadata
declaration scope AndaluciaPrimaryResidenceInvestmentDeduction:
  # Art. 9.1: deducción del 6 % de las cantidades satisfechas en el período impositivo
  # por la adquisición o rehabilitación de la vivienda habitual.
  input housing_investment_amounts content money
  # Art. 9.1.a): la vivienda tiene la calificación de protegida conforme a la normativa
  # de la Comunidad Autónoma de Andalucía.
  input protected_housing content boolean
  # Art. 9.1.b) y art. 61.3.ª LIRPF: «menor de 35 años» a la fecha de devengo. En
  # tributación conjunta basta uno de los cónyuges y en las familias monoparentales el
  # padre o la madre (art. 9.1.b), párrafo segundo): el llamador pasa la fecha de
  # nacimiento de quien cumple el requisito.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 9.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal age_requirement_met content boolean
  internal income_limit_met content boolean
  # Art. 9.3: base máxima de 9.040 euros anuales, que es también el límite máximo de la
  # deducción en la redacción estatal vigente a 31 de diciembre de 2012 (art. 68.1
  # LIRPF, instantánea LIRPF_35_2006_PRE2013).
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output primary_residence_investment_deduction content money

declaration scope AndaluciaPrimaryResidenceRentDeduction:
  # Art. 10.1: deducción del 15 % de las cantidades satisfechas en el período por el
  # alquiler de la vivienda habitual, con un límite máximo de 1.200 euros anuales.
  input rent_deduction_base content money
  # Art. 10.1 y art. 61.3.ª LIRPF: menor de 35 años o mayor de 65 años a la fecha de
  # devengo; en tributación conjunta basta uno de los cónyuges o el padre o la madre de
  # la familia monoparental (art. 10.3): el llamador pasa la fecha de nacimiento de quien
  # cumple el requisito.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 10.1: víctima de violencia doméstica (art. 6) o víctima del terrorismo y
  # personas afectadas (art. 7).
  input victim_of_domestic_violence content boolean
  input victim_of_terrorism_or_affected_person content boolean
  # Art. 10.1.b): el contribuyente identifica al arrendador con su NIF en la
  # autoliquidación (hecho acreditado del llamador, ADR 003 §4.2).
  input landlord_tax_identification_number_provided content boolean
  # Art. 10.2: persona con discapacidad; el límite de la deducción pasa a 1.500 euros
  # anuales.
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  # Art. 10.1.a): suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal subjective_requirement_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output primary_residence_rent_deduction content money
```

## Artículo 9. Deducción autonómica por inversión en vivienda habitual que tenga la consideración de protegida y por las personas jóvenes.

1\. Sin perjuicio de la aplicación del tramo autonómico de la deducción por inversión en vivienda habitual establecida en la normativa estatal del impuesto sobre la renta de las personas físicas, en los casos que proceda, se establece una deducción del 6 % por las cantidades satisfechas en el período impositivo por la adquisición o rehabilitación del inmueble que constituya o vaya a constituir la vivienda habitual del contribuyente, siempre que concurra alguna de las siguientes condiciones en la fecha del devengo del impuesto:

a) Que la vivienda tenga la calificación de protegida, de conformidad con la normativa de la Comunidad Autónoma de Andalucía.

b) Que el adquirente sea menor de 35 años. En caso de tributación conjunta, el requisito de la edad deberá cumplirlo, al menos, uno de los cónyuges o, en su caso, el padre o la madre en el supuesto de familias monoparentales.

2\. Para la aplicación de la deducción es requisito que la suma de las bases imponibles general y del ahorro no sea superior a 25.000 euros, en tributación individual, o a 30.000 euros, en caso de tributación conjunta.

3\. La base y el límite máximo de la deducción prevista en el apartado 1 se determinarán de acuerdo con los requisitos y circunstancias previstos en la normativa estatal del impuesto sobre la renta de las personas físicas vigente a 31 de diciembre de 2012. La base máxima de esta deducción será de 9.040 euros anuales y estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de medidas de reforma económica, y demás gastos derivados de la misma. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se minorarán en las cantidades obtenidas por la aplicación del citado instrumento.

El apartado 1 fija el 6 por ciento y las dos condiciones alternativas —vivienda protegida o adquirente
menor de 35 años—, el apartado 2 el límite de base imponible y el apartado 3 la base máxima. Los
apartados 4 a 6 son hechos y conceptos del llamador (nota 11).

```catala
scope AndaluciaPrimaryResidenceInvestmentDeduction:
  # Art. 9.1.b) y art. 61.3.ª LIRPF: «Que el adquirente sea menor de 35 años», con la edad cumplida a
  # la fecha de devengo del Impuesto (ADR 001 y ADR 003 §1.3). El aniversario se recorta al último día
  # del mes cuando el día de nacimiento no existe en el año de la fecha de referencia.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 9.1.b): «menor de 35 años» es `completed_age < 35` (ADR 003 §1.1): 35 años exactos quedan
  # fuera. El texto no exige simultanearlo con la letra a), porque el apartado 1 pide «alguna de las
  # siguientes condiciones» (nota 3).
  definition age_requirement_met equals taxpayer_age < 35

  # Art. 9.2: «la suma de las bases imponibles general y del ahorro no sea superior a 25.000 euros, en
  # tributación individual, o a 30.000 euros, en caso de tributación conjunta». «No sea superior» es
  # `<=` (ADR 003 §1.1). Una base general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF,
  # ADR 003 §4.1): el límite se cumple igual y no se recorta.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $25,000.00
    else (general_tax_base + savings_tax_base) <= $30,000.00

  # Art. 9.3: «La base máxima de esta deducción será de 9.040 euros anuales». Es una cota de la base
  # —la redacción estatal de 2012 a la que remite solo fija esa base máxima—, no un límite del importe
  # deducible (nota 1).
  definition maximum_deduction_base equals $9,040.00

  # Art. 9.1: «una deducción del 6 %».
  definition coefficient equals 6%

  # Art. 9.1, 2 y 3: sin vivienda protegida ni adquirente menor de 35 años, o con la suma de las bases
  # por encima de su límite, no hay deducción.
  label no_right_to_primary_residence_investment_deduction_art_9
  definition primary_residence_investment_deduction equals $0

  # Art. 9.1, 2 y 3: el derecho es alternativo por la letra a) o por la letra b) —«siempre que
  # concurra alguna de las siguientes condiciones»— y acumulativo con el límite del apartado 2. La
  # cadena se compone en `decimal` sobre la base ya acotada y la conversión a `money` es única; el
  # importe se acota después en `$0` porque ninguna deducción en cuota puede ser negativa (ADR 003
  # §4.1).
  label primary_residence_investment_deduction_art_9
  exception no_right_to_primary_residence_investment_deduction_art_9
  definition primary_residence_investment_deduction
  under condition (protected_housing or age_requirement_met) and income_limit_met
  consequence equals
    Money.max of $0,
      ($1.00
       * (coefficient
          * decimal of (Money.min of housing_investment_amounts, maximum_deduction_base)))
```

## Artículo 10. Deducción autonómica por cantidades invertidas en el alquiler de vivienda habitual.

1\. Tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción del 15%, con un límite máximo de 1.200 euros anuales, de las cantidades satisfechas en el período impositivo por alquiler de la que constituya su vivienda habitual, los contribuyentes que a la fecha de devengo del impuesto sean menores de 35 años o mayores de 65 años o que tengan la consideración de víctima de violencia doméstica, víctima del terrorismo o de personas afectadas, siempre que concurran los siguientes requisitos:

a) Que la suma de las bases imponibles general y del ahorro no sea superior a 25.000 euros en tributación individual o a 30.000 euros en caso de tributación conjunta.

b) Que el contribuyente identifique al arrendador o arrendadora de la vivienda haciendo constar su número de identificación fiscal (NIF) en la correspondiente autoliquidación.

2\. No obstante, cuando a la fecha del devengo del impuesto el contribuyente tenga la consideración de persona con discapacidad, siempre que concurran los requisitos de los párrafos a) y b) del apartado anterior, la deducción prevista en este artículo será del 15%, con el límite de 1.500 euros anuales, de las cantidades satisfechas en el período impositivo por alquiler de la que constituya su vivienda habitual.

3\. En caso de tributación conjunta, el requisito que origine el derecho a aplicar esta deducción deberá cumplirlo, al menos, uno de los cónyuges o, en su caso, el padre o la madre en el supuesto de familias monoparentales.

4\. Cuando haya más de un contribuyente con derecho a la aplicación de la deducción, la misma se aplicará sobre la base de las cantidades que cada declarante hubiera satisfecho, con los límites máximos de deducción previstos en los apartados 1 y 2, para cada caso.

El apartado 1 fija el 15 por ciento, el tope de 1.200 euros, las cuatro situaciones subjetivas —menor
de 35 años, mayor de 65, víctima de violencia doméstica, víctima del terrorismo o persona afectada— y
los dos requisitos acumulativos de las letras a) y b); el apartado 2 sustituye esas situaciones por la
de persona con discapacidad y eleva el tope a 1.500 euros; el apartado 3 atribuye la conjunta a quien
cumpla el requisito; y el apartado 4 deja el tope entero en manos de cada declarante sobre lo que ha
pagado él (notas 3, 7, 8 y 9).

```catala
scope AndaluciaPrimaryResidenceRentDeduction:
  # Art. 10.1 y art. 61.3.ª LIRPF: edad cumplida a la fecha de devengo con `Fiscal_types.CompletedAge`
  # (ADR 001 y ADR 003 §1.3).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 10.1, 10.2 y 10.3: «menores de 35 años o mayores de 65 años o … víctima de violencia
  # doméstica, víctima del terrorismo o de personas afectadas» (apartado 1) y, además, «cuando … tenga
  # la consideración de persona con discapacidad» (apartado 2), que sustituye a las anteriores y no se
  # acumula a ellas. «Menor de N años» es `< N` y «mayor de N años» es `>= N` (ADR 002 y ADR 003
  # §1.1): 35 años exactos no dan derecho y 65 exactos sí. Las cuatro situaciones son alternativas y
  # ninguna condición negativa las enfrenta (notas 3 y 12).
  definition subjective_requirement_met equals
    taxpayer_age < 35
    or taxpayer_age >= 65
    or victim_of_domestic_violence
    or victim_of_terrorism_or_affected_person
    or taxpayer_disability_level = Between33And65
    or taxpayer_disability_level = AtLeast65

  # Art. 10.1.a): «la suma de las bases imponibles general y del ahorro no sea superior a 25.000 euros
  # en tributación individual o a 30.000 euros en caso de tributación conjunta», que es `<=` (ADR 003
  # §1.1). El apartado 2 exige este mismo requisito a las personas con discapacidad.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $25,000.00
    else (general_tax_base + savings_tax_base) <= $30,000.00

  # Art. 10.1 y 10.2: el «límite máximo de 1.200 euros anuales» del apartado 1 y el «límite de 1.500
  # euros anuales» del apartado 2 son cotas de la deducción y el segundo sustituye al primero cuando
  # el contribuyente es persona con discapacidad (nota 7).
  definition maximum_deduction equals
    if taxpayer_disability_level = Between33And65 or taxpayer_disability_level = AtLeast65
    then $1,500.00
    else $1,200.00

  # Art. 10.1 y 10.2: «una deducción del 15%».
  definition coefficient equals 15%

  # Art. 10.1, 2, 3 y 4: sin situación subjetiva, sin base imponible dentro del límite o sin el NIF del
  # arrendador en la autoliquidación no hay deducción.
  label no_right_to_primary_residence_rent_deduction_art_10
  definition primary_residence_rent_deduction equals $0

  # Art. 10.1, 2, 3 y 4: las tres condiciones son acumulativas —situación subjetiva, límite de base
  # imponible e identificación del arrendador— y la cadena se compone en `decimal` con una sola
  # conversión a `money`; el tope se aplica sobre ese importe (ADR 003 §3.b y §3.d.1) y el resultado se
  # acota en `$0` (ADR 003 §4.1).
  label primary_residence_rent_deduction_art_10
  exception no_right_to_primary_residence_rent_deduction_art_10
  definition primary_residence_rent_deduction
  under condition
    subjective_requirement_met
    and income_limit_met
    and landlord_tax_identification_number_provided
  consequence equals
    Money.max of $0,
      (Money.min of maximum_deduction,
        ($1.00 * (coefficient * decimal of rent_deduction_base)))
```
