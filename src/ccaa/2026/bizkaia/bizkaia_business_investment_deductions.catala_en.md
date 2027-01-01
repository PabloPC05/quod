> Module Bizkaia_business_investment_deductions
> Using Fiscal_types

# Norma Foral 13/2013 de Bizkaia — deducciones de los artículos 89, 90 y 90 bis

Texto legal literal copiado sin modificar de `sources/ccaa/2026/bizkaia/NF-13-2013.md`, norma fijada en `sources/MANIFEST.json`.

## `catala-metadata` congelada por el Planner

```catala-metadata
declaration scope BizkaiaWorkerParticipationDeduction:
  # Art. 89.1: 10 % con 1.200 euros de límite anual y 15 % con 1.800 para mujeres, de «las
  # cantidades satisfechas en metálico en el período impositivo destinadas a la adquisición o
  # suscripción de acciones o participaciones en la entidad o en cualquiera del grupo de
  # sociedades, en la que prestan sus servicios como personas trabajadoras».
  input cash_paid_for_shares content money
  # Art. 89.3: 10 % con 6.000 y 15 % con 9.000, de «las cantidades satisfechas en metálico en el
  # período impositivo, provenientes de préstamos de Fondos constituidos por las Administraciones
  # Públicas vascas». El «Asimismo» del apartado 3 añade una deducción acumulable: cada base se
  # acota con su propio límite y los dos importes se suman.
  input amounts_financed_by_basque_public_funds_loans content money
  input taxpayer_is_woman content boolean
  output worker_participation_deduction content money

declaration structure BizkaiaNewCompanyInvestment:
  # Arts. 90.1 a 3: cada inversión conserva su clasificación y la parte excluida por superar
  # el 25 % de participación.
  data acquisition_value_of_shares content money
  data shares_over_25_percent_of_capital content money
  data innovative_or_silver_economy_company content boolean

declaration scope BizkaiaNewCompanyInvestmentDeduction:
  # Art. 90.7: aplicar una sola vez al total del período el 20 % de la base liquidable.
  input investments content list of BizkaiaNewCompanyInvestment
  input taxpayer_is_woman content boolean
  input contributor_taxable_base content money
  output new_company_investment_deduction content money

declaration scope BizkaiaEuropeanFundsDeduction:
  # Art. 90 bis: 15 % de las cantidades satisfechas, con el límite de 750 euros anuales.
  input amounts_paid_for_fund_units content money
  output european_funds_deduction content money
```

## Texto literal

Artículo 89. Deducción por participación de los trabajadores en la empresa.

1. Las personas contribuyentes podrán aplicar una deducción del 10 por 100, con un límite anual máximo de 1.200 euros y del 15 por 100, con el límite de 1.800 euros si son mujeres, de las cantidades satisfechas en metálico en el período impositivo destinadas a la adquisición o suscripción de acciones o participaciones en la entidad o en cualquiera del grupo de sociedades, en la que prestan sus servicios como personas trabajadoras.

2. Además de lo anterior, deben reunirse los siguientes requisitos:

a) Los valores no deben estar admitidos a negociación en alguno de los mercados regulados.

b) Las entidades deben tener la consideración de micro, pequeña o mediana empresa, según lo previsto en la Norma Foral del Impuesto sobre Sociedades.

c) En el caso de grupo de sociedades previsto en el artículo 42 del Código de Comercio, también será de aplicación esta deducción respecto de las acciones o participaciones de cualquier sociedad que forme parte del grupo y que cumpla los requisitos establecidos en las dos letras anteriores.

d) La adquisición o suscripción debe derivarse de una oferta realizada a todos los trabajadores de las entidades, en igualdad de condiciones para todos ellos, sin que suponga discriminación para alguno o algunos de ellos.

e) Cada trabajador, conjuntamente con su cónyuge o pareja de hecho, y familiares hasta el cuarto grado inclusive, no deben tener una participación directa o indirecta en la entidad o en cualquier otra del grupo, superior al 5 por 100.

