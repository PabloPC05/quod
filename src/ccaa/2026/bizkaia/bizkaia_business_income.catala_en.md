> Module Bizkaia_business_income
> Using Fiscal_types

```catala-metadata
declaration scope BizkaiaBusinessIncome:
  # Art. 25.1.b): modalidad simplificada si el volumen de operaciones del año anterior no supera
  # 600.000 euros (no se aplica a las actividades agrícolas, ganaderas, forestales y de pesca).
  input volume_of_operations_previous_year content money
  input primary_sector_activity content boolean
  # Art. 25.4: rentas irregulares de la actividad, 60 % / 50 % y tope de 300.000 euros anuales.
  input business_income_items content list of BizkaiaBusinessIncomeItem
  # Art. 25.5: reducción por inicio de actividad, 10 % y 15 % si es mujer.
  input taxpayer_is_woman content boolean
  input first_positive_period_ordinal content integer
  input more_than_half_of_income_from_former_employer content boolean
  internal irregular_business_share content decimal
  internal taxable_business_income content money
  output net_business_income content money
  output simplified_modality_applicable content boolean

declaration enumeration BizkaiaBusinessIncomeKind:
  -- OrdinaryBusinessIncome
  -- IrregularBusinessIncome

declaration structure BizkaiaBusinessIncomeItem:
  data kind content BizkaiaBusinessIncomeKind
  data net_amount content money
  data generation_period_years content integer
  data notoriously_irregular content boolean
  data periodic_or_recurring content boolean

declaration scope BizkaiaAffectedAssets:
  # Art. 26.4: la afectación y la desafectación no constituyen alteración patrimonial y fijan el
  # valor de adquisición de la desafectación: «la diferencia entre el precio de adquisición y las
  # amortizaciones practicadas o que hubieran debido practicarse» en los demás casos, y el valor
  # neto contable en la modalidad normal.
  input asset_acquisition_value content money
  input accumulated_depreciation content money
  input normal_estimation_modality content boolean
  input years_since_affectation content integer
  input reinvested_in_new_assets content boolean
  # Art. 26.5, párrafo 4.º: «Se entenderá que no ha existido esta última, a todos los efectos, si
  # se llevase a cabo la enajenación de los bienes o derechos antes de transcurridos tres años
  # desde su afectación sin reinvertir el importe de la enajenación»; en ese supuesto el bien
  # afecto se incorpora «por el valor por el que los mismos fueron adquiridos» (párrafo 3.º).
  input sold_before_three_years_from_the_affectation content boolean
  output asset_book_value content money
```

## Texto legal literal

Artículo 25. Reglas generales de cálculo del rendimiento neto.

1. El cálculo del rendimiento neto se efectuará mediante el método de estimación directa, el cual tendrá las siguientes modalidades:

a) Normal.

b) Simplificada. Esta modalidad se aplicará para determinadas actividades económicas cuyo volumen de operaciones, para el conjunto de actividades desarrolladas por el contribuyente, no supere 600.000 euros en el año inmediato anterior.

Véase la disposición adicional vigesimonovena de esta Norma Foral, que establece que esta magnitud no resultará de aplicación a las actividades agrícolas y ganaderas, forestales y de pesca de bajura.

En el supuesto de inicio en el ejercicio de la actividad, para el cómputo de la cuantía a que se refiere el párrafo anterior, se atenderá al volumen de las operaciones realizadas en dicho ejercicio.

Si el ejercicio de inicio de la actividad fuese inferior a un año, para el cómputo de la cuantía anterior las operaciones realizadas se elevarán al año.

Para la aplicación de esta modalidad se precisará que el contribuyente lo haga constar expresamente en los términos que reglamentariamente se establezcan.

2. Cuando el contribuyente ceda o preste a terceros de forma gratuita, cuando medie contraprestación y ésta sea notoriamente inferior al valor normal en el mercado de los bienes, derechos y servicios, así como cuando destine al uso o consumo propio bienes, derechos o servicios objeto de la actividad, se atenderá a lo dispuesto en el artículo 58 de esta Norma Foral.

3. Para la determinación del rendimiento neto de las actividades económicas se incluirán las ganancias o pérdidas patrimoniales derivadas de los elementos patrimoniales afectos a las mismas, que se cuantificarán conforme a lo previsto en la Norma Foral del Impuesto sobre Sociedades.

Asimismo, les será de aplicación lo dispuesto en el artículo 36 de la citada Norma Foral, para los supuestos de reinversión de beneficios extraordinarios. La opción por la reinversión se hará constar al presentar la autoliquidación del ejercicio en que se aplique a efectos de lo dispuesto en el apartado 3 del artículo 117 de la Norma Foral General Tributaria del Territorio Histórico de Bizkaia. La opción ejercitada para un período impositivo podrá ser modificada con posterioridad una vez finalizado el plazo voluntario de autoliquidación del Impuesto y siempre que no se haya producido un requerimiento previo de la Administración tributaria.

