> Module CastileAndLeon_housing_deductions
> Using Fiscal_types

# W2-CL-09 — Deducciones en materia de vivienda: adquisición por jóvenes en el medio rural y rehabilitaciones

Las tres deducciones del art. 7 del texto refundido de las disposiciones legales de la Comunidad de
Castilla y León en materia de tributos propios y cedidos que afectan a la vivienda: el 15 % de las
cantidades satisfechas por la adquisición o rehabilitación de la vivienda habitual por jóvenes en el
medio rural (apartado 1, con base máxima de 10.000 euros anuales), el 15 % de las inversiones en
actuaciones de rehabilitación subvencionadas (apartado 2, hasta 20.000 euros) y el 15 % de las
cantidades invertidas en la rehabilitación de viviendas en el medio rural destinadas a su alquiler
(apartado 3, hasta 20.000 euros). Los `scope` publican el importe de cada deducción; la aplicación a
la cuota líquida autonómica y la suma con el resto de deducciones de la comunidad son del ticket de
cierre.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(norma `CCAA_CASTILLA_Y_LEON` del `sources/MANIFEST.json`, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), líneas 306 a 322 para el art. 7.1, 324 a 338 para el
art. 7.2, 340 a 352 para el art. 7.3, 364 a 366 para el concepto de rehabilitación del art. 7.6, 474
para el límite de renta del art. 10.1 y 486 a 494 para las letras e) a i) del art. 10.2. Se omiten
las notas `<small>` de consolidación del art. 7 (historial de reformas), que no forman parte del
texto articulado (`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **La edad del art. 7.1.a) es la cumplida a la fecha de devengo.** «A la fecha de devengo del
   impuesto tengan menos de 36 años» se resuelve con `Fiscal_types.CompletedAge` sobre
   `taxpayer_birth_date` y `accrual_date` (art. 61.3.ª LIRPF, ADR 001) y el umbral se escribe
   `completed_age < 36`, que es la fila «menor de N años» de la tabla del ADR 003 §1.1. Quien cumple
   los 36 años el mismo día del devengo ya no tiene «menos de 36 años» y pierde la deducción.
2. **El requisito de municipio del art. 7.1.c) tiene dos umbrales, y el de 3.000 habitantes es la
   excepción que endurece la regla general para los municipios cercanos a la capital.** La letra
   exige que el municipio o la entidad local menor no exceda de 10.000 habitantes «con carácter
   general», «o de 3.000 habitantes, si dista menos de 30 kilómetros de la capital de la
   provincia». La segunda mitad no puede leerse como una alternativa que se sume a la primera:
   `population <= 3000` ya implica `population <= 10000`, así que la disyunción dejaría sin ningún
   efecto el umbral de 3.000 habitantes y el de 30 kilómetros, y la letra c) tendría una frase
   inoperante. El solape entre las dos ramas se resuelve a favor de la más estrecha, que es la regla
   del tramo inferior con la regla general arriba (ADR 003 §1.2, reglas 3 y 5), de modo que la
   comprobación es `population <= (if distance < 30 then 3000 else 10000)`: 5.000 habitantes a 29
   kilómetros no dan derecho y el mismo municipio a 30 kilómetros sí. «No exceda de» es `<=` y
   «dista menos de 30 kilómetros» es `< 30` (ADR 003 §1.1). El valor de la vivienda se suma con
   `and` porque la letra lo encadena con «y tenga un valor … menor de 150.000,00 euros», y «menor
   de» es `<` (ADR 003 §1.1).
3. **El art. 7.3 se lleva los tres requisitos de la letra c) del apartado 1, también el valor.** La
   remisión del apartado 3 es a la letra c) entera, que reúne población máxima, distancia a la
   capital y valor inferior a 150.000 euros; el Manual de Renta 2025 incluye el valor entre los
   requisitos de la deducción por rehabilitación rural destinada a alquiler (duda D-18 del Planner).
   El `scope` de la rehabilitación rural compara por eso con los mismos umbrales que el del apartado
   1 y no solo con la población.
4. **«No supere los 300 euros» del art. 7.3.c) es `<=`.** Es la fila «no supere U» del ADR 003 §1.1:
   un alquiler de exactamente 300,00 euros conserva la deducción y 300,01 euros la pierde.
5. **«A partir del 1 de enero de 2023» es una fecha incluida.** El art. 7.1.e) nombra el primer día
   del plazo, así que la comparación es `acquisition_or_rehabilitation_date >= |2023-01-01|` y no
   `>` (ADR 003 §1.1, fila «a partir de U»). Una adquisición del 31 de diciembre de 2022 no da
   derecho.
6. **El límite de renta del art. 10.1 solo alcanza al apartado 1.** El precepto exceptúa «las
   previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f)
   y g)]», de modo que los `scope` de los apartados 2 y 3 no reciben bases imponibles y el del
   apartado 1 sí (duda D-8 del Planner). La base imponible total es la general más la del ahorro
   (art. 10.2.h)), el mínimo que se resta es el estatal (art. 10.2.i), no el autonómico del art. 1
   bis), y las cuantías son 18.900 euros en tributación individual y 31.500 en conjunta. La
   exclusión opera con «supere», así que el derecho subsiste mientras el resultado sea `<=` el
   umbral de la modalidad.
7. **La base máxima no tiene rama transitoria.** El art. 7.1 fija 10.000 euros anuales y el Manual
   documenta que los derechos generados antes del 1 de enero de 2023 conservan el mismo tope de
   10.000 euros, de modo que hay una sola base máxima y el año de constitución del derecho no entra
   en el modelo (duda D-10 del Planner). El tope se aplica a la base con `Money.min` antes del
   producto, nunca al resultado.
8. **Un solo redondeo (ADR 003 §3.d.1).** Los tres `scope` son un único producto porcentual: la base
   acotada en su máximo legal en `money`, el 15 % en `decimal` y una sola conversión a `money` al
   final con `$1.00 * (…)`. No hay dos productos ni divisiones encadenados sobre `money`.
9. **El suelo en `$0` se declara en la salida (ADR 003 §4.1).** Toda deducción en cuota es una
   minoración y nunca es negativa: si la cantidad satisfecha o invertida llegara negativa —dato
   fuera de dominio, ADR 003 §4.4—, `Money.max of $0, (…)` la acota.
10. **Son requisitos acumulativos, no supuestos alternativos.** El art. 7.1 exige que «se cumplan,
    simultáneamente» las letras a) a e) y los apartados 2 y 3 encadenan sus condiciones con «y»: no
    hay dos consecuencias legales sobre la misma definición, así que no hay `label`/`exception` que
    encadenar ni `Conflict` que resolver (`AGENTS.md` §1.2 y ADR 003 §4.3).
11. **La residencia habitual en la Comunidad y el requisito patrimonial son precondiciones del
    llamador.** El art. 7.1.a) exige residencia habitual en Castilla y León, que el `scope` no
    puede comprobar porque no es un dato del modelo; y el párrafo tercero del art. 7.1 exige que el
    patrimonio comprobado al final del período exceda del inicial «al menos en la cuantía de las
    inversiones realizadas», que es un hecho acreditado. La `catala-metadata` congelada no lleva
    entrada para ninguno de los dos, así que se documentan como contrato del llamador (ADR 003 §4.2).

## Texto literal

### Artículo 7. Deducciones en materia de vivienda.

#### Apartado 1. Por adquisición o rehabilitación de la vivienda habitual por jóvenes en el medio rural.

1\. Por adquisición o rehabilitación de la vivienda habitual por jóvenes en el medio rural.

Los contribuyentes que durante el período impositivo satisfagan cantidades por la adquisición o rehabilitación de la vivienda que vaya a constituir su residencia habitual en el territorio de la Comunidad de Castilla y León podrán deducirse el 15 % de las cantidades satisfechas siempre que se cumplan, simultáneamente, los siguientes requisitos:

a) Que los contribuyentes tengan su residencia habitual en la Comunidad de Castilla y León y que a la fecha de devengo del impuesto tengan menos de 36 años.

b) Que se trate de su primera vivienda.

c) Que la vivienda esté situada en un municipio o en una entidad local menor de la Comunidad de Castilla y León que en el momento de la adquisición o rehabilitación no exceda de 10.000 habitantes, con carácter general, o de 3.000 habitantes, si dista menos de 30 kilómetros de la capital de la provincia, y tenga un valor, a efectos del impuesto que grave su adquisición, menor de 150.000,00 euros.

d) Que se trate de una vivienda de nueva construcción o de una rehabilitación conforme al concepto establecido en el apartado 6 de este artículo.

e) Que la adquisición o rehabilitación de la vivienda se produzca a partir del 1 de enero de 2023.

La base máxima de esta deducción será de 10.000 euros anuales y estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de Medidas de Reforma Económica, y demás gastos derivados de la misma. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se minorarán en las cantidades obtenidas por la aplicación del citado instrumento.

La aplicación de esta deducción requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el período de la imposición exceda del valor que arrojase su comprobación al comienzo del mismo al menos en la cuantía de las inversiones realizadas, sin computar los intereses y demás gastos de financiación. A estos efectos, no se computarán los incrementos o disminuciones de valor experimentados durante el período impositivo por los elementos patrimoniales que al final del mismo sigan formando parte del patrimonio del contribuyente.

#### Apartado 2. Por actuaciones de rehabilitación subvencionadas en el marco de planes estatales o autonómicos de vivienda.

2\. Por actuaciones de rehabilitación subvencionadas en el marco de planes estatales o autonómicos de vivienda destinadas a la mejora de la eficiencia energética, la sostenibilidad y la adecuación a la discapacidad de la vivienda habitual.

Los contribuyentes que realicen actuaciones de rehabilitación de viviendas situadas en la Comunidad de Castilla y León que constituyan o vayan a constituir su vivienda habitual y que sean subvencionadas en el marco de programas regulados en planes estatales o autonómicos de vivienda, podrán deducirse el 15 % de las siguientes inversiones:

a) Instalación de paneles solares, a fin de contribuir a la producción de agua caliente sanitaria demandada por las viviendas, en un porcentaje, al menos, del 50 por ciento de la contribución mínima exigible por la normativa técnica de edificación aplicable.

b) Cualquier mejora en los sistemas de instalaciones térmicas que incrementen su eficiencia energética o la utilización de energías renovables.

c) La mejora de las instalaciones de suministro e instalación de mecanismos que favorezcan el ahorro de agua, así como la realización de redes de saneamiento separativas en el edificio que favorezcan la reutilización de las aguas grises en el propio edificio y reduzcan el volumen de vertido al sistema público de alcantarillado.

d) Las obras e instalaciones de adecuación necesarias para la accesibilidad y comunicación sensorial que facilite el desenvolvimiento digno y adecuado de uno o varios ocupantes de la vivienda que sean discapacitados, siempre que éstos sean el contribuyente o su cónyuge o un pariente, en línea directa o colateral, consanguínea o por afinidad, hasta el tercer grado inclusive.

La base de esta deducción estará constituida por las cantidades realmente satisfechas por el contribuyente para la realización de las inversiones, con el límite máximo de 20.000 euros.

La deducción se practicará en el ejercicio en el que se perciba el pago de la subvención concedida para la actuación de rehabilitación de la vivienda habitual, en los términos previstos en la normativa reguladora de la citada subvención.

#### Apartado 3. Por rehabilitación de viviendas en el medio rural destinadas a su alquiler.

3\. Por rehabilitación de viviendas en el medio rural destinadas a su alquiler.

Los contribuyentes que realicen actuaciones de rehabilitación de viviendas que cumplan los requisitos establecidos en la letra c) del apartado 1 de este artículo podrán deducirse el 15 % de las cantidades invertidas cuando concurran las siguientes condiciones:

a) Que durante los cinco años siguientes a la realización de las actuaciones de rehabilitación la vivienda se encuentre alquilada a personas distintas del cónyuge, ascendientes, descendientes o familiares hasta el tercer grado de parentesco del propietario de la vivienda, sin perjuicio de lo previsto en la letra siguiente.

b) Que, si durante los cinco años previstos en la letra anterior se produjeran periodos en los que la vivienda no estuviera efectivamente alquilada, la vivienda se encuentre ofertada para el alquiler de acuerdo con las instrucciones que en gestión de este impuesto se dicten mediante orden de la consejería competente en materia de hacienda.

c) Que el importe del alquiler mensual no supere los 300 euros.

d) Que la fianza legal arrendaticia se encuentre depositada conforme lo establecido en la normativa aplicable.

La base de esta deducción estará constituida por las cantidades realmente satisfechas por el contribuyente para la realización de las actuaciones de rehabilitación, con el límite máximo de 20.000 euros.

#### Apartado 6. Concepto de rehabilitación de viviendas.

6\. Concepto de rehabilitación de viviendas.

A efectos de la aplicación de los apartados 1 y 3 de este artículo, el concepto de rehabilitación de viviendas es el recogido en el artículo 20. Uno.22. B de la Ley 37/1992, de 28 de diciembre, del Impuesto sobre el Valor Añadido, o norma que le sustituya.

### Artículo 10. Normas comunes en la aplicación de las deducciones.

#### Apartado 1. Límite de renta.

1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.

#### Apartado 2. Letras e) a i). Conceptos comunes.

e) Se considera vivienda habitual aquella que se ajusta a la definición y a los requisitos establecidos en la normativa del Impuesto sobre la Renta de las Personas Físicas.

f) Se considera vivienda de nueva construcción aquella cuya adquisición represente la primera transmisión de la misma con posterioridad a la declaración de obra nueva, siempre que no hayan transcurrido tres años desde ésta. Asimismo se considera vivienda de nueva construcción cuando el contribuyente satisfaga directamente los gastos derivados de la ejecución de las obras.

g) Se considera que el contribuyente adquiere primera vivienda cuando no dispusiera, ni hubiera dispuesto, de ningún derecho de plena propiedad igual o superior al cincuenta por ciento sobre otra vivienda.

h) La base imponible total es igual a la base imponible general más la base imponible del ahorro.

i) El mínimo personal y familiar será el establecido por la normativa estatal del Impuesto sobre la Renta de las Personas Físicas.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_y_leon.json`, ticket
`W2-CL-09`, huella `961a19fa625a017db18dd81317a02f34f053059f166468dd5823faa98f3b32ed`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileAndLeonRuralYouthHousingAcquisitionDeduction:
  # Art. 7.1: 15 % de las cantidades satisfechas en el período impositivo por la adquisición
  # o rehabilitación de la vivienda que vaya a constituir la residencia habitual del
  # contribuyente en Castilla y León, con una base máxima de 10.000 euros anuales.
  input housing_acquisition_or_rehabilitation_amounts content money
  # Art. 7.1.a) y art. 61.3.ª LIRPF: residencia habitual en la Comunidad y menos de 36 años a
  # la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 7.1.b) y art. 10.2.g): primera vivienda, es decir, sin derecho de plena propiedad
  # igual o superior al 50 % sobre otra vivienda.
  input first_dwelling content boolean
  # Art. 7.1.c) y art. 10.2: población del municipio o entidad local menor en el momento de la
  # adquisición o rehabilitación (10.000 habitantes con carácter general, o 3.000 si dista
  # menos de 30 kilómetros de la capital de la provincia) y valor de la vivienda a efectos
  # del impuesto que grave su adquisición (menor de 150.000 euros).
  input municipality_population content integer
  input distance_to_provincial_capital_km content integer
  input housing_value_for_acquisition_tax content money
  # Art. 7.1.d) y art. 10.2.f): vivienda de nueva construcción —incluida la que el
  # contribuyente construye satisfaciendo directamente los gastos de ejecución de las obras—
  # o rehabilitación en el concepto del art. 7.6.
  input new_construction_or_rehabilitation content boolean
  # Art. 7.1.e): la adquisición o rehabilitación debe producirse a partir del 1 de enero de
  # 2023.
  input acquisition_or_rehabilitation_date content date
  # Art. 10.1: límite de renta de la base imponible total menos el mínimo personal y familiar.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal municipality_requirement_met content boolean
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output rural_youth_housing_acquisition_deduction content money

declaration scope CastileAndLeonSubsidisedRehabilitationDeduction:
  # Art. 7.2: 15 % de las inversiones en actuaciones de rehabilitación subvencionadas en el
  # marco de planes estatales o autonómicos de vivienda destinadas a la mejora de la
  # eficiencia energética, la sostenibilidad y la adecuación a la discapacidad, con una base
  # máxima de 20.000 euros.
  input rehabilitation_investment_amounts content money
  # Art. 7.2, requisitos de la actuación y de la vivienda.
  input dwelling_in_castile_and_leon content boolean
  input habitual_residence content boolean
  input subsidised_by_housing_plan content boolean
  # Art. 7.2, párrafo final: la deducción se practica en el ejercicio en que se perciba el pago
  # de la subvención concedida para la actuación.
  input subsidy_payment_received_in_tax_period content boolean
  internal requirements_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output subsidised_rehabilitation_deduction content money

declaration scope CastileAndLeonRuralHousingRehabilitationForLeaseDeduction:
  # Art. 7.3: 15 % de las cantidades invertidas en actuaciones de rehabilitación de viviendas
  # en el medio rural destinadas a su alquiler, con una base máxima de 20.000 euros.
  input rehabilitation_amounts content money
  # Art. 7.3, remisión a la letra c) del apartado 1 y art. 10.2: población y distancia a la
  # capital de la provincia en el momento de la rehabilitación y valor de la vivienda a
  # efectos del impuesto que grave su adquisición (menor de 150.000 euros).
  input municipality_population content integer
  input distance_to_provincial_capital_km content integer
  input housing_value_for_acquisition_tax content money
  # Art. 7.3.c): el importe del alquiler mensual no puede superar 300 euros.
  input monthly_rent content money
  # Art. 7.3.a), b) y d): alquiler durante los cinco años siguientes a personas distintas del
  # cónyuge, ascendientes, descendientes o familiares hasta el tercer grado, vivienda
  # ofertada para el alquiler en los períodos vacíos y fianza legal depositada. Son hechos
  # acreditados del llamador.
  input leased_to_non_relatives_for_five_years content boolean
  input offered_for_rent_when_vacant content boolean
  input legal_deposit_lodged content boolean
  internal municipality_requirement_met content boolean
  internal requirements_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output rural_housing_rehabilitation_for_lease_deduction content money
```

## Implementación

```catala
scope CastileAndLeonRuralYouthHousingAcquisitionDeduction:
  # Art. 7.1.a) y art. 61.3.ª LIRPF: «a la fecha de devengo del impuesto tengan menos de 36 años».
  # La edad se calcula con el `scope` del núcleo, que recorta el aniversario al último día del mes
  # cuando el día de nacimiento no existe en el año de referencia (ADR 001).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 7.1.c): «no exceda de 10.000 habitantes, con carácter general, o de 3.000 habitantes, si
  # dista menos de 30 kilómetros de la capital de la provincia». La primera población es la regla
  # general y la segunda es la excepción que la endurece para los municipios cercanos a la capital;
  # leerlas como una disyunción dejaría la segunda mitad de la letra c) sin efecto, porque
  # `population <= 3000` ya implica `population <= 10000`, y el solape entre las dos ramas se
  # resuelve a favor de la más estrecha (ADR 003 §1.2, reglas 3 y 5). El valor de la vivienda
  # «menor de 150.000,00 euros» se acumula con «y tenga un valor» (decisión 2). «No exceda de» es
  # `<=`, «dista menos de 30 kilómetros» es `< 30` y «menor de» es `<` (ADR 003 §1.1); la
  # comparación del valor es `money` contra `money` y no necesita conversión (ADR 003 §3.b).
  definition municipality_requirement_met equals
    municipality_population
      <= (if distance_to_provincial_capital_km < 30 then 3000 else 10000)
    and housing_value_for_acquisition_tax < $150,000.00

  # Art. 10.1: «no serán de aplicación a los contribuyentes cuya base imponible total, menos el
  # mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o
  # 31.500 euros en el caso de tributación conjunta». La base imponible total es la general más la
  # del ahorro (art. 10.2.h)) y el mínimo es el estatal (art. 10.2.i; duda D-8 del Planner). El
  # precepto excluye cuando «supere», así que el derecho subsiste con `<=` (decisión 6) y el umbral
  # depende de la modalidad de tributación.
  definition income_limit_met equals
    let taxable_income equals
      general_tax_base + savings_tax_base - state_personal_and_family_allowance
    in taxable_income <= (if filing_mode = Individual then $18,900.00 else $31,500.00)

  # Art. 7.1, párrafo primero: «siempre que se cumplan, simultáneamente, los siguientes
  # requisitos», que son las letras a) a e), más el límite de renta del art. 10.1, que no exceptúa
  # este apartado (decisión 6). «Menos de 36 años» es `completed_age < 36` (ADR 003 §1.1) y «a
  # partir del 1 de enero de 2023» es una fecha incluida, `>=` (ADR 003 §1.1 y decisión 5).
  definition requirements_met equals
    taxpayer_age < 36
    and first_dwelling
    and municipality_requirement_met
    and new_construction_or_rehabilitation
    and acquisition_or_rehabilitation_date >= |2023-01-01|
    and income_limit_met

  # Art. 7.1, párrafo de la base máxima: «La base máxima de esta deducción será de 10.000 euros anuales». Una
  # sola base máxima, sin rama transitoria (duda D-10 del Planner).
  definition maximum_deduction_base equals $10,000.00

  # Art. 7.1, párrafo primero: «podrán deducirse el 15 % de las cantidades satisfechas». El tipo es
  # una fracción de [0, 1] (ADR 003 §3.e.2).
  definition coefficient equals 15%

  # Art. 7.1: el 15 % de las cantidades satisfechas, con la base acotada antes del producto en su
  # máximo legal (decisión 7) y un único redondeo al céntimo al final de la cadena (ADR 003
  # §3.d.1). El suelo en `$0` deja escrito que la deducción nunca es negativa (ADR 003 §4.1).
  definition rural_youth_housing_acquisition_deduction equals
    if requirements_met then
      Money.max of $0,
        ($1.00 * ((decimal of
          (Money.min of (housing_acquisition_or_rehabilitation_amounts, maximum_deduction_base)))
          * coefficient))
    else $0.00

scope CastileAndLeonSubsidisedRehabilitationDeduction:
  # Art. 7.2: «actuaciones de rehabilitación de viviendas situadas en la Comunidad de Castilla y
  # León que constituyan o vayan a constituir su vivienda habitual y que sean subvencionadas en el
  # marco de programas regulados en planes estatales o autonómicos de vivienda». Los tres
  # requisitos de la actuación y de la vivienda son acumulativos (decisión 10) y el destino a la
  # eficiencia energética, la sostenibilidad o la adecuación a la discapacidad se acredita con el
  # justificante de la subvención, que es lo que trae el booleano del plan de vivienda.
  definition requirements_met equals
    dwelling_in_castile_and_leon
    and habitual_residence
    and subsidised_by_housing_plan
    and subsidy_payment_received_in_tax_period

  # Art. 7.2, párrafo de la base de la deducción: «con el límite máximo de 20.000 euros».
  definition maximum_deduction_base equals $20,000.00

  # Art. 7.2, párrafo segundo: «podrán deducirse el 15 %». Fracción de [0, 1] (ADR 003 §3.e.2).
  definition coefficient equals 15%

  # Art. 7.2: el 15 % de las cantidades realmente satisfechas, con la base acotada en 20.000 euros
  # antes del producto y un solo redondeo (ADR 003 §3.d.1). El último párrafo desplaza el ejercicio
  # de la deducción al del cobro de la subvención, y sin ese cobro en el período no hay deducción
  # que practicar. El art. 10.1 exceptúa este apartado del límite de renta (decisión 6).
  definition subsidised_rehabilitation_deduction equals
    if requirements_met then
      Money.max of $0,
        ($1.00 * ((decimal of
          (Money.min of (rehabilitation_investment_amounts, maximum_deduction_base)))
          * coefficient))
    else $0.00

scope CastileAndLeonRuralHousingRehabilitationForLeaseDeduction:
  # Art. 7.3, párrafo primero, que remite a la letra c) del apartado 1: la población, la distancia a
  # la capital de la provincia y el valor de la vivienda se comprueban con los mismos umbrales y la
  # misma lectura que en el apartado 1 (decisiones 2 y 3, duda D-18 del Planner).
  definition municipality_requirement_met equals
    municipality_population
      <= (if distance_to_provincial_capital_km < 30 then 3000 else 10000)
    and housing_value_for_acquisition_tax < $150,000.00

  # Art. 7.3, párrafo primero: «podrán deducirse el 15 % de las cantidades invertidas cuando
  # concurran las siguientes condiciones», que son las letras a) a d) y se acumulan; la remisión a
  # la letra c) del apartado 1 añade el requisito de municipio. «No supere los 300 euros» es `<=`
  # (ADR 003 §1.1 y decisión 4). El art. 10.1 exceptúa este apartado del límite de renta.
  definition requirements_met equals
    municipality_requirement_met
    and monthly_rent <= $300.00
    and leased_to_non_relatives_for_five_years
    and offered_for_rent_when_vacant
    and legal_deposit_lodged

  # Art. 7.3, párrafo de la base de la deducción: «con el límite máximo de 20.000 euros».
  definition maximum_deduction_base equals $20,000.00

  # Art. 7.3, párrafo primero: «podrán deducirse el 15 %». Fracción de [0, 1] (ADR 003 §3.e.2).
  definition coefficient equals 15%

  # Art. 7.3: el 15 % de las cantidades realmente satisfechas, con la base acotada en 20.000 euros
  # antes del producto y un solo redondeo al céntimo (ADR 003 §3.d.1). El suelo en `$0` cierra la
  # salida (ADR 003 §4.1).
  definition rural_housing_rehabilitation_for_lease_deduction equals
    if requirements_met then
      Money.max of $0,
        ($1.00 * ((decimal of
          (Money.min of (rehabilitation_amounts, maximum_deduction_base)))
          * coefficient))
    else $0.00
```
