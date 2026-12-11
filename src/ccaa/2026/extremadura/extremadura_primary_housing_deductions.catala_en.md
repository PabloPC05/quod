> Module Extremadura_primary_housing_deductions
> Using Fiscal_types

# W2-EX-05 — Deducciones por adquisición de vivienda para jóvenes y víctimas del terrorismo y por arrendamiento de vivienda habitual

Las dos deducciones de la cuota íntegra autonómica extremeña que recaen sobre la primera vivienda: la
del art. 8, por adquisición o rehabilitación de vivienda habitual para jóvenes y víctimas del
terrorismo, y la del art. 9, por arrendamiento de la vivienda habitual. Cada `scope` calcula y
publica su propio importe; la aplicación de las deducciones a la cuota líquida autonómica y el
límite del art. 12.2 son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (norma
`CCAA_EXTREMADURA` del `sources/MANIFEST.json`, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`): líneas 263 a 282 para el art. 8, 283 para su apartado
5, 293 a 336 para el art. 9, 693 a 703 para el art. 12, 705 a 713 para el art. 12 bis y 737 para la
letra f) del art. 13.1. Se omiten las notas `<small>` de consolidación (historial de reformas), que
no forman parte del texto articulado (`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Requisitos de derecho, no datos del importe.** Los requisitos de los arts. 8.1, 8.5 y 9.1 se
   modelan con una regla general de `$0` y una sola `exception` encadenada, sin condiciones
   negativas en la regla general (`AGENTS.md` §1.2 y ADR 003 §4.3): un único supuesto de hecho
   —todos los requisitos a la vez— no dos supuestos alternativos que pudieran concurrir y provocar
   un `Conflict`.
2. **Víctimas del terrorismo (art. 8.5).** Disfrutan «de la misma deducción y con los mismos
   requisitos», con la única excepción del límite de edad, y «sin que ambas puedan simultanearse».
   El `scope` tiene un solo recorrido y una sola salida: la edad se satisface con `< 36` años **o**
   con la condición de víctima o persona asimilada, de modo que una víctima joven no duplica nada.
3. **El 10 % del art. 8.4 sustituye al 6 % y exime de la calificación de vivienda protegida.** Si
   la vivienda está en un municipio o entidad local menor de menos de 3.000 habitantes, el tipo es
   el 10 % y no se exige la calificación de vivienda protegida con precio máximo legal; en el resto
   de los casos el tipo es el 6 % y la calificación es requisito. «Inferior a 3.000» es `< 3.000`
   (ADR 003 §1.1).
4. **Base y límite máximo de la deducción del art. 8: 9.040 euros anuales.** El art. 8.2 remite a
   la normativa estatal vigente a 31 de diciembre de 2012 los conceptos, la base de deducción y
   «su límite máximo». El Manual práctico de Renta 2025 («Por adquisición o rehabilitación de
   vivienda habitual para jóvenes y para víctimas del terrorismo») fija esa base máxima en 9.040
   euros anuales y no hay un límite en euros distinto de ella, así que el `scope` congela
   base máxima = límite máximo = 9.040 euros, igual que el art. 9.3 de la Ley 5/2021 de Andalucía
   (`W2-AN-03`). La base se acota en `$0` antes de aplicar el tope (ADR 003 §4.1).
5. **Una sola conversión a `money` por deducción (ADR 003 §3.c.1 y §3.d.1).** El tipo se compone en
   `decimal` con la base ya acotada en `money`, y el resultado se convierte a `money` una única vez
   al aplicar el producto; el suelo en `$0` cumple la regla de las deducciones en cuota del ADR 003
   §4.1. Una cantidad satisfecha o un alquiler negativos, datos fuera de dominio del llamador, nunca
   producen una deducción negativa.
6. **Una sola deducción con límite incrementado en el art. 9.** El art. 9.2 eleva el límite de
   1.000 a 1.500 euros cuando el alquiler es de vivienda habitual en el medio rural (municipio o
   entidad local menor de menos de 3.000 habitantes); no son dos deducciones acumulables. Lo
   confirma el Manual práctico de Renta 2025 («una única deducción con límites incrementados»).
7. **El prorrateo del art. 9.3 recae solo sobre el límite máximo.** «Cuando dos o más
   contribuyentes tengan derecho a la aplicación de esta deducción respecto de los mismos bienes
   para un mismo período impositivo, su importe se prorrateará entre ellos por partes iguales»: el
   Manual precisa que el prorrateo está referido únicamente al límite máximo, que es lo que modela
   `prorated_maximum_deduction`. La división se hace en `decimal` y se convierte a `money` una sola
   vez; el divisor se blinda con `Integer.max of (…, 1)` para que un llamador que entregue cero
   cotitulares no provoque una división por cero (ADR 003 §3.d.1).
8. **Art. 12 bis: exclusión del límite de rentas.** No existe límite en las bases imponibles
   general y del ahorro cuando el contribuyente tiene su residencia habitual en un municipio o
   entidad local menor de población inferior a 3.000 habitantes y, además, forma parte de una
   familia numerosa o es ascendiente separado legalmente, o sin vínculo matrimonial, con dos hijos
   en las condiciones de la letra b). La residencia en Extremadura la garantiza el propio requisito
   del art. 8.1.a) en el primer `scope` y la localización extremeña del arrendamiento del art.
   9.1.b) en el segundo.
