> Module Tax_base_reductions_2025
> Using Fiscal_types
> Using Joint_filing

# Ley 35/2006 (LIRPF) — Título IV. Base liquidable (arts. 50 a 55) y Real Decreto 439/2007 (RIRPF) — Capítulo IV (arts. 49 a 51)

Texto literal copiado de `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md` (LIRPF) y de `sources/lirpf_35_2006/2025/BOE-A-2007-6820.md` (RIRPF), fijados en `sources/MANIFEST.json`. Ninguno de los artículos 49 a 55 de la LIRPF ni de los artículos 49 a 51 del RIRPF figura entre los preceptos con reformas de efectos 1-1-2027 que enumera `sources/README.md`, así que la redacción fijada es la vigente en el ejercicio 2025 y no se necesita la copia `pre2027/`.

Se modelan dos *scopes*: `TaxableBases` (art. 50), que determina la base liquidable general y la del ahorro aplicando «exclusivamente y por este orden» las reducciones de los arts. 51, 53, 54 y 55 y de la disposición adicional 11.ª sin que ninguna resulte negativa, partiendo de las bases que devuelve `Joint_filing.JointFilingReduction`; y `PensionPlanReductionLimit` (arts. 51.5 a 51.7, 52.1, 53.1 y 54.1 y arts. 49 a 51 RIRPF), que fija los límites de reducción y la cuantía máxima reducible de cada sistema, que son las entradas del primero.

## Artículo 50. Base liquidable general y del ahorro.

1\. La base liquidable general estará constituida por el resultado de practicar en la base imponible general, exclusivamente y por este orden, las reducciones a que se refieren los artículos 51, 53, 54, 55 y disposición adicional undécima de esta Ley, sin que pueda resultar negativa como consecuencia de dichas disminuciones.

2\. La base liquidable del ahorro será el resultado de disminuir la base imponible del ahorro en el remanente, si lo hubiera, de la reducción prevista en el artículo 55, sin que pueda resultar negativa como consecuencia de tal disminución.

El apartado 3 del art. 50 («Si la base liquidable general resultase negativa, su importe podrá ser compensado con los de las bases liquidables generales positivas que se obtengan en los cuatro años siguientes») no se modela en su compensación: es estado plurianual y este módulo liquida un único período impositivo. Lo que sí hace el módulo es **conservar y publicar** la base liquidable general negativa —el art. 48.a permite que la base imponible general sea negativa, porque integra «sin limitación alguna» el saldo de los rendimientos y las imputaciones de renta—, de modo que el saldo que el art. 50.3 manda compensar en los cuatro años siguientes no se pierde en este ejercicio. La base liquidable del ahorro solo se minora con el remanente de la reducción del art. 55 (art. 50.2).

```catala-metadata
declaration scope TaxableBases2025:
  # Arts. 48 y 49 LIRPF: bases imponibles, aportadas por sus módulos. La general
  # puede ser negativa (art. 48.a); la del ahorro, no (art. 49.1).
  input general_tax_base content money
  input savings_tax_base content money
  # Art. 84.2.3.º y 4.º: reducción por tributación conjunta, previa a los arts. 51, 53 y 54.
  input filing_mode content Fiscal_types.FilingMode
  input family_unit_modality content Joint_filing.FamilyUnitModality
  input lives_with_parent_of_a_member_child content boolean
  # Arts. 51 (ya limitado por el art. 52 y el art. 51 RIRPF), 53, 54 y 55.
  input prevision_social_reduction content money
  input disability_plan_reduction content money
  input protected_patrimony_reduction content money
  input compensatory_pension_and_alimony_reduction content money
  # Disposición adicional 11.ª (fuera de este ticket): entra como dato calculado.
  input professional_athletes_mutuality_reduction content money
  internal general_tax_base_after_joint_filing content money
  internal savings_tax_base_after_joint_filing content money
  internal general_base_after_art_51 content money
  internal general_base_after_art_53 content money
  internal general_base_after_art_54 content money
  internal general_base_after_art_55 content money
  internal compensatory_pension_applied_to_general_base content money
  internal compensatory_pension_remaining content money
  output general_reductions_applied content money
  output reduction_applied_to_savings_base content money
  output general_taxable_base content money
  output savings_taxable_base content money
```

