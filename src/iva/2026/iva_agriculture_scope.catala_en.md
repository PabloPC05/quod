> Module Iva_agriculture_scope

# W4-IVR-03 — Régimen especial de la agricultura, ganadería y pesca: ámbito subjetivo, actividades excluidas y servicios accesorios

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_regimenes.json`, ticket `W4-IVR-03`; artículos: LIVA 124, LIVA 126, LIVA 127). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `0b8b7ce2db64b74714a9da0c378b6b49a3c3dadcd617fcea150661cdbe67145f`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaAgricultureExclusionCause:
  # Art. 124.uno y dos; RIVA 43.2: causas de exclusión del régimen especial agrario.
  # La renuncia al propio régimen (art. 124.uno in fine, tres y cuatro) no tiene variante
  # aquí: no excluye, deja el régimen sin aplicar por la opción del titular y se lee en
  # `applicable` con la lista vacía (ADR 033 §2).
  -- HoldingLeasedOutOrAssigned
  -- IntegratedLivestockFarming
  -- MerchantCompany
  -- CooperativeOrAgrarianTransformationCompany
  -- OperationsVolumeExceeded
  -- OtherOperationsVolumeExceeded
  -- AcquisitionsAndImportsVolumeExceeded
  -- ObjectiveEstimateRegimeRenounced
  -- SimplifiedRegimeRenounced

declaration scope IvaAgricultureApplicability:
  # Art. 124; RIVA 43: titulares de explotaciones y exclusiones del régimen especial.
  # `excluded` es «concurre alguna causa de la enumeración», no «no aplicable»: la renuncia
  # y el ámbito del art. 124.uno publican `applicable` = false con `exclusion_causes` = []
  # y `excluded` = false (ADR 033 §2).
  input holds_an_agricultural_forestry_livestock_or_fishing_exploitation content boolean
  input leases_out_or_assigns_the_exploitation content boolean
  input integrated_livestock_farming content boolean
  input is_merchant_company content boolean
  input is_cooperative_or_agrarian_transformation_company content boolean
  input prior_year_operations_volume content money
  input prior_year_other_operations_volume content money
  input regulation_operations_volume_limit content money
  input prior_year_acquisitions_and_imports content money
  input activity_started_in_the_prior_year content boolean
  input renounced_the_objective_estimate_regime content boolean
  input renounced_the_simplified_regime content boolean
  input renounced_the_agriculture_regime content boolean
  input previously_excluded_for_exceeding_volume_limits content boolean
  input volume_limits_exceeded_in_successive_years content boolean
  internal acquisitions_and_imports_limit content money
  output exclusion_causes content list of IvaAgricultureExclusionCause
  output excluded content boolean
  output applicable content boolean
  output reentry_after_limits_not_exceeded content boolean

declaration enumeration IvaAgricultureNonEligibleActivity:
  # Art. 126.dos: actividades a las que no se aplica el régimen especial.
  -- RecreationalHuntingExploitation
  -- MaritimeFishing
  -- IndependentLivestockFarming
  -- ServicesOtherThanAccessoryServices

declaration scope IvaAgricultureObjectiveScope:
  # Arts. 125, 126 y 127; RIVA 45 y 46: explotaciones, productos y servicios accesorios.
  # `Absent` en `activity_class` es «ninguna de las cuatro actividades del art. 126.dos», de
  # modo que el ámbito del art. 125 se decide solo por el hecho de obtener productos
  # naturales; una clase presente excluye siempre (ADR 027 §1).
  # El 20 por 100 del art. 127.dos se compara en `decimal` multiplicando el volumen, sin
  # dividir por él: con volumen $0.00 cualquier servicio positivo excede y no hay divisor
  # que blindar (ADR 033 §2.5).
  input obtains_natural_products_directly_from_crops_exploitations_or_catches content boolean
  input products_used_for_transformation_elaboration_or_manufacture content boolean
  input products_marketed_mixed_with_goods_acquired_from_third_parties content boolean
  input products_marketed_continuously_in_fixed_establishments_outside_the_exploitation content boolean
  input products_marketed_in_establishments_where_other_activities_are_performed content boolean
  input activity_class content optional of IvaAgricultureNonEligibleActivity
  input services_are_accessory_to_the_exploitation content boolean
  input services_rendered_with_the_ordinary_means_of_the_exploitation content boolean
  input services_contribute_to_the_recipient_production content boolean
  input prior_year_accessory_services_amount content money
  input prior_year_main_operations_volume content money
  output products_excluded_from_the_regime content boolean
  output activity_included_in_the_regime content boolean
  output accessory_services_included content boolean
```

