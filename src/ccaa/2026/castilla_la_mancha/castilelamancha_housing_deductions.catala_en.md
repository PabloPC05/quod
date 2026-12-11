> Module CastileLaMancha_housing_deductions
> Using Fiscal_types

# W2-CM-09 — Deducciones por intereses de la primera vivienda, adquisición o rehabilitación en zonas rurales y ahorro-inversión para la primera vivienda (arts. 12, 12 ter y 12 octies)

Las tres deducciones de la cuota íntegra autonómica de Castilla-La Mancha que recaen sobre la primera
vivienda habitual: la del art. 12, por los intereses de la financiación ajena de la primera vivienda
habitual de los menores de 40 años; la del art. 12 ter, por la adquisición o rehabilitación de la
vivienda habitual en municipios pequeños de las zonas rurales de la Ley 2/2021; y la del art. 12
octies, por el ahorro-inversión en cuentas separadas destinadas a la primera vivienda habitual.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md` (Ley
8/2013, de 21 de noviembre, norma de Castilla-La Mancha del `sources/MANIFEST.json`, commit
`48d5294f256160c6c3bca73b014a17696f623da0`, líneas 447 a 453, 485 a 517 y 611 a 640). El art. 12 lleva
una nota `<small>` de consolidación de la Ley 1/2023 (línea 455), el art. 12 ter otra de la Ley 2/2021
(línea 519) y el art. 12 octies dos de la Ley 1/2026 (líneas 641 y 643); se excluyen como notas
conforme a `sources/README.md`, y el cuerpo transcrito es el vigente en 2026. La nota de la línea 643
precisa que las deducciones de la Ley 1/2026 se aplican a hechos imponibles producidos a partir del
período impositivo iniciado el 1 de enero de 2025, de modo que el art. 12 octies sí rige en el
ejercicio que este módulo modela. El fichero fijado no incluye ninguna redacción con efectos 1 de
enero de 2027 para estos tres artículos (`AGENTS.md` §5.10).

Decisiones de modelado que la letra de los tres artículos no cierra por sí sola y que se aplican aquí:

1. **La edad de los dos artículos no se mide igual.** El art. 12 exige «menores de 40 años» y el art.
   12 octies.1 «menores de 36 años», que se traducen a `completed_age < 40` y `completed_age < 36`
   (ADR 003 §1.1, que integra el ADR 002): la edad exacta queda fuera. Pero el art. 12 octies.3.a)
   añade que «podrán incluirse en la deducción las aportaciones que el obligado realice en la cuenta
   dentro del ejercicio en el que cumpla los 36 años», así que el ejercicio en que se cumplen los 36
   no pierde el derecho y el requisito se cumple con `completed_age <= 36` sobre la edad cumplida a la
   fecha de devengo (art. 61.3.ª LIRPF, `Fiscal_types.CompletedAge`). El detalle se razona en la nota
   de la sección del art. 12 octies.
2. **Las bases imponibles entran separadas y con su signo.** El art. 12 y el art. 12 octies.5 miden
   «la suma de la base imponible general y la del ahorro»: los dos `money` se suman en el *scope*, y
   una base general negativa —supuesto legal de los arts. 48.a y 50.3 LIRPF— se conserva con su signo y
   cumple el límite igual, sin recortarse a `$0` (ADR 003 §4.1).
3. **«No sea superior a» es `<=` en los cuatro umbrales de base imponible** (arts. 12.a, 12.b, 12
   octies.5): 12.500 y 27.000 euros en tributación individual y 25.000 y 36.000 en conjunta (ADR 003
   §1.1, fila «no supere U»).
4. **Los dos límites del art. 12 son importes de deducción, no de base.** Las letras a) y b) fijan
   «150 euros» y «100 euros» como cuantía deducible máxima del 100 por 100 de los intereses satisfechos
   (Manual de Renta 2025), de modo que el `Money.min` se aplica sobre la cantidad satisfecha y el tramo
   se elige por la suma de las bases, sin ningún producto que encadenar: no hay redondeo compuesto en
   este artículo.
5. **Los tramos del art. 12 son excluyentes y se resuelven en cascada por el texto.** La letra a)
   agota su supuesto hasta 12.500 euros individuales o 25.000 conjuntos; por encima de ese importe y
   hasta 27.000 o 36.000 el límite es el de la letra b); por encima de 27.000 o 36.000 no hay
   deducción. Los dos tramos se aplican sobre la misma suma de bases, así que no pueden concurrir.
6. **La base del art. 12 ter se compone en `decimal` con una sola conversión final (AGENTS.md §5.4,
   ADR 003 §3.d.1 y ADR 007 §16).** La base es `min(12.000; min(base máxima total; cantidades
   satisfechas))`, donde la base máxima total es `min(180.000 × cuota de titularidad; cantidades
   satisfechas) − subvenciones − cantidades ya deducidas en viviendas anteriores`, y el 15 por 100 se
   aplica después en `decimal` sobre esa base. El tope de 180.000 euros repartido por titularidad es un
   importe calculado y no un importe que la ley nombre, así que se arrastra en `decimal` y no se
   redondea a `money` a mitad de la cadena: la única conversión es la que produce la deducción. La
   `catala-metadata` congelada declara `money` los dos intermedios —`maximum_total_base` y
   `deduction_base`—, y como el bloque es un contrato cerrado que no admite variables nuevas
   (`clerk` rechaza un interno que la metadata no declare), cada uno se convierte una sola vez en su
   propia definición y la composición de la deducción escribe la cadena exacta en su `consequence`.
7. **El tope de 180.000 euros está «referido a la vivienda» y se prorratea por titularidad; el de
   12.000 euros no.** Así lo fija el art. 12 ter.2 y lo confirma el Manual de Renta 2025: la base
   máxima total de la deducción se distribuye entre los adquirentes en proporción a su porcentaje de
   titularidad, mientras que la base máxima anual de 12.000 euros es única por declaración. El
   porcentaje de titularidad se acota en `[0, 1]` (ADR 003 §3.e.2) para que una cuota fuera de dominio
   no amplíe el tope legal ni convierta la deducción en una cantidad negativa.
8. **El concepto de vivienda habitual y los requisitos que la ley pide comprobar fuera del *scope* no
   se reimplementan.** El art. 12 ter.6 define la vivienda habitual con remisión al concepto estatal y
   el art. 12 octies.4 remite a su vez al art. 12 ter.6.a) (`AGENTS.md` §1.3); los requisitos del art.
   12 ter.5 (incremento del patrimonio comprobado) y del art. 12 octies.3.c) (saldo de la cuenta en la
   fecha de devengo) son hechos que el contribuyente acredita y el llamador entrega ya depurados, como
   booleanos, sin que el *scope* los compruebe (ADR 003 §4.2 y §4.4).
9. **La pertenencia del municipio a las zonas del art. 12 de la Ley 2/2021 es una entrada booleana.**
   La Ley 2/2021 no está fijada en `sources/MANIFEST.json`: la calificación del municipio la resuelve
   el llamador y el *scope* recibe el hecho ya depurado junto con la población del padrón a 1 de enero,
   que es el que manda por la disposición adicional segunda de la Ley 8/2013 (líneas 1186 a 1188 del
   fichero fijado). «Población inferior a 5.000 habitantes» es `< 5.000` (ADR 003 §1.1).
10. **El requisito del art. 12 ter.1.b) —adquisición o rehabilitación a partir del 1 de enero de
    2021— no viaja como entrada.** La `catala-metadata` congelada no declara ningún campo de fecha para
    ese requisito, así que el *scope* no puede comprobarlo: el contrato es que el llamador solo pasa
    cantidades que cumplan el requisito, y queda abierto como duda en el cierre del ticket.
11. **En la tributación conjunta del art. 12 octies el *scope* recibe la aportación propia ya
    separada.** El art. 12 octies.3.b) prorratea el importe de la deducción «en función a la aportación
    realizada por cada uno de ellos»; el reparto entre los miembros de la unidad familiar es del
    llamador y el *scope* no reconstruye la unidad ni divide por el número de declarantes (ADR 003
    §4.4).
12. **Ningún supuesto se silencia con una condición negativa (AGENTS.md §1.2).** Los tres *scope*
    tienen una regla general sin derecho —`$0`— y una única `exception` con la condición positiva
    completa, encadenada con `label`; no hay dos supuestos que puedan concurrir sobre la misma salida y
    no hace falta ningún `not`.
13. **Toda deducción se acota en `$0` (ADR 003 §4.1, regla de las deducciones).** Un importe negativo
    satisfecho, depositado o invertido es un dato fuera de dominio del llamador y nunca puede
    convertir la deducción en una suma.

## La `catala-metadata` congelada por el Planner

Es la de `docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-09`, huella
`c30e13fcfc9cd259512ae677697432965ea18a5fd81af1ec2c526be73e679b81`, reproducida aquí completa y sin
cambios. No se modifica sin pasar por el Planner (`AGENTS.md` §5.1 y §5.8).

```catala-metadata
declaration scope CastileLaManchaFirstHomeInterestDeduction:
  # Art. 12: «las cantidades satisfechas durante el período impositivo en concepto de intereses
  # por la financiación ajena concertada para la adquisición de la primera vivienda habitual»
  # (el Manual de Renta 2025 concreta la cuantía en el 100 por 100 de esas cantidades).
  input mortgage_interest_amounts_paid content money
  # Art. 12, párrafo primero: «contribuyentes menores de 40 años» a la fecha de devengo, con la
  # edad calculada por el llamador con `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF).
  input taxpayer_age content integer
  # Art. 12: «siempre que el préstamo o crédito sea a interés variable».
  input variable_interest_loan content boolean
  # Art. 12.a) y b): límites de 150 y 100 euros según la suma de la base imponible general y la
  # del ahorro (12.500 y 27.000 euros en individual; 25.000 y 36.000 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal combined_tax_base content money
  internal income_limit_met content boolean
  internal age_requirement_met content boolean
  internal maximum_deduction content money
  output first_home_interest_deduction content money

