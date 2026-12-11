> Module LaRioja_young_home_deductions
> Using Fiscal_types

# W2-LR-10 — Deducciones por inversión en vivienda habitual y por arrendamiento de vivienda habitual de los menores de 36 años (art. 32.11 y 32.12)

Las dos deducciones riojanas de la vivienda habitual del contribuyente joven: el 15 por 100 de las
cantidades satisfechas por la adquisición o rehabilitación de la vivienda habitual, con una base
máxima de 9.000 euros (art. 32.11), y el 10 por 100 de las cantidades no subvencionadas satisfechas
por el alquiler de esa misma vivienda, con el límite de 300 euros por contrato de arrendamiento y el
20 por 100 con el límite de 400 euros cuando la vivienda está en uno de los pequeños municipios del
anexo I (art. 32.12). Los dos *scope* reciben la edad a la fecha de devengo y el límite de base
liquidable ya resuelto, y devuelven el importe de la cuota íntegra autonómica que corresponde a la
declaración del contribuyente.

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (norma
`CCAA_LA_RIOJA` del `sources/MANIFEST.json`, BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`, SHA-256
`5ba12b8ff098152cd41dbe099c455b6928104765d29cba11400dfe34122bee16`): líneas 623 a 644 para el
art. 32.11 completo —sus cinco apartados—, líneas 645 a 668 para el art. 32.12 completo y líneas 1351
a 1393 para el concepto de adquisición de la vivienda habitual del art. 58 bis, al que el art. 32.11.1
remite expresamente. La última línea del bloque del art. 58 bis es la nota de consolidación
`<small>Se añade por el art. 1.15 de la Ley 2/2018 …</small>`, que se transcribe sin el `>` inicial que
el BOE usa para citarla, porque Catala lee cualquier `>` al principio de línea como directiva de
módulo. No hay ninguna otra nota de consolidación dentro de estos bloques.

`docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md` §12 nombra los dos artículos al resolver su
compatibilidad con la deducción del art. 32.2 (adquisición de vivienda habitual en pequeños
municipios): son deducciones compatibles que se suman, cada una sobre sus propias cantidades y con su
propio límite, y el llamador entrega las mismas cantidades a los tres *scope*. Este módulo publica sus
dos importes sin condicionarlos al del art. 32.2 —esa compatibilidad no se modela aquí— y sin añadir
ninguna exclusión que el texto no declare.

## Decisiones de modelado

1. **La base máxima de 9.000 euros acota la base, no la deducción.** «La base máxima de esta deducción
   será de 9.000 euros anuales y estará constituida por las cantidades satisfechas para la adquisición
   o rehabilitación de la vivienda»: el último inciso del apartado 1 recae sobre las cantidades
   satisfechas y el 15 por 100 se aplica después sobre la base ya acotada. Se implementa con el campo
   `internal maximum_base` de la `catala-metadata` congelada y con `deduction_base` como el mínimo
   entre la cantidad recibida y ese tope. El art. 32.11 no fija ningún tope del resultado, así que el
   acotado del 15 por 100 solo puede venir de la base.
2. **«Menores de 36 años» es `completed_age < 36` a la fecha de devengo (ADR 002 y ADR 003 §1.3).** La
   edad se computa en años cumplidos con `Fiscal_types.CompletedAge`, que toma como referencia
   `accrual_date` —la fecha de devengo del art. 12.2 LIRPF— porque el texto lo dice expresamente: «Los
   contribuyentes menores de 36 años **a fecha de devengo del impuesto**» y «Que el contribuyente no
   haya cumplido los 36 años de edad a la fecha de devengo del impuesto». Quien cumple los 36 años el
   día del devengo ya no deduce —el art. 32.12.1.º lo dice con todas las letras, «no haya cumplido los
   36 años», es decir, `< 36`— y quien los cumple al día siguiente sí.
3. **El límite de base liquidable del art. 32.11.4 y del art. 32.12.5.º entra como hecho del
   llamador.** Las dos letras remiten a la base liquidable general y del ahorro «definidas en el
   artículo 50 de la Ley 35/2006» y a los umbrales 18.030 / 30.050 / 1.800 euros, que son la letra común
   de la comunidad (`LaRiojaDeductionsIncomeLimits`, W2-LR-03). Duplicar aquí ese cálculo daría dos
   lecturas del mismo precepto, así que el *scope* recibe `income_limit_met` y no re-limita nada.
4. **La incompatibilidad del art. 32.11.3 y la del art. 32.12.4.º entran como hecho del llamador y se
   modelan como excepción encadenada del derecho, con condición positiva.** El art. 32.11.3 retira la
   deducción a los jóvenes que adquirieron o rehabilitaron su vivienda antes del 1 de enero de 2013
   —«seguirán aplicándose las previstas en la disposición transitoria 1.ª a) y b)»— y el art. 32.12.4.º
   exige «que el contribuyente no tenga derecho durante el mismo periodo impositivo a deducción alguna
   por inversión en vivienda habitual». El *scope* recibe los dos supuestos como booleanos ya resueltos
   y los encadena en el orden de prelación del texto (ADR 003 §4.3): regla general sin derecho,
   `exception` del derecho con los requisitos del apartado 1 y, sobre esa regla, la incompatibilidad
   como segunda `exception` que devuelve `$0`. Así ninguna condición se escribe con `not` —no hay
   `not` que silencie un `Conflict` y cada regla exceptúa a una sola (`AGENTS.md` §1.2)— y las dos
   incompatibilidades se leen como lo que el precepto dice: la deducción transitoria y la deducción por
   inversión en vivienda habitual desplazan a esta.
5. **El arrendamiento lleva dos tipos alternativos, elegidos por el municipio de la vivienda.** «El 10 %
   … con el límite anual de 300 € por contrato de arrendamiento …, con carácter general o, en su caso,
   El 20 % … con el límite anual de 400 € por contrato de arrendamiento …, siempre y cuando la vivienda
   habitual se encuentre situada en uno de los pequeños municipios enumerados en el anexo I». La
   disyunción «o, en su caso» hace que cada contrato lleve su tipo y su tope según el municipio de su
   vivienda, y el booleano `housing_in_small_municipality` de la estructura es el dato que lo resuelve;
   no hay aquí dos deducciones que elegir sino dos escalones del mismo porcentaje.
6. **El tope de 400 euros es de la suma antes del reparto, y el del contrato es por contrato.** El
   Manual de Renta 2025 resuelve el caso mixto que el texto no detalla: «si hay contratos relativos a
   viviendas situadas en los pequeños municipios y otros sobre viviendas situadas en otros municipios, a
   las deducciones relativas a cada uno de los tipos de contrato se les aplicará su respectivo límite
   (400 o 300 euros), y la deducción total aplicada no podrá exceder de 400 euros, tanto en tributación
   individual como en la conjunta». Se congela esa lectura con `internal contract_amounts` —el importe
   de cada contrato, ya acotado por su tope— y `internal deduction_total` —la suma acotada en 400—,
   que es la magnitud sobre la que actúa el prorrateo del párrafo final.
7. **El prorrateo «por partes iguales» se aplica al total y no a cada contrato.** «Cuando dos
   contribuyentes tengan derecho a la aplicación de la deducción, el importe total, sin exceder del
   límite establecido por contrato de arrendamiento, se prorrateará por partes iguales en la declaración
   de cada uno de ellos»: la fracción `1 / taxpayers_sharing_deduction` multiplica el total ya acotado y
   se lleva en `decimal` hasta la conversión única a `money`. En gananciales con declaración individual
   la misma regla reparte la deducción «por partes iguales, aunque el contrato de arrendamiento conste
   sólo a nombre de uno de ellos» (art. 32.12.3.º), y el llamador entrega ya el número de declarantes con
   derecho.
8. **Un solo redondeo por deducción (ADR 003 §3.d.1).** En el art. 32.11 el 15 por 100 se compone sobre
   `decimal` a partir de la base ya acotada y la conversión a `money` es única, en el producto final. En
   el art. 32.12 el porcentaje, el tope por contrato, la suma, el tope total y el prorrateo se arrastran
   en `decimal` y la conversión a `money` es única al final de la cadena. No hay dos productos ni dos
   divisiones encadenados sobre `money` en ningún punto del módulo.
9. **Suelo en cero en cada sumando y en la salida (ADR 003 §4.1).** Una cantidad satisfecha negativa es
   un dato fuera de contrato del llamador y no puede producir una deducción negativa —que aumentaría la
   cuota en lugar de minorarla— ni restar del importe de otro contrato: cada importe por contrato se
   acota en `0,00` antes de sumarse y la salida de los dos *scope* se acota en `$0`.
10. **La fracción del reparto se acota en `[0, 1]` y su divisor se acota a 1 (ADR 003 §3.e.2 y §4.4).**
    `taxpayers_sharing_deduction` es una precondición del llamador —«>= 1» en la `catala-metadata`
    congelada— y un cero o un negativo no pueden llegar al denominador: se acota con
    `Integer.max of (n, 1)` antes de dividir y la fracción resultante se lleva a `[0, 1]` antes de
    multiplicar el total.
11. **Todo lo que el precepto exige como hecho entra como dato del llamador (ADR 003 §4.2).** La
    residencia habitual en La Rioja, la localización de la vivienda en un municipio del anexo I, el
    carácter de vivienda habitual con el plazo continuado de tres años del art. 32.11.2, el concepto de
    adquisición del art. 58 bis, la titularidad del contrato con el modelo del ITPAJD presentado
    (art. 32.12.3.º), la ocupación efectiva (art. 32.12.2.º), la justificación documental del párrafo
    final del art. 32.12, el aumento del patrimonio comprobado del art. 32.11.5, la minoración de la base
    por las viviendas habituales anteriores y por la ganancia exenta por reinversión (art. 32.11.1,
    párrafos cuarto y quinto) y el requisito de edad de «al menos uno de los cónyuges» en tributación
    conjunta no son magnitudes que la norma calcule: el llamador los acredita antes de entregar la
    cantidad satisfecha y la edad del contribuyente con derecho.
12. **Sin excepciones ni etiquetas por el límite de renta del art. 32.2.** El art. 32.2 no declara
    ninguna incompatibilidad con estos dos preceptos y el Manual de Renta 2025 no publica ninguna entre
    sus páginas (ADR 006 §12): el módulo no añade una exclusión que el texto no declara, y las tres
    deducciones se suman en la cuota líquida autonómica sin reparto.

## Interfaz

La `catala-metadata` congelada por el Planner para `docs/wave2_backlog/la_rioja.json` (ticket
`W2-LR-10`, artículos La Rioja 32.11 y 32.12; huella
`4113c76e4837d68811e2250c9b012625b6d51b126004de39a55bf58c00c38fe5`) se reproduce completa y sin
cambios. No lleva sub-scopes: los dos `scope` del ticket se implementan directamente en este módulo.

```catala-metadata
declaration structure LaRiojaRentalContract:
  # Art. 32.12: «las cantidades no subvencionadas satisfechas en el ejercicio» para el alquiler de
  # la vivienda habitual, ya atribuidas al contribuyente.
  data non_subsidised_rent_paid content money
  # Art. 32.12, segundo inciso: «siempre y cuando la vivienda habitual se encuentre situada en uno
  # de los pequeños municipios enumerados en el anexo I de esta ley».
  data housing_in_small_municipality content boolean

declaration scope LaRiojaYoungHomeInvestmentDeduction:
  # Art. 32.11.1 y 32.11.2: «podrán deducir el 15 % de las cantidades satisfechas en el periodo de
  # que se trate por la adquisición o rehabilitación de la vivienda ... La base máxima de esta
  # deducción será de 9.000 euros anuales y estará constituida por las cantidades satisfechas para
  # la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan
  # corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los
  # intereses ... y demás gastos derivados de la misma».
  input amounts_satisfied content money
  # «Los contribuyentes menores de 36 años a fecha de devengo del impuesto».
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 32.11.3: «incompatible con las establecidas en los apartados a) y b) de la disposición
  # transitoria 1.ª ..., para aquellos jóvenes que hubieran adquirido o rehabilitado su vivienda
  # antes del día 1 de enero de 2013, los cuales seguirán aplicándose las previstas en la
  # disposición transitoria 1.ª a) y b)».
  input transitional_home_deduction_applies content boolean
  # Art. 32.11.4: el límite de base liquidable de la letra común (W2-LR-03).
  input income_limit_met content boolean
  internal young_taxpayer content boolean
  internal maximum_base content money
  internal deduction_base content money
  output young_home_investment_deduction content money

