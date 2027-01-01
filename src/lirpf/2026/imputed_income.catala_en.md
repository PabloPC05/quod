> Module Imputed_income
> Using Fiscal_types

# Ley 35/2006 (LIRPF) — Título X. Regímenes especiales: artículos 85 a 92

Fuentes literales: los artículos 86 a 92 se copian de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`. El artículo 85 se copia de la redacción vigente durante 2026, `sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md` (entrada `LIRPF_35_2006_PRE2027_A` del `sources/MANIFEST.json`, campo `use_for`), porque el texto del fichero de 2026 de ese apartado 1 tiene efectos 1 de enero de 2027 (escala por suma de valores catastrales, art. 6.3.2 RDL 29/2026). La disposición adicional 55.ª se copia de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, cuyo texto es idéntico en la instantánea `pre2027`. No se reproducen las notas editoriales de consolidación (`> <small>Se modifica...`) del texto del BOE, que no son Derecho aplicable; entre ellas, la que cita el Real Decreto-ley 26/2026 en el art. 85, dejada sin efecto por la Resolución de 2 de octubre de 2026.

## TÍTULO X. Regímenes especiales

#### Sección 1.ª Imputación de rentas inmobiliarias

###### Artículo 85. Imputación de rentas inmobiliarias.

1\. En el supuesto de los bienes inmuebles urbanos, calificados como tales en el artículo 7 del texto refundido de la Ley del Catastro Inmobiliario, aprobado por el Real Decreto Legislativo 1/2004, de 5 de marzo, así como en el caso de los inmuebles rústicos con construcciones que no resulten indispensables para el desarrollo de explotaciones agrícolas, ganaderas o forestales, no afectos en ambos casos a actividades económicas, ni generadores de rendimientos del capital, excluida la vivienda habitual y el suelo no edificado, tendrá la consideración de renta imputada la cantidad que resulte de aplicar el 2 por ciento al valor catastral, determinándose proporcionalmente al número de días que corresponda en cada período impositivo.

En el caso de inmuebles localizados en municipios en los que los valores catastrales hayan sido revisados, modificados o determinados mediante un procedimiento de valoración colectiva de carácter general, de conformidad con la normativa catastral, y hayan entrado en vigor en el período impositivo o en el plazo de los diez períodos impositivos anteriores, el porcentaje será el 1,1 por ciento.

Si a la fecha de devengo del impuesto el inmueble careciera de valor catastral o éste no hubiera sido notificado al titular, el porcentaje será del 1,1 por ciento y se aplicará sobre el 50 por ciento del mayor de los siguientes valores: el comprobado por la Administración a efectos de otros tributos o el precio, contraprestación o valor de la adquisición.

Cuando se trate de inmuebles en construcción y en los supuestos en que, por razones urbanísticas, el inmueble no sea susceptible de uso, no se estimará renta alguna.

2\. Estas rentas se imputarán a los titulares de los bienes inmuebles de acuerdo con el apartado 3 del artículo 11 de esta Ley.

Cuando existan derechos reales de disfrute, la renta computable a estos efectos en el titular del derecho será la que correspondería al propietario.

3\. En los supuestos de derechos de aprovechamiento por turno de bienes inmuebles la imputación se efectuará al titular del derecho real, prorrateando el valor catastral en función de la duración anual del periodo de aprovechamiento.

Si a la fecha de devengo del impuesto los inmuebles a que se refiere este apartado carecieran de valor catastral, o éste no hubiera sido notificado al titular, se tomará como base de imputación el precio de adquisición del derecho de aprovechamiento.

No procederá la imputación de renta inmobiliaria a los titulares de derechos de aprovechamiento por turno de bienes inmuebles cuando su duración no exceda de dos semanas por año.

###### Disposición adicional quincuagésima quinta. Imputación de rentas inmobiliarias durante los períodos impositivos 2023, 2024, 2025 y 2026.

El porcentaje de imputación del 1,1 por ciento previsto en el artículo 85 de esta ley resultará de aplicación en el caso de inmuebles localizados en municipios en los que los valores catastrales hayan sido revisados, modificados o determinados mediante un procedimiento de valoración colectiva de carácter general, de conformidad con la normativa catastral, siempre que hubieran entrado en vigor a partir de 1 de enero de 2012.

## Modelo del artículo 85 y de la disposición adicional 55.ª

`ImputedRealEstateIncome` reproduce el apartado 1 (perímetro, base, porcentaje y prorrateo por días) y el apartado 3 (aprovechamiento por turno). El apartado 2 no añade fórmula: fija quién es el sujeto de la imputación y ordena que, con derechos reales de disfrute, el titular compute la renta que correspondería al propietario, que es exactamente lo que calcula este *scope*; la titularidad del art. 11.3 y las calificaciones catastrales entran como datos de quien llama. `tax_period_days` es el número de días del período impositivo (365 o 366) y debe ser mayor que cero: un período impositivo de duración nula no existe en los arts. 12 y 13 LIRPF, así que el cero es error de quien llama, no un supuesto modelado.

La disposición adicional 55.ª extiende el 1,1 % del art. 85.1, durante los períodos 2023 a 2026, a los inmuebles en municipios cuyos valores catastrales fueron revisados por valoración colectiva general y entraron en vigor a partir del 1 de enero de 2012. Se modela reutilizando la entrada `periods_since_collective_valuation_in_force`: con la convención del módulo (0 = en vigor en el período impositivo corriente) y dado que los valores catastrales de una valoración colectiva surten efecto el 1 de enero, estar en vigor desde el 1-1-2012 equivale a un máximo de 14 períodos en el ejercicio 2026 (2026 − 2012). El art. 85.1 conserva su propia regla (`collective_valuation_in_force`, período corriente y diez anteriores) con su propio `label`; la DA 55.ª se encadena como `exception` posterior —nunca como hermana, para que la concurrencia de ambas no produzca `Conflict`— y el párrafo tercero del art. 85.1 (carencia de valor catastral) sigue cerrando la cadena.

```catala-metadata
declaration scope ImputedRealEstateIncome:
  input is_urban_estate content boolean
  input is_rustic_estate_with_non_essential_constructions content boolean
  input affected_to_economic_activity content boolean
  input generates_capital_income content boolean
  input is_habitual_dwelling content boolean
  input is_non_built_land content boolean
  input under_construction_or_not_susceptible_of_use content boolean
  input cadastral_value content optional of money
  input cadastral_value_notified content boolean
  input value_verified_by_administration content money
  input acquisition_or_consideration_value content money
  input periods_since_collective_valuation_in_force content optional of integer
  input imputed_days content integer
  input tax_period_days content integer
  input is_shared_use_right content boolean
  input shared_use_right_annual_days content integer
  input shared_use_right_acquisition_price content money
  internal reference_cadastral_value content money
  internal cadastral_value_missing content boolean
  internal collective_valuation_in_force content boolean
  internal collective_valuation_in_force_since_2012 content boolean
  internal imputable_estate content boolean
  internal non_imputable_estate content boolean
  internal shared_use_right_within_two_weeks content boolean
  internal imputation_base content money
  internal imputation_rate content decimal
  internal imputation_days content integer
  internal day_share content decimal
  internal imputed_income_coefficient content decimal
  output imputed_real_estate_income content money
