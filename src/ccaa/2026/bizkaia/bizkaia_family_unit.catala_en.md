> Module Bizkaia_family_unit
> Using Fiscal_types

# W2-BI-14 — Unidad familiar, tributación conjunta y reducción por tributación conjunta (arts. 73, 98 y 99)

Texto literal copiado sin modificar de `sources/ccaa/2026/bizkaia/NF-13-2013.md` (`CCAA_BIZKAIA`;
texto derivado del PDF oficial `sources/ccaa/2026/bizkaia/NF-13-2013_consolidada_2026-01-01.pdf`,
SHA-256 `2b7cc6bf5473…`, consolidado a 2026-01-01 y fijado en `sources/MANIFEST.json` con
`source_kind: foral_official_pdf`, ADR 008). Se copian el art. 73 en las líneas 2153-2156, el
art. 98 en las líneas 2912-2944 y el art. 99 en las líneas 2946-2986. `sources/README.md` no
registra para esta norma redacción con efectos 1 de enero de 2027, así que lo transcrito es lo
vigente en el período impositivo de 2026.

Se modelan dos *scope*. `BizkaiaFamilyUnitReduction` resuelve, por un lado, la cuantía de la
reducción por tributación conjunta del art. 73 y, por otro, si la situación que entrega el llamador
acredita la pertenencia a una sola unidad familiar (arts. 98.1 y 98.2), con el umbral de 235 euros
al mes por descendiente que la letra D del apartado 1 usa para tener por acreditado el mantenimiento
económico exclusivo en la custodia exclusiva. `BizkaiaJointFilingLimits` resuelve, con las letras d)
y e) del art. 99.2, qué límites de la declaración individual se aplican en idéntica cuantía en la
tributación conjunta y cuáles se duplican, y con qué cifra.

Los apartados del art. 98 y del art. 99 que no producen un cálculo propio se citan literalmente y se
explican en las decisiones de modelado del final: la composición de la unidad familiar, la
representación del apartado 4 y la solidaridad del apartado 5 son hechos y reglas de imputación y
de responsabilidad, no cuantías.

## Artículo 73 — reducción por tributación conjunta

Artículo 73. Reducción por tributación conjunta.

En los supuestos en que, de conformidad con lo dispuesto en el artículo 98 de esta Norma Foral se opte por la tributación conjunta, la base imponible general se reducirá en el importe de 4.896 euros anuales por declaración.

De este artículo se usa la cuantía única por declaración: 4.896 euros anuales cuando se opta por la
tributación conjunta. El precepto no la condiciona al número de miembros de la unidad familiar ni a
ninguna otra magnitud, y la opción por la tributación conjunta es un dato del llamador (art. 98 y
apartado 2 del art. 99).

## Artículo 98 — modalidades de la unidad familiar

Artículo 98. Modalidades de la unidad familiar.

1. Constituyen unidad familiar:

A) Aquella formada por los cónyuges no separados legalmente, así como los miembros de la pareja de hecho y, si los hubiere:

a) Los hijos e hijas menores, con excepción de los que, con el consentimiento de las personas progenitoras o adoptantes, vivan independientes de éstas.

b) Los hijos e hijas mayores de edad que, en el marco de lo dispuesto en el Título XI del Código Civil, estén sujetos a curatela con facultades de representación, siempre y cuando esta sea ejercida por las personas progenitoras o adoptantes.

c) Los menores vinculados a la persona contribuyente por razón de acogimiento permanente o guarda con fines de adopción formalizados ante la Entidad Pública con competencia en materia de protección de menores.

B) Aquella en la que solamente exista una persona progenitora, adoptante o acogedora, junto con las personas a que se refieren las letras a), b) y c) de la letra A) anterior.

C) Aquella formada por la persona o personas contribuyentes junto con las personas a que se refieren las letras a), b) y c) de la letra A) anterior cuya custodia le haya sido atribuida por razón de violencia doméstica o de género o cuya patria potestad exclusiva le haya sido atribuida, acreditadas ambas circunstancias en los términos que reglamentariamente se establezcan. A estos efectos, no se tendrá en cuenta la dependencia económica a que se refiere la letra D) siguiente de las personas cuya custodia o patria potestad exclusiva le haya sido atribuida.

