> Module Alava_employment_income

```catala-metadata
declaration enumeration AlavaEmploymentIncomeKind:
  -- Ordinary
  -- Irregular
  -- StockOption
  -- CapitalBenefit
  -- InsuredRetirement
  -- InsuredDisability

declaration structure AlavaEmploymentIncomeItem:
  data kind content AlavaEmploymentIncomeKind
  data gross_amount content money
  data generation_period_years content decimal
  data notoriously_irregular content boolean
  data periodic_or_recurring content boolean
  data granted_annually content boolean
  data generation_years_for_limit content integer
  data held_three_years content boolean
  data uniform_offer content boolean
  data first_benefit_for_contingency content boolean
  data first_contribution_more_than_two_years_ago content boolean
  data disability_or_dependency content boolean
  data employer_premiums_imputed content boolean
  data insurance_contract_date content optional of date
  data premium_age_years content decimal
  data regular_contract_over_eight_years content boolean
  data disability_degree_qualifies content boolean

declaration scope AlavaEmploymentGrossIncome:
  # Arts. 19 y 20. Agrupar por porcentaje tras calcular el límite individual de cada opción.
  input ordinary_employment_income content money
  input employment_income_items content list of AlavaEmploymentIncomeItem
  input regulatory_limit_per_generation_year content money
  output gross_employment_income content money
  output reduced_integration_excess content money
```

## NF-33-2013 · 557-685

Artículo 18. Otros rendimientos del trabajo.

También se considerarán rendimientos del trabajo:

a) (35) Las siguientes prestaciones, salvo que en esta Norma Foral se les otorgue una calificación distinta:

1.ª Las pensiones y haberes pasivos percibidos de los regímenes públicos de la Seguridad Social y Clases Pasivas y demás prestaciones públicas por situaciones de incapacidad, jubilación, accidente, enfermedad, viudedad o similares, sin perjuicio de lo dispuesto en el artículo 9 de esta Norma Foral.

No obstante lo dispuesto en el párrafo anterior, las prestaciones y cantidades recibidas por quienes ejerzan actividades económicas en cualquiera de los conceptos establecidos en la Ley General de la Seguridad Social que impliquen una situación de incapacidad temporal para dichas actividades, se computarán como rendimiento de las mismas.

2.ª Las prestaciones percibidas por los beneficiarios de mutualidades generales obligatorias de funcionarios, colegios de huérfanos y otras entidades similares.

3.ª Las percepciones que a continuación se relacionan:

a’) Las cantidades percibidas por los socios de número y los beneficiarios de las entidades de previsión social voluntaria, incluyendo las que se perciban como consecuencia de baja voluntaria o forzosa o de la disolución y liquidación de la entidad o en los supuestos de enfermedad grave y desempleo de larga duración.

No obstante, no se incluirán en la base imponible del Impuesto las cantidades percibidas como consecuencia de baja voluntaria o forzosa o de la disolución y liquidación de la entidad, cuando las cantidades percibidas se aporten íntegramente a otra entidad de previsión social voluntaria en un plazo no superior a dos meses.

b’) (5) (20) Las prestaciones percibidas por las beneficiarias o los beneficiarios de los planes de pensiones, incluyendo las cantidades dispuestas anticipadamente en los supuestos previstos en el apartado 8 del artículo 8 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre, y las percibidas de los planes de pensiones regulados en la Directiva (UE) 2016/2341 del Parlamento Europeo y del Consejo, de 14 de diciembre de 2016, relativa a las actividades y la supervisión de los fondos de pensiones de empleo.

4.ª Las prestaciones percibidas por los beneficiarios de contratos de seguros concertados con mutualidades de previsión social cuyas aportaciones hayan podido ser, al menos en parte, gasto deducible para la determinación del rendimiento neto de actividades económicas u objeto de reducción en la base imponible de este Impuesto.