```catala
scope TaxableBases2025:
  # Art. 84.2.3.º y 4.º: la reducción por tributación conjunta se practica «con carácter previo a las reducciones previstas en los artículos 51, 53 y 54».
  definition general_tax_base_after_joint_filing equals
    (output of Joint_filing.JointFilingReduction with {
      -- filing_mode: filing_mode
      -- family_unit_modality: family_unit_modality
      -- general_tax_base: general_tax_base
      -- savings_tax_base: savings_tax_base
      -- lives_with_parent_of_a_member_child: lives_with_parent_of_a_member_child
    }).general_tax_base_after_joint_filing_reduction

  definition savings_tax_base_after_joint_filing equals
    (output of Joint_filing.JointFilingReduction with {
      -- filing_mode: filing_mode
      -- family_unit_modality: family_unit_modality
      -- general_tax_base: general_tax_base
      -- savings_tax_base: savings_tax_base
      -- lives_with_parent_of_a_member_child: lives_with_parent_of_a_member_child
    }).savings_tax_base_after_joint_filing_reduction

  # Art. 50.1: el orden es el del precepto y cada reducción se limita a la parte
  # positiva de la base que encuentra, porque la base no puede resultar negativa
  # «como consecuencia de dichas disminuciones». El art. 48.a permite que la
  # base imponible general sea negativa (integra «sin limitación alguna» el
  # saldo de rendimientos e imputaciones de renta) y esa base negativa no nace
  # de una reducción: pasa intacta hasta `general_taxable_base`, que es lo que
  # el art. 50.3 necesita para compensarla en los cuatro años siguientes. La
  # base del ahorro no puede ser negativa (art. 49.1), pero se acota igual para
  # que un dato fuera de dominio no genere un remanente falso.
  # Orden 1: art. 51.
  definition general_base_after_art_51 equals
    general_tax_base_after_joint_filing
    - (Money.min of
        (Money.max of $0, prevision_social_reduction),
        (Money.max of $0, general_tax_base_after_joint_filing))

  # Orden 2: art. 53.
  definition general_base_after_art_53 equals
    general_base_after_art_51
    - (Money.min of
        (Money.max of $0, disability_plan_reduction),
        (Money.max of $0, general_base_after_art_51))

  # Orden 3: art. 54.
  definition general_base_after_art_54 equals
    general_base_after_art_53
    - (Money.min of
        (Money.max of $0, protected_patrimony_reduction),
        (Money.max of $0, general_base_after_art_53))

  # Orden 4: art. 55.
  definition compensatory_pension_applied_to_general_base equals
    Money.min of
      (Money.max of $0, compensatory_pension_and_alimony_reduction),
      (Money.max of $0, general_base_after_art_54)

  definition general_base_after_art_55 equals
    general_base_after_art_54 - compensatory_pension_applied_to_general_base

  # Orden 5: disposición adicional 11.ª.
  definition general_taxable_base equals
    general_base_after_art_55
    - (Money.min of
        (Money.max of $0, professional_athletes_mutuality_reduction),
        (Money.max of $0, general_base_after_art_55))

  # Art. 50.2: el remanente de la reducción del art. 55 minora la base imponible
  # del ahorro, que tampoco puede resultar negativa. El remanente es lo que la
  # reducción no ha podido aplicar a la parte positiva de la base general, así
  # que nunca supera la reducción ni es negativo.
  definition compensatory_pension_remaining equals
    (Money.max of $0, compensatory_pension_and_alimony_reduction)
    - compensatory_pension_applied_to_general_base

  definition reduction_applied_to_savings_base equals
    Money.min of
      compensatory_pension_remaining,
      (Money.max of $0, savings_tax_base_after_joint_filing)

  definition savings_taxable_base equals
    savings_tax_base_after_joint_filing - reduction_applied_to_savings_base

  # Traza: reducciones del art. 50.1 practicadas en la base imponible general
  # (arts. 51, 53, 54, 55 y DA 11.ª), sin la reducción por tributación conjunta,
  # que es previa a todas ellas.
  definition general_reductions_applied equals
    general_tax_base_after_joint_filing - general_taxable_base
```

## Artículo 51. Reducciones por aportaciones y contribuciones a sistemas de previsión social.

Podrán reducirse en la base imponible general las siguientes aportaciones y contribuciones a sistemas de previsión social:

5\. Las primas satisfechas a los seguros privados que cubran exclusivamente el riesgo de dependencia severa o de gran dependencia conforme a lo dispuesto en la Ley de promoción de la autonomía personal y atención a las personas en situación de dependencia.

El conjunto de las reducciones practicadas por todas las personas que satisfagan primas a favor de un mismo contribuyente, incluidas las del propio contribuyente, no podrán exceder de 1.500 euros anuales.

Tratándose de seguros colectivos de dependencia efectuados de acuerdo con lo previsto en la disposición adicional primera del texto refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por el Real Decreto Legislativo 1/2002, de 29 de noviembre, como tomador del seguro figurará exclusivamente la empresa y la condición de asegurado y beneficiario corresponderá al trabajador. Las primas satisfechas por la empresa en virtud de estos contratos de seguro e imputadas al trabajador tendrán un límite de reducción propio e independiente de 5.000 euros anuales.

7\. Además de las reducciones realizadas con los límites previstos en el artículo siguiente, los contribuyentes cuyo cónyuge no obtenga rendimientos netos del trabajo ni de actividades económicas, o los obtenga en cuantía inferior a 8.000 euros anuales, podrán reducir en la base imponible las aportaciones realizadas a los sistemas de previsión social previstos en este artículo de los que sea partícipe, mutualista o titular dicho cónyuge, con el límite máximo de 1.000 euros anuales.

