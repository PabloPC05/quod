> Module State_deductions
> Using Fiscal_types

# Ley 35/2006 (LIRPF) — Cuota líquida estatal y deducciones de la cuota íntegra estatal (arts. 67, 68, 69 y 70, DT 18.ª y DA 50.ª y 58.ª)

Texto literal copiado de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (texto consolidado de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, fijado en `sources/MANIFEST.json`).

Este módulo modela cuatro *scopes*: `StartupInvestmentDeduction` (art. 68.1.1.º y art. 70), `DonationsDeduction` (art. 68.3 y el límite del art. 69.1), `PrimaryResidenceTransitionalDeduction` (disposición transitoria 18.ª) y `StateNetTaxLiability` (art. 67, con el orden de imputación que fijan la DA 50.ª.6 y la DA 58.ª.5).

## 0. Cómo se identifica la redacción vigente en el ejercicio 2026

Son cuatro las redacciones que el texto consolidado acumula sobre estos preceptos, y no todas están en vigor:

1. **La reforma con efectos 1-1-2027 no alcanza a ninguno de ellos.** `sources/README.md` enumera los preceptos cuyas versiones fijadas ya aplican reformas con efectos desde el 1 de enero de 2027 —arts. 24, 85 y 101 y DA 61.ª LIRPF— y por eso necesitan la copia de `pre2027/`. Ninguno de los arts. 67, 68, 69 y 70, la DT 18.ª ni las DA 50.ª y 58.ª figura en esa lista. Comprobado además por extracción literal: el bloque de cada uno de esos preceptos es **byte a byte idéntico** en `2026/BOE-A-2006-20764.md` y en `pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md` (se compararon también el art. 71, la DA 51.ª y la DA 59.ª como linderos). La instantánea `pre2027/` no se usa, pues, en este ticket.
2. **Las notas «Se deja sin efecto» son historia textual, no Derecho aplicable.** Los arts. 67.1, 68.6, la DA 50.ª.6 y la DA 58.ª.5 arrastran una nota de modificación del Real Decreto-ley 26/2026, de 29 de septiembre, que la Resolución de 2 de octubre de 2026 —que publica el Acuerdo del Congreso de los Diputados por el que se deroga ese Real Decreto-ley— deja expresamente sin efecto. Esas notas se reproducen abajo como rastro documental y **no** se codifican: el texto que se modela es el que queda tras descartarlas.
3. **La redacción operativa es la del Real Decreto-ley 29/2026, de 6 de octubre**, posterior a esa derogación y sin nota de efectos diferidos a 2027, por lo que rige el devengo del 31 de diciembre de 2026. La prueba está en el propio cuerpo consolidado, que no podría estar así con la redacción anterior: el art. 67.1.a) remite a «el apartado 1 y 6 del artículo 68», y el art. 68.6 —«Deducción por alquiler de la vivienda habitual»— existe en el cuerpo. Ambas cosas solo son posibles con la redacción del Real Decreto-ley 29/2026, que es la que se copia.
4. **Las cifras que el texto no fija no se inventan.** La DT 18.ª.2 remite el porcentaje y la base máxima de la deducción por inversión en vivienda habitual a los arts. 67.1, 68.1, 70.1, 77.1 y 78 «en su redacción en vigor a 31 de diciembre de 2012», redacción que **no** está en `sources/`; y el art. 68.3.a) remite a la Ley 49/2002, de 23 de diciembre, que tampoco está. En ambos casos el importe o el parámetro entra como entrada y se documenta en las notas de modelado. Ninguna cifra de este módulo procede de una redacción derogada ni de una norma ausente de `sources/`.


### Artículo 67. Cuota líquida estatal.

1\. La cuota líquida estatal del Impuesto será el resultado de disminuir la cuota íntegra estatal en la suma de:

a) Las deducciones previstas en el apartado 1 y 6 del artículo 68 de esta ley.

b) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta ley.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

Notas del texto consolidado sobre este artículo (se reproducen literalmente; solo la primera está en vigor en 2026):

- <small>Se modifica el apartado 1 por el art. 6.2.3 del Real Decreto-ley 29/2026, de 6 de octubre. [Ref. BOE-A-2026-20823#a6](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-20823)</small>
- <small>Se deja sin efecto la modificación del apartado 1 por Resolución de 2 de octubre de 2026 que publica el Acuerdo del Congreso de los Diputados por el que se deroga el Real Decreto-ley 26/2026, de 29 de septiembre. [Ref. BOE-A-2026-20526](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-20526)</small>
- <small>Se modifica el apartado 1 por el art. 6.2.3 del Real Decreto-ley 26/2026, de 29 de septiembre. [Ref. BOE-A-2026-20266#a6](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-20266)</small>

Las notas gemelas de la DA 50.ª.6, de la DA 58.ª.5 y del art. 68.6 tienen la misma estructura y el mismo desenlace: la modificación del Real Decreto-ley 26/2026 queda sin efecto y prevalece la del Real Decreto-ley 29/2026.

## Artículo 68. Deducciones.

### 1. Deducción por inversión en empresas de nueva o reciente creación.

1\. Deducción por inversión en empresas de nueva o reciente creación.

1.º Los contribuyentes podrán deducirse el 50 por ciento de las cantidades satisfechas en el período de que se trate por la suscripción de acciones o participaciones en empresas de nueva o reciente creación, cuando se cumpla lo dispuesto en los números 2.º y 3.º de este apartado, pudiendo, además de la aportación temporal al capital, aportar sus conocimientos empresariales o profesionales adecuados para el desarrollo de la entidad en la que invierten, en los términos que establezca el acuerdo de inversión entre el contribuyente y la entidad.

La base máxima de deducción será de 100.000 euros anuales y estará formada por el valor de adquisición de las acciones o participaciones suscritas.

No formarán parte de la base de deducción las cantidades satisfechas por la suscripción de acciones o participaciones cuando respecto de tales cantidades el contribuyente practique una deducción establecida por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

### 3. Deducciones por donativos y otras aportaciones.

3\. Deducciones por donativos y otras aportaciones.

Los contribuyentes podrán aplicar, en este concepto:

a) Las deducciones previstas en la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo.

b) El 10 por ciento de las cantidades donadas a las fundaciones legalmente reconocidas que rindan cuentas al órgano del protectorado correspondiente, así como a las asociaciones declaradas de utilidad pública, no comprendidas en el párrafo anterior.