Las prestaciones por jubilación e invalidez derivadas de dichos contratos se integrarán en la base imponible en la medida en que la cuantía percibida exceda de las aportaciones que no hayan podido ser objeto de reducción o minoración en la base imponible del Impuesto por incumplir los requisitos previstos en la letra a) del número 4º del apartado 1 del artículo 70, en la Disposición Adicional Octava o en la Disposición Adicional Novena de esta Norma Foral.

5.ª Las prestaciones percibidas por los beneficiarios de los planes de previsión social empresarial.

6.ª Las prestaciones por jubilación e invalidez percibidas por los beneficiarios de contratos de seguro colectivo, distintos de los planes de previsión social empresarial, que instrumenten los compromisos por pensiones asumidos por las empresas, en los términos previstos en la Disposición Adicional Primera del texto refundido de la Ley de Regulación de Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre, y en su normativa de desarrollo, en la medida en que su cuantía exceda de las contribuciones imputadas fiscalmente y de las aportaciones directamente realizadas por el trabajador.

7.ª (5) Las prestaciones percibidas por los beneficiarios de los planes de previsión asegurados, incluyendo las cantidades dispuestas anticipadamente en los supuestos previstos en el apartado 8 del artículo 8 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por Real Decreto Legislativo 1/2002, de 29 de noviembre.

8.ª Las prestaciones percibidas por los beneficiarios de los seguros de dependencia conforme a lo dispuesto en la Ley 39/2006, de 14 de diciembre, de promoción de la autonomía personal y atención a las personas en situación de dependencia.

b) Las cantidades que se abonen por razón de su cargo a los Diputados en el Parlamento Europeo, a los Diputados y Senadores de las Cortes Generales, a los miembros del Parlamento Vasco o de otras Asambleas Legislativas Autonómicas, Procuradores de Juntas Generales, Concejales de Ayuntamiento y miembros de las Diputaciones Forales u otras Entidades Locales, excluyéndose, en todo caso, la parte de las mismas que dichas Instituciones asignen para gastos de viaje y desplazamiento.

c) Las remuneraciones de los funcionarios españoles en organismos internacionales, sin perjuicio de lo previsto en los convenios o tratados internacionales.

d) Las cantidades que se obtengan por el desempeño de funciones de ministro o sacerdote de las confesiones religiosas legalmente reconocidas.

e) Las retribuciones de los administradores y miembros de los Consejos de Administración, de las Juntas que hagan sus veces y demás miembros de otros órganos representativos.

f) Los derechos especiales de contenido económico que se reserven los fundadores o promotores de una sociedad como remuneración de servicios personales.

g) Las becas, cuando se deriven de una relación de las descritas en el artículo 15 de esta Norma Foral, y sin perjuicio de lo dispuesto en el artículo 9 de la misma.

h) Las retribuciones percibidas por quienes colaboren en actividades humanitarias o de asistencia social, sin perjuicio de lo dispuesto en el artículo 9 de esta Norma Foral.

i) Las pensiones compensatorias recibidas del cónyuge o de la pareja de hecho, y las anualidades por alimentos, sin perjuicio de lo dispuesto en el apartado 1 del artículo 9 de esta Norma Foral.

No tendrán esta consideración cuando sea de aplicación lo dispuesto en el segundo párrafo del artículo 69 de esta Norma Foral.

j) Las retribuciones derivadas de relaciones laborales de carácter especial.

k) Las cantidades percibidas por los cargos políticos de elección popular, así como por los cargos de libre designación en virtud de cese en su cargo, cualquiera que fuera la causa y el tiempo de ejercicio del mismo.

l) (35) Los rendimientos derivados de impartir cursos, conferencias, coloquios, seminarios y similares.

No obstante, cuando la obtención de los rendimientos a que se refiere esta letra l) requiera la ordenación por cuenta propia de medios de producción y de recursos humanos o de uno de ambos, con la finalidad de intervenir en la producción o distribución de bienes o servicios, se calificarán como rendimientos de actividades económicas.

