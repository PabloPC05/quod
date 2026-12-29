> Module Isd_comunitat_valenciana_inheritance_business

# W8-CV-03 · ISD 2026 · Comunitat Valenciana · sucesiones · empresa, participaciones y agricultura

```catala-metadata
declaration scope IsdComunitatValencianaInheritanceBusiness:
  input accrual_date content date
  input spouse_or_descendant content boolean
  input ascendant content boolean
  input parent_or_adopter content boolean
  input collateral_degree content integer
  input surviving_spouse_assets_awarded content boolean
  input retired_or_incapacitated content boolean
  input retirement_age content optional of integer
  input activity_personally_exercised content boolean
  input main_income_source content boolean
  input retention_met content boolean
  input substantial_value_loss content boolean
  input acquirer_meets_substitution content boolean
  input recipient_personally_qualifies content boolean
  input business_net_value content money
  input agricultural_business content boolean
  output family_business_reduction content money
  output agricultural_reduction content money

declaration scope IsdComunitatValencianaInheritanceShares:
  input accrual_date content date
  input spouse_or_descendant content boolean
  input ascendant content boolean
  input parent_or_adopter content boolean
  input collateral_degree content integer
  input retired_or_incapacitated content boolean
  input retirement_age content optional of integer
  input main_income_source content boolean
  input retention_met content boolean
  input substantial_value_loss content boolean
  input acquirer_meets_substitution content boolean
  input recipient_personally_qualifies content boolean
  input share_value content money
  input individual_participation content decimal
  input family_participation content decimal
  input joint_holding content boolean
  input management_exercised content boolean
  input operating_business content boolean
  input legacy_passive_assets_share content decimal
  input eligible_assets_net_of_debt content money
  input entity_net_equity content money
  output share_reduction content money
```

## CCAA_COMUNITAT_VALENCIANA 10.1.d–e y 2.a · sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:1033-1083

d) En los casos en los que en la base imponible de una adquisición mortis causa a favor del cónyuge, descendientes o adoptados, ascendientes o adoptantes, o parientes colaterales hasta el cuarto grado del causante estuviese incluido el valor de una empresa individual o de un negocio profesional o el valor de derechos de usufructo sobre los mismos, o de derechos económicos derivados de la extinción de dicho usufructo, siempre que con motivo del fallecimiento se consolidara el pleno dominio, o se percibieran los derechos debidos a la finalización del usufructo en forma de participaciones en la empresa o negocio afectado, se aplicará en la base imponible una reducción del 99 por 100 del valor neto de los elementos patrimoniales afectos a la empresa o al negocio, siempre que se cumplan los siguientes requisitos:

1.º) Que la actividad se ejerza por el causante de forma habitual, personal y directa.

2.º) Que dicha actividad constituya la mayor fuente de renta del causante, entendiendo por tal la que proporcione un importe superior de los rendimientos del trabajo o de las actividades económicas.

A tal efecto, no se tendrán en cuenta, siempre que se cumplan las condiciones en cada caso establecidas, todas aquellas remuneraciones que traigan causa de las participaciones del causante que disfruten de reducción en el impuesto.

Cuando un mismo causante ejerza dos o más actividades de forma habitual, personal y directa, la reducción alcanzará a todos los bienes y derechos afectos a las mismas, considerándose que su mayor fuente de renta a estos efectos viene determinada por el conjunto de los rendimientos de todas ellas.

3.º) Que durante los cinco años siguientes a la fecha del fallecimiento del causante el adquirente mantenga la adquisición, salvo que falleciera dentro de este plazo. Asimismo, el causahabiente no podrá realizar actos de disposición u operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

En el caso de no cumplirse el citado plazo, deberá abonarse la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora.

En el caso de que el causante se encontrara jubilado de la actividad de la empresa o negocio o en situación de incapacidad permanente absoluta o gran invalidez reconocida en el momento del fallecimiento, los requisitos anteriores se habrán de cumplir por alguno de los adquirentes incluidos en el primer párrafo de la presente letra. Si, en el momento de la jubilación, el causante hubiera cumplido los 65 años, la reducción aplicable será la general del 99 por 100, siendo del 90 por 100 si, en aquel momento, el causante tuviera entre 60 y 64 años cumplidos.

También se aplicará la mencionada reducción respecto del valor neto de los bienes del causante afectos al desarrollo de la actividad empresarial o profesional del cónyuge sobreviviente, por la parte en que resulte adjudicatario de aquellos, con sujeción a lo dispuesto en el artículo 27 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones. En tal caso, los requisitos a los que hacen referencia los ordinales anteriores se habrán de cumplir en el cónyuge adjudicatario. En el caso de no cumplirse, deberá abonarse la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora.

