> Using Iva_simplified_scope

# Tests (Oracle) — W4-IVR-01 Régimen simplificado: ámbito subjetivo, causas de exclusión y renuncia
(art. 122 LIVA; arts. 34, 35 y 36 RIVA)

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §5.2). Fuentes:

1. LIVA: `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (BOE-A-1992-28740, commit
   `0867881142a53c353d9a33b19995bfa3eec1d349`), art. 122 (líneas 4863-4865, 4867-4907 y 4909).
2. RIVA: `sources/liva_37_1992/2026/BOE-A-1992-28925.md` (BOE-A-1992-28925, commit
   `4e90a689cede4a4fd9acced448678cc731698503`), arts. 34 (1752-1764), 35 (1766-1776) y 36
   (1778-1852).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`e73fb73d858dc6660a1682df6b1bf5fec0353e648cb8b968d1721f56249ab59a`. El único *scope* del ticket es
`IvaSimplifiedApplicability` —doce entradas, cuatro internas y dos salidas (`exclusion_causes` y
`applicable`)— y todos los escenarios de este fichero se declaran con el prefijo
`Test_Oracle_Iva_Simplified_Scope_`, que es el prefijo de este ticket y de ningún otro.

## 0. Contrato de lectura del art. 122 y reglas de contraste

Los escenarios que no dicen otra cosa parten siempre de la misma situación base: el empresario o
profesional que sí puede tributar por el régimen simplificado.

| Entrada | Valor base | Precepto |
| :--- | :--- | :--- |
| `is_individual_or_income_attribution_entity` | `true` | art. 122.uno; RIVA 34.1.º |
| `all_members_are_individuals` | `true` | RIVA 34.1.º, párrafo primero |
| `carries_out_activities_listed_by_the_ministerial_order` | `true` | RIVA 34.2.º y 37 |
| `activity_limits_fixed_by_the_minister_exceeded` | `false` | RIVA 36.1.a) |
| `prior_year_income_from_general_activities` | `$0.00` | art. 122.dos.2.º, guion 1.º |
| `prior_year_income_from_agricultural_activities` | `$0.00` | art. 122.dos.2.º, guion 2.º |
| `prior_year_acquisitions_and_imports_excluding_fixed_assets` | `$0.00` | art. 122.dos.3.º |
| `other_activities_outside_the_simplified_regime` | `false` | art. 122.dos.1.º |
| `other_activities_under_agriculture_or_retail_surcharge` | `false` | art. 122.dos.1.º, excepción |
| `renounced_or_excluded_from_the_objective_estimate_regime` | `false` | art. 122.dos.4.º |
| `renounced_the_simplified_regime` | `false` | art. 122.uno y tres; RIVA 35 |
| `objective_scope_amended_by_regulation` | `false` | RIVA 36.1.c) |

La situación base espera `exclusion_causes = []` y `applicable = true`.

### 0.1 Los tres umbrales en dinero y la clase «supere»

| Magnitud | Precepto | Umbral | Condición literal del BOE |
| :--- | :--- | ---: | :--- |
| Ingresos del año anterior, conjunto de actividades **no** agrícolas | art. 122.dos.2.º, guion 1.º; RIVA 36.1.b).a') | $150,000.00 | «**supere** cualquiera de los siguientes importes» |
| Ingresos del año anterior, conjunto de actividades agrícolas, forestales y ganaderas | art. 122.dos.2.º, guion 2.º; RIVA 36.1.b).b') | $250,000.00 | «**supere** cualquiera de los siguientes importes» |
| Adquisiciones e importaciones, sin inmovilizado ni IVA | art. 122.dos.3.º; RIVA 36.1.f) | $150,000.00 | «**hayan superado** … el importe de 150.000 euros anuales» |

Los tres verbos son de superación estricta, no de alcance: en el importe exacto del umbral no hay
causa de exclusión y el límite se queda del lado de la situación no excluida, que es la misma
lectura que el ADR 003 §1.2 hace para los tramos de una escala. Por eso cada umbral se prueba en
`u - $0.01` (no supera), en `u` (no supera) y en `u + $0.01` (supera): la diferencia entre `u` y
`u + $0.01` es todo el contraste de la frontera.

La redacción anterior de estos importes —450.000, 300.000 y 300.000 euros— figura en las notas
«Redacción anterior» del texto fijado y **no** se prueba: la Ley 28/2014 los sustituyó con efectos
desde el 1 de enero de 2016 y el texto vigente es el de 150.000 / 250.000 / 150.000 euros.

### 0.2 El único umbral en años: el período mínimo de la renuncia

`renunciation_minimum_years` es una constante interna del precepto —art. 122.tres: «tendrá efecto
para un período mínimo de **tres años**»; el RIVA 35 remite a la forma y plazos del art. 33— y su
valor esperado es exactamente `3`. Al ser interna no se puede fijar ni leer desde un escenario de
test: se contrasta aquí y en la auditoría, y su efecto observable lo recoge §4
(`renounced_the_simplified_regime` a `true` deja `applicable` en `false` sin añadir ninguna causa de
exclusión). Este ticket no tiene escala de impuesto ni porcentajes, así que no hay columna «cuota
íntegra» que cerrar contra el cuadro del BOE.

### 0.3 Convenciones de modelado que valen para todos los escenarios

- **La renuncia no es una causa de exclusión.** La enumeración `IvaSimplifiedExclusionCause` tiene
  siete constructores y ninguno recoge la renuncia; el art. 122.uno la trata como opción del sujeto
  («salvo que renuncien a él») y el art. 122.tres le fija su período mínimo. Un escenario con
  renuncia espera `exclusion_causes = []` y `applicable = false` (§4), no una causa más.
- **`all_members_are_individuals` es condición de la entidad en régimen de atribución de rentas.**
  El RIVA 34.1.º exige, para las entidades, «que todos sus socios, herederos, comuneros o
  partícipes sean personas físicas»; para una persona física el requisito se cumple sin más y el
  llamador entrega `true`. La entrada no distingue persona física de entidad, de modo que la única
  lectura modelable es la conjunción de las dos condiciones subjetivas (§1.1).
- **`other_activities_outside_the_simplified_regime` es el hecho ya depurado de las excepciones del
  art. 122.dos.1.º**, salvo la del régimen agrario y del recargo de equivalencia, que tiene entrada
  propia (`other_activities_under_agriculture_or_retail_surcharge`) porque el texto la hace prevaler
  de forma expresa sobre la exclusión (§3.1).
- **Los tres importes llegan ya elevados al año y ya depurados.** El art. 122.dos.2.º, párrafo
  último, excluye del volumen de ingresos las subvenciones corrientes o de capital, las
  indemnizaciones, el IVA y el recargo de equivalencia; el art. 122.dos.3.º excluye el inmovilizado
  y el IVA; el RIVA 36.1.b).b') limita el volumen agrícola a las operaciones anotables en los libros
  registro de los arts. 40.1, párrafo tercero, y 47.1 RIVA. La elevación al año del contribuyente que
  inició la actividad el año anterior es dato del llamador (ADR 015), no un cálculo del *scope*.
- **Los importes son `money` y no llevan porcentaje.** El *scope* solo compara y clasifica, así que
  la regla de redondeo único del ADR 003 §3.d no se activa y ningún valor esperado de este fichero
  depende de un redondeo.

## 1. Ámbito subjetivo: la regla general del art. 122.uno y el art. 34 RIVA

El art. 122.uno hace del régimen simplificado la regla de las personas físicas y de las entidades en
régimen de atribución de rentas en el IRPF «que desarrollen las actividades y reúnan los requisitos
previstos en las normas que lo regulen». El RIVA 34 desdobla esos requisitos en dos: la condición
subjetiva —persona física, o entidad cuyos socios, herederos, comuneros o partícipes sean todos
personas físicas— y la condición objetiva —realizar alguna de las actividades del art. 37 RIVA
dentro de los límites del Ministro—. Ninguno de los tres escenarios de esta sección tiene causa de
exclusión que declarar: la inaplicación viene del propio ámbito y no del art. 122.dos, y por eso los
tres esperan `exclusion_causes = []` con `applicable = false`.

Sociedad mercantil que no es entidad en régimen de atribución de rentas
(`is_individual_or_income_attribution_entity` a `false`): ni el art. 122.uno ni el RIVA 34.1.º la
alcanzan, porque ambos exigen ser persona física o entidad en régimen de atribución de rentas en el
IRPF. `applicable = false`, sin causa de exclusión.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_subjective_not_individual_nor_attribution_entity:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_subjective_not_individual_nor_attribution_entity:
  definition result.is_individual_or_income_attribution_entity equals false
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = false
```