Los apartados 1 a 4 enumeran los sistemas (planes de pensiones, mutualidades de previsión social, planes de previsión asegurados y planes de previsión social empresarial) y sus requisitos, que no generan ningún cálculo: las aportaciones entran como dato y los requisitos de cada contrato se acreditan fuera del modelo. El apartado 6 remite al art. 5.3 del texto refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, que no está fijado en `sources/`: el máximo absoluto no se comprueba y las aportaciones de ejercicios anteriores entran ya depuradas por él.

## Artículo 52. Límite de reducción.

1\. Como límite máximo conjunto para las reducciones previstas en los apartados 1, 2, 3, 4 y 5 del artículo 51 de esta ley, se aplicará la menor de las cantidades siguientes:

a) El 30 por 100 de la suma de los rendimientos netos del trabajo y de actividades económicas percibidos individualmente en el ejercicio.

b) 1.500 euros anuales.

Este límite se incrementará en los siguientes supuestos, en las cuantías que se indican:

1.º En 8.500 euros anuales, siempre que tal incremento provenga de contribuciones empresariales, o de aportaciones del trabajador al mismo instrumento de previsión social por importe igual o inferior a las cantidades que resulten del siguiente cuadro en función del importe anual de la contribución empresarial:

| Importe anual de la contribución | Aportación máxima del trabajador |

| --- | --- |

| Igual o inferior a 500 euros. | El resultado de multiplicar la contribución empresarial por 2,5. |

| Entre 500,01 y 1.500 euros. | 1.250 euros, más el resultado de multiplicar por 0,25 la diferencia entre la contribución empresarial y 500 euros. |

| Más de 1.500 euros. | El resultado de multiplicar la contribución empresarial por 1. |

No obstante, en todo caso se aplicará el multiplicador 1 cuando el trabajador obtenga en el ejercicio rendimientos íntegros del trabajo superiores a 60.000 euros procedentes de la empresa que realiza la contribución, a cuyo efecto la empresa deberá comunicar a la entidad gestora o aseguradora del instrumento de previsión social que no concurre esta circunstancia.

2.º En 4.250 euros anuales, siempre que tal incremento provenga de aportaciones a los planes de pensiones sectoriales previstos en la letra a) del apartado 1 del artículo 67 del texto refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, realizadas por trabajadores por cuenta propia o autónomos que se adhieran a dichos planes por razón de su actividad; aportaciones a los planes de pensiones de empleo simplificados de trabajadores por cuenta propia o autónomos previstos en la letra c) del apartado 1 del artículo 67 del texto refundido de la Ley de Regulación de los Planes y Fondos de Pensiones; o de aportaciones propias que el empresario individual o el profesional realice a planes de pensiones de empleo, de los que sea promotor y, además, partícipe o a Mutualidades de Previsión Social de las que sea mutualista, así como las que realice a planes de previsión social empresarial o seguros colectivos de dependencia de los que, a su vez, sea tomador y asegurado.

En todo caso, la cuantía máxima de reducción por aplicación de los incrementos previstos en los números 1.º y 2.º anteriores será de 8.500 euros anuales.

Además, 5.000 euros anuales para las primas a seguros colectivos de dependencia satisfechas por la empresa.

2\. Los partícipes, mutualistas o asegurados que hubieran efectuado aportaciones a los sistemas de previsión social a que se refiere el artículo 51 de esta Ley, podrán reducir en los cinco ejercicios siguientes las cantidades aportadas incluyendo, en su caso, las aportaciones del promotor o las realizadas por la empresa que les hubiesen sido imputadas, que no hubieran podido ser objeto de reducción en la base imponible por insuficiencia de la misma o por aplicación del límite porcentual establecido en el apartado 1 anterior. Esta regla no resultará de aplicación a las aportaciones y contribuciones que excedan de los límites máximos previstos en el apartado 6 del artículo 51.

El párrafo del apartado 1.1.º que sigue al cuadro y que precede al número 2.º («A estos efectos, las cantidades aportadas por la empresa que deriven de una decisión del trabajador tendrán la consideración de aportaciones del trabajador») no produce un cálculo propio: el importe de las aportaciones entra ya clasificado.

## Artículo 53. Reducciones por aportaciones y contribuciones a sistemas de previsión social constituidos a favor de personas con discapacidad.

1\. Las aportaciones realizadas a planes de pensiones a favor de personas con discapacidad con un grado de minusvalía física o sensorial igual o superior al 65 por ciento, psíquica igual o superior al 33 por 100, así como de personas que tengan una incapacidad declarada judicialmente con independencia de su grado, de acuerdo con lo previsto en la disposición adicional décima de esta Ley, podrán ser objeto de reducción en la base imponible con los siguientes límites máximos:

a) Las aportaciones anuales realizadas a planes de pensiones a favor de personas con discapacidad con las que exista relación de parentesco o tutoría, con el límite de 10.000 euros anuales.

b) Las aportaciones anuales realizadas por las personas con discapacidad partícipes, con el límite de 24.250 euros anuales.