m) (35) Los rendimientos derivados de la elaboración de obras literarias, artísticas o científicas, siempre que se ceda el derecho a su explotación. No obstante, cuando la obtención de los rendimientos a que se refiere esta letra m) requiera la ordenación por cuenta propia de medios de producción y de recursos humanos o de uno de ambos, con la finalidad de intervenir en la producción o distribución de bienes o servicios, se calificarán como rendimientos de actividades económicas.

Artículo 19. Rendimiento íntegro del trabajo.

1. (29) (37) El rendimiento íntegro del trabajo estará constituido, con carácter general, por la totalidad de los rendimientos definidos en los artículos anteriores de este Capítulo.

En particular, se computarán en su totalidad la parte de las prestaciones a que se refiere la letra a) del artículo 18 de esta Norma Foral que no se corresponda con los rendimientos previstos en la letra e) del artículo 37 de esta Norma Foral, cuando se perciban en forma de renta, así como las contribuciones empresariales imputadas que reduzcan la base imponible. Se computarán también en su totalidad los rendimientos correspondientes a indemnizaciones por despido o cese que superen las cuantías que gocen de exención en este Impuesto que sean percibidas en forma de renta, sin perjuicio de lo previsto en la Disposición Adicional Vigesimoprimera de esta Norma Foral.

2. No obstante, en los supuestos que se relacionan en este apartado, el rendimiento íntegro del trabajo se obtendrá por la aplicación de los siguientes porcentajes al importe total de los rendimientos definidos en los artículos anteriores de este Capítulo:

a) Cuando los rendimientos de trabajo tengan un período de generación superior a dos años y no se obtengan de forma periódica o recurrente, el 60 por ciento; este porcentaje será del 50 por ciento en el supuesto de que el período de generación sea superior a cinco años o se califiquen reglamentariamente como obtenidos de forma notoriamente irregular en el tiempo.

El cómputo del período de generación, en el caso de que estos rendimientos se cobren de forma fraccionada, deberá tener en cuenta el número de años de fraccionamiento, en los términos que reglamentariamente se establezcan.

La cuantía de los rendimientos sobre los que se aplicará el conjunto de porcentajes de integración inferiores al 100 por ciento a los que se refiere este apartado no podrá superar el importe de 300.000 euros anuales. El exceso sobre el citado importe se integrará al 100 por ciento.

Cuando se hayan percibido rendimientos a los que sean de aplicación distintos porcentajes de integración inferiores al 100 por ciento, a los efectos de computar el límite de 300.000 euros previsto en el párrafo anterior, se considerarán en primer lugar aquéllos a los que correspondan los porcentajes de integración más reducidos.

b) (35) En el caso de las prestaciones contempladas en la letra a) del artículo 18 de esta Norma Foral, excluidas las previstas en el número 6.º, que se perciban en forma de capital, la integración de la cantidad percibida se realizará al 100 por ciento.

No obstante, lo previsto en el párrafo anterior, la cantidad percibida en forma de capital que no se corresponda con los rendimientos previstos en la letra e) del artículo 37 de esta Norma Foral se integrará al 70 por ciento en el supuesto de la primera prestación que se perciba por cada una de las diferentes contingencias, siempre que hayan transcurrido más de dos años desde la primera aportación. El plazo de dos años no resultará exigible en el caso de prestaciones por invalidez o dependencia.

Lo dispuesto en el párrafo anterior no será de aplicación a las prestaciones percibidas en forma de capital contempladas en los números 1º, 2º y 4º de la letra a) del artículo 18, cuando en este caso las mutualidades de previsión social actúen como sistemas alternativos al Régimen Especial de la Seguridad Social de los Trabajadores por Cuenta Propia o Autónomos. En tales casos se tributará de acuerdo con lo previsto en la letra a) anterior.

El tratamiento establecido en esta letra será también de aplicación a las cantidades percibidas en los supuestos de enfermedad grave y desempleo de larga duración, así como en los de rescate de derechos económicos o derechos consolidados o de baja voluntaria o forzosa.