Entidad en régimen de atribución de rentas con un socio que es persona jurídica
(`all_members_are_individuals` a `false`): el RIVA 34.1.º solo la admite «siempre que, en este
último caso, todos sus socios, herederos, comuneros o partícipes sean personas físicas», y su
párrafo segundo aclara que la aplicación se decide «con independencia de las circunstancias que
concurran individualmente en las personas que las integren», es decir, que el requisito es de la
entidad y no se salva porque uno de sus miembros sea persona física. `applicable = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_subjective_members_not_individuals:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_subjective_members_not_individuals:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals false
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = false
```

Persona física que no realiza ninguna de las actividades del art. 37 RIVA descritas por la
Orden ministerial (`carries_out_activities_listed_by_the_ministerial_order` a `false`): el art.
122.uno exige «desarrollen las actividades … previstas en las normas que lo regulen» y el RIVA
34.2.º pide «que realicen cualesquiera de las actividades económicas descritas en el artículo 37 de
este Reglamento». `applicable = false`, sin causa de exclusión.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_subjective_activity_not_listed_by_the_order:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_subjective_activity_not_listed_by_the_order:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals false
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = false
```

## 2. Fronteras de los umbrales en dinero

### 2.1 Ingresos de las actividades no agrícolas — umbral $150,000.00

Art. 122.dos.2.º, guion primero: «Para el conjunto de sus actividades empresariales o profesionales,
excepto las agrícolas, forestales y ganaderas, 150.000 euros anuales»; el RIVA 36.1.b).a') repite el
importe. Como el verbo es «supere», solo el céntimo por encima del umbral excluye.

| `prior_year_income_from_general_activities` | `exclusion_causes` | `applicable` |
| ---: | :--- | :--- |
| `$149,999.99` | `[]` | `true` |
| `$150,000.00` | `[]` | `true` |
| `$150,000.01` | `[GeneralActivitiesIncomeVolumeExceeded]` | `false` |

`$149,999.99` está por debajo de los 150.000 euros: no supera el umbral y no hay causa. Es la
situación base con un céntimo de menos en el único importe relevante.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_general_income_149999_99:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_general_income_149999_99:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $149,999.99
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

`$150,000.00` **iguala** el umbral sin superarlo: «supere … 150.000 euros anuales» deja fuera del
supuesto al que se queda exactamente en el límite. Sin causa y el régimen sigue siendo aplicable.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_general_income_150000_00:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_general_income_150000_00:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $150,000.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

`$150,000.01` supera el umbral en un céntimo: concurre la circunstancia del art. 122.dos.2.º,
guion primero, que el RIVA 36.1.b).a') recoge como causa de exclusión. La lista lleva su único
elemento y `applicable` cae a `false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_general_income_150000_01:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_general_income_150000_01:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $150,000.01
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = [GeneralActivitiesIncomeVolumeExceeded]
  assertion result.applicable = false
