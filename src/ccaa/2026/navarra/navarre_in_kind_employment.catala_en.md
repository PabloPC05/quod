> Module Navarre_in_kind_employment
> Using Fiscal_types

# Decreto Foral Legislativo 4/2008 (Navarra) — artículos 15 y 16: retribuciones en especie

Texto literal del articulado fijado en `sources/ccaa/2026/navarra/BON-n-2008-90013.md`.
Se omiten las notas editoriales de consolidación, que no forman parte del texto legal.

Los dos *scope* implementan las exenciones de retribuciones en especie y la valoración de vivienda,
vehículo y descuentos especiales. Los requisitos de las acciones del plan empresarial y de las
contraprestaciones en especie no expresados en la interfaz llegan resueltos en las entradas.

```catala-metadata
declaration scope NavarreInKindExemptions:
  # Art. 15.3.c): tarjeta de transporte, 1.500 euros anuales por trabajador.
  input transport_card_amount content money
  # Art. 15.3.d): seguros de enfermedad, 500 euros por persona y 1.500 con discapacidad.
  input health_insurance_premium content money
  input health_insurance_beneficiary_has_disability content boolean
  # Art. 15.3.e): entrega de acciones, 12.000 euros anuales, con el 5 % de participación.
  input shares_delivered_value content money
  input group_participation_after_delivery content decimal
  # Art. 15.3.f): acciones de la propia empresa, 20.000 euros anuales.
  input shares_for_business_plan_amount content money
  output exempt_in_kind_income content money

declaration scope NavarreInKindValuation:
  # Art. 16.1.a): vivienda, 2 % del valor catastral, con el límite del 10 % de las restantes
  # contraprestaciones del trabajo.
  input cadastral_value_dwelling content money
  input acquisition_value_dwelling content money
  input other_labour_consideration content money
  # Art. 16.1.b): vehículo, 20 % anual del coste, durante un máximo de cinco años.
  input vehicle_cost content money
  input vehicle_use_years content integer
  # Art. 16.1.g): precios especiales, 15 % del precio oferta y 1.000 euros anuales.
  input ordinary_discount_amount content money
  input public_offer_price content money
  input retail_price content money
  internal housing_coefficient content decimal
  internal vehicle_coefficient content decimal
  internal discount_coefficient content decimal
  output housing_in_kind_valuation content money
  output vehicle_in_kind_valuation content money
  output discount_in_kind_valuation content money
  output in_kind_income_total content money
```

```catala
scope NavarreInKindExemptions:
  label ordinary_in_kind_exemptions_art_15_3
  definition exempt_in_kind_income equals
    Money.min of (transport_card_amount, $1,500.00)
    + (if health_insurance_beneficiary_has_disability
       then Money.min of (health_insurance_premium, $1,500.00)
       else Money.min of (health_insurance_premium, $500.00))
    + Money.min of (shares_for_business_plan_amount, $20,000.00)
  label shares_delivery_exemption_art_15_3_e
  exception ordinary_in_kind_exemptions_art_15_3
  definition exempt_in_kind_income
  under condition group_participation_after_delivery <= 0.05
  consequence equals
    Money.min of (transport_card_amount, $1,500.00)
    + (if health_insurance_beneficiary_has_disability
       then Money.min of (health_insurance_premium, $1,500.00)
       else Money.min of (health_insurance_premium, $500.00))
    + Money.min of (shares_delivered_value, $12,000.00)
    + Money.min of (shares_for_business_plan_amount, $20,000.00)

scope NavarreInKindValuation:
  label cadastral_dwelling_value_art_16_1_a
  definition housing_coefficient equals Decimal.min of (0.02 * (decimal of cadastral_value_dwelling), 0.10 * (decimal of other_labour_consideration))
  label dwelling_without_cadastral_value_art_16_1_a
  exception cadastral_dwelling_value_art_16_1_a
  definition housing_coefficient
  under condition cadastral_value_dwelling = $0.00
  consequence equals Decimal.min of (0.02 * (decimal of acquisition_value_dwelling), 0.10 * (decimal of other_labour_consideration))
  definition housing_in_kind_valuation equals $1.00 * housing_coefficient

  definition vehicle_coefficient equals 0.20 * (decimal of vehicle_cost) * (decimal of (Integer.min of (Integer.max of (vehicle_use_years, 0)), 5))
  definition vehicle_in_kind_valuation equals $1.00 * vehicle_coefficient

  definition discount_coefficient equals
    if other_labour_consideration < $60,000.00 then
      Decimal.min of
        (Decimal.max of 0.0, ((decimal of public_offer_price) - (decimal of ordinary_discount_amount) - (decimal of retail_price)
          - Decimal.min of (0.15 * ((decimal of public_offer_price) - (decimal of ordinary_discount_amount)), 1000.0))),
        (0.10 * (decimal of other_labour_consideration))
    else
      Decimal.max of 0.0, ((decimal of public_offer_price) - (decimal of ordinary_discount_amount) - (decimal of retail_price)
        - Decimal.min of (0.15 * ((decimal of public_offer_price) - (decimal of ordinary_discount_amount)), 1000.0))
  definition discount_in_kind_valuation equals $1.00 * discount_coefficient
  definition in_kind_income_total equals housing_in_kind_valuation + vehicle_in_kind_valuation + discount_in_kind_valuation
```