c) El 20 por ciento de las cuotas de afiliación y las aportaciones a Partidos Políticos, Federaciones, Coaliciones o Agrupaciones de Electores. La base máxima de esta deducción será de 600 euros anuales y estará constituida por las cuotas de afiliación y aportaciones previstas en la letra a) del apartado Dos del artículo 2 de la Ley Orgánica 8/2007, de 4 de julio, sobre financiación de los partidos políticos.

### 6. Deducción por alquiler de la vivienda habitual.

El importe de esta deducción entra en el art. 67.1.a) sin reducción, junto con el art. 68.1: por eso `StateNetTaxLiability` la recibe agregada con él.

6\. Deducción por alquiler de la vivienda habitual.

Los contribuyentes cuya base imponible sea inferior a 33.007,20 euros anuales podrán deducirse el 10 por ciento de las cantidades satisfechas en el período impositivo por el alquiler de su vivienda habitual.

La base máxima de esta deducción será de:

a) cuando la base imponible sea igual o inferior a 23.007,20 euros anuales: 11.630 euros anuales,

b) cuando la base imponible esté comprendida entre 23.007,20 y 33.007,20 euros anuales: 11.630 euros menos el resultado de multiplicar 1,163 por la diferencia entre la base imponible y 23.007,20 euros anuales.

Para la aplicación de la deducción será necesario que, durante al menos la mitad del periodo impositivo, ni el contribuyente ni ninguno de los miembros de su unidad familiar sean titulares, de manera individual o conjuntamente, de la totalidad del pleno dominio o de un derecho real de uso o disfrute constituido sobre otra vivienda distante a menos de cincuenta kilómetros de la vivienda arrendada, salvo que exista una resolución administrativa o judicial que les impida su uso como residencia.


### Artículo 69. Límites de determinadas deducciones.

1\. La base de las deducciones a que se refieren los apartados 3 y 5 del artículo 68 de esta Ley, no podrá exceder para cada una de ellas del 10 por ciento de la base liquidable del contribuyente.

2\. Los límites de la deducción a que se refiere el apartado 2 del artículo 68 de esta Ley serán los que establezca la normativa del Impuesto sobre Sociedades para los incentivos y estímulos a la inversión empresarial. Dichos límites se aplicarán sobre la cuota que resulte de minorar la suma de las cuotas íntegras, estatal y autonómica, en el importe total de las deducciones por inversión en empresas de nueva o reciente creación, prevista en el artículo 68.1 de la misma, y por actuaciones para la protección y difusión del Patrimonio Histórico Español y de las ciudades, conjuntos y bienes declarados Patrimonio Mundial, prevista en el artículo 68.5 de esta Ley.


### Artículo 70. Comprobación de la situación patrimonial.

1\. La aplicación de la deducción por inversión en empresas de nueva o reciente creación, requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el período de la imposición exceda del valor que arrojase su comprobación al comienzo del mismo al menos en la cuantía de la inversión realizada.

2\. A estos efectos, no se computarán los incrementos o disminuciones de valor experimentados durante el período impositivo por los elementos patrimoniales que al final del mismo sigan formando parte del patrimonio del contribuyente.

### Disposición adicional quincuagésima. Deducción por obras de mejora de la eficiencia energética de viviendas.

Los apartados 1 a 5 regulan los requisitos, la base y las cuantías de las tres deducciones (20, 40 y 60 por ciento, con bases máximas de 5.000, 7.500 y 5.000 euros y un límite acumulado de 15.000 euros). Este módulo no las cuantifica: recibe el importe como entrada y modela solo el apartado 6, que es el que resuelve **de dónde** se resta ese importe.

6\. El importe de estas deducciones se restará de la cuota íntegra estatal después de las deducciones previstas en los apartados 1, 2, 3, 4, 5 y 6 del artículo 68 de esta ley.


Los apartados 1 a 4 regulan los requisitos, las bases máximas (20.000 euros por vehículo y 4.000 euros anuales por punto de recarga) y el porcentaje (15 por ciento). Este módulo no las cuantifica: recibe el importe como entrada y modela solo el apartado 5, que fija el orden de imputación.

### Disposición adicional quincuagésima octava. Deducción por la adquisición de vehículos eléctricos "enchufables" y de pila de combustible y puntos de recarga.

5\. El importe de estas deducciones se restará de la cuota íntegra estatal después de las deducciones previstas en los apartados 1, 2, 3, 4, 5 y 6 del artículo 68 de esta ley.


### Disposición transitoria decimoctava. Deducción por inversión en vivienda habitual.

1\. Podrán aplicar la deducción por inversión en vivienda habitual en los términos previstos en el apartado 2 de esta disposición:

a) Los contribuyentes que hubieran adquirido su vivienda habitual con anterioridad a 1 de enero de 2013 o satisfecho cantidades con anterioridad a dicha fecha para la construcción de la misma.