f) Las acciones o participaciones que dan derecho a esta deducción deben mantenerse durante al menos cinco años. El incumplimiento de este plazo motivará la obligación de ingresar las cantidades deducidas de forma indebida, con los correspondientes intereses de demora. Este ingreso se realizará sumando la cantidad indebidamente deducida a la cuota diferencial correspondiente al período impositivo en que se produzca el incumplimiento. No obstante, el contribuyente podrá optar por realizar el ingreso de las cantidades indebidamente deducidas, con los correspondientes intereses de demora, en un momento anterior.

g) En el caso de aportaciones al capital social de cooperativas, las aportaciones deberán tener el carácter de obligatorias de acuerdo con lo dispuesto en la Ley 11/2019, de 20 de diciembre, de Cooperativas de Euskadi.

3. Asimismo, las personas contribuyentes podrán aplicar una deducción del 10 por 100, con un límite anual máximo de 6.000 euros y del 15 por 100, con un límite de 9.000 euros si son mujeres, de las cantidades satisfechas en metálico en el período impositivo, provenientes de préstamos de Fondos constituidos por las Administraciones Públicas vascas, que se destinen a la adquisición o suscripción de acciones o participaciones en la entidad o en cualquiera del grupo de sociedades, en la que prestan sus servicios como personas trabajadoras.

Los valores objeto de adquisición o suscripción no deben estar admitidos a negociación en ninguno de los mercados regulados y las entidades a las que pertenezcan deben tener la consideración de micro, pequeña o mediana empresa, según lo previsto en la Norma Foral del Impuesto sobre Sociedades.

Reglamentariamente se podrán establecer requisitos adicionales para la aplicación de la deducción contemplada en este apartado.

4. A efectos de lo previsto en el apartado 3 del artículo 117 de la Norma Foral General Tributaria del Territorio Histórico de Bizkaia, para poder practicar las deducciones contempladas en este artículo se precisará que el o la contribuyente opte expresamente por su aplicación al presentar la declaración del ejercicio al que correspondan. La opción ejercitada para un período impositivo podrá ser modificada con posterioridad una vez finalizado el plazo voluntario de declaración del Impuesto y siempre que no se haya producido un requerimiento previo de la Administración tributaria.

Artículo 90. Deducción por inversión en microempresas, pequeñas o medianas empresas de nueva o reciente creación, innovadoras o vinculadas con la economía plateada.

1. Las personas contribuyentes podrán aplicar una deducción del 25 por 100 y del 30 por 100 si son mujeres, de las cantidades satisfechas por la suscripción o adquisición de acciones o participaciones en empresas que tengan la consideración de microempresa, pequeña o mediana empresa conforme a lo dispuesto en el artículo 13 de la Norma Foral del Impuesto sobre Sociedades, pudiendo, además de la aportación temporal al capital, aportar sus conocimientos empresariales o profesionales adecuados para el desarrollo de la entidad en la que invierten, en los términos que establezca el acuerdo de inversión entre el o la contribuyente y la entidad.

Para la aplicación de esta deducción es necesario que la empresa cuente con los medios personales y materiales para el ejercicio de la nueva actividad económica. No se considerará cumplido este requisito respecto de las sociedades creadas como consecuencia de una operación de fusión, escisión, aportación de activos, cesión global del activo y pasivo, aportaciones de ramas de actividad, agrupaciones de interés económico, uniones temporales de empresas y cualquier otra forma u operación que no implique de forma real y efectiva la aparición de una nueva actividad económica.

No darán derecho a la aplicación de la presente deducción la suscripción o adquisición de acciones o participaciones en una entidad a través de la cual se ejerza la misma actividad que se venía ejerciendo anteriormente mediante otra titularidad.

2. La deducción establecida en el apartado anterior será del 35 por 100 y del 40 por 100 para las mujeres, de las cantidades satisfechas, cuando se trate de la suscripción o adquisición de acciones o participaciones de empresas innovadoras o de aquellas cuyo objeto social se encuentre directamente vinculado con la economía plateada, que tengan la consideración de microempresa, pequeña o mediana empresa conforme a lo dispuesto en el artículo 13 de la Norma Foral del Impuesto sobre Sociedades.