## Modelado

- Las cantidades exentas se limitan a los topes anuales de los arts. 15.3.c), d), e) y f).
- La participación conjunta posterior a la entrega de acciones debe ser como máximo 5 % para aplicar
  la exención del art. 15.3.e).
- La valoración de vivienda se compone en `decimal`: 2 % de la base aplicable y tope del 10 % de
  las demás contraprestaciones. Un valor catastral cero identifica la falta de valor catastral y usa
  el valor de adquisición.
- El uso del vehículo aplica 20 % anual y limita los años a cinco. El valor cero de años produce cero; los años se acotan al intervalo de 0 a 5.
- El descuento gravable es el exceso de la rebaja frente al descuento admitido, limitado al menor
  entre 15 % del precio ofertado y 1.000 euros anuales. Si las demás contraprestaciones son
  inferiores a 60.000 euros, se aplica también el límite del 10 % previsto en el apartado g).

## Artículo 15. Retribuciones en especie

###### Artículo 15. Retribuciones no dinerarias o en especie.

1\. A efectos de esta Ley Foral tendrán la consideración de retribuciones no dinerarias o en especie la utilización, consumo u obtención, para fines particulares, de bienes, derechos o servicios de forma gratuita o por precio inferior al normal de mercado, aun cuando no supongan un gasto real para quien las conceda.

Cuando el pagador de las rentas entregue al sujeto pasivo importes en metálico para que éste adquiera los bienes, derechos o servicios, la renta tendrá la consideración de dineraria.

Entre otras, se considerarán retribuciones no dinerarias o en especie del trabajo las siguientes:

a) La utilización de vivienda.

b) La utilización o entrega de vehículos automóviles.

c) Los préstamos con tipo de interés inferiores al legal del dinero.

d) Las prestaciones en concepto de manutención, hospedaje, viajes de turismo y similares.

e) Las primas o cuotas satisfechas por la empresa en virtud de contrato de seguro u otro similar.

f) Las contribuciones o aportaciones satisfechas por los promotores de Planes de Pensiones, así como las cantidades satisfechas por empresarios para hacer frente a los compromisos por pensiones asumidos por las empresas, en los términos previstos en la disposición adicional primera del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones y en su normativa de desarrollo, incluidos los planes de previsión social empresarial.

Se incluirán también en esta letra las contribuciones satisfechas por las empresas promotoras reguladas en la Directiva (UE) 2016/2341 del Parlamento Europeo y del Consejo, de 14 de diciembre de 2016, relativa a las actividades y la supervisión de fondos de pensiones de empleo. Igualmente, las cantidades satisfechas por los empresarios en virtud de contratos de seguro de dependencia.

g) Las cantidades destinadas a satisfacer gastos de estudios y manutención del sujeto pasivo o de otras personas ligadas al mismo por vínculo de parentesco hasta el cuarto grado inclusive.

2\. En ningún caso tendrán la consideración de retribuciones de trabajo en especie:

a) Las cantidades destinadas a la actualización, capacitación o reciclaje del personal empleado, cuando vengan exigidos por el desarrollo de sus actividades o las características de los puestos de trabajo.

b) Las primas o cuotas satisfechas por la empresa en virtud de contrato de seguro de accidente laboral o de responsabilidad civil del trabajador.

3\. Estarán exentas las siguientes retribuciones de trabajo en especie:

a) Las entregas de productos a precios rebajados que se realicen en cantinas o comedores de empresa o economatos de carácter social. Tendrán la consideración de entrega de productos a precios rebajados que se realicen en comedores de empresa las fórmulas indirectas de prestación del servicio cuya cuantía no supere la cantidad que reglamentariamente se determine.

b) La utilización de los bienes destinados a los servicios sociales y culturales del personal empleado. Tendrán esta consideración, entre otros, los espacios y locales debidamente homologados por la Administración pública competente, destinados por las empresas o empleadores a prestar el servicio de primer ciclo de educación infantil de los hijos de sus trabajadores, así como la contratación de este servicio con terceros debidamente autorizados.

c) Las cantidades satisfechas a las entidades encargadas de prestar el servicio público de transporte colectivo de viajeros para el desplazamiento de los empleados entre su lugar de residencia y el centro de trabajo, con el límite de 1.500 euros anuales para cada trabajador. También tendrán la consideración de cantidades satisfechas a las entidades encargadas de prestar el citado servicio público, las fórmulas indirectas de pago que cumplan las condiciones que se establezcan reglamentariamente.

d) Las primas o cuotas satisfechas a entidades aseguradoras para la cobertura de enfermedad, cuando se cumplan los siguientes requisitos:

1.º Que la cobertura de enfermedad alcance al propio trabajador, pudiendo también alcanzar a su cónyuge y descendientes.

2.º Que las primas o cuotas satisfechas no excedan de 500 euros anuales por cada una de las personas señaladas en el ordinal 1.º, o de 1.500 euros por cada una de ellas con discapacidad. El exceso sobre dicha cuantía constituirá retribución en especie.

e) La entrega gratuita o por precio inferior al normal de mercado que, de sus propias acciones o participaciones o de las de cualquiera de las sociedades integrantes del grupo en el sentido del artículo 42 del Código de Comercio, efectúen las sociedades a sus trabajadores en activo, en la parte en que la retribución en especie no exceda, para el conjunto de las entregadas a cada trabajador, de 12.000 euros anuales, siempre que se cumplan los siguientes requisitos:

1.º Que la oferta se realice en idénticas condiciones para todos los trabajadores de la empresa.

2.º Que estos trabajadores, sus cónyuges o familiares hasta el segundo grado, no tengan una participación conjunta en la empresa superior al 5 por 100. En el supuesto de que dicho porcentaje se supere como consecuencia de la adquisición de estas participaciones la exención sólo alcanzará a las participaciones entregadas hasta completar el 5 por 100.

3.º Que los valores se mantengan, al menos, durante tres años, salvo que la persona trabajadora fallezca, sea despedida o se liquide la entidad como consecuencia de un procedimiento concursal. Si se realiza una transmisión de los valores con posterioridad a una adquisición o suscripción de acciones o participaciones de la misma empresa, o de cualquiera de las sociedades integrantes del grupo en el sentido del artículo 42 del Código de Comercio, efectuada en los tres años anteriores, se entenderá que se han transmitido en primer lugar los últimos adquiridos.

f) La entrega gratuita o por precio inferior al normal de mercado que, de sus propias acciones o participaciones o de las de cualquiera de las sociedades integrantes del grupo en el sentido del artículo 42 del Código de Comercio, efectúen las sociedades a su personal en activo, cuando la persona trabajadora y las acciones o participaciones adquiridas cumplan los requisitos establecidos para practicar la deducción recogida en el artículo 62.11, en la parte en que la retribución en especie no exceda, para el conjunto de las entregadas a cada trabajador, de 20.000 euros anuales.

El incumplimiento de cualquier requisito establecido en el artículo 62.11 supondrá que el sujeto pasivo deberá regularizar la situación tributaria conforme a lo establecido en el artículo 83.4.