e) En los casos en los que en la base imponible de una adquisición mortis causa a favor del cónyuge, descendientes o adoptados, ascendientes o adoptantes, o parientes colaterales hasta el cuarto grado del causante estuviese incluido el valor de participaciones en entidades, o el valor de derechos de usufructo sobre las mismas, o de derechos económicos derivados de la extinción de dicho usufructo, siempre que con motivo del fallecimiento se consolidara el pleno dominio, o se percibieran los derechos debidos a la finalización del usufructo en forma de participaciones en la entidad afectada, se aplicará en la base imponible una reducción del 99 por 100 del valor de las participaciones, siempre que se cumplan los siguientes requisitos:

1.º) Que la entidad, sea o no societaria, no tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de conformidad con lo establecido en el artículo 4. Ocho.Dos.a de la Ley 19/1991, del Impuesto sobre el Patrimonio.

2.º) Que la participación del causante en el capital de la entidad sea al menos del 5 por 100 computado de forma individual, o del 20 por 100 conjuntamente con su cónyuge, ascendientes o adoptantes, descendientes o adoptados, o colaterales hasta el cuarto grado, ya tenga su origen el parentesco en la consanguinidad, en la afinidad o en la adopción.

3.º) Que el causante o, en el caso de participación conjunta, alguna de las personas del grupo familiar a que se refiere el ordinal anterior ejerzan efectivamente funciones de dirección en la entidad.

4.º) Que la retribución que se perciba por las funciones de dirección suponga la mayor fuente de renta, entendiendo por tal la que proporcione un importe superior de los rendimientos del trabajo o de las actividades económicas.

A tales efectos, no se tendrán en cuenta los rendimientos de las actividades económicas cuyos bienes y derechos afectos disfruten de reducción en el impuesto. Cuando un mismo causante sea directamente titular de participaciones en varias entidades, y en ellas concurran los requisitos 1.º, 2.º y 3.º, el cálculo de su mayor fuente de renta se efectuará de forma separada para cada una de dichas entidades, no incluyéndose los rendimientos derivados de las funciones de dirección en las otras entidades.

5.º) Que el adquirente mantenga la adquisición durante los cinco años siguientes a la fecha del fallecimiento del causante, salvo que falleciera dentro de este plazo. Asimismo, el adquirente no podrá realizar actos de disposición u operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

En el caso de no cumplirse el requisito de permanencia patrimonial de las participaciones, deberá abonarse la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada, así como los intereses de demora.

En el caso de participación individual, si el causante se encontrara jubilado o en situación de incapacidad permanente absoluta o gran invalidez reconocida en el momento del fallecimiento, los requisitos anteriores se habrán de cumplir por alguno de los adquirentes incluidos en el primer párrafo de la presente letra. Si, en el momento de la jubilación, el causante hubiera cumplido los 65 años, la reducción aplicable será la general del 99 por 100, siendo del 90 por 100 si, en aquel momento, el causante tuviera entre 60 y 64 años cumplidos.

El importe de la reducción solo alcanzará al valor de las participaciones en la parte que corresponda a la proporción existente entre los activos necesarios para el ejercicio de la actividad empresarial o profesional, minorados en el importe de las deudas derivadas de la misma, y el valor del patrimonio neto de la entidad, aplicándose estas mismas reglas en la valoración de las participaciones de entidades participadas para determinar el valor de las de su entidad tenedora.

2\. Por circunstancias propias de la Comunitat Valenciana, y sin perjuicio de la aplicación de las reducciones previstas en el artículo 20.2 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, y de las demás reducciones reguladas en las leyes especiales:

a) En el supuesto de transmisión de una empresa individual agrícola a favor del cónyuge, descendientes o adoptados, ascendientes o adoptantes, o parientes colaterales hasta el cuarto grado del causante, la base imponible del impuesto se reducirá en el 99 por 100 del valor neto de los elementos patrimoniales afectos a la empresa transmitida, siempre que se cumplan, simultáneamente, los siguientes requisitos:

1.º) Que la actividad no constituya la principal fuente de renta del causante;

2.º) Que el causante haya ejercido dicha actividad de forma habitual, personal y directa;

3.º) Que la empresa, por esta vía adquirida, se mantenga en el patrimonio del adquirente durante los cinco años siguientes al fallecimiento del causante, salvo que aquel fallezca, a su vez, dentro de dicho plazo. En caso de no cumplirse este requisito, deberá pagarse la parte del impuesto que se hubiera dejado de ingresar como consecuencia de la reducción practicada, así como sus intereses de demora.