declaration scope CastileLaManchaRuralHomeAcquisitionDeduction:
  # Art. 12 ter.1: el 15 por 100 de las cantidades satisfechas por la adquisición o
  # rehabilitación de la vivienda habitual en un municipio de las zonas del art. 12 de la
  # Ley 2/2021 con población inferior a 5.000 habitantes.
  input housing_investment_amounts_paid content money
  input municipality_population content integer
  input municipality_in_article_12_zone content boolean
  # Art. 12 ter.2: la base máxima total es de 180.000 euros, «referida a la vivienda», y se
  # distribuye entre los adquirentes en proporción a su porcentaje de titularidad; la base
  # máxima anual es de 12.000 euros.
  input ownership_share content decimal
  # Art. 12 ter.3: minoración por las cantidades invertidas en viviendas anteriores que ya
  # hubieran sido objeto de deducción y por la ganancia exenta por reinversión.
  input previous_deducted_investment_amounts content money
  # Art. 12 ter.2: minoración por las subvenciones de la Junta para la adquisición o
  # rehabilitación de la vivienda.
  input regional_subsidies_received content money
  # Art. 12 ter.5: el patrimonio comprobado al final del período debe exceder del inicial al
  # menos en la cuantía de las inversiones realizadas.
  input patrimony_increase_met content boolean
  internal maximum_total_base content money
  internal maximum_annual_base content money
  internal deduction_base content money
  internal deduction_coefficient content decimal
  output rural_home_acquisition_deduction content money