D) Asimismo, en los casos de separación legal o cuando no existiera vínculo matrimonial o pareja de hecho, así como en los casos de existencia de resolución judicial al efecto, será unidad familiar la formada por la persona progenitora o la persona adoptante o acogedora y todas las personas que, dependiendo económicamente de forma exclusiva de él o ella, reúnan los requisitos a que se refieren las letras a), b) y c) de la letra A) anterior.

Se presumirá, salvo prueba en contrario, que ambos progenitores o progenitoras o personas adoptantes o acogedoras contribuyen al mantenimiento económico de los hijos e hijas, acogidos o acogidas.

No obstante lo previsto en el párrafo anterior, en los supuestos de custodia exclusiva se entenderá en todo caso que hay mantenimiento económico exclusivo de una sola persona progenitora, adoptante o acogedora cuando el importe de las anualidades por alimentos que perciba a favor de las personas descendientes comunes, adoptadas o acogidas que conformen la unidad familiar sea igual o inferior a 235 euros al mes por cada una de ellas. Esta cantidad podrá ser actualizada reglamentariamente.

Adicionalmente, a los efectos previstos en el párrafo anterior, la realidad y efectividad del mantenimiento económico exclusivo de una sola persona progenitora, adoptante o acogedora podrá ser acreditada, preferentemente, con la demanda judicial por impago de alimentos, la declaración jurada del progenitor o progenitora que no participa en el mantenimiento manifestando tal extremo, o la declaración jurada del progenitor o progenitora que no percibe el mantenimiento económico manifestando tal extremo, siempre que, en este último caso, la otra progenitora o progenitor no acredite en ninguna cuantía la deducción del artículo 79 de esta Norma Foral.

Sin perjuicio de lo dispuesto en el párrafo segundo de esta letra, en los supuestos de custodia compartida, se entenderá que hay mantenimiento económico exclusivo de una sola persona progenitora, adoptante o acogedora cuando se produzca el incumplimiento de la obligación de pago de los gastos ordinarios de convivencia por parte de una de las personas progenitoras, adoptantes o acogedoras que deberá ser acreditado mediante la presentación de la pertinente demanda judicial, en los términos que reglamentariamente se determinen.

Reglamentariamente podrán establecerse medios de prueba adicionales que permitan la acreditación del mantenimiento económico exclusivo, así como los medios de prueba que no se consideran válidos para efectuar dicha acreditación.

2. Nadie podrá formar parte de dos unidades familiares al mismo tiempo.

3. La determinación de los miembros de la unidad familiar se realizará atendiendo a la situación existente a 31 de diciembre de cada año.

En el caso de fallecimiento durante el año de algún miembro de la unidad familiar, el restante o restantes miembros de la unidad familiar podrán optar por la tributación conjunta, incluyendo en la declaración las rentas de la persona fallecida y, en su caso, las deducciones previstas en esta Norma Foral, a que dé derecho la persona fallecida que haya formado parte de la unidad familiar, sin que el importe de dichas deducciones se reduzca proporcionalmente hasta dicha fecha. Tampoco será objeto de reducción proporcional el importe de la reducción por tributación conjunta a que se refiere el artículo 73 de esta Norma Foral.

Del apartado 1 se usan las cuatro modalidades —letras A, B, C y D— y, dentro de la letra D, el
umbral de 235 euros al mes por descendiente con el que se tiene por acreditado el mantenimiento
económico exclusivo en los supuestos de custodia exclusiva. Del apartado 2 se usa la prohibición de
formar parte de dos unidades familiares al mismo tiempo, que es lo que expresa la salida
`member_of_a_single_family_unit`. Del apartado 3 se usa la fecha de referencia de la determinación,
la situación existente a 31 de diciembre, y su regla de no proporcionalidad en el año del
fallecimiento.

El resto de los párrafos de la letra D —la presunción de contribución de ambos progenitores, la
demanda judicial por impago de alimentos, la declaración jurada del progenitor que no participa o
que no percibe y el incumplimiento en la custodia compartida— describen medios de prueba de un hecho
que se acredita fuera del modelo y que el llamador entrega ya resuelto en
`maintenance_borne_exclusively_by_one_parent`. Los requisitos de convivencia y de renta que las
letras a), b) y c) de la letra A) exigen a los hijos e hijas son igualmente hechos del llamador: la
modalidad que entrega ya los trae resueltos y el módulo no los reexamina.