b) Los contribuyentes que hubieran satisfecho cantidades con anterioridad a 1 de enero de 2013 por obras de rehabilitación o ampliación de la vivienda habitual, siempre que las citadas obras estén terminadas antes de 1 de enero de 2017.

c) Los contribuyentes que hubieran satisfecho cantidades para la realización de obras e instalaciones de adecuación de la vivienda habitual de las personas con discapacidad con anterioridad a 1 de enero de 2013 siempre y cuando las citadas obras o instalaciones estén concluidas antes de 1 de enero de 2017.

En todo caso, resultará necesario que el contribuyente hubiera practicado la deducción por inversión en vivienda habitual en relación con las cantidades satisfechas para la adquisición o construcción de dicha vivienda en un período impositivo devengado con anterioridad a 1 de enero de 2013, salvo que hubiera resultado de aplicación lo dispuesto en el artículo 68.1.2.ª de esta Ley en su redacción vigente a 31 de diciembre de 2012.

2\. La deducción por inversión en vivienda habitual se aplicará conforme a lo dispuesto en los artículos 67.1, 68.1, 70.1, 77.1, y 78 de la Ley del Impuesto, en su redacción en vigor a 31 de diciembre de 2012, sin perjuicio de los porcentajes de deducción que conforme a lo dispuesto en la Ley 22/2009 hayan sido aprobados por la Comunidad Autónoma.

3\. Los contribuyentes que por aplicación de lo establecido en esta disposición ejerciten el derecho a la deducción estarán obligados, en todo caso, a presentar declaración por este Impuesto y el importe de la deducción así calculada minorará el importe de la suma de la cuota íntegra estatal y autonómica del Impuesto a los efectos previstos en el apartado 2 del artículo 69 de esta Ley.

4\. Los contribuyentes que con anterioridad a 1 de enero de 2013 hubieran depositado cantidades en cuentas vivienda destinadas a la primera adquisición o rehabilitación de la vivienda habitual, siempre que en dicha fecha no hubiera transcurrido el plazo de cuatro años desde la apertura de la cuenta, podrán sumar a la cuota líquida estatal y a la cuota líquida autonómica devengadas en el ejercicio 2012 las deducciones practicadas hasta el ejercicio 2011, sin intereses de demora.

## 1. `StartupInvestmentDeduction` — art. 68.1.1.º y art. 70

Los números 2.º, 3.º y 5.º del art. 68.1 describen hechos de la entidad y de la participación (forma social, límite de fondos propios, límite del 40 por ciento del capital, plazo de tenencia, certificación de la entidad). Son condiciones de la realidad, no cuantías: entran como un único hecho acreditado. El art. 70.2 no añade un cálculo propio, sino una depuración previa del valor del patrimonio que el *scope* recibe ya practicada.

```catala-metadata
declaration scope StartupInvestmentDeduction:
  # Art. 68.1.1.º: «las cantidades satisfechas en el período de que se trate por
  # la suscripción de acciones o participaciones en empresas de nueva o reciente
  # creación».
  input subscription_amounts_paid content money
  # Art. 68.1.1.º, párrafo tercero: cantidades respecto de las que el
  # contribuyente practica una deducción establecida por la Comunidad Autónoma.
  input amounts_with_regional_deduction content money
  # Arts. 68.1.2.º, 68.1.3.º y 68.1.5.º: requisitos de la entidad, de la
  # participación y certificación expedida por la entidad.
  input entity_and_holding_requirements_met content boolean
  # Art. 70.1, con la depuración del art. 70.2 ya aplicada por quien llama.
  input patrimony_at_period_start content money
  input patrimony_at_period_end content money
  internal maximum_deduction_base content money
  internal deduction_base_without_limit content money
  internal patrimony_increase content money
  internal patrimony_increase_insufficient content boolean
  output startup_investment_deduction_base content money
  output startup_investment_deduction content money
```

```catala
scope StartupInvestmentDeduction:
  # Art. 68.1.1.º, párrafo segundo: «La base máxima de deducción será de 100.000
  # euros anuales».
  definition maximum_deduction_base equals $100,000

  # Art. 68.1.1.º, párrafo tercero: las cantidades respecto de las que se
  # practica una deducción autonómica no forman parte de la base de deducción.
  definition deduction_base_without_limit equals
    subscription_amounts_paid - amounts_with_regional_deduction

  # Art. 68.1.1.º, párrafo segundo: la base está formada por el valor de
  # adquisición de las acciones o participaciones suscritas, sin superar el
  # máximo anual.
  definition startup_investment_deduction_base equals
    Money.min of deduction_base_without_limit, maximum_deduction_base

  # Art. 70.1 y 70.2: incremento del importe comprobado del patrimonio entre el
  # comienzo y el final del período, sin computar las variaciones de valor de
  # los elementos que al final siguen formando parte del patrimonio.
  definition patrimony_increase equals
    patrimony_at_period_end - patrimony_at_period_start

  # Art. 70.1: el incremento ha de exceder el valor inicial «al menos en la
  # cuantía de la inversión realizada», es decir, ha de alcanzarla.
  definition patrimony_increase_insufficient equals
    patrimony_increase < subscription_amounts_paid

  # Art. 68.1.1.º: «podrán deducirse el 50 por ciento de las cantidades
  # satisfechas en el período de que se trate».
  label startup_investment_deduction_rule_art_68_1
  definition startup_investment_deduction equals
    startup_investment_deduction_base * 50%

  # Art. 68.1.1.º: la deducción se sujeta a «lo dispuesto en los números 2.º y
  # 3.º de este apartado» y, por el número 5.º, a la certificación de la entidad.
  label entity_and_holding_requirements_rule_art_68_1
  exception startup_investment_deduction_rule_art_68_1
  definition startup_investment_deduction
  under condition not entity_and_holding_requirements_met
  consequence equals $0

  # Art. 70.1: «La aplicación de la deducción por inversión en empresas de nueva
  # o reciente creación, requerirá que el importe comprobado del patrimonio [...]
  # exceda del valor que arrojase su comprobación al comienzo del mismo al menos
  # en la cuantía de la inversión realizada».
  label patrimony_increase_rule_art_70_1
  exception entity_and_holding_requirements_rule_art_68_1
  definition startup_investment_deduction
  under condition patrimony_increase_insufficient
  consequence equals $0
```

