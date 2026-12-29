> Module Isd_comunitat_valenciana_donation_business

# W8-CV-04 · ISD 2026 · Comunitat Valenciana · donaciones · empresa, participaciones y agricultura

```catala-metadata
declaration scope IsdComunitatValencianaDonationBusiness:
  input accrual_date content date
  input spouse_or_descendant content boolean
  input ascendant content boolean
  input parent_or_adopter content boolean
  input collateral_degree content integer
  input no_descendants content boolean
  input child_or_adopted content boolean
  input no_children content boolean
  input grandchild_of_predeceased_child content boolean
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

declaration scope IsdComunitatValencianaDonationShares:
  input accrual_date content date
  input spouse_or_descendant content boolean
  input ascendant content boolean
  input parent_or_adopter content boolean
  input collateral_degree content integer
  input no_descendants content boolean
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

## CCAA_COMUNITAT_VALENCIANA 10 bis.1 · sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:1137-1177

###### Artículo 10 bis. Reducciones en transmisiones inter vivos.

Para el cálculo de la base liquidable del Impuesto sobre Sucesiones y Donaciones, en las transmisiones inter vivos resultarán aplicables las siguientes reducciones:

1\. Con el carácter de reducciones análogas a las aprobadas por el Estado con la misma finalidad:

a) En los casos de transmisiones de una empresa individual o de un negocio profesional a favor del cónyuge, descendientes o adoptados o, cuando no existan descendientes o adoptados, a favor del cónyuge, ascendientes, adoptantes, o parientes colaterales hasta el cuarto grado del donante, se aplicará a la base imponible una reducción del 99 por 100 del valor neto de los elementos patrimoniales afectos a la empresa o al negocio, siempre que se cumplan los siguientes requisitos:

1.º) Que la actividad se ejerza por el donante de forma habitual, personal y directa.

2.º) Que dicha actividad constituya la mayor fuente de renta del donante, entendiendo por tal la que proporcione un importe superior de los rendimientos del trabajo o de las actividades económicas.

A tal efecto, no se tendrán en cuenta, siempre que se cumplan las condiciones en cada caso establecidas, todas aquellas remuneraciones que traigan causa de las participaciones del donante que disfruten de reducción en el impuesto.

Cuando un mismo donante ejerza dos o más actividades de forma habitual, personal y directa, la reducción alcanzará a todos los bienes y derechos afectos a las mismas, considerándose que su mayor fuente de renta a estos efectos viene determinada por el conjunto de los rendimientos de todas ellas.

3.º) Que durante los cinco años siguientes a la fecha de la donación, el donatario mantenga en actividad los elementos patrimoniales afectos a la empresa o al negocio adquiridos, salvo que falleciera dentro de este plazo. Asimismo, el donatario no podrá realizar actos de disposición u operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

En el caso de no cumplirse el citado plazo, deberá abonarse la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora.

En el caso de que el donante se encontrara jubilado de la actividad de la empresa o negocio o en situación de incapacidad permanente absoluta o gran invalidez reconocida en el momento de la donación, los requisitos anteriores se habrán de cumplir por alguno de los donatarios incluidos en el primer párrafo de la presente letra. Si, en el momento de la jubilación, el donante hubiera cumplido los 65 años, la reducción aplicable será la general del 99 por 100, siendo del 90 por 100 si, en aquel momento, el donante tuviera entre 60 y 64 años cumplidos.

b) En los casos de transmisiones de participaciones en entidades a favor del cónyuge, descendientes o adoptados o, cuando no existan descendientes o adoptados, a favor del cónyuge, ascendientes, adoptantes, o parientes colaterales hasta el cuarto grado del donante, se aplicará a la base imponible una reducción del 99 por 100 del valor de las participaciones, siempre que se cumplan los siguientes requisitos:

1.º) Que la entidad, sea o no societaria, no tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de conformidad con lo establecido en el artículo 4.Ocho.Dos.a de la Ley 19/1991, del Impuesto sobre el Patrimonio.

2.º) Que la participación del donante en el capital de la entidad sea al menos del 5 por 100 computado de forma individual, o del 20 por 100 conjuntamente con su cónyuge, ascendientes o adoptantes, descendientes o adoptados, o colaterales hasta el cuarto grado, ya tenga su origen el parentesco en la consanguinidad, en la afinidad o en la adopción.

3.º) Que el donante o, en el caso de participación conjunta, alguna de las personas del grupo familiar a que se refiere el ordinal anterior, ejerzan efectivamente funciones de dirección en la entidad.

4.º) Que la retribución que perciba por ello suponga la mayor fuente de renta, entendiendo por tal la que proporcione un importe superior de los rendimientos del trabajo o de las actividades económicas.

A tales efectos, no se tendrán en cuenta los rendimientos de las actividades económicas cuyos bienes y derechos afectos disfruten de reducción en el impuesto, y, cuando un mismo donante sea directamente titular de participaciones en varias entidades, y en ellas concurran los requisitos 1.º, 2.º y 3.º, el cálculo de la mayor fuente de renta del mismo se efectuará de forma separada para cada una de dichas entidades, no incluyéndose los rendimientos derivados de las funciones de dirección en las otras entidades.

5.º) Que el donatario mantenga las participaciones durante los cinco años siguientes a la fecha de la donación, salvo que falleciera dentro de este plazo. Asimismo, el donatario no podrá realizar actos de disposición u operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

En el caso de no cumplirse el requisito de permanencia patrimonial de las participaciones, deberá abonarse la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada, así como los intereses de demora.

En el caso de participación individual, si el donante se encontrara jubilado o en situación de incapacidad permanente absoluta o gran invalidez reconocida en el momento de la donación, los requisitos anteriores se habrán de cumplir por alguno de los donatarios incluidos en el primer párrafo de la presente letra. Si, en el momento de la jubilación, el donante hubiera cumplido los 65 años, la reducción aplicable será la general del 99 por 100, siendo del 90 por 100 si, en aquel momento, el donante tuviera entre 60 y 64 años cumplidos.

El importe de la reducción solo alcanzará al valor de las participaciones, en la parte que corresponda a la proporción existente entre los activos necesarios para el ejercicio de la actividad empresarial o profesional, minorados en el importe de las deudas derivadas de la misma, y el valor del patrimonio neto de la entidad, aplicándose estas mismas reglas en la valoración de las participaciones de entidades participadas para determinar el valor de las de su entidad tenedora.

## CCAA_COMUNITAT_VALENCIANA 10 bis.2.c · sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:1209-1217

c) En el supuesto de transmisión de una empresa individual agrícola a favor del cónyuge, descendientes o adoptados o, cuando no existan descendientes o adoptados, a favor del cónyuge, ascendientes, adoptantes, o parientes colaterales hasta el cuarto grado del donante, la base imponible del impuesto se reducirá en el 99 por 100 del valor neto de los elementos patrimoniales afectos a la empresa transmitida, siempre que se cumplan, simultáneamente, los siguientes requisitos:

1.º) Que la actividad no constituya la principal fuente de renta del donante;

2.º) Que el donante haya ejercido dicha actividad de forma habitual, personal y directa;

3.º) Que la empresa, por esta vía adquirida, se mantenga en el patrimonio del adquirente durante los cinco años siguientes a la donación, salvo que aquel fallezca dentro de dicho plazo. En caso de no cumplirse este requisito, deberá pagarse la parte del impuesto que se hubiera dejado de ingresar como consecuencia de la reducción practicada, así como sus intereses de demora.

En el caso de que el donante se encontrara jubilado de la actividad empresarial agrícola o en situación de incapacidad permanente absoluta o gran invalidez reconocida en el momento de la donación, dicha actividad deberá haberse ejercido de forma habitual, personal y directa por cualquiera de los donatarios incluidos en el primer párrafo de la presente letra. Si, en el momento de la jubilación, el donante hubiera cumplido los 65 años, la reducción aplicable será la general del 99 por 100, siendo del 90 por 100 si, en aquel momento, el donante tuviera entre 60 y 64 años cumplidos.

## Hasta el 10 de agosto de 2026 · ADR 082

sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.pre-2026-08-11.md · 3b8962d8c79947f3962291150da88984d730bbf0

### Líneas 1125–1161

3.º En el supuesto de transmisión de una empresa individual agrícola a favor de los hijos o adoptados o, cuando no existan hijos o adoptados, de los padres o adoptantes del donante, la base imponible del impuesto se reducirá en el 99 por 100 del valor neto de los elementos patrimoniales afectos a la empresa transmitida, siempre que se cumplan, simultáneamente, los siguientes requisitos: 1) Que la actividad no constituya la principal fuente de renta del donante; 2) Que el donante haya ejercido dicha actividad de forma habitual, personal y directa; 3) Que la empresa, por esta vía adquirida, se mantenga en el patrimonio del adquirente durante los cinco años siguientes a la donación, salvo que aquel fallezca dentro de dicho plazo.

Esta misma reducción se aplicará a los nietos, con los mismos requisitos, siempre que su progenitor, que era hijo del donante, hubiera fallecido con anterioridad al momento del devengo.

En el caso de que el donante se encontrara jubilado de la actividad empresarial agrícola en el momento de la donación, dicha actividad deberá haberse ejercido de forma habitual, personal y directa por el donatario. En tal caso, la reducción se aplicará únicamente al donatario que ejerza la actividad y que cumpla los demás requisitos establecidos con carácter general. Si, en el momento de la jubilación, el donante hubiera cumplido los 65 años, la reducción aplicable será la general del 99 por 100, siendo del 90 por 100 si, en aquel momento, el donante tuviera entre 60 y 64 años cumplidos.

En caso de no cumplirse el requisito al que se refiere el epígrafe 4 del primer párrafo de este apartado, deberá pagarse la parte del impuesto que se hubiera dejado de ingresar como consecuencia de la reducción practicada, así como sus intereses de demora.

4.º En los casos de transmisiones de una empresa individual o de un negocio profesional a favor del cónyuge, descendientes o adoptados, o, cuando no existan descendientes o adoptados, a favor del cónyuge, de los padres o adoptantes, se aplicará a la base imponible una reducción del 99 por 100 del valor neto de los elementos patrimoniales afectos a la empresa o al negocio, siempre que se mantenga por el adquirente en actividad durante un periodo de cinco años a partir de la donación, salvo que el donatario falleciera dentro de dicho periodo.

En el caso de no cumplirse el plazo de permanencia en actividad a que se refiere el párrafo anterior, deberá abonarse la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada, así como los intereses de demora.

Esta reducción será de aplicación siempre que concurran los siguientes requisitos:

a) Que la actividad se ejerza por el donante de forma habitual, personal y directa.

b) Que dicha actividad constituya la mayor fuente de renta del donante, entendiendo por tal la que proporcione un importe superior de los rendimientos del trabajo o de las actividades económicas. A tal efecto, no se tendrán en cuenta, siempre que se cumplan las condiciones en cada caso establecidas, todas aquellas remuneraciones que traigan causa de las participaciones del donante que disfruten de reducción conforme a lo establecido en el apartado 5.º de este artículo.

Cuando un mismo donante ejerza dos o más actividades de forma habitual, personal y directa, la reducción alcanzará a todos los bienes y derechos afectos a las mismas, considerándose que su mayor fuente de renta a estos efectos viene determinada por el conjunto de los rendimientos de todas ellas.

En el caso de que el donante se encontrara jubilado de la actividad de la empresa o negocio en el momento de la donación, los requisitos a los que hacen referencia las letras anteriores se habrán de cumplir por el donatario, aplicándose la reducción únicamente al que cumpla tales requisitos. Si, en el momento de la jubilación, el donante hubiera cumplido los 65 años, la reducción aplicable será la general del 99 por 100, siendo del 90 por 100 si, en aquel momento, el donante tuviera entre 60 y 64 años cumplidos.

5.º En los casos de transmisiones de participaciones en entidades a favor del cónyuge, descendientes o adoptados, o, cuando no existan descendientes o adoptados, a favor del cónyuge, de los padres o adoptantes, se aplicará a la base imponible una reducción del 99 por 100 del valor de las participaciones, en la parte que corresponda a la proporción existente entre los activos necesarios para el ejercicio de la actividad empresarial o profesional, minorados con el importe de las deudas que derivan del mismo, y el valor del patrimonio neto de la entidad, siempre que las mismas se mantengan por el adquirente durante un periodo de cinco años a partir de la donación, salvo que el donatario falleciera, a su vez, dentro de dicho periodo. En el caso de no cumplirse el requisito de permanencia patrimonial de las participaciones, deberá abonarse la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada, así como los intereses de demora.

Esta reducción será de aplicación siempre que concurran los siguientes requisitos:

a) Que la entidad no tenga por actividad principal la gestión de un patrimonio inmobiliario o mobiliario. A estos efectos, se entenderá que una entidad tiene esta finalidad cuando más de la mitad de su activo sean bienes inmuebles que no se encuentren afectos al desarrollo de actividades económicas de carácter empresarial o sean valores.

b) **(Suprimido).**

c) Que la participación del donante en el capital de la entidad sea, al menos, del 5 por 100 de forma individual, o del 20 por 100 de forma conjunta con sus ascendientes, descendientes, cónyuge o colaterales hasta el segundo grado, ya tenga el parentesco su origen en la consanguinidad, en la afinidad o en la adopción.

d) Que el donante o, en el caso de participación conjunta, alguna de las personas del grupo familiar a que se refiere el punto anterior, ejerzan efectivamente funciones de dirección en la entidad y que la retribución que perciba por ello suponga la mayor fuente de renta, entendiendo por tal la que proporcione un importe superior de los rendimientos del trabajo o de las actividades económicas.

En el caso de participación individual del donante, si este se encontrase jubilado en el momento de la donación, el requisito previsto en esta letra deberá cumplirse por el donatario. En tal caso, la reducción se aplicará únicamente a los donatarios que cumplan tal requisito. Si, en el momento de la jubilación, el donante hubiera cumplido los 65 años, la reducción aplicable será la general del 99 por 100, siendo del 90 por 100 si, en aquel momento, el donante tuviera entre 60 y 64 años cumplidos.

A tales efectos, no se tendrán en cuenta los rendimientos de las actividades económicas cuyos bienes y derechos afectos disfruten de reducción en el impuesto, y, cuando un mismo donante sea directamente titular de participaciones en varias entidades, y en ellas concurran las restantes condiciones exigidas por las letras anteriores, el cálculo de la mayor fuente de renta del mismo se efectuará de forma separada para cada una de dichas entidades, no incluyéndose los rendimientos derivados de las funciones de dirección en las otras entidades.

## W8-CV-04 · ADR 082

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

scope IsdComunitatValencianaDonationBusiness:
  assertion accrual_date >= |2026-01-01| and accrual_date <= |2026-12-31|
  assertion collateral_degree >= 0
  assertion (match retirement_age with pattern
    -- Absent: true
    -- Present content age: retired_or_incapacitated and age >= 0)

  definition family_business_reduction equals
    let reformed equals accrual_date >= |2026-08-11| in
    let rate equals if retired_or_incapacitated then (substitution_rate of reformed, retirement_age,
      acquirer_meets_substitution, recipient_personally_qualifies)
      else if activity_personally_exercised then 99% else 0% in
    if (spouse_or_descendant or (no_descendants and
      (parent_or_adopter or (reformed and (ascendant
        or (collateral_degree >= 2 and collateral_degree <= 4))))))
      and main_income_source and retention_met and (if reformed then not substantial_value_loss else true)
    then $1 * ((positive of business_net_value) * rate) else $0.00

  definition agricultural_reduction equals
    let reformed equals accrual_date >= |2026-08-11| in
    let rate equals if retired_or_incapacitated then (substitution_rate of reformed, retirement_age,
      acquirer_meets_substitution, recipient_personally_qualifies)
      else if activity_personally_exercised then 99% else 0% in
    if (if reformed then (spouse_or_descendant or (no_descendants and
      (parent_or_adopter or (reformed and (ascendant
        or (collateral_degree >= 2 and collateral_degree <= 4))))))
      else child_or_adopted or (no_children and parent_or_adopter)
        or grandchild_of_predeceased_child)
      and agricultural_business and not main_income_source and retention_met
    then $1 * ((positive of business_net_value) * rate) else $0.00

scope IsdComunitatValencianaDonationShares:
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
    if (spouse_or_descendant or (no_descendants and
      (parent_or_adopter or (reformed and (ascendant
        or (collateral_degree >= 2 and collateral_degree <= 4))))))
      and eligible_entity and participation_met and retention_met
    then $1 * ((positive of share_value) * rate
      * (business_share of eligible_assets_net_of_debt, entity_net_equity))
    else $0.00
```