## Artículo 99 — normas aplicables a la tributación conjunta

Artículo 99. Normas aplicables a la tributación conjunta.

1. En la tributación conjunta serán aplicables las reglas generales de este Impuesto sobre determinación de la renta de los contribuyentes, determinación de las bases imponible y liquidable y de la deuda tributaria, con las especialidades que se fijan en este artículo.

2. Los importes y límites cuantitativos establecidos a efectos de la tributación individual, se aplicarán en idéntica cuantía en la tributación conjunta, sin que proceda su elevación o multiplicación en función del número de miembros de la unidad familiar.

No obstante lo establecido en el párrafo anterior:

a) Cuando haya más de un perceptor de rendimientos del trabajo, la bonificación a que se refiere el artículo 23 de esta Norma Foral se aplicará teniendo en cuenta la totalidad de los rendimientos del trabajo, independientemente del número de perceptores.

b) Serán compensables, con arreglo a las reglas generales de este Impuesto, los saldos negativos de rendimientos de actividades económicas, los saldos negativos de la base imponible del ahorro, las pérdidas patrimoniales y las bases liquidables generales negativas, realizadas y no compensadas por los contribuyentes componentes de la unidad familiar en períodos impositivos anteriores en que hayan tributado individualmente.

Los indicados conceptos serán compensables exclusivamente, en caso de tributación individual posterior, por aquellos contribuyentes a quienes correspondan de acuerdo con las reglas sobre individualización de rentas contenidas en esta Norma Foral.

c) Los límites máximos de reducción de la base imponible general previstos en los artículos 71 y 72, así como en la disposición adicional octava de esta Norma Foral, serán aplicados individualmente por cada partícipe, mutualista, asegurado o socio integrado en la unidad familiar. Asimismo, se tendrá en cuenta la proporción de base imponible de cada contribuyente a los efectos de lo dispuesto en el artículo 67 de esta Norma Foral.

d) La deducción prevista en el artículo 83 de esta Norma Foral se aplicará por cada contribuyente que tenga la edad a que se refiere dicho artículo. Para la aplicación de esta deducción, la base imponible en tributación conjunta, calculada conforme al apartado 4 del citado artículo, deberá ser igual o inferior a 35.000 euros.

e) La cifra de 36.000 euros a que se refiere el apartado 3 del artículo 87 de esta Norma Foral se aplicará individualmente por cada contribuyente. No obstante, la deducción máxima anual a que se refieren los apartados 2 y 4 del artículo 87 de esta Norma Foral no podrá superar, respectivamente, las cantidades de 1.530 y 1.955 euros, independientemente del número de miembros de la unidad familiar, salvo en el caso de declaración conjunta de las unidades familiares a que se refiere el apartado 1 del artículo 98 de esta Norma Foral en que dichos límites se duplicarán.

f) El límite máximo previsto en el artículo 90 bis de esta Norma Foral, se aplicará por cada uno de los y de las contribuyentes que adquiera las participaciones o deposite cantidades en entidades de crédito de acuerdo con lo dispuesto en dicho artículo.

g) La deducción prevista en el artículo 93 de esta Norma Foral se aplicará por cada contribuyente que satisfaga cuotas a sindicatos de trabajadores.

h) En los supuestos previstos en el artículo 93 bis de esta Norma Foral, en el caso de que en el período impositivo en el que se van a aplicar las deducciones pendientes de aplicación se opte por la tributación conjunta y existan varias personas con derecho a aplicar las citadas deducciones, unas con edad inferior y otras con edad superior a 36 años, se aplicará lo dispuesto en el apartado 1 de dicho artículo 93 bis.

Las deducciones susceptibles de traslado generadas por las y los contribuyentes miembros de la unidad familiar en períodos impositivos anteriores en los que hayan tributado individualmente, podrán ser aplicadas en tributación conjunta, respetando los mismos límites, porcentajes y requisitos del período impositivo de origen.

En caso de tributación individual posterior, las deducciones susceptibles de aplicación en virtud de lo dispuesto en el artículo 93 bis de esta Norma Foral, se podrán aplicar por aquellas o aquellos contribuyentes que hayan generado el derecho a su aplicación siendo, en su caso, aplicable la regla de distribución de las deducciones no aplicadas a que se refiere el párrafo siguiente.