9. **La edad se computa a la fecha de devengo del Impuesto.** El art. 61.3.ª LIRPF toma la fecha de
   devengo como referencia de las circunstancias personales; los dos `scope` reciben las dos fechas
   y calculan los años cumplidos con `Fiscal_types.CompletedAge` (ADR 001 y ADR 003 §1.3). En
   tributación conjunta del art. 9.1.a) 1.ª basta con que cumpla el requisito uno de los cónyuges, o
   el padre o la madre: el llamador entrega los datos personales de quien lo cumple.
10. **Los hechos que la norma remite a otra sede entran como `input` (ADR 003 §4.2).** La
    calificación de primera vivienda (art. 13.1.f), la de vivienda protegida (art. 13.1.g), la
    residencia habitual, la familia numerosa (Ley 40/2003), el grado de discapacidad, la
    incapacitación o curatela representativa, el pago o exención del impuesto de transmisiones, la
    ausencia de derecho a deducción por inversión en vivienda habitual, la titularidad de otra
    vivienda a menos de 75 kilómetros, la comprobación de la situación patrimonial del art. 8.3 y la
    población del municipio llegan ya resueltos por el llamador.

## Texto literal

### Artículo 8. Deducción autonómica por adquisición de vivienda para jóvenes y para víctimas del terrorismo con residencia en la Comunidad Autónoma de Extremadura.

1\. Los contribuyentes podrán deducirse el 6 % de las cantidades satisfechas en el período impositivo por la adquisición o rehabilitación de una vivienda calificada como vivienda protegida con precio máximo legal situada en el territorio de la Comunidad Autónoma de Extremadura, que constituya o vaya a constituir su vivienda habitual, con excepción hecha de la parte de las mismas correspondientes a intereses, siempre que cumplan los siguientes requisitos:

a) Que el contribuyente tenga su residencia habitual en la Comunidad Autónoma de Extremadura.

b) Que a la fecha de devengo del impuesto el contribuyente tenga menos de 36 años.

c) Que se trate de su primera vivienda.

d) Que la suma de las bases imponibles general y del ahorro no sea superior a 30.000 euros en caso de tributación individual y a 55.000 euros en caso de tributación conjunta.

2\. Los conceptos de adquisición, rehabilitación, vivienda habitual, base de deducción y su límite máximo, serán los fijados por la normativa estatal vigente a 31 de diciembre de 2012 para la deducción por inversión en vivienda habitual.