## 2. `DonationsDeduction` — art. 68.3 y art. 69.1

El art. 68.3 tiene tres letras con tres regímenes distintos. La letra a) remite a las deducciones de la Ley 49/2002, de 23 de diciembre, que no está fijada en `sources/`: entra por la base de deducción y por el tipo efectivo que aporta el llamador, de modo que computa en el límite del art. 69.1 como una base más y se recorta con las demás. La letra c) tiene base máxima propia de 600 euros anuales. El art. 69.1 pone un solo techo del 10 por ciento de la base liquidable sobre la base del apartado 3, es decir sobre la suma de las letras a), b) y c).

```catala-metadata
declaration scope DonationsDeduction:
  # Art. 68.3.a): «Las deducciones previstas en la Ley 49/2002, de 23 de
  # diciembre». La ley del mecenazgo no está en sources/: la letra a) entra por
  # su base de deducción (el importe donado con derecho a esa ley) y por el tipo
  # efectivo que el llamador obtenga de su escala.
  input ley_49_2002_deduction_base content money
  input ley_49_2002_effective_rate content decimal
  # Art. 68.3.b): «las cantidades donadas a las fundaciones legalmente
  # reconocidas que rindan cuentas al órgano del protectorado correspondiente,
  # así como a las asociaciones declaradas de utilidad pública».
  input donations_to_foundations_and_public_utility_associations content money
  # Art. 68.3.c): «las cuotas de afiliación y las aportaciones a Partidos
  # Políticos, Federaciones, Coaliciones o Agrupaciones de Electores».
  input political_party_dues_and_contributions content money
  # Art. 69.1: «la base liquidable del contribuyente» (arts. 50 y 51).
  input general_taxable_base content money
  input savings_taxable_base content money
  internal contributor_taxable_base content money
  internal political_party_contribution_base content money
  internal donations_deduction_base content money
  internal deduction_base_limit content money
  internal base_scale_factor content decimal
  internal foundations_and_associations_deduction content money
  internal political_party_contribution_deduction content money
  output ley_49_2002_deduction content money
  output applied_deduction_base content money
  output donations_deduction content money
```

```catala
scope DonationsDeduction:
  # Art. 69.1: la base liquidable del contribuyente es la suma de la base
  # liquidable general y de la del ahorro (arts. 50 y 51).
  definition contributor_taxable_base equals
    general_taxable_base + savings_taxable_base

  # Art. 68.3.c), párrafo final: «La base máxima de esta deducción será de 600
  # euros anuales y estará constituida por las cuotas de afiliación y
  # aportaciones previstas en la letra a) del apartado Dos del artículo 2 de la
  # Ley Orgánica 8/2007, de 4 de julio».
  definition political_party_contribution_base equals
    Money.min of political_party_dues_and_contributions, $600

  # Base conjunta de las deducciones del apartado 3, que es la que el art. 69.1
  # compara con el 10 por ciento de la base liquidable: las tres letras del art.
  # 68.3, con la base de la letra c) ya acotada por su propio máximo.
  definition donations_deduction_base equals
    ley_49_2002_deduction_base
    + donations_to_foundations_and_public_utility_associations
    + political_party_contribution_base

  # Art. 69.1: «La base de las deducciones a que se refieren los apartados 3 y 5
  # del artículo 68 de esta Ley, no podrá exceder para cada una de ellas del 10
  # por ciento de la base liquidable del contribuyente». «Para cada una de ellas»
  # son los apartados 3 y 5, no las letras del apartado 3: hay un solo techo para
  # el conjunto a) + b) + c).
  # La base liquidable general puede ser negativa (arts. 48.a y 50.3, ADR 003
  # §4.1): el 10 % de una base negativa no habilita deducción alguna, así que el
  # techo se acota en cero (hallazgo del fuzzing en el cierre de la Oleada 1).
  definition deduction_base_limit equals
    Money.max of $0, (contributor_taxable_base * 10%)

  definition applied_deduction_base equals
    Money.min of donations_deduction_base, deduction_base_limit

  # Art. 69.1 limita la base, no la cuota. Si el límite recorta la base, cada
  # deducción del apartado 3 se reduce en la misma proporción, porque el texto no
  # privilegia ninguna de sus letras al repartir el exceso.
  definition base_scale_factor equals
    if donations_deduction_base = $0 then 1.0
    else (decimal of applied_deduction_base) / (decimal of donations_deduction_base)

  # Art. 68.3.a): la deducción es el tipo efectivo de la Ley 49/2002 aplicado al
  # importe donado con derecho a ella. El porcentaje y el prorrateo del art. 69.1
  # se multiplican en `decimal` y el resultado se convierte a `money` una sola vez
  # (ADR 003 §3.c.1 y §3.c.3): encadenar dos productos sobre `money` redondearía
  # dos veces.
  definition ley_49_2002_deduction equals
    ley_49_2002_deduction_base
    * (ley_49_2002_effective_rate * base_scale_factor)

  # Art. 68.3.b): «El 10 por ciento de las cantidades donadas». Un solo redondeo:
  # el porcentaje y el prorrateo se multiplican antes, en `decimal`.
  definition foundations_and_associations_deduction equals
    donations_to_foundations_and_public_utility_associations * (10% * base_scale_factor)

  # Art. 68.3.c): «El 20 por ciento de las cuotas de afiliación y las
  # aportaciones». Idem: un solo redondeo.
  definition political_party_contribution_deduction equals
    political_party_contribution_base * (20% * base_scale_factor)

  # Art. 68.3: «Los contribuyentes podrán aplicar, en este concepto: a) [...]
  # b) [...] c) [...]».
  definition donations_deduction equals
    ley_49_2002_deduction
    + foundations_and_associations_deduction
    + political_party_contribution_deduction
```