En el caso de que las deducciones se hubieran generado en el período impositivo en que se tributó a través de la modalidad conjunta y no hubieran podido ser deducidas en dicho período impositivo por insuficiencia de cuota íntegra, a efectos de la posterior tributación individual cada contribuyente podrá aplicar la cuantía de deducción pendiente de aplicación que haya generado. Cuando no pueda determinarse la cuantía que corresponde a cada miembro de la unidad familiar, la misma se distribuirá a partes iguales entre los miembros de la unidad familiar mayores de edad.

i) En los casos en que se opte por la tributación conjunta, serán aplicables las deducciones de la cuota íntegra previstas en esta Norma Foral en las que se establezca la facultad de que sean practicadas en los periodos impositivos inmediatos y sucesivos a aquellos en los que se generen, en los términos que se establezcan en cada una de ellas, cuando por insuficiencia de cuota no hubieran sido aplicadas por los contribuyentes componentes de la unidad familiar en períodos impositivos anteriores en que los que estos hayan tributado individualmente, respetando los mismos límites, porcentajes y requisitos del período impositivo de origen.

Las indicadas deducciones serán aplicables exclusivamente, en caso de tributación individual posterior por aquellos contribuyentes que las hubieran generado. Cuando no pueda determinarse la cuantía que corresponde a cada miembro de la unidad familiar, la misma se distribuirá a partes iguales entre los miembros de la unidad familiar mayores de edad.

3. Las rentas de cualquier tipo obtenidas por personas físicas integradas en una unidad familiar que hayan optado por la tributación conjunta, serán gravadas acumuladamente.

4. La autoliquidación en tributación conjunta será suscrita y presentada por los miembros de la unidad familiar mayores de edad que actuarán en representación de los menores integrados en ella en los términos del apartado 1 del artículo 44 de la Norma Foral General Tributaria del Territorio Histórico de Bizkaia.

5. Todos los miembros de la unidad familiar quedarán conjunta y solidariamente sometidos a este Impuesto, sin perjuicio del derecho a prorratear entre sí la deuda tributaria, según la parte de renta sujeta que corresponda a cada uno de ellos.

Del apartado 2 se usan el párrafo primero —los importes y límites de la declaración individual se
aplican en idéntica cuantía, sin elevación ni multiplicación— y las letras d) y e), que son las dos
excepciones cuantitativas de este ticket: la letra d) fija en 35.000 euros el límite de base
imponible de la deducción por edad y la letra e) fija los límites anuales de 1.530 y 1.955 euros de
la deducción por vivienda habitual, con la cifra de 36.000 euros aplicada por contribuyente y con la
duplicación de los límites anuales en la declaración conjunta de las unidades familiares del
apartado 1 del art. 98.

Las letras a), b), c), f), g), h) e i) del apartado 2 y los apartados 3, 4 y 5 describen reglas de
imputación, de compensación de saldos negativos, de traslado de deducciones, de acumulación de
rentas, de representación y de responsabilidad solidaria que no tienen cuantía propia en este
ticket; su cálculo vive en los módulos de los artículos que cada letra cita.

## Decisiones de modelado

1. **El umbral de 235 euros es «igual o inferior», no «inferior».** El párrafo cuarto de la letra D
   del art. 98.1 dice «sea igual o inferior a 235 euros al mes por cada una de ellas», así que la
   comparación es `<=` (ADR 003 §1.1): 235,00 euros al mes por descendiente acreditan el
   mantenimiento exclusivo y 235,01 no. Los tests prueban 234,99, 235,00 y 235,01.
2. **La letra C del art. 98.1 no depende del mantenimiento económico.** Su párrafo final ordena que
   «no se tendrá en cuenta la dependencia económica a que se refiere la letra D) siguiente» de las
   personas cuya custodia o patria potestad exclusiva haya sido atribuida por violencia doméstica o
   de género, de modo que la pertenencia a la unidad familiar no se condiciona al umbral de 235
   euros ni a la acreditación del llamador.
3. **La pertenencia a una sola unidad familiar se modela como regla general de valor falso con
   cuatro `exception` encadenadas**, una por modalidad y con condición positiva (AGENTS.md §1.2);
   ninguna condición niega a otra regla ni silencia un `Conflict`. La modalidad de la letra D es la
   única que exige además el mantenimiento económico exclusivo, porque es el requisito que la letra
   impone a las personas que integra el descendiente.