3\. Será también aplicable conforme a la normativa estatal vigente a 31 de diciembre de 2012 el requisito de la comprobación de la situación patrimonial del contribuyente.

4\. El porcentaje de deducción será del 10 % en el caso de que la vivienda adquirida o rehabilitada se encuentre situada en alguno de los municipios o entidades locales menores de Extremadura con población inferior a 3.000 habitantes.

En estos casos, no será exigible que la vivienda objeto de adquisición o rehabilitación esté calificada como vivienda protegida con precio máximo legal.

5\. A la misma deducción y con los mismos requisitos establecidos en los párrafos anteriores, sin que ambas puedan simultanearse, tendrán derecho las personas que tengan la condición de víctimas del terrorismo o, en su defecto y por este orden, su cónyuge o pareja de hecho o los hijos que vinieran conviviendo con las mismas, sin que sea de aplicación el límite de edad reflejado en el párrafo segundo del apartado 1 de este artículo.

### Artículo 9. Deducción autonómica por arrendamiento de vivienda habitual.

1\. El contribuyente podrá aplicar sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas una deducción del 30 % de las cantidades satisfechas en el período impositivo en concepto de alquiler de su vivienda habitual, con el límite de 1.000 euros anuales, siempre y cuando se cumplan los requisitos siguientes:

a) Que concurra en el contribuyente, alguna de las siguientes circunstancias:

1.ª Que tenga en la fecha del devengo del impuesto menos de treinta y seis años cumplidos.

En caso de tributación conjunta, el requisito de la edad deberá cumplirlo, al menos, uno de los cónyuges, o, en su caso, el padre o la madre.

2.ª Que forme parte de una familia que tenga la consideración legal de numerosa o sea ascendiente separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

3.ª Que padezca una discapacidad con un grado reconocido igual o superior al 65 %, o esté judicialmente incapacitado o se haya establecido la curatela representativa del contribuyente.

b) Que se trate del arrendamiento de la vivienda habitual del contribuyente, ocupada efectivamente por el mismo y localizada dentro del territorio de la Comunidad Autónoma de Extremadura.

c) Que se haya satisfecho por el arrendamiento y, en su caso, por sus prórrogas el Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, o, en su caso, se justifique la exención de dicho impuesto.

d) Que el contribuyente no tenga derecho durante el mismo período impositivo a deducción alguna por inversión en vivienda habitual.

e) Que ni el contribuyente ni ninguno de los miembros de su unidad familiar sean titulares del pleno dominio o de un derecho real de uso o disfrute de otra vivienda situada a menos de 75 kilómetros de la vivienda arrendada.

f) Que la suma de las bases imponibles general y del ahorro no sea superior a 30.000 euros en tributación individual y 55.000 euros en tributación conjunta.

2\. El porcentaje de deducción será también del 30 % con el límite de 1.500 euros, en caso de alquiler de vivienda habitual en el medio rural.

A efectos de esta ley tendrá la consideración de vivienda en el medio rural aquella que se encuentre en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes.

3\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto de los mismos bienes para un mismo período impositivo, su importe se prorrateará entre ellos por partes iguales.

### Artículo 12. Incompatibilidades e importe máximo de las deducciones.

1\. La aplicación de las deducciones previstas en los artículos 8 y 11 quater anteriores no podrá simultanearse con la regulada en el artículo 11 bis de esta Ley.

2\. Una vez aplicadas las deducciones recogidas en los artículos anteriores y las establecidas por la normativa del Estado que procedan, la parte autonómica de la cuota líquida no podrá ser negativa.

Si la suma de las deducciones arrojara una cantidad superior a la parte autonómica de la cuota líquida, ésa última será igual a cero.

### Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

### Artículo 13. Aplicación de las deducciones. Apartado 1, letra f).