## 3. `PrimaryResidenceTransitionalDeduction` — disposición transitoria 18.ª

La DT 18.ª no fija el porcentaje ni la base máxima: remite al art. 68.1 «en su redacción en vigor a 31 de diciembre de 2012», redacción que no está en `sources/`. Por eso el tipo y la base máxima anual entran como entradas; ver la nota de modelado 3. El apartado 2 también remite al art. 70.1 en esa misma redacción de 2012, que tampoco está en `sources/`: la comprobación patrimonial entra por tres datos opcionales del llamador y su límite se modela con la lectura del Manual Práctico de la AEAT (cap. 16), fijada en el ADR 085; ver la nota de modelado 10.

```catala-metadata
declaration scope PrimaryResidenceTransitionalDeduction:
  # DT 18.ª.1.a): vivienda habitual adquirida antes de 1-1-2013, o cantidades
  # satisfechas antes de esa fecha para su construcción.
  input housing_acquired_or_construction_amounts_paid_before_2013 content boolean
  # DT 18.ª.1.b): cantidades satisfechas antes de 1-1-2013 por obras de
  # rehabilitación o ampliación, terminadas antes de 1-1-2017.
  input rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 content boolean
  # DT 18.ª.1.c): cantidades satisfechas antes de 1-1-2013 por obras e
  # instalaciones de adecuación para personas con discapacidad, concluidas antes
  # de 1-1-2017.
  input disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 content boolean
  # DT 18.ª.1, párrafo final, primera parte: deducción practicada en un período
  # devengado con anterioridad a 1-1-2013.
  input deduction_practiced_before_2013 content boolean
  # DT 18.ª.1, párrafo final, salvedad: «salvo que hubiera resultado de
  # aplicación lo dispuesto en el artículo 68.1.2.ª [...] en su redacción
  # vigente a 31 de diciembre de 2012».
  input article_68_1_2_2012_wording_applied content boolean
  # DT 18.ª.2: cantidades satisfechas en el período de que se trate.
  input amounts_paid_in_the_period content money
  # DT 18.ª.2: porcentaje del art. 68.1 en su redacción a 31-12-2012, sin
  # perjuicio de los porcentajes aprobados por la Comunidad Autónoma.
  input transitional_housing_deduction_rate content decimal
  # DT 18.ª.2: base máxima anual del art. 68.1 en su redacción a 31-12-2012.
  input maximum_annual_deduction_base content money
  # DT 18.ª.2, que remite al art. 70.1 en su redacción en vigor a 31-12-2012
  # (ADR 085): patrimonio comprobado al comienzo del período, con la depuración
  # del art. 70.2 ya aplicada por quien llama. `Absent` cuando el llamador no
  # aporta el dato: la base no se limita y el llamador lo avisa, nunca en silencio.
  input patrimony_at_period_start content optional of money
  # Ibídem: patrimonio comprobado al finalizar el período, ya depurado.
  input patrimony_at_period_end content optional of money
  # DT 18.ª.2 / art. 70.1 (redacción a 31-12-2012): intereses y demás gastos de
  # financiación satisfechos en el período. No computan en la comprobación
  # patrimonial, pero se adicionan a la base cuando esta queda limitada
  # (Manual AEAT cap. 16, ejemplo de A.G.E.).
  input interest_and_financing_expenses content optional of money
  internal any_transitional_route_available content boolean
  internal transitional_regime_requirements_met content boolean
  internal transitional_regime_requirements_not_met content boolean
  internal base_before_patrimonial_check content money
  internal patrimonial_data_available content boolean
  internal patrimony_increase content money
  internal patrimonial_limited_base content money
  internal patrimonial_limit_binds content boolean
  output primary_residence_transitional_deduction_base content money
  output primary_residence_transitional_deduction content money
```