declaration scope LaRiojaYoungHomeRentDeduction:
  # Art. 32.12: el 10 % con «límite anual de 300 € por contrato de arrendamiento» o el 20 % con
  # «límite anual de 400 € por contrato» cuando la vivienda está en un municipio del anexo I; «la
  # deducción total aplicada no podrá exceder de 400 euros» (Manual de Renta 2025).
  input rental_contracts content list of LaRiojaRentalContract
  # «Que el contribuyente no haya cumplido los 36 años de edad a la fecha de devengo del
  # impuesto. En caso de tributación conjunta el requisito de la edad habrá de cumplirlo al menos
  # uno de los cónyuges».
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 32.12.4.º: «Que el contribuyente no tenga derecho durante el mismo periodo impositivo a
  # deducción alguna por inversión en vivienda habitual».
  input home_investment_deduction_applies content boolean
  # Art. 32.12.5.º: el límite de base liquidable de la letra común (W2-LR-03).
  input income_limit_met content boolean
  # «Cuando dos contribuyentes tengan derecho a la aplicación de la deducción, el importe total,
  # sin exceder del límite establecido por contrato de arrendamiento, se prorrateará por partes
  # iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal young_taxpayer content boolean
  # Importe por contrato y total en `decimal`, con el tope de 400 euros antes del reparto.
  internal contract_amounts content list of decimal
  internal deduction_total content decimal
  output young_home_rent_deduction content money
