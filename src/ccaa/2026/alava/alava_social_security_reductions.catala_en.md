> Module Alava_social_security_reductions

```catala-metadata
declaration structure AlavaDisabilityPlan:
  data beneficiary_is_taxpayer content boolean
  data physical_or_sensory_percentage content decimal
  data mental_percentage content decimal
  data representative_guardianship content boolean
  data qualified_contributor_and_beneficiary content boolean
  data beneficiary_contributions content money
  data taxpayer_contribution content money
  data total_eligible_third_party_contributions content money

declaration scope AlavaSocialSecurityReductions:
  # Arts. 70 a 72. Entradas tras límites financieros, sin duplicar aportaciones ni beneficiarios.
  input personal_contributions content money
  input capital_benefit_limited_contributions content money
  input integrated_capital_benefit_limit content money
  input employment_contributions content money
  input entrepreneur_contributions content money
  input proportional_contributions content boolean
  input self_employed_contributions content money
  input retired_before_period content boolean
  input spouse_general_income content money
  input spouse_contributions content money
  input spouse_retired_before_period content boolean
  input prior_personal_excess content money
  input prior_employment_excess content money
  input prior_self_employed_excess content money
  input prior_spouse_excess content money
  input retired_at_accrual content boolean
  input spouse_retired_at_accrual content boolean
  input disability_plans content list of AlavaDisabilityPlan
  output employment_plan_reduction content money
  output personal_plan_reduction content money
  output spouse_reduction content money
  output social_security_reduction content money
  output disabled_person_reduction content money
```

## NF-33-2013 · 2153-2245

Artículo 70. Reducciones por aportaciones y contribuciones a sistemas de previsión social.

1. Podrán reducirse de la base imponible general las siguientes aportaciones y contribuciones a sistemas de previsión social:

1º. (16) Las aportaciones realizadas por las socias y los socios de las entidades de previsión social voluntaria que tengan por objeto la cobertura de las contingencias a que hace referencia el apartado 1 del artículo 24 de la Ley 5/2012, de 23 de febrero, sobre Entidades de Previsión Social Voluntaria, y el desempleo para las socias trabajadoras y los socios trabajadores, incluyendo las contribuciones de la socia protectora y del socio protector que les hubiesen sido imputadas en concepto de rendimiento del trabajo.

2º. Las aportaciones realizadas por los partícipes a planes de pensiones, incluyendo las contribuciones del promotor que les hubiesen sido imputadas en concepto de rendimiento del trabajo.

3º. (20) Las aportaciones realizadas por las o los partícipes a los planes de pensiones regulados en la Directiva (UE) 2016/2341 del Parlamento Europeo y del Consejo, de 14 de diciembre de 2016, relativa a las actividades y la supervisión de los fondos de pensiones de empleo, incluidas las contribuciones efectuadas por las empresas promotoras, siempre que se cumplan los siguientes requisitos:

a) Que las contribuciones se imputen fiscalmente al partícipe a quien se vincula la prestación.

b) Que se transmita al partícipe de forma irrevocable el derecho a la percepción de la prestación futura.

c) Que se transmita al partícipe la titularidad de los recursos en que consista dicha contribución.

d) Las contingencias cubiertas deberán ser las previstas en el artículo 8.6 del Texto Refundido de la Ley de regulación de los Planes y Fondos de pensiones, aprobado por el Real Decreto Legislativo 1/2002, de 29 de noviembre.

4º. Las aportaciones y contribuciones a mutualidades de previsión social que cumplan los siguientes requisitos:

a) Requisitos subjetivos:

1.º Las cantidades abonadas en virtud de contratos de seguro concertados con mutualidades de previsión social por profesionales no integrados en alguno de los regímenes de la Seguridad Social, por sus cónyuges o parejas de hecho y familiares consanguíneos en primer grado, así como por los trabajadores de las citadas mutualidades, en la parte que tenga por objeto la cobertura de las contingencias previstas en el apartado 6 del artículo 8 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre, siempre que no hayan tenido la consideración de gasto deducible para hallar los rendimientos netos de actividades económicas, en los términos que prevé el segundo párrafo de la regla 1ª del artículo 27 de la presente Norma Foral.