En el caso de que el causante se encontrara jubilado de la actividad empresarial agrícola o en situación de incapacidad permanente absoluta o gran invalidez reconocida en el momento del fallecimiento, dicha actividad deberá haberse ejercido de forma habitual, personal y directa por alguno de los adquirentes de la empresa incluidos en el primer párrafo de la presente letra. Si, en el momento de la jubilación, el causante hubiera cumplido los 65 años, la reducción aplicable será la general del 99 por 100, siendo del 90 por 100 si, en aquel momento, el causante tuviera entre 60 y 64 años cumplidos.

También se aplicará la mencionada reducción respecto del valor neto de los bienes del causante afectos al desarrollo de la actividad empresarial agrícola del cónyuge sobreviviente, por la parte en que resulte adjudicatario de aquellos con sujeción a lo dispuesto en el artículo 27 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones. En tal caso, los requisitos a los que hacen referencia los ordinales 1.º a 3.º se habrán de cumplir por el cónyuge adjudicatario.

## Hasta el 10 de agosto de 2026 · ADR 082

sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.pre-2026-08-11.md · 3b8962d8c79947f3962291150da88984d730bbf0

### Líneas 1011–1017

1.º En el supuesto de transmisión de una empresa individual agrícola a favor del cónyuge, descendientes, adoptados, ascendientes, adoptantes y parientes colaterales, hasta el tercer grado, del causante, la base imponible del impuesto se reducirá en el 99 por 100 del valor neto de los elementos patrimoniales afectos a la empresa transmitida, siempre que se cumplan, simultáneamente, los siguientes requisitos: 1) Que la actividad no constituya la principal fuente de renta del causante; 2) Que el causante haya ejercido dicha actividad de forma habitual, personal y directa; 3) Que la empresa, por esta vía adquirida, se mantenga en el patrimonio del adquirente durante los cinco años siguientes al fallecimiento del causante, salvo que aquel fallezca, a su vez, dentro de dicho plazo.

También se aplicará la mencionada reducción respecto del valor neto de los bienes del causante afectos al desarrollo de la actividad empresarial agrícola del cónyuge sobreviviente, por la parte en que resulte adjudicatario de aquellos con sujeción a lo dispuesto en el artículo 27 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones. En tal caso, los requisitos a los que hacen referencia los números 1 al 4 anteriores se habrán de cumplir por el cónyuge adjudicatario.

En el caso de que el causante se encontrara jubilado de la actividad empresarial agrícola en el momento de su fallecimiento, dicha actividad deberá haberse ejercido de forma habitual, personal y directa por alguno de sus parientes adquirentes de la empresa. En tal caso, la reducción se aplicará únicamente al pariente que ejerza la actividad y que cumpla los demás requisitos establecidos con carácter general, y por la parte en que resulte adjudicatario en la herencia con sujeción a lo dispuesto en el artículo 27 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones. Si, en el momento de la jubilación, el causante hubiera cumplido los 65 años, la reducción aplicable será la general del 99 por 100, siendo del 90 por 100 si, en aquel momento, el causante tuviera entre 60 y 64 años cumplidos.

En caso de no cumplirse el requisito al que se refiere el apartado 3 del primer párrafo anterior, deberá pagarse la parte del impuesto que se hubiera dejado de ingresar como consecuencia de la reducción practicada, así como sus intereses de demora.

### Líneas 1029–1059

3.º En los casos de transmisiones de una empresa individual o de un negocio profesional a favor del cónyuge, descendientes, adoptados del causante, ascendientes, adoptantes, o de parientes colaterales hasta el tercer grado, se aplicará a la base imponible una reducción del 99 por 100 del valor neto de los elementos patrimoniales afectos a la empresa o al negocio, siempre que se mantenga por el adquirente en actividad durante un periodo de cinco años a partir del fallecimiento del causante, salvo que aquel falleciera, a su vez, dentro de dicho periodo.

En el caso de no cumplirse el plazo de permanencia en actividad a que se refiere el párrafo anterior, deberá abonarse la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada, así como los intereses de demora.

Esta reducción será de aplicación siempre que concurran los siguientes requisitos:

a) Que la actividad se ejerza por el causante de forma habitual, personal y directa.

b) Que dicha actividad constituya la mayor fuente de renta del causante, entendiendo por tal la que proporcione un importe superior de los rendimientos del trabajo o de las actividades económicas. A tal efecto, no se tendrán en cuenta, siempre que se cumplan las condiciones en cada caso establecidas, todas aquellas remuneraciones que traigan causa de las participaciones del causante que disfruten de reducción conforme a lo establecido en el punto 4.º del presente apartado dos y en la letra c del apartado 2.º del artículo 20 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones.