```

La estructura `LaRiojaRentalContract` se declara en el propio bloque `catala-metadata`, que clerk
compila: el llamador resuelve por contrato las cantidades no subvencionadas satisfechas y si la
vivienda radica en uno de los pequeños municipios del anexo I (el código de municipio de la casilla
del Modelo 100), y el módulo no la vuelve a declarar en un bloque `catala`.

## Artículo 32.11. Deducción por inversión en vivienda habitual de jóvenes menores de 36 años

11\. Deducción por inversión en vivienda habitual de jóvenes menores de 36 años.

1\. Los contribuyentes menores de 36 años a fecha de devengo del impuesto podrán deducir el 15 % de las cantidades satisfechas en el periodo de que se trate por la adquisición o rehabilitación de la vivienda situada en el territorio de la Comunidad Autónoma de La Rioja que constituya o vaya a constituir la residencia habitual del contribuyente. El concepto de adquisición será el definido en el artículo 58 bis de la presente ley.

La base máxima de esta deducción será de 9.000 euros anuales y estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de medidas de reforma económica, y demás gastos derivados de la misma. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se minorarán en las cantidades obtenidas por la aplicación del citado instrumento.

A estos efectos, la rehabilitación deberá cumplir las condiciones establecidas en la normativa del impuesto sobre la renta de las personas físicas, en su redacción vigente a 31 de diciembre de 2012.

Cuando se adquiera una vivienda habitual habiendo disfrutado de la deducción por adquisición de otras viviendas habituales anteriores, no se podrá practicar deducción por la adquisición o rehabilitación de la nueva en tanto las cantidades invertidas en la misma no superen las invertidas en las anteriores, en la medida en que hubiesen sido objeto de deducción.

Cuando la enajenación de una vivienda habitual hubiera generado una ganancia patrimonial exenta por reinversión, la base de deducción por la adquisición o rehabilitación de la nueva se minorará en el importe de la ganancia patrimonial a la que se aplique la exención por reinversión. En este caso, no se podrá practicar deducción por la adquisición de la nueva mientras las cantidades invertidas en la misma no superen tanto el precio de la anterior, en la medida en que haya sido objeto de deducción, como la ganancia patrimonial exenta por reinversión.

2\. Se entenderá por vivienda habitual aquella en la que el contribuyente resida durante un plazo continuado de tres años. No obstante, se entenderá que la vivienda tuvo aquel carácter cuando, a pesar de no haber transcurrido dicho plazo, se produzca el fallecimiento del contribuyente o concurran circunstancias que necesariamente exijan el cambio de vivienda, tales como separación matrimonial, traslado laboral, obtención de primer empleo o de empleo más ventajoso u otras análogas.

3\. La presente deducción será incompatible con las establecidas en los apartados a) y b) de la disposición transitoria 1.ª de la Ley 10/2017, de 27 de octubre, por la que se consolidan las disposiciones legales de la Comunidad Autónoma de la Rioja en materia de impuestos propios y tributos cedidos, para aquellos jóvenes que hubieran adquirido o rehabilitado su vivienda antes del día 1 de enero de 2013, los cuales seguirán aplicándose las previstas en la disposición transitoria 1.ª a) y b) antes mencionadas.

4\. Solo podrán aplicarse esta deducción los contribuyentes cuya base liquidable general sometida a tributación, definida en el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro sometida a tributación, definida en el artículo 50 antes mencionado, no supere los 1.800 euros.

5\. La aplicación de la deducción por inversión en vivienda, cualquiera que sea el contribuyente beneficiario de la medida, requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el periodo de la imposición exceda del valor que arrojase su comprobación al comienzo del mismo al menos en la cuantía de las inversiones realizadas, sin computar los intereses y demás gastos de financiación.

A estos efectos, no se computarán los incrementos o disminuciones de valor experimentados durante el periodo impositivo por los elementos patrimoniales que al final del mismo sigan formando parte del patrimonio del contribuyente ni tampoco el incremento patrimonial obtenido por hechos imponibles sujetos al impuesto de sucesiones y donaciones.

```catala
scope LaRiojaYoungHomeInvestmentDeduction:
  # Contrato de las entradas:
  # -- amounts_satisfied: money. Art. 32.11.1: «podrán deducir el 15 % de las cantidades satisfechas
  #    en el periodo de que se trate por la adquisición o rehabilitación de la vivienda», con la base
  #    del párrafo segundo —«las cantidades satisfechas para la adquisición o rehabilitación de la
  #    vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el
  #    caso de financiación ajena, la amortización, los intereses … y demás gastos derivados de la
  #    misma»—. El llamador entrega la cantidad satisfecha en el ejercicio por la adquisición o
  #    rehabilitación de la vivienda habitual situada en La Rioja, ya atribuida al declarante cuando
  #    la vivienda sea común y ya minorada en la ganancia exenta por reinversión y en lo invertido en
  #    viviendas habituales anteriores que fue objeto de deducción (apartado 1, párrafos cuarto y
  #    quinto), con el concepto de adquisición del art. 58 bis y habiendo acreditado el carácter de
  #    vivienda habitual del apartado 2 y el aumento del patrimonio comprobado del apartado 5
  #    (decisión 11).
  # -- taxpayer_birth_date y accrual_date: date. Art. 32.11.1 y 32.12.1.º: «menores de 36 años a fecha
  #    de devengo del impuesto»; la edad se computa en años cumplidos a `accrual_date` (decisión 2).
  # -- transitional_home_deduction_applies: boolean. Art. 32.11.3: el llamador declara si el
  #    contribuyente adquirió o rehabilitó su vivienda antes del 1 de enero de 2013 y sigue aplicando
  #    la deducción de la disposición transitoria 1.ª a) o b), que es incompatible con esta
  #    (decisión 4).
  # -- income_limit_met: boolean. Art. 32.11.4: límite de base liquidable de la letra común
  #    (`LaRiojaDeductionsIncomeLimits`, W2-LR-03), ya resuelto (decisión 3).

  # Art. 32.11.1 y 32.12.1.º: «Los contribuyentes menores de 36 años a fecha de devengo del
  # impuesto». «Menor de 36 años» es `completed_age < 36` con la edad cumplida a la fecha de devengo
  # (ADR 002 y ADR 003 §1.3), de modo que quien cumple los 36 el mismo día del devengo ya no deduce.
  definition young_taxpayer equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age < 36

  # Art. 32.11.1, párrafo segundo: «La base máxima de esta deducción será de 9.000 euros anuales». Es
  # un importe legal en `money` que acota la base y no la deducción (decisión 1).
  definition maximum_base equals $9,000.00

  # Art. 32.11.1: la base de la deducción son las cantidades satisfechas, sin superar los 9.000 euros.
  # `Money.min` es una comparación exacta entre importes (ADR 003 §3.b) y el suelo en `$0` cubre una
  # cantidad negativa del llamador (ADR 003 §4.1 y decisión 9).
  definition deduction_base equals
    Money.max of $0, (Money.min of (amounts_satisfied, maximum_base))

  # Art. 32.11: sin menos de 36 años a la fecha de devengo (apartado 1) o con la base liquidable por
  # encima del umbral del apartado 4 no hay deducción. Es la regla general del `scope`, sin condición,
  # y el derecho del apartado 1 entra como su única `exception`, con condición positiva
  # (`AGENTS.md` §1.2).
  label no_right_to_young_home_investment_deduction_art_32_11
  definition young_home_investment_deduction equals $0

  # Art. 32.11.1: «podrán deducir el 15 % de las cantidades satisfechas». El porcentaje se compone
  # sobre `decimal` a partir de la base ya acotada y la conversión a `money` es única, en el producto
  # (ADR 003 §3.d.1 y decisión 8); el suelo en `$0` cierra la acotación sobre el resultado, porque una
  # deducción en cuota nunca es negativa (ADR 003 §4.1).
  label young_home_investment_deduction_art_32_11
  exception no_right_to_young_home_investment_deduction_art_32_11
  definition young_home_investment_deduction
  under condition (young_taxpayer and income_limit_met)
  consequence equals
    Money.max of $0, ($1.00 * (15% * (decimal of deduction_base)))

  # Art. 32.11.3: «La presente deducción será incompatible con las establecidas en los apartados a) y
  # b) de la disposición transitoria 1.ª …, para aquellos jóvenes que hubieran adquirido o
  # rehabilitado su vivienda antes del día 1 de enero de 2013, los cuales seguirán aplicándose las
  # previstas en la disposición transitoria 1.ª a) y b)». La incompatibilidad retira la deducción y se
  # encadena como excepción del derecho, en el orden de prelación del texto y con condición positiva:
  # no hay `not` que silencie un `Conflict` ni dos excepciones hermanas que puedan concurrir
  # (ADR 003 §4.3 y `AGENTS.md` §1.2; decisión 4).
  label incompatibility_with_transitional_home_deduction_art_32_11_3
  exception young_home_investment_deduction_art_32_11
  definition young_home_investment_deduction
  under condition transitional_home_deduction_applies
  consequence equals $0