2.º Las cantidades abonadas en virtud de contratos de seguro concertados con mutualidades de previsión social por profesionales o empresarios individuales integrados en cualquiera de los regímenes de la Seguridad Social, por sus cónyuges o parejas de hecho y familiares consanguíneos en primer grado, así como por los trabajadores de las citadas mutualidades, en la parte que tenga por objeto la cobertura de las contingencias previstas en el apartado 6 del artículo 8 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre.

3.º Las cantidades abonadas en virtud de contratos de seguro concertados con mutualidades de previsión social por trabajadores por cuenta ajena o socios trabajadores, incluidas las contribuciones del promotor que les hubiesen sido imputadas en concepto de rendimientos del trabajo, cuando se efectúen de acuerdo con lo previsto en la Disposición Adicional Primera del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre, con inclusión del desempleo para los citados socios trabajadores.

b) (29) Los derechos consolidados de las y los mutualistas sólo podrán hacerse efectivos en los supuestos previstos, para los planes de pensiones, en el apartado 8 del artículo 8 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre.

5º. Las primas satisfechas a los planes de previsión asegurados. Los planes de previsión asegurados se definen como contratos de seguro que deben cumplir los siguientes requisitos:

a) El contribuyente deberá ser el tomador, asegurado y beneficiario. No obstante, en el caso de fallecimiento, podrá generar derecho a prestaciones en los términos previstos en el Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre.

b) Las contingencias cubiertas deberán ser, únicamente, las previstas en el apartado 6 del artículo 8 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre, y deberán tener como cobertura principal la de jubilación. Sólo se permitirá la disposición anticipada, total o parcial, en estos contratos en los supuestos previstos en el apartado 8 del artículo 8 del citado texto refundido. En dichos contratos no será de aplicación lo dispuesto en los artículos 97 y 99 de la Ley 50/1980, de 8 de octubre, de Contrato de Seguro.

c) Este tipo de seguros tendrá obligatoriamente que ofrecer una garantía de interés y utilizar técnicas actuariales.

d) En el condicionado de la póliza se hará constar de forma expresa y destacada que se trata de un plan de previsión asegurado.

e) (5) Reglamentariamente se establecerán los requisitos y condiciones para la movilización de la provisión matemática a otro plan de previsión asegurado.

En los aspectos no específicamente regulados en esta Norma Foral y en sus normas de desarrollo, el régimen de las aportaciones, contingencias y prestaciones de estos contratos se regirá por la normativa reguladora de los planes de pensiones, salvo los aspectos financiero-actuariales de las provisiones técnicas correspondientes. En particular, los derechos en un plan de previsión asegurado no podrán ser objeto de embargo, traba judicial o administrativa hasta el momento en que se cause el derecho a la prestación o en que se hagan efectivos en los supuestos de enfermedad grave, desempleo de larga duración o por corresponder a primas abonadas con al menos diez años de antigüedad.

6º. Las aportaciones realizadas por los trabajadores a los planes de previsión social empresarial regulados en la Disposición Adicional Primera del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre, incluyendo las contribuciones del tomador. En todo caso los planes de previsión social empresarial deberán cumplir los siguientes requisitos:

a) Serán de aplicación a este tipo de contratos de seguro los principios de no discriminación, capitalización, irrevocabilidad de aportaciones y atribución de derechos establecidos en el número 1 del artículo 5 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre.

b) La póliza dispondrá las primas que, en cumplimiento del plan de previsión social, deberá satisfacer el tomador, las cuales serán objeto de imputación a los asegurados.

c) En el condicionado de la póliza se hará constar de forma expresa y destacada que se trata de un plan de previsión social empresarial.

d) Reglamentariamente se establecerán los requisitos y condiciones para la movilización de la provisión matemática a otro plan de previsión social empresarial.