A los efectos previstos en esta letra, se entenderá por primera cantidad percibida el conjunto de las cuantías percibidas en forma de capital en el mismo período impositivo.

(3)

c) En el caso de rendimientos derivados de prestaciones percibidas en forma de capital de los contratos de seguros colectivos a los que se refiere el número 6º de la letra a) del artículo 18 de esta Norma Foral cuando las aportaciones efectuadas por los empresarios hayan sido imputadas a las personas a quienes se vinculen las prestaciones:

a’) En el caso de prestaciones por jubilación:

- el 60 por ciento, cuando correspondan a primas satisfechas con más dos años de antelación a la fecha en que se perciban.

- el 25 por ciento, cuando correspondan a primas satisfechas con más de cinco años de antelación a la fecha en que se perciban. Este mismo porcentaje resultará de aplicación al rendimiento total derivado de prestaciones de estos contratos cuando hayan transcurrido más de ocho años desde el pago de la primera prima, siempre que las primas satisfechas a lo largo de la duración del contrato guarden una periodicidad y regularidad suficientes, en los términos que reglamentariamente se establezcan.

b’) En el caso de prestaciones por invalidez:

- el 25 por ciento, cuando la invalidez tenga lugar en los términos y grados que se fijen reglamentariamente o las prestaciones deriven de contratos de seguros concertados con más de ocho años de antigüedad, siempre que las primas satisfechas a lo largo de la duración del contrato guarden una periodicidad y regularidad suficientes en los términos que reglamentariamente se establezcan;

- el 60 por ciento, cuando no se cumplan los requisitos anteriores.

Asimismo, este tratamiento será aplicable a las prestaciones de invalidez, percibidas en forma de capital, derivadas de los contratos de seguro colectivo temporal de riesgo puro a que se refiere la letra f) del apartado 2 del artículo 17 de esta Norma Foral.

En el caso de prestaciones percibidas en forma de capital de los contratos de seguros colectivos a los que se refiere el número 6º de la letra a) del artículo 18 de esta Norma Foral cuando las aportaciones efectuadas por los empresarios no hayan sido imputadas a las personas a quienes se vinculen las prestaciones, el 60 por ciento:

- cuando se trate de prestaciones de invalidez.

- cuando correspondan a primas satisfechas con más de dos años de antelación a la fecha en que se perciban.

Reglamentariamente podrán establecerse fórmulas simplificadas para la aplicación de los porcentajes a que se refiere esta letra c).

d) (29)

(3).La cuantía de los rendimientos a que se refieren las letras b) y c) de este apartado sobre los que se aplicarán los porcentajes de integración inferiores al 100 por ciento no podrán superar el importe de 300.000 euros anuales. El exceso sobre el citado importe se integrará al 100 por ciento.

Artículo 20. Opciones sobre acciones.

1. En los supuestos de rendimientos del trabajo que se pongan de manifiesto con ocasión del ejercicio de opciones sobre acciones de la entidad en la que se presten servicios, de cualquiera del grupo de sociedades o de cualquier otra entidad con la que exista vinculación, se tendrán en cuenta las siguientes especificidades para la determinación del rendimiento íntegro del trabajo:

a) Sólo se considerará que el rendimiento tiene un período de generación superior a dos o a cinco años, y que no se obtiene de forma periódica o recurrente, cuando el ejercicio del derecho de opción se efectúe transcurridos, respectivamente, más de dos o de cinco años desde su concesión si, además, no se conceden anualmente.

b) La cuantía del rendimiento sobre la que se aplicarán los porcentajes de integración a que se refiere la letra a) del apartado 2 del artículo anterior, no podrá superar el importe que resulte de multiplicar la cantidad que reglamentariamente se determine por el número de años de generación del rendimiento.

2. El importe del límite a que se refiere el apartado anterior se duplicará cuando las entregas de opciones sobre acciones cumplan los siguientes requisitos:

a) Las acciones o participaciones adquiridas deberán mantenerse, al menos, durante 3 años, a contar desde el ejercicio de la opción de compra.