## Texto legal literal de la LIVA

###### Artículo 124. Ámbito subjetivo de aplicación.

Uno. El régimen especial de la agricultura, ganadería y pesca será de aplicación a los titulares de explotaciones agrícolas, forestales, ganaderas o pesqueras en quienes concurran los requisitos señalados en este Capítulo, salvo que renuncien a él en los términos que reglamentariamente se establezcan.

No se considerarán titulares de explotaciones agrícolas, forestales, ganaderas o pesqueras a efectos de este régimen especial:

a) Los propietarios de fincas o explotaciones que las cedan en arrendamiento o en aparcería o que de cualquier otra forma cedan su explotación, así como cuando cedan el aprovechamiento de la resina de los pinos ubicados en sus fincas o explotaciones.

b) Los que realicen explotaciones ganaderas en régimen de ganadería integrada.

Dos. Quedarán excluidos del régimen especial de la agricultura, ganadería y pesca:

1.º Las sociedades mercantiles.

2.º Las sociedades cooperativas y las sociedades agrarias de transformación.

3.º Los empresarios o profesionales cuyo volumen de operaciones durante el año inmediatamente anterior hubiese excedido del importe que se determine reglamentariamente.

4.º Los empresarios o profesionales que renuncien a la aplicación del régimen de estimación objetiva del Impuesto sobre la Renta de las Personas Físicas por cualquiera de sus actividades económicas.

5.º Los empresarios o profesionales que renuncien a la aplicación del régimen simplificado.

6.º Aquellos empresarios o profesionales cuyas adquisiciones e importaciones de bienes y servicios para el conjunto de sus actividades empresariales o profesionales, excluidas las relativas a elementos del inmovilizado, hayan superado en el año inmediato anterior el importe de 150.000 euros anuales, excluido el Impuesto sobre el Valor Añadido.

Cuando en el año inmediato anterior se hubiese iniciado una actividad, el importe de las citadas adquisiciones e importaciones se elevará al año.

Téngase en cuenta que esta actualización del apartado 2.6º establecida por el art. 1.30 de la Ley 28/2014, de 27 de noviembre. [Ref. BOE-A-2014-12329](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12329). es aplicable desde el 1 de enero de 2016.

<small>Se excluye la «Redacción anterior» del apartado 2.6.º, no vigente en 2026.</small>

Tres. Los empresarios o profesionales que, habiendo quedado excluidos de este régimen especial por haber superado los límites de volumen de operaciones o de adquisiciones o importaciones de bienes o servicios previstos en los números 3.º y 6.º del apartado dos anterior, no superen dichos límites en años sucesivos, quedarán sometidos al régimen especial de la agricultura, ganadería y pesca, salvo que renuncien al mismo.

Cuatro. La renuncia al régimen especial de la agricultura, ganadería y pesca tendrá efecto para un período mínimo de tres años, en las condiciones que reglamentariamente se establezcan.

<small>Se modifican los apartados 1 y 2.6º por el art. 1.30 de la Ley 28/2014, de 27 de noviembre. [Ref. BOE-A-2014-12329](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12329).</small>