e) Lo dispuesto en las letras b) y c) del número 5 anterior.

En los aspectos no específicamente regulados en esta Norma Foral y en sus normas de desarrollo, resultará de aplicación lo dispuesto en el último párrafo del número 5 anterior.

7º. Las primas satisfechas a los seguros privados que cubran exclusivamente el riesgo de dependencia severa o de gran dependencia conforme a lo dispuesto en la Ley 39/2006, de 14 de diciembre, de promoción de la autonomía personal y atención a las personas en situación de dependencia.

(29) Igualmente, las personas que tengan con la o el contribuyente una relación de parentesco en línea directa o colateral hasta el cuarto grado inclusive, o el cónyuge o pareja de hecho de la o del contribuyente, o aquellas personas que tuviesen a la o al contribuyente a su cargo en régimen de tutela o acogimiento, o quienes ejerzan respecto del mismo la curatela con facultades de representación, podrán reducir en su base imponible general las primas satisfechas a estos seguros, teniendo en cuenta el límite de reducción previsto en el artículo siguiente de esta norma foral.

El conjunto de las reducciones practicadas por todas las personas que satisfagan primas a favor de un mismo contribuyente, incluidas las del propio contribuyente, no podrán exceder de 5.000 euros anuales.

A estos efectos, cuando concurran varias primas a favor de un mismo contribuyente, habrán de ser objeto de reducción, las primas satisfechas por el propio contribuyente, y sólo si las mismas no alcanzaran el límite de 5.000 euros señalado, podrán ser objeto de reducción las primas satisfechas por otras personas a su favor en la base imponible general de éstas, la cual se realizará, en su caso, de forma proporcional.

Estas primas no estarán sujetas al Impuesto sobre Sucesiones y Donaciones.

El contrato de seguro deberá cumplir en todo caso lo dispuesto en las letras a) y c) del número 5º anterior.

En los aspectos no específicamente regulados en esta Norma Foral y en sus normas de desarrollo, resultará de aplicación lo dispuesto en el último párrafo del número 5º anterior.

Tratándose de seguros colectivos de dependencia efectuados de acuerdo con lo previsto en la Disposición Adicional Primera del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, como tomador del seguro figurará exclusivamente la empresa y la condición de asegurado y beneficiario corresponderá al trabajador.

Reglamentariamente se desarrollará lo previsto en este apartado.

2. Las prestaciones percibidas de los sistemas de previsión social previstos en los números 1º a 7º del apartado anterior tributarán en su integridad, sin que en ningún caso puedan minorarse en las cuantías correspondientes a los excesos de las aportaciones y contribuciones que no hayan podido ser objeto de reducción.

3. Con independencia de las reducciones realizadas de acuerdo con los límites a que se refiere el artículo siguiente de esta Norma Foral, los contribuyentes cuyo cónyuge o pareja de hecho, no obtenga rentas a integrar en la base imponible general, o las obtenga en cuantía inferior a 8.000 euros anuales, podrán reducir en la base imponible general las aportaciones realizadas a los sistemas de previsión social previstos en este artículo de los que sea socio, partícipe, mutualista o titular dicho cónyuge o pareja de hecho, con el límite máximo de 2.400 euros anuales.

Estas aportaciones no estarán sujetas al Impuesto sobre Sucesiones y Donaciones.

4. (35) Si la o el contribuyente dispusiera de los derechos consolidados, así como de los derechos económicos que se derivan de los diferentes sistemas de previsión social previstos en este artículo, total o parcialmente, en supuestos distintos de los previstos en la normativa de planes y fondos de pensiones o baja voluntaria o forzosa o disolución y liquidación de la entidad, deberá reponer, en los períodos impositivos que correspondan, las reducciones en la base imponible general indebidamente practicadas, mediante las oportunas autoliquidaciones complementarias, con inclusión de los intereses de demora.

Las cantidades percibidas que excedan del importe de las aportaciones realizadas, incluyendo, en su caso, las contribuciones imputadas por la promotora o el promotor, tributarán como rendimiento del trabajo en el período impositivo en que se perciban, excepto cuando sea de aplicación lo dispuesto en la letra e) del artículo 37 de esta Norma Foral.