declaration scope CastileLaManchaHomeSavingsAccountDeduction:
  # Art. 12 octies.1: el 15 por 100 de las cantidades depositadas en cuentas de entidades de
  # crédito destinadas, antes de 6 años desde la apertura, a la adquisición o construcción de la
  # primera vivienda habitual en Castilla-La Mancha, por contribuyentes menores de 36 años.
  input account_deposits_amounts content money
  input taxpayer_age content integer
  # Art. 12 octies.3.c): el saldo de la cuenta a la fecha de devengo debe superar al del devengo
  # anterior al menos en el importe que dio derecho a la deducción.
  input account_balance_increase_met content boolean
  # Art. 12 octies.5: la base imponible (general más ahorro) no puede superar 27.000 euros en
  # tributación individual ni 36.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 12 octies.3.b): en tributación conjunta el importe se prorratea en función de la
  # aportación de cada contribuyente; el scope recibe la aportación propia ya separada.
  internal combined_tax_base content money
  internal income_limit_met content boolean
  internal age_requirement_met content boolean
  internal maximum_deduction content money
  internal deduction_coefficient content decimal
  output home_savings_deduction content money
```

###### Artículo 12. Deducción por los gastos en intereses por la financiación ajena de la adquisición de primera vivienda habitual por menores de 40 años.

Los contribuyentes menores de 40 años podrán deducirse de la cuota íntegra autonómica las cantidades satisfechas durante el período impositivo en concepto de intereses por la financiación ajena concertada para la adquisición de la primera vivienda habitual, siempre que el préstamo o crédito sea a interés variable, con los siguientes límites:

a) 150 euros, para los contribuyentes cuya suma de la base imponible general y de la base imponible del ahorro del periodo impositivo no sea superior a 12.500 euros en tributación individual o a 25.000 euros en tributación conjunta.

b) 100 euros, para los contribuyentes cuya suma de la base imponible general y de la base imponible del ahorro del periodo impositivo no sea superior a 27.000 euros en tributación individual o a 36.000 euros en tributación conjunta.

El artículo tiene una sola regla de cuantía —el 100 por 100 de los intereses satisfechos— y dos límites
en euros que dependen de la suma de las bases imponibles y del modo de tributación. Los dos límites son
cotas del importe deducible y no de la base (nota 4), los tramos se resuelven en cascada (nota 5) y la
suma de las bases conserva el signo de una base general negativa (nota 2).

```catala
scope CastileLaManchaFirstHomeInterestDeduction:
  # Art. 12.a) y b): «la suma de la base imponible general y de la base imponible del ahorro del
  # periodo impositivo». Las dos bases entran separadas y una base general negativa (arts. 48.a y
  # 50.3 LIRPF) se conserva con su signo (ADR 003 §4.1).
  definition combined_tax_base equals general_tax_base + savings_tax_base

  # Art. 12, párrafo primero: «contribuyentes menores de 40 años» es `completed_age < 40` (ADR 003
  # §1.1 y ADR 002): con 40 años exactos no hay derecho. La edad la calcula el llamador a la fecha de
  # devengo con `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF).
  definition age_requirement_met equals taxpayer_age < 40

  # Art. 12.a) y b): «no sea superior a 12.500 euros en tributación individual o a 25.000 euros en
  # tributación conjunta» (letra a) y «no sea superior a 27.000 euros en tributación individual o a
  # 36.000 euros en tributación conjunta» (letra b). El límite superior de la letra b) decide si hay
  # derecho: «no superior a» es `<=` (ADR 003 §1.1).
  definition income_limit_met equals
    combined_tax_base
    <= (if filing_mode = Individual then $27,000.00 else $36,000.00)

  # Art. 12.a) y b): el primer tramo de la cascada se agota en 12.500 euros individuales o 25.000
  # conjuntos y su límite es de 150 euros; por encima, y hasta el límite de la letra b), el límite es
  # de 100 euros; por encima de ese último no hay deducción (nota 5).
  definition maximum_deduction equals
    if combined_tax_base <= (if filing_mode = Individual then $12,500.00 else $25,000.00)
    then $150.00
    else (if income_limit_met then $100.00 else $0)

  # Art. 12: con 40 años o más, con un préstamo o crédito a interés fijo, o con la suma de las bases
  # por encima de 27.000 euros individuales o 36.000 conjuntos, no hay deducción.
  label no_right_to_first_home_interest_deduction_art_12
  definition first_home_interest_deduction equals $0

  # Art. 12: las tres condiciones son acumulativas y la cuantía es el 100 por 100 de las cantidades
  # satisfechas en concepto de intereses, acotada por el límite del tramo que corresponda (nota 4). No
  # hay producto que encadenar y el importe se acota en `$0` porque una deducción en cuota no puede
  # ser negativa (ADR 003 §4.1).
  label first_home_interest_deduction_art_12
  exception no_right_to_first_home_interest_deduction_art_12
  definition first_home_interest_deduction
  under condition
    age_requirement_met
    and variable_interest_loan
    and income_limit_met
  consequence equals
    Money.max of $0, (Money.min of maximum_deduction, mortgage_interest_amounts_paid)