4. **El mantenimiento acreditado por el llamador y el umbral de 235 euros son dos vías
   alternativas.** El párrafo cuarto de la letra D dice «en todo caso» para el umbral de la custodia
   exclusiva y los párrafos quinto y sexto admiten otros medios de prueba, así que la acreditación
   del llamador vale por sí sola aunque las anualidades superen el umbral, y el umbral vale por sí
   solo aunque el llamador no haya acreditado nada.
5. **El art. 73 se condiciona solo a la opción por la tributación conjunta.** Es el único supuesto
   que el precepto enuncia y la composición de la unidad familiar entra por la propia opción; el
   resultado de la comprobación del art. 98.2 se publica aparte, en
   `member_of_a_single_family_unit`, para que el llamador lo use donde la ley lo exige.
6. **Una sola cuantía por declaración.** El art. 73 reduce la base imponible general «en el importe
   de 4.896 euros anuales por declaración», no por miembro, y el párrafo primero del art. 99.2
   prohíbe elevar o multiplicar los importes en función del número de miembros: el `scope` devuelve
   4.896,00 euros con cualquier modalidad y en cualquier composición de la unidad familiar.
7. **La reducción no se prorratea por la fecha.** El apartado 3 del art. 98 determina los miembros
   «atendiendo a la situación existente a 31 de diciembre de cada año» y su párrafo segundo excluye
   expresamente la reducción proporcional de la reducción por tributación conjunta en el año del
   fallecimiento. Por eso `declaration_date` es la fecha de la situación que el llamador declara y
   el importe es el anual completo: el módulo no prorratea por el día de la declaración.
8. **Los límites del art. 99.2 no se multiplican; se duplican solo los de la letra e).** El párrafo
   primero del apartado 2 y la letra d) aplican en idéntica cuantía el límite de 35.000 euros de la
   deducción por edad, mientras que el último inciso de la letra e) duplica en la declaración
   conjunta las deducciones máximas anuales de los apartados 2 y 4 del art. 87. Es la diferencia
   entre `age_deduction_income_limit` y los dos límites de vivienda habitual.
9. **1.530 o 1.955 euros según la edad, con 36 años como frontera.** El art. 87.2 fija la deducción
   máxima anual en 1.530 euros y el art. 87.4.b) en 1.955 para el contribuyente con «una edad
   inferior a 36 años». «Inferior a» es `<` (ADR 003 §1.1) y la edad se cuenta en años cumplidos
   (ADR 002): con 35 años se aplica la especialidad, con 36 ya no.
10. **La duplicación se calcula en `decimal` y se convierte a `money` una sola vez** (ADR 003
    §3.d): el texto no escribe las cifras duplicadas, solo ordena duplicar, así que los dos límites
    conjuntos son `$1.00 * (2.0 * 1955.00)` y `$1.00 * (2.0 * 1530.00)` —3.910,00 y 3.060,00
    euros— en lugar de literales que no están en la norma.
11. **La cifra de 36.000 euros no se duplica.** El primer inciso de la letra e) la aplica
    «individualmente por cada contribuyente» y el último inciso duplica únicamente «la deducción
    máxima anual a que se refieren los apartados 2 y 4 del artículo 87», no esta cifra, de modo que
    `housing_acquisition_lifetime_limit` vale 36.000,00 euros por contribuyente en las dos
    modalidades de declaración.
12. **`tax_base` y `declaration_date` son contrato del llamador y no intervienen en ninguna de las
    cinco salidas.** Los tres límites de `BizkaiaJointFilingLimits` son cifras del texto y la base
    imponible es el dato contra el que el llamador los compara, no un término de su cálculo; del
    mismo modo, la fecha solo documenta la situación que el art. 98.3 manda tomar y el importe del
    art. 73 no se prorratea. Las dos entradas forman parte de la `catala-metadata` congelada y el
    módulo las recibe y las documenta, pero no ramifica por ellas: `clerk` avisa de las dos como
    «Unused variable» y la duda queda abierta en el cierre del ticket, porque ninguna de las dos
    puede consumirse sin inventar una regla que los arts. 73, 98 y 99 no escriben.