f) Se considera que el contribuyente adquiere una primera vivienda cuando no dispusiera, ni hubiera dispuesto, de ningún derecho de plena propiedad igual o superior al 50 % sobre otra vivienda.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/extremadura.json`, ticket
`W2-EX-05`, huella `894da3891f242f3980d26f7bba6f5ef6ab380ee5557d6523d97edff446ead81c`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope ExtremaduraYoungOrTerrorismVictimHousingDeduction:
  # Art. 8.1: 6 % de las cantidades satisfechas en el período impositivo por la adquisición o
  # rehabilitación de una vivienda protegida con precio máximo legal, excluida la parte
  # correspondiente a intereses. Art. 8.4: el porcentaje es del 10 % si la vivienda está en un
  # municipio o entidad local menor de menos de 3.000 habitantes.
  input housing_acquisition_or_rehabilitation_amounts content money
  # Art. 8.1 y 8.4: la vivienda está calificada como protegida con precio máximo legal (art.
  # 13.1.g), salvo que se aplique el porcentaje incrementado del 10 %.
  input protected_housing_with_maximum_legal_price content boolean
  # Art. 8.1.b) y art. 61.3.ª LIRPF: menos de 36 años a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 8.5: víctimas del terrorismo o, en su defecto y por ese orden, su cónyuge o pareja de
  # hecho o los hijos que vinieran conviviendo con ellas.
  input victim_of_terrorism_or_affected_person content boolean
  # Art. 8.1.a) y c) y art. 13.1.f): residencia habitual en Extremadura y primera vivienda.
  input residence_in_extremadura content boolean
  input first_housing content boolean
  # Art. 8.1.d) y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  internal article_12_bis_applies content boolean
  internal taxpayer_age content integer
  internal age_requirement_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output young_or_terrorism_victim_housing_deduction content money

declaration scope ExtremaduraPrimaryResidenceRentDeduction:
  # Art. 9.1: 30 % de las cantidades satisfechas en el período impositivo por el alquiler de la
  # vivienda habitual, con el límite de 1.000 euros anuales. Art. 9.2: el límite es de 1.500
  # euros si la vivienda está en el medio rural. Es una sola deducción con el límite
  # incrementado, no dos acumulables (Manual práctico de Renta 2025).
  input rent_amounts_paid content money
  # Art. 9.1.a) 1.ª y art. 61.3.ª LIRPF: menos de 36 años cumplidos a la fecha del devengo; en
  # tributación conjunta basta uno de los cónyuges o el padre o la madre.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 9.1.a) 2.ª y 3.ª: familia numerosa, ascendiente separado legalmente o sin vínculo
  # matrimonial con dos hijos, o discapacidad igual o superior al 65 % (o incapacitación o
  # curatela representativa).
  input large_family_or_single_parent_with_two_children content boolean
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input judicial_incapacitation_or_representative_curatorship content boolean
  # Art. 9.1.b) a e): arrendamiento de la vivienda habitual en Extremadura con el impuesto
  # satisfecho o exento, ausencia de derecho a deducción por inversión en vivienda habitual y no
  # titularidad de otra vivienda a menos de 75 kilómetros.
  input rental_in_extremadura_and_tax_justified content boolean
  input no_housing_investment_deduction_right content boolean
  input no_other_dwelling_within_75_km content boolean
  # Art. 9.1.f) y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  # Art. 9.3: cuando dos o más contribuyentes tengan derecho respecto de los mismos bienes.
  input taxpayers_sharing_deduction content integer
  internal article_12_bis_applies content boolean
  internal taxpayer_age content integer
  internal subjective_requirement_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal prorated_maximum_deduction content money
  internal coefficient content decimal
  output primary_residence_rent_deduction content money
```

## Contrato de las entradas

Las entradas de los dos `scope` se entregan con esta lectura (el comentario de cada `input` de la
`catala-metadata` congelada es el contrato mínimo; esta tabla lo completa con la cita y el valor que
el llamador deja ya depurado):