En su caso, las ganancias o pérdidas resultantes de la aplicación de lo dispuesto en este apartado se sumarán o restarán al rendimiento ordinario de la actividad económica para la determinación del rendimiento neto.

4. Cuando el rendimiento neto de la actividad económica tenga un período de generación superior a dos años y no se obtenga de forma periódica o recurrente, se computará en un 60 por 100; este porcentaje será del 50 por 100 en el supuesto de que el período de generación sea superior a cinco años o se califique reglamentariamente como obtenido de forma notoriamente irregular en el tiempo.

Al margen de los rendimientos calificados como notoriamente irregulares, en ningún caso serán de aplicación los porcentajes de integración señalados en el párrafo anterior a los siguientes supuestos:

a) Rendimientos que deriven de actividades económicas cuyo ejercicio dé lugar a esa clase de rendimientos de forma regular o habitual.

b) Rendimientos derivados de actividades económicas respecto de las que no resulte consustancial, globalmente consideradas, la existencia de ciclos definidos de aplicaciones y de obtenciones de fondos, de manera que no se produzca el transcurso de un plazo superior a dos o a cinco años entre la fecha en la que se efectúa la inversión generadora del rendimiento y su posterior percepción, sin que, por tanto, puedan aplicarse a operaciones concretas y exclusivas de generación de ingresos, consideradas de forma aislada.

El cómputo del período de generación en el caso de que el cobro se efectúe de forma fraccionada, deberá tener en cuenta el número de años de fraccionamiento en los términos que reglamentariamente se establezcan.

La cuantía del rendimiento neto a que se refiere este apartado, sobre la que se aplicarán los porcentajes de integración, no podrá superar el importe de 300.000 euros anuales. El exceso sobre el citado importe se integrará al 100 por 100.

Cuando se hayan percibido rendimientos a los que sean de aplicación distintos porcentajes de integración inferiores al 100 por 100, a los efectos de computar el límite de 300.000 euros previsto en el párrafo anterior, se considerarán en primer lugar aquéllos a los que correspondan los porcentajes de integración más reducidos.

5. Las personas contribuyentes que inicien el ejercicio de una actividad económica podrán reducir en un 10 por 100 el rendimiento neto positivo de la misma y en un 15 por 100 si son mujeres, una vez aplicado, en su caso, lo dispuesto en el apartado anterior, en el primer periodo impositivo en el que este sea positivo y en el periodo impositivo siguiente, siempre que el primer periodo impositivo en que se obtenga dicho rendimiento neto positivo tenga lugar en los cinco primeros periodos impositivos desde el inicio de su actividad.

A estos efectos no se entenderá que se inicia el ejercicio de una actividad económica, cuando la misma se haya desarrollado con anterioridad directa o indirectamente por la persona contribuyente. Se entenderá que la persona contribuyente desarrolla la misma actividad cuando ésta esté clasificada en el mismo grupo dentro de las Tarifas del Impuesto sobre Actividades Económicas.

No resultará de aplicación esta reducción en el periodo impositivo en el que más del 50 por 100 de los ingresos derivados de la actividad económica iniciada procedan de una persona o entidad de la que la persona contribuyente hubiera obtenido rendimientos de trabajo en el año anterior a la fecha de inicio de la actividad.

Artículo 26. Elementos patrimoniales afectos.

1. Se considerarán elementos patrimoniales afectos a una actividad económica:

a) Los bienes inmuebles en los que se desarrolla la actividad del contribuyente.

b) Los bienes destinados a los servicios económicos y socioculturales del personal al servicio de la actividad, no considerándose afectos los bienes de esparcimiento y recreo o, en general, de uso particular del titular de la actividad económica.

c) Cualesquiera otros elementos patrimoniales que sean necesarios para la obtención de los respectivos rendimientos. En ningún caso tendrán esta consideración los activos representativos de la participación en fondos propios de una entidad y de la cesión de capitales a terceros.

2. Cuando se trate de elementos patrimoniales que sirvan sólo parcialmente al objeto de la actividad económica, la afectación se entenderá limitada a aquella parte de los mismos que realmente se utilice en la actividad de que se trate.

Reglamentariamente podrán determinarse las condiciones en que, no obstante su utilización para necesidades privadas de forma accesoria y notoriamente irrelevante, determinados elementos patrimoniales podrán considerarse afectos a una actividad económica.

3. La consideración de elementos patrimoniales afectos lo será con independencia de que la titularidad de éstos resulte común a ambos cónyuges o a los miembros de la pareja de hecho.

4. La afectación de elementos patrimoniales o la desafectación de activos no corrientes por el contribuyente no constituirá alteración patrimonial, siempre que los bienes o derechos continúen formando parte de su patrimonio.