```

```catala
scope ImputedRealEstateIncome:
  definition reference_cadastral_value equals
    match cadastral_value with pattern
    -- Absent: $0
    -- Present content value: value

  # Art. 85.1, párrafo tercero: a la fecha de devengo el inmueble carece de valor
  # catastral o este no ha sido notificado al titular.
  definition cadastral_value_missing equals
    (not cadastral_value_notified) or reference_cadastral_value <= $0

  # Art. 85.1, párrafo segundo: valores catastrales revisados, modificados o
  # determinados mediante un procedimiento de valoración colectiva de carácter
  # general que entraron en vigor en el período impositivo (0) o en el plazo de los
  # diez períodos impositivos anteriores.
  definition collective_valuation_in_force equals
    match periods_since_collective_valuation_in_force with pattern
    -- Absent: false
    -- Present content periods: periods <= 10

  # DA 55.ª: durante los períodos impositivos 2023 a 2026 el 1,1 % del art. 85
  # también se aplica si la valoración colectiva de carácter general entró en vigor
  # a partir del 1-1-2012. Con la convención de la entrada (0 = período impositivo
  # corriente) y dado que los valores catastrales surten efecto el 1 de enero, en
  # vigor desde el 1-1-2012 equivale a 14 períodos como máximo en el ejercicio 2026
  # (2026 - 2012); 15 períodos ya sería en vigor en 2011, antes del 1-1-2012.
  definition collective_valuation_in_force_since_2012 equals
    match periods_since_collective_valuation_in_force with pattern
    -- Absent: false
    -- Present content periods: periods <= 14

  # Art. 85.1, párrafo primero: perímetro de los inmuebles que generan renta imputada.
  definition imputable_estate equals
    (is_urban_estate or is_rustic_estate_with_non_essential_constructions)
    and not affected_to_economic_activity
    and not generates_capital_income
    and not is_habitual_dwelling
    and not is_non_built_land

  definition non_imputable_estate equals
    (not imputable_estate) or under_construction_or_not_susceptible_of_use

  # Art. 85.3, párrafo tercero: no procede la imputación cuando la duración del
  # aprovechamiento no excede de dos semanas por año (dos semanas = 14 días).
  definition shared_use_right_within_two_weeks equals
    is_shared_use_right and shared_use_right_annual_days <= 14

  label imputation_base_art_85_1
  definition imputation_base equals reference_cadastral_value

  label imputation_base_without_cadastral_value_art_85_1
  exception imputation_base_art_85_1
  definition imputation_base
  under condition cadastral_value_missing
  consequence equals
    (Money.max of value_verified_by_administration, acquisition_or_consideration_value) * 50%

  label imputation_base_shared_use_right_art_85_3
  exception imputation_base_without_cadastral_value_art_85_1
  definition imputation_base
  under condition is_shared_use_right
  consequence equals
    if cadastral_value_missing
    then shared_use_right_acquisition_price
    else reference_cadastral_value

  label imputation_rate_art_85_1
  definition imputation_rate equals 2%

  label collective_valuation_rate_art_85_1
  exception imputation_rate_art_85_1
  definition imputation_rate
  under condition collective_valuation_in_force
  consequence equals 1.1%

  label collective_valuation_since_2012_rate_da_55
  exception collective_valuation_rate_art_85_1
  definition imputation_rate
  under condition collective_valuation_in_force_since_2012
  consequence equals 1.1%

  label rate_without_cadastral_value_art_85_1
  exception collective_valuation_since_2012_rate_da_55
  definition imputation_rate
  under condition cadastral_value_missing
  consequence equals 1.1%

  label imputation_days_art_85_1
  definition imputation_days equals imputed_days

  label imputation_days_shared_use_right_art_85_3
  exception imputation_days_art_85_1
  definition imputation_days
  under condition is_shared_use_right
  consequence equals shared_use_right_annual_days

  definition day_share equals decimal of imputation_days / decimal of tax_period_days

  # Art. 85.1: la renta imputada es un solo importe —el porcentaje del valor
  # catastral correspondiente a los días de devengo—, así que el coeficiente se
  # compone en `decimal` (tipo por fracción de año) y se aplica a la base una sola
  # vez, con un único redondeo a céntimos (ADR 003 §3.c.1 y §3.c.3, divergencia
  # D-3a). Encadenar `(imputation_base * imputation_rate) * day_share` redondeaba
  # dos veces y desplazaba un céntimo cuando el primer producto tenía fracción de
  # céntimo, por ejemplo una base con céntimos impares al 2 por ciento.
  definition imputed_income_coefficient equals imputation_rate * day_share

  label imputed_income_art_85_1
  definition imputed_real_estate_income equals
    imputation_base * imputed_income_coefficient

  label no_imputed_income_art_85_1
  exception imputed_income_art_85_1
  definition imputed_real_estate_income
  under condition non_imputable_estate
  consequence equals $0

  label no_imputed_income_shared_use_right_art_85_3
  exception no_imputed_income_art_85_1
  definition imputed_real_estate_income
  under condition shared_use_right_within_two_weeks
  consequence equals $0