```catala
scope PrimaryResidenceTransitionalDeduction:
  # DT 18.ª.1.a), b) y c): los tres supuestos de acceso son alternativos.
  definition any_transitional_route_available equals
    housing_acquired_or_construction_amounts_paid_before_2013
    or rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017
    or disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017

  # DT 18.ª.1, párrafo final: «En todo caso, resultará necesario que el
  # contribuyente hubiera practicado la deducción por inversión en vivienda
  # habitual [...] en un período impositivo devengado con anterioridad a 1 de
  # enero de 2013, salvo que hubiera resultado de aplicación lo dispuesto en el
  # artículo 68.1.2.ª de esta Ley en su redacción vigente a 31 de diciembre de
  # 2012».
  definition transitional_regime_requirements_met equals
    deduction_practiced_before_2013 or article_68_1_2_2012_wording_applied

  definition transitional_regime_requirements_not_met equals
    not transitional_regime_requirements_met

  # DT 18.ª.2: base de la deducción antes de la comprobación patrimonial,
  # limitada a la base máxima anual.
  definition base_before_patrimonial_check equals
    Money.min of amounts_paid_in_the_period, maximum_annual_deduction_base

  # DT 18.ª.2 remite al art. 70.1 en su redacción en vigor a 31-12-2012 (ADR 085),
  # redacción que no está en sources/: la comprobación patrimonial solo se aplica
  # cuando el llamador aporta los tres datos. Con cualquiera de ellos ausente la
  # base no cambia respecto a sin comprobación y el llamador lo avisa por su
  # mecanismo de avisos, nunca en silencio.
  definition patrimonial_data_available equals
    match patrimony_at_period_start with pattern
    -- Absent: false
    -- Present content start:
      match patrimony_at_period_end with pattern
      -- Absent: false
      -- Present content end:
        match interest_and_financing_expenses with pattern
        -- Absent: false
        -- Present content interest: true

  # Art. 70.1 (redacción a 31-12-2012) con la depuración del art. 70.2 ya aplicada
  # por quien llama: aumento del patrimonio comprobado entre el comienzo y el
  # final del período. Conserva el signo (ADR 003 §4.1): si el patrimonio
  # disminuye, el aumento es negativo.
  definition patrimony_increase equals
    match patrimony_at_period_start with pattern
    -- Absent: $0
    -- Present content start:
      match patrimony_at_period_end with pattern
      -- Absent: $0
      -- Present content end: end - start

  # Manual Práctico de Renta 2025, cap. 16, «Comprobación de la situación
  # patrimonial» (ejemplo de A.G.E.): cuando el aumento del patrimonio es inferior
  # a la cantidad invertida sin computar los intereses, «solo se podrá efectuar la
  # deducción [...] sobre la cuantía en que haya aumentado el patrimonio del
  # contribuyente, incrementada en los intereses y demás gastos de financiación
  # satisfechos». Si el patrimonio disminuye no hay cuantía «en que haya aumentado»: el
  # aumento se acota en $0 y los intereses, ajenos a la comprobación, se conservan (ADR 085).
  definition patrimonial_limited_base equals
    match interest_and_financing_expenses with pattern
    -- Absent: $0
    -- Present content interest:
      (Money.max of $0, patrimony_increase) + (Money.max of $0, interest)

  # DT 18.ª.2: base de la deducción, limitada a la base máxima anual. El tope de
  # la base máxima anual y el límite patrimonial se componen con Money.min, que
  # es conmutativo: el orden de ambos topes no altera el resultado (ADR 085).
  label primary_residence_transitional_deduction_base_rule_dt_18_2
  definition primary_residence_transitional_deduction_base equals
    base_before_patrimonial_check

  # DT 18.ª.2, remisión al art. 70.1 en su redacción a 31-12-2012 (ADR 085): el
  # límite patrimonial solo recorta la base cuando es estrictamente inferior a
  # ella; nunca la eleva.
  definition patrimonial_limit_binds equals
    patrimonial_data_available
    and patrimonial_limited_base < base_before_patrimonial_check

  label patrimonial_check_rule_art_70_1_2012_wording
  exception primary_residence_transitional_deduction_base_rule_dt_18_2
  definition primary_residence_transitional_deduction_base
  under condition patrimonial_limit_binds
  consequence equals patrimonial_limited_base

  # DT 18.ª.2: «La deducción por inversión en vivienda habitual se aplicará
  # conforme a lo dispuesto en los artículos 67.1, 68.1, 70.1, 77.1, y 78 de la
  # Ley del Impuesto, en su redacción en vigor a 31 de diciembre de 2012».
  label primary_residence_transitional_deduction_rule_dt_18_2
  definition primary_residence_transitional_deduction equals
    primary_residence_transitional_deduction_base * transitional_housing_deduction_rate

  # DT 18.ª.1: solo acceden al régimen transitorio los contribuyentes de las
  # letras a), b) y c).
  label transitional_route_rule_dt_18_1
  exception primary_residence_transitional_deduction_rule_dt_18_2
  definition primary_residence_transitional_deduction
  under condition not any_transitional_route_available
  consequence equals $0

  # DT 18.ª.1, párrafo final: el requisito de haber practicado la deducción antes
  # de 2013 se exige «en todo caso».
  label requirement_practiced_before_2013_rule_dt_18_1
  exception transitional_route_rule_dt_18_1
  definition primary_residence_transitional_deduction
  under condition transitional_regime_requirements_not_met
  consequence equals $0
```

## 4. `StateNetTaxLiability` — art. 67 y orden de imputación de la DA 50.ª.6 y la DA 58.ª.5

La cuota íntegra estatal es la del art. 62 (`State_gross_tax`, ticket W1-15) y entra como entrada. El art. 67.1 separa las deducciones que minora al 100 por ciento (apartados 1 y 6 del art. 68) de las que minora al 50 por ciento (apartados 2, 3, 4 y 5). La DA 50.ª.6 y la DA 58.ª.5, idénticas, sitúan sus importes **después** de todas las del art. 68, y sin reducción.

```catala-metadata
declaration scope StateNetTaxLiability:
  # Art. 62-66: cuota íntegra estatal (módulo State_gross_tax, ticket W1-15).
  input state_gross_tax content money
  # Art. 67.1.a): deducciones de los apartados 1 y 6 del art. 68.
  input article_68_1_and_68_6_deductions content money
  # Art. 67.1.b): «el importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68».
  input article_68_2_to_68_5_deductions content money
  # DA 50.ª: deducción por obras de mejora de la eficiencia energética.
  input energy_efficiency_housing_deduction content money
  # DA 58.ª: deducción por vehículos eléctricos y puntos de recarga.
  input electric_vehicle_and_charging_point_deduction content money
  internal half_of_article_68_2_to_68_5_deductions content money
  internal article_67_deduction_sum content money
  internal state_net_tax_liability_before_floor content money
  internal additional_state_deductions content money
  output state_net_tax_liability content money
  output state_net_tax_liability_after_additional_state_deductions content money
```

