> Using Iva_simplified_scope

# Tests de frontera — W4-IVR-01. Régimen simplificado: ámbito subjetivo, causas de exclusión y renuncia

El `scope` `IvaSimplifiedApplicability` compara tres importes legales con tres umbrales en `money` y
publica las causas de exclusión que concurren. No calcula ninguna magnitud compuesta, así que la
regla de redondeo único (ADR 003 §3.d) no se activa y no hay céntimos que arrastrar.

Fronteras probadas, con los tres literales de `AGENTS.md` §3:

- **$150,000.00**, que aparece dos veces en el texto y se prueba en sus dos usos: el volumen de
  ingresos del conjunto de las actividades no agrícolas (art. 122.dos.2.º, guion primero, y
  RIVA 36.1.b).a')) y el importe de las adquisiciones e importaciones (art. 122.dos.3.º y
  RIVA 36.1.f)). El precepto dice «supere» y «hayan superado», de modo que el importe exacto del
  umbral **no** excluye: `u-0.01` y `u` dejan la lista vacía y solo `u+0.01` excluye.
- **$250,000.00**, el volumen de ingresos del conjunto de las actividades agrícolas, forestales y
  ganaderas (art. 122.dos.2.º, guion segundo, y RIVA 36.1.b).b'), con la misma comparación estricta.
- **$0**, probado en `$0` y en `$0.01` en los tres importes a la vez.

Las dos clases de entrada del ticket se cubren así: `negative_money` con un volumen de ingresos y un
importe de adquisiciones negativos —que no superan ningún umbral y no generan causa de exclusión—, y
`empty_and_singleton_list` con la lista vacía de los casos sin causa y con la lista de un solo
elemento de cada causa aislada.

Los importes esperados están calculados a mano desde los arts. 122 LIVA y 34 a 36 RIVA, sin ejecutar
el módulo.

La causa de otras actividades (art. 122.dos.1.º y RIVA 36.1.e)) se prueba en sus dos lados y con el
reparto de excepciones que fija el ADR 038: el sujeto que realiza otras actividades no comprendidas en
el régimen y no acogidas a los regímenes especiales queda excluido; el que las realiza acogido al
régimen agrario o al recargo de equivalencia no lo queda, y esa salvedad la aplica el `scope` con
`other_activities_under_agriculture_or_retail_surcharge` —el llamador entrega `true` en las dos
entradas—; y el que solo realiza las actividades del párrafo segundo de RIVA 36.1.e), que en su
desarrollo solo efectúan operaciones exentas del art. 20 LIVA o arrendamientos que no son actividad
económica, no lo queda porque el llamador entrega `other_activities_outside_the_simplified_regime` ya
depurada de esa excepción, que no tiene campo propio. La salvedad agraria no se deja al llamador: si la
depurara él, un valor mal puesto en el campo sería indistinguible de una causa real.

## $0 y $0.01 en los tres importes

```catala
#[test]
declaration scope Test_W4IVR01_Tres_Importes_En_Cero:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Tres_Importes_En_Cero:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  # Con los tres importes a cero no se supera ninguno de los umbrales del art. 122.dos.
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR01_Tres_Importes_En_Un_Centimo:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Tres_Importes_En_Un_Centimo:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.01
  definition result.prior_year_income_from_agricultural_activities equals $0.01
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.01
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  # Un céntimo sigue muy por debajo de los tres umbrales del art. 122.dos.
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

## El umbral de $150,000.00 en el volumen de ingresos no agrícola

```catala
#[test]
declaration scope Test_W4IVR01_Ingresos_Generales_U_Menos:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Ingresos_Generales_U_Menos:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $149,999.99
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  # u-0.01: un céntimo por debajo de 150.000 euros anuales, luego no hay causa de exclusión.
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR01_Ingresos_Generales_U:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Ingresos_Generales_U:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $150,000.00
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  # u: el art. 122.dos.2.º excluye cuando el volumen «supere» el importe, así que el importe
  # exacto del umbral todavía no excluye.
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR01_Ingresos_Generales_U_Mas:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Ingresos_Generales_U_Mas:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $150,000.01
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  # u+0.01: un céntimo por encima de 150.000 euros anuales ya supera el umbral del guion
  # primero del art. 122.dos.2.º y RIVA 36.1.b).a').
  assertion result.exclusion_causes = [ GeneralActivitiesIncomeVolumeExceeded ]
  assertion result.applicable = false
```

## El umbral de $250,000.00 en el volumen de ingresos agrícola

```catala
#[test]
declaration scope Test_W4IVR01_Ingresos_Agricolas_U_Menos:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Ingresos_Agricolas_U_Menos:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $249,999.99
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  # u-0.01: un céntimo por debajo del umbral agrícola del art. 122.dos.2.º, guion segundo.
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR01_Ingresos_Agricolas_U:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Ingresos_Agricolas_U:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $250,000.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  # u: el importe exacto del umbral agrícola todavía no «supere» 250.000 euros anuales.
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR01_Ingresos_Agricolas_U_Mas:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Ingresos_Agricolas_U_Mas:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $250,000.01
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  # u+0.01: un céntimo por encima de 250.000 euros anuales supera el umbral agrícola de
  # RIVA 36.1.b).b').
  assertion result.exclusion_causes = [ AgriculturalActivitiesIncomeVolumeExceeded ]
  assertion result.applicable = false