```

### 2.2 Ingresos de las actividades agrícolas, forestales y ganaderas — umbral $250,000.00

Art. 122.dos.2.º, guion segundo: «Para el conjunto de las actividades agrícolas, forestales y
ganaderas que se determinen por el Ministro de Hacienda y Administraciones Públicas, 250.000 euros
anuales»; el RIVA 36.1.b).b') repite el importe y limita el cómputo a las operaciones anotables en
los libros registro de los arts. 40.1, párrafo tercero, y 47.1 RIVA.

| `prior_year_income_from_agricultural_activities` | `exclusion_causes` | `applicable` |
| ---: | :--- | :--- |
| `$249,999.99` | `[]` | `true` |
| `$250,000.00` | `[]` | `true` |
| `$250,000.01` | `[AgriculturalActivitiesIncomeVolumeExceeded]` | `false` |

`$249,999.99` no supera los 250.000 euros del guion segundo y no hay causa. Los ingresos
generales siguen a cero, así que el umbral que se está probando es el agrícola.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_agricultural_income_249999_99:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_agricultural_income_249999_99:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $249,999.99
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

`$250,000.00` está en el límite exacto: no lo supera y no hay causa. Este punto distingue el
umbral agrícola del general —250.000 frente a 150.000 euros— con el mismo verbo «supere».

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_agricultural_income_250000_00:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_agricultural_income_250000_00:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $250,000.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

`$250,000.01` supera el umbral agrícola: causa `AgriculturalActivitiesIncomeVolumeExceeded` y
`applicable = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_agricultural_income_250000_01:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_agricultural_income_250000_01:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $250,000.01
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = [AgriculturalActivitiesIncomeVolumeExceeded]
  assertion result.applicable = false
