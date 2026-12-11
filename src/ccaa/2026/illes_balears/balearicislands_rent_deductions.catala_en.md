> Module BalearicIslands_rent_deductions
> Using Fiscal_types

# W2-IB-04 — Deducción por arrendamiento de la vivienda habitual y por el alquiler derivado del traslado temporal de residencia por motivos laborales (arts. 3 bis y 4 quinquies)

Las dos deducciones de la cuota íntegra autonómica de las Illes Balears que recaen sobre el alquiler
de una vivienda: la del art. 3 bis para el arrendatario de su vivienda habitual en el territorio de
las islas, con el tramo del 15 % y el tramo reforzado del 20 % del apartado 3, y la del art. 4
quinquies para quien traslada temporalmente su residencia de una isla a otra por motivos laborales.
Cada `scope` calcula y publica su propio importe; la aplicación de los dos a la cuota líquida
autonómica y su suma son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (norma
`CCAA_ILLES_BALERAS` del `sources/MANIFEST.json`, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), líneas 278 a 309 para el art. 3 bis —con la redacción
del apartado 3 que deja la disposición final 67.1 de la Ley 4/2026, de 11 de junio— y líneas 458 a
481 para el art. 4 quinquies. Se omiten las notas `<small>` de consolidación (historial de
reformas), que no forman parte del texto articulado (`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los dos tramos del art. 3 bis son alternativos, no acumulables.** El apartado 1 concede el 15 %
   con un máximo de 530 euros y el apartado 3 concede el 20 % con un máximo de 650 euros «siempre
   que se cumplan los requisitos establecidos en el apartado 1»; el Manual de la AEAT presenta las
   dos cuantías como dos cuantías de la misma deducción (D-IB-02 del backlog). No se suman:
   `enhanced_tier_circumstances_met` elige el tramo y nada se acumula por cumplir las dos cosas.
2. **Una sola regla con una sola `exception`.** El derecho a la deducción se modela con una regla
   general de `$0` y una `exception` encadenada de condición positiva, sin condiciones negativas
   (`AGENTS.md` §1.2 y ADR 003 §4.3): dos `exception` hermanas —una por tramo— podrían concurrir a
   la vez y producir un `Conflict`. El tramo aplicable se decide dentro de la consecuencia.
3. **El tramo del 20 % no repite el requisito de edad del chapeau del apartado 1.** El apartado 3
   enumera sus propias circunstancias —menos de treinta años, discapacidad del 33 % o más, mínimo
   por discapacidad, familia numerosa o monoparental del art. 7.7 de la Ley 8/2018, autónomo 183
   días— y remite a «los requisitos establecidos en el apartado 1», que son las letras a) a c) y no
   la edad del chapeau: quien tiene 40 años y una discapacidad del 33 % deduce el 20 %, que es la
   lectura del Manual. Las seis circunstancias entran depuradas en
   `enhanced_tier_circumstances_met`, incluida la de los 183 días de alta en el RETA.
4. **El límite de renta es la base imponible total y su umbral es `<=`.** «No supere» admite el
   importe exacto (ADR 003 §1.1), y la base imponible total es la suma de la base imponible general
   y la del ahorro (arts. 48 y 49 LIRPF), tal como la recibe el `scope` en `general_tax_base` y
   `savings_tax_base`. La comparación se hace en `decimal` para que no la desplace un redondeo a
   céntimos.
5. **El incremento del 20 % o del 30 % del párrafo segundo del apartado 3 alcanza a los dos
   límites.** El art. 3 bis.2 fija 33.000 euros en individual y 52.800 en conjunta, y el párrafo
   segundo incrementa «los límites ... a que se refiere el apartado 2» sin distinguir modalidades:
   39.600 y 63.360 con el 20 %, y 42.900 y 68.640 con el 30 %, que son las cuatro cifras que publica
   el Manual. La categoría especial lleva el 30 % y no el 50 %: el texto dice «en el caso particular
   de familias numerosas de categoría especial, en un 30 %», que sustituye al 20 % y no se le suma.
6. **Una sola conversión a `money` por deducción (ADR 003 §3.c.1 y §3.d.1).** El porcentaje se
   compone en `decimal` (`standard_tier_deduction`, `enhanced_tier_deduction`, `deduction_amount`) y
   se convierte a `money` una única vez al aplicar el tope, que es un importe legal y por eso va en
   `money` con `Money.min` (ADR 003 §3.b). Solo entonces se acota el resultado con `Money.max of
   ($0, …)`: una cantidad satisfecha negativa, dato fuera de dominio del llamador, nunca produce una
   deducción negativa (ADR 003 §4.1).
7. **Los requisitos entran depurados por el llamador.** Que el contrato dure un año o más, que no
   haya otra vivienda a menos de 70 quilómetros durante al menos la mitad del periodo —con las
   excepciones de la otra isla, el territorio exterior y los rendimientos del capital inmobiliario—,
   que no se tenga derecho a la deducción por inversión en vivienda habitual, la fianza en el
   Institut Balear de l'Habitatge, la identificación del arrendador, la justificación documental y el
   traslado de tres años como máximo son hechos que el `scope` no reconstruye (ADR 003 §4.2):
   llegan en `requirements_met`.
8. **La edad entra ya calculada a la fecha de devengo (ADR 002 y ADR 003 §1.3).** `taxpayer_age` es
   la edad cumplida que publica `Fiscal_types.CompletedAge` con `reference_date = accrual_date`; el
   `scope` no vuelve a fijar el devengo y lee la frontera con la desigualdad literal del texto:
   «menores de treinta y seis años» es `< 36` y «mayores de sesenta y cinco años» es `>= 65`
   (ADR 002).
9. **El art. 4 quinquies.2 no prorratea.** «La deducción será aplicable a cada uno de los
   contribuyentes que trasladen su residencia»: el tope de 440 euros es por contribuyente y por sus
   propias rentas satisfechas, igual que en el art. 3 bis.2, donde solo deducen los miembros que
   cumplan las condiciones y por las cuantías efectivamente satisfechas por ellos. Los dos `scope`
   reciben el importe del declarante, no el de la unidad familiar.
10. **Las dos deducciones son compatibles entre sí.** El art. 3 bis y el art. 4 quinquies responden a
    supuestos distintos —vivienda habitual en las islas frente a traslado temporal a otra isla— y
    ningún precepto las declara incompatibles, de modo que ninguno condiciona al otro.

## Texto literal

### Artículo 3 bis. Deducción autonómica por el arrendamiento de la vivienda habitual en el territorio de las Illes Balears

###### Artículo 3 bis. Deducción autonómica por el arrendamiento de la vivienda habitual en el territorio de las Illes Balears.

1\. Los contribuyentes menores de treinta y seis años, y también los mayores de sesenta y cinco años que no ejerzan ninguna actividad laboral o profesional, que sean arrendatarios de una vivienda habitual en el territorio de las Illes Balears pueden deducir, de la cuota íntegra autonómica, el 15 % de los importes satisfechos en el periodo impositivo, con un máximo de 530 euros anuales, siempre que se cumplan los siguientes requisitos:

a) Que se trate del arrendamiento de la vivienda habitual del contribuyente, ocupada efectivamente por este, y que la duración del contrato de arrendamiento sea igual o superior a un año.

b) Que, durante al menos la mitad del periodo impositivo, ni el contribuyente ni ninguno de los miembros de su unidad familiar sean titulares, del pleno dominio o de un derecho real de uso o disfrute, de otra vivienda distante a menos de 70 quilómetros de la vivienda arrendada, excepto en los casos en que la otra vivienda esté ubicada fuera de las Illes Balears o en otra isla, o genere, por el contribuyente o el resto de miembros de su unidad familiar, rendimientos del capital inmobiliario durante el mismo periodo impositivo.

c) Que el contribuyente no tenga derecho en el mismo periodo impositivo a ninguna deducción por inversión en vivienda habitual.

2\. La aplicación de esta deducción exige que la base imponible total del contribuyente no supere el importe de 52.800 euros en el caso de tributación conjunta y de 33.000 euros en el de tributación individual. En caso de tributación conjunta, solo se pueden beneficiar de esta deducción los contribuyentes integrados en la unidad familiar que cumplan las condiciones establecidas en el apartado anterior y por el importe de las cuantías efectivamente satisfechas por estos.

3\. Cuando el contribuyente sea menor de treinta años, tenga reconocido un grado de discapacidad igual o superior al 33 %, tenga derecho al mínimo por discapacidad de ascendientes o descendentes en el impuesto sobre la renta de las personas físicas, o sea el padre, la madre o los padres que convivan con el hijo o los hijos sometidos a la patria potestad y que integren una familia numerosa, en los términos que establece el artículo 6 de la Ley 8/2018, de 31 de julio, de apoyo a las familias, o una familia monoparental de las previstas en el artículo 7.7 de la citada Ley 8/2018, o un trabajador autónomo que esté dado de alta en el régimen especial de trabajadores autónomos o por cuenta propia de la Seguridad Social que proceda durante un mínimo de 183 días a lo largo del periodo impositivo correspondiente, se podrá deducir el 20 % de los importes satisfechos en el periodo impositivo, con un máximo de 650 euros anuales, siempre que se cumplan los requisitos establecidos en el apartado 1 de este artículo, con los límites de renta a que se refiere el apartado 2 anterior.

Además, en el supuesto de familias numerosas o monoparentales de las previstas en el artículo 7.7 de la citada Ley 8/2018, los límites de renta a que se refiere el apartado 2 de este artículo se incrementarán en un 20 % y, en el caso particular de familias numerosas de categoría especial, en un 30 %.

### Artículo 4 quinquies. Deducción autonómica por arrendamiento de vivienda en el territorio de las Illes Balears derivado del traslado temporal de residencia por motivos laborales

###### Artículo 4 quinquies. Deducción autonómica por arrendamiento de vivienda en el territorio de las Illes Balears derivado del traslado temporal de residencia por motivos laborales.

1\. Se establece una deducción del 15 % de los gastos satisfechos por el contribuyente durante el ejercicio en concepto de renta de alquiler de vivienda por razón del traslado temporal de su isla de residencia a otra isla del archipiélago balear en el ámbito de una misma relación laboral por cuenta ajena, con un máximo de 440 euros anuales, siempre y cuando se cumplan los siguientes requisitos:

a) Que se trate del arrendamiento de un inmueble destinado a vivienda del contribuyente y ocupado efectivamente por este.

b) Que se haya constituido el depósito de la fianza a la que se refiere el artículo 36.1 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, a favor del Instituto Balear de la Vivienda.

c) Que la base imponible total del contribuyente no supere la cuantía de 33.000 euros en el caso de tributación individual y de 52.800 en el caso de tributación conjunta.

d) Que el contribuyente identifique al arrendador en la autoliquidación del impuesto.

e) Que el contribuyente pueda justificar documentalmente ante la administración tributaria el gasto constitutivo de la base de la deducción y el resto de requisitos exigibles para la deducción.

f) Que el traslado temporal no supere los tres años de duración.

2\. En caso de tributación conjunta, la deducción será aplicable a cada uno de los contribuyentes que trasladen su residencia en los términos establecidos en el apartado anterior.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/illes_balears.json`, ticket
`W2-IB-04`, huella `2da576e077f965cea424e35c90e20e7e57b7eb62bc34bbd8e44da3ee1aef7873`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope BalearicIslandsPrimaryResidenceRentDeduction:
  # Art. 3 bis.1: «el 15 % de los importes satisfechos en el periodo impositivo, con un máximo
  # de 530 euros anuales», para los contribuyentes menores de treinta y seis años y para los
  # mayores de sesenta y cinco años que no ejerzan ninguna actividad laboral o profesional.
  # La edad entra ya calculada con `Fiscal_types.CompletedAge` a la fecha de devengo (ADR 002
  # y ADR 003 §1.3): el scope no vuelve a fijar el devengo.
  input rent_paid content money
  input taxpayer_age content integer
  input taxpayer_carries_out_labour_or_professional_activity content boolean
  # Art. 3 bis.3: «Cuando el contribuyente sea menor de treinta años, tenga reconocido un grado
  # de discapacidad igual o superior al 33 % ..., o sea el padre, la madre o los padres que
  # convivan con el hijo o los hijos ... y que integren una familia numerosa ... o una familia
  # monoparental ... o un trabajador autónomo que esté dado de alta en el régimen especial ...
  # durante un mínimo de 183 días ..., se podrá deducir el 20 % de los importes satisfechos en
  # el periodo impositivo, con un máximo de 650 euros anuales».
  input enhanced_tier_circumstances_met content boolean
  # Art. 3 bis.3, párrafo segundo: «los límites de renta a que se refiere el apartado 2 de este
  # artículo se incrementarán en un 20 % y, en el caso particular de familias numerosas de
  # categoría especial, en un 30 %».
  input large_family_general_or_single_parent_category content boolean
  input large_family_special_category content boolean
  # Art. 3 bis.2: «la base imponible total del contribuyente no supere el importe de 52.800
  # euros en el caso de tributación conjunta y de 33.000 euros en el de tributación
  # individual». En conjunta solo deducen los contribuyentes que cumplan las condiciones y por
  # las cuantías efectivamente satisfechas por ellos: sin prorrateo.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 3 bis.1 a) a c): arrendamiento de la vivienda habitual con contrato de un año o más,
  # ausencia de otra vivienda en 70 quilómetros durante al menos la mitad del periodo y
  # ausencia de deducción por inversión en vivienda habitual en el mismo periodo.
  input requirements_met content boolean
  internal income_limit content decimal
  internal income_limit_met content boolean
  internal standard_tier_deduction content decimal
  internal enhanced_tier_deduction content decimal
  output primary_residence_rent_deduction content money

declaration scope BalearicIslandsJobRelocationRentDeduction:
  # Art. 4 quinquies.1: «una deducción del 15 % de los gastos satisfechos ... en concepto de
  # renta de alquiler de vivienda por razón del traslado temporal de su isla de residencia a
  # otra isla del archipiélago balear en el ámbito de una misma relación laboral por cuenta
  # ajena, con un máximo de 440 euros anuales».
  input rent_paid content money
  # Art. 4 quinquies.1, letras a) a f): vivienda ocupada efectivamente, fianza depositada en el
  # Instituto Balear de la Vivienda, identificación del arrendador, justificación documental y
  # traslado de tres años como máximo.
  input requirements_met content boolean
  # Art. 4 quinquies.1.c): «la base imponible total del contribuyente no supere la cuantía de
  # 33.000 euros en el caso de tributación individual y de 52.800 en el caso de tributación
  # conjunta».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 4 quinquies.2: en tributación conjunta la deducción se aplica a cada contribuyente
  # que traslade su residencia; no hay prorrateo ni tope común de la unidad familiar.
  internal income_limit_met content boolean
  internal deduction_amount content decimal
  output job_relocation_rent_deduction content money
```

## Implementación

```catala
scope BalearicIslandsPrimaryResidenceRentDeduction:
  # Art. 3 bis.2 y art. 3 bis.3, párrafo segundo: el límite de renta es una sola cuantía que depende
  # de la modalidad de tributación —33.000 euros en individual y 52.800 en conjunta— y que se
  # incrementa un 20 % en las familias numerosas y monoparentales del art. 7.7 de la Ley 8/2018 y un
  # 30 % en las familias numerosas de categoría especial. La categoría especial lleva el 30 % y no el
  # 20 %: el texto dice «en el caso particular ..., en un 30 %», que sustituye al incremento general.
  # La cadena es decimal —el 130 % de 33.000 son exactamente 42.900— y no redondea nada (ADR 003
  # §3.c.1).
  definition income_limit equals
    (decimal of (if filing_mode = Individual then $33,000 else $52,800))
    * (if large_family_special_category then 130%
      else if large_family_general_or_single_parent_category then 120%
      else 100%)

  # Art. 3 bis.2: «la base imponible total del contribuyente no supere el importe de ...». La base
  # imponible total es la suma de la general y la del ahorro (arts. 48 y 49 LIRPF) y «no supere» es
  # `<=`, de modo que el importe exacto del límite queda dentro del derecho a la deducción (ADR 003
  # §1.1). La comparación va en `decimal` para que el redondeo a céntimos de `money` no la desplace.
  definition income_limit_met equals
    (decimal of (general_tax_base + savings_tax_base)) <= income_limit

  # Art. 3 bis.1: «el 15 % de los importes satisfechos en el periodo impositivo», arrastrado en
  # `decimal` hasta la conversión única a `money` (ADR 003 §3.c.1 y §3.d.1).
  definition standard_tier_deduction equals
    (decimal of rent_paid) * 15%

  # Art. 3 bis.3: «se podrá deducir el 20 % de los importes satisfechos en el periodo impositivo»,
  # con la misma cadena en `decimal` y una sola conversión a `money`.
  definition enhanced_tier_deduction equals
    (decimal of rent_paid) * 20%

  # Art. 3 bis: sin los requisitos de las letras a) a c), sin el límite de renta del apartado 2 o sin
  # alguna de las circunstancias de acceso —la edad del chapeau del apartado 1 o las del apartado 3—
  # no hay derecho a la deducción.
  label no_right_to_primary_residence_rent_deduction_art_3_bis
  definition primary_residence_rent_deduction equals $0

  # Art. 3 bis: los dos tramos son alternativos y no acumulables (D-IB-02 y nota 1), así que un único
  # supuesto de hecho cubre el derecho y el tramo se elige dentro de la consecuencia, con una sola
  # `exception` encadenada y sin condiciones negativas que silencien un `Conflict` (AGENTS.md §1.2).
  # Acceso al tramo del 15 %: «los contribuyentes menores de treinta y seis años, y también los
  # mayores de sesenta y cinco años que no ejerzan ninguna actividad laboral o profesional», con la
  # desigualdad literal del texto (ADR 002 y ADR 003 §1.1). Acceso al tramo del 20 %: las
  # circunstancias del apartado 3, que exigen además «los requisitos establecidos en el apartado 1»,
  # es decir las letras a) a c), y no la edad de su chapeau (nota 3). Los topes de 530 y 650 euros
  # son importes legales y se aplican con `Money.min` sobre `money` (ADR 003 §3.b), y el suelo en
  # `$0` es la regla de las deducciones en cuota del ADR 003 §4.1.
  label primary_residence_rent_deduction_art_3_bis
  exception no_right_to_primary_residence_rent_deduction_art_3_bis
  definition primary_residence_rent_deduction
  under condition
    requirements_met
    and income_limit_met
    and (taxpayer_age < 36
      or (taxpayer_age >= 65 and not (taxpayer_carries_out_labour_or_professional_activity))
      or enhanced_tier_circumstances_met)
  consequence equals
    Money.max of ($0,
      (if enhanced_tier_circumstances_met then
        Money.min of ($650, ($1.00 * enhanced_tier_deduction))
      else
        Money.min of ($530, ($1.00 * standard_tier_deduction))))
```

```catala
scope BalearicIslandsJobRelocationRentDeduction:
  # Art. 4 quinquies.1.c): «la base imponible total del contribuyente no supere la cuantía de 33.000
  # euros en el caso de tributación individual y de 52.800 en el caso de tributación conjunta». «No
  # supere» es `<=` (ADR 003 §1.1) y la base imponible total es la suma de la general y la del
  # ahorro; la comparación va en `decimal` para que no la desplace un redondeo a céntimos.
  definition income_limit_met equals
    (decimal of (general_tax_base + savings_tax_base))
    <= (decimal of (if filing_mode = Individual then $33,000 else $52,800))

  # Art. 4 quinquies.1: «una deducción del 15 % de los gastos satisfechos ... en concepto de renta de
  # alquiler de vivienda», arrastrada en `decimal` hasta la conversión única a `money` (ADR 003
  # §3.c.1 y §3.d.1).
  definition deduction_amount equals
    (decimal of rent_paid) * 15%

  # Art. 4 quinquies.1: sin los requisitos de las letras a) a f) —vivienda ocupada efectivamente,
  # fianza depositada a favor del Institut Balear de l'Habitatge, identificación del arrendador,
  # justificación documental y traslado de tres años como máximo— y sin el límite de renta de la
  # letra c) no hay derecho a la deducción.
  label no_right_to_job_relocation_rent_deduction_art_4_quinquies
  definition job_relocation_rent_deduction equals $0

  # Art. 4 quinquies.1: «con un máximo de 440 euros anuales». El tope es un importe legal y va con
  # `Money.min` sobre `money` (ADR 003 §3.b); la conversión desde el `decimal` es la única de la
  # cadena y el suelo en `$0` cubre una renta satisfecha negativa (ADR 003 §4.1). El apartado 2 no
  # prorratea: el tope es por contribuyente que traslada su residencia y por sus propias rentas
  # satisfechas (nota 9).
  label job_relocation_rent_deduction_art_4_quinquies
  exception no_right_to_job_relocation_rent_deduction_art_4_quinquies
  definition job_relocation_rent_deduction
  under condition requirements_met and income_limit_met
  consequence equals
    Money.max of ($0, (Money.min of ($440, ($1.00 * deduction_amount))))
```
