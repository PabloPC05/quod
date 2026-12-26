> Module Navarre_work_and_activity_deduction
> Using Fiscal_types
> Using Fiscal_math

Texto literal copiado sin modificar de `sources/ccaa/2026/navarra/BON-n-2008-90013.md`, norma fijada `CCAA_NAVARRA` en `sources/MANIFEST.json`.


## Metadata congelada

```catala-metadata
declaration scope NavarreWorkDeduction:
  # Art. 62.5.1.º: escala de 1.400, 700 y 400 euros con dos tramos de decrecimiento.
  input net_employment_income content money
  # Art. 62.5.2.º: incremento del 50 % con discapacidad del 33 % al 65 % y del 100 % desde el 65 %.
  input disability_level content Fiscal_types.DisabilityLevel
  input active_worker content boolean
  # Art. 62.5.3.º: la deducción no puede exceder de la escala del art. 59.1 aplicada a los
  # rendimientos netos del trabajo.
  input general_scale_brackets content list of Fiscal_math.ScaleBracket
  cap_scale scope Fiscal_math.ProgressiveScale
  internal base_deduction content decimal
  internal disability_increase content decimal
  output work_deduction content money

declaration scope NavarreBusinessActivityDeduction:
  # Art. 62.10.a): las mismas cuantías y tramos que el art. 62.5.
  input net_business_income content money
  input net_employment_income content money
  input has_employment_income content boolean
  # Art. 62.10.b).1.º: incompatibilidad con la reducción de la misma actividad del art. 36.A).3 o B).4.
  input simplified_modality_eligible_activity content boolean
  input special_modality_eligible_activity content boolean
  # Art. 62.10.b): requisitos con umbrales.
  input deductible_expenses content money
  input gross_business_income content money
  input income_subject_to_withholding_percentage content decimal
  input unemployment_benefits_amount content money
  input income_attribution_entities_activity content boolean
  # Art. 62.10.c): se aplican los ordinales 2.º y 3.º del art. 62.5.
  input disability_level content Fiscal_types.DisabilityLevel
  input active_worker content boolean
  input general_scale_brackets content list of Fiscal_math.ScaleBracket
  cap_scale scope Fiscal_math.ProgressiveScale
  internal expenses_ratio content decimal
  internal base_deduction content decimal
  internal disability_increase content decimal
  output business_activity_deduction content money
```

```catala
scope NavarreWorkDeduction:
  label no_work_income
  definition work_deduction equals $0
  exception no_work_income
  definition work_deduction
  under condition net_employment_income > $0
  consequence equals
    Money.min of (cap_scale.scale_gross_tax),
      ($1.00 * (base_deduction + disability_increase))

  definition cap_scale.base_amount equals net_employment_income
  definition cap_scale.scale_brackets equals general_scale_brackets
  definition base_deduction equals
    if net_employment_income <= $12,500.00 then 1400.0
    else if net_employment_income <= $17,500.00 then 1400.0 - (0.14 * ((decimal of net_employment_income) - 12500.0))
    else if net_employment_income <= $35,000.00 then 700.0
    else if net_employment_income <= $50,000.00 then 700.0 - (0.02 * ((decimal of net_employment_income) - 35000.0))
    else 400.0
  definition disability_increase equals
    if active_worker then
      match disability_level with pattern
      -- None: 0.0
      -- Between33And65: base_deduction * 50%
      -- AtLeast65: base_deduction
    else 0.0

scope NavarreBusinessActivityDeduction:
  label requirements_not_met
  definition business_activity_deduction equals $0
  exception requirements_not_met
  definition business_activity_deduction
  under condition
    (if has_employment_income then (net_employment_income + net_business_income) > $0 else net_business_income > $0)
    and (gross_business_income <= $0 or expenses_ratio <= 30%)
    and (income_subject_to_withholding_percentage >= 70%)
    and (unemployment_benefits_amount <= $4,000.00)
    and (income_attribution_entities_activity = false)
    and (simplified_modality_eligible_activity = false)
    and (special_modality_eligible_activity = false)
  consequence equals
    Money.min of cap_scale.scale_gross_tax,
      ($1.00 * (base_deduction + disability_increase))
  definition cap_scale.base_amount equals
    if has_employment_income then net_employment_income + net_business_income else net_business_income
  definition cap_scale.scale_brackets equals general_scale_brackets
  definition expenses_ratio equals
    if gross_business_income <= $0 then 0.0 else (decimal of deductible_expenses) / (decimal of gross_business_income)
  definition base_deduction equals
    if (if has_employment_income then net_employment_income + net_business_income else net_business_income) <= $12,500.00 then 1400.0
    else if (if has_employment_income then net_employment_income + net_business_income else net_business_income) <= $17,500.00 then 1400.0 - (0.14 * ((decimal of (if has_employment_income then net_employment_income + net_business_income else net_business_income)) - 12500.0))
    else if (if has_employment_income then net_employment_income + net_business_income else net_business_income) <= $35,000.00 then 700.0
    else if (if has_employment_income then net_employment_income + net_business_income else net_business_income) <= $50,000.00 then 700.0 - (0.02 * ((decimal of (if has_employment_income then net_employment_income + net_business_income else net_business_income)) - 35000.0))
    else 400.0
  definition disability_increase equals
    if active_worker then
      match disability_level with pattern
      -- None: 0.0
      -- Between33And65: base_deduction * 50%
      -- AtLeast65: base_deduction
    else 0.0
```