Cuando un mismo causante ejerza dos o más actividades de forma habitual, personal y directa, la reducción alcanzará a todos los bienes y derechos afectos a las mismas, considerándose que su mayor fuente de renta a estos efectos viene determinada por el conjunto de los rendimientos de todas ellas.

También se aplicará la mencionada reducción respecto del valor neto de los bienes del causante afectos al desarrollo de la actividad empresarial o profesional del cónyuge sobreviviente, por la parte en que resulte adjudicatario de aquellos, con sujeción a lo dispuesto en el artículo 27 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones. En tal caso, los requisitos a los que hacen referencia las letras anteriores se habrán de cumplir en el cónyuge adjudicatario, el cual quedará igualmente obligado al mantenimiento en actividad de la empresa individual o del negocio profesional durante el plazo de cinco años a partir del fallecimiento del causante, salvo que aquel falleciera, a su vez, dentro de dicho periodo. En el caso de no cumplirse el citado plazo de permanencia en actividad, deberá abonarse la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora.

En el caso de que el causante se encontrara jubilado de la actividad de la empresa o negocio en el momento de su fallecimiento, los requisitos a los que hacen referencia las letras anteriores se habrán de cumplir por alguno de los parientes adquirentes de la empresa. En tal caso, la reducción se aplicará únicamente al pariente que ejerza la actividad y que cumpla tales requisitos y por la parte en que resulte adjudicatario, con sujeción a lo dispuesto en el artículo 27 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones. Si, en el momento de la jubilación, el causante hubiera cumplido los 65 años, la reducción aplicable será la general del 99 por 100, siendo del 90 por 100 si, en aquel momento, el causante tuviera entre 60 y 64 años cumplidos.

4.º En los casos de transmisiones de participaciones en entidades a favor del cónyuge, descendientes, adoptados, ascendientes, adoptantes, o de parientes colaterales hasta el tercer grado del causante, se aplicará a la base imponible una reducción del 99 por 100 del valor de las participaciones, en la parte que corresponda a la proporción existente entre los activos necesarios para el ejercicio de la actividad empresarial o profesional, minorados con el importe de las deudas que derivan del mismo, y el valor del patrimonio neto de la entidad, siempre que las mismas se mantengan por el adquirente durante un periodo de cinco años a partir del fallecimiento del causante, salvo que aquel falleciera, a su vez, dentro de dicho periodo. En el caso de no cumplirse el requisito de permanencia patrimonial de las participaciones, deberá abonarse la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada, así como los intereses de demora.

Esta reducción será de aplicación siempre que concurran los siguientes requisitos:

a) Que la entidad no tenga por actividad principal la gestión de un patrimonio inmobiliario o mobiliario. A estos efectos, se entenderá que una entidad tiene esta finalidad cuando más de la mitad de su activo sean bienes inmuebles que no se encuentren afectos al desarrollo de actividades económicas de carácter empresarial o sean valores.

b) **(Suprimido).**

c) Que la participación del causante en el capital de la entidad sea, al menos, del 5 por 100 de forma individual, o del 20 por 100 de forma conjunta con sus ascendientes, descendientes, cónyuge o colaterales hasta el segundo grado, ya tenga el parentesco su origen en la consanguinidad, en la afinidad o en la adopción.

Que el causante o, en el caso de participación conjunta, alguna de las personas del grupo familiar a que se refiere el punto anterior, ejerzan efectivamente funciones de dirección en la entidad y que la retribución que perciba por ello suponga la mayor fuente de renta, entendiendo por tal la que proporcione un importe superior de los rendimientos del trabajo o de las actividades económicas.

En el caso de participación individual del causante, si este se encontrase jubilado en el momento de su fallecimiento, el requisito previsto en esta letra deberá cumplirse por alguno de los parientes adquirentes de la empresa. En tal caso, la reducción se aplicará únicamente a los herederos que cumplan tal requisito y por la parte en que resulten adjudicatarios, con sujeción a lo dispuesto en el artículo 27 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones. Si, en el momento de la jubilación, el causante hubiera cumplido los 65 años, la reducción aplicable será la general del 99 por 100, siendo del 90 por 100 si, en aquel momento, el causante tuviera entre 60 y 64 años cumplidos.