```

## Artículo 32.12. Deducción por arrendamiento de vivienda habitual para contribuyentes menores de 36 años

12\. Deducción por arrendamiento de vivienda habitual para contribuyentes menores de 36 años.

Los contribuyentes menores de 36 años que durante el periodo impositivo satisfagan cantidades en concepto de alquiler de su vivienda habitual situada en la Comunidad Autónoma La Rioja podrán aplicar sobre la cuota íntegra autonómica alguna de las siguientes deducciones:

El 10 % de las cantidades no subvencionadas satisfechas en el ejercicio, con el límite anual de 300 € por contrato de arrendamiento, tanto en tributación individual como en conjunta, con carácter general o, en su caso,

El 20 % de las cantidades no subvencionadas satisfechas en el ejercicio, con el límite anual de 400 € por contrato de arrendamiento, tanto en tributación individual como en conjunta, siempre y cuando la vivienda habitual se encuentre situada en uno de los pequeños municipios enumerados en el anexo I de esta ley.

Para ello deberán cumplirse los siguientes requisitos:

1\) Que el contribuyente no haya cumplido los 36 años de edad a la fecha de devengo del impuesto. En caso de tributación conjunta el requisito de la edad habrá de cumplirlo al menos uno de los cónyuges.

2\) Que se trate del arrendamiento de la vivienda habitual del contribuyente, ocupada efectivamente por el mismo y localizada en el territorio de la Comunidad Autónoma de La Rioja.

3\) Que el contribuyente sea titular de un contrato de arrendamiento por el cual se haya presentado el correspondiente modelo del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados. En el supuesto de matrimonios en régimen de gananciales, la deducción corresponderá a los cónyuges por partes iguales, aunque el contrato de arrendamiento conste sólo a nombre de uno de ellos.

4\) Que el contribuyente no tenga derecho durante el mismo periodo impositivo a deducción alguna por inversión en vivienda habitual.

5\) Que la base liquidable general sometida a tributación del contribuyente, definida en el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro sometida a tributación, definida en dicho artículo 50, no supere los 1.800 euros.

Cuando dos contribuyentes tengan derecho a la aplicación de la deducción, el importe total, sin exceder del límite establecido por contrato de arrendamiento, se prorrateará por partes iguales en la declaración de cada uno de ellos.

La práctica de esta deducción quedará condicionada a su justificación documental.

```catala
scope LaRiojaYoungHomeRentDeduction:
  # Contrato de las entradas:
  # -- rental_contracts: list of LaRiojaRentalContract. Art. 32.12: las cantidades no subvencionadas
  #    satisfechas por el alquiler de la vivienda habitual, un contrato por vivienda con su municipio.
  #    El llamador acredita el carácter de vivienda habitual ocupada efectivamente por el
  #    contribuyente y localizada en La Rioja (art. 32.12.2.º), la titularidad del contrato con el
  #    modelo del ITPAJD presentado (art. 32.12.3.º) y la justificación documental del párrafo final
  #    (decisión 11).
  # -- taxpayer_birth_date y accrual_date: date. Art. 32.12.1.º: «Que el contribuyente no haya
  #    cumplido los 36 años de edad a la fecha de devengo del impuesto. En caso de tributación
  #    conjunta el requisito de la edad habrá de cumplirlo al menos uno de los cónyuges»: el llamador
  #    entrega la fecha de nacimiento del contribuyente con derecho, que en conjunta es la del cónyuge
  #    que cumple el requisito.
  # -- home_investment_deduction_applies: boolean. Art. 32.12.4.º: «Que el contribuyente no tenga
  #    derecho durante el mismo periodo impositivo a deducción alguna por inversión en vivienda
  #    habitual» (decisión 4).
  # -- income_limit_met: boolean. Art. 32.12.5.º: límite de base liquidable de la letra común
  #    (`LaRiojaDeductionsIncomeLimits`, W2-LR-03), ya resuelto (decisión 3).
  # -- taxpayers_sharing_deduction: integer. Párrafo final: «Cuando dos contribuyentes tengan derecho
  #    a la aplicación de la deducción, el importe total … se prorrateará por partes iguales en la
  #    declaración de cada uno de ellos». Precondición del llamador: >= 1 (decisión 10).

  # Art. 32.12.1.º: «no haya cumplido los 36 años de edad a la fecha de devengo del impuesto». Misma
  # regla que en el art. 32.11: `completed_age < 36` a la fecha de devengo (ADR 002 y ADR 003 §1.3).
  definition young_taxpayer equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age < 36

  # Art. 32.12: «El 10 % de las cantidades no subvencionadas satisfechas en el ejercicio, con el
  # límite anual de 300 euros por contrato de arrendamiento …, con carácter general o, en su caso,
  # El 20 % … con el límite anual de 400 euros por contrato …, siempre y cuando la vivienda habitual
  # se encuentre situada en uno de los pequeños municipios enumerados en el anexo I». El tipo y el tope de cada
  # contrato dependen del municipio de su vivienda (decisión 5) y la cadena se queda en `decimal`
  # hasta la conversión única a `money` (ADR 003 §3.d.1 y decisión 8). El suelo en `0,00` cubre una
  # cantidad satisfecha negativa, que no puede restar del importe de otro contrato (ADR 003 §4.1 y
  # decisión 9).
  definition contract_amounts equals
    map each contract among rental_contracts to
      let applicable_rate equals
        (if contract.housing_in_small_municipality then 20% else 10%) in
      let applicable_cap equals
        (if contract.housing_in_small_municipality then 400.00 else 300.00) in
      Decimal.max of (0.00,
        (Decimal.min of
           ((decimal of contract.non_subsidised_rent_paid) * applicable_rate,
            applicable_cap)))

  # Art. 32.12 y Manual de Renta 2025 (decisión 6): «la deducción total aplicada no podrá exceder de
  # 400 euros, tanto en tributación individual como en la conjunta». El tope se aplica a la suma de
  # los importes ya acotados por contrato y antes del reparto del párrafo final. La suma de importes
  # expresados en `decimal` no añade redondeo (ADR 003 §3.b) y una lista vacía da cero sin una regla
  # aparte.
  definition deduction_total equals
    Decimal.max of (0.00,
      (Decimal.min of ((Decimal.sum of contract_amounts), 400.00)))

  # Art. 32.12: sin menos de 36 años a la fecha de devengo (apartado 1.º) o con la base liquidable por
  # encima del umbral del apartado 5.º no hay deducción. Es la regla general del `scope`, sin
  # condición, y el derecho del primer párrafo entra como su única `exception`, con condición positiva
  # (`AGENTS.md` §1.2).
  label no_right_to_young_home_rent_deduction_art_32_12
  definition young_home_rent_deduction equals $0

  # Art. 32.12: el total ya acotado en 400 euros, repartido «por partes iguales» entre los
  # contribuyentes con derecho. La fracción se obtiene con el divisor acotado a 1 —precondición >= 1
  # del llamador (decisión 10)— y se lleva a `[0, 1]` antes de multiplicar (ADR 003 §3.e.2 y §4.4);
  # la conversión a `money` es única, al final de la cadena (ADR 003 §3.d.1), y el suelo en `$0`
  # cierra la acotación (ADR 003 §4.1).
  label young_home_rent_deduction_art_32_12
  exception no_right_to_young_home_rent_deduction_art_32_12
  definition young_home_rent_deduction
  under condition (young_taxpayer and income_limit_met)
  consequence equals
    Money.max of $0,
      ($1.00 * (deduction_total
                * (Decimal.max of 0.00,
                    (Decimal.min of 1.00,
                      (1.0 / (decimal of
                                (Integer.max of (taxpayers_sharing_deduction, 1))))))))

  # Art. 32.12.4.º: «Que el contribuyente no tenga derecho durante el mismo periodo impositivo a
  # deducción alguna por inversión en vivienda habitual». La incompatibilidad con las deducciones por
  # inversión en vivienda habitual de la comunidad retira esta deducción y se encadena como excepción
  # del derecho, con condición positiva (ADR 003 §4.3 y `AGENTS.md` §1.2; decisión 4).
  label incompatibility_with_home_investment_deduction_art_32_12_4
  exception young_home_rent_deduction_art_32_12
  definition young_home_rent_deduction
  under condition home_investment_deduction_applies
  consequence equals $0
