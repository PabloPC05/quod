> Module Navarre_business_income

## Catala-metadata congelada

```catala-metadata
declaration scope NavarreBusinessIncome:
  # Art. 33.1 y 33.2: calificación como rendimiento de actividad económica, incluido el
  # arrendamiento con persona empleada con contrato laboral y jornada completa.
  input business_income_amount content money
  input is_real_estate_rental_activity content boolean
  input rental_with_full_time_employee content boolean
  input employee_is_spouse_or_third_degree_relative content boolean
  # Art. 34: rendimiento neto por estimación directa, con las reducciones del apartado 6.
  input deductible_expenses content money
  input generation_period_years content decimal
  input gross_income_of_irregular_income content money
  input net_business_income_attributable_to_irregular_income content money
  input activity_regularly_obtains_irregular_income content boolean
  input income_collected_in_installments content boolean
  # Art. 34.6.b): actividades forestales, 55 % y 65 % según el periodo de corte.
  input forest_cutting_period_years content integer
  input is_forestry_activity content boolean
  internal rental_is_business_activity content boolean
  internal irregular_reduction_rate content decimal
  internal net_amount content decimal
  output business_income_before_reduction content money
  output net_business_income content money
```

```catala
scope NavarreBusinessIncome:
  definition rental_is_business_activity equals
    (not is_real_estate_rental_activity) or
      (rental_with_full_time_employee and not employee_is_spouse_or_third_degree_relative)

  definition business_income_before_reduction equals
    if rental_is_business_activity then money of ((decimal of business_income_amount) - (decimal of deductible_expenses)) else $0.00

  definition irregular_reduction_rate equals
    if is_forestry_activity then
      if generation_period_years > 2.0
        and forest_cutting_period_years >= 15 and forest_cutting_period_years <= 70
        and activity_regularly_obtains_irregular_income = false
        and income_collected_in_installments = false then 0.55
      else if generation_period_years > 2.0
        and forest_cutting_period_years > 70
        and activity_regularly_obtains_irregular_income = false
        and income_collected_in_installments = false then 0.65
      else 0.0
    else if activity_regularly_obtains_irregular_income then 0.0
    else if income_collected_in_installments then 0.0
    else if generation_period_years > 2.0 then 0.30
    else 0.0

  definition net_amount equals
    if rental_is_business_activity then (decimal of business_income_amount) - (decimal of deductible_expenses) else 0.0

  definition net_business_income equals
    money of (net_amount - ((decimal of net_business_income_attributable_to_irregular_income) * irregular_reduction_rate *
      (if gross_income_of_irregular_income <= $300,000.00 then 1.0
       else if gross_income_of_irregular_income > $0.00 then
         300000.0 / (decimal of gross_income_of_irregular_income)
       else 0.0)))
```

## Texto legal literal (fuente fijada)

###### Artículo 33. Rendimientos íntegros de actividades empresariales o profesionales.

1\. Se considerarán rendimientos íntegros de actividades empresariales o profesionales aquellos que, procediendo del trabajo personal y del capital conjuntamente, o de uno solo de estos factores, supongan por parte del sujeto pasivo la ordenación por cuenta propia de medios de producción y de recursos humanos o de uno de ambos, con la finalidad de intervenir en la producción o distribución de bienes o servicios.

En particular, tienen esta consideración los rendimientos de las actividades de fabricación, comercio, prestación de servicios o extractivas, incluidas las de artesanía, agrícolas, forestales, ganaderas, pesqueras, de construcción, mineras, y el ejercicio de profesiones liberales, artísticas y deportivas.

Se considerarán, entre otros, como empresarios, profesionales, artistas o deportistas los incluidos como tales en las Tarifas del Impuesto sobre Actividades Económicas o Licencia Fiscal.

2\. A efectos de lo dispuesto en el apartado anterior, se entenderá que el arrendamiento de bienes inmuebles tiene la consideración de actividad empresarial, únicamente cuando para su ordenación se utilice, al menos, una persona empleada con contrato laboral y jornada completa que no sea el cónyuge del sujeto pasivo ni una persona unida con este por relación de parentesco, en línea directa o colateral, por consanguinidad o afinidad hasta el tercer grado.

3\. **(Derogado).**




###### Artículo 34. Rendimiento neto.

1\. El rendimiento neto de las actividades empresariales o profesionales se determinará según las normas del Impuesto sobre Sociedades, sin perjuicio de las reglas especiales contenidas en esta sección, y se llevará a cabo a través del régimen de estimación directa que admitirá tres modalidades:

a) La normal

b) La simplificada

c) La especial.

2\. En el rendimiento neto de las actividades empresariales o profesionales no se incluirán los incrementos y disminuciones de patrimonio derivados de los elementos patrimoniales afectos a las mismas, los cuales se cuantificarán y tributarán con arreglo a las normas previstas en esta Ley Foral para los incrementos y disminuciones de patrimonio.

3\. La afectación de elementos patrimoniales o la desafectación de activos fijos por el contribuyente no constituirá alteración patrimonial, siempre que los bienes o derechos continúen formando parte de su patrimonio.

Se entenderá que no ha existido afectación si se llevase a cabo la enajenación de los bienes o derechos antes de transcurridos tres años desde aquélla.

4\. Se atenderá al valor normal en el mercado de los bienes o servicios objeto de la actividad, que el sujeto pasivo ceda o preste a terceros de forma gratuita o destine al uso o consumo propio.

Asimismo, cuando medie contraprestación y ésta sea notoriamente inferior al valor normal en el mercado de los bienes y servicios, se atenderá a este último.

5\. La valoración de los activos fijos afectos a las actividades empresariales y profesionales se efectuará de acuerdo con las normas del Impuesto sobre Sociedades y con las especialidades que reglamentariamente se establezcan.

6\. a) Los rendimientos netos derivados de actividades con un periodo de generación superior a dos años, así como aquellos que se califiquen reglamentariamente como obtenidos de forma notoriamente irregular en el tiempo se reducirán en un 30 por 100.

Los rendimientos íntegros a los que se podrá aplicar la reducción establecida en el párrafo anterior no podrán superar la cuantía de 300.000 euros. Al exceso sobre este importe no se le aplicará reducción alguna.

No resultará de aplicación esta reducción a aquellos rendimientos, cualquiera que sea su importe, que, aun cuando individualmente pudieran derivar de actuaciones desarrolladas a lo largo de un periodo que cumpliera los requisitos anteriormente citados, procedan del ejercicio de una actividad empresarial o profesional que de forma regular o habitual obtenga este tipo de rendimientos.

Tampoco se aplicará esta reducción en el caso de que los rendimientos se cobren de forma fraccionada.

b) Tratándose de actividades forestales el porcentaje de reducción establecido en la letra a) será:

1.º) un 55 por 100 si el periodo de corte es igual o superior a 15 años e inferior o igual a 70 años.

2.º) un 65 por 100 si el periodo de corte es superior a 70 años.
