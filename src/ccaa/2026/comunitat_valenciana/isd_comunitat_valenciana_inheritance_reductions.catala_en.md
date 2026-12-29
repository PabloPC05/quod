> Module Isd_comunitat_valenciana_inheritance_reductions
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CV-05 · ISD 2026 · Comunitat Valenciana · sucesiones · mejoras personales, vivienda y cultura

```catala-metadata
declaration scope IsdComunitatValencianaInheritanceReductions:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input accrual_date content date
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input permanent_mental_disability content boolean
  input completed_age content integer
  input taxable_base content money
  input state_relationship_reduction content money
  input life_insurance_reduction content money
  input state_business_reduction content money
  input habitual_home_value content money
  input collateral_relative content boolean
  input cohabitation_years content integer
  input home_retention_met content boolean
  input home_direct_relative_or_spouse content boolean
  input cultural_assets_value content money
  input registered_by_deadline content boolean
  input eligible_free_cultural_assignment content boolean
  input assignment_years content decimal
  input family_business_reduction content money
  input share_reduction content money
  input agricultural_reduction content money
  input other_compatible_reductions content money
  input accumulated_previous_taxable_bases content money
  output relationship_reduction content money
  output disability_reduction content money
  output habitual_home_reduction content money
  output cultural_reduction content money
  output reduced_taxable_base content money
  output theoretical_taxable_base content money
```

## CCAA_COMUNITAT_VALENCIANA 10 · sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:1017-1099

###### Artículo 10. Reducciones en transmisiones mortis causa.

Para el cálculo de la base liquidable del Impuesto sobre Sucesiones y Donaciones, en las transmisiones mortis causa resultarán aplicables las siguientes reducciones:

1\. Con el carácter de reducciones análogas a las aprobadas por el Estado con la misma finalidad:

a) La que corresponda de las incluidas en los grupos siguientes:

– Grupo I: adquisiciones por descendientes y adoptados menores de 21 años, 100.000 euros, más 8.000 euros por cada año menos de 21 que tenga el causahabiente, sin que la reducción pueda exceder de 156.000 euros.

– Grupo II: adquisiciones por descendientes y adoptados de 21 o más años, cónyuges, ascendientes y adoptantes, 100.000 euros.

b) En las adquisiciones por personas con un grado de discapacidad igual o superior al 33 por 100, se aplicará una reducción de 120.000 euros, además de la que pudiera corresponder en función del grado de parentesco con el causante. En las adquisiciones por personas con un grado de discapacidad igual o superior al 65 por 100, o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 por 100, la reducción antes citada será de 240.000 euros.

c) En las adquisiciones de la vivienda habitual del causante, se aplicará, con el límite de 150.000 euros para cada sujeto pasivo, una reducción del 95 por 100 del valor de dicha vivienda, siempre que los causahabientes sean el cónyuge, ascendientes o descendientes de aquel, o bien pariente colateral mayor de sesenta y cinco años de edad que hubiese convivido con el causante durante los dos años anteriores al fallecimiento, y que la adquisición se mantenga durante los cinco años siguientes al fallecimiento del causante, salvo que falleciera el adquirente dentro de ese plazo.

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

b) En los supuestos de transmisiones de bienes del patrimonio cultural valenciano resultará aplicable una reducción para aquéllos inscritos en el Registro general de bienes de interés cultural, en el Inventario general del patrimonio cultural valenciano, o que antes de finalizar el plazo para presentar la declaración por este impuesto se inscriban en cualquiera de estos registros, siempre que sean cedidos para su exposición en las siguientes condiciones:

1.º) Que la cesión se efectúe a favor de la Generalitat y las entidades locales de la Comunitat Valenciana; los entes del sector público de la Generalitat y de las entidades locales; las universidades públicas, los centros superiores de enseñanzas artísticas públicos y los centros de investigación de la Comunitat Valenciana, y las entidades sin fines lucrativos reguladas en los apartados a y b del artículo 2 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, siempre que persigan fines de naturaleza exclusivamente cultural y se hallen inscritas en los correspondientes registros de la Comunitat Valenciana.

2.º) Que la cesión se efectúe gratuitamente.

3.º) Que el bien se destine a los fines culturales propios de la entidad donataria.

La reducción será, en función del periodo de cesión del bien, del siguiente porcentaje del valor del mismo:

– Del 95 por 100, para cesiones de más de 20 años.

– Del 75 por 100, para cesiones de más de 10 años.

– Del 50 por 100, para cesiones de más de 5 años.

