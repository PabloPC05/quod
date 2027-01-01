> Module Bizkaia_business_direct_estimation
> Using Fiscal_types

```catala-metadata
declaration scope BizkaiaSimplifiedDirectEstimation:
  # Art. 28.b): porcentaje único sobre la diferencia entre ingresos y gastos del año anterior
  # (20 %, 15 % o 10 % según los tramos de 35.000 y 85.000 euros de magnitud). Es un decimal en
  # [0, 1] que se aplica al tramo completo, nunca una escala progresiva.
  input previous_year_income_minus_expenses content money
  input income_and_expenses_before_simplified_deduction content money
  # Art. 28.c): ganancias y pérdidas de elementos afectos del art. 25.3.
  input affected_assets_gains_and_losses content money
  output simplified_percentage content decimal
  output simplified_net_income content money

declaration scope BizkaiaDeductibleExpensesWithAmount:
  # Art. 27 regla 4.ª: 50 % de los gastos de restauración, hostelería, viajes y desplazamientos,
  # con el límite del 5 % del volumen de ingresos de cada actividad; regalos hasta 300 euros.
  input hospitality_expenses content money
  input activity_volume_of_income content money
  input gifts_per_recipient content money
  output hospitality_and_gifts_expense content money

declaration scope BizkaiaVehicleExpenseLimits:
  # Art. 27 regla 5.ª: límites por vehículo según relevancia notoria y habitual o afectación
  # exclusiva, con la base de 30.000 euros (40.000 si es eléctrico) y prorrateo por tiempo.
  input vehicle_acquisition_cost content money
  input amortization_percentage_applied content decimal
  input exclusive_use_proven content boolean
  input electric_vehicle content boolean
  input months_of_use_in_the_year content integer
  output deductible_vehicle_expense content money
```

## Texto legal literal

Artículo 27. Normas para la determinación del rendimiento neto en la modalidad normal del método de estimación directa.

En la determinación del rendimiento neto mediante la modalidad normal del método de estimación directa serán de aplicación las reglas generales establecidas en el artículo 25 de esta Norma Foral y lo dispuesto en la Norma Foral del Impuesto sobre Sociedades, teniéndose en cuenta, además, las siguientes reglas especiales:

1. No tendrán la consideración de gasto deducible los conceptos a que se refiere el apartado 4 del artículo 31 de la Norma Foral del Impuesto sobre Sociedades, ni las aportaciones a mutualidades de previsión social del propio empresario o profesional, sin perjuicio de lo previsto en el artículo 70 de esta Norma Foral.

No obstante, tendrán la consideración de gasto deducible las cantidades abonadas en virtud de contratos de seguro concertados con mutualidades de previsión social por profesionales no integrados en el régimen especial de la Seguridad Social de los trabajadores por cuenta propia o autónomos, cuando a efectos de dar cumplimiento a la obligación prevista en la disposición adicional decimoctava del texto refundido de la Ley General de la Seguridad Social, aprobada por el Real Decreto Legislativo 8/2015, de 30 de octubre, actúen como alternativas al régimen especial de la Seguridad Social mencionado, en la parte que tenga por objeto la cobertura de contingencias atendidas por dicho régimen especial, con el límite de la cuota máxima por contingencias comunes que esté establecida, en cada ejercicio económico, en el citado régimen especial.

2. Cuando resulte debidamente acreditado, existiendo el oportuno contrato laboral y la afiliación al régimen correspondiente de la Seguridad Social, que el cónyuge, pareja de hecho o los hijos menores del contribuyente que convivan con él, trabajan habitualmente y con continuidad en las actividades económicas desarrolladas por el mismo, se deducirán, para la determinación de los rendimientos, las retribuciones estipuladas con cada uno de ellos, siempre que no sean superiores a las de mercado correspondientes a su cualificación profesional y trabajo desempeñado.

Dichas cantidades se considerarán obtenidas por el cónyuge, pareja de hecho o los hijos menores, en concepto de rendimientos de trabajo, a todos los efectos tributarios.