```catala
scope StateNetTaxLiability:
  # Art. 67.1.b): «El 50 por ciento del importe total de las deducciones».
  # Wave Gate 2A: el agregado es una entrada de fuera de dominio y se acota en `$0` antes de
  # aplicar el porcentaje, igual que en la capa autonómica (W2-GA-15) y en W2-M-18: una deducción
  # negativa no puede aumentar la cuota líquida estatal (ADR 003 §4.1).
  definition half_of_article_68_2_to_68_5_deductions equals
    Money.max of $0, (article_68_2_to_68_5_deductions * 50%)

  # Art. 67.1: «la suma de: a) [...] b) [...]».
  # Cada sumando se acota en `$0` por separado: el de los apartados 1 y 6 del art. 68 también llega
  # de fuera de dominio (ADR 003 §4.1, Wave Gate 2A).
  definition article_67_deduction_sum equals
    (Money.max of $0, article_68_1_and_68_6_deductions)
    + half_of_article_68_2_to_68_5_deductions

  definition state_net_tax_liability_before_floor equals
    state_gross_tax - article_67_deduction_sum

  # Art. 67.1: «La cuota líquida estatal del Impuesto será el resultado de
  # disminuir la cuota íntegra estatal en la suma de: [...]».
  label state_net_tax_liability_rule_art_67_1
  definition state_net_tax_liability equals
    state_net_tax_liability_before_floor

  # Art. 67.2: «El resultado de las operaciones a que se refiere el apartado
  # anterior no podrá ser negativo».
  label non_negative_rule_art_67_2
  exception state_net_tax_liability_rule_art_67_1
  definition state_net_tax_liability
  under condition state_net_tax_liability_before_floor < $0
  consequence equals $0

  # DA 50.ª.6 y DA 58.ª.5: «El importe de estas deducciones se restará de la
  # cuota íntegra estatal después de las deducciones previstas en los apartados
  # 1, 2, 3, 4, 5 y 6 del artículo 68 de esta ley».
  # Los dos sumandos se acotan en `$0` por separado, porque los dos llegan de fuera de dominio y
  # una deducción en cuota nunca es negativa (ADR 003 §4.1). Sin el acotado, un sumando negativo
  # minoraría al otro y el resultado —negativo— elevaría la cuota líquida estatal.
  definition additional_state_deductions equals
    (Money.max of $0, energy_efficiency_housing_deduction)
    + (Money.max of $0, electric_vehicle_and_charging_point_deduction)

  # Decisión del Integrador (Wave Gate 2): la DA 50.ª.6 y la DA 58.ª.5 restan sus
  # deducciones de la cuota íntegra estatal, así que forman parte de la cuota líquida
  # estatal del art. 67 y no pueden generar devolución: ninguna norma las hace
  # reembolsables (a diferencia de los arts. 81 y 81 bis). Se aplica el mismo suelo
  # en cero que el art. 67.2.
  definition state_net_tax_liability_after_additional_state_deductions equals
    Money.max of $0, (state_net_tax_liability - additional_state_deductions)
```

## 5. Notas de modelado