<small>Se modifica por el art. 4.21 de la Ley 53/2002, de 30 de diciembre. [Ref. BOE-A-2002-25412](https://www.boe.es/buscar/doc.php?id=BOE-A-2002-25412).</small>

<small>Se modifica por el art. único.11 de la Ley 9/1998, de 21 de abril. [Ref. BOE-A-1998-9477](https://www.boe.es/buscar/doc.php?id=BOE-A-1998-9477).</small>

###### Artículo 125. Ámbito objetivo de aplicación.

El régimen especial de la agricultura, ganadería y pesca será aplicable a las explotaciones agrícolas, forestales, ganaderas o pesqueras que obtengan directamente productos naturales, vegetales o animales de sus cultivos, explotaciones o capturas para su transmisión a terceros, así como a los servicios accesorios a dichas explotaciones a que se refiere el artículo 127 de esta Ley.

<small>Se modifica por el art. 6.25 de la Ley 66/1997, de 30 de diciembre. [Ref. BOE-A-1997-28053](https://www.boe.es/buscar/doc.php?id=BOE-A-1997-28053)</small>

###### Artículo 126. Actividades excluidas del régimen especial de la agricultura, ganadería y pesca.

Uno. El régimen especial regulado en este capítulo no será aplicable a las explotaciones agrícolas, forestales, ganaderas o pesqueras, en la medida en que los productos naturales obtenidos en las mismas se utilicen por el titular de la explotación en cualquiera de los siguientes fines:

1.º La transformación, elaboración y manufactura, directamente o por medio de terceros para su posterior transmisión.

Se presumirá en todo caso de transformación toda actividad para cuyo ejercicio sea preceptivo el alta en un epígrafe correspondiente a actividades industriales de las tarifas del Impuesto sobre Actividades Económicas.

2.º La comercialización, mezclados con otros productos adquiridos a terceros, aunque sean de naturaleza idéntica o similar, salvo que estos últimos tengan por objeto la mera conservación de aquéllos.

3.º La comercialización efectuada de manera continuada en establecimientos fijos situados fuera del lugar donde radique la explotación agrícola, forestal, ganadera o pesquera.

4.º La comercialización efectuada en establecimientos en los que el sujeto pasivo realice además otras actividades empresariales o profesionales distintas de la propia explotación agrícola, forestal, ganadera o pesquera.

Dos. No será aplicable el régimen especial de la agricultura, ganadería y pesca a las siguientes actividades:

1.º Las explotaciones cinegéticas de carácter deportivo o recreativo.

2.º La pesca marítima.

3.º La ganadería independiente.

A estos efectos, se considerará ganadería independiente la definida como tal en el Impuesto sobre Actividades Económicas, con referencia al conjunto de la actividad ganadera explotada directamente por el sujeto pasivo.

4.º La prestación de servicios distintos de los previstos en el artículo 127 de esta Ley.

<small>Se modifica por el art. 6.27 de la Ley 66/1997, de 30 de diciembre. [Ref. BOE-A-1997-28053](https://www.boe.es/buscar/doc.php?id=BOE-A-1997-28053)</small>

###### Artículo 127. Servicios accesorios incluidos en el régimen especial.

Uno. Se considerarán incluidos en el régimen especial de la agricultura, ganadería y pesca los servicios de carácter accesorio a las explotaciones a las que resulte aplicable dicho régimen especial que presten los titulares de las mismas a terceros con los medios ordinariamente utilizados en dichas explotaciones, siempre que tales servicios contribuyan a la realización de las producciones agrícolas, forestales, ganaderas o pesqueras de los destinatarios.

Dos. Lo dispuesto en el apartado precedente no será de aplicación si durante el año inmediato anterior el importe del conjunto de los servicios accesorios prestados excediera del 20 por 100 del volumen total de operaciones de las explotaciones agrícolas, forestales, ganaderas o pesqueras principales a las que resulte aplicable el régimen especial regulado en este capítulo.

<small>Se modifica por el art. 6.28 de la Ley 66/1997, de 30 de diciembre. [Ref. BOE-A-1997-28053](https://www.boe.es/buscar/doc.php?id=BOE-A-1997-28053)</small>

## Texto legal literal del RIVA

###### Artículo 43. Ámbito subjetivo de aplicación.

1\. El régimen especial de la agricultura, ganadería y pesca será de aplicación a los titulares de explotaciones agrícolas, forestales, ganaderas o pesqueras en quienes concurran los requisitos señalados en la Ley del Impuesto y en este reglamento, siempre que no hayan renunciado a él conforme a lo previsto en el artículo 33 de este último.

2\. Quedarán excluidos del régimen especial de la agricultura, ganadería y pesca:

a) Los sujetos pasivos que superen, para el conjunto de las operaciones relativas a las actividades comprendidas en aquél, un importe de 250.000 euros durante el año inmediato anterior, salvo que la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas estableciera otra cifra a efectos de la aplicación del método de estimación objetiva para la determinación del rendimiento de las actividades a que se refiere el apartado anterior, en cuyo caso se estará a esta última.

b) Los sujetos pasivos que superen para la totalidad de las operaciones realizadas, distintas de las referidas en el párrafo a) anterior, durante el año inmediato anterior el importe establecido en dicho párrafo.

c) Los sujetos pasivos que hayan superado en el año inmediato anterior el importe de 150.000 euros anuales, excluido el Impuesto sobre el Valor Añadido, por las adquisiciones o importaciones de bienes y servicios para el conjunto de las actividades empresariales o profesionales del sujeto pasivo, excluidas las relativas a elementos del inmovilizado.

Cuando el año inmediato anterior se hubiese iniciado una actividad los importes citados en los párrafos anteriores se elevarán al año.

3\. La determinación del importe de operaciones a que se refieren los párrafos a) y b) del apartado 2 anterior se efectuará aplicando las siguientes reglas:

a) En el caso de operaciones realizadas en el desarrollo de actividades a las que hubiese resultado aplicable el régimen especial de la agricultura, ganadería y pesca y el régimen simplificado para el conjunto de las actividades agrícolas, forestales y ganaderas que se determinen por el Ministro de Hacienda y Administraciones Públicas, se computarán únicamente aquellas que deban anotarse en los libros registro a que se refieren el tercer párrafo del apartado 1 del artículo 40 y el apartado 1 del artículo 47, ambos de este Reglamento.

b) En el caso de operaciones realizadas en el desarrollo de actividades que hubiesen tributado por el régimen general del Impuesto o un régimen especial distinto de los mencionados en el párrafo a) anterior, éstas se computarán según lo dispuesto en el artículo 121 de la Ley del Impuesto. No obstante, no se computarán las operaciones de arrendamiento de bienes inmuebles cuya realización no suponga el desarrollo de una actividad económica de acuerdo con lo dispuesto en la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas.

4\. La renuncia al régimen especial de la agricultura, ganadería y pesca deberá efectuarse en la forma y plazos previstos por el artículo 33 de este reglamento. La renuncia a dicho régimen por las entidades en régimen de atribución de rentas en el Impuesto sobre la Renta de las Personas Físicas deberá formularse por todos los socios, herederos, comuneros o partícipes.

5\. **(Suprimido)**

<small>Se modifica la letra b) del apartado 2 por el art. 1.5 del Real Decreto 1512/2018, de 28 de diciembre. [Ref. BOE-A-2018-17995](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-17995)</small>

<small>Se modifican los apartados 2 y 3 y se suprime el 5 por el art. 1.9 del Real Decreto 1073/2014, de 19 de diciembre. [Ref. BOE-A-2014-13252](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-13252).</small>

<small>La modificación de los apartados 2 y 3 entra en vigor el 1 de enero de 2016, según establece la disposición final 3 del citado Real Decreto.</small>

<small>Se modifica por el art. 2.10 del Real Decreto 1496/2003, de 28 de noviembre. [Ref. BOE-A-2003-21845](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-21845)</small>

<small>Se modifica el apartado 1 por el art. 2.4 del Real Decreto 215/1999, de 5 de febrero. [Ref. BOE-A-1999-3252](https://www.boe.es/buscar/doc.php?id=BOE-A-1999-3252)</small>

<small>Se modifica por el art. 2.2 del Real Decreto 37/1998, de 16 de enero. [Ref. BOE-A-1998-1000](https://www.boe.es/buscar/doc.php?id=BOE-A-1998-1000)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 1998, según establece la disposición final única.</small>

###### Artículo 44. Concepto de explotación agrícola, forestal, ganadera o pesquera.

Se considerarán explotaciones agrícolas, forestales, ganaderas o pesqueras las que obtengan directamente productos naturales, vegetales o animales de sus cultivos, explotaciones o capturas y, en particular, las siguientes:

1\. Las que realicen actividades agrícolas en general, incluyendo el cultivo de plantas ornamentales, aromáticas o medicinales, flores, champiñones, especias, simientes o plantones, cualquiera que sea el lugar de obtención de los productos, aunque se trate de invernaderos o viveros.

2\. Las dedicadas a la silvicultura.

3\. La ganadería, incluida la avicultura, apicultura, cunicultura, sericultura y la cría de especies cinegéticas, siempre que esté vinculada a la explotación del suelo.

4\. Las explotaciones pesqueras en agua dulce.

5\. Los criaderos de moluscos, crustáceos y las piscifactorías.

###### Artículo 45. Actividades que no se considerarán procesos de transformación.

A efectos de lo previsto en el número 1.º del apartado uno del artículo 126 de la Ley del Impuesto, no se considerarán procesos de transformación:

a) Los actos de mera conservación de los bienes, tales como la pasteurización, refrigeración, congelación, secado, clasificación, limpieza, embalaje o acondicionamiento, descascarado, descortezado, astillado, troceado, desinfección o desinsectación.

b) La simple obtención de materias primas agropecuarias que no requieran el sacrificio del ganado.

Para la determinación de la naturaleza de las actividades de transformación no se tomará en consideración el número de productores o el carácter artesanal o tradicional de la mecánica operativa de la actividad.