3. Cuando el cónyuge, pareja de hecho o los hijos menores del contribuyente que convivan con él, realicen cesiones de bienes o derechos que sirvan al objeto de la actividad económica de que se trate, se deducirá, para la determinación de los rendimientos del titular de la actividad, la contraprestación estipulada, siempre que no exceda del valor de mercado y, a falta de aquélla, podrá deducirse este último. La contraprestación o el valor de mercado se considerará rendimiento del capital del cónyuge, pareja de hecho o los hijos menores, a todos los efectos tributarios.

Lo dispuesto en esta regla no será de aplicación cuando se trate de bienes y derechos que sean comunes a ambos cónyuges o miembros de la pareja de hecho.

4. Serán deducibles, en la cuantía y con los requisitos que se señalan, los siguientes gastos en cuanto estén relacionados con la actividad económica:

a) El 50 por 100 de los gastos de cada actividad desarrollada por el contribuyente por relaciones públicas relativos a servicios de restauración, hostelería, viajes y desplazamientos, con el límite máximo para el conjunto de esos conceptos del 5 por 100 del volumen de ingresos del contribuyente en el periodo impositivo, determinado por cada una de las actividades.

b) Los regalos y demás obsequios siempre que el importe unitario por destinatario y período impositivo no exceda de 300 euros y quede constancia documental de la identidad del receptor. En el supuesto de que los citados gastos excedan del importe señalado serán deducibles hasta esa cuantía.

5.

Uno. Con carácter general no serán deducibles los gastos que estén relacionados con la adquisición, importación, arrendamiento, reparación, mantenimiento, depreciación y cualquier otro vinculado a la utilización de vehículos automóviles de turismo y sus remolques, ciclomotores y motocicletas.

Dos. En los supuestos en los que la persona contribuyente acredite que el vehículo por ella utilizado, como consecuencia de la naturaleza de la actividad realizada, resulta notoriamente relevante y habitual para la obtención de los ingresos, será deducible el 50 por 100 de los citados gastos respecto a un único vehículo con los límites siguientes:

a) La cantidad de 3.000 euros o el 50 por 100 del importe resultante de multiplicar el porcentaje de amortización utilizado por el o la contribuyente por 30.000 euros, si es un importe menor y el elemento patrimonial es objeto de amortización, en concepto de arrendamiento, cesión o depreciación.

Si se trata de vehículos eléctricos de batería (BEV) o vehículos eléctricos de autonomía extendida (REEV) o vehículos eléctricos de células de combustible (FCV) o vehículos eléctricos híbridos de células de combustible (FCHV), en lugar de lo señalado anteriormente, se aplicará la cantidad de 4.000 euros o el 50 por 100 del importe resultante de multiplicar el porcentaje de amortización utilizado por la persona contribuyente por 40.000 euros, si es un importe menor y el elemento patrimonial es objeto de amortización, en concepto de arrendamiento, cesión o depreciación.

b) La parte proporcional que represente la cantidad de 30.000 euros respecto al precio de adquisición del vehículo, cuando éste sea superior, en relación con los gastos financieros derivados de la adquisición de los mencionados vehículos.

Si se trata de vehículos a los que se refiere el segundo párrafo de la letra a) anterior se aplicará la cantidad de 40.000 euros.

c) La cantidad de 3.600 euros por los demás conceptos relacionados con su utilización, por vehículo y año en todos los casos.

Tres. Cuando la persona contribuyente pruebe de forma fehaciente la afectación exclusiva del vehículo al desarrollo de su actividad económica, serán deducibles dichos gastos con los siguientes límites:

a) La cantidad de 6.000 euros o el importe resultante de multiplicar el porcentaje de amortización utilizado por la persona contribuyente por 30.000 euros, si es un importe menor y el elemento patrimonial es objeto de amortización, en concepto de arrendamiento, cesión o depreciación.