```

### 2.3 Adquisiciones e importaciones — umbral $150,000.00

Art. 122.dos.3.º: «cuyas adquisiciones e importaciones de bienes y servicios para el conjunto de sus
actividades empresariales o profesionales, excluidas las relativas a elementos del inmovilizado,
hayan superado en el año inmediato anterior el importe de 150.000 euros anuales, excluido el Impuesto
sobre el Valor Añadido»; el RIVA 36.1.f) lo reproduce. Tiene el mismo importe que el umbral de
ingresos, pero grava el gasto y no la cifra de negocio: se prueba por separado para que el modelo no
lo confunda con el del art. 122.dos.2.º.

| `prior_year_acquisitions_and_imports_excluding_fixed_assets` | `exclusion_causes` | `applicable` |
| ---: | :--- | :--- |
| `$149,999.99` | `[]` | `true` |
| `$150,000.00` | `[]` | `true` |
| `$150,000.01` | `[AcquisitionsAndImportsVolumeExceeded]` | `false` |

`$149,999.99` de adquisiciones e importaciones del año anterior, ya sin inmovilizado y sin IVA: no
supera los 150.000 euros del art. 122.dos.3.º.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_acquisitions_149999_99:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_acquisitions_149999_99:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $149,999.99
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

`$150,000.00` es el límite exacto y el art. 122.dos.3.º pide haberlo «superado»: no hay causa.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_acquisitions_150000_00:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_acquisitions_150000_00:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $150,000.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

`$150,000.01` supera el umbral de adquisiciones: causa `AcquisitionsAndImportsVolumeExceeded` y
`applicable = false`. Los dos ingresos siguen a cero, así que la causa probada es la del art.
122.dos.3.º y no la del 2.º

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_acquisitions_150000_01:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_acquisitions_150000_01:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $150,000.01
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = [AcquisitionsAndImportsVolumeExceeded]
  assertion result.applicable = false
```

### 2.4 Suelo: los tres importes a `$0.00` y a `$0.01`

Ningún precepto del art. 122 resta un suelo a estos importes: los tres umbrales son topes de
superación, no bases sobre las que deducir. Lo que hay que fijar es el extremo inferior del recorrido
de cada importe —`$0.00` y el primer céntimo—, que debe quedar holgadamente del lado no excluido.

Los tres importes a `$0.00`: ninguna superación, ninguna causa, `applicable = true`. Es la
situación base y el extremo inferior del recorrido de los tres umbrales.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_zero_amounts_exact:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_zero_amounts_exact:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

Los tres importes a `$0.01`: un céntimo de ingresos generales, otro de ingresos agrícolas y otro
de adquisiciones. Ninguno supera su umbral (`0,01` frente a `150.000` y `250.000`), de modo que la
lista sigue vacía y el régimen es aplicable. Fija que el modelo no confunde «hay importe» con «hay
superación».

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_zero_amounts_first_cent:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_zero_amounts_first_cent:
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
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

### 2.5 Importes negativos

Los tres importes son datos del llamador y pueden llegar negativos: un volumen de ingresos con
devoluciones o un saldo de adquisiciones corregido. Un importe negativo no supera ningún tope
positivo, así que la comparación del texto legal tiene que ser una desigualdad y no un valor
absoluto.

`-$1,234.56` de ingresos generales, `-$9,999.99` de ingresos agrícolas y `-$0.01` de
adquisiciones: los tres son menores que su umbral respectivo, no concurre ninguna causa del art.
122.dos y `applicable = true`. Un modelo que comparase el valor absoluto del importe excluiría
indebidamente a este sujeto.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_negative_amounts:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_negative_amounts:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals -$1,234.56
  definition result.prior_year_income_from_agricultural_activities equals -$9,999.99
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals -$0.01
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

## 3. Las causas de exclusión, una a una