## Hasta el 10 de agosto de 2026 · ADR 082

sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.pre-2026-08-11.md · 3b8962d8c79947f3962291150da88984d730bbf0

### Líneas 993–1059

###### Artículo 10. Reducciones en transmisiones mortis causa.

Para el cálculo de la base liquidable del Impuesto sobre Sucesiones y Donaciones, en las transmisiones mortis causa resultarán aplicables las siguientes reducciones:

Uno. Con el carácter de reducciones análogas a las aprobadas por el Estado con la misma finalidad:

a) La que corresponda de las incluidas en los grupos siguientes:

– Grupo I: adquisiciones por descendientes y adoptados menores de 21 años, 100.000 euros, más 8.000 euros por cada año menos de 21 que tenga el causahabiente, sin que la reducción pueda exceder de 156.000 euros.

– Grupo II: adquisiciones por descendientes y adoptados de 21 o más años, cónyuges, ascendientes y adoptantes, 100.000 euros.

b) En las adquisiciones por personas con un grado de discapacidad igual o superior al 33%, se aplicará una reducción de 120.000 euros, además de la que pudiera corresponder en función del grado de parentesco con el causante. En las adquisiciones por personas con un grado de discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33%, la reducción antes citada será de 240.000 euros.

c) En las adquisiciones de la vivienda habitual del causante, se aplicará, con el límite de 150.000 euros para cada sujeto pasivo, una reducción del 95 por 100 del valor de dicha vivienda, siempre que los causahabientes sean el cónyuge, ascendientes o descendientes de aquel, o bien pariente colateral mayor de sesenta y cinco años que hubiese convivido con el causante durante los dos años anteriores al fallecimiento, y que la adquisición se mantenga durante los cinco años siguientes al fallecimiento del causante, salvo que falleciera el adquirente dentro de ese plazo.

Dos. Por circunstancias propias de la Comunitat Valenciana, y sin perjuicio de la aplicación de las reducciones previstas en el artículo 20.2 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, y de las demás reducciones reguladas en las leyes especiales:

1.º En el supuesto de transmisión de una empresa individual agrícola a favor del cónyuge, descendientes, adoptados, ascendientes, adoptantes y parientes colaterales, hasta el tercer grado, del causante, la base imponible del impuesto se reducirá en el 99 por 100 del valor neto de los elementos patrimoniales afectos a la empresa transmitida, siempre que se cumplan, simultáneamente, los siguientes requisitos: 1) Que la actividad no constituya la principal fuente de renta del causante; 2) Que el causante haya ejercido dicha actividad de forma habitual, personal y directa; 3) Que la empresa, por esta vía adquirida, se mantenga en el patrimonio del adquirente durante los cinco años siguientes al fallecimiento del causante, salvo que aquel fallezca, a su vez, dentro de dicho plazo.

También se aplicará la mencionada reducción respecto del valor neto de los bienes del causante afectos al desarrollo de la actividad empresarial agrícola del cónyuge sobreviviente, por la parte en que resulte adjudicatario de aquellos con sujeción a lo dispuesto en el artículo 27 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones. En tal caso, los requisitos a los que hacen referencia los números 1 al 4 anteriores se habrán de cumplir por el cónyuge adjudicatario.

En el caso de que el causante se encontrara jubilado de la actividad empresarial agrícola en el momento de su fallecimiento, dicha actividad deberá haberse ejercido de forma habitual, personal y directa por alguno de sus parientes adquirentes de la empresa. En tal caso, la reducción se aplicará únicamente al pariente que ejerza la actividad y que cumpla los demás requisitos establecidos con carácter general, y por la parte en que resulte adjudicatario en la herencia con sujeción a lo dispuesto en el artículo 27 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones. Si, en el momento de la jubilación, el causante hubiera cumplido los 65 años, la reducción aplicable será la general del 99 por 100, siendo del 90 por 100 si, en aquel momento, el causante tuviera entre 60 y 64 años cumplidos.

En caso de no cumplirse el requisito al que se refiere el apartado 3 del primer párrafo anterior, deberá pagarse la parte del impuesto que se hubiera dejado de ingresar como consecuencia de la reducción practicada, así como sus intereses de demora.