Para la determinación de los incrementos y disminuciones patrimoniales derivados de la transmisión de las acciones o participaciones se tendrá en cuenta para el cálculo del valor de adquisición el importe exento de la retribución en especie.










###### Artículo 16. Valoración de las retribuciones de trabajo no dinerarias o en especie.

1\. Las prestaciones a que se refiere el apartado 1 del artículo anterior se valorarán de la siguiente forma:

a) En el caso de la letra a):

Si se trata de vivienda que sea propiedad de la persona o entidad pagadora, por la cuantía que resulte de aplicar el 2 por 100 al valor catastral por el que la citada vivienda figure a efectos de la Contribución Territorial o del Impuesto sobre Bienes Inmuebles. Si la vivienda no tuviera asignado valor catastral, el porcentaje anterior se aplicará sobre su valor de adquisición.

En este supuesto, el límite máximo de la valoración será el 10 por 100 de las restantes contraprestaciones de trabajo que perciba el sujeto pasivo por su cargo o empleo.

Si se trata de vivienda arrendada que no sea propiedad de la persona o entidad pagadora, por el coste que suponga para esta, incluidos los tributos y gastos que graven la operación, así como los gastos derivados del uso de la vivienda satisfechos por la misma. La valoración no podrá ser inferior a la resultante de aplicar lo dispuesto en los párrafos anteriores.

b) En el caso de la letra b):

En el supuesto de entrega, el coste de adquisición para el empleador, incluidos los tributos que graven la operación.

En el supuesto de uso, el 20 por 100 anual del coste a que se refiere el párrafo anterior, durante un período máximo de cinco años si se tratase del mismo vehículo y éste fuese propiedad del empleador.

Si no fuese propiedad del empleador, por el importe abonado por la empresa para su utilización.

En el supuesto de uso y posterior entrega la valoración de esta última se efectuará de acuerdo a lo dispuesto en la letra f) de este apartado.

c) En el caso de la letra c), la diferencia entre el importe devengado y el resultante de aplicar el interés legal del dinero que se halle en vigor en el período impositivo.

d) En el caso de las letras d), e) y g), por el coste para el empleador, incluidos los tributos que graven la operación.

e) En el caso de la letra f), por su importe.

f) En los restantes casos, por su valor normal en el mercado.

g) No obstante lo previsto en las letras anteriores, cuando el rendimiento de trabajo en especie sea satisfecho por empresas que tengan como actividad habitual la realización de las actividades que dan lugar a dicho rendimiento en especie, la valoración no podrá ser inferior al precio ofertado al público del bien, derecho o servicio de que se trate.

Se considerará precio ofertado al público el previsto en el artículo 60 del Real Decreto Legislativo 1/2007, de 16 de noviembre, por el que se aprueba el Texto Refundido de la Ley General para la Defensa de los Consumidores y Usuarios y otras leyes complementarias, deduciendo los descuentos ordinarios o comunes. Se considerarán ordinarios o comunes los descuentos que sean ofertados a otros colectivos de similares características a los trabajadores de la empresa, así como los descuentos promocionales que tengan carácter general ·y se encuentren en vigor en el momento de satisfacer la retribución en especie, y cualquier otro distinto de los anteriores en la parte que no exceda del 15 por 100 de aquel precio ni de 1.000 euros anuales.

Cuando las restantes contraprestaciones de trabajo que perciba el sujeto pasivo por su cargo o empleo sean inferiores a 60.000 euros, la valoración a que se refiere esta letra no superará el 10 por 100 de aquéllas.

2\. El ingreso a cuenta que, en su caso, se establezca sobre las retribuciones en especie, de acuerdo con lo previsto en el artículo 80 de esta Ley Foral, se calculará sobre los valores a que se refiere el apartado anterior.

3\. En los casos de retribuciones en especie se incluirá como rendimiento del trabajo la valoración resultante de las normas contenidas en el apartado 1 de este artículo y, en su caso, el ingreso a cuenta correspondiente a esta modalidad de retribución, salvo que su importe hubiere sido repercutido al perceptor de la renta.