El conjunto de las reducciones practicadas por todas las personas que realicen aportaciones a favor de una misma persona con discapacidad, incluidas las de la propia persona con discapacidad, no podrá exceder de 24.250 euros anuales. A estos efectos, cuando concurran varias aportaciones a favor de la persona con discapacidad, habrán de ser objeto de reducción, en primer lugar, las aportaciones realizadas por la propia persona con discapacidad, y sólo si las mismas no alcanzaran el límite de 24.250 euros señalado, podrán ser objeto de reducción las aportaciones realizadas por otras personas a su favor en la base imponible de éstas, de forma proporcional, sin que, en ningún caso, el conjunto de las reducciones practicadas por todas las personas que realizan aportaciones a favor de una misma persona con discapacidad pueda exceder de 24.250 euros.

c) Las aportaciones que no hubieran podido ser objeto de reducción en la base imponible por insuficiencia de la misma podrán reducirse en los cinco ejercicios siguientes. Esta regla no resultará de aplicación a las aportaciones y contribuciones que excedan de los límites previstos en este apartado 1.

2\. El régimen regulado en este artículo también será de aplicación a las aportaciones a mutualidades de previsión social, a las primas satisfechas a los planes de previsión asegurados, a los planes de previsión social empresarial y a los seguros de dependencia que cumplan los requisitos previstos en el artículo 51 y en la disposición adicional décima de esta ley. En tal caso, los límites establecidos en el apartado 1 anterior serán conjuntos para todos los sistemas de previsión social constituidos a favor de personas con discapacidad.

## Artículo 54. Reducciones por aportaciones a patrimonios protegidos de las personas con discapacidad.

1\. Las aportaciones al patrimonio protegido de la persona con discapacidad efectuadas por las personas que tengan con el mismo una relación de parentesco en línea directa o colateral hasta el tercer grado inclusive, así como por el cónyuge de la persona con discapacidad o por aquellos que lo tuviesen a su cargo en régimen de tutela o acogimiento, darán derecho a reducir la base imponible del aportante, con el límite máximo de 10.000 euros anuales.

El conjunto de las reducciones practicadas por todas las personas que efectúen aportaciones a favor de un mismo patrimonio protegido no podrá exceder de 24.250 euros anuales.

A estos efectos, cuando concurran varias aportaciones a favor de un mismo patrimonio protegido, las reducciones correspondientes a dichas aportaciones habrán de ser minoradas de forma proporcional sin que, en ningún caso, el conjunto de las reducciones practicadas por todas las personas físicas que realicen aportaciones a favor de un mismo patrimonio protegido pueda exceder de 24.250 euros anuales.

En ningún caso darán derecho a reducción las aportaciones efectuadas por la propia persona con discapacidad titular del patrimonio protegido.

El apartado 2 (arrastre a los cuatro ejercicios siguientes y orden de las reducciones pendientes) es el mismo mecanismo plurianual del art. 52.2 y no se modela (nota 5). Los apartados 3 y 5 no producen un importe de esta declaración: la valoración de las aportaciones no dinerarias entra en el importe de la aportación y la reposición de reducciones se practica en autoliquidaciones complementarias de ejercicios posteriores.

## Artículo 55. Reducciones por pensiones compensatorias.

Las pensiones compensatorias a favor del cónyuge y las anualidades por alimentos, con excepción de las fijadas en favor de los hijos del contribuyente, satisfechas ambas por decisión judicial, podrán ser objeto de reducción en la base imponible.

## RIRPF — arts. 49 a 51 (planes de previsión asegurados, autoliquidaciones complementarias y excesos)

1\. A efectos de lo dispuesto en el párrafo b) del artículo 51.3 de la Ley del Impuesto, se entenderá que un contrato de seguro cumple el requisito de que la cobertura principal sea la de jubilación cuando se verifique la condición de que el valor de las provisiones matemáticas para jubilación y dependencia alcanzadas al final de cada anualidad representen al menos el triple de la suma de las primas pagadas desde el inicio del plan para el capital de fallecimiento e incapacidad.

A efectos de lo previsto en los artículos 51.8 y 53.4 y en la disposición adicional undécima. Uno.5.c) de la Ley del Impuesto, las autoliquidaciones complementarias para reponer las reducciones en la base imponible indebidamente practicadas por la disposición anticipada de los derechos consolidados en sistemas de previsión social se presentarán en el plazo que medie entre la fecha de dicha disposición anticipada y la finalización del plazo reglamentario de declaración correspondiente al período impositivo en el que se realice la disposición anticipada.

Los partícipes, mutualistas o asegurados podrán solicitar que las cantidades aportadas que no hubieran podido ser objeto de reducción en la base imponible, según lo previsto en los artículos 52.2 y 53.1.c) y en la disposición adicional undécima.uno.5.b) de la Ley del Impuesto, lo sean en los cinco ejercicios siguientes.

La solicitud deberá realizarse en la declaración del Impuesto sobre la Renta de las Personas Físicas correspondiente al ejercicio en que las aportaciones realizadas no hubieran podido ser objeto de reducción por insuficiencia de base imponible o por exceder del límite porcentual establecido en el artículo 52.1 de la Ley del Impuesto.