A los efectos de lo dispuesto en este apartado:

a) Se considerarán empresas innovadoras las que cumplan, en el ejercicio de toma de la participación, lo dispuesto en el apartado 80 del artículo 2 del Reglamento (UE) número 651/2014, de la Comisión, de 17 de junio de 2014, por el que se declaran determinadas categorías de ayudas compatibles con el mercado interior en aplicación de los artículos 107 y 108 del Tratado.

b) Se entenderá por economía plateada el conjunto de las oportunidades derivadas del impacto económico y social de las actividades realizadas y demandadas por el sector de las personas mayores. Los requisitos y condiciones para considerar que el objeto social de una entidad se encuentra directamente vinculado con este sector se determinarán de forma reglamentaria.

3. La base de la deducción a que se refieren los apartados anteriores de este artículo estará formada por el valor de adquisición de las acciones o participaciones adquiridas o suscritas dentro del período impositivo, sin que puedan formar parte de la misma el valor de adquisición de las acciones o participaciones que impliquen una participación en el capital de la entidad superior al 25 por 100, tomando en consideración la totalidad de las acciones o participaciones poseídas por el o la contribuyente y las personas o entidades vinculadas con el mismo en los términos previstos en el artículo 42.3 de la Norma Foral del Impuesto sobre Sociedades.

A efectos del cálculo del porcentaje al que se refiere el párrafo anterior, se tendrá en cuenta la participación directa o indirecta del o de la contribuyente, junto con la que posean en la misma entidad su cónyuge o pareja de hecho o cualquier persona unida al o a la contribuyente por vínculo de parentesco, en línea recta o colateral, por consanguinidad o afinidad, hasta el segundo grado incluido.

4. Para aplicar las deducciones establecidas en los apartados anteriores:

a) La entidad cuyas acciones o participaciones se adquieran o suscriban, respecto de las que se vaya a aplicar, deberá revestir la forma de Sociedad Anónima, Sociedad de Responsabilidad Limitada, Cooperativa, Sociedad Anónima Laboral o Sociedad de Responsabilidad Limitada Laboral, en los términos previstos en el texto refundido de la Ley de Sociedades de Capital, aprobado por el Real Decreto Legislativo 1/2010, de 2 de julio, y en la Ley 44/2015, de 14 de octubre, de Sociedades Laborales y Participadas, y no estar admitida a negociación en ningún mercado organizado.

Este requisito deberá cumplirse durante todos los años de tenencia de la acción o participación y se entenderá, asimismo, cumplido cuando se adquieran o suscriban acciones o participaciones de entidades residentes en el extranjero que tengan una forma jurídica de naturaleza análoga a la de alguna de las previstas en esta letra a).

b) Las acciones o participaciones en la entidad deberán adquirirse por el o la contribuyente, bien en el momento de la constitución de aquélla, bien mediante ampliación de capital o adquirirse en el mercado secundario en los cinco años siguientes a dicha constitución, y permanecer en su patrimonio por un plazo superior a cinco años.

En el supuesto a que se refiere la letra a) del apartado 2 de este artículo, las acciones o participaciones deberán suscribirse o adquirirse en el plazo de los siete años siguientes a dicha constitución, aunque este plazo no será exigible en el supuesto de entidades que necesiten una inversión inicial de financiación de riesgo que, sobre la base de un plan de negocio elaborado con vistas a introducirse en un nuevo mercado geográfico o de productos, sea superior al 50 por 100 de la media de su volumen de operaciones anual en los cinco años anteriores.

5. La presente deducción no resultará de aplicación a las inversiones realizadas en las entidades que se encuentren en alguno de los siguientes supuestos:

a) Empresas que estén sujetas a una orden de recuperación pendiente tras una decisión previa de la Comisión Europea que haya declarado una ayuda ilegal e incompatible con el mercado interior.

b) Empresas en crisis de conformidad con lo dispuesto en el apartado 18 del artículo 2 del Reglamento (UE) número 651/2014, de la Comisión, de 17 de junio de 2014, por el que se declaran determinadas categorías de ayudas compatibles con el mercado interior en aplicación de los artículos 107 y 108 del Tratado.