En el caso de que las cantidades señaladas en el párrafo anterior se perciban en forma de renta, no será de aplicación lo dispuesto en el número 44 del artículo 9 de la presente Norma Foral.

5. No se podrán reducir de la base imponible las aportaciones y contribuciones a sistemas de previsión social a los que se refiere los apartados 1 y 3 anteriores, que se realicen a partir del inicio del período impositivo siguiente a aquél en que los socios, partícipes, mutualistas o asegurados se encuentren en situación de jubilación.

6. Asimismo, respecto de las aportaciones y contribuciones a sistemas de previsión social, a los que se refiere el apartado 1 anterior, que se realicen en el mismo ejercicio en que se cobre una prestación en forma de capital por la contingencia de jubilación o por motivos distintos del acaecimiento de las diferentes contingencias cubiertas o por las situaciones previstas en el apartado 8 del artículo 8 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre, la reducción se verá limitada al importe de las aportaciones realizadas en el ejercicio que se corresponda con las percepciones que se integren efectivamente en la base imponible del mismo. (5)

(20) Lo establecido en este apartado no se aplicará cuando se trate de aportaciones y contribuciones realizadas a planes de pensiones de empleo, a planes de previsión social empresarial, a planes de pensiones regulados en la Directiva (UE) 2016/2341 del Parlamento Europeo y del Consejo, de 14 de diciembre de 2016, relativa a las actividades y la supervisión de los fondos de pensiones de empleo, a mutualidades de previsión social o a entidades de previsión social de empleo, ni a las aportaciones a que se refieren el apartado 3 de este artículo y el artículo 72 de esta Norma Foral.

## NF-33-2013 · 2247-2251

Artículo 71. Límites de reducción por aportaciones y contribuciones a sistemas de previsión social.

1. (35) (36) Sin perjuicio de los límites financieros establecidos en su normativa específica, los límites de las reducciones por aportaciones y contribuciones a sistemas de previsión social serán los siguientes:

a) 5.000,00 euros anuales para la suma de las aportaciones realizadas a sistemas de previsión social a que se refiere el artículo anterior y distintos de los previstos en las letras siguientes, realizadas por las personas socias, partícipes, mutualistas o aseguradas.

## NF-28-2026 · 131-131

Tercero. Con efectos desde el 1 de enero de 2026, se introducen las siguientes modificaciones en la Norma Foral 33/2013, de 27 de noviembre, del Impuesto sobre la Renta de las Personas Físicas:

## NF-28-2026 · 506-519

Dieciséis. Se modifica la letra b) del apartado 1 del artículo 71, que queda redactada como sigue:

| www.araba.eus | 2026-03706 |
| D.L.: VI-1/1958 ISSN: 2254-8432 | 18/77 |

BOLETÍN OFICIAL DEL TERRITORIO HISTÓRICO DE ÁLAVA martes, 22 de diciembre de 2026 • Núm. 148

“b) 10.000,00 euros anuales para la suma de las contribuciones empresariales realizadas por las socias y los socios protectores, promotores de planes de pensiones de empleo a que se refieren los números 2.º y 3.º del apartado 1 del artículo anterior, mutualidades de previsión social que actúen como instrumento de previsión social empresarial, tomadora o tomador en los planes de previsión social empresarial o seguros colectivos de dependencia a favor de las personas socias, partícipes, mutualistas o aseguradas e imputadas a las mismas, así como de las aportaciones efectuadas por dichas personas socias, partícipes, aseguradas o mutualistas a los referidos sistemas de previsión social, sean estas aportaciones acordadas en negociación colectiva, deriven del reglamento del plan en el caso de personas socias trabajadoras o de trabajo de sociedades cooperativas y laborales o resulten de una decisión de la persona trabajadora.