```

#### Sección 2.ª Régimen de atribución de rentas

###### Artículo 86. Régimen de atribución de rentas.

Las rentas correspondientes a las entidades en régimen de atribución de rentas se atribuirán a los socios, herederos, comuneros o partícipes, respectivamente, de acuerdo con lo establecido en esta sección 2.ª

###### Artículo 87. Entidades en régimen de atribución de rentas.

1\. Tendrán la consideración de entidades en régimen de atribución de rentas aquellas a las que se refiere el artículo 8.3 de esta Ley y, en particular, las entidades constituidas en el extranjero cuya naturaleza jurídica sea idéntica o análoga a la de las entidades en atribución de rentas constituidas de acuerdo con las leyes españolas.

2\. El régimen de atribución de rentas no será aplicable a las sociedades agrarias de transformación que tributarán por el Impuesto sobre Sociedades.

3\. Las entidades en régimen de atribución de rentas no estarán sujetas al Impuesto sobre Sociedades, a excepción de lo dispuesto en el apartado 12 del artículo 15 bis de la Ley del Impuesto sobre Sociedades.

###### Artículo 88. Calificación de la renta atribuida.

Las rentas de las entidades en régimen de atribución de rentas atribuidas a los socios, herederos, comuneros o partícipes tendrán la naturaleza derivada de la actividad o fuente de donde procedan para cada uno de ellos.

###### Artículo 89. Cálculo de la renta atribuible y pagos a cuenta.

1\. Para el cálculo de las rentas a atribuir a cada uno de los socios, herederos, comuneros o partícipes, se aplicarán las siguientes reglas:

1.ª Las rentas se determinarán con arreglo a las normas de este Impuesto, y no serán aplicables las reducciones previstas en los artículos 23.2, 23.3, 26.2 y 32 de esta Ley, con las siguientes especialidades:

a) La renta atribuible se determinará de acuerdo con lo previsto en la normativa del Impuesto sobre Sociedades cuando todos los miembros de la entidad en régimen de atribución de rentas sean sujetos pasivos de dicho Impuesto o contribuyentes por el Impuesto sobre la Renta de no Residentes con establecimiento permanente.

b) La determinación de la renta atribuible a los contribuyentes del Impuesto sobre la Renta de no Residentes sin establecimiento permanente se efectuará de acuerdo con lo previsto en el capítulo IV del texto refundido de la Ley del Impuesto sobre la Renta de no Residentes, aprobado por el Real Decreto Legislativo 5/2004, de 5 de marzo.

c) Para el cálculo de la renta atribuible a los miembros de la entidad en régimen de atribución de rentas, que sean sujetos pasivos del Impuesto sobre Sociedades o contribuyentes por el Impuesto sobre la Renta de no Residentes con establecimiento permanente o sin establecimiento permanente que no sean personas físicas, procedente de ganancias patrimoniales derivadas de la transmisión de elementos no afectos al desarrollo de actividades económicas, no resultará de aplicación lo establecido en la disposición transitoria novena de esta Ley.

2.ª La parte de renta atribuible a los socios, herederos, comuneros o partícipes, contribuyentes por este Impuesto o por el Impuesto sobre Sociedades, que formen parte de una entidad en régimen de atribución de rentas constituida en el extranjero, se determinará de acuerdo con lo señalado en la regla 1.ª anterior.

3.ª Cuando la entidad en régimen de atribución de rentas obtenga rentas de fuente extranjera que procedan de un país con el que España no tenga suscrito un convenio para evitar la doble imposición con cláusula de intercambio de información, no se computarán las rentas negativas que excedan de las positivas obtenidas en el mismo país y procedan de la misma fuente. El exceso se computará en los cuatro años siguientes de acuerdo con lo señalado en esta regla 3.ª

2\. Estarán sujetas a retención o ingreso a cuenta, con arreglo a las normas de este Impuesto, las rentas que se satisfagan o abonen a las entidades en régimen de atribución de rentas, con independencia de que todos o alguno de sus miembros sea contribuyente por este Impuesto, sujeto pasivo del Impuesto sobre Sociedades o contribuyente por el Impuesto sobre la Renta de no Residentes. Dicha retención o ingreso a cuenta se deducirá en la imposición personal del socio, heredero, comunero o partícipe, en la misma proporción en que se atribuyan las rentas.

3\. Las rentas se atribuirán a los socios, herederos, comuneros o partícipes según las normas o pactos aplicables en cada caso y, si éstos no constaran a la Administración tributaria en forma fehaciente, se atribuirán por partes iguales.

4\. Los miembros de la entidad en régimen de atribución de rentas que sean contribuyentes por este Impuesto podrán practicar en su declaración las reducciones previstas en los artículos 23.2, 23.3, 26.2 y 32.1 de esta Ley.

5\. Los sujetos pasivos del Impuesto sobre Sociedades y los contribuyentes por el Impuesto sobre la Renta de no Residentes con establecimiento permanente, que sean miembros de una entidad en régimen de atribución de rentas que adquiera acciones o participaciones en instituciones de inversión colectiva, integrarán en su base imponible el importe de las rentas contabilizadas o que deban contabilizarse procedentes de las citadas acciones o participaciones. Asimismo, integrarán en su base imponible el importe de los rendimientos del capital mobiliario derivados de la cesión a terceros de capitales propios que se hubieran devengado a favor de la entidad en régimen de atribución de rentas.

###### Artículo 90. Obligaciones de información de las entidades en régimen de atribución de rentas.

1\. Las entidades en régimen de atribución de rentas deberán presentar una declaración informativa, con el contenido que reglamentariamente se establezca, relativa a las rentas a atribuir a sus socios, herederos, comuneros o partícipes, residentes o no en territorio español.

2\. La obligación de información a que se refiere el apartado anterior deberá ser cumplida por quien tenga la consideración de representante de la entidad en régimen de atribución de rentas, de acuerdo con lo previsto en el artículo 45.3 de la Ley 58/2003, de 17 de diciembre, General Tributaria, o por sus miembros contribuyentes por este Impuesto o sujetos pasivos por el Impuesto sobre Sociedades en el caso de las entidades constituidas en el extranjero.

3\. Las entidades en régimen de atribución de rentas deberán notificar a sus socios, herederos, comuneros o partícipes, la renta total de la entidad y la renta atribuible a cada uno de ellos en los términos que reglamentariamente se establezcan.

4\. El Ministro de Economía y Hacienda establecerá el modelo, así como el plazo, lugar y forma de presentación de la declaración informativa a que se refiere este artículo.

5\. No estarán obligadas a presentar la declaración informativa a que se refiere el apartado 1 de este artículo, las entidades en régimen de atribución de rentas que no ejerzan actividades económicas y cuyas rentas no excedan de 3.000 euros anuales.

## Modelo de los artículos 86 a 90

`IncomeAttributionRegime` cubre lo cuantificable de la sección 2.ª: la aplicación del régimen y su exclusión para las sociedades agrarias de transformación (arts. 86 y 87), la atribución por pactos fehacientes o por partes iguales y la renta atribuible (art. 89.3), la retención deducible en la imposición personal del socio en la misma proporción (art. 89.2), el límite de las rentas negativas de fuente extranjera sin convenio (art. 89.1, regla 3.ª) y la obligación de información con su umbral de 3.000 euros (art. 90). La calificación de la renta atribuida (art. 88) no produce importe: la naturaleza de la renta la arrastra cada fuente, que se modela en sus propios módulos. La supresión de las reducciones de los arts. 23.2, 23.3, 26.2 y 32 en sede de la entidad y su práctica por el socio (art. 89.1, regla 1.ª, y 89.4) necesita los *scopes* de esas rentas, que son de otros tickets: aquí entran como dato ya determinado. `members_count` debe ser al menos 1, porque una entidad en régimen de atribución de rentas sin miembros no existe (art. 87.1).

```catala-metadata
declaration scope IncomeAttributionRegime:
  input is_income_attribution_entity content boolean
  input is_agrarian_transformation_company content boolean
  input entity_total_income content money
  input members_count content integer
  input attribution_pacts_recorded content boolean
  input pact_attribution_share content decimal
  input withholding_on_entity_income content money
  input country_has_convention_with_information_exchange_clause content boolean
  input foreign_positive_income content money
  input foreign_negative_income content money
  input exercises_economic_activity content boolean
  internal equal_attribution_share content decimal
  internal equal_attribution_required content boolean
  internal regime_not_applicable content boolean
  internal foreign_negative_income_limit_applies content boolean
  internal information_return_exempted content boolean
  output income_attribution_applies content boolean
  output attribution_share content decimal
  output attributed_income content money
  output member_withholding_share content money
  output computable_foreign_income content money
  output information_return_required content boolean