## La `catala-metadata` congelada

Es la del Planner (`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-14`, artículos Bizkaia 73,
Bizkaia 98 y Bizkaia 99; huella
`defbbb57de58c0bd7a7ed278aa957f5f3b90e2f4b32b90f863381f5a771f8cc7`) y se reproduce sin cambios:

```catala-metadata
declaration enumeration BizkaiaFamilyUnitModality:
  -- MarriedOrRegisteredPartner
  -- SingleParent
  -- ExclusiveCustodyAttributedByGenderViolence
  -- EconomicallyDependentChildren

declaration scope BizkaiaFamilyUnitReduction:
  # Art. 97 y 98: la opción y la modalidad de la unidad familiar son datos del llamador; la
  # determinación se hace a la situación existente a 31 de diciembre (art. 98.3).
  input joint_filing_elected content boolean
  input family_unit_modality content BizkaiaFamilyUnitModality
  input declaration_date content date
  # Art. 98.1.D: anualidades por alimentos percibidas por descendiente y mes.
  input monthly_alimony_per_descendant content money
  input exclusive_custody content boolean
  input maintenance_borne_exclusively_by_one_parent content boolean
  internal monthly_alimony_threshold_met content boolean
  output joint_filing_reduction content money
  output member_of_a_single_family_unit content boolean

declaration scope BizkaiaJointFilingLimits:
  # Art. 99.2 y letras d) y e): los límites que no se multiplican y los que se duplican.
  input joint_filing_elected content boolean
  input taxpayer_age content integer
  input tax_base content money
  output age_deduction_income_limit content money
  output housing_acquisition_annual_limit content money
  output housing_acquisition_lifetime_limit content money
```

## Contrato de las entradas

`BizkaiaFamilyUnitReduction` recibe: `joint_filing_elected`, la opción ejercitada por los miembros
de la unidad familiar (arts. 73 y 99.1); `family_unit_modality`, la modalidad del apartado 1 del
art. 98 que el llamador acredita; `declaration_date`, la fecha de la situación que se toma para
determinar los miembros (art. 98.3); `monthly_alimony_per_descendant`, el importe mensual de las
anualidades por alimentos percibidas por cada descendiente común, adoptado o acogido (art. 98.1.D,
párrafo cuarto); `exclusive_custody`, si concurre custodia exclusiva (art. 98.1.D, párrafos cuarto y
sexto); y `maintenance_borne_exclusively_by_one_parent`, la acreditación del mantenimiento económico
exclusivo por una sola persona progenitora, adoptante o acogedora (art. 98.1.D, párrafos quinto y
sexto).

`BizkaiaJointFilingLimits` recibe: `joint_filing_elected`, la opción por la tributación conjunta
(art. 99.2.e, último inciso); `taxpayer_age`, la edad del contribuyente en años cumplidos a la fecha
de devengo (art. 87.4); y `tax_base`, la base imponible contra la que el llamador compara el límite
de la letra d) (art. 99.2.d).

## Reglas de los `scope`

Los dos primeros bloques son el `scope` de la unidad familiar y la reducción del art. 73. Ninguna de
sus dos salidas es una cuantía compuesta, así que no hay cadena que redondear: la reducción es una
cifra legal en `money` y la pertenencia es un booleano.