```

## El umbral de $150,000.00 en las adquisiciones e importaciones

```catala
#[test]
declaration scope Test_W4IVR01_Adquisiciones_U_Menos:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Adquisiciones_U_Menos:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $149,999.99
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  # u-0.01: un céntimo por debajo de los 150.000 euros anuales del art. 122.dos.3.º.
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR01_Adquisiciones_U:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Adquisiciones_U:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $150,000.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  # u: el art. 122.dos.3.º excluye cuando las adquisiciones «hayan superado» el importe, así que
  # el importe exacto todavía no excluye.
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR01_Adquisiciones_U_Mas:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Adquisiciones_U_Mas:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $150,000.01
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  # u+0.01: un céntimo por encima de los 150.000 euros anuales de RIVA 36.1.f) ya excluye.
  assertion result.exclusion_causes = [ AcquisitionsAndImportsVolumeExceeded ]
  assertion result.applicable = false
```

## Clase de entrada `negative_money`

```catala
#[test]
declaration scope Test_W4IVR01_Importes_Negativos_Sin_Exclusion:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Importes_Negativos_Sin_Exclusion:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  # Un importe negativo no supera ningún umbral: las tres comparaciones del art. 122.dos son
  # estrictas y solo excluyen por encima del importe legal.
  definition result.prior_year_income_from_general_activities equals -$1,000.00
  definition result.prior_year_income_from_agricultural_activities equals -$2,000.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals -$3,000.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

## Causas de exclusión del artículo 122.dos y del artículo 36.1 RIVA, una a una

```catala
#[test]
declaration scope Test_W4IVR01_Otras_Actividades_Fuera_Del_Regimen:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Otras_Actividades_Fuera_Del_Regimen:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  # Art. 122.dos.1.º y RIVA 36.1.e): otras actividades económicas no comprendidas en el
  # régimen, sin acogerse a los regímenes especiales de la agricultura, ganadería y pesca ni al
  # recargo de equivalencia.
  definition result.other_activities_outside_the_simplified_regime equals true
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = [ OtherActivitiesOutsideTheSimplifiedRegime ]
  assertion result.applicable = false
```

```catala
#[test]
declaration scope Test_W4IVR01_Otras_Actividades_Acogidas_Al_Regimen_Especial:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Otras_Actividades_Acogidas_Al_Regimen_Especial:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  # Art. 122.dos.1.º: «salvo que por tales actividades estén acogidos a los regímenes especiales
  # de la agricultura, ganadería y pesca o del recargo de equivalencia». La salvedad desactiva la
  # causa de exclusión.
  definition result.other_activities_outside_the_simplified_regime equals true
  definition result.other_activities_under_agriculture_or_retail_surcharge equals true
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR01_Otras_Actividades_Solo_Exentas_Del_Art_20:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Otras_Actividades_Solo_Exentas_Del_Art_20:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  # RIVA 36.1.e), párrafo segundo: «No obstante, la realización por el sujeto pasivo de otras
  # actividades en cuyo desarrollo efectúe exclusivamente operaciones exentas del Impuesto por
  # aplicación del artículo 20 de su Ley reguladora o arrendamientos de bienes inmuebles cuya
  # realización no suponga el desarrollo de una actividad económica … no supondrá la exclusión del
  # régimen simplificado». La otra actividad del sujeto consiste solo en operaciones exentas del
  # art. 20 LIVA, supuesto que el párrafo exceptúa, así que el llamador entrega la entrada ya
  # depurada: no hay causa de exclusión y el régimen se aplica.
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR01_Estimacion_Objetiva_Renunciada_O_Excluida:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Estimacion_Objetiva_Renunciada_O_Excluida:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  # Art. 122.dos.4.º y RIVA 36.1.d): renuncia o exclusión del régimen de estimación objetiva del
  # IRPF por cualquiera de sus actividades.
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals true
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = [ ObjectiveEstimateRegimeRenouncedOrExcluded ]
  assertion result.applicable = false
```

```catala
#[test]
declaration scope Test_W4IVR01_Limites_Del_Ministro_Superados:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Limites_Del_Ministro_Superados:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  # RIVA 36.1.a): haber superado los límites que, para cada actividad, determine el Ministro.
  definition result.activity_limits_fixed_by_the_minister_exceeded equals true
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = [ ActivityLimitsFixedByTheMinisterExceeded ]
  assertion result.applicable = false
```

```catala
#[test]
declaration scope Test_W4IVR01_Ambito_Objetivo_Modificado:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Ambito_Objetivo_Modificado:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  # RIVA 36.1.c): modificación normativa del ámbito objetivo que deja la actividad fuera del
  # régimen simplificado.
  definition result.objective_scope_amended_by_regulation equals true
  assertion result.exclusion_causes = [ SimplifiedRegimeObjectiveScopeAmended ]
  assertion result.applicable = false
```