```

```catala
scope IncomeAttributionRegime:
  # Art. 86: las rentas de las entidades en régimen de atribución de rentas se
  # atribuyen a los socios, herederos, comuneros o partícipes.
  label income_attribution_general_rule_art_86
  definition income_attribution_applies equals is_income_attribution_entity

  # Art. 87.2: el régimen no se aplica a las sociedades agrarias de transformación.
  label agrarian_transformation_company_exclusion_art_87_2
  exception income_attribution_general_rule_art_86
  definition income_attribution_applies
  under condition is_agrarian_transformation_company
  consequence equals false

  definition regime_not_applicable equals not income_attribution_applies

  # Art. 89.3: partes iguales cuando los pactos no constan fehacientemente.
  definition equal_attribution_required equals not attribution_pacts_recorded

  definition equal_attribution_share equals 1.0 / (decimal of members_count)

  label attribution_by_pacts_art_89_3
  definition attribution_share equals pact_attribution_share

  label attribution_in_equal_parts_art_89_3
  exception attribution_by_pacts_art_89_3
  definition attribution_share
  under condition equal_attribution_required
  consequence equals equal_attribution_share

  label attributed_income_art_89_3
  definition attributed_income equals entity_total_income * attribution_share

  label attributed_income_outside_income_attribution_regime
  exception attributed_income_art_89_3
  definition attributed_income
  under condition regime_not_applicable
  consequence equals $0

  # Art. 89.2: la retención se deduce en la imposición personal del socio en la
  # misma proporción en que se atribuyan las rentas.
  definition member_withholding_share equals withholding_on_entity_income * attribution_share

  # Art. 89.1, regla 3.ª: no se computan las rentas negativas que excedan de las
  # positivas del mismo país y fuente cuando no hay convenio con cláusula de
  # intercambio de información.
  definition foreign_negative_income_limit_applies equals
    not country_has_convention_with_information_exchange_clause

  label foreign_income_computed_in_full_art_89_1_3
  definition computable_foreign_income equals
    foreign_positive_income - foreign_negative_income

  label foreign_negative_income_limited_art_89_1_3
  exception foreign_income_computed_in_full_art_89_1_3
  definition computable_foreign_income
  under condition foreign_negative_income_limit_applies
  consequence equals
    foreign_positive_income - (Money.min of foreign_negative_income, foreign_positive_income)

  # Art. 90.1 y 90.5: declaración informativa y su exención.
  definition information_return_exempted equals
    (not exercises_economic_activity) and entity_total_income <= $3,000

  label information_return_duty_art_90_1
  definition information_return_required equals income_attribution_applies

  label information_return_exemption_art_90_5
  exception information_return_duty_art_90_1
  definition information_return_required
  under condition information_return_exempted
  consequence equals false