```

###### Artículo 12 ter. Deducción por adquisición o rehabilitación de la vivienda habitual en zonas rurales.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica el 15 por ciento de las cantidades que durante el período impositivo satisfagan por la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir su residencia habitual, siempre que se cumplan, simultáneamente, los siguientes requisitos:

a) Que la vivienda esté situada en alguno de los municipios incluidos en las zonas a que se refiere el artículo 12 de la Ley 2/2021, de 7 de mayo, de Medidas Económicas, Sociales y Tributarias frente a la Despoblación y para el Desarrollo del Medio Rural en Castilla-La Mancha, y que la población del mismo sea inferior a 5.000 habitantes.

b) Que la adquisición o rehabilitación de la vivienda se haya producido a partir del 1 de enero de 2021.

2\. La base de esta deducción estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de Medidas de Reforma Económica, y demás gastos derivados de la misma. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se minorarán en las cantidades obtenidas por la aplicación del citado instrumento.

La base máxima total de la deducción será de 180.000 euros, o el importe de adquisición o rehabilitación de la vivienda que da origen a la deducción si este fuera menor, minorado por los importes recibidos de la Junta de Comunidades de Castilla-La Mancha en concepto de subvenciones por la adquisición o rehabilitación de la vivienda. A su vez, la base máxima a aplicar en cada ejercicio será de 12.000 euros.

3\. Cuando se adquiera una vivienda habitual habiendo disfrutado ya de la deducción prevista en este artículo, la base máxima total de la deducción se minorará en las cantidades invertidas en la adquisición de las viviendas anteriores, en tanto dichas cantidades hubieran sido objeto de deducción.

Cuando con ocasión de la enajenación de una vivienda habitual por la que se hubiera practicado la deducción prevista en este artículo se genere una ganancia patrimonial exenta por reinversión, la base de deducción por la adquisición o rehabilitación de la nueva vivienda se minorará en el importe de la ganancia patrimonial a la que se aplique la exención por reinversión. En este caso, no se podrá practicar deducción por la adquisición de la nueva mientras las cantidades invertidas en la misma no superen tanto el precio de la anterior, en la medida en que haya sido objeto de deducción, como la ganancia patrimonial exenta por reinversión.

4\. En los supuestos de nulidad matrimonial, divorcio o separación judicial, el contribuyente podrá seguir practicando esta deducción, en los términos previstos en la normativa estatal del impuesto sobre la renta de las personas físicas, por las cantidades satisfechas en el período impositivo para la adquisición de la que fue durante la vigencia del matrimonio su vivienda habitual, siempre que continúe teniendo esta condición para los hijos comunes y el progenitor en cuya compañía queden.

5\. La aplicación de esta deducción requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el período de la imposición exceda del valor que arrojase su comprobación al comienzo del mismo al menos en la cuantía de las inversiones realizadas, sin computar los intereses y demás gastos de financiación. A estos efectos, no se computarán los incrementos o disminuciones de valor experimentados durante el período impositivo por los elementos patrimoniales que al final del mismo sigan formando parte del patrimonio del contribuyente.

6\. Para la aplicación de la deducción prevista en este artículo se tendrán en cuenta los siguientes conceptos:

a) Con carácter general se considera vivienda habitual del contribuyente la edificación que constituya su residencia durante un plazo continuado de, al menos, tres años. No obstante, se entenderá que la vivienda tuvo el carácter de habitual cuando, a pesar de no haber transcurrido dicho plazo, se produzca el fallecimiento del contribuyente o concurran otras circunstancias que necesariamente exijan el cambio de domicilio, tales como celebración de matrimonio, separación matrimonial, traslado laboral, obtención del primer empleo, o cambio de empleo, u otras análogas justificadas. Para que la vivienda constituya la residencia habitual del contribuyente deberá ser habitada de manera efectiva y con carácter permanente por éste, en un plazo de doce meses, contados a partir de la fecha de adquisición o terminación de las obras. No obstante, se entenderá que la vivienda no pierde el carácter de habitual cuando se produzca el fallecimiento del contribuyente o concurran otras circunstancias que necesariamente impidan la ocupación de la vivienda, en los términos previstos en el párrafo anterior. Cuando sean de aplicación las excepciones previstas en los dos párrafos anteriores, la deducción por adquisición de vivienda se practicará hasta el momento en que se den las circunstancias que necesariamente exijan el cambio de vivienda o impidan la ocupación de la misma.

b) Se entenderá por adquisición de vivienda habitual, la adquisición en sentido jurídico del derecho de propiedad o pleno dominio de la misma, aunque éste sea compartido, siendo indiferente el negocio jurídico que la origine.

Se asimilan a la adquisición de vivienda la construcción o ampliación de la misma, en los siguientes términos:

Ampliación de vivienda: Cuando se produzca el aumento de su superficie habitable, mediante cerramiento de parte descubierta o por cualquier otro medio, de forma permanente y durante todas las épocas del año.

Construcción: Cuando el contribuyente satisfaga directamente los gastos derivados de la ejecución de las obras, o entregue cantidades a cuenta al promotor de aquéllas, siempre que el certificado final de obra se emita en un plazo no superior a cuatro años desde el inicio de la inversión.

c) Se considerarán obras de rehabilitación de la vivienda habitual aquellas que tengan por objeto principal la reconstrucción de la vivienda mediante la consolidación y el tratamiento de las estructuras, fachadas o cubiertas y otras análogas siempre que el coste global de las operaciones de rehabilitación exceda del 25 por ciento del precio de adquisición si se hubiese efectuado ésta durante los dos años inmediatamente anteriores al inicio de las obras de rehabilitación o, en otro caso, del valor de mercado que tuviera la vivienda en el momento de dicho inicio. A estos efectos, se descontará del precio de adquisición o del valor de mercado de la vivienda la parte proporcional correspondiente al suelo.

El importe de la deducción es el 15 por 100 de una base que la ley acota dos veces: una base máxima total
de 180.000 euros por vivienda, repartida entre los adquirentes según su cuota de titularidad y minorada
por las subvenciones de la Junta y por lo ya deducido en viviendas anteriores, y una base máxima anual de
12.000 euros por declaración (notas 6 y 7).

```catala
scope CastileLaManchaRuralHomeAcquisitionDeduction:
  # Art. 12 ter.1: «el 15 por ciento» de las cantidades satisfechas.
  definition deduction_coefficient equals 15%

  # Art. 12 ter.2 y 12 ter.3: la base máxima total es «de 180.000 euros, o el importe de adquisición o
  # rehabilitación de la vivienda que da origen a la deducción si este fuera menor, minorado por los
  # importes recibidos ... en concepto de subvenciones», y el apartado 3 la minora además en las
  # cantidades ya deducidas por viviendas anteriores. El tope de 180.000 euros está «referido a la
  # vivienda» y se distribuye entre los adquirentes en proporción a su porcentaje de titularidad, que
  # se acota en `[0, 1]` (ADR 003 §3.e.2). La `catala-metadata` congelada declara este campo `money`, así
  # que se convierte a `money` solo aquí; la deducción **no** se encadena a él, porque el tope repartido
  # es un importe calculado y no se redondea a mitad de la cadena (ADR 007 §16 y ADR 003 §3.d.1). El
  # suelo en `$0` cubre una subvención o una cantidad ya deducida que agoten la base.
  definition maximum_total_base equals
    Money.max of $0,
      ($1.00
       * (Decimal.max of 0.0,
            ((Decimal.min of
                (decimal of $180,000.00
                 * Decimal.max of 0.0, (Decimal.min of 1.0, ownership_share)),
                decimal of housing_investment_amounts_paid)
             - (decimal of regional_subsidies_received)
             - (decimal of previous_deducted_investment_amounts))))

  # Art. 12 ter.2: «la base máxima a aplicar en cada ejercicio será de 12.000 euros», que es un tope
  # único por declaración, no prorrateable por titularidad (nota 7).
  definition maximum_annual_base equals $12,000.00

  # Art. 12 ter.2: «La base de esta deducción estará constituida por las cantidades satisfechas para la
  # adquisición o rehabilitación de la vivienda», acotada por los dos topes. También `money` por la
  # `catala-metadata` congelada: una sola conversión, y la deducción no se encadena a ella (ADR 007
  # §16). El suelo en `$0` cubre una cantidad satisfecha negativa, dato fuera de dominio del llamador.
  definition deduction_base equals
    Money.max of $0,
      (Money.min of maximum_annual_base,
        (Money.min of maximum_total_base, housing_investment_amounts_paid))

  # Art. 12 ter.1.a): sin municipio de las zonas del art. 12 de la Ley 2/2021, con 5.000 habitantes o
  # más —«inferior a 5.000» es `< 5.000` (ADR 003 §1.1)— o sin el requisito del apartado 5, no hay
  # deducción.
  label no_right_to_rural_home_acquisition_deduction_art_12_ter
  definition rural_home_acquisition_deduction equals $0

  # Art. 12 ter.1, 2, 3 y 5: las condiciones son acumulativas —«siempre que se cumplan, simultáneamente,
  # los siguientes requisitos»— y el 15 por 100 se compone en `decimal` con la base acotada, que incluye
  # el tope de la vivienda repartido por titularidad sin redondear: la conversión a `money` es única
  # (ADR 007 §16 y ADR 003 §3.d.1). La cadena se escribe aquí, y no encadenada a `maximum_total_base` ni
  # a `deduction_base`, porque esos dos campos son `money` por la `catala-metadata` congelada y su
  # redondeo no puede entrar en el importe de la deducción. El `Decimal.max of 0.0` y el `Money.max of
  # $0` dejan a salvo una subvención o una cantidad satisfecha fuera de dominio, que nunca pueden
  # convertir la deducción en una suma (ADR 003 §4.1).
  label rural_home_acquisition_deduction_art_12_ter
  exception no_right_to_rural_home_acquisition_deduction_art_12_ter
  definition rural_home_acquisition_deduction
  under condition
    municipality_in_article_12_zone
    and municipality_population < 5000
    and patrimony_increase_met
  consequence equals
    Money.max of $0,
      ($1.00
       * (deduction_coefficient
          * (Decimal.min of ((decimal of maximum_annual_base),
              (Decimal.max of 0.0,
                ((Decimal.min of
                    ((decimal of $180,000.00)
                     * Decimal.max of 0.0, (Decimal.min of 1.0, ownership_share)),
                    (decimal of housing_investment_amounts_paid))
                 - (decimal of regional_subsidies_received)
                 - (decimal of previous_deducted_investment_amounts)))))))
