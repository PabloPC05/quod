> Module Bizkaia_family_unit
> Using Fiscal_types

# Norma Foral 13/2013 — Unidad familiar, tributación conjunta y reducción por tributación conjunta (arts. 73, 98 y 99)

```catala-metadata
declaration enumeration BizkaiaFamilyUnitModality:
  -- MarriedOrRegisteredPartner
  -- SingleParent
  -- ExclusiveCustodyAttributedByGenderViolence
  -- EconomicallyDependentChildren

declaration scope BizkaiaFamilyUnitReduction:
  # Art. 97 y 98: la opción y la modalidad de la unidad familiar son datos del llamador; la
  # determinación se hace a la situación existente a 31 de diciembre (art. 98.3).
  # Art. 73: «En los supuestos en que, de conformidad con lo dispuesto en el artículo 98 de esta
  # Norma Foral se opte por la tributación conjunta, la base imponible general se reducirá en el
  # importe de 4.896 euros anuales por declaración.» La reducción exige pertenecer a una unidad
  # familiar del art. 98.1, así que es 0,00 cuando `member_of_a_single_family_unit` es falso.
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

```catala
scope BizkaiaFamilyUnitReduction:
  definition monthly_alimony_threshold_met equals
    monthly_alimony_per_descendant <= $235.00

  definition member_of_a_single_family_unit equals
    if declaration_date = |2026-12-31| then
      if family_unit_modality = BizkaiaFamilyUnitModality.MarriedOrRegisteredPartner then
        true
      else if family_unit_modality = BizkaiaFamilyUnitModality.SingleParent then
        true
      else if family_unit_modality = BizkaiaFamilyUnitModality.ExclusiveCustodyAttributedByGenderViolence then
        true
      else if family_unit_modality = BizkaiaFamilyUnitModality.EconomicallyDependentChildren then
        if exclusive_custody then
          if maintenance_borne_exclusively_by_one_parent then true
          else monthly_alimony_threshold_met
        else false
      else false
    else false

  definition joint_filing_reduction equals
    if joint_filing_elected and member_of_a_single_family_unit then $4,896.00 else $0.00

scope BizkaiaJointFilingLimits:
  definition age_deduction_income_limit equals
    if taxpayer_age > 65 then
      if joint_filing_elected then
        if tax_base <= $35,000.00 then $35,000.00 else $0.00
      else if tax_base <= $30,000.00 then $30,000.00 else $0.00
    else $0.00

  definition housing_acquisition_annual_limit equals
    if taxpayer_age < 36 then
      if joint_filing_elected then $3,910.00 else $1,955.00
    else if joint_filing_elected then $3,060.00 else $1,530.00

  definition housing_acquisition_lifetime_limit equals
    $36,000.00
```

## Texto legal literal

Artículo 73. Reducción por tributación conjunta.

En los supuestos en que, de conformidad con lo dispuesto en el artículo 98 de esta Norma Foral se opte por la tributación conjunta, la base imponible general se reducirá en el importe de 4.896 euros anuales por declaración.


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