2.º En los supuestos de transmisiones de bienes del patrimonio cultural valenciano resultará aplicable una reducción para aquéllos inscritos en el Registro General de Bienes de Interés Cultural, en el Inventario General del Patrimonio Cultural Valenciano, o que antes de finalizar el plazo para presentar la declaración por este impuesto se inscriban en cualquiera de estos registros, siempre que sean cedidos para su exposición en las siguientes condiciones: 1) Que la cesión se efectúe a favor de la Generalitat y las entidades locales de la Comunitat Valenciana; los entes del sector público de la Generalitat y de las entidades locales; las universidades publicas, los centros superiores de enseñanzas artísticas públicos y los centros de investigación de la Comunitat Valenciana, y las entidades sin fines lucrativos reguladas en los apartados a) y b) del artículo 2 de la Ley 49/2002, de 23 de diciembre, de Régimen Fiscal de las Entidades sin Fines Lucrativos y de los Incentivos Fiscales al Mecenazgo, siempre que persigan fines de naturaleza exclusivamente cultural y se hallen inscritas en los correspondientes registros de la Comunitat Valenciana. 2) Que la cesión se efectúe gratuitamente. 3) Que el bien se destine a los fines culturales propios de la entidad donataria.

La reducción será, en función del periodo de cesión del bien, del siguiente porcentaje del valor del mismo:

– Del 95 por 100, para cesiones de más de 20 años.

– Del 75 por 100, para cesiones de más de 10 años.

– Del 50 por 100, para cesiones de más de 5 años.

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

## W8-CV-05 · ADR 082

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

declaration descendant_limit content decimal
  depends on age content integer
  equals Decimal.min of 156000.0, (100000.0 + 8000.0 * (decimal of (Integer.max of 0, (21 - age))))

declaration temporary_rate content decimal
  depends on years_assigned content decimal
  equals if years_assigned > 20.0 then 95%
    else if years_assigned > 10.0 then 75%
    else if years_assigned > 5.0 then 50% else 0%

declaration home_amount content decimal
  depends on home_value content money, retained content boolean, direct_family content boolean,
    collateral content boolean, age content integer, years_together content integer
  equals
    if retained and (direct_family or (collateral and age > 65 and years_together >= 2))
    then Decimal.min of 150000.0, ((positive of home_value) * 95%) else 0.0

declaration cultural_amount content decimal
  depends on asset_value content money, registered content boolean, assigned content boolean,
    years_assigned content decimal
  equals if registered and assigned
    then (positive of asset_value) * (temporary_rate of years_assigned) else 0.0

scope IsdComunitatValencianaInheritanceReductions:
  assertion accrual_date >= |2026-01-01| and accrual_date <= |2026-12-31|
  assertion completed_age >= 0 and cohabitation_years >= 0 and assignment_years >= 0.0

  label state_kinship
  definition relationship_reduction equals Money.max of $0.00, state_relationship_reduction
  exception state_kinship
  definition relationship_reduction under condition relationship_group = GroupI
  consequence equals $1 * (descendant_limit of completed_age)
  exception state_kinship
  definition relationship_reduction under condition relationship_group = GroupII
  consequence equals $100,000.00

  label ordinary_disability
  definition disability_reduction equals if taxpayer_disability_level = Between33And65
    then $120,000.00 else $0.00
  exception ordinary_disability
  definition disability_reduction
  under condition taxpayer_disability_level = AtLeast65 or permanent_mental_disability
  consequence equals $240,000.00

  definition habitual_home_reduction equals
    $1 * (home_amount of habitual_home_value, home_retention_met, home_direct_relative_or_spouse,
      collateral_relative, completed_age, cohabitation_years)

  definition cultural_reduction equals
    $1 * (cultural_amount of cultural_assets_value, registered_by_deadline,
      eligible_free_cultural_assignment, assignment_years)

  definition reduced_taxable_base equals
    let state_amount equals if accrual_date < |2026-08-11|
      then positive of state_business_reduction else 0.0 in
    let balance equals (decimal of taxable_base) - state_amount
      - (positive of family_business_reduction) - (positive of share_reduction)
      - (positive of agricultural_reduction) - (positive of other_compatible_reductions)
      - (decimal of relationship_reduction) - (decimal of disability_reduction)
      - (positive of life_insurance_reduction)
      - (home_amount of habitual_home_value, home_retention_met, home_direct_relative_or_spouse,
        collateral_relative, completed_age, cohabitation_years)
      - (cultural_amount of cultural_assets_value, registered_by_deadline,
        eligible_free_cultural_assignment, assignment_years) in
    $1 * (Decimal.max of 0.0, balance)

  definition theoretical_taxable_base equals
    $1 * ((decimal of reduced_taxable_base) + (positive of accumulated_previous_taxable_bases))
```