La imputación del exceso se realizará respetando el límite máximo conjunto del artículo 52.1 de la Ley del Impuesto. A estos efectos, el límite de la letra b) del citado artículo operará por su importe total incrementado, con independencia de la procedencia de las aportaciones, sin incluir el límite adicional aplicable a las primas a seguros colectivos de dependencia satisfechas por la empresa.

Cuando concurran aportaciones realizadas en el ejercicio con aportaciones de ejercicios anteriores que no hayan podido ser objeto de reducción por insuficiencia de base imponible o por exceder del límite porcentual establecido en el artículo 52.1 de la Ley del Impuesto, se entenderán reducidas, en primer lugar, las aportaciones correspondientes a años anteriores. Una vez aplicadas las reducciones de años anteriores, la reducción de las aportaciones realizadas en el ejercicio deberá respetar el límite máximo conjunto restante del artículo 52.1 de la Ley del Impuesto conforme a lo previsto en el párrafo anterior.

Los excesos correspondientes a primas de seguros colectivos de dependencia, a aportaciones a sistemas de previsión social constituidos a favor de personas con discapacidad, y a mutualidades de previsión social de deportistas profesionales se imputarán respetando sus límites propios previstos, respectivamente, en los artículos 52 y 53 y en el apartado Uno de la disposición adicional undécima de la Ley del Impuesto.

El art. 49.2 y 49.3 RIRPF regulan la disposición anticipada y la movilización de la provisión matemática, y el art. 50 RIRPF un plazo de presentación: son requisitos, valoraciones y plazos del contrato y de la autoliquidación complementaria, no importes reducibles del período. El art. 49.1 solo condiciona qué prima es la del apartado 3 del art. 51 LIRPF.

## Modelado de los límites y de las cuantías reducibles

`PensionPlanReductionLimit` reúne los límites que el texto sitúa entre la aportación y la reducción: el límite máximo conjunto del art. 52.1 (con la tabla del número 1.º, la regla del multiplicador 1 del párrafo final y los incrementos de 8.500 y 4.250 euros con su tope conjunto), el tope de 5.000 euros de las primas a seguros colectivos de dependencia satisfechas por la empresa dentro del límite porcentual del 30 por 100 (art. 52.1, último párrafo, según el criterio de la AEAT del ADR 088), el de 1.500 euros de las primas de dependencia del art. 51.5, el de 1.000 euros de las aportaciones a los sistemas del cónyuge del art. 51.7, los de 10.000 y 24.250 euros de los sistemas constituidos a favor de personas con discapacidad (art. 53.1) y los de 10.000 y 24.250 euros de los patrimonios protegidos (art. 54.1). Cada límite se aplica a las aportaciones del ejercicio y el resultado es la cuantía máxima reducible, que `TaxableBases` recibe como entrada.

```catala-metadata
declaration scope PensionPlanReductionLimit2025:
  # Art. 52.1.a): rendimientos netos del trabajo y de actividades económicas.
  input net_employment_and_business_income content money
  # Art. 52.1.1.º: contribuciones empresariales, aportaciones del trabajador al mismo instrumento y rendimientos íntegros del trabajo de la empresa que contribuye.
  input business_contributions content money
  input employee_contributions_to_same_instrument content money
  input gross_employment_income_from_contributing_employer content money
  # Art. 52.1.2.º: planes sectoriales, de empleo simplificados y aportaciones propias.
  input sectoral_and_own_business_plan_contributions content money
  # Arts. 51.1 a 51.4: aportaciones del ejercicio a sistemas de previsión social.
  input pension_plan_contributions content money
  # Art. 52.2 y art. 51 RIRPF: aportaciones de ejercicios anteriores pendientes.
  input carried_forward_contributions content money
  # Art. 51.5: primas de seguros de dependencia severa o gran dependencia, propias y satisfechas por la empresa en seguros colectivos imputados al trabajador.
  input dependency_insurance_premiums content money
  input company_collective_dependency_premiums content money
  # Art. 51.7: aportaciones a los sistemas del cónyuge y rendimientos del cónyuge.
  input spouse_prevision_social_contributions content money
  input spouse_net_employment_and_business_income content money
  # Art. 53.1: aportaciones a favor de una persona con discapacidad, hechas por ella misma como partícipe o por quienes tengan parentesco o tutoría, y las que reclaman los demás aportantes de la misma persona en sus declaraciones.
  input disability_plan_contributions_by_taxpayer content money
  input disability_plan_contributions_by_related_persons content money
  input other_declarants_disability_plan_reductions content money
  # Art. 54.1: aportaciones a un patrimonio protegido y las que reclaman los demás.
  input protected_patrimony_contributions content money
  input other_declarants_protected_patrimony_reductions content money
  internal business_contribution_increase content money
  internal self_employed_plan_increase content money
  internal spouse_meets_income_requirement content boolean
  internal limit_after_carried_forward content money
  internal current_year_eligible_contributions content money
  internal disability_plan_own_reduction content money
  internal disability_plan_available_room content money
  internal disability_plan_related_persons_claim content money
  internal disability_plan_related_persons_total_claims content money
  internal disability_plan_related_persons_share content money
  internal protected_patrimony_claim content money
  internal protected_patrimony_total_claims content money
  output net_income_percentage_limit content money
  output employee_contribution_cap content money
  output applicable_increases content money
  output prevision_social_limit content money
  output dependency_insurance_premium_reduction content money
  output reduction_applied_to_carried_forward_contributions content money
  output reduction_applied_to_current_year_contributions content money
  output prevision_social_reduction content money
  output spouse_prevision_social_reduction content money
  output company_collective_dependency_premium_reduction content money
  output disability_plan_reduction content money
  output protected_patrimony_reduction content money
  output total_prevision_social_reduction content money
```