### 3.1 Art. 122.dos.1.º: otras actividades y su excepción

«Quedarán excluidos … 1.º Los empresarios o profesionales que realicen otras actividades económicas
no comprendidas en el régimen simplificado, **salvo que por tales actividades estén acogidos a los
regímenes especiales de la agricultura, ganadería y pesca o del recargo de equivalencia**». La
excepción es del precepto y prevalece sobre la exclusión: cuando concurre, la causa no llega a nacer.
Es la cadena de excepciones del `AGENTS.md` §1.2 —`label`/`exception` encadenadas—, no una negación
de la regla general. El segundo inciso del mismo número —«No obstante, no supondrá la exclusión … la
realización de otras actividades que se determinen reglamentariamente»— se resuelve en la entrada
`other_activities_outside_the_simplified_regime`, que el llamador entrega ya depurada de las
actividades que el reglamento exceptúa.

Otras actividades no comprendidas en el régimen simplificado (`true`) que **no** están acogidas
al régimen agrario ni al recargo de equivalencia (`false`): concurre la causa
`OtherActivitiesOutsideTheSimplifiedRegime` y `applicable = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_other_activities_without_exception:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_other_activities_without_exception:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals true
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = [OtherActivitiesOutsideTheSimplifiedRegime]
  assertion result.applicable = false
```

Las mismas otras actividades, pero acogidas al régimen especial de la agricultura, ganadería y
pesca o al del recargo de equivalencia (`other_activities_under_agriculture_or_retail_surcharge` a
`true`): el «salvo» del art. 122.dos.1.º hace que la exclusión no se produzca. La lista queda vacía
y `applicable = true`, con las dos entradas de actividades activas a la vez.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_other_activities_with_agriculture_or_surcharge_exception:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_other_activities_with_agriculture_or_surcharge_exception:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals true
  definition result.other_activities_under_agriculture_or_retail_surcharge equals true
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

### 3.2 Art. 122.dos.4.º: renuncia o exclusión del régimen de estimación objetiva

«4.º Los empresarios o profesionales que renuncien o hubiesen quedado excluidos de la aplicación del
régimen de estimación objetiva del Impuesto sobre la Renta de las Personas Físicas por cualquiera de
sus actividades». El RIVA 36.1.d) lo repite y el 36.2 añade que surte efectos «en el mismo año en que
se produzca la exclusión»: es la única causa cuyos efectos no se difieren al año siguiente, y por eso
el hecho que entrega el llamador ya la refiere al ejercicio que se juzga.

`renounced_or_excluded_from_the_objective_estimate_regime` a `true`: causa
`ObjectiveEstimateRegimeRenouncedOrExcluded` y `applicable = false`, con los tres importes a cero.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_objective_estimate_renounced_or_excluded:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_objective_estimate_renounced_or_excluded:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals true
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = [ObjectiveEstimateRegimeRenouncedOrExcluded]
  assertion result.applicable = false
```

### 3.3 RIVA 36.1.a): límites por actividad fijados por el Ministro

«a) Haber superado los límites que, para cada actividad, determine el Ministro de Hacienda». La Orden
ministerial anual no está en `sources/`, así que el hecho —haber superado o no esos límites— llega
como entrada del llamador. Su efecto, según el mismo párrafo, es el del año inmediato posterior a
aquel en que se produce la circunstancia, salvo el inicio de actividad, en que la exclusión surte
efectos desde el comienzo de aquella.

`activity_limits_fixed_by_the_minister_exceeded` a `true`: causa
`ActivityLimitsFixedByTheMinisterExceeded` y `applicable = false`, sin tocar los tres importes.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_minister_activity_limits_exceeded:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_minister_activity_limits_exceeded:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals true
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = [ActivityLimitsFixedByTheMinisterExceeded]
  assertion result.applicable = false
```

### 3.4 RIVA 36.1.c): modificación normativa del ámbito objetivo

«c) Modificación normativa del ámbito objetivo de aplicación del régimen simplificado que determine
la no aplicación de dicho régimen a las actividades empresariales realizadas por el sujeto pasivo»,
con efectos «a partir del momento que fije la correspondiente norma de modificación de dicho ámbito
objetivo». Es un hecho normativo, no un importe, y llega como entrada del llamador.