```

## Artículo 58 bis. Adquisición de la vivienda habitual

###### Artículo 58 bis. Adquisición de la vivienda habitual.

1\. Se asimila a la adquisición de vivienda la construcción o ampliación de la misma, en los siguientes términos:

Ampliación de vivienda, cuando se produzca el aumento de su superficie habitable, mediante cerramiento de parte descubierta o por cualquier otro medio, de forma permanente y durante todas las épocas del año.

Construcción, cuando el contribuyente satisfaga directamente los gastos derivados de la ejecución de las obras, o entregue cantidades a cuenta al promotor de aquellas, siempre que finalicen en un plazo no superior a cuatro años desde el inicio de la inversión.

2\. Por el contrario, no se considerarán adquisición de vivienda:

a) Los gastos de conservación o reparación. A estos efectos, tendrán la consideración de gastos de reparación y conservación:

Los efectuados regularmente con la finalidad de mantener el uso normal de los bienes materiales, como el pintado, revoco o arreglo de instalaciones.

Los de sustitución de elementos, como instalaciones de calefacción, ascensor, puertas de seguridad u otros.

b) Las mejoras.

c) La adquisición de plazas de garaje, jardines, parques, piscinas e instalaciones deportivas y, en general, los anexos o cualquier otro elemento que no constituya la vivienda propiamente dicha, siempre que se adquieran independientemente de esta. Se asimilarán a viviendas las plazas de garaje adquiridas con estas, con el máximo de dos.

3\. Si, como consecuencia de hallarse en situación de concurso, el promotor no finalizase las obras de construcción antes de transcurrir el plazo de cuatro años a que se refiere el apartado 1 de este artículo o no pudiera efectuar la entrega de las viviendas en el mismo plazo, este quedará ampliado en otros cuatro años.

En estos casos, el plazo de doce meses a que se refiere el artículo anterior comenzará a contarse a partir de la entrega.

Para que la ampliación prevista en este apartado surta efecto, el contribuyente deberá presentar, durante los treinta días siguientes al incumplimiento del plazo, una comunicación a la que acompañarán tanto los justificantes que acrediten sus inversiones en vivienda como cualquier documento justificativo de haberse producido alguna de las referidas situaciones.

En los supuestos a que se refiere este apartado, el contribuyente no estará obligado a efectuar ingreso alguno por razón del incumplimiento del plazo general de cuatro años de finalización de las obras de construcción.

4\. Cuando por otras circunstancias excepcionales no imputables al contribuyente y que supongan paralización de las obras no puedan estas finalizarse antes de transcurrir el plazo de cuatro años a que se refiere el apartado 1 de este artículo, el contribuyente podrá solicitar de la Administración la ampliación del plazo.

La solicitud deberá presentarse ante la dirección general con competencia en materia de tributos de la Comunidad Autónoma de La Rioja durante los treinta días siguientes al incumplimiento del plazo.

En la solicitud deberán figurar tanto los motivos que han provocado el incumplimiento del plazo como el periodo de tiempo que se considera necesario para finalizar las obras de construcción, el cual no podrá ser superior a cuatro años.

A efectos de lo señalado en el párrafo anterior, el contribuyente deberá aportar la justificación correspondiente.

A la vista de la documentación aportada, el titular de la dirección general con competencia en materia de tributos de la Comunidad Autónoma de La Rioja decidirá tanto sobre la procedencia de la ampliación solicitada como con respecto al plazo de ampliación, el cual no tendrá que ajustarse necesariamente al solicitado por el contribuyente.

Podrán entenderse desestimadas las solicitudes de ampliación que no fuesen resueltas expresamente en el plazo de tres meses.

La ampliación que se conceda comenzará a contarse a partir del día inmediato siguiente a aquel en que se produzca el incumplimiento.

<small>Se añade por el art. 1.15 de la Ley 2/2018, de 30 de enero de 2018. [Ref. BOE-A-2018-1917](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1917)</small>

El art. 32.11.1 remite al art. 58 bis para el concepto de adquisición —«El concepto de adquisición
será el definido en el artículo 58 bis de la presente ley»— y el art. 32.11.2 hace lo propio con la
normativa estatal del IRPF en su redacción vigente a 31 de diciembre de 2012 para el concepto de
rehabilitación y para el carácter de vivienda habitual. Ni la construcción o ampliación asimiladas del
apartado 1, ni las partidas que el apartado 2 excluye —gastos de conservación y reparación, mejoras,
plazas de garaje, jardines, piscinas y anexos adquiridos independientemente de la vivienda—, ni las
ampliaciones de plazo de los apartados 3 y 4 son magnitudes que el *scope* calcule: el llamador
entrega la cantidad satisfecha que sí constituye adquisición o rehabilitación de la vivienda habitual
y acredita los hechos (decisión 11).