```

#### Sección 3.ª Transparencia fiscal internacional

###### Artículo 91. Imputación de rentas en el régimen de transparencia fiscal internacional.

1\. Los contribuyentes imputarán las rentas positivas obtenidas por una entidad no residente en territorio español a que se refieren los apartados 2 o 3 de este artículo cuando se cumplan las circunstancias siguientes:

a) Que por sí solos o conjuntamente con entidades vinculadas en el sentido del artículo 18 de la Ley del Impuesto sobre Sociedades o con otros contribuyentes unidos por vínculos de parentesco, incluido el cónyuge, en línea directa o colateral, consanguínea o por afinidad hasta el segundo grado inclusive, tengan una participación igual o superior al 50 por ciento en el capital, los fondos propios, los resultados o los derechos de voto de la entidad no residente en territorio español, en la fecha del cierre del ejercicio social de esta última.

b) Que el importe satisfecho por la entidad no residente en territorio español, imputable a alguna de las clases de rentas previstas en el apartado 2 o 3 de este artículo por razón de gravamen de naturaleza idéntica o análoga al Impuesto sobre Sociedades, sea inferior al 75 por ciento del que hubiera correspondido de acuerdo con las normas de aquel.

2\. Los contribuyentes imputarán la renta total obtenida por la entidad no residente en territorio español, cuando esta no disponga de la correspondiente organización de medios materiales y personales para su obtención, incluso si las operaciones tienen carácter recurrente.

Se entenderá por renta total el importe de la base imponible que resulte de aplicar los criterios y principios establecidos en la Ley del Impuesto sobre Sociedades y en las restantes disposiciones relativas al Impuesto sobre Sociedades para la determinación de aquella.

Este apartado no resultará de aplicación cuando el contribuyente acredite que las referidas operaciones se realizan con los medios materiales y personales existentes en una entidad no residente en territorio español perteneciente al mismo grupo, en el sentido del artículo 42 del Código de Comercio, con independencia de su residencia y de la obligación de formular cuentas anuales consolidadas, o bien que su constitución y operativa responde a motivos económicos válidos.

La aplicación de lo dispuesto en el primer párrafo de este apartado prevalecerá sobre lo previsto en el apartado siguiente.

3\. En el supuesto de no aplicarse lo establecido en el apartado anterior, se imputará únicamente la renta positiva que provenga de cada una de las siguientes fuentes:

a) Titularidad de bienes inmuebles rústicos y urbanos o de derechos reales que recaigan sobre estos, salvo que estén afectos a una actividad económica, o cedidos en uso a entidades no residentes, pertenecientes al mismo grupo de sociedades de la titular en el sentido del artículo 42 del Código de Comercio, con independencia de su residencia y de la obligación de formular cuentas anuales consolidadas, e igualmente estuvieren afectos a una actividad económica.

b) Participación en fondos propios de cualquier tipo de entidad y cesión a terceros de capitales propios, que tengan tal consideración con arreglo a lo dispuesto en los apartados 1 y 2 del artículo 25 de esta Ley.

No se entenderá incluida en esta letra la renta positiva que proceda de los siguientes activos financieros:

1.º Los tenidos para dar cumplimiento a obligaciones legales y reglamentarias originadas por el ejercicio de actividades económicas.

2.º Los que incorporen derechos de crédito nacidos de relaciones contractuales establecidas como consecuencia del desarrollo de actividades económicas.

3.º Los tenidos como consecuencia del ejercicio de actividades de intermediación en mercados oficiales de valores.

4.º Los tenidos por entidades de crédito y aseguradoras como consecuencia del ejercicio de sus actividades, sin perjuicio de lo establecido en la letra i).

La renta positiva derivada de la cesión a terceros de capitales propios se entenderá que procede de la realización de actividades crediticias y financieras a que se refiere la letra i) cuando el cedente y el cesionario pertenezcan a un grupo de sociedades en el sentido del artículo 42 del Código de Comercio, con independencia de la residencia y de la obligación de formular cuentas anuales consolidadas, y los ingresos del cesionario procedan, al menos en el 85 por ciento, del ejercicio de actividades económicas.

c) Operaciones de capitalización y seguro, que tengan como beneficiaria a la propia entidad.

d) Propiedad industrial e intelectual, asistencia técnica, bienes muebles, derechos de imagen y arrendamiento o subarrendamiento de negocios o minas, que tengan tal consideración con arreglo a lo dispuesto en el apartado 4 del artículo 25 de esta Ley.

No obstante, no será objeto de imputación la renta procedente de derechos de imagen que deba imputarse conforme a lo dispuesto en el artículo 92 de esta Ley.

e) Transmisión de los bienes y derechos referidos en las letras a), b), c) y d) anteriores que genere rentas.

f) Instrumentos financieros derivados, excepto los designados para cubrir un riesgo específicamente identificado derivado de la realización de actividades económicas.

g) Actividades de seguros, crediticias, operaciones de arrendamiento financiero y otras actividades financieras salvo que se trate de rentas obtenidas en el ejercicio de actividades económicas, sin perjuicio de lo establecido en la letra i).

h) Operaciones sobre bienes y servicios realizados con personas o entidades vinculadas en el sentido del artículo 18 de la Ley del Impuesto sobre Sociedades, en las que la entidad no residente o establecimiento añade un valor económico escaso o nulo.

i) Actividades crediticias, financieras, aseguradoras y de prestación de servicios realizadas, directa o indirectamente, con personas o entidades residentes en territorio español y vinculadas en el sentido del artículo 18 de la Ley del Impuesto sobre Sociedades, en cuanto determinen gastos fiscalmente deducibles en dichas personas o entidades residentes.

No se incluirá la renta positiva prevista en esta letra cuando al menos dos tercios de los ingresos derivados de las actividades crediticias, financieras, aseguradoras o de prestación de servicios realizadas por la entidad no residente procedan de operaciones efectuadas con personas o entidades no vinculadas en el sentido del artículo 18 de la Ley del Impuesto sobre Sociedades.

4\. No se imputarán las rentas previstas en el apartado 3 de este artículo cuando la suma de sus importes sea inferior al 15 por ciento de la renta total obtenida por la entidad no residente.

No obstante, se imputarán en todo caso las rentas a las que se refiere la letra i) del apartado 3 sin perjuicio de que, asimismo, sean tomadas en consideración a efectos de determinar la suma a la que se refiere el párrafo anterior.

No se imputará en la base imponible del contribuyente el impuesto o impuestos de naturaleza idéntica o similar al Impuesto sobre Sociedades efectivamente satisfecho por la sociedad no residente por la parte de renta a incluir.

5\. Estarán obligados a la imputación prevista en este artículo los contribuyentes comprendidos en la letra a) del apartado 1, que participen directamente en la entidad no residente o bien indirectamente a través de otra u otras entidades no residentes. En este último caso, el importe de la renta positiva será el correspondiente a la participación indirecta.

El importe de la renta positiva a imputar se determinará en proporción a la participación en los resultados y, en su defecto, en proporción a la participación en el capital, los fondos propios o los derechos de voto.

Las rentas positivas a que se refieren los apartados 2 y 3 se imputarán en la base imponible general, de acuerdo con lo previsto en el artículo 45 de esta Ley.

6\. La imputación se realizará en el período impositivo que comprenda el día en que la entidad no residente en territorio español haya concluido su ejercicio social que, a estos efectos, no podrá entenderse de duración superior a 12 meses.

7\. El importe de las rentas positivas a imputar se calculará de acuerdo con los principios y criterios establecidos en la Ley del Impuesto sobre Sociedades y en las restantes disposiciones relativas al Impuesto sobre Sociedades para la determinación de la base imponible.

A estos efectos se utilizará el tipo de cambio vigente al cierre del ejercicio social de la entidad no residente en territorio español.

En ningún caso se imputará una cantidad superior a la renta total de la entidad no residente.

8\. No se integrarán en la base imponible los dividendos o participaciones en beneficios en la parte que corresponda a la renta positiva que haya sido imputada. El mismo tratamiento se aplicará a los dividendos a cuenta.

En caso de distribución de reservas se atenderá a la designación contenida en el acuerdo social, entendiéndose aplicadas las últimas cantidades abonadas a dichas reservas.

Una misma renta positiva solamente podrá ser objeto de imputación por una sola vez, cualquiera que sea la forma y la entidad en que se manifieste.

9\. Será deducible de la cuota líquida el impuesto o gravamen efectivamente satisfecho en el extranjero por razón de la distribución de los dividendos o participaciones en beneficios, sea conforme a un convenio para evitar la doble imposición o de acuerdo con la legislación interna del país o territorio de que se trate, en la parte que corresponda a la renta positiva imputada con anterioridad en la base imponible.

Esta deducción se practicará aun cuando los impuestos correspondan a períodos impositivos distintos a aquel en el que se realizó la imputación.

En ningún caso se deducirán los impuestos satisfechos en países o territorios calificados como jurisdicciones no cooperativas.

Esta deducción no podrá exceder de la cuota íntegra que en España corresponda pagar por la renta positiva incluida en la base imponible.

10\. Para calcular la renta derivada de la transmisión de la participación, directa o indirecta, se emplearán las reglas contenidas en la letra a) del apartado 2 de la disposición transitoria décima de la Ley del Impuesto sobre Sociedades, en relación a la renta positiva imputada en la base imponible. Los beneficios sociales a que se refiere el citado precepto serán los correspondientes a la renta positiva imputada.

11\. Los contribuyentes a quienes sea de aplicación lo previsto en el presente artículo deberán presentar conjuntamente con la declaración por este Impuesto los siguientes datos relativos a la entidad no residente en territorio español:

a) Nombre o razón social y lugar del domicilio social.

b) Relación de administradores y lugar de su domicilio fiscal.

c) El balance, la cuenta de pérdidas y ganancias y la memoria.

d) Importe de la renta positiva que deba ser objeto de imputación en la base imponible.

e) Justificación de los impuestos satisfechos respecto de la renta positiva que deba ser objeto de imputación.

12\. Cuando la entidad participada resida en un país o territorio calificado como jurisdicción no cooperativa, se presumirá que:

a) Se cumple la circunstancia prevista en la letra b) del apartado 1.

b) Las rentas de la entidad participada reúnen las características del apartado 3 de este artículo.

c) La renta obtenida por la entidad participada es el 15 por ciento del valor de adquisición de la participación.

Las presunciones contenidas en los párrafos anteriores admitirán prueba en contrario.

13\. A los efectos del presente artículo se entenderá que el grupo de sociedades a que se refiere el artículo 42 del Código de Comercio incluye las entidades multigrupo y asociadas en los términos de la legislación mercantil.

14\. Lo previsto en este artículo no será de aplicación cuando la entidad no residente en territorio español sea residente en otro Estado miembro de la Unión Europea o que forme parte del Acuerdo del Espacio Económico Europeo, siempre que el contribuyente acredite que realiza actividades económicas o se trate de una institución de inversión colectiva regulada en la Directiva 2009/65/CE del Parlamento Europeo y del Consejo, de 13 de julio de 2009, por la que se coordinan las disposiciones legales, reglamentarias y administrativas sobre determinados organismos de inversión colectiva en valores mobiliarios, distintas de las previstas en el artículo 95 de esta Ley, constituida y domiciliada en algún Estado miembro de la Unión Europea.

## Modelo del artículo 91

`ImageRightsAndCFC` calcula la renta imputable por transparencia fiscal internacional: las dos condiciones del apartado 1, la prevalencia de la renta total del apartado 2, el suelo del 15 por ciento y la imputación obligatoria de la letra i) del apartado 4, la proporción del apartado 5 y el límite de la renta total del apartado 7, con las exclusiones de los apartados 1 y 14.

```catala-metadata
declaration scope ImageRightsAndCFC:
  input entity_participation content decimal
  input taxes_paid_by_non_resident_entity content money
  input taxes_due_under_corporate_tax_rules content money
  input non_resident_entity_total_income content money
  input entity_has_material_and_personal_means content boolean
  input accredited_group_means_or_valid_economic_motives content boolean
  input positive_income_from_sources_art_91_3 content money
  input positive_income_from_source_art_91_3_i content money
  input participation_in_results content decimal
  input eu_or_eea_entity_with_accredited_activity_or_iic content boolean
  internal cfc_shareholding_condition_met content boolean
  internal cfc_taxation_condition_met content boolean
  internal cfc_imputation_applies content boolean
  internal cfc_imputation_not_applicable content boolean
  internal cfc_total_income_imputation content boolean
  internal cfc_de_minimis_not_exceeded content boolean
  internal cfc_imputable_base content money
  output cfc_imputed_income content money
  input image_rights_ceded_or_authorised content boolean
  input employment_relationship_with_paying_entity content boolean
  input image_rights_obtained_by_employer_or_related_entity content boolean
  input employment_income_from_paying_entity content money
  input image_rights_consideration_paid_by_entity content money
  input image_rights_payment_on_account content money
  input image_rights_consideration_obtained_by_taxpayer content money
  input image_rights_consideration_obtained_while_taxpayer content boolean
  internal image_rights_conditions_met content boolean
  internal image_rights_conditions_not_met content boolean
  internal image_rights_employment_income_threshold_met content boolean
  internal deductible_image_rights_consideration content money
  output image_rights_imputed_income content money