## Varias causas concurrentes: se publican todas, en el orden del texto

```catala
#[test]
declaration scope Test_W4IVR01_Dos_Causas_Concurrentes:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Dos_Causas_Concurrentes:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $150,000.01
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals true
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  # Art. 122.dos: excluyen quienes estén «en los que concurra cualquiera de las siguientes
  # circunstancias»; la lista las publica todas, en el orden de los números del apartado dos.
  assertion result.exclusion_causes = [
    OtherActivitiesOutsideTheSimplifiedRegime;
    GeneralActivitiesIncomeVolumeExceeded
  ]
  assertion result.applicable = false
```

```catala
#[test]
declaration scope Test_W4IVR01_Cuatro_Causas_Concurrentes:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Cuatro_Causas_Concurrentes:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals true
  definition result.prior_year_income_from_general_activities equals $150,001.00
  definition result.prior_year_income_from_agricultural_activities equals $250,001.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $150,001.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals true
  # Los tres importes superan su umbral y concurren las dos causas reglamentarias: la lista las
  # publica en el orden del art. 122.dos y del art. 36.1 RIVA.
  assertion result.exclusion_causes = [
    GeneralActivitiesIncomeVolumeExceeded;
    AgriculturalActivitiesIncomeVolumeExceeded;
    AcquisitionsAndImportsVolumeExceeded;
    ActivityLimitsFixedByTheMinisterExceeded;
    SimplifiedRegimeObjectiveScopeAmended
  ]
  assertion result.applicable = false
```

## La renuncia de los artículos 122.tres y 35 RIVA

```catala
#[test]
declaration scope Test_W4IVR01_Renuncia_Sin_Causa_De_Exclusion:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Renuncia_Sin_Causa_De_Exclusion:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  # Art. 122.uno: el régimen se aplica «salvo que renuncien a él en los términos que
  # reglamentariamente se establezcan»; art. 122.tres y RIVA 35. La renuncia no es una causa de
  # exclusión: deja la lista vacía y solo apaga la aplicación del régimen.
  definition result.renounced_the_simplified_regime equals true
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = false
```

## Requisitos subjetivos del artículo 122.uno y del artículo 34 RIVA

```catala
#[test]
declaration scope Test_W4IVR01_No_Es_Persona_Fisica_Ni_Entidad_De_Atribucion:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_No_Es_Persona_Fisica_Ni_Entidad_De_Atribucion:
  # RIVA 34.1.º: solo tributan por el régimen las personas físicas y las entidades en régimen de
  # atribución de rentas en el IRPF.
  definition result.is_individual_or_income_attribution_entity equals false
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = false
```

```catala
#[test]
declaration scope Test_W4IVR01_Entidad_Con_Socio_No_Persona_Fisica:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Entidad_Con_Socio_No_Persona_Fisica:
  definition result.is_individual_or_income_attribution_entity equals true
  # RIVA 34.1.º: en las entidades en régimen de atribución de rentas, «todos sus socios,
  # herederos, comuneros o partícipes sean personas físicas».
  definition result.all_members_are_individuals equals false
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = false
```

```catala
#[test]
declaration scope Test_W4IVR01_Actividad_No_Descrita_Por_La_Orden:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Actividad_No_Descrita_Por_La_Orden:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  # RIVA 34.2.º: la actividad tiene que estar descrita en el art. 37 RIVA y dentro de los límites
  # que fije el Ministro. Sin ese requisito no se entra en el régimen, pero tampoco hay causa de
  # exclusión que publicar.
  definition result.carries_out_activities_listed_by_the_ministerial_order equals false
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0
  definition result.prior_year_income_from_agricultural_activities equals $0
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = false
```

```catala
#[test]
declaration scope Test_W4IVR01_Caso_Base_Sin_Ninguna_Causa:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Caso_Base_Sin_Ninguna_Causa:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $100,000.00
  definition result.prior_year_income_from_agricultural_activities equals $200,000.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $120,000.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  # Persona física con las tres magnitudes por debajo de sus umbrales: el régimen se aplica y no
  # hay ninguna causa de exclusión que publicar.
  assertion (number of result.exclusion_causes) = 0
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

La salvedad agraria no es una causa por sí misma (ADR 038): un sujeto sin otras actividades no
comprendidas en el régimen —`other_activities_outside_the_simplified_regime` a `false`— y con la
salvedad de los regímenes especiales de la agricultura, ganadería y pesca o del recargo de
equivalencia a `true` no queda excluido. El «salvo que» del art. 122.dos.1.º solo desactiva la causa
cuando concurre, y aquí no concurre, de modo que el campo de la salvedad no puede leerse como una
causa de exclusión.

```catala
#[test]
declaration scope Test_W4IVR01_Otras_Actividades_Salvedad_Agraria_No_Es_Causa:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_W4IVR01_Otras_Actividades_Salvedad_Agraria_No_Es_Causa:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $100,000.00
  definition result.prior_year_income_from_agricultural_activities equals $200,000.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $120,000.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals true
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```