Las aportaciones propias que la empresaria o el empresario individual, o la persona profesional, realice a planes o mutualidades de previsión social, a planes de pensiones de empleo a que se refieren los números 2.º y 3.º del apartado 1 del artículo anterior, o a planes de previsión social empresarial o seguros colectivos de dependencia, de los que a su vez sea promotor o promotora y partícipe, o mutualista, tomadora o tomador, o socio protector o socia protectora y beneficiario o beneficiaria, se entenderán incluidas dentro de este mismo límite, siempre que estas aportaciones guarden un grado de proporcionalidad con las contribuciones que la empresaria o el empresario individual o profesional realice a favor de los y las trabajadoras a su cargo, atendiendo a un porcentaje salarial, proporción económica u otras circunstancias análogas.

Cuando no se cumpla el requisito de proporcionalidad previsto en el párrafo anterior, las aportaciones propias realizadas por la empresaria o el empresario individual, o por la persona profesional, se entenderán incluidas en el límite de 4.000 euros anuales previsto en la letra c) de este apartado.

Las aportaciones a planes de previsión social a que se refieren los dos párrafos anteriores deberán cumplir los requisitos establecidos reglamentariamente.”

## NF-33-2013 · 2259-2303

c) 4.000,00 euros anuales para la suma de las aportaciones realizadas a sistemas de previsión social de empleo en los que las y los partícipes o socias y socios de número sean personas trabajadoras por cuenta propia o autónomas.

Las aportaciones realizadas a los sistemas de previsión de empleo por personas trabajadoras por cuenta propia o autónomas que carezcan de personas trabajadoras a su cargo se entenderán incluidas dentro de este límite.

No se entenderán incluidas dentro del límite previsto en esta letra c) las aportaciones realizadas por personas socias trabajadoras o de trabajo de las sociedades cooperativas y laborales.

d) No obstante lo establecido en las letras a), b) y c) anteriores de este apartado 1, y respetando los límites establecidos en las mismas, el límite conjunto de las reducciones por aportaciones y contribuciones empresariales a sistemas de previsión social será de 10.000,00 euros anuales, con preferencia para las realizadas a sistemas de empleo.

2. Los límites establecidos en el apartado anterior, se aplicarán de forma independiente e individual a cada mutualista, partícipe, o asegurado o socio integrado en la unidad familiar.

3. (4) (36) Las personas socias, participes, mutualistas o aseguradas que hubieran efectuado aportaciones a los sistemas de previsión social a que se refiere el apartado 1 del artículo anterior podrán reducir en los cinco ejercicios siguientes las cantidades aportadas que no hubieran podido ser objeto de reducción en la base imponible general por exceder de los límites máximos previstos en las letras a) y c) del apartado 1 de este artículo, respetando los respectivos límites y siempre que en el ejercicio en que se reduzcan no se encuentren en situación de jubilación.

(36) Del mismo modo se podrá proceder tanto en los supuestos de exceso de aportaciones y contribuciones empresariales respecto del límite establecido en la letra b) del apartado 1 de este artículo como en el caso de que resulte de aplicación el límite conjunto a que se refiere la letra d) de dicho apartado. Cuando las aportaciones o las contribuciones no hayan podido ser objeto de reducción en la base imponible general por insuficiencia de la misma, podrán, asimismo, ser objeto de reducción en los cinco ejercicios siguientes, siempre que en el ejercicio en que se reduzcan el socio, partícipe, mutualista o asegurado no se encuentre en situación de jubilación.

Asimismo, las aportaciones realizadas en virtud de lo dispuesto en el apartado 3 del artículo anterior que no hayan podido ser objeto de reducción en la base imponible general por exceder del límite previsto en dicho apartado, podrán reducirse en los cinco ejercicios siguientes, siempre que en el ejercicio en que se reduzcan el cónyuge o pareja de hecho que ostente la condición de socio, participe, mutualista o asegurado no se encuentre en situación de jubilación. Cuando las aportaciones o las contribuciones no hayan podido ser objeto de reducción en la base imponible general por insuficiencia de la misma, podrán asimismo ser objeto de reducción en los cinco ejercicios siguientes, sin exceder de las mismas, siempre que en el ejercicio en que se reduzcan el cónyuge o pareja de hecho que ostente la condición de socio, partícipe, mutualista o asegurado no se encuentre en situación de jubilación.