`objective_scope_amended_by_regulation` a `true`: causa `SimplifiedRegimeObjectiveScopeAmended` y
`applicable = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_objective_scope_amended:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_objective_scope_amended:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals true
  assertion result.exclusion_causes = [SimplifiedRegimeObjectiveScopeAmended]
  assertion result.applicable = false
```

## 4. La renuncia: art. 122.uno y tres, y art. 35 RIVA

El art. 122.uno concede el régimen «salvo que renuncien a él en los términos que reglamentariamente
se establezcan» y el art. 122.tres añade que «la renuncia … tendrá efecto para un período mínimo de
tres años». El RIVA 35 precisa que, en las entidades en régimen de atribución, «deberá formularse por
todos los socios, herederos, comuneros o partícipes»; ese acuerdo es el hecho que el llamador resume
en `renounced_the_simplified_regime`, igual que el RIVA 34.1.º resume en `all_members_are_individuals`
la composición del colectivo. La renuncia es una opción del sujeto y no una circunstancia de
exclusión del art. 122.dos: por eso apaga `applicable` sin añadir ninguna causa a la lista.

Renuncia al régimen simplificado (`renounced_the_simplified_regime` a `true`) con los tres
importes a cero y ninguna otra circunstancia: `applicable = false` y `exclusion_causes = []`. Si el
módulo devolviese aquí una causa de exclusión, estaría confundiendo los arts. 122.uno y tres con el
122.dos.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_renunciation_alone:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_renunciation_alone:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $0.00
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals true
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = false
```

Renuncia a la vez que se supera el umbral de ingresos generales (`$150,000.01`): la lista lleva
solo `GeneralActivitiesIncomeVolumeExceeded` —la causa del art. 122.dos.2.º— y no una segunda
entrada por la renuncia, y `applicable = false` por las dos vías a la vez.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_renunciation_with_exclusion_cause:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_renunciation_with_exclusion_cause:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $150,000.01
  definition result.prior_year_income_from_agricultural_activities equals $0.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $0.00
  definition result.other_activities_outside_the_simplified_regime equals false
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals true
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = [GeneralActivitiesIncomeVolumeExceeded]
  assertion result.applicable = false
```

## 5. Varias causas a la vez: contenido y orden de la lista

El texto legal no ordena las causas: las numera —art. 122.dos.1.º a 4.º— y el RIVA 36.1 añade las
letras a) a f). El orden natural de la lista de salida es el de la enumeración congelada
—`OtherActivitiesOutsideTheSimplifiedRegime`, `GeneralActivitiesIncomeVolumeExceeded`,
`AgriculturalActivitiesIncomeVolumeExceeded`, `AcquisitionsAndImportsVolumeExceeded`,
`ObjectiveEstimateRegimeRenouncedOrExcluded`, `ActivityLimitsFixedByTheMinisterExceeded`,
`SimplifiedRegimeObjectiveScopeAmended`—, que es el del art. 122.dos seguido del RIVA 36.1.a) y c).
Los dos escenarios de esta sección lo fijan.

Otras actividades sin excepción (`true`/`false`) y los tres importes **exactamente** en su umbral
(`$150,000.00`, `$250,000.00`, `$150,000.00`): nace solo la causa del art. 122.dos.1.º, porque ninguno
de los tres importes supera su límite. La lista es de un solo elemento y `applicable = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_several_causes_at_the_limits:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_several_causes_at_the_limits:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals false
  definition result.prior_year_income_from_general_activities equals $150,000.00
  definition result.prior_year_income_from_agricultural_activities equals $250,000.00
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $150,000.00
  definition result.other_activities_outside_the_simplified_regime equals true
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals false
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals false
  assertion result.exclusion_causes = [OtherActivitiesOutsideTheSimplifiedRegime]
  assertion result.applicable = false
```

Supuesto de estrés en el que concurren las siete causas a la vez: otras actividades sin excepción,
los tres importes un céntimo por encima de su umbral (`$150,000.01`, `$250,000.01`, `$150,000.01`),
renuncia o exclusión del régimen de estimación objetiva, límites del Ministro superados y ámbito
objetivo modificado. La lista esperada es la enumeración completa en su orden declarado y
`applicable = false`. Es el escenario que fija el orden y el contenido de la salida cuando no hay una
sola causa.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Scope_all_causes_concurrently:
  output result scope Iva_simplified_scope.IvaSimplifiedApplicability