```

```catala
scope ImageRightsAndCFC:
  # Art. 91.1, letra a): participación igual o superior al 50 por ciento.
  definition cfc_shareholding_condition_met equals entity_participation >= 50%

  # Art. 91.1, letra b): gravamen inferior al 75 por ciento del que hubiera
  # correspondido. La comparación se hace en precisión decimal para no redondear el
  # porcentaje a céntimos antes de comparar.
  definition cfc_taxation_condition_met equals
    (decimal of taxes_paid_by_non_resident_entity)
    < 75% * (decimal of taxes_due_under_corporate_tax_rules)

  definition cfc_imputation_applies equals
    cfc_shareholding_condition_met and cfc_taxation_condition_met

  definition cfc_imputation_not_applicable equals not cfc_imputation_applies

  # Art. 91.2: renta total cuando la entidad no disponga de organización de medios
  # materiales y personales, salvo acreditación de los medios del grupo o de motivos
  # económicos válidos.
  definition cfc_total_income_imputation equals
    (not entity_has_material_and_personal_means)
    and not accredited_group_means_or_valid_economic_motives

  # Art. 91.4: las rentas del apartado 3 no se imputan cuando su suma es inferior al
  # 15 por ciento de la renta total de la entidad.
  definition cfc_de_minimis_not_exceeded equals
    (decimal of positive_income_from_sources_art_91_3)
    < 15% * (decimal of non_resident_entity_total_income)

  label cfc_sources_income_base_art_91_3
  definition cfc_imputable_base equals positive_income_from_sources_art_91_3

  # Art. 91.4, párrafo segundo: las rentas de la letra i) se imputan en todo caso.
  label cfc_source_i_base_art_91_4
  exception cfc_sources_income_base_art_91_3
  definition cfc_imputable_base
  under condition cfc_de_minimis_not_exceeded
  consequence equals positive_income_from_source_art_91_3_i

  # Art. 91.2, párrafo cuarto: prevalece sobre el apartado 3.
  label cfc_total_income_base_art_91_2
  exception cfc_source_i_base_art_91_4
  definition cfc_imputable_base
  under condition cfc_total_income_imputation
  consequence equals non_resident_entity_total_income

  # Art. 91.5: la renta se imputa en proporción a la participación. Art. 91.7: en
  # ningún caso una cantidad superior a la renta total de la entidad.
  label cfc_imputation_art_91_5
  definition cfc_imputed_income equals
    Money.min of (cfc_imputable_base * participation_in_results), non_resident_entity_total_income

  label cfc_no_imputation_art_91_1
  exception cfc_imputation_art_91_5
  definition cfc_imputed_income
  under condition cfc_imputation_not_applicable
  consequence equals $0

  # Art. 91.14: no se aplica a entidades residentes en otro Estado miembro de la
  # Unión Europea o del Espacio Económico Europeo con actividad económica acreditada
  # o que sean determinadas instituciones de inversión colectiva.
  label cfc_no_imputation_art_91_14
  exception cfc_no_imputation_art_91_1
  definition cfc_imputed_income
  under condition eu_or_eea_entity_with_accredited_activity_or_iic
  consequence equals $0