c) Empresas que hubieran superado o que superaran con ocasión de la emisión de las acciones o participaciones a que hacen referencia los apartados 1 y 2 de este artículo el importe total de financiación de riesgo a que se refiere el apartado 9 del artículo 21 del Reglamento mencionado en la letra anterior.

6. Para la práctica de la presente deducción será necesario obtener una certificación expedida por la entidad cuyas acciones o participaciones se hayan suscrito o adquirido, indicando el cumplimiento de los requisitos exigidos a dicha entidad para tener derecho a la correspondiente deducción en el período impositivo en el que se produjo la adquisición de las mismas.

Adicionalmente, en el supuesto regulado en la letra a) del apartado 2, la entidad deberá aportar justificación documental del cumplimiento de los requisitos establecidos en el apartado 80 del artículo 2 del Reglamento a que se refieren las letras b) y c) del apartado anterior.

7. La cantidad máxima deducible en el período impositivo no podrá superar el 20 por 100 de la base liquidable correspondiente al o a la contribuyente, sin que los mismos fondos puedan dar derecho a deducción en más de una persona o entidad.

Las cantidades no deducidas por superarse los límites establecidos podrán aplicarse, respetando los mismos, en las declaraciones de los periodos impositivos que concluyan en los cinco años inmediatos y sucesivos.

8. En el caso de incumplimiento de los requisitos a los que se refieren los apartados 1 a 7 anteriores, la o el contribuyente deberá incluir, en la declaración correspondiente al período impositivo en que se hubiera producido dicho incumplimiento, la cuota derivada de la deducción junto con los intereses de demora correspondientes.

9. La práctica de la deducción regulada en este artículo constituye una opción que debe ser ejercitada con la presentación de la declaración, en el sentido de lo dispuesto en el artículo 105 de esta Norma Foral. La opción ejercitada para un período impositivo podrá ser modificada con posterioridad una vez finalizado el plazo voluntario de declaración del Impuesto y siempre que no se haya producido un requerimiento previo de la Administración tributaria.

Artículo 90 bis. Deducción por inversión en Fondos Europeos para el impulso de la innovación.

1. Los y las contribuyentes podrán aplicar una deducción del 15 por ciento de las cantidades satisfechas en el período impositivo, destinadas a la adquisición de participaciones de Fondos europeos para el impulso a la innovación que cumplan los requisitos previstos en el artículo 4 de la Norma Foral 02/2018, de 21 de marzo.

Asimismo los y las contribuyentes podrán aplicar idéntica deducción por las cantidades que se depositen en entidades de crédito, en cuentas destinadas a la adquisición de participaciones en dichos fondos.

2. La deducción a que se refiere el apartado anterior no podrá superar la cantidad de 750 euros anuales.

3. Las participaciones o las cantidades depositadas deberán mantenerse durante un plazo de cinco años a contar desde la fecha de la adquisición o desde la apertura del depósito.

No se entenderá incumplido el requisito de mantenimiento en el supuesto de fallecimiento del o de la contribuyente titular de las participaciones o del depósito antes de la finalización del plazo a que se refiere el párrafo anterior.

El incumplimiento por el o por la contribuyente del plazo de mantenimiento señalado, de la entidad financiera de destinar los importes depositados a la adquisición de participaciones en Fondos europeos para el impulso a la innovación o el incumplimiento por parte de estos de los requisitos previstos en el artículo 4 de la Norma Foral 02/2018, de 21 de marzo, motivará la obligación de ingresar las cantidades deducidas de forma indebida, con los correspondientes intereses de demora. Este ingreso se realizará sumando la cantidad indebidamente deducida a la cuota diferencial correspondiente al período impositivo en que se produzca cualquiera de dichos incumplimientos. No obstante, el o la contribuyente podrá optar por realizar el ingreso de las cantidades indebidamente deducidas, junto con los correspondientes intereses de demora, en un momento anterior.