```catala
scope BizkaiaFamilyUnitReduction:
  # Art. 98.1.D, párrafo cuarto: «en los supuestos de custodia exclusiva se entenderá en todo caso
  # que hay mantenimiento económico exclusivo de una sola persona progenitora, adoptante o
  # acogedora cuando el importe de las anualidades por alimentos que perciba a favor de las personas
  # descendientes comunes, adoptadas o acogidas que conformen la unidad familiar sea igual o
  # inferior a 235 euros al mes por cada una de ellas». «Igual o inferior» es `<=` (ADR 003 §1.1):
  # 235,00 euros al mes por descendiente acreditan el mantenimiento exclusivo y 235,01 no. Una
  # anualidad negativa fuera de contrato sigue cumpliendo el umbral sin recortarse, porque la
  # comparación no toca el signo del importe (ADR 003 §4.1).
  definition monthly_alimony_threshold_met equals
    monthly_alimony_per_descendant <= $235.00

  # Art. 98.2: «Nadie podrá formar parte de dos unidades familiares al mismo tiempo». La regla
  # general del `scope` es que la situación entregada no acredita la pertenencia a una sola unidad
  # familiar y el derecho es su `exception`, con condición positiva (AGENTS.md §1.2).
  label no_single_family_unit_membership_rule_art_98_2
  definition member_of_a_single_family_unit equals false

  # Art. 98.1.A: la unidad de los cónyuges no separados legalmente, o de los miembros de la pareja
  # de hecho, con las personas de las letras a), b) y c) que el llamador haya integrado en la
  # modalidad, es una unidad familiar cerrada por sí misma.
  label spouses_or_partner_modality_membership_rule_art_98_1_A
  exception no_single_family_unit_membership_rule_art_98_2
  definition member_of_a_single_family_unit
  under condition family_unit_modality = MarriedOrRegisteredPartner
  consequence equals true

  # Art. 98.1.B: la unidad formada por una sola persona progenitora, adoptante o acogedora junto con
  # las personas a que se refieren las letras a), b) y c) de la letra A) también es una unidad
  # familiar en sí misma.
  label single_parent_modality_membership_rule_art_98_1_B
  exception spouses_or_partner_modality_membership_rule_art_98_1_A
  definition member_of_a_single_family_unit
  under condition family_unit_modality = SingleParent
  consequence equals true

  # Art. 98.1.C: la unidad de la persona o personas contribuyentes con las personas cuya custodia o
  # patria potestad exclusiva les ha sido atribuida por razón de violencia doméstica o de género. El
  # párrafo final de la letra ordena que «no se tendrá en cuenta la dependencia económica a que se
  # refiere la letra D) siguiente», de modo que la pertenencia no pasa por el mantenimiento
  # exclusivo ni, por tanto, por el umbral de 235 euros.
  label exclusive_custody_modality_membership_rule_art_98_1_C
  exception single_parent_modality_membership_rule_art_98_1_B
  definition member_of_a_single_family_unit
  under condition family_unit_modality = ExclusiveCustodyAttributedByGenderViolence
  consequence equals true

  # Art. 98.1.D: la unidad de la persona progenitora, adoptante o acogedora con las personas que
  # «dependiendo económicamente de forma exclusiva de él o ella» reúnan los requisitos de las letras
  # a), b) y c). Sin mantenimiento exclusivo acreditado, los descendientes conservan el vínculo
  # económico con la otra rama y la unidad no queda cerrada, que es lo que veta el art. 98.2. El
  # mantenimiento exclusivo se acredita por dos vías independientes de los párrafos cuarto a sexto
  # de la letra: la prueba que aporte el llamador —demanda judicial por impago de alimentos,
  # declaración jurada del progenitor o progenitora que no participa o que no percibe, o
  # incumplimiento en la custodia compartida— y, «en todo caso», la custodia exclusiva con
  # anualidades que no superan los 235 euros al mes por descendiente.
  label economically_dependent_children_modality_membership_rule_art_98_1_D
  exception exclusive_custody_modality_membership_rule_art_98_1_C
  definition member_of_a_single_family_unit
  under condition
    family_unit_modality = EconomicallyDependentChildren
    and (maintenance_borne_exclusively_by_one_parent
         or (exclusive_custody and monthly_alimony_threshold_met))
  consequence equals true

  # Art. 73: sin opción por la tributación conjunta no hay reducción que aplicar sobre la base
  # imponible general. Es la regla general del `scope` y el derecho es su única `exception`.
  label no_joint_filing_reduction_rule_art_73
  definition joint_filing_reduction equals $0

  # Art. 73: «En los supuestos en que, de conformidad con lo dispuesto en el artículo 98 de esta
  # Norma Foral se opte por la tributación conjunta, la base imponible general se reducirá en el
  # importe de 4.896 euros anuales por declaración». La cuantía es una sola por declaración y no se
  # eleva ni se multiplica por el número de miembros de la unidad familiar (art. 99.2, párrafo
  # primero): el `scope` no recibe siquiera ese número. El precepto cifra el importe en euros
  # enteros y el módulo lo devuelve con dos decimales, 4.896,00, sin cadena que redondear.
  label joint_filing_reduction_rule_art_73
  exception no_joint_filing_reduction_rule_art_73
  definition joint_filing_reduction
  under condition joint_filing_elected
  consequence equals $4,896.00
```