Estas reglas no resultarán de aplicación a las aportaciones y contribuciones que excedan de los límites máximos previstos en su normativa financiera.

4. (35) (36) A los efectos de lo establecido en el presente artículo, cuando en el período impositivo concurran aportaciones y contribuciones empresariales, se aplicará en primer lugar la reducción correspondiente a las aportaciones y contribuciones a sistemas de empleo y a continuación la correspondiente a las aportaciones a sistemas distintos de los de empleo, siendo de aplicación, en todo caso, los límites establecidos en el apartado 1.

Artículo 72. Reducciones por aportaciones a sistemas de previsión social constituidos a favor de personas con discapacidad.

1. (29) Las aportaciones realizadas a sistemas de previsión social a que se refiere el artículo 70 de esta norma foral a favor de personas con discapacidad física o sensorial con un grado igual o superior al 65 por ciento, psíquica igual o superior al 33 por ciento, así como de personas que, en el marco de lo dispuesto en el título XI del libro I del Código Civil, se encuentren sujetas a curatela con facultades de representación, podrán ser objeto de reducción en la base imponible general con los siguientes límites máximos:

a) (29) Las aportaciones anuales realizadas a favor de personas con discapacidad, con el límite de 8.000,00 euros por cada persona aportante. Ello sin perjuicio de las aportaciones que puedan realizar a sus propios sistemas de previsión social, de acuerdo con los límites establecidos en el artículo 71 de esta norma foral.

Podrán efectuar aportaciones las personas que tengan con la persona con discapacidad una relación de parentesco en línea directa o colateral, hasta el cuarto grado inclusive, así como el cónyuge o pareja de hecho de la persona con discapacidad, o aquéllos que estén vinculados a la persona con discapacidad por razones de tutela o acogimiento, o quienes ejerzan respecto de la misma la curatela con facultades de representación.

En estos supuestos, las personas con discapacidad habrán de ser designadas beneficiarias de manera única e irrevocable para cualquier contingencia.

No obstante, la contingencia de muerte de la persona con discapacidad podrá generar derecho a prestaciones de viudedad u orfandad a favor de quienes hayan realizado aportaciones en proporción a la aportación de estos.

b) Las aportaciones anuales realizadas por las propias personas con discapacidad, con el límite de 24.250 euros.

El conjunto de las reducciones practicadas por todas las personas que realicen aportaciones a favor de una misma persona con discapacidad, incluidas las de la propia persona con discapacidad, no podrá exceder de 24.250 euros anuales. A estos efectos, cuando concurran varias aportaciones a favor de la persona con discapacidad, habrán de ser objeto de reducción, las aportaciones realizadas por la propia persona con discapacidad, y sólo si las mismas no alcanzaran el límite de 24.250 euros señalado, podrán ser objeto de reducción las aportaciones realizadas por otras personas a su favor en la base imponible general de éstas, de forma proporcional, sin que, en ningún caso, el conjunto de las reducciones practicadas por todas las personas que realizan aportaciones a favor de una misma persona con discapacidad pueda exceder de 24.250 euros.

Los límites establecidos en este apartado 1 serán conjuntos para todos los sistemas de previsión social constituidos a favor de personas con discapacidad.

2. Las aportaciones que no hubieran podido ser objeto de reducción en la base imponible general por insuficiencia de la misma o por exceder del límite máximo previsto en la letra a) del apartado anterior se podrán reducir en los cinco ejercicios siguientes.

Esta regla no resultará de aplicación a las aportaciones que excedan de los límites máximos previstos en su normativa financiera.

3. Las aportaciones a que se refiere el presente artículo no estarán sujetas al Impuesto sobre Sucesiones y Donaciones.