scope Test_Oracle_Iva_Simplified_Scope_all_causes_concurrently:
  definition result.is_individual_or_income_attribution_entity equals true
  definition result.all_members_are_individuals equals true
  definition result.carries_out_activities_listed_by_the_ministerial_order equals true
  definition result.activity_limits_fixed_by_the_minister_exceeded equals true
  definition result.prior_year_income_from_general_activities equals $150,000.01
  definition result.prior_year_income_from_agricultural_activities equals $250,000.01
  definition result.prior_year_acquisitions_and_imports_excluding_fixed_assets equals $150,000.01
  definition result.other_activities_outside_the_simplified_regime equals true
  definition result.other_activities_under_agriculture_or_retail_surcharge equals false
  definition result.renounced_or_excluded_from_the_objective_estimate_regime equals true
  definition result.renounced_the_simplified_regime equals false
  definition result.objective_scope_amended_by_regulation equals true
  assertion result.exclusion_causes = [OtherActivitiesOutsideTheSimplifiedRegime; GeneralActivitiesIncomeVolumeExceeded; AgriculturalActivitiesIncomeVolumeExceeded; AcquisitionsAndImportsVolumeExceeded; ObjectiveEstimateRegimeRenouncedOrExcluded; ActivityLimitsFixedByTheMinisterExceeded; SimplifiedRegimeObjectiveScopeAmended]
  assertion result.applicable = false
```

## 6. Clases de borde declaradas y clases que este ticket no puede tener

Las clases de entrada que declara `edge_classes` son `negative_money` y `empty_and_singleton_list`, y
las dos tienen evidencia literal en los bloques Catala de arriba:

- `negative_money`: `-$1,234.56`, `-$9,999.99` y `-$0.01` en §2.5, con `applicable = true` y
  `exclusion_causes = []`.
- `empty_and_singleton_list`: la lista vacía `[]` en todos los escenarios sin causa —la situación base
  de §2.4 y los de §4 (`renunciation_alone`)— y la lista de un solo elemento en §2.1, §2.2, §2.3,
  §3.1 a §3.4 y §5 (`several_causes_at_the_limits`), además de la lista de siete elementos de §5
  (`all_causes_concurrently`).

Las otras dos clases de la lista cerrada no se declaran y no se pueden declarar aquí:

- `zero_divisor` no tiene sentido en un *scope* que no divide. No hay base, divisor, denominador,
  meses, días, período, miembros ni cuota que prorratear: los tres importes son comparaciones con un
  tope.
- `boundary_dates` tampoco, porque la interfaz congelada no tiene ninguna entrada `date`. Los efectos
  temporales del art. 122.dos.2.º («el año inmediato anterior»), del RIVA 36.1.a) y b) («el año
  inmediato posterior») y del art. 122.tres («un período mínimo de tres años») se resuelven fuera del
  *scope*, en el llamador, que entrega los importes ya elevados al año y el hecho ya referido al
  ejercicio que se juzga.

## 7. Lo que este fichero no puede fijar y por qué

- **`general_activities_income_limit`, `agricultural_activities_income_limit` y
  `acquisitions_and_imports_limit` son internas.** Sus valores esperados son `$150,000.00`,
  `$250,000.00` y `$150,000.00`, y se contrastan indirectamente en §2 con el céntimo anterior y el
  céntimo posterior a cada uno, que es la única vía de observarlos desde un escenario de test.
- **`renunciation_minimum_years` es interna** y su valor esperado es `3` (art. 122.tres); su efecto
  observable es el de §4.
- **La regularización del RIVA 36.3** —«cuando … se constate la existencia de circunstancias
  determinantes de la exclusión del régimen simplificado, se procederá a su oportuna regularización en
  régimen general»— no es un cálculo y queda fuera de la interfaz: es una consecuencia procedimental
  de la Inspección.
- **El reingreso de los sujetos previamente excluidos que no superen los límites en ejercicios
  sucesivos** —RIVA 36.1.a), b) y f): «Los sujetos pasivos previamente excluidos por esta causa que no
  superen los citados límites en ejercicios sucesivos quedarán sometidos al régimen … salvo que
  renuncien a él»— no tiene entrada propia en la interfaz congelada: el llamador lo resuelve antes de
  preguntar.