A tales efectos, no se tendrán en cuenta los rendimientos de las actividades económicas cuyos bienes y derechos afectos disfruten de reducción en el impuesto, y, cuando un mismo causante sea directamente titular de participaciones en varias entidades, y en ellas concurran las restantes condiciones exigidas por las letras anteriores, el cálculo de la mayor fuente de renta del mismo se efectuará de forma separada para cada una de dichas entidades, no incluyéndose los rendimientos derivados de las funciones de dirección en las otras entidades.

## W8-CV-03 · ADR 082

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

declaration business_share content decimal
  depends on assets content money, equity content money
  equals if equity <= $0.00 then 0.0
    else Decimal.min of 1.0, ((positive of assets) / (decimal of equity))

declaration substitution_rate content decimal
  depends on reformed content boolean, age_at_retirement content optional of integer,
    acquirer_qualified content boolean, personally_qualified content boolean
  equals
    match age_at_retirement with pattern
    -- Absent: if reformed and acquirer_qualified then 99% else 0%
    -- Present content age:
      if (if reformed then acquirer_qualified else personally_qualified)
      then (if age >= 60 and age <= 64 then 90% else 99%)
      else 0%

scope IsdComunitatValencianaInheritanceBusiness:
  assertion accrual_date >= |2026-01-01| and accrual_date <= |2026-12-31|
  assertion collateral_degree >= 0
  assertion (match retirement_age with pattern
    -- Absent: true
    -- Present content age: retired_or_incapacitated and age >= 0)

  # Para el supérstite, ejercicio y fuente de renta se acreditan en el adjudicatario.
  definition family_business_reduction equals
    let reformed equals accrual_date >= |2026-08-11| in
    let rate equals if surviving_spouse_assets_awarded then
      (if spouse_or_descendant and activity_personally_exercised then 99% else 0%)
      else if retired_or_incapacitated then (substitution_rate of reformed, retirement_age,
      acquirer_meets_substitution, recipient_personally_qualifies)
      else if activity_personally_exercised then 99% else 0% in
    if (spouse_or_descendant or ascendant or parent_or_adopter
      or (collateral_degree >= 2 and collateral_degree <= (if reformed then 4 else 3)))
      and main_income_source and retention_met and (if reformed then not substantial_value_loss else true)
    then $1 * ((positive of business_net_value) * rate) else $0.00

  definition agricultural_reduction equals
    let reformed equals accrual_date >= |2026-08-11| in
    let rate equals if surviving_spouse_assets_awarded then
      (if spouse_or_descendant and activity_personally_exercised then 99% else 0%)
      else if retired_or_incapacitated then (substitution_rate of reformed, retirement_age,
      acquirer_meets_substitution, recipient_personally_qualifies)
      else if activity_personally_exercised then 99% else 0% in
    if (spouse_or_descendant or ascendant or parent_or_adopter
      or (collateral_degree >= 2 and collateral_degree <= (if reformed then 4 else 3)))
      and agricultural_business and not main_income_source and retention_met
    then $1 * ((positive of business_net_value) * rate) else $0.00

scope IsdComunitatValencianaInheritanceShares:
  assertion accrual_date >= |2026-01-01| and accrual_date <= |2026-12-31|
  assertion collateral_degree >= 0
  assertion (match retirement_age with pattern
    -- Absent: true
    -- Present content age: retired_or_incapacitated and age >= 0)
  assertion individual_participation >= 0.0 and individual_participation <= 1.0
  assertion family_participation >= 0.0 and family_participation <= 1.0
  assertion legacy_passive_assets_share >= 0.0 and legacy_passive_assets_share <= 1.0

  # El grupo de cómputo de capital y el parentesco del adquirente son hechos distintos.
  definition share_reduction equals
    let reformed equals accrual_date >= |2026-08-11| in
    let eligible_entity equals if reformed then operating_business and not substantial_value_loss
      else legacy_passive_assets_share <= 50% in
    let participation_met equals if joint_holding then family_participation >= 20%
      else individual_participation >= 5% in
    let ordinary_rate equals if management_exercised and main_income_source then 99% else 0% in
    let rate equals if joint_holding then ordinary_rate
      else if retired_or_incapacitated then (substitution_rate of reformed, retirement_age,
      acquirer_meets_substitution, recipient_personally_qualifies)
      else ordinary_rate in
    if (spouse_or_descendant or ascendant or parent_or_adopter
      or (collateral_degree >= 2 and collateral_degree <= (if reformed then 4 else 3)))
      and eligible_entity and participation_met and retention_met
    then $1 * ((positive of share_value) * rate
      * (business_share of eligible_assets_net_of_debt, entity_net_equity))
    else $0.00
```