b) La oferta de opciones de compra deberá realizarse en las mismas condiciones a todos los trabajadores de la empresa, grupo o subgrupos de empresa.

## NF-33-2013 · 5209-5215

Décima. Régimen fiscal de determinados contratos de seguros nuevos.

La aplicación del porcentaje del 25 por ciento para la obtención del rendimiento íntegro, prevista en la letra c) del apartado 2 del artículo 19 de esta Norma Foral sólo será de aplicación a los contratos de seguros concertados desde el 31 de diciembre de 1994.

Decimoprimera. Seguros colectivos de vida que generan rendimientos del trabajo sin imputación de primas a los empleados.

No obstante lo dispuesto en letra c) del apartado 2 del artículo 19 de esta Norma Foral, en los supuestos de contratos de seguro concertados con anterioridad al 1 de enero de 2003, en los que todas las primas hubieran sido satisfechas con anterioridad al 11 de abril de 2003 sin ser objeto de imputación fiscal como rendimiento del trabajo en especie a los empleados, será de aplicación lo establecido en la Disposición Transitoria Decimoquinta de la Norma Foral 35/1998, de 16 de diciembre, del Impuesto sobre la Renta de las Personas Físicas.

## NF-33-2013 · 5327-5331

Trigésimo primera. (35) Régimen transitorio para las prestaciones percibidas en forma de capital contempladas en la letra a) del artículo 18 de esta Norma Foral, excluidas las previstas en su número 6º.

Las personas contribuyentes podrán optar por aplicar el régimen previsto en la letra b) del apartado 2 del artículo 19, en su redacción vigente a 31 de diciembre de 2025, a la parte de las prestaciones percibidas en forma de capital contempladas en la letra a) del artículo 18 de esta Norma Foral, excluidas las previstas en el número 6.º de dicha letra a), que deriven de las aportaciones y contribuciones empresariales realizadas con anterioridad al 1 de enero de 2026.

En los supuestos previstos en el párrafo anterior no será de aplicación lo previsto en la letra e) del artículo 37 y en la letra b) del artículo 63 de esta Norma Foral.

## W2-VI-02 · Integración del rendimiento íntegro del trabajo

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

# Art. 19.2 y DT 10. El límite de las opciones restringe la base reducida,
# nunca el importe bruto que se incorpora al cálculo.
declaration structure AlavaReducedAmounts:
  data irregular_half content decimal
  data irregular_sixty content decimal
  data insurance_quarter content decimal
  data insurance_sixty content decimal
  data capital_seventy content decimal

declaration scope AlavaIntegrationRate:
  input item content AlavaEmploymentIncomeItem
  input annual_limit content money
  internal amount content decimal
  internal eligible_years content boolean
  internal option_limit content decimal
  internal eligible_amount content decimal
  internal irregular_rate content decimal
  internal insurance_rate content decimal
  internal recent_contract content boolean
  internal capital_rate content decimal
  output amounts content AlavaReducedAmounts