```catala
scope PensionPlanReductionLimit2025:
  # Art. 52.1.a): «El 30 por 100 de la suma de los rendimientos netos del trabajo y de actividades económicas percibidos individualmente en el ejercicio».
  definition net_income_percentage_limit equals
    Money.max of $0, ((Money.max of $0, net_employment_and_business_income) * 30%)

  # Art. 52.1.1.º: cuadro de la aportación máxima del trabajador en función del importe anual de la contribución empresarial.
  label employee_contribution_table_rule_art_52_1_1
  definition employee_contribution_cap equals
    if (Money.max of $0, business_contributions) <= $500 then (Money.max of $0, business_contributions) * 2.5
    else if (Money.max of $0, business_contributions) <= $1,500 then $1,250 + ((Money.max of $0, business_contributions) - $500) * 0.25
    else (Money.max of $0, business_contributions) * 1.0

  # Art. 52.1.1.º, párrafo final: «No obstante, en todo caso se aplicará el multiplicador 1 cuando el trabajador obtenga en el ejercicio rendimientos íntegros del trabajo superiores a 60.000 euros».
  label multiplier_one_over_60000_rule_art_52_1_1
  exception employee_contribution_table_rule_art_52_1_1
  definition employee_contribution_cap
  under condition gross_employment_income_from_contributing_employer > $60,000
  consequence equals (Money.max of $0, business_contributions) * 1.0

  # Art. 52.1.1.º: incremento de 8.500 euros anuales, «siempre que tal incremento provenga de contribuciones empresariales, o de aportaciones del trabajador al mismo instrumento de previsión social por importe igual o inferior a las cantidades que resulten del siguiente cuadro».
  definition business_contribution_increase equals
    if (Money.max of $0, business_contributions) > $0
      or ((Money.max of $0, employee_contributions_to_same_instrument) > $0
        and (Money.max of $0, employee_contributions_to_same_instrument) <= employee_contribution_cap)
    then $8,500
    else $0

  # Art. 52.1.2.º: incremento de 4.250 euros anuales.
  definition self_employed_plan_increase equals
    if (Money.max of $0, sectoral_and_own_business_plan_contributions) > $0 then $4,250 else $0
  # Art. 52.1: «En todo caso, la cuantía máxima de reducción por aplicación de los incrementos previstos en los números 1.º y 2.º anteriores será de 8.500 euros anuales».
  definition applicable_increases equals
    Money.min of (business_contribution_increase + self_employed_plan_increase), $8,500

  # Art. 52.1: «se aplicará la menor de las cantidades siguientes».
  label joint_maximum_limit_rule_art_52_1
  definition prevision_social_limit equals Money.min of net_income_percentage_limit, $1,500

  # Art. 52.1: «Este límite se incrementará en los siguientes supuestos». Criterio de la AEAT
  # (ADR 088): el 30 por 100 de la letra a) es el tope del total, así que los incrementos se
  # suman a la letra b) antes de aplicar «la menor de las cantidades siguientes», no después:
  # min(30 % de los rendimientos, 1.500 + incrementos), no min(30 %, 1.500) + incrementos.
  label limit_increase_rule_art_52_1
  exception joint_maximum_limit_rule_art_52_1
  definition prevision_social_limit
  under condition applicable_increases > $0
  consequence equals Money.min of net_income_percentage_limit, ($1,500 + applicable_increases)
  # Art. 51.5: las primas de dependencia «no podrán exceder de 1.500 euros anuales».
  definition dependency_insurance_premium_reduction equals
    Money.min of (Money.max of $0, dependency_insurance_premiums), $1,500

  # Art. 52.2 y art. 51 RIRPF: las aportaciones de ejercicios anteriores se entienden reducidas «en primer lugar» y dentro del límite máximo conjunto.
  definition reduction_applied_to_carried_forward_contributions equals
    Money.min of (Money.max of $0, carried_forward_contributions), prevision_social_limit

  definition limit_after_carried_forward equals
    prevision_social_limit - reduction_applied_to_carried_forward_contributions

  # Arts. 51.5 y 52.1: las primas de dependencia se reducen dentro de su propio tope y su importe conjunto con las aportaciones de los apartados 1 a 4 no puede exceder del límite máximo conjunto.
  definition current_year_eligible_contributions equals
    (Money.max of $0, pension_plan_contributions) + dependency_insurance_premium_reduction

  definition reduction_applied_to_current_year_contributions equals
    Money.min of current_year_eligible_contributions, limit_after_carried_forward

  definition prevision_social_reduction equals
    reduction_applied_to_carried_forward_contributions + reduction_applied_to_current_year_contributions

  # Art. 52.1, último párrafo, y art. 51.5, párrafo tercero, según el criterio de la AEAT
  # (ADR 088): la prima colectiva conserva su tope propio de 5.000 euros anuales, pero se
  # reduce dentro del límite porcentual del 30 por 100 que queda libre tras las reducciones
  # practicadas con el límite conjunto, no aparte de él. El Manual práctico de Renta de la
  # AEAT integra la prima en el límite máximo conjunto y la deja en cero cuando el 30 % ya
  # está agotado, con el remanente como exceso trasladable (art. 52.2).
  definition company_collective_dependency_premium_reduction equals
    Money.min of
      (Money.min of (Money.max of $0, company_collective_dependency_premiums), $5,000),
      (net_income_percentage_limit - prevision_social_reduction)

  # Art. 51.7: «los contribuyentes cuyo cónyuge no obtenga rendimientos netos del trabajo ni de actividades económicas, o los obtenga en cuantía inferior a 8.000 euros anuales».
  definition spouse_meets_income_requirement equals
    spouse_net_employment_and_business_income < $8,000

  label no_spouse_prevision_social_reduction_rule_art_51_7
  definition spouse_prevision_social_reduction equals $0

  # Art. 51.7: «con el límite máximo de 1.000 euros anuales».
  label spouse_prevision_social_limit_rule_art_51_7
  exception no_spouse_prevision_social_reduction_rule_art_51_7
  definition spouse_prevision_social_reduction
  under condition spouse_meets_income_requirement
  consequence equals Money.min of (Money.max of $0, spouse_prevision_social_contributions), $1,000

  # Total del art. 51 que minora la base imponible general (input `prevision_social_reduction`
  # de `TaxableBases2025`): reducción del límite conjunto del art. 52.1 más la del cónyuge
  # (art. 51.7, límite propio de 1.000 euros, «además de» las del art. 52) y la de las primas
  # de seguros colectivos de dependencia de la empresa (art. 52.1, último párrafo, tope propio
  # de 5.000 euros dentro del 30 por 100; ADR 088).
  # Añadido por el Integrador en la Wave Gate 3: antes se calculaban pero no llegaban a la base.
  definition total_prevision_social_reduction equals
    prevision_social_reduction + spouse_prevision_social_reduction
    + company_collective_dependency_premium_reduction

  # Art. 53.1.b): aportaciones de la propia persona con discapacidad, «con el límite de 24.250 euros anuales».
  definition disability_plan_own_reduction equals
    Money.min of (Money.max of $0, disability_plan_contributions_by_taxpayer), $24,250

  # Art. 53.1.b): las aportaciones de otras personas solo pueden reducirse «si las mismas no alcanzaran el límite de 24.250 euros señalado».
  definition disability_plan_available_room equals $24,250 - disability_plan_own_reduction
  # Art. 53.1.a): aportaciones de parientes o tutores, «con el límite de 10.000 euros anuales».
  definition disability_plan_related_persons_claim equals
    Money.min of (Money.max of $0, disability_plan_contributions_by_related_persons), $10,000

  # Art. 53.1.b): «El conjunto de las reducciones practicadas por todas las personas que realicen aportaciones a favor de una misma persona con discapacidad, incluidas las de la propia persona con discapacidad, no podrá exceder de 24.250 euros anuales». Las de los demás aportantes son dato de sus declaraciones.
  definition disability_plan_related_persons_total_claims equals
    disability_plan_related_persons_claim + (Money.max of $0, other_declarants_disability_plan_reductions)

  # Art. 53.1.b): las aportaciones de los demás se reducen «de forma proporcional» dentro del límite conjunto.
  definition disability_plan_related_persons_share equals
    if disability_plan_related_persons_total_claims = $0 then $0
    else if disability_plan_related_persons_total_claims <= disability_plan_available_room
    then disability_plan_related_persons_claim
    else disability_plan_available_room
      * (decimal of disability_plan_related_persons_claim
        / decimal of disability_plan_related_persons_total_claims)

  label own_disability_plan_reduction_rule_art_53_1_b
  definition disability_plan_reduction equals disability_plan_own_reduction

  # Art. 53.1.a) y 53.1.b): la reducción del aportante que no es la persona con discapacidad se añade a la de esta última dentro del límite conjunto.
  label related_persons_disability_plan_reduction_rule_art_53_1
  exception own_disability_plan_reduction_rule_art_53_1_b
  definition disability_plan_reduction
  under condition disability_plan_related_persons_claim > $0
  consequence equals disability_plan_own_reduction + disability_plan_related_persons_share

  # Art. 54.1: aportaciones al patrimonio protegido, «con el límite máximo de 10.000 euros anuales».
  definition protected_patrimony_claim equals
    Money.min of (Money.max of $0, protected_patrimony_contributions), $10,000
  # Art. 54.1: el conjunto de las reducciones de todos los aportantes «no podrá exceder de 24.250 euros anuales».
  definition protected_patrimony_total_claims equals
    protected_patrimony_claim + (Money.max of $0, other_declarants_protected_patrimony_reductions)
  # Art. 54.1: «las reducciones correspondientes a dichas aportaciones habrán de ser minoradas de forma proporcional».
  definition protected_patrimony_reduction equals
    if protected_patrimony_total_claims <= $24,250 then protected_patrimony_claim
    else $24,250 * (decimal of protected_patrimony_claim / decimal of protected_patrimony_total_claims)
```

