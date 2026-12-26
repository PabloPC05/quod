> Using Bizkaia_residence

# Oracle ciego — W2-BI-01 (arts. 2 y 3 de la NF 13/2013)

Los resultados se deducen de la spec congelada de `docs/wave2_backlog/bizkaia.json` y del texto fijado de `sources/ccaa/2026/bizkaia/NF-13-2013.md`. Cada caso aísla la regla aplicada; los valores no se han obtenido ejecutando la implementación.

## Umbral de 183 días (art. 3.2)

Se fuerza la ruta especial: sin presencia relevante en el País Vasco para la regla 1.ª, sin bases que den la regla 2.ª y sin residencia declarada en Bizkaia. El precepto incluye 183 días («no permanezcan ... más de 183»), por lo que 183 cumple y 184 no.
```catala
#[test]
declaration scope Test_W2BI01_Bizkaia_DiasEnEspana_1:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_W2BI01_Bizkaia_DiasEnEspana_1:
  definition result.days_in_basque_country equals 0
  definition result.days_in_bizkaia equals 0
  definition result.days_in_alava equals 0
  definition result.days_in_gipuzkoa equals 0
  definition result.days_in_spain equals 0
  definition result.core_of_interests_in_bizkaia equals true
  definition result.share_of_tax_base_in_bizkaia equals 0.0
  definition result.share_of_tax_base_in_alava equals 0.0
  definition result.share_of_tax_base_in_gipuzkoa equals 0.0
  definition result.last_declared_residence_in_bizkaia equals false
  assertion result.has_habitual_residence_in_bizkaia = true
```
```catala
#[test]
declaration scope Test_W2BI01_Bizkaia_DiasEnEspana_2:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_W2BI01_Bizkaia_DiasEnEspana_2:
  definition result.days_in_basque_country equals 0
  definition result.days_in_bizkaia equals 0
  definition result.days_in_alava equals 0
  definition result.days_in_gipuzkoa equals 0
  definition result.days_in_spain equals 182
  definition result.core_of_interests_in_bizkaia equals true
  definition result.share_of_tax_base_in_bizkaia equals 0.0
  definition result.share_of_tax_base_in_alava equals 0.0
  definition result.share_of_tax_base_in_gipuzkoa equals 0.0
  definition result.last_declared_residence_in_bizkaia equals false
  assertion result.has_habitual_residence_in_bizkaia = true
```
```catala
#[test]
declaration scope Test_W2BI01_Bizkaia_DiasEnEspana_3:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_W2BI01_Bizkaia_DiasEnEspana_3:
  definition result.days_in_basque_country equals 0
  definition result.days_in_bizkaia equals 0
  definition result.days_in_alava equals 0
  definition result.days_in_gipuzkoa equals 0
  definition result.days_in_spain equals 183
  definition result.core_of_interests_in_bizkaia equals true
  definition result.share_of_tax_base_in_bizkaia equals 0.0
  definition result.share_of_tax_base_in_alava equals 0.0
  definition result.share_of_tax_base_in_gipuzkoa equals 0.0
  definition result.last_declared_residence_in_bizkaia equals false
  assertion result.has_habitual_residence_in_bizkaia = true
```
```catala
#[test]
declaration scope Test_W2BI01_Bizkaia_DiasEnEspana_4:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_W2BI01_Bizkaia_DiasEnEspana_4:
  definition result.days_in_basque_country equals 0
  definition result.days_in_bizkaia equals 0
  definition result.days_in_alava equals 0
  definition result.days_in_gipuzkoa equals 0
  definition result.days_in_spain equals 184
  definition result.core_of_interests_in_bizkaia equals true
  definition result.share_of_tax_base_in_bizkaia equals 0.0
  definition result.share_of_tax_base_in_alava equals 0.0
  definition result.share_of_tax_base_in_gipuzkoa equals 0.0
  definition result.last_declared_residence_in_bizkaia equals false
  assertion result.has_habitual_residence_in_bizkaia = false
```
## Umbral del 50 % (art. 3.1, regla 2.ª)

Las otras reglas quedan descartadas. Bizkaia se compara con cada territorio histórico, y «mayor parte» requiere superar la mitad de la base del País Vasco; exactamente el 50 % no basta.
```catala
#[test]
declaration scope Test_W2BI01_Bizkaia_PorcentajeBase_1:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_W2BI01_Bizkaia_PorcentajeBase_1:
  definition result.days_in_basque_country equals 0
  definition result.days_in_bizkaia equals 0
  definition result.days_in_alava equals 0
  definition result.days_in_gipuzkoa equals 0
  definition result.days_in_spain equals 184
  definition result.core_of_interests_in_bizkaia equals false
  definition result.share_of_tax_base_in_bizkaia equals 0.0%
  definition result.share_of_tax_base_in_alava equals 50%
  definition result.share_of_tax_base_in_gipuzkoa equals 50%
  definition result.last_declared_residence_in_bizkaia equals false
  assertion result.has_habitual_residence_in_bizkaia = false
```
```catala
#[test]
declaration scope Test_W2BI01_Bizkaia_PorcentajeBase_2:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_W2BI01_Bizkaia_PorcentajeBase_2:
  definition result.days_in_basque_country equals 0
  definition result.days_in_bizkaia equals 0
  definition result.days_in_alava equals 0
  definition result.days_in_gipuzkoa equals 0
  definition result.days_in_spain equals 184
  definition result.core_of_interests_in_bizkaia equals false
  definition result.share_of_tax_base_in_bizkaia equals 49.99%
  definition result.share_of_tax_base_in_alava equals 25.005%
  definition result.share_of_tax_base_in_gipuzkoa equals 25.005%
  definition result.last_declared_residence_in_bizkaia equals false
  assertion result.has_habitual_residence_in_bizkaia = true
```
```catala
#[test]
declaration scope Test_W2BI01_Bizkaia_PorcentajeBase_3:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_W2BI01_Bizkaia_PorcentajeBase_3:
  definition result.days_in_basque_country equals 0
  definition result.days_in_bizkaia equals 0
  definition result.days_in_alava equals 0
  definition result.days_in_gipuzkoa equals 0
  definition result.days_in_spain equals 184
  definition result.core_of_interests_in_bizkaia equals false
  definition result.share_of_tax_base_in_bizkaia equals 50%
  definition result.share_of_tax_base_in_alava equals 25%
  definition result.share_of_tax_base_in_gipuzkoa equals 25%
  definition result.last_declared_residence_in_bizkaia equals false
  assertion result.has_habitual_residence_in_bizkaia = true
```
```catala
#[test]
declaration scope Test_W2BI01_Bizkaia_PorcentajeBase_4:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_W2BI01_Bizkaia_PorcentajeBase_4:
  definition result.days_in_basque_country equals 0
  definition result.days_in_bizkaia equals 0
  definition result.days_in_alava equals 0
  definition result.days_in_gipuzkoa equals 0
  definition result.days_in_spain equals 184
  definition result.core_of_interests_in_bizkaia equals false
  definition result.share_of_tax_base_in_bizkaia equals 50.01%
  definition result.share_of_tax_base_in_alava equals 24.995%
  definition result.share_of_tax_base_in_gipuzkoa equals 24.995%
  definition result.last_declared_residence_in_bizkaia equals false
  assertion result.has_habitual_residence_in_bizkaia = true
```