1. **Art. 67.1.a) y b) — reparto del 100 / 50 por ciento.** El reparto no depende de la naturaleza de cada deducción sino de la numeración del art. 68, y por eso el *scope* recibe dos agregados: el de los apartados 1 y 6 (que minora la cuota íntegra estatal en su integridad) y el de los apartados 2, 3, 4 y 5 (del que minora la mitad). Separar las deducciones de este módulo en esos dos agregados es tarea de quien integra el Modelo 100, no de este *scope*: la deducción por inversión en empresas de nueva o reciente creación (`StartupInvestmentDeduction`) y la deducción por alquiler de la vivienda habitual (art. 68.6) van al primero; la de donativos (`DonationsDeduction`) va al segundo, y por eso solo minora la cuota líquida estatal en la mitad de su importe. La deducción de la DT 18.ª no es del art. 68 —la DT 18.ª.3 dice que su importe «minorará el importe de la suma de la cuota íntegra estatal y autonómica del Impuesto a los efectos previstos en el apartado 2 del artículo 69», regla de coordinación con el límite de las deducciones empresariales— y por eso no entra en ninguno de los dos agregados del art. 67.1.
2. **Art. 67.2 — suelo en cero.** El apartado 2 se modela como excepción del apartado 1 con `label` y `exception`, no como condición negativa de la regla base: es una regla legal autónoma, con su propio apartado y su propio supuesto de hecho. El suelo se aplica al resultado del apartado 1 y no al resultado de restar después los importes de la DA 50.ª y de la DA 58.ª, porque el art. 67.2 se refiere literalmente a «las operaciones a que se refiere el apartado anterior». La DA 50.ª.6 y la DA 58.ª.5 no fijan suelo propio, pero restan de la cuota íntegra estatal y no son deducciones reembolsables: el Integrador (Wave Gate 2) aplica a `state_net_tax_liability_after_additional_state_deductions` el mismo suelo en cero.
3. **DT 18.ª.2 — tipo y base máxima como entradas.** La disposición remite a los arts. 67.1, 68.1, 70.1, 77.1 y 78 «en su redacción en vigor a 31 de diciembre de 2012», y esa redacción no está entre las fuentes fijadas de `sources/` (que solo contiene la redacción vigente y la instantánea de 2026 de los preceptos reformados en 2027). `AGENTS.md` §1.1 prohíbe incorporar texto legal que no esté en `sources/`, así que el porcentaje y la base máxima anual entran como `input`. El umbral `$9,040.00` que anota el backlog de la Oleada 1 para este ticket es precisamente la base máxima del art. 68.1 en su redacción de 2012: el *scope* lo aplica cuando se le pasa ese valor, y el test de frontera lo hace explícito.
4. **Art. 68.3.a) — base de deducción y tipo efectivo como entradas (la Ley 49/2002 no está en `sources/`).** La letra a) no cuantifica nada: remite a las deducciones de la Ley 49/2002, de 23 de diciembre, que no está en `sources/`, de modo que su escala —los porcentajes por tramos y las bases máximas de cada modalidad de donativo— no se puede reproducir aquí. La letra a) entra por dos datos del llamador: `ley_49_2002_deduction_base`, el importe donado con derecho a esa ley, y `ley_49_2002_effective_rate`, el tipo efectivo que su escala arroje para ese importe. Con esa pareja la letra a) es una base del art. 68.3 como las otras dos y el techo del 10 por ciento la alcanza igual: si entrara solo su cuota, como en la redacción anterior de este *scope*, quedaría fuera del límite del art. 69.1 y el contribuyente podría sumar el 10 por ciento de la base liquidable dos veces, una por la letra a) y otra por las letras b) y c). El umbral `$250.00` que el backlog anota para esa ley es el primer tramo de su escala y no se modela aquí. Ver duda abierta 1 del informe.
5. **Art. 69.1 — el límite recae sobre la base, no sobre la cuota, y es uno solo.** El texto limita «La base de las deducciones», no su importe, y usa el plural «para cada una de ellas» para los apartados 3 y 5: el límite es propio de cada apartado, no conjunto de los dos. Dentro del apartado 3 hay un único techo, porque «para cada una de ellas» se refiere a los apartados y no a las letras: la base que se compara con el 10 por ciento de la base liquidable es la suma de a) + b) + c), y por eso la letra a) computa en `donations_deduction_base` y no se suma después. Cuando el techo recorta esa base, el importe de cada letra se reduce en la misma proporción (`base_scale_factor`), porque el texto no dice cómo repartir el exceso entre letras con tipos distintos (el de la Ley 49/2002, el 10 y el 20 por ciento). Es la única lectura que respeta a la vez el límite y la proporcionalidad de cada letra, y no privilegia ninguna.
6. **Art. 70.2 — depuración previa.** «no se computarán los incrementos o disminuciones de valor experimentados durante el período impositivo por los elementos patrimoniales que al final del mismo sigan formando parte del patrimonio del contribuyente» es una instrucción de valoración del patrimonio, no un cálculo que pueda hacerse aquí sin el detalle de los elementos patrimoniales. `patrimony_at_period_start` y `patrimony_at_period_end` llegan ya depurados.
7. **DA 50.ª y DA 58.ª — solo el orden de imputación.** Los requisitos y las cuantías de esas dos deducciones (porcentajes del 20, 40 y 60 por ciento, bases máximas de 5.000, 7.500, 15.000, 20.000 y 4.000 euros, y remisiones a la normativa de ayudas públicas a la movilidad eléctrica, que no está en `sources/`) quedan fuera del alcance acotado de este ticket. Lo que sí se modela es su apartado 6 y su apartado 5, porque fijan el lugar de la resta respecto de las deducciones del art. 68, que es materia del art. 67.
8. **Art. 68.6 — sin cuantificar.** La deducción por alquiler de la vivienda habitual se cita porque el art. 67.1.a) la agrupa con el art. 68.1, pero su cuantía entra en el agregado `article_68_1_and_68_6_deductions`. Cuantificarla exigiría modelar la escala de la base máxima de su párrafo segundo, que no es objeto de este ticket.
9. **Art. 68.3, letras a), b) y c) — un solo redondeo por letra (ADR 003 §3.c.3).** El importe de cada letra es el producto de una base por un porcentaje de la ley y por el prorrateo del art. 69.1, y el texto describe una sola magnitud: encadenar dos productos sobre `money` redondearía dos veces y desplazaría el céntimo. Por eso los dos factores decimales se multiplican primero y la base —el único `money` legal de la cadena— se multiplica por su producto, de modo que hay una sola conversión a céntimos. El test `Test_Donations_Single_Rounding_On_Cents` fija el caso en que la expresión anterior, `(base * 10%) * base_scale_factor`, daba un céntimo más.
10. **DT 18.ª.2 — comprobación patrimonial del art. 70.1 en su redacción a 31-12-2012 (ADR 085).** El apartado 2 remite al art. 70.1 «en su redacción en vigor a 31 de diciembre de 2012», que no está en `sources/` (el art. 70 fijado regula hoy la deducción por inversión en empresas de nueva o reciente creación). Como en la nota 3, el texto no se transcribe ni se inventa: entran tres datos opcionales del llamador —`patrimony_at_period_start` y `patrimony_at_period_end`, ya depurados por el art. 70.2, e `interest_and_financing_expenses`— y el límite se modela con la lectura administrativa que publica el Manual Práctico de Renta 2025, cap. 16: si el aumento del patrimonio es inferior a la inversión sin computar los intereses, la base se limita al aumento incrementado en los intereses y demás gastos de financiación (ejemplo de A.G.E.: 9.000 € satisfechos, 1.000 € de intereses, aumento de 5.300 € → base de 6.300 €). La comprobación solo se aplica cuando los tres datos están presentes; con cualquiera ausente la base no cambia y el llamador lo avisa por su mecanismo de avisos. El límite se modela como `exception` de la base con `label` propio (`AGENTS.md` §1.2) y solo recorta cuando es estrictamente inferior: nunca eleva la base. El suelo en `$0` ante una disminución del patrimonio es el de toda base de deducción (ADR 003 §4.1); la lectura alternativa —suelo del aumento en `$0` antes de sumar los intereses— queda registrada como duda abierta en el ADR 085, porque ningún ejemplo oficial la distingue.