scope AlavaIntegrationRate:
  definition amount equals positive of item.gross_amount
  definition eligible_years equals
    if item.kind = StockOption then item.granted_annually = false
    else item.kind = Irregular and item.periodic_or_recurring = false

  label standard_limit
  definition option_limit equals (positive of annual_limit)
    * (decimal of (Integer.max of 0, item.generation_years_for_limit))
  exception standard_limit
  definition option_limit
  under condition item.held_three_years and item.uniform_offer
  consequence equals 2.0 * (positive of annual_limit)
    * (decimal of (Integer.max of 0, item.generation_years_for_limit))
  definition eligible_amount equals
    if item.kind = StockOption then Decimal.min of amount, option_limit else amount

  label ordinary_generation
  definition irregular_rate equals
    if eligible_years and item.generation_period_years > 2.0 then 60% else 100%
  exception ordinary_generation
  definition irregular_rate
  under condition (item.kind = Irregular and item.notoriously_irregular)
    or (eligible_years and item.generation_period_years > 5.0)
  consequence equals 50%

  label capital_payment
  definition capital_rate equals 100%
  exception capital_payment
  definition capital_rate
  under condition item.kind = CapitalBenefit and item.first_benefit_for_contingency
    and (item.first_contribution_more_than_two_years_ago or item.disability_or_dependency)
  consequence equals 70%

  assertion if item.kind = InsuredDisability or item.kind = InsuredRetirement
    then item.insurance_contract_date != Absent else true
  definition recent_contract equals
    match item.insurance_contract_date with pattern
    -- Absent: false
    -- Present content d: d >= |1994-12-31|

  label ordinary_insurance
  definition insurance_rate equals
    if item.kind = InsuredDisability
      or (item.kind = InsuredRetirement and item.premium_age_years > 2.0)
    then 60% else 100%
  exception ordinary_insurance
  definition insurance_rate
  under condition recent_contract and item.employer_premiums_imputed
    and ((item.kind = InsuredDisability
          and (item.disability_degree_qualifies or item.regular_contract_over_eight_years))
      or (item.kind = InsuredRetirement
          and (item.premium_age_years > 5.0 or item.regular_contract_over_eight_years)))
  consequence equals 25%

  definition amounts equals AlavaReducedAmounts {
      -- irregular_half: if irregular_rate = 50% then eligible_amount else 0.0
      -- irregular_sixty: if irregular_rate = 60% then eligible_amount else 0.0
      -- insurance_quarter: if insurance_rate = 25% then amount else 0.0
      -- insurance_sixty: if insurance_rate = 60% then amount else 0.0
      -- capital_seventy: if capital_rate = 70% then amount else 0.0
    }

# Se resta del bruto únicamente la parte no integrada. Cada grupo consume
# su propio límite anual empezando por el porcentaje de integración menor.
declaration structure AlavaIntegration:
  data excluded_amount content decimal
  data excess_amount content decimal

declaration integrate content AlavaIntegration
  depends on rows content list of AlavaReducedAmounts
  equals
    let half equals Decimal.sum of (map each r among rows to r.irregular_half) in
    let sixty equals Decimal.sum of (map each r among rows to r.irregular_sixty) in
    let quarter equals Decimal.sum of (map each r among rows to r.insurance_quarter) in
    let insured equals Decimal.sum of (map each r among rows to r.insurance_sixty) in
    let capital equals Decimal.sum of (map each r among rows to r.capital_seventy) in
    let limit_amount equals 300000.0 in
    let a_first equals Decimal.min of limit_amount, half in
    let a_second equals Decimal.min of (limit_amount - a_first), sixty in
    let bc_first equals Decimal.min of limit_amount, quarter in
    let bc_second equals Decimal.min of (limit_amount - bc_first), insured in
    let bc_third equals Decimal.min of (limit_amount - bc_first - bc_second), capital in
    AlavaIntegration {
      -- excluded_amount: a_first * 50% + a_second * 40%
        + bc_first * 75% + bc_second * 40% + bc_third * 30%
      -- excess_amount: half + sixty - a_first - a_second
        + quarter + insured + capital - bc_first - bc_second - bc_third
    }

scope AlavaEmploymentGrossIncome:
  definition gross_employment_income equals
    let total equals Decimal.sum of
      (map each item among employment_income_items to (positive of item.gross_amount)) in
    let rows equals map each payment among employment_income_items to
      (output of AlavaIntegrationRate with {
        -- item: payment -- annual_limit: regulatory_limit_per_generation_year
      }).amounts in
    $1 * ((positive of ordinary_employment_income) + total - (integrate of rows).excluded_amount)
  definition reduced_integration_excess equals
    let rows equals map each payment among employment_income_items to
      (output of AlavaIntegrationRate with {
        -- item: payment -- annual_limit: regulatory_limit_per_generation_year
      }).amounts in
    $1 * (integrate of rows).excess_amount
```