4. Lo dispuesto en el presente artículo no será de aplicación respecto a las participaciones adquiridas en relación con las que el o la contribuyente haya aplicado lo dispuesto en el apartado 4 del artículo 48 de esta Norma Foral.

5. La práctica de la deducción regulada en este artículo constituye una opción que debe ser ejercitada con la presentación de la declaración, en el sentido de lo dispuesto en el artículo 105 de esta Norma Foral. La opción ejercitada para un período impositivo podrá ser modificada con posterioridad una vez finalizado el plazo voluntario de declaración del Impuesto y siempre que no se haya producido un requerimiento previo de la Administración tributaria.

CAPÍTULO VI DEDUCCIONES POR DONATIVOS

Artículo 91. Deducciones por actividades de mecenazgo.

1. Los y las contribuyentes podrán aplicar las deducciones previstas para este Impuesto en la Norma Foral de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo.

2. La base de la deducción a que se refiere este artículo no podrá exceder del 35 por 100 de la base imponible de este Impuesto, considerándose como tal el importe resultante de sumar las bases imponibles general y del ahorro previstas en los artículos 65 y 66 de esta Norma Foral.

Las cantidades no deducidas por superarse este límite, podrán aplicarse, respetando el mismo, en las autoliquidaciones de los periodos impositivos que concluyan en los cinco años inmediatos y sucesivos.

3. La aplicación de lo dispuesto en este artículo tiene la consideración de opción que debe ejercitarse con la presentación de la declaración a los efectos de lo dispuesto en el artículo 105 de esta Norma Foral. La opción ejercitada para un período impositivo podrá ser modificada con posterioridad una vez finalizado el plazo voluntario de declaración del Impuesto y siempre que no se haya producido un requerimiento previo de la Administración tributaria.

CAPITULO VI BIS DEDUCCIONES POR APORTACIONES A SISTEMAS DE PREVISIÓN SOCIAL

## Formalización

```catala
scope BizkaiaWorkerParticipationDeduction:
  # Art. 89.1: el límite anual y el porcentaje varían según sexo; se limita el resultado de cada base.
  definition worker_participation_deduction equals
    $1.00 * (
      if taxpayer_is_woman then
        Decimal.min of ((decimal of $1,800.00), ((decimal of (Money.max of ($0, cash_paid_for_shares))) * 15%))
        + Decimal.min of ((decimal of $9,000.00), ((decimal of (Money.max of ($0, amounts_financed_by_basque_public_funds_loans))) * 15%))
      else
        Decimal.min of ((decimal of $1,200.00), ((decimal of (Money.max of ($0, cash_paid_for_shares))) * 10%))
        + Decimal.min of ((decimal of $6,000.00), ((decimal of (Money.max of ($0, amounts_financed_by_basque_public_funds_loans))) * 10%)))

scope BizkaiaNewCompanyInvestmentDeduction:
  # Arts. 90.1 a 3: sumar en decimal los importes de cada inversión tras excluir la parte
  # correspondiente a participaciones superiores al 25 %; art. 90.7: limitar el total anual.
  definition new_company_investment_deduction equals
    let investment_deduction_before_annual_limit equals
      Decimal.sum of (map each investment among investments to
        let eligible_investment equals Decimal.max of 0.0,
          ((decimal of investment.acquisition_value_of_shares)
            - (decimal of investment.shares_over_25_percent_of_capital)) in
        eligible_investment *
          (if investment.innovative_or_silver_economy_company then
            (if taxpayer_is_woman then 40% else 35%)
          else (if taxpayer_is_woman then 30% else 25%))) in
    money of (Decimal.min of
      (Decimal.max of 0.0, ((decimal of contributor_taxable_base) * 20%)),
      investment_deduction_before_annual_limit)

scope BizkaiaEuropeanFundsDeduction:
  # Art. 90 bis.1 y 2: 15 % con límite anual de 750 euros.
  definition european_funds_deduction equals
    $1.00 * (Decimal.min of ((decimal of $750.00), ((decimal of (Money.max of ($0, amounts_paid_for_fund_units))) * 15%)))
```