<small>Se modifica el primer párrafo por el art. 1.10 del Real Decreto 1073/2014, de 19 de diciembre. [Ref. BOE-A-2014-13252](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-13252).</small>

###### Artículo 46. Servicios accesorios incluidos en el régimen especial.

A efectos de lo dispuesto en el artículo 127 de la Ley del Impuesto, tendrán la consideración de servicios de carácter accesorio, entre otros, los siguientes:

1\. Las labores de plantación, siembra, cultivo, recolección y transporte.

2\. El embalaje y acondicionamiento de los productos, incluido su secado, limpieza, descascarado, troceado, ensilado, almacenamiento y desinfección.

3\. La cría, guarda y engorde de animales.

4\. La asistencia técnica.

Lo dispuesto en este número no se extenderá a la prestación de servicios profesionales efectuada por ingenieros o técnicos agrícolas.

5\. El arrendamiento de los útiles, maquinaria e instalaciones normalmente utilizados para la realización de sus actividades agrícolas, forestales, ganaderas o pesqueras.

6\. La eliminación de plantas y animales dañinos y la fumigación de plantaciones y terrenos.

7\. La explotación de instalaciones de riego o drenaje.

8\. La tala, entresaca, astillado y descortezado de árboles, la limpieza de los bosques y demás servicios complementarios de la silvicultura de carácter análogo.

```catala
scope IvaAgricultureApplicability:
  definition acquisitions_and_imports_limit equals $150,000.00
  definition exclusion_causes equals
    (if leases_out_or_assigns_the_exploitation then [HoldingLeasedOutOrAssigned] else []) ++
    (if integrated_livestock_farming then [IntegratedLivestockFarming] else []) ++
    (if is_merchant_company then [MerchantCompany] else []) ++
    (if is_cooperative_or_agrarian_transformation_company then [CooperativeOrAgrarianTransformationCompany] else []) ++
    (if prior_year_operations_volume > regulation_operations_volume_limit then [OperationsVolumeExceeded] else []) ++
    (if prior_year_other_operations_volume > regulation_operations_volume_limit then [OtherOperationsVolumeExceeded] else []) ++
    (if prior_year_acquisitions_and_imports > acquisitions_and_imports_limit then [AcquisitionsAndImportsVolumeExceeded] else []) ++
    (if renounced_the_objective_estimate_regime then [ObjectiveEstimateRegimeRenounced] else []) ++
    (if renounced_the_simplified_regime then [SimplifiedRegimeRenounced] else [])
  definition excluded equals (number of exclusion_causes) > 0
  definition reentry_after_limits_not_exceeded equals
    previously_excluded_for_exceeding_volume_limits and volume_limits_exceeded_in_successive_years = false
      and renounced_the_agriculture_regime = false
  label agricultural_exploitation_and_eligibility_art_124
  definition applicable equals holds_an_agricultural_forestry_livestock_or_fishing_exploitation
  label objective_estimate_renunciation_exception_art_124_two_four
  exception agricultural_exploitation_and_eligibility_art_124
  definition applicable
  under condition renounced_the_objective_estimate_regime
  consequence equals false
  label simplified_regime_renunciation_exception_art_124_two_five
  exception objective_estimate_renunciation_exception_art_124_two_four
  definition applicable
  under condition renounced_the_simplified_regime
  consequence equals false
  label other_exclusion_causes_art_124_two
  exception simplified_regime_renunciation_exception_art_124_two_five
  definition applicable
  under condition excluded
  consequence equals false
  label agriculture_regime_renunciation_art_124_one
  exception other_exclusion_causes_art_124_two
  definition applicable
  under condition renounced_the_agriculture_regime
  consequence equals false

scope IvaAgricultureObjectiveScope:
  definition products_excluded_from_the_regime equals
    products_used_for_transformation_elaboration_or_manufacture
    or products_marketed_mixed_with_goods_acquired_from_third_parties
    or products_marketed_continuously_in_fixed_establishments_outside_the_exploitation
    or products_marketed_in_establishments_where_other_activities_are_performed
  definition activity_included_in_the_regime equals
    obtains_natural_products_directly_from_crops_exploitations_or_catches
    and match activity_class with pattern
      -- Absent: true
      -- Present content excluded_activity: false
  definition accessory_services_included equals
    services_are_accessory_to_the_exploitation
    and services_rendered_with_the_ordinary_means_of_the_exploitation
    and services_contribute_to_the_recipient_production
    and (decimal of prior_year_accessory_services_amount)
      <= (decimal of prior_year_main_operations_volume) * 20%
```