## Notas de modelado

1. **Arts. 50.1 y 50.2 — orden y bases no negativas.** El orden del texto decide qué reducción queda sin practicar cuando la base es insuficiente, porque cada una se limita a la base que encuentra (`Money.min` en cada paso). Solo el remanente de la reducción del art. 55 pasa a la base del ahorro; los de las demás no la minoran.
2. **Art. 52.1 — orden interno entre las primas de dependencia y las aportaciones.** El texto no fija el orden con que se reparte el límite máximo conjunto entre el apartado 5 y los apartados 1 a 4, porque solo limita la suma. Se reduce primero la prima dentro de su tope propio de 1.500 euros y después las aportaciones: el total practicado es el que resulta de aplicar el límite a la suma y ninguna cuantía se reduce por encima de su propio límite.
3. **Art. 52.1 — el 30 por 100 como tope del total y la prima colectiva (ADR 088).** El art. 52.1 es ambiguo: «se aplicará la menor de las cantidades siguientes: a) el 30 por 100…; b) 1.500 euros. Este límite se incrementará en…» admite dos lecturas. Quod adopta el criterio de la AEAT (Manual práctico de Renta, capítulo 13, ejemplo de aportaciones a sistemas de previsión social): el límite máximo conjunto es `min(30 % de los rendimientos, 1.500 + incrementos)` —el 30 por 100 topes el total, incrementos incluidos— y la prima colectiva de dependencia de la empresa conserva su tope propio de 5.000 euros pero se reduce dentro del 30 por 100 que queda libre tras el límite conjunto, no aparte de él. En el ejemplo de la AEAT (rendimientos de 30.500 euros, excesos arrastrados de 5.000 euros y aportaciones del ejercicio de 5.200 euros, incluida una prima de 1.000 euros) el límite es 9.150 euros y la prima queda en 0 euros con su remanente como exceso trasladable. La lectura contraria (sumar los incrementos después del mínimo y reducir la prima aparte) queda documentada en el ADR 088 como lectura gramatical posible pero no adoptada. El 30 por 100 se calcula en `money`, que redondea a céntimos en cada operación, así que se redondea antes de compararse con la letra b): el cruce con los 1.500 euros está en 5.000 euros de rendimientos y los tests del porcentaje se fijan en los rendimientos que dan 1.499,99 y 1.500,00 euros.
4. **Art. 52.1.1.º y arts. 52.2 y 51 RIRPF — cuadro, multiplicador 1 y ejercicios anteriores.** La regla del párrafo final se modela como `exception` del cuadro, y el incremento de 8.500 euros exige que las aportaciones del trabajador no superen el cuadro, por eso el límite del cuadro es salida del *scope*. Las aportaciones de ejercicios anteriores se imputan respetando el límite del art. 52.1 y en primer lugar; el exceso que no se reduce aquí es el punto de partida del ejercicio siguiente y no se calcula.
5. **Arts. 53.1.c y 54.2 — arrastre de excesos.** Repiten el mecanismo de arrastre (cinco y cuatro ejercicios) y lo hacen depender de la «insuficiencia de la base imponible», que se conoce al cerrar el art. 50. Este módulo no modela ese estado plurianual: solo el sistema del art. 51 tiene regla expresa de orden en el art. 51 RIRPF y recibe las aportaciones pendientes como dato; el arrastre de los arts. 53 y 54 queda pendiente y se señala en el informe del ticket.
6. **Arts. 53.1.b) y 54.1 — límites conjuntos entre declarantes.** Las cuantías que reclaman las demás declaraciones no son un dato de esta declaración: entran como `other_declarants_*` y sin ellas el reparto proporcional coincide con la cuantía propia.
7. **Art. 55 y disposición adicional 11.ª.** La reducción del art. 55 excluye las anualidades fijadas en favor de los hijos, que se aplican en la escala del art. 64 LIRPF: el importe elegible entra ya separado. La DA 11.ª figura en el orden del art. 50.1 y no está entre los artículos de este ticket: entra como importe calculado para que el orden quede completo.