```

###### Artículo 12 octies. Deducción por ahorro-inversión en la adquisición o construcción de la primera vivienda habitual.

1\. Los contribuyentes menores de 36 años podrán deducirse de la cuota íntegra autonómica un 15 por ciento de las cantidades que se depositen durante el período impositivo en cuentas de entidades de crédito siempre que el importe depositado que haya generado el derecho a la deducción se destine, antes del transcurso de 6 años a partir de la fecha de apertura de la cuenta, a la adquisición o construcción de su primera vivienda habitual. En cualquier caso, esta deberá estar ubicada en el territorio de la Comunidad Autónoma de Castilla-La Mancha.

A los efectos de esta deducción se entenderá por adquisición de vivienda, la adquisición en sentido jurídico del derecho de propiedad o pleno dominio de la misma, sin que tal consideración quede desvirtuada porque esta propiedad se comparta con otros cotitulares.

2\. La deducción máxima total será de 3.000 euros y la deducción máxima anual de 750 euros.

3\. En la aplicación de esta deducción se tendrán en cuenta las siguientes condiciones:

a) Podrán incluirse en la deducción las aportaciones que el obligado realice en la cuenta dentro del ejercicio en el que cumpla los 36 años.

b) Las cuentas en las que se efectúe el depósito de las cantidades base de la deducción deberán estar separadas de cualquier otro tipo de imposición, pudiendo únicamente cada contribuyente mantener una cuenta de este tipo. En el caso de tributación conjunta el importe de la deducción se prorrateará entre los contribuyentes en función a la aportación realizada por cada uno de ellos.

c) Será requisito que el saldo de la cuenta a fecha de devengo del impuesto sea superior a la fecha de devengo del periodo impositivo anterior, al menos por el mismo importe que ha dado derecho a practicarse la deducción.

d) Se entenderá que no se incumple el requisito de disposición cuando las cantidades depositadas que hayan generado el derecho a la deducción se repongan o se aporten íntegramente, con anterioridad al devengo del Impuesto, a una cuenta de la misma o de otra entidad de crédito que cumpla la misma finalidad y condiciones.

e) No se entenderá incumplido el requisito del destino del importe de la cuenta a la adquisición de la vivienda habitual en el supuesto de fallecimiento del contribuyente antes de la finalización de los plazos a que se refieren el apartado 1.

f) Las cantidades depositadas en las cuentas que hayan generado el derecho a la deducción no podrán volver a ser objeto de deducción cuando se destinen a la adquisición de la vivienda habitual.

g) Las cuentas deberán identificarse separadamente en la autoliquidación del impuesto, incluyendo además la fecha de apertura y el incremento de saldo correspondiente al ejercicio.

4\. A los efectos de este impuesto, con carácter general se considera vivienda habitual del contribuyente la definida en el apartado 6.a) del artículo 12 ter.

5\. La aplicación de la deducción prevista en este artículo requerirá que la persona contribuyente tenga una base imponible, entendiendo como tal la suma de la base imponible general y la del ahorro, no superior a 27.000 euros en tributación individual o a 36.000 euros en tributación conjunta.

6\. En el caso de que se produzca un incumplimiento que origine la pérdida del derecho a las deducciones ya practicadas, deberá procederse a la regularización de acuerdo con lo establecido en la normativa estatal del impuesto.

El apartado 1 fija el 15 por 100 y la edad, el apartado 2 los dos topes —3.000 euros en total, que se
agota a lo largo de varios ejercicios, y 750 euros en el ejercicio—, el apartado 3 las condiciones de la
cuenta y el apartado 5 el límite de base imponible. La letra a) del apartado 3 extiende el derecho al
ejercicio en que el contribuyente cumple los 36 años, y por eso el requisito de edad se mide aquí con
`completed_age <= 36` y no con `< 36` (nota 1): quien cumple los 36 años dentro del período impositivo
tiene 36 años cumplidos a la fecha de devengo y sus aportaciones del ejercicio son deducibles.

```catala
scope CastileLaManchaHomeSavingsAccountDeduction:
  # Art. 12 octies.5: «la suma de la base imponible general y la del ahorro». Las dos bases entran
  # separadas y una base general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003
  # §4.1).
  definition combined_tax_base equals general_tax_base + savings_tax_base

  # Art. 12 octies.1 y 3.a): «menores de 36 años» (art. 12 octies.1) con la precisión de que «podrán
  # incluirse en la deducción las aportaciones que el obligado realice en la cuenta dentro del ejercicio
  # en el que cumpla los 36 años» (art. 12 octies.3.a). Un contribuyente que cumple los 36 años dentro
  # del período impositivo tiene 36 años cumplidos a la fecha de devengo, así que el derecho se mide
  # con `completed_age <= 36` (ADR 003 §1.1, ADR 002 y art. 61.3.ª LIRPF): 37 años ya no dan derecho.
  definition age_requirement_met equals taxpayer_age <= 36

  # Art. 12 octies.5: «no superior a 27.000 euros en tributación individual o a 36.000 euros en
  # tributación conjunta», que es `<=` (ADR 003 §1.1).
  definition income_limit_met equals
    combined_tax_base
    <= (if filing_mode = Individual then $27,000.00 else $36,000.00)

  # Art. 12 octies.2: «la deducción máxima anual de 750 euros». El tope total de 3.000 euros del mismo
  # apartado solo se agota a lo largo de varios ejercicios y lo lleva el llamador (nota 6).
  definition maximum_deduction equals $750.00

  # Art. 12 octies.1: «un 15 por ciento» de las cantidades depositadas.
  definition deduction_coefficient equals 15%

  # Art. 12 octies.1, 3.c) y 5: con 37 años o más, con la base imponible por encima de 27.000 euros
  # individuales o 36.000 conjuntos, o sin el incremento de saldo que exige la letra c), no hay
  # deducción.
  label no_right_to_home_savings_deduction_art_12_octies
  definition home_savings_deduction equals $0

  # Art. 12 octies.1, 2 y 3.c): las tres condiciones son acumulativas y el 15 por 100 se compone en
  # `decimal` con una sola conversión a `money`; el tope anual de 750 euros se aplica sobre ese importe
  # (ADR 003 §3.b y §3.d.1) y el resultado se acota en `$0` (ADR 003 §4.1). La aportación propia ya
  # separada de la del cónyuge es lo que el art. 12 octies.3.b) deja al llamador (nota 11).
  label home_savings_deduction_art_12_octies
  exception no_right_to_home_savings_deduction_art_12_octies
  definition home_savings_deduction
  under condition
    age_requirement_met
    and income_limit_met
    and account_balance_increase_met
  consequence equals
    Money.max of $0,
      (Money.min of maximum_deduction,
        ($1.00 * (deduction_coefficient * decimal of account_deposits_amounts)))
```