Si se trata de vehículos eléctricos de batería (BEV) o vehículos eléctricos de autonomía extendida (REEV) o vehículos eléctricos de células de combustible (FCV) o vehículos eléctricos híbridos de células de combustible (FCHV), en lugar de lo señalado anteriormente, se aplicará la cantidad de 8.000 euros o el importe resultante de multiplicar el porcentaje de amortización utilizado por la persona contribuyente por 40.000 euros, si es un importe menor y el elemento patrimonial es objeto de amortización, en concepto de arrendamiento, cesión o depreciación.

b) La parte proporcional que represente la cantidad de 30.000 euros respecto al precio de adquisición del vehículo, cuando éste sea superior, en relación con los gastos financieros derivados de la adquisición de los mencionados vehículos.

Si se trata de vehículos a los que se refiere el segundo párrafo de la letra a) de este apartado se aplicará la parte que represente la cantidad de 40.000 euros respecto al precio de adquisición del vehículo, cuando éste sea superior.

c) 7.200 euros por los demás conceptos relacionados con su utilización.

Si el vehículo no hubiera sido utilizado por el o la contribuyente durante una parte del año, los límites señalados en la presente regla se calcularán proporcionalmente al tiempo de utilización.

Cuatro. No se aplicarán los límites regulados en los apartados Dos y Tres de la presente regla, cuando los gastos a los que la misma se refiere, estén vinculados a la utilización de los siguientes vehículos, los cuales se presumirán exclusivamente afectos al desarrollo de la actividad económica:

1. Los vehículos mixtos utilizados en el transporte de mercancías.

2. Los utilizados en las prestaciones de servicios de transporte de viajeros mediante contraprestación.

3. Los utilizados por sus fabricantes en la realización de pruebas, ensayos, demostraciones o en la promoción de ventas.

4. Los utilizados en los desplazamientos profesionales de los representantes o agentes comerciales con las limitaciones establecidas en las letras a) y b) del apartado Tres anterior.

5. Los utilizados en la prestación de servicios de enseñanza de conductores o pilotos mediante contraprestación.

6. Los utilizados en servicios de vigilancia.

7. Los vehículos que se utilicen de forma efectiva y exclusiva en la actividad de alquiler mediante contraprestación, por entidades dedicadas con habitualidad a esta actividad.

6. No serán deducibles los gastos que estén relacionados con la adquisición, arrendamiento, reparación, mantenimiento, depreciación y cualquier otro vinculado a la utilización de embarcaciones o buques de recreo o de deportes náuticos o de aeronaves.

Si los citados medios de transporte se afectan exclusivamente al desarrollo de una actividad económica, serán deducibles los gastos señalados en el párrafo anterior hasta el límite máximo del importe correspondiente a los ingresos obtenidos en cada período impositivo. No obstante, no será aplicable el límite señalado cuando el contribuyente acredite disponer de los medios materiales y humanos necesarios para el ejercicio de la actividad económica consistente en la explotación de los citados medios de transporte de forma continuada en el tiempo.

7. No serán deducibles los gastos derivados de operaciones en las que se incumpla lo dispuesto en el artículo 7 de la Ley 7/2012, de 29 de octubre, de modificación de la normativa tributaria y presupuestaria y de adecuación de la normativa financiera para la intensificación de las actuaciones en la prevención y lucha contra el fraude, sobre limitaciones a los pagos en efectivo.

8. No serán deducibles los sobornos.

9. A los contribuyentes que cumplan los requisitos previstos en el artículo 13 de la Norma Foral del Impuesto sobre Sociedades para ser considerados microempresas, pequeñas o medianas empresas, les será de aplicación lo dispuesto para cada una de ellas en la letra b) del apartado 1 y en los apartados 2 y 3 del artículo 21, así como en el apartado 3 del artículo 22 de dicha Norma Foral.

A efectos del cumplimiento de los requisitos establecidos en el mencionado artículo 13, se tendrá en cuenta el conjunto de actividades económicas ejercidas por el contribuyente.

Artículo 28. Normas para la determinación del rendimiento neto en la modalidad simplificada del método de estimación directa.

1. Para la determinación del rendimiento neto mediante la modalidad simplificada del método de estimación directa, se operará de la siguiente forma:

a) Se calificarán y cuantificarán los ingresos y gastos, a excepción de las pérdidas por deterioro, las amortizaciones, las cantidades en concepto de gasto de arrendamiento, cesión o depreciación a que se refieren la letra a) del apartado dos y la letra a) del apartado tres de la regla 5.ª del artículo 27 de esta Norma Foral y las ganancias y pérdidas derivadas de los elementos patrimoniales afectos a la actividad, de conformidad con lo dispuesto en la Norma Foral del Impuesto sobre Sociedades y en las reglas del artículo anterior.

b) Se calculará la diferencia entre los ingresos y los gastos mencionados en la letra anterior y la cantidad resultante se minorará en los porcentajes que se indican a continuación, en concepto de amortizaciones, pérdidas por deterioro y gastos de difícil justificación.

Cuando en el año inmediato anterior la diferencia entre los ingresos y los gastos mencionados en la letra anterior no haya superado la magnitud de 35.000 euros, en el porcentaje del 20 por 100.

Cuando en el año inmediato anterior la diferencia entre los ingresos y los gastos mencionados en la letra anterior haya superado la magnitud de 35.000 euros y no haya superado la magnitud de 85.000 euros, en el porcentaje del 15 por 100.

Cuando en el año inmediato anterior la diferencia entre los ingresos y los gastos mencionados en la letra anterior haya superado la magnitud de 85.000 euros, en el porcentaje del 10 por 100.

c) A la cantidad resultante de lo dispuesto en la letra b) anterior, se sumarán o restarán las ganancias y pérdidas derivadas de los elementos patrimoniales afectos a la actividad, de conformidad con lo dispuesto en el apartado 3 del artículo 25 de esta Norma Foral.

2. En el caso de determinados colectivos de empresarios o profesionales en estimación directa simplificada, podrán establecerse, reglamentariamente, reglas especiales para la cuantificación de determinados gastos deducibles, incluido el porcentaje a que se refiere la letra b) del apartado 1 de este artículo.

## Formalización

```catala
scope BizkaiaSimplifiedDirectEstimation:
  definition simplified_percentage equals
    if previous_year_income_minus_expenses <= $35,000.00 then 20%
    else if previous_year_income_minus_expenses <= $85,000.00 then 15%
    else 10%
  definition simplified_net_income equals
    $1.00 * ((decimal of (Money.max of $0, income_and_expenses_before_simplified_deduction)) *
      (1.0 - simplified_percentage)) + affected_assets_gains_and_losses

scope BizkaiaDeductibleExpensesWithAmount:
  definition hospitality_and_gifts_expense equals
    (Money.min of
      ($1.00 * ((decimal of (Money.max of $0, hospitality_expenses)) * 50%)),
      ($1.00 * ((decimal of (Money.max of $0, activity_volume_of_income)) * 5%))) +
    Money.min of (Money.max of $0, gifts_per_recipient), $300.00

scope BizkaiaVehicleExpenseLimits:
  definition deductible_vehicle_expense equals
    $1.00 * (Decimal.min of
      ((Decimal.max of 0.0, decimal of vehicle_acquisition_cost) *
        (Decimal.max of 0.0, amortization_percentage_applied) *
        (if exclusive_use_proven then 1.0 else 50%) *
        (Decimal.min of 1.0, (Decimal.max of 0.0,
          ((decimal of (Integer.max of 0, (Integer.min of 12, months_of_use_in_the_year))) / 12.0)))),
      ((Decimal.min of
        (decimal of (if electric_vehicle
          then (if exclusive_use_proven then $8,000.00 else $4,000.00)
          else (if exclusive_use_proven then $6,000.00 else $3,000.00))),
        ((decimal of (if electric_vehicle then $40,000.00 else $30,000.00)) *
          (Decimal.max of 0.0, amortization_percentage_applied) *
          (if exclusive_use_proven then 1.0 else 50%))) *
        (Decimal.min of 1.0, (Decimal.max of 0.0,
          ((decimal of (Integer.max of 0, (Integer.min of 12, months_of_use_in_the_year))) / 12.0)))))
```