```

#### Sección 4.ª Derechos de imagen

###### Artículo 92. Imputación de rentas por la cesión de derechos de imagen.

1\. Los contribuyentes imputarán en su base imponible del Impuesto sobre la Renta de las Personas Físicas la cantidad a que se refiere el apartado 3 cuando concurran las circunstancias siguientes:

a) Que hubieran cedido el derecho a la explotación de su imagen o hubiesen consentido o autorizado su utilización a otra persona o entidad, residente o no residente. A efectos de lo dispuesto en este párrafo, será indiferente que la cesión, consentimiento o autorización hubiese tenido lugar cuando la persona física no fuese contribuyente.

b) Que presten sus servicios a una persona o entidad en el ámbito de una relación laboral.

c) Que la persona o entidad con la que el contribuyente mantenga la relación laboral, o cualquier otra persona o entidad vinculada con ellas en los términos del artículo 16 del texto refundido de la Ley del Impuesto sobre Sociedades, haya obtenido, mediante actos concertados con personas o entidades residentes o no residentes la cesión del derecho a la explotación o el consentimiento o autorización para la utilización de la imagen de la persona física.

2\. La imputación a que se refiere el apartado anterior no procederá cuando los rendimientos del trabajo obtenidos en el período impositivo por la persona física a que se refiere el párrafo primero del apartado anterior en virtud de la relación laboral no sean inferiores al 85 por ciento de la suma de los citados rendimientos más la total contraprestación a cargo de la persona o entidad a que se refiere el párrafo c) del apartado anterior por los actos allí señalados.

3\. La cantidad a imputar será el valor de la contraprestación que haya satisfecho con anterioridad a la contratación de los servicios laborales de la persona física o que deba satisfacer la persona o entidad a que se refiere el párrafo c) del apartado 1 por los actos allí señalados. Dicha cantidad se incrementará en el importe del ingreso a cuenta a que se refiere el apartado 8 y se minorará en el valor de la contraprestación obtenida por la persona física como consecuencia de la cesión, consentimiento o autorización a que se refiere el párrafo a) del apartado 1, siempre que la misma se hubiera obtenido en un período impositivo en el que la persona física titular de la imagen sea contribuyente por este impuesto.

4\. 1.º Cuando proceda la imputación, será deducible de la cuota líquida del Impuesto sobre la Renta de las Personas Físicas correspondiente a la persona a que se refiere el párrafo primero del apartado 1:

a) El impuesto o impuestos de naturaleza idéntica o similar al Impuesto sobre la Renta de las Personas Físicas o sobre Sociedades que, satisfecho en el extranjero por la persona o entidad no residente primera cesionaria, corresponda a la parte de la renta neta derivada de la cuantía que debe incluir en su base imponible.

b) El Impuesto sobre la Renta de las Personas Físicas o sobre Sociedades que, satisfecho en España por la persona o entidad residente primera cesionaria, corresponda a la parte de la renta neta derivada de la cuantía que debe incluir en su base imponible.

c) El impuesto o gravamen efectivamente satisfecho en el extranjero por razón de la distribución de los dividendos o participaciones en beneficios distribuidos por la primera cesionaria, sea conforme a un convenio para evitar la doble imposición o de acuerdo con la legislación interna del país o territorio de que se trate, en la parte que corresponda a la cuantía incluida en la base imponible.

d) El impuesto satisfecho en España, cuando la persona física no sea residente, que corresponda a la contraprestación obtenida por la persona física como consecuencia de la primera cesión del derecho a la explotación de su imagen o del consentimiento o autorización para su utilización.

e) El impuesto o impuestos de naturaleza idéntica o similar al Impuesto sobre la Renta de las Personas Físicas satisfecho en el extranjero, que corresponda a la contraprestación obtenida por la persona física como consecuencia de la primera cesión del derecho a la explotación de su imagen o del consentimiento o autorización para su utilización.

2.º Estas deducciones se practicarán aun cuando los impuestos correspondan a períodos impositivos distintos a aquél en el que se realizó la imputación.

En ningún caso se deducirán los impuestos satisfechos en países o territorios considerados como paraísos fiscales.

Estas deducciones no podrán exceder, en su conjunto, de la cuota íntegra que corresponda satisfacer en España por la renta imputada en la base imponible.

5\. 1.º La imputación se realizará por la persona física en el período impositivo que corresponda a la fecha en que la persona o entidad a que se refiere el párrafo c) del apartado 1 efectúe el pago o satisfaga la contraprestación acordada, salvo que por dicho período impositivo la persona física no fuese contribuyente por este impuesto, en cuyo caso la inclusión deberá efectuarse en el primero o en el último período impositivo por el que deba tributar por este impuesto, según los casos.

2.º La imputación se efectuará en la base imponible, de acuerdo con lo previsto en el artículo 45 de esta Ley.

3.º A estos efectos se utilizará el tipo de cambio vigente al día de pago o satisfacción de la contraprestación acordada por parte de la persona o entidad a que se refiere el párrafo c) del apartado 1.

6\. 1.º No se imputarán en el impuesto personal de los socios de la primera cesionaria los dividendos o participaciones en beneficios distribuidos por ésta en la parte que corresponda a la cuantía que haya sido imputada por la persona física a que se refiere el primer párrafo del apartado 1. El mismo tratamiento se aplicará a los dividendos a cuenta.

En caso de distribución de reservas se atenderá a la designación contenida en el acuerdo social, entendiéndose aplicadas las últimas cantidades abonadas a dichas reservas.

2.º Los dividendos o participaciones a que se refiere el ordinal 1.º anterior no darán derecho a la deducción por doble imposición internacional.

3.º Una misma cuantía sólo podrá ser objeto de imputación por una sola vez, cualquiera que sea la forma y la persona o entidad en que se manifieste.

7\. Lo previsto en los apartados anteriores de este artículo se entenderá sin perjuicio de lo dispuesto en los tratados y convenios internacionales que hayan pasado a formar parte del ordenamiento interno y en el artículo 4 de esta ley.

8\. Cuando proceda la imputación a que se refiere el apartado 1, la persona o entidad a que se refiere el párrafo c) del mismo deberá efectuar un ingreso a cuenta de las contraprestaciones satisfechas en metálico o en especie a personas o entidades no residentes por los actos allí señalados.

Si la contraprestación fuese en especie, su valoración se efectuará de acuerdo con lo previsto en el artículo 43 de esta ley, y se practicará el ingreso a cuenta sobre dicho valor.

La persona o entidad a que se refiere el párrafo c) del apartado 1 deberá presentar declaración del ingreso a cuenta en la forma, plazos e impresos que establezca el Ministro de Economía y Hacienda. Al tiempo de presentar la declaración deberá determinar su importe y efectuar su ingreso en el Tesoro.

Reglamentariamente se regulará el tipo de ingreso a cuenta.

## Modelo del artículo 92

La cesión de derechos de imagen se modela en el mismo *scope* que la transparencia fiscal internacional. Se cubren las tres circunstancias del apartado 1, el límite del 85 por ciento del apartado 2 con su doble sentido (no imputar si los rendimientos del trabajo alcanzan ese porcentaje), la cantidad del apartado 3 con el ingreso a cuenta y la minoración de la contraprestación previa obtenida siendo contribuyente, con el suelo en $0 que impide que la imputación se convierta en una renta negativa cuando la minoración excede la cantidad a la que se aplica. La deducción en la cuota líquida del apartado 4 corresponde a los módulos de cuota de la Oleada 2 y no se calcula aquí.

```catala
scope ImageRightsAndCFC:
  # Art. 92.1: cesión, consentimiento o autorización de la imagen, relación laboral
  # y obtención de la cesión por la empleadora o una entidad vinculada mediante
  # actos concertados.
  definition image_rights_conditions_met equals
    image_rights_ceded_or_authorised
    and employment_relationship_with_paying_entity
    and image_rights_obtained_by_employer_or_related_entity

  definition image_rights_conditions_not_met equals not image_rights_conditions_met

  # Art. 92.2: no procede la imputación cuando los rendimientos del trabajo no son
  # inferiores al 85 por ciento de su suma con la total contraprestación. La
  # comparación se hace en precisión decimal para no redondear el 85 por ciento a
  # céntimos antes de comparar.
  definition image_rights_employment_income_threshold_met equals
    (decimal of employment_income_from_paying_entity)
    >= 85% * (decimal of (employment_income_from_paying_entity + image_rights_consideration_paid_by_entity))

  # Art. 92.3: la cantidad se minora en la contraprestación obtenida por la persona
  # física, solo si se obtuvo en un período en el que era contribuyente.
  label no_prior_image_rights_consideration_art_92_3
  definition deductible_image_rights_consideration equals $0

  label prior_image_rights_consideration_art_92_3
  exception no_prior_image_rights_consideration_art_92_3
  definition deductible_image_rights_consideration
  under condition image_rights_consideration_obtained_while_taxpayer
  consequence equals image_rights_consideration_obtained_by_taxpayer

  # Art. 92.3: «La cantidad a imputar será el valor de la contraprestación [...]
  # Dicha cantidad se incrementará en el importe del ingreso a cuenta [...] y se
  # minorará en el valor de la contraprestación obtenida por la persona física
  # como consecuencia de la cesión [...]». El precepto no dice qué ocurre si la
  # minoración excede de la cantidad a imputar. DECISIÓN DE INTERPRETACIÓN (no
  # cita expresa): el apartado 1 ordena imputar una renta en la base imponible y
  # el art. 92.5.2.º remite al art. 45, que la integra como renta imputada; una
  # imputación negativa no tiene encaje como renta y restaría de la base por un
  # concepto que la ley no configura como pérdida. Por eso se acota en $0 y el
  # exceso no se arrastra. Es una excepción documentada a ADR 003 §4.1 («solo se
  # acota donde la ley lo dice»), pendiente de contraste con doctrina de la DGT o
  # con la AEAT. (El art. 92.6.3.º, «una misma cuantía sólo podrá ser objeto de
  # imputación por una sola vez», regula la no doble imputación en la cadena de
  # dividendos de la primera cesionaria y NO fundamenta este suelo.)
  label image_rights_imputation_art_92_3
  definition image_rights_imputed_income equals
    Money.max of $0,
      ((image_rights_consideration_paid_by_entity
        + image_rights_payment_on_account)
       - deductible_image_rights_consideration)

  label no_image_rights_imputation_art_92_2
  exception image_rights_imputation_art_92_3
  definition image_rights_imputed_income
  under condition image_rights_employment_income_threshold_met
  consequence equals $0

  label no_image_rights_imputation_art_92_1
  exception no_image_rights_imputation_art_92_2
  definition image_rights_imputed_income
  under condition image_rights_conditions_not_met
  consequence equals $0
```