| Campo | Qué entrega el llamador |
| :--- | :--- |
| `housing_acquisition_or_rehabilitation_amounts` | Cantidades satisfechas en el período por adquisición o rehabilitación, excluidos los intereses (art. 8.1 y 8.2): los conceptos de la normativa estatal de 2012 ya aplicados. |
| `protected_housing_with_maximum_legal_price` | La vivienda es vivienda protegida con precio máximo legal a los efectos del art. 13.1.g) (Ley 11/2019 de Extremadura). El art. 8.4 no la exige si el municipio tiene menos de 3.000 habitantes. |
| `taxpayer_birth_date`, `accrual_date` | Fecha de nacimiento y fecha de devengo del Impuesto (art. 12.2 LIRPF; art. 61.3.ª LIRPF): la edad se calcula con `Fiscal_types.CompletedAge`. |
| `victim_of_terrorism_or_affected_person` | El contribuyente es víctima del terrorismo o, en su defecto y por ese orden, su cónyuge, pareja de hecho o hijo conviviente (art. 8.5). Exime del límite de edad. |
| `residence_in_extremadura`, `first_housing` | Residencia habitual en Extremadura (art. 8.1.a) y primera vivienda en el sentido del art. 13.1.f) —no disponer ni haber dispuesto de plena propiedad igual o superior al 50 % sobre otra vivienda—. |
| `general_tax_base`, `savings_tax_base`, `filing_mode` | Bases imponibles general y del ahorro de la Oleada 1 y modalidad de tributación; su suma se compara con 30.000 (individual) o 55.000 (conjunta) euros. |
| `municipality_population` | Población de derecho del municipio o entidad local menor: el de la vivienda en los arts. 8.4 y 9.2 y el de residencia habitual en el art. 12 bis. En el art. 9 el arrendamiento es de la vivienda habitual, así que ambos coinciden. |
| `large_family_title`, `single_parent_with_two_children` | Título de familia numerosa vigente (Ley 40/2003) y condición de ascendiente separado legalmente, o sin vínculo matrimonial, con dos hijos en las condiciones del art. 12 bis b). |
| `rent_amounts_paid` | Cantidades satisfechas en el período en concepto de alquiler de la vivienda habitual (art. 9.1), ya atribuidas al declarante titular del contrato. |
| `large_family_or_single_parent_with_two_children` | Concurre la circunstancia del art. 9.1.a) 2.ª. |
| `taxpayer_disability_level` | Grado de discapacidad del art. 60.3 LIRPF como `Fiscal_types.DisabilityLevel`; el art. 9.1.a) 3.ª exige `AtLeast65`. |
| `judicial_incapacitation_or_representative_curatorship` | Incapacitación judicial o curatela representativa establecida (art. 9.1.a) 3.ª). |
| `rental_in_extremadura_and_tax_justified` | Arrendamiento de la vivienda habitual ocupada efectivamente y localizada en Extremadura, con el impuesto de transmisiones satisfecho o su exención justificada (art. 9.1.b y c). |
| `no_housing_investment_deduction_right` | El contribuyente no tiene derecho en el mismo período a deducción por inversión en vivienda habitual (art. 9.1.d). |
| `no_other_dwelling_within_75_km` | Ni el contribuyente ni los miembros de su unidad familiar son titulares del pleno dominio o de un derecho real de uso o disfrute de otra vivienda a menos de 75 kilómetros (art. 9.1.e); la distancia la resuelve el llamador. |
| `taxpayers_sharing_deduction` | Número de contribuyentes con derecho respecto de los mismos bienes en el mismo período (art. 9.3), uno o más. |

## Implementación