Sin perjuicio de lo dispuesto en el párrafo anterior, en el caso de desafectación de elementos afectos a la actividad económica que se destinen al patrimonio personal del o de la contribuyente, el valor de adquisición de los mismos será el siguiente:

a) Si el rendimiento neto se determina por la modalidad normal del método de estimación directa, el valor neto contable que tuvieran en el momento de la desafectación.

b) En los demás casos, la diferencia entre el precio de adquisición y las amortizaciones practicadas o que hubieran debido practicarse.

Cuando la modalidad de estimación de rendimientos aplicada por el o la contribuyente durante el tiempo de afectación de los elementos a su actividad económica no hubiera permitido, durante todo o parte de dicho periodo de tiempo, la deducción expresa de la amortización de los citados elementos, se entenderá que, en dichos periodos de tiempo, se ha deducido la amortización resultante de aplicar los coeficientes mínimos que resulten de los periodos máximos, prevista en la normativa del Impuesto sobre Sociedades.

A efectos de futuras alteraciones patrimoniales, se entenderá por valor de adquisición el resultante de multiplicar el precio de adquisición o coste de producción de los elementos patrimoniales objeto de desafectación y de las amortizaciones acumuladas relativas a los mismos por los coeficientes de corrección monetaria aplicables en el Impuesto sobre Sociedades que se aprueben reglamentariamente y como fecha de adquisición aquella en la que se hubiera producido la desafectación. En el supuesto de una posterior transmisión, este valor de adquisición será actualizado conforme a los dispuesto en el artículo 45.2 de esta Norma Foral.

5. Se entenderá que no ha existido desafectación si se llevase a cabo la enajenación de los bienes o derechos antes de transcurridos tres años desde la fecha de aquélla.

En los supuestos de cese en el ejercicio de la actividad se entenderá que se ha producido una desafectación previa de los elementos patrimoniales, salvo que el contribuyente reanude el ejercicio de cualquier actividad económica en el plazo de los tres años siguientes contados desde la fecha de cese en la actividad.

Por el contrario, en el supuesto de afectación a las actividades económicas de bienes o derechos del patrimonio personal, su incorporación se hará por el valor por el que los mismos fueron adquiridos.

Se entenderá que no ha existido esta última, a todos los efectos, si se llevase a cabo la enajenación de los bienes o derechos antes de transcurridos tres años desde su afectación sin reinvertir el importe de la enajenación en los términos previstos en el artículo 36 de la Norma Foral del Impuesto sobre Sociedades.

## Formalización

```catala
scope BizkaiaBusinessIncome:
  definition simplified_modality_applicable equals
    not primary_sector_activity and volume_of_operations_previous_year <= $600,000.00
  # El ahorro de integración se calcula primero en los tipos menores y dentro del límite anual.
  definition irregular_business_share equals
    ((Decimal.min of 300000.0,
      (Decimal.sum of (map each item among business_income_items to
        if item.kind = IrregularBusinessIncome and
           (item.generation_period_years > 5 or item.notoriously_irregular)
        then Decimal.max of 0.0, decimal of item.net_amount else 0.0))) * 50%)
    + ((Decimal.min of
        (Decimal.sum of (map each item among business_income_items to
          if item.kind = IrregularBusinessIncome and item.generation_period_years > 2 and
             not item.periodic_or_recurring and item.generation_period_years <= 5 and
             not item.notoriously_irregular
          then Decimal.max of 0.0, decimal of item.net_amount else 0.0)),
        Decimal.max of 0.0,
          (300000.0 - Decimal.min of 300000.0,
            (Decimal.sum of (map each item among business_income_items to
              if item.kind = IrregularBusinessIncome and
                 (item.generation_period_years > 5 or item.notoriously_irregular)
              then Decimal.max of 0.0, decimal of item.net_amount else 0.0)))) * 40%)
  definition taxable_business_income equals
    $1.00 * ((Decimal.sum of (map each item among business_income_items to
      decimal of item.net_amount)) - irregular_business_share)
  # El llamador aplica este scope solo en el primer período positivo y el siguiente; el contrato
  # aporta el ordinal del primer período positivo desde el inicio de la actividad.
  definition net_business_income equals
    if first_positive_period_ordinal >= 1 and first_positive_period_ordinal <= 5 and
       not more_than_half_of_income_from_former_employer
    then $1.00 * ((decimal of taxable_business_income) *
      (1.0 - (if taxpayer_is_woman then 15% else 10%)))
    else taxable_business_income

scope BizkaiaAffectedAssets:
  definition asset_book_value equals
    if sold_before_three_years_from_the_affectation and years_since_affectation < 3 and
       not reinvested_in_new_assets
    then Money.max of $0, asset_acquisition_value
    else if normal_estimation_modality
      then Money.max of $0, (asset_acquisition_value - accumulated_depreciation)
      else Money.max of $0, (asset_acquisition_value - accumulated_depreciation)
```