El segundo `scope` devuelve los tres límites que la declaración conjunta no multiplica —la letra d),
35.000 euros— y los dos que sí duplica —la letra e), 1.530 y 1.955 euros según la edad— más la cifra
de 36.000 euros, que la letra e) aplica por contribuyente.

```catala
scope BizkaiaJointFilingLimits:
  # Art. 99.2, párrafo primero: «Los importes y límites cuantitativos establecidos a efectos de la
  # tributación individual, se aplicarán en idéntica cuantía en la tributación conjunta, sin que
  # proceda su elevación o multiplicación en función del número de miembros de la unidad familiar».
  # Art. 99.2.d: «Para la aplicación de esta deducción, la base imponible en tributación conjunta,
  # calculada conforme al apartado 4 del citado artículo, deberá ser igual o inferior a 35.000
  # euros». El límite es el de la declaración individual y no se dobla: el `scope` devuelve la
  # misma cifra en las dos modalidades de declaración, porque la letra d) no figura entre las que la
  # letra e) duplica. La base imponible es el dato contra el que el llamador compara el límite.
  definition age_deduction_income_limit equals $35,000.00

  # Art. 87.4, al que remite la letra e): la deducción máxima anual de 1.530 euros del apartado 2 es
  # de 1.955 euros para el contribuyente «con una edad inferior a 36 años». «Inferior a» es `<` (ADR
  # 003 §1.1) y la edad se cuenta en años cumplidos (ADR 002): 35 años entran en la especialidad y
  # 36 ya no. La regla general del límite anual es de 1.530,00 euros (art. 87.2) y las
  # especialidades por edad y por declaración conjunta son sus `exception`.
  label housing_acquisition_annual_limit_general_rule_art_99_2_e
  definition housing_acquisition_annual_limit equals $1,530.00

  # Art. 87.4.b) y art. 99.2.e: 1.955,00 euros para el contribuyente de edad inferior a 36 años.
  label housing_acquisition_annual_limit_under_36_rule_art_87_4_b
  exception housing_acquisition_annual_limit_general_rule_art_99_2_e
  definition housing_acquisition_annual_limit
  under condition taxpayer_age < 36
  consequence equals $1,955.00

  # Art. 99.2.e, último inciso: «salvo en el caso de declaración conjunta de las unidades familiares
  # a que se refiere el apartado 1 del artículo 98 de esta Norma Foral en que dichos límites se
  # duplicarán». Solo pueden optar por la tributación conjunta las unidades familiares del apartado
  # 1 del art. 98, así que la opción basta como condición del límite duplicado de 1.530,00 euros. La
  # duplicación se hace sobre el decimal y se convierte a `money` una sola vez (ADR 003 §3.d).
  label housing_acquisition_annual_limit_doubled_rule_art_99_2_e
  exception housing_acquisition_annual_limit_under_36_rule_art_87_4_b
  definition housing_acquisition_annual_limit
  under condition joint_filing_elected
  consequence equals $1.00 * (2.0 * 1530.00)

  # Art. 99.2.e, último inciso, sobre el límite del art. 87.4.b): el doble de 1.955,00 euros cuando
  # concurren la declaración conjunta y la edad inferior a 36 años. Manda sobre la regla del límite
  # duplicado general y sobre la especialidad por edad, que son sus dos `exception` anteriores.
  label housing_acquisition_annual_limit_doubled_under_36_rule_art_99_2_e
  exception housing_acquisition_annual_limit_doubled_rule_art_99_2_e
  definition housing_acquisition_annual_limit
  under condition joint_filing_elected and taxpayer_age < 36
  consequence equals $1.00 * (2.0 * 1955.00)

  # Art. 99.2.e, primera frase: «La cifra de 36.000 euros a que se refiere el apartado 3 del artículo
  # 87 de esta Norma Foral se aplicará individualmente por cada contribuyente». El último inciso del
  # precepto duplica «la deducción máxima anual a que se refieren los apartados 2 y 4 del artículo
  # 87», no esta cifra, de modo que el límite global es el mismo por contribuyente en las dos
  # modalidades de declaración.
  definition housing_acquisition_lifetime_limit equals $36,000.00
```