```catala
scope ExtremaduraYoungOrTerrorismVictimHousingDeduction:
  # Art. 8.1.b) y art. 61.3.ª LIRPF: la edad se computa en años cumplidos a la fecha de devengo del
  # Impuesto, que el llamador entrega ya resuelta en `accrual_date` (ADR 001 y ADR 003 §1.3).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 8.1.b) y 8.5: «menos de 36 años» es `< 36` (ADR 003 §1.1), y el apartado 5 exime de ese
  # límite a las víctimas del terrorismo y personas asimiladas. Una víctima joven no duplica la
  # deducción: se satisface el mismo requisito de edad por una vía o por la otra.
  definition age_requirement_met equals
    taxpayer_age < 36 or victim_of_terrorism_or_affected_person

  # Art. 12 bis: no hay límite de rentas para quien reside habitualmente en un municipio o entidad
  # local menor de población inferior a 3.000 habitantes y forma parte de una familia numerosa o es
  # ascendiente separado con dos hijos en las condiciones de la letra b). La residencia en
  # Extremadura la exige aparte el art. 8.1.a).
  definition article_12_bis_applies equals
    municipality_population < 3000
    and (large_family_title or single_parent_with_two_children)

  # Art. 8.1.d): la suma de las bases imponibles general y del ahorro «no sea superior a 30.000
  # euros en caso de tributación individual y a 55.000 euros en caso de tributación conjunta»; «no
  # superior» es `<=` (ADR 003 §1.1). El art. 12 bis excluye el límite en su supuesto.
  definition income_limit_met equals
    article_12_bis_applies
    or (general_tax_base + savings_tax_base
        <= (if filing_mode = Individual then $30,000.00 else $55,000.00))

  # Art. 8.2: la base de deducción y «su límite máximo» se fijan por la normativa estatal vigente a
  # 31 de diciembre de 2012, cuya base máxima anual es 9.040 euros (Manual práctico de Renta 2025).
  # La base se acota en `$0` antes del tope (ADR 003 §4.1).
  definition maximum_deduction_base equals
    Money.min of ($9,040.00, (Money.max of ($0, (housing_acquisition_or_rehabilitation_amounts))))

  # Art. 8.1 y 8.4: 6 % con carácter general y 10 % si la vivienda está en un municipio o entidad
  # local menor de menos de 3.000 habitantes; el tipo es una fracción en `[0, 1]`.
  definition coefficient equals
    if municipality_population < 3000 then 10% else 6%

  # Sin los requisitos de los arts. 8.1, 8.4 y 12 bis no hay derecho a la deducción.
  label no_right_to_young_or_terrorism_victim_housing_deduction_art_8
  definition young_or_terrorism_victim_housing_deduction equals $0

  # Art. 8.1, 8.4 y 8.5: 6 % o 10 % de la base acotada, con residencia habitual en Extremadura,
  # edad (o condición de víctima), primera vivienda, límite de rentas y vivienda protegida —salvo
  # que el municipio tenga menos de 3.000 habitantes, en cuyo caso se aplica el 10 % sin exigir la
  # calificación—. El producto se compone en `decimal` y se convierte a `money` una sola vez; el
  # suelo en `$0` cumple la regla de las deducciones en cuota (ADR 003 §3.c.1 y §4.1).
  label young_or_terrorism_victim_housing_deduction_art_8
  exception no_right_to_young_or_terrorism_victim_housing_deduction_art_8
  definition young_or_terrorism_victim_housing_deduction
  under condition
    residence_in_extremadura
    and age_requirement_met
    and first_housing
    and income_limit_met
    and ((municipality_population < 3000) or protected_housing_with_maximum_legal_price)
  consequence equals
    Money.max of ($0, ($1.00 * ((decimal of maximum_deduction_base) * coefficient)))
```