## Texto legal literal

5\. Deducción por trabajo.

1.º Los sujetos pasivos que obtengan rendimientos del trabajo podrán deducir las siguientes cantidades:

a) Sujetos pasivos con rendimientos netos del trabajo iguales o inferiores a 12.500 euros: 1.400 euros.

b) Sujetos pasivos con rendimientos netos del trabajo entre 12.500,01 y 17.500 euros: 1.400 euros menos el resultado de multiplicar por 0,14 la diferencia entre el importe de dichos rendimientos netos y 12.500 euros.

c) Sujetos pasivos con rendimientos netos del trabajo entre 17.500,01 y 35.000 euros: 700 euros.

d) Sujetos pasivos con rendimientos netos del trabajo entre 35.000,01 y 50.000 euros: 700 euros menos el resultado de multiplicar por 0,02 la diferencia entre el importe de dichos rendimientos netos y 35.000 euros.

e) Sujetos pasivos con rendimientos netos del trabajo superiores a 50.000 euros: 400 euros.

A los exclusivos efectos de este ordinal, los rendimientos netos del trabajo se calcularán sumando todos los rendimientos íntegros del trabajo, sin aplicación de exenciones o integración parcial de prestaciones, ni de las reducciones previstas en el artículo 17.2, minorados en los gastos fiscalmente deducibles.

2.º Para los sujetos pasivos que obtengan rendimientos del trabajo como trabajadores activos y acrediten un grado de discapacidad igual o superior al 33 por 100 e inferior al 65 por 100, la deducción a que se refiere el número anterior se verá incrementada en un 50 por 100. La deducción se incrementará en un 100 por 100 para los que tengan un grado de discapacidad igual o superior al 65 por 100.

3.º El importe de la deducción prevista en este apartado 5 no podrá exceder del importe resultante de aplicar la escala del artículo 59.1 a los rendimientos netos del trabajo.

10\. Deducción por el ejercicio de determinadas actividades empresariales o profesionales.

a) Los sujetos pasivos que obtengan rendimientos de actividades empresariales o profesionales y cumplan los requisitos previstos en la letra b) de este apartado, podrán aplicar la deducción establecida en el apartado 5 de este artículo en idénticas cuantías que los perceptores de rendimientos del trabajo en cuanto a las cantidades a deducir y a los tramos de rendimientos netos obtenidos.

b) Para la aplicación de esta deducción será necesario el cumplimiento de los siguientes requisitos:

1.º Si el rendimiento neto de la actividad empresarial o profesional se determina con arreglo a las modalidades simplificada o especial del método de estimación directa, la deducción en la cuota será incompatible con las reducciones del rendimiento neto previstas en las letras A.3 y B.4 del artículo 36.

2.º La totalidad de sus entregas de bienes o prestaciones de servicios deben efectuarse a una única persona, física o jurídica, no vinculada en los términos establecidos en el artículo 28 de la Ley Foral 26/2016, de 28 de diciembre, del Impuesto sobre Sociedades, o que el contribuyente tenga la consideración de trabajador autónomo económicamente dependiente conforme a lo dispuesto en el capítulo III del título II de la Ley 20/2007, de 11 de julio, del Estatuto del trabajo autónomo, y el cliente del que dependa económicamente no sea una entidad vinculada en los términos del señalado artículo 28 de la Ley Foral 26/2016.

3.º El conjunto de gastos deducibles correspondientes a todas sus actividades empresariales y profesionales no puede exceder del 30 por 100 de sus rendimientos íntegros declarados en dichas actividades.

4.º Deberán cumplirse durante el período impositivo todas las obligaciones formales y de información, control y verificación que reglamentariamente se determinen.

5.º Que el sujeto pasivo no perciba rendimientos del trabajo en el período impositivo. No obstante, no se entenderá que se incumple este requisito cuando se perciban durante el período impositivo prestaciones por desempleo o cualquiera de las prestaciones previstas en el artículo 14.2.a) de la Ley Foral del Impuesto, siempre que su importe no sea superior a 4.000 euros anuales.

6.º Que al menos el 70 por 100 de los ingresos que perciba el sujeto pasivo en el período impositivo estén sujetos a retención o ingreso a cuenta.

7.º Que el sujeto pasivo no realice actividad económica alguna a través de entidades en régimen de atribución de rentas.

c) Se aplicará a esta deducción lo establecido en los ordinales 2.º y 3.º del apartado 5 de este artículo.

d) En el supuesto de que el sujeto pasivo perciba también rendimientos del trabajo, con arreglo a lo establecido en el ordinal 5.º de la letra b) de este apartado, tanto el cálculo de la deducción como su límite se realizarán sumando los rendimientos netos del trabajo y los rendimientos netos de las actividades empresariales o profesionales. En este caso no será de aplicación la deducción por trabajo establecida en el apartado 5 de este artículo.