4. A los efectos de la percepción de las prestaciones y de la disposición anticipada de derechos consolidados o económicos, en supuestos distintos de los previstos en la normativa de sistemas de previsión social constituidos a favor de personas con discapacidad o baja voluntaria o forzosa o disolución y liquidación de la entidad, se aplicará lo dispuesto en el apartado 4 del artículo 70 de esta Norma Foral.

## NF-33-2013 · 5341-5343

Trigésimo tercera. (37) Régimen transitorio de los excesos de aportaciones a sistemas de previsión social de empleo no reducidos en períodos impositivos anteriores a 2025.

Los excesos de aportaciones a sistemas de previsión social de empleo procedentes de los ejercicios 2020, 2021, 2022, 2023 y 2024 que no hubieran podido ser objeto de reducción en la base imponible general por exceder del límite previsto en la letra a) del apartado 1 del artículo 71 de esta Norma Foral, en su redacción vigente a 31 de diciembre de 2024, que se encuentren pendientes de reducir a 1 de enero de 2025, se podrán reducir respetando los límites previstos en la letra a) del apartado 1 del artículo 71 de esta Norma Foral.

## W2-VI-06 · Previsión social y aportaciones a favor de personas con discapacidad

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

# Art. 72. El total aportado por terceros ya incorpora el límite individual.
declaration disability_share content decimal
  depends on plan content AlavaDisabilityPlan
  equals
    let eligible equals plan.physical_or_sensory_percentage >= 65%
      or plan.mental_percentage >= 33% or plan.representative_guardianship in
    let own_amount equals Decimal.min of 24250.0, (positive of plan.beneficiary_contributions) in
    let contribution equals Decimal.min of 8000.0, (positive of plan.taxpayer_contribution) in
    let total equals positive of plan.total_eligible_third_party_contributions in
    if eligible then
      if plan.beneficiary_is_taxpayer then own_amount
      else if plan.qualified_contributor_and_beneficiary and total > 0.0 then
        contribution * (Decimal.min of 1.0, ((24250.0 - own_amount) / total))
      else 0.0
    else 0.0

scope AlavaSocialSecurityReductions:
  label employment_limit
  definition employment_plan_reduction equals
    let own_amount equals positive of entrepreneur_contributions in
    let employment equals (positive of employment_contributions)
      + (if proportional_contributions then own_amount else 0.0)
      + (if retired_at_accrual then 0.0 else positive of prior_employment_excess) in
    let self_employed equals (positive of self_employed_contributions)
      + (if proportional_contributions then 0.0 else own_amount)
      + (if retired_at_accrual then 0.0 else positive of prior_self_employed_excess) in
    $1 * (Decimal.min of 10000.0, (employment + (Decimal.min of 4000.0, self_employed)))
  exception employment_limit
  definition employment_plan_reduction
  under condition retired_before_period
  consequence equals $0

  label personal_limit
  definition personal_plan_reduction equals
    let restricted equals Decimal.min of (positive of capital_benefit_limited_contributions),
      (positive of integrated_capital_benefit_limit) in
    let amount equals (positive of personal_contributions) + restricted
      + (if retired_at_accrual then 0.0 else positive of prior_personal_excess) in
    $1 * (Decimal.min of (10000.0 - (decimal of employment_plan_reduction)),
      (Decimal.min of 5000.0, amount))
  exception personal_limit
  definition personal_plan_reduction
  under condition retired_before_period
  consequence equals $0

  label spouse_limit
  definition spouse_reduction equals
    if spouse_general_income < $8,000 then
      $1 * (Decimal.min of 2400.0, ((positive of spouse_contributions)
        + (if spouse_retired_at_accrual then 0.0 else positive of prior_spouse_excess)))
    else $0
  exception spouse_limit
  definition spouse_reduction
  under condition spouse_retired_before_period
  consequence equals $0

  definition social_security_reduction equals
    employment_plan_reduction + personal_plan_reduction + spouse_reduction
  definition disabled_person_reduction equals
    $1 * (Decimal.sum of (map each plan among disability_plans to (disability_share of plan)))
```