```catala
scope ExtremaduraPrimaryResidenceRentDeduction:
  # Art. 9.1.a) 1.ª y art. 61.3.ª LIRPF: la edad se computa en años cumplidos a la fecha de devengo
  # del Impuesto (ADR 001 y ADR 003 §1.3); en tributación conjunta el llamador entrega los datos
  # del cónyuge, padre o madre que cumple el requisito.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 9.1.a): las tres circunstancias son alternativas y basta una —menos de treinta y seis años
  # cumplidos, familia numerosa o ascendiente separado con dos hijos, o discapacidad igual o
  # superior al 65 % (o incapacitación o curatela representativa)—. «Menos de» es `<` y «igual o
  # superior» es `>=` (ADR 003 §1.1). El grado se recibe como `Fiscal_types.DisabilityLevel` y solo
  # `AtLeast65` cumple el umbral del 65 %.
  definition subjective_requirement_met equals
    taxpayer_age < 36
    or large_family_or_single_parent_with_two_children
    or taxpayer_disability_level = AtLeast65
    or judicial_incapacitation_or_representative_curatorship

  # Art. 12 bis: exclusión del límite de rentas en el municipio de residencia habitual de menos de
  # 3.000 habitantes con familia numerosa o ascendiente separado con dos hijos. En el art. 9 la
  # vivienda arrendada es la vivienda habitual, así que su municipio es el de residencia.
  definition article_12_bis_applies equals
    municipality_population < 3000
    and (large_family_title or single_parent_with_two_children)

  # Art. 9.1.f): «no sea superior a 30.000 euros en tributación individual y 55.000 euros en
  # tributación conjunta»; «no superior» es `<=` (ADR 003 §1.1).
  definition income_limit_met equals
    article_12_bis_applies
    or (general_tax_base + savings_tax_base
        <= (if filing_mode = Individual then $30,000.00 else $55,000.00))

  # Art. 9.1 y 9.2: una sola deducción con el límite incrementado de 1.500 euros si la vivienda
  # está en el medio rural —municipio o entidad local menor de menos de 3.000 habitantes— y de
  # 1.000 euros en el resto (Manual práctico de Renta 2025).
  definition maximum_deduction equals
    if municipality_population < 3000 then $1,500.00 else $1,000.00

  # Art. 9.3: el importe se prorratea entre los contribuyentes con derecho «por partes iguales» y el
  # prorrateo recae solo sobre el límite máximo (Manual práctico de Renta 2025). La división se
  # compone en `decimal`, se convierte a `money` una sola vez y el divisor se blinda con
  # `Integer.max of (…, 1)` para no dividir por cero (ADR 003 §3.d.1).
  definition prorated_maximum_deduction equals
    let divisor equals Integer.max of (taxpayers_sharing_deduction, 1) in
    $1.00 * ((decimal of maximum_deduction) / (decimal of divisor))

  # Art. 9.1 y 9.2: el 30 % de las cantidades satisfechas.
  definition coefficient equals 30%

  # Sin los requisitos del art. 9.1 no hay derecho a la deducción.
  label no_right_to_primary_residence_rent_deduction_art_9
  definition primary_residence_rent_deduction equals $0

  # Art. 9.1, 9.2 y 9.3: 30 % de las cantidades satisfechas, con el límite máximo prorrateado y los
  # requisitos subjetivos y objetivos del art. 9.1 y el límite de rentas del art. 9.1.f) —excluido
  # por el art. 12 bis en su supuesto—. El producto se compone en `decimal` y se convierte a `money`
  # una sola vez; el suelo en `$0` cumple la regla de las deducciones en cuota (ADR 003 §3.c.1 y
  # §4.1).
  label primary_residence_rent_deduction_art_9
  exception no_right_to_primary_residence_rent_deduction_art_9
  definition primary_residence_rent_deduction
  under condition
    subjective_requirement_met
    and rental_in_extremadura_and_tax_justified
    and no_housing_investment_deduction_right
    and no_other_dwelling_within_75_km
    and income_limit_met
  consequence equals
    Money.max of ($0, (Money.min of (prorated_maximum_deduction, ($1.00 * ((decimal of rent_amounts_paid) * coefficient)))))
```
