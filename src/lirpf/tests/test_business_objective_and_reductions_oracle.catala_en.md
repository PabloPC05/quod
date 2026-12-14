> Using Business_objective_and_reductions

# Tests (Oracle) — W1-07 Aplicabilidad del método de estimación objetiva (LIRPF art. 31; RIRPF arts. 32 a 39)

Oracle ciego del ticket `W1-07` de la Oleada 1 (`docs/WAVE1_BACKLOG.json`), sobre el scope
`ObjectiveEstimationLimits` del módulo `Business_objective_and_reductions`. Cada valor esperado de
este fichero está deducido **a mano** del texto legal fijado, con el razonamiento escrito al lado de
cada caso; **no** procede de ninguna ejecución del módulo ni de la lectura del código del Coder o de
sus tests (`AGENTS.md` §2 y §5.2). Ningún caso se ha ajustado a la implementación: si un valor no
cuadra, se escala al Integrador con el bloque y la causa que lo explican (§9.1).

Texto fijado (huellas comprobadas con `sha256sum` contra `sources/MANIFEST.json`):

- LIRPF, `LIRPF_35_2006`: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, BOE-A-2006-20764,
  commit `688dc2066620c95c604b1d2673bcc8e1b8c5386b`, SHA-256
  `37c43499c50d45cb82a18330281d91de82840cc4073a2faac854fadf1db07347`. Preceptos: art. 31.1,
  reglas 1.a y 3.a (letras a, b —con sus párrafos primero, segundo y letra b'—, c y d) y
  disposición transitoria trigésimo segunda.
- RIRPF, `RIRPF_439_2007`: `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md`, BOE-A-2007-6820,
  commit `d21982c4b567d6ec3694c18ed93c3e5fbf1ad76d`, SHA-256
  `475b41ff1678c27a334e833ac2afcb607addb961c059aa5b2d6eb177bd3b48d6`. Preceptos: arts. 32.1,
  32.2, 33, 34.1, 35, 36.1 a 4 y 39.1.
- Instantáneas `pre2027` de ambas normas (`LIRPF_35_2006_PRE2027_A`,
  `RIRPF_439_2007_PRE2027_A`), consultadas solo para comprobar que **ninguno** de los preceptos
  anteriores cambia con efectos 1 de enero de 2027: el art. 31 y la DT 32.a son idénticos en las
  dos redacciones de la LIRPF (`diff` vacío), y el `reason` del `MANIFEST` acota la reforma del
  RIRPF a los arts. 85, 109.2 y 110.5, que no son de este módulo.

Interfaz probada, congelada por el Planner en el backlog: entradas `money`
`prior_year_non_agricultural_gross_income`, `prior_year_invoiced_to_business_customers_income`,
`prior_year_agricultural_gross_income`, `prior_year_purchases_volume`; entradas `boolean`
`determines_any_activity_under_direct_estimation`, `activities_performed_outside_tax_scope`,
`waives_objective_estimation`, `waives_or_is_excluded_from_vat_special_regime`,
`attribution_entity_has_non_individual_member`; salida `boolean` `objective_estimation_applies`.
Todos los escenarios se declaran con el prefijo `Test_W107_`.

## 0. Texto fijado que se aplica

```text
1. El método de estimación objetiva de rendimientos para determinadas actividades económicas se aplicará, en los términos que reglamentariamente se establezcan, con arreglo a las siguientes normas:

1.ª Los contribuyentes que reúnan las circunstancias previstas en las normas reguladoras de este método determinarán sus rendimientos conforme al mismo, salvo que renuncien a su aplicación, en los términos que reglamentariamente se establezcan.

3.ª Este método no podrá aplicarse por los contribuyentes cuando concurra cualquiera de las siguientes circunstancias, en las condiciones que se establezcan reglamentariamente:

a) Que determinen el rendimiento neto de alguna actividad económica por el método de estimación directa.

b) Que el volumen de rendimientos íntegros en el año inmediato anterior supere cualquiera de los siguientes importes:

a´) Para el conjunto de sus actividades económicas, excepto las agrícolas, ganaderas y forestales, 150.000 euros anuales.

Sin perjuicio del límite anterior, el método de estimación objetiva no podrá aplicarse cuando el volumen de los rendimientos íntegros del año inmediato anterior que corresponda a operaciones por las que estén obligados a expedir factura cuando el destinatario sea un empresario o profesional que actúe como tal, de acuerdo con lo dispuesto en el artículo 2.2.a) del Reglamento por el que se regulan las obligaciones de facturación, supere 75.000 euros anuales.

b´) Para el conjunto de sus actividades agrícolas, ganaderas y forestales, 250.000 euros anuales.

c) Que el volumen de las compras en bienes y servicios, excluidas las adquisiciones de inmovilizado, en el ejercicio anterior supere la cantidad de 150.000 euros anuales. En el supuesto de obras o servicios subcontratados, el importe de los mismos se tendrá en cuenta para el cálculo de este límite.

d) Que las actividades económicas sean desarrolladas, total o parcialmente, fuera del ámbito de aplicación del Impuesto al que se refiere el artículo 4 de esta Ley.

5.ª En los supuestos de renuncia o exclusión de la estimación objetiva, el contribuyente determinará el rendimiento neto de todas sus actividades económicas por el método de estimación directa durante los tres años siguientes, en las condiciones que reglamentariamente se establezcan.
```

```text
Disposición transitoria trigésimo segunda. Límites para la aplicación del método de estimación objetiva en los ejercicios 2016 a 2027.

Para los ejercicios 2016 a 2027, ambos inclusive, las magnitudes de 150.000 y 75.000 euros a que se refiere el apartado a’) de la letra b) de la norma 3.ª del apartado 1 del artículo 31 de esta Ley, quedan fijadas en 250.000 y 125.000 euros, respectivamente.

Asimismo, para dichos ejercicios, la magnitud de 150.000 euros a que se refiere la letra c) de la norma 3.ª del apartado 1 del artículo 31 de esta Ley, queda fijada en 250.000 euros.
```

```text
Artículo 32. Ámbito de aplicación del método de estimación objetiva.

1. El método de estimación objetiva se aplicará a cada una de las actividades económicas, aisladamente consideradas, que determine el Ministro de Hacienda y Administraciones Públicas, salvo que los contribuyentes renuncien a él o estén excluidos de su aplicación, en los términos previstos en los artículos 33 y 34 de este Reglamento.

2. De acuerdo con lo dispuesto en el artículo 31 de la Ley del Impuesto, este método no podrá aplicarse por los contribuyentes cuando concurra cualquiera de las siguientes circunstancias:

c) Que las actividades económicas sean desarrolladas, total o parcialmente, fuera del ámbito de aplicación del Impuesto al que se refiere el artículo 4 de la Ley del Impuesto. A estos efectos, se entenderá que las actividades de transporte urbano colectivo y de viajeros por carretera, de transporte por autotaxis, de transporte de mercancías por carretera y de servicios de mudanzas, se desarrollan, en cualquier caso, dentro del ámbito de aplicación del Impuesto.

Artículo 34. Exclusión del método de estimación objetiva.

1. Será causa determinante de la exclusión del método de estimación objetiva la concurrencia de cualquiera de las circunstancias establecidas en el artículo 32.2 de este Reglamento o el haber superado los límites que se establezcan en la Orden ministerial que desarrolle el mismo.

Artículo 35. Incompatibilidad de la estimación objetiva con la estimación directa.

Los contribuyentes que determinen el rendimiento neto de alguna actividad económica por el método de estimación directa, en cualquiera de sus modalidades, determinarán el rendimiento neto de todas sus actividades económicas por dicho método, en la modalidad correspondiente.

Artículo 36. Coordinación del método de estimación objetiva con el Impuesto sobre el Valor Añadido y el Impuesto General Indirecto Canario.

1. La renuncia al régimen especial simplificado o al régimen especial de la agricultura, ganadería y pesca del Impuesto sobre el Valor Añadido supondrá la renuncia al método de estimación objetiva por todas las actividades económicas ejercidas por el contribuyente.

2. La exclusión del régimen especial simplificado en el Impuesto sobre el Valor Añadido supondrá la exclusión del método de estimación objetiva por todas las actividades económicas ejercidas por el contribuyente.

3. La renuncia al régimen especial simplificado o al régimen especial de la agricultura y ganadería del Impuesto General Indirecto Canario supondrá la renuncia al método de estimación objetiva por todas las actividades económicas ejercidas por el contribuyente.

4. La exclusión del régimen especial simplificado del Impuesto General Indirecto Canario supondrá la exclusión del método de estimación objetiva por todas las actividades económicas ejercidas por el contribuyente.

Artículo 39. Entidades en régimen de atribución.

1. El método de estimación objetiva será aplicable para la determinación del rendimiento neto de las actividades económicas desarrolladas por las entidades a que se refiere el artículo 87 de la Ley del Impuesto, siempre que todos sus socios, herederos, comuneros o partícipes sean personas físicas contribuyentes por este Impuesto.
```

## 1. La regla que se congela: nueve causas, cada una suficiente

El art. 31.1.3.a) abre con «cuando concurra **cualquiera** de las siguientes circunstancias» y el
art. 32.2 RIRPF repite la fórmula; el art. 34.1 RIRPF añade que la concurrencia de «cualquiera» de
las circunstancias del art. 32.2 es causa determinante de la exclusión. La salida del scope es, por
tanto, una conjunción de nueve negaciones:

`objective_estimation_applies` = **no** concurre ninguna de las nueve causas.

| Causa | Entrada | Precepto | Valor que la activa |
| :--- | :--- | :--- | :--- |
| C1 | `determines_any_activity_under_direct_estimation` | art. 31.1.3.a) LIRPF; art. 35 RIRPF | `true` |
| C2 | `prior_year_non_agricultural_gross_income` | art. 31.1.3.b) a’) LIRPF + DT 32.a | `> $250,000.00` |
| C3 | `prior_year_invoiced_to_business_customers_income` | art. 31.1.3.b), párrafo segundo, LIRPF + DT 32.a | `> $125,000.00` |
| C4 | `prior_year_agricultural_gross_income` | art. 31.1.3.b) b’) LIRPF | `> $250,000.00` |
| C5 | `prior_year_purchases_volume` | art. 31.1.3.c) LIRPF + DT 32.a | `> $250,000.00` |
| C6 | `activities_performed_outside_tax_scope` | art. 31.1.3.d) LIRPF; art. 32.2.c) RIRPF | `true` |
| C7 | `waives_objective_estimation` | art. 31.1.1.a) LIRPF; art. 33 RIRPF | `true` |
| C8 | `waives_or_is_excluded_from_vat_special_regime` | art. 36.1 a 4 RIRPF | `true` |
| C9 | `attribution_entity_has_non_individual_member` | art. 39.1 RIRPF | `true` |

Las cuatro causas de volumen se miden con «supere»: el importe **igual** al umbral no excluye, y
por eso las fronteras de §6 son `u - 0.01` → aplica, `u` → aplica, `u + 0.01` → no aplica
(ADR 003 §1.1 y §1.2: `money` con dos decimales y desigualdad estricta en el texto).

Las cuatro cuantías son las de la **disposición transitoria trigésimo segunda** de la LIRPF, en su
redacción con efectos desde 1 de enero de 2026 (art. 2.3 del Real Decreto-ley 43/2026, de 24 de
noviembre): 250.000 y 125.000 euros para las letras del art. 31.1.3.b) a’) y 250.000 euros para la
letra c). La DT 32.a declara aplicable esa escala a «los ejercicios 2016 a 2027, ambos inclusive»,
así que en el período impositivo 2026 las magnitudes del cuerpo del art. 31 (150.000, 75.000 y
150.000) **no** son las operativas. La letra b’) agrícola conserva sus 250.000 euros porque la DT
32.a no la menciona. El desacuerdo con la lista `boundary_thresholds` del backlog, que solo recoge
las cifras del cuerpo del artículo, queda escalado en el ADR 037; este fichero
no inventa umbrales ni cambia de norma, aplica la que está fijada en `sources/`.

## 2. Umbrales y puntos probados

| Umbral aplicable en 2026 | Precepto | Puntos que se prueban |
| :--- | :--- | :--- |
| `$250,000.00` (no agrícolas) | art. 31.1.3.b) a’) + DT 32.a | `$249,999.99`, `$250,000.00`, `$250,000.01` |
| `$125,000.00` (factura a empresarios) | art. 31.1.3.b), párrafo segundo, + DT 32.a | `$124,999.99`, `$125,000.00`, `$125,000.01` |
| `$250,000.00` (agrícolas) | art. 31.1.3.b) b’) | `$249,999.99`, `$250,000.00`, `$250,000.01` |
| `$250,000.00` (compras) | art. 31.1.3.c) + DT 32.a | `$249,999.99`, `$250,000.00`, `$250,000.01` |
| `$150,000.00` / `$75,000.00` / `$150,000.00` (cuerpo del art. 31) | art. 31.1.3.b) a’), párrafo segundo, y c) | se prueban en §8 como magnitudes desplazadas por la DT 32.a |
| `$0.00` | art. 31.1.3.b) y c) | volumen nulo: no hay exclusión (valor neutro de todos los casos que no prueban otra causa) |

Clases de entrada: el ticket `W1-07` no declara `edge_classes` en `docs/WAVE1_BACKLOG.json`, así
que `scripts/check_boundaries.py` no le exige ninguna. Este fichero no introduce importes
negativos porque el texto mide «volúmenes» del año anterior, que no admiten signo, y no hay en el
scope ninguna base o divisor que pueda anularse.

## 3. Aplicabilidad base y exclusiones individuales

Cada caso deja neutras las ocho causas que no prueba: `$0.00` en las cuatro magnitudes y `false` en
los cinco booleanos.

### 3.1 Línea base: ninguna causa, el método se aplica

Sin renuncia, sin exclusión, con volúmenes nulos y sin ninguna actividad en estimación directa, no
concurre ninguna de las nueve circunstancias del art. 31.1.3.a) y el art. 32.1 RIRPF aplica el
método. `$0.00` está muy por debajo de los cuatro umbrales.

```catala
#[test]
declaration scope Test_W107_Base_No_Cause:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Base_No_Cause:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
### 3.2 C1 — una actividad en estimación directa

El art. 31.1.3.a) excluye a quien determina «el rendimiento neto de **alguna** actividad económica»
por estimación directa, y el art. 35 RIRPF generaliza: quien determina así una actividad determina
así todas. Basta una actividad, y por eso el booleano es `true`. Los volúmenes quedan en `$0.00`
para que la exclusión no pueda atribuirse a C2 a C5.

```catala
#[test]
declaration scope Test_W107_C1_Direct_Estimation:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_C1_Direct_Estimation:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
### 3.3 C2 — rendimientos íntegros no agrícolas por encima de 250.000 euros

`$250,000.01` supera la magnitud de la DT 32.a y la letra a’) del art. 31.1.3.b) excluye. Las demás
magnitudes quedan a `$0.00`: el caso aísla C2.

```catala
#[test]
declaration scope Test_W107_C2_Non_Agricultural_Over:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_C2_Non_Agricultural_Over:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
### 3.4 C3 — facturación a empresarios por encima de 125.000 euros

El párrafo segundo del art. 31.1.3.b) es un límite «sin perjuicio del límite anterior»: opera aunque
C2 no concurra. `$125,000.01` lo supera y la actividad total no agrícola se deja en `$0.00` para que
el caso no dependa de C2.

```catala
#[test]
declaration scope Test_W107_C3_Invoicing_Over:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_C3_Invoicing_Over:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
### 3.5 C4 — rendimientos íntegros agrícolas por encima de 250.000 euros

La letra b’) del art. 31.1.3.b) fija 250.000 euros para «el conjunto de sus actividades agrícolas,
ganaderas y forestales» y la DT 32.a no la desplaza. `$250,000.01` la supera.

```catala
#[test]
declaration scope Test_W107_C4_Agricultural_Over:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_C4_Agricultural_Over:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
### 3.6 C5 — compras por encima de 250.000 euros

La letra c) del art. 31.1.3.c), en la magnitud de la DT 32.a, excluye cuando el volumen de compras
«supere la cantidad de 250.000 euros anuales». `$250,000.01` la supera y los ingresos quedan a
`$0.00`, de modo que la exclusión solo puede venir de las compras.

```catala
#[test]
declaration scope Test_W107_C5_Purchases_Over:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_C5_Purchases_Over:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
### 3.7 C6 — actividades desarrolladas fuera del ámbito del Impuesto

La letra d) del art. 31.1.3.d) excluye «total o parcialmente»: el desarrollo parcial fuera del
ámbito basta, y el booleano lo representa. El art. 32.2.c) RIRPF añade que el transporte urbano
colectivo, de viajeros por carretera, por autotaxis, de mercancías por carretera y de mudanzas se
entiende siempre dentro del ámbito; esa precisión es del llamador, que es quien conoce la actividad,
y no cambia la lectura del booleano.

```catala
#[test]
declaration scope Test_W107_C6_Outside_Scope:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_C6_Outside_Scope:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
### 3.8 C7 — renuncia al método

El art. 31.1.1.a) somete la aplicación a que el contribuyente no renuncie y el art. 32.1 RIRPF lo
repite. Con renuncia el método no se aplica aunque no concurra ninguna circunstancia del art.
31.1.3.a): la renuncia no es una exclusión, pero produce el mismo resultado en esta salida.

```catala
#[test]
declaration scope Test_W107_C7_Waiver:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_C7_Waiver:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
### 3.9 C8 — renuncia o exclusión del régimen especial de IVA o IGIC

El art. 36 RIRPF encadena los dos métodos en los cuatro supuestos de sus apartados 1 a 4 —renuncia
al simplificado o al de agricultura, ganadería y pesca del IVA, exclusión del simplificado del IVA,
y sus dos equivalentes canarios— y todos producen la renuncia o la exclusión del método de
estimación objetiva «por todas las actividades económicas ejercidas por el contribuyente». El
booleano agrupa los cuatro supuestos, que el llamador conoce.

```catala
#[test]
declaration scope Test_W107_C8_Vat_Regime:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_C8_Vat_Regime:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
### 3.10 C9 — entidad en atribución con un socio que no es persona física

El art. 39.1 RIRPF condiciona la aplicación del método a que «todos» los socios, herederos,
comuneros o partícipes sean personas físicas contribuyentes: un solo miembro que no lo sea aparta a
la entidad del método. Para una persona física el booleano es `false` por precondición del llamador
(ADR 003 §4.4): el art. 39.1 se predica de la entidad en régimen de atribución de rentas.

```catala
#[test]
declaration scope Test_W107_C9_Non_Individual_Member:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_C9_Non_Individual_Member:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
## 4. Las 36 parejas de causas

«Cualquiera» de las circunstancias basta, de modo que la salida es `false` en las C(9,2) = 36
parejas: una por cada par de causas, con las siete restantes neutras. Las parejas importan porque
descartan dos errores de modelado: una cadena de exclusiones que solo mire la causa más alta, y una
condición negativa artificial que silencie un `Conflict` (AGENTS.md §1.2). Las causas de volumen se
activan con su umbral más un céntimo y las booleanas con `true`.

```catala
# Pareja C1 + C2: art. 31.1.3.a) LIRPF y art. 35 RIRPF: alguna actividad se determina por estimación directa; art. 31.1.3.b) a') LIRPF en la cuantía de la DT 32.a: más de 250.000 euros.
#[test]
declaration scope Test_W107_Pair_C1_C2:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C1_C2:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C1 + C3: art. 31.1.3.a) LIRPF y art. 35 RIRPF: alguna actividad se determina por estimación directa; art. 31.1.3.b), párrafo segundo, LIRPF en la cuantía de la DT 32.a: más de 125.000 euros.
#[test]
declaration scope Test_W107_Pair_C1_C3:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C1_C3:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C1 + C4: art. 31.1.3.a) LIRPF y art. 35 RIRPF: alguna actividad se determina por estimación directa; art. 31.1.3.b) b') LIRPF: más de 250.000 euros.
#[test]
declaration scope Test_W107_Pair_C1_C4:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C1_C4:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C1 + C5: art. 31.1.3.a) LIRPF y art. 35 RIRPF: alguna actividad se determina por estimación directa; art. 31.1.3.c) LIRPF en la cuantía de la DT 32.a: más de 250.000 euros.
#[test]
declaration scope Test_W107_Pair_C1_C5:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C1_C5:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C1 + C6: art. 31.1.3.a) LIRPF y art. 35 RIRPF: alguna actividad se determina por estimación directa; art. 31.1.3.d) LIRPF y art. 32.2.c) RIRPF: actividades fuera del ámbito del Impuesto.
#[test]
declaration scope Test_W107_Pair_C1_C6:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C1_C6:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C1 + C7: art. 31.1.3.a) LIRPF y art. 35 RIRPF: alguna actividad se determina por estimación directa; art. 31.1.1.a) LIRPF y art. 33 RIRPF: renuncia al método.
#[test]
declaration scope Test_W107_Pair_C1_C7:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C1_C7:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C1 + C8: art. 31.1.3.a) LIRPF y art. 35 RIRPF: alguna actividad se determina por estimación directa; art. 36.1 a 4 RIRPF: renuncia o exclusión del régimen especial simplificado de IVA o IGIC.
#[test]
declaration scope Test_W107_Pair_C1_C8:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C1_C8:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C1 + C9: art. 31.1.3.a) LIRPF y art. 35 RIRPF: alguna actividad se determina por estimación directa; art. 39.1 RIRPF: entidad en atribución con socio que no es persona física.
#[test]
declaration scope Test_W107_Pair_C1_C9:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C1_C9:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C2 + C3: art. 31.1.3.b) a') LIRPF en la cuantía de la DT 32.a: más de 250.000 euros; art. 31.1.3.b), párrafo segundo, LIRPF en la cuantía de la DT 32.a: más de 125.000 euros.
#[test]
declaration scope Test_W107_Pair_C2_C3:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C2_C3:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C2 + C4: art. 31.1.3.b) a') LIRPF en la cuantía de la DT 32.a: más de 250.000 euros; art. 31.1.3.b) b') LIRPF: más de 250.000 euros.
#[test]
declaration scope Test_W107_Pair_C2_C4:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C2_C4:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C2 + C5: art. 31.1.3.b) a') LIRPF en la cuantía de la DT 32.a: más de 250.000 euros; art. 31.1.3.c) LIRPF en la cuantía de la DT 32.a: más de 250.000 euros.
#[test]
declaration scope Test_W107_Pair_C2_C5:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C2_C5:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C2 + C6: art. 31.1.3.b) a') LIRPF en la cuantía de la DT 32.a: más de 250.000 euros; art. 31.1.3.d) LIRPF y art. 32.2.c) RIRPF: actividades fuera del ámbito del Impuesto.
#[test]
declaration scope Test_W107_Pair_C2_C6:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C2_C6:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C2 + C7: art. 31.1.3.b) a') LIRPF en la cuantía de la DT 32.a: más de 250.000 euros; art. 31.1.1.a) LIRPF y art. 33 RIRPF: renuncia al método.
#[test]
declaration scope Test_W107_Pair_C2_C7:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C2_C7:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C2 + C8: art. 31.1.3.b) a') LIRPF en la cuantía de la DT 32.a: más de 250.000 euros; art. 36.1 a 4 RIRPF: renuncia o exclusión del régimen especial simplificado de IVA o IGIC.
#[test]
declaration scope Test_W107_Pair_C2_C8:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C2_C8:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C2 + C9: art. 31.1.3.b) a') LIRPF en la cuantía de la DT 32.a: más de 250.000 euros; art. 39.1 RIRPF: entidad en atribución con socio que no es persona física.
#[test]
declaration scope Test_W107_Pair_C2_C9:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C2_C9:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C3 + C4: art. 31.1.3.b), párrafo segundo, LIRPF en la cuantía de la DT 32.a: más de 125.000 euros; art. 31.1.3.b) b') LIRPF: más de 250.000 euros.
#[test]
declaration scope Test_W107_Pair_C3_C4:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C3_C4:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C3 + C5: art. 31.1.3.b), párrafo segundo, LIRPF en la cuantía de la DT 32.a: más de 125.000 euros; art. 31.1.3.c) LIRPF en la cuantía de la DT 32.a: más de 250.000 euros.
#[test]
declaration scope Test_W107_Pair_C3_C5:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C3_C5:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C3 + C6: art. 31.1.3.b), párrafo segundo, LIRPF en la cuantía de la DT 32.a: más de 125.000 euros; art. 31.1.3.d) LIRPF y art. 32.2.c) RIRPF: actividades fuera del ámbito del Impuesto.
#[test]
declaration scope Test_W107_Pair_C3_C6:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C3_C6:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C3 + C7: art. 31.1.3.b), párrafo segundo, LIRPF en la cuantía de la DT 32.a: más de 125.000 euros; art. 31.1.1.a) LIRPF y art. 33 RIRPF: renuncia al método.
#[test]
declaration scope Test_W107_Pair_C3_C7:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C3_C7:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C3 + C8: art. 31.1.3.b), párrafo segundo, LIRPF en la cuantía de la DT 32.a: más de 125.000 euros; art. 36.1 a 4 RIRPF: renuncia o exclusión del régimen especial simplificado de IVA o IGIC.
#[test]
declaration scope Test_W107_Pair_C3_C8:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C3_C8:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C3 + C9: art. 31.1.3.b), párrafo segundo, LIRPF en la cuantía de la DT 32.a: más de 125.000 euros; art. 39.1 RIRPF: entidad en atribución con socio que no es persona física.
#[test]
declaration scope Test_W107_Pair_C3_C9:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C3_C9:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C4 + C5: art. 31.1.3.b) b') LIRPF: más de 250.000 euros; art. 31.1.3.c) LIRPF en la cuantía de la DT 32.a: más de 250.000 euros.
#[test]
declaration scope Test_W107_Pair_C4_C5:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C4_C5:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C4 + C6: art. 31.1.3.b) b') LIRPF: más de 250.000 euros; art. 31.1.3.d) LIRPF y art. 32.2.c) RIRPF: actividades fuera del ámbito del Impuesto.
#[test]
declaration scope Test_W107_Pair_C4_C6:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C4_C6:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C4 + C7: art. 31.1.3.b) b') LIRPF: más de 250.000 euros; art. 31.1.1.a) LIRPF y art. 33 RIRPF: renuncia al método.
#[test]
declaration scope Test_W107_Pair_C4_C7:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C4_C7:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C4 + C8: art. 31.1.3.b) b') LIRPF: más de 250.000 euros; art. 36.1 a 4 RIRPF: renuncia o exclusión del régimen especial simplificado de IVA o IGIC.
#[test]
declaration scope Test_W107_Pair_C4_C8:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C4_C8:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C4 + C9: art. 31.1.3.b) b') LIRPF: más de 250.000 euros; art. 39.1 RIRPF: entidad en atribución con socio que no es persona física.
#[test]
declaration scope Test_W107_Pair_C4_C9:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C4_C9:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C5 + C6: art. 31.1.3.c) LIRPF en la cuantía de la DT 32.a: más de 250.000 euros; art. 31.1.3.d) LIRPF y art. 32.2.c) RIRPF: actividades fuera del ámbito del Impuesto.
#[test]
declaration scope Test_W107_Pair_C5_C6:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C5_C6:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C5 + C7: art. 31.1.3.c) LIRPF en la cuantía de la DT 32.a: más de 250.000 euros; art. 31.1.1.a) LIRPF y art. 33 RIRPF: renuncia al método.
#[test]
declaration scope Test_W107_Pair_C5_C7:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C5_C7:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C5 + C8: art. 31.1.3.c) LIRPF en la cuantía de la DT 32.a: más de 250.000 euros; art. 36.1 a 4 RIRPF: renuncia o exclusión del régimen especial simplificado de IVA o IGIC.
#[test]
declaration scope Test_W107_Pair_C5_C8:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C5_C8:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C5 + C9: art. 31.1.3.c) LIRPF en la cuantía de la DT 32.a: más de 250.000 euros; art. 39.1 RIRPF: entidad en atribución con socio que no es persona física.
#[test]
declaration scope Test_W107_Pair_C5_C9:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C5_C9:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C6 + C7: art. 31.1.3.d) LIRPF y art. 32.2.c) RIRPF: actividades fuera del ámbito del Impuesto; art. 31.1.1.a) LIRPF y art. 33 RIRPF: renuncia al método.
#[test]
declaration scope Test_W107_Pair_C6_C7:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C6_C7:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C6 + C8: art. 31.1.3.d) LIRPF y art. 32.2.c) RIRPF: actividades fuera del ámbito del Impuesto; art. 36.1 a 4 RIRPF: renuncia o exclusión del régimen especial simplificado de IVA o IGIC.
#[test]
declaration scope Test_W107_Pair_C6_C8:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C6_C8:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C6 + C9: art. 31.1.3.d) LIRPF y art. 32.2.c) RIRPF: actividades fuera del ámbito del Impuesto; art. 39.1 RIRPF: entidad en atribución con socio que no es persona física.
#[test]
declaration scope Test_W107_Pair_C6_C9:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C6_C9:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C7 + C8: art. 31.1.1.a) LIRPF y art. 33 RIRPF: renuncia al método; art. 36.1 a 4 RIRPF: renuncia o exclusión del régimen especial simplificado de IVA o IGIC.
#[test]
declaration scope Test_W107_Pair_C7_C8:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C7_C8:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C7 + C9: art. 31.1.1.a) LIRPF y art. 33 RIRPF: renuncia al método; art. 39.1 RIRPF: entidad en atribución con socio que no es persona física.
#[test]
declaration scope Test_W107_Pair_C7_C9:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C7_C9:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# Pareja C8 + C9: art. 36.1 a 4 RIRPF: renuncia o exclusión del régimen especial simplificado de IVA o IGIC; art. 39.1 RIRPF: entidad en atribución con socio que no es persona física.
#[test]
declaration scope Test_W107_Pair_C8_C9:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Pair_C8_C9:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
## 5. Las nueve causas simultáneas

### 5.1 Las nueve a la vez

Con las nueve causas activas la exclusión es la misma que con una sola: la salida es un booleano y
no una lista de causas, así que acumular no cambia el resultado.

```catala
#[test]
declaration scope Test_W107_All_Nine_Active:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_All_Nine_Active:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
### 5.2 Las nueve fronteras a la vez, en el máximo que todavía aplica

Las cuatro magnitudes exactamente en su umbral y los cinco booleanos en `false`: «supere» es
estricto, de modo que el contribuyente está en el límite y el método **sí** se aplica. Es el caso
que distingue `>` de `>=` en las cuatro causas de volumen a la vez.

```catala
#[test]
declaration scope Test_W107_All_At_Threshold:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_All_At_Threshold:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.00
  definition result.prior_year_agricultural_gross_income equals $250,000.00
  definition result.prior_year_purchases_volume equals $250,000.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
## 6. Fronteras al céntimo

Cada frontera se prueba con las otras ocho causas neutras, de modo que el único motivo posible del
cambio de resultado es esa magnitud. `u - 0.01` y `u` aplican; `u + 0.01` no.

### 6.1 C2

```catala
#[test]
declaration scope Test_W107_Boundary_Non_Agricultural_Below:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Boundary_Non_Agricultural_Below:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $249,999.99
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
#[test]
declaration scope Test_W107_Boundary_Non_Agricultural_Equal:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Boundary_Non_Agricultural_Equal:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
#[test]
declaration scope Test_W107_Boundary_Non_Agricultural_Above:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Boundary_Non_Agricultural_Above:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
### 6.2 C3

```catala
#[test]
declaration scope Test_W107_Boundary_Invoicing_Below:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Boundary_Invoicing_Below:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $124,999.99
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
#[test]
declaration scope Test_W107_Boundary_Invoicing_Equal:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Boundary_Invoicing_Equal:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
#[test]
declaration scope Test_W107_Boundary_Invoicing_Above:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Boundary_Invoicing_Above:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
### 6.3 C4

```catala
#[test]
declaration scope Test_W107_Boundary_Agricultural_Below:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Boundary_Agricultural_Below:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $249,999.99
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
#[test]
declaration scope Test_W107_Boundary_Agricultural_Equal:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Boundary_Agricultural_Equal:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
#[test]
declaration scope Test_W107_Boundary_Agricultural_Above:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Boundary_Agricultural_Above:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
### 6.4 C5

```catala
#[test]
declaration scope Test_W107_Boundary_Purchases_Below:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Boundary_Purchases_Below:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $249,999.99
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
#[test]
declaration scope Test_W107_Boundary_Purchases_Equal:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Boundary_Purchases_Equal:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
#[test]
declaration scope Test_W107_Boundary_Purchases_Above:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Boundary_Purchases_Above:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
## 7. Las 512 combinaciones booleanas de las nueve causas

Producto cartesiano de las nueve causas tomadas como predicados activo / inactivo: 2^9 = 512
escenarios. La causa `Ci` está activa cuando el bit `i - 1` de la máscara está a 1; una causa de
volumen activa lleva su umbral más un céntimo y una inactiva `$0.00`, y una booleana activa lleva
`true` e inactiva `false`. En los 512 la salida esperada es `objective_estimation_applies = true`
solo para la máscara 0 y `false` para las otras 511, que es la lectura literal de «cualquiera» de
las circunstancias.

```catala
# máscara 0 = 0b000000000; causas activas: ninguna.
#[test]
declaration scope Test_W107_Matrix_000:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_000:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
# máscara 1 = 0b000000001; causas activas: C1.
#[test]
declaration scope Test_W107_Matrix_001:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_001:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 2 = 0b000000010; causas activas: C2.
#[test]
declaration scope Test_W107_Matrix_002:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_002:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 3 = 0b000000011; causas activas: C1, C2.
#[test]
declaration scope Test_W107_Matrix_003:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_003:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 4 = 0b000000100; causas activas: C3.
#[test]
declaration scope Test_W107_Matrix_004:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_004:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 5 = 0b000000101; causas activas: C1, C3.
#[test]
declaration scope Test_W107_Matrix_005:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_005:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 6 = 0b000000110; causas activas: C2, C3.
#[test]
declaration scope Test_W107_Matrix_006:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_006:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 7 = 0b000000111; causas activas: C1, C2, C3.
#[test]
declaration scope Test_W107_Matrix_007:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_007:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 8 = 0b000001000; causas activas: C4.
#[test]
declaration scope Test_W107_Matrix_008:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_008:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 9 = 0b000001001; causas activas: C1, C4.
#[test]
declaration scope Test_W107_Matrix_009:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_009:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 10 = 0b000001010; causas activas: C2, C4.
#[test]
declaration scope Test_W107_Matrix_010:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_010:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 11 = 0b000001011; causas activas: C1, C2, C4.
#[test]
declaration scope Test_W107_Matrix_011:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_011:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 12 = 0b000001100; causas activas: C3, C4.
#[test]
declaration scope Test_W107_Matrix_012:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_012:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 13 = 0b000001101; causas activas: C1, C3, C4.
#[test]
declaration scope Test_W107_Matrix_013:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_013:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 14 = 0b000001110; causas activas: C2, C3, C4.
#[test]
declaration scope Test_W107_Matrix_014:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_014:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 15 = 0b000001111; causas activas: C1, C2, C3, C4.
#[test]
declaration scope Test_W107_Matrix_015:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_015:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 16 = 0b000010000; causas activas: C5.
#[test]
declaration scope Test_W107_Matrix_016:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_016:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 17 = 0b000010001; causas activas: C1, C5.
#[test]
declaration scope Test_W107_Matrix_017:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_017:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 18 = 0b000010010; causas activas: C2, C5.
#[test]
declaration scope Test_W107_Matrix_018:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_018:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 19 = 0b000010011; causas activas: C1, C2, C5.
#[test]
declaration scope Test_W107_Matrix_019:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_019:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 20 = 0b000010100; causas activas: C3, C5.
#[test]
declaration scope Test_W107_Matrix_020:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_020:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 21 = 0b000010101; causas activas: C1, C3, C5.
#[test]
declaration scope Test_W107_Matrix_021:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_021:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 22 = 0b000010110; causas activas: C2, C3, C5.
#[test]
declaration scope Test_W107_Matrix_022:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_022:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 23 = 0b000010111; causas activas: C1, C2, C3, C5.
#[test]
declaration scope Test_W107_Matrix_023:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_023:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 24 = 0b000011000; causas activas: C4, C5.
#[test]
declaration scope Test_W107_Matrix_024:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_024:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 25 = 0b000011001; causas activas: C1, C4, C5.
#[test]
declaration scope Test_W107_Matrix_025:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_025:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 26 = 0b000011010; causas activas: C2, C4, C5.
#[test]
declaration scope Test_W107_Matrix_026:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_026:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 27 = 0b000011011; causas activas: C1, C2, C4, C5.
#[test]
declaration scope Test_W107_Matrix_027:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_027:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 28 = 0b000011100; causas activas: C3, C4, C5.
#[test]
declaration scope Test_W107_Matrix_028:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_028:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 29 = 0b000011101; causas activas: C1, C3, C4, C5.
#[test]
declaration scope Test_W107_Matrix_029:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_029:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 30 = 0b000011110; causas activas: C2, C3, C4, C5.
#[test]
declaration scope Test_W107_Matrix_030:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_030:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 31 = 0b000011111; causas activas: C1, C2, C3, C4, C5.
#[test]
declaration scope Test_W107_Matrix_031:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_031:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 32 = 0b000100000; causas activas: C6.
#[test]
declaration scope Test_W107_Matrix_032:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_032:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 33 = 0b000100001; causas activas: C1, C6.
#[test]
declaration scope Test_W107_Matrix_033:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_033:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 34 = 0b000100010; causas activas: C2, C6.
#[test]
declaration scope Test_W107_Matrix_034:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_034:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 35 = 0b000100011; causas activas: C1, C2, C6.
#[test]
declaration scope Test_W107_Matrix_035:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_035:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 36 = 0b000100100; causas activas: C3, C6.
#[test]
declaration scope Test_W107_Matrix_036:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_036:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 37 = 0b000100101; causas activas: C1, C3, C6.
#[test]
declaration scope Test_W107_Matrix_037:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_037:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 38 = 0b000100110; causas activas: C2, C3, C6.
#[test]
declaration scope Test_W107_Matrix_038:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_038:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 39 = 0b000100111; causas activas: C1, C2, C3, C6.
#[test]
declaration scope Test_W107_Matrix_039:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_039:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 40 = 0b000101000; causas activas: C4, C6.
#[test]
declaration scope Test_W107_Matrix_040:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_040:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 41 = 0b000101001; causas activas: C1, C4, C6.
#[test]
declaration scope Test_W107_Matrix_041:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_041:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 42 = 0b000101010; causas activas: C2, C4, C6.
#[test]
declaration scope Test_W107_Matrix_042:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_042:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 43 = 0b000101011; causas activas: C1, C2, C4, C6.
#[test]
declaration scope Test_W107_Matrix_043:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_043:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 44 = 0b000101100; causas activas: C3, C4, C6.
#[test]
declaration scope Test_W107_Matrix_044:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_044:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 45 = 0b000101101; causas activas: C1, C3, C4, C6.
#[test]
declaration scope Test_W107_Matrix_045:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_045:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 46 = 0b000101110; causas activas: C2, C3, C4, C6.
#[test]
declaration scope Test_W107_Matrix_046:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_046:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 47 = 0b000101111; causas activas: C1, C2, C3, C4, C6.
#[test]
declaration scope Test_W107_Matrix_047:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_047:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 48 = 0b000110000; causas activas: C5, C6.
#[test]
declaration scope Test_W107_Matrix_048:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_048:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 49 = 0b000110001; causas activas: C1, C5, C6.
#[test]
declaration scope Test_W107_Matrix_049:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_049:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 50 = 0b000110010; causas activas: C2, C5, C6.
#[test]
declaration scope Test_W107_Matrix_050:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_050:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 51 = 0b000110011; causas activas: C1, C2, C5, C6.
#[test]
declaration scope Test_W107_Matrix_051:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_051:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 52 = 0b000110100; causas activas: C3, C5, C6.
#[test]
declaration scope Test_W107_Matrix_052:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_052:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 53 = 0b000110101; causas activas: C1, C3, C5, C6.
#[test]
declaration scope Test_W107_Matrix_053:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_053:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 54 = 0b000110110; causas activas: C2, C3, C5, C6.
#[test]
declaration scope Test_W107_Matrix_054:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_054:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 55 = 0b000110111; causas activas: C1, C2, C3, C5, C6.
#[test]
declaration scope Test_W107_Matrix_055:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_055:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 56 = 0b000111000; causas activas: C4, C5, C6.
#[test]
declaration scope Test_W107_Matrix_056:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_056:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 57 = 0b000111001; causas activas: C1, C4, C5, C6.
#[test]
declaration scope Test_W107_Matrix_057:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_057:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 58 = 0b000111010; causas activas: C2, C4, C5, C6.
#[test]
declaration scope Test_W107_Matrix_058:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_058:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 59 = 0b000111011; causas activas: C1, C2, C4, C5, C6.
#[test]
declaration scope Test_W107_Matrix_059:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_059:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 60 = 0b000111100; causas activas: C3, C4, C5, C6.
#[test]
declaration scope Test_W107_Matrix_060:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_060:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 61 = 0b000111101; causas activas: C1, C3, C4, C5, C6.
#[test]
declaration scope Test_W107_Matrix_061:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_061:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 62 = 0b000111110; causas activas: C2, C3, C4, C5, C6.
#[test]
declaration scope Test_W107_Matrix_062:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_062:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 63 = 0b000111111; causas activas: C1, C2, C3, C4, C5, C6.
#[test]
declaration scope Test_W107_Matrix_063:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_063:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 64 = 0b001000000; causas activas: C7.
#[test]
declaration scope Test_W107_Matrix_064:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_064:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 65 = 0b001000001; causas activas: C1, C7.
#[test]
declaration scope Test_W107_Matrix_065:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_065:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 66 = 0b001000010; causas activas: C2, C7.
#[test]
declaration scope Test_W107_Matrix_066:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_066:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 67 = 0b001000011; causas activas: C1, C2, C7.
#[test]
declaration scope Test_W107_Matrix_067:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_067:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 68 = 0b001000100; causas activas: C3, C7.
#[test]
declaration scope Test_W107_Matrix_068:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_068:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 69 = 0b001000101; causas activas: C1, C3, C7.
#[test]
declaration scope Test_W107_Matrix_069:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_069:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 70 = 0b001000110; causas activas: C2, C3, C7.
#[test]
declaration scope Test_W107_Matrix_070:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_070:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 71 = 0b001000111; causas activas: C1, C2, C3, C7.
#[test]
declaration scope Test_W107_Matrix_071:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_071:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 72 = 0b001001000; causas activas: C4, C7.
#[test]
declaration scope Test_W107_Matrix_072:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_072:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 73 = 0b001001001; causas activas: C1, C4, C7.
#[test]
declaration scope Test_W107_Matrix_073:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_073:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 74 = 0b001001010; causas activas: C2, C4, C7.
#[test]
declaration scope Test_W107_Matrix_074:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_074:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 75 = 0b001001011; causas activas: C1, C2, C4, C7.
#[test]
declaration scope Test_W107_Matrix_075:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_075:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 76 = 0b001001100; causas activas: C3, C4, C7.
#[test]
declaration scope Test_W107_Matrix_076:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_076:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 77 = 0b001001101; causas activas: C1, C3, C4, C7.
#[test]
declaration scope Test_W107_Matrix_077:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_077:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 78 = 0b001001110; causas activas: C2, C3, C4, C7.
#[test]
declaration scope Test_W107_Matrix_078:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_078:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 79 = 0b001001111; causas activas: C1, C2, C3, C4, C7.
#[test]
declaration scope Test_W107_Matrix_079:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_079:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 80 = 0b001010000; causas activas: C5, C7.
#[test]
declaration scope Test_W107_Matrix_080:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_080:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 81 = 0b001010001; causas activas: C1, C5, C7.
#[test]
declaration scope Test_W107_Matrix_081:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_081:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 82 = 0b001010010; causas activas: C2, C5, C7.
#[test]
declaration scope Test_W107_Matrix_082:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_082:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 83 = 0b001010011; causas activas: C1, C2, C5, C7.
#[test]
declaration scope Test_W107_Matrix_083:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_083:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 84 = 0b001010100; causas activas: C3, C5, C7.
#[test]
declaration scope Test_W107_Matrix_084:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_084:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 85 = 0b001010101; causas activas: C1, C3, C5, C7.
#[test]
declaration scope Test_W107_Matrix_085:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_085:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 86 = 0b001010110; causas activas: C2, C3, C5, C7.
#[test]
declaration scope Test_W107_Matrix_086:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_086:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 87 = 0b001010111; causas activas: C1, C2, C3, C5, C7.
#[test]
declaration scope Test_W107_Matrix_087:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_087:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 88 = 0b001011000; causas activas: C4, C5, C7.
#[test]
declaration scope Test_W107_Matrix_088:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_088:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 89 = 0b001011001; causas activas: C1, C4, C5, C7.
#[test]
declaration scope Test_W107_Matrix_089:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_089:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 90 = 0b001011010; causas activas: C2, C4, C5, C7.
#[test]
declaration scope Test_W107_Matrix_090:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_090:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 91 = 0b001011011; causas activas: C1, C2, C4, C5, C7.
#[test]
declaration scope Test_W107_Matrix_091:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_091:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 92 = 0b001011100; causas activas: C3, C4, C5, C7.
#[test]
declaration scope Test_W107_Matrix_092:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_092:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 93 = 0b001011101; causas activas: C1, C3, C4, C5, C7.
#[test]
declaration scope Test_W107_Matrix_093:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_093:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 94 = 0b001011110; causas activas: C2, C3, C4, C5, C7.
#[test]
declaration scope Test_W107_Matrix_094:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_094:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 95 = 0b001011111; causas activas: C1, C2, C3, C4, C5, C7.
#[test]
declaration scope Test_W107_Matrix_095:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_095:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 96 = 0b001100000; causas activas: C6, C7.
#[test]
declaration scope Test_W107_Matrix_096:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_096:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 97 = 0b001100001; causas activas: C1, C6, C7.
#[test]
declaration scope Test_W107_Matrix_097:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_097:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 98 = 0b001100010; causas activas: C2, C6, C7.
#[test]
declaration scope Test_W107_Matrix_098:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_098:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 99 = 0b001100011; causas activas: C1, C2, C6, C7.
#[test]
declaration scope Test_W107_Matrix_099:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_099:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 100 = 0b001100100; causas activas: C3, C6, C7.
#[test]
declaration scope Test_W107_Matrix_100:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_100:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 101 = 0b001100101; causas activas: C1, C3, C6, C7.
#[test]
declaration scope Test_W107_Matrix_101:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_101:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 102 = 0b001100110; causas activas: C2, C3, C6, C7.
#[test]
declaration scope Test_W107_Matrix_102:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_102:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 103 = 0b001100111; causas activas: C1, C2, C3, C6, C7.
#[test]
declaration scope Test_W107_Matrix_103:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_103:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 104 = 0b001101000; causas activas: C4, C6, C7.
#[test]
declaration scope Test_W107_Matrix_104:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_104:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 105 = 0b001101001; causas activas: C1, C4, C6, C7.
#[test]
declaration scope Test_W107_Matrix_105:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_105:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 106 = 0b001101010; causas activas: C2, C4, C6, C7.
#[test]
declaration scope Test_W107_Matrix_106:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_106:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 107 = 0b001101011; causas activas: C1, C2, C4, C6, C7.
#[test]
declaration scope Test_W107_Matrix_107:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_107:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 108 = 0b001101100; causas activas: C3, C4, C6, C7.
#[test]
declaration scope Test_W107_Matrix_108:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_108:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 109 = 0b001101101; causas activas: C1, C3, C4, C6, C7.
#[test]
declaration scope Test_W107_Matrix_109:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_109:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 110 = 0b001101110; causas activas: C2, C3, C4, C6, C7.
#[test]
declaration scope Test_W107_Matrix_110:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_110:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 111 = 0b001101111; causas activas: C1, C2, C3, C4, C6, C7.
#[test]
declaration scope Test_W107_Matrix_111:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_111:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 112 = 0b001110000; causas activas: C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_112:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_112:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 113 = 0b001110001; causas activas: C1, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_113:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_113:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 114 = 0b001110010; causas activas: C2, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_114:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_114:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 115 = 0b001110011; causas activas: C1, C2, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_115:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_115:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 116 = 0b001110100; causas activas: C3, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_116:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_116:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 117 = 0b001110101; causas activas: C1, C3, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_117:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_117:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 118 = 0b001110110; causas activas: C2, C3, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_118:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_118:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 119 = 0b001110111; causas activas: C1, C2, C3, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_119:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_119:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 120 = 0b001111000; causas activas: C4, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_120:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_120:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 121 = 0b001111001; causas activas: C1, C4, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_121:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_121:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 122 = 0b001111010; causas activas: C2, C4, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_122:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_122:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 123 = 0b001111011; causas activas: C1, C2, C4, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_123:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_123:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 124 = 0b001111100; causas activas: C3, C4, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_124:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_124:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 125 = 0b001111101; causas activas: C1, C3, C4, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_125:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_125:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 126 = 0b001111110; causas activas: C2, C3, C4, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_126:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_126:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 127 = 0b001111111; causas activas: C1, C2, C3, C4, C5, C6, C7.
#[test]
declaration scope Test_W107_Matrix_127:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_127:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 128 = 0b010000000; causas activas: C8.
#[test]
declaration scope Test_W107_Matrix_128:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_128:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 129 = 0b010000001; causas activas: C1, C8.
#[test]
declaration scope Test_W107_Matrix_129:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_129:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 130 = 0b010000010; causas activas: C2, C8.
#[test]
declaration scope Test_W107_Matrix_130:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_130:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 131 = 0b010000011; causas activas: C1, C2, C8.
#[test]
declaration scope Test_W107_Matrix_131:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_131:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 132 = 0b010000100; causas activas: C3, C8.
#[test]
declaration scope Test_W107_Matrix_132:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_132:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 133 = 0b010000101; causas activas: C1, C3, C8.
#[test]
declaration scope Test_W107_Matrix_133:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_133:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 134 = 0b010000110; causas activas: C2, C3, C8.
#[test]
declaration scope Test_W107_Matrix_134:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_134:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 135 = 0b010000111; causas activas: C1, C2, C3, C8.
#[test]
declaration scope Test_W107_Matrix_135:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_135:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 136 = 0b010001000; causas activas: C4, C8.
#[test]
declaration scope Test_W107_Matrix_136:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_136:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 137 = 0b010001001; causas activas: C1, C4, C8.
#[test]
declaration scope Test_W107_Matrix_137:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_137:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 138 = 0b010001010; causas activas: C2, C4, C8.
#[test]
declaration scope Test_W107_Matrix_138:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_138:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 139 = 0b010001011; causas activas: C1, C2, C4, C8.
#[test]
declaration scope Test_W107_Matrix_139:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_139:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 140 = 0b010001100; causas activas: C3, C4, C8.
#[test]
declaration scope Test_W107_Matrix_140:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_140:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 141 = 0b010001101; causas activas: C1, C3, C4, C8.
#[test]
declaration scope Test_W107_Matrix_141:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_141:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 142 = 0b010001110; causas activas: C2, C3, C4, C8.
#[test]
declaration scope Test_W107_Matrix_142:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_142:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 143 = 0b010001111; causas activas: C1, C2, C3, C4, C8.
#[test]
declaration scope Test_W107_Matrix_143:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_143:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 144 = 0b010010000; causas activas: C5, C8.
#[test]
declaration scope Test_W107_Matrix_144:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_144:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 145 = 0b010010001; causas activas: C1, C5, C8.
#[test]
declaration scope Test_W107_Matrix_145:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_145:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 146 = 0b010010010; causas activas: C2, C5, C8.
#[test]
declaration scope Test_W107_Matrix_146:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_146:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 147 = 0b010010011; causas activas: C1, C2, C5, C8.
#[test]
declaration scope Test_W107_Matrix_147:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_147:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 148 = 0b010010100; causas activas: C3, C5, C8.
#[test]
declaration scope Test_W107_Matrix_148:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_148:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 149 = 0b010010101; causas activas: C1, C3, C5, C8.
#[test]
declaration scope Test_W107_Matrix_149:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_149:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 150 = 0b010010110; causas activas: C2, C3, C5, C8.
#[test]
declaration scope Test_W107_Matrix_150:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_150:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 151 = 0b010010111; causas activas: C1, C2, C3, C5, C8.
#[test]
declaration scope Test_W107_Matrix_151:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_151:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 152 = 0b010011000; causas activas: C4, C5, C8.
#[test]
declaration scope Test_W107_Matrix_152:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_152:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 153 = 0b010011001; causas activas: C1, C4, C5, C8.
#[test]
declaration scope Test_W107_Matrix_153:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_153:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 154 = 0b010011010; causas activas: C2, C4, C5, C8.
#[test]
declaration scope Test_W107_Matrix_154:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_154:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 155 = 0b010011011; causas activas: C1, C2, C4, C5, C8.
#[test]
declaration scope Test_W107_Matrix_155:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_155:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 156 = 0b010011100; causas activas: C3, C4, C5, C8.
#[test]
declaration scope Test_W107_Matrix_156:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_156:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 157 = 0b010011101; causas activas: C1, C3, C4, C5, C8.
#[test]
declaration scope Test_W107_Matrix_157:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_157:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 158 = 0b010011110; causas activas: C2, C3, C4, C5, C8.
#[test]
declaration scope Test_W107_Matrix_158:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_158:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 159 = 0b010011111; causas activas: C1, C2, C3, C4, C5, C8.
#[test]
declaration scope Test_W107_Matrix_159:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_159:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 160 = 0b010100000; causas activas: C6, C8.
#[test]
declaration scope Test_W107_Matrix_160:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_160:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 161 = 0b010100001; causas activas: C1, C6, C8.
#[test]
declaration scope Test_W107_Matrix_161:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_161:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 162 = 0b010100010; causas activas: C2, C6, C8.
#[test]
declaration scope Test_W107_Matrix_162:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_162:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 163 = 0b010100011; causas activas: C1, C2, C6, C8.
#[test]
declaration scope Test_W107_Matrix_163:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_163:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 164 = 0b010100100; causas activas: C3, C6, C8.
#[test]
declaration scope Test_W107_Matrix_164:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_164:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 165 = 0b010100101; causas activas: C1, C3, C6, C8.
#[test]
declaration scope Test_W107_Matrix_165:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_165:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 166 = 0b010100110; causas activas: C2, C3, C6, C8.
#[test]
declaration scope Test_W107_Matrix_166:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_166:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 167 = 0b010100111; causas activas: C1, C2, C3, C6, C8.
#[test]
declaration scope Test_W107_Matrix_167:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_167:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 168 = 0b010101000; causas activas: C4, C6, C8.
#[test]
declaration scope Test_W107_Matrix_168:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_168:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 169 = 0b010101001; causas activas: C1, C4, C6, C8.
#[test]
declaration scope Test_W107_Matrix_169:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_169:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 170 = 0b010101010; causas activas: C2, C4, C6, C8.
#[test]
declaration scope Test_W107_Matrix_170:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_170:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 171 = 0b010101011; causas activas: C1, C2, C4, C6, C8.
#[test]
declaration scope Test_W107_Matrix_171:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_171:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 172 = 0b010101100; causas activas: C3, C4, C6, C8.
#[test]
declaration scope Test_W107_Matrix_172:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_172:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 173 = 0b010101101; causas activas: C1, C3, C4, C6, C8.
#[test]
declaration scope Test_W107_Matrix_173:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_173:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 174 = 0b010101110; causas activas: C2, C3, C4, C6, C8.
#[test]
declaration scope Test_W107_Matrix_174:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_174:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 175 = 0b010101111; causas activas: C1, C2, C3, C4, C6, C8.
#[test]
declaration scope Test_W107_Matrix_175:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_175:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 176 = 0b010110000; causas activas: C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_176:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_176:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 177 = 0b010110001; causas activas: C1, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_177:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_177:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 178 = 0b010110010; causas activas: C2, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_178:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_178:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 179 = 0b010110011; causas activas: C1, C2, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_179:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_179:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 180 = 0b010110100; causas activas: C3, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_180:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_180:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 181 = 0b010110101; causas activas: C1, C3, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_181:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_181:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 182 = 0b010110110; causas activas: C2, C3, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_182:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_182:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 183 = 0b010110111; causas activas: C1, C2, C3, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_183:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_183:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 184 = 0b010111000; causas activas: C4, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_184:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_184:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 185 = 0b010111001; causas activas: C1, C4, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_185:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_185:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 186 = 0b010111010; causas activas: C2, C4, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_186:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_186:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 187 = 0b010111011; causas activas: C1, C2, C4, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_187:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_187:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 188 = 0b010111100; causas activas: C3, C4, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_188:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_188:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 189 = 0b010111101; causas activas: C1, C3, C4, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_189:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_189:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 190 = 0b010111110; causas activas: C2, C3, C4, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_190:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_190:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 191 = 0b010111111; causas activas: C1, C2, C3, C4, C5, C6, C8.
#[test]
declaration scope Test_W107_Matrix_191:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_191:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 192 = 0b011000000; causas activas: C7, C8.
#[test]
declaration scope Test_W107_Matrix_192:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_192:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 193 = 0b011000001; causas activas: C1, C7, C8.
#[test]
declaration scope Test_W107_Matrix_193:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_193:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 194 = 0b011000010; causas activas: C2, C7, C8.
#[test]
declaration scope Test_W107_Matrix_194:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_194:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 195 = 0b011000011; causas activas: C1, C2, C7, C8.
#[test]
declaration scope Test_W107_Matrix_195:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_195:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 196 = 0b011000100; causas activas: C3, C7, C8.
#[test]
declaration scope Test_W107_Matrix_196:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_196:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 197 = 0b011000101; causas activas: C1, C3, C7, C8.
#[test]
declaration scope Test_W107_Matrix_197:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_197:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 198 = 0b011000110; causas activas: C2, C3, C7, C8.
#[test]
declaration scope Test_W107_Matrix_198:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_198:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 199 = 0b011000111; causas activas: C1, C2, C3, C7, C8.
#[test]
declaration scope Test_W107_Matrix_199:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_199:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 200 = 0b011001000; causas activas: C4, C7, C8.
#[test]
declaration scope Test_W107_Matrix_200:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_200:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 201 = 0b011001001; causas activas: C1, C4, C7, C8.
#[test]
declaration scope Test_W107_Matrix_201:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_201:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 202 = 0b011001010; causas activas: C2, C4, C7, C8.
#[test]
declaration scope Test_W107_Matrix_202:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_202:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 203 = 0b011001011; causas activas: C1, C2, C4, C7, C8.
#[test]
declaration scope Test_W107_Matrix_203:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_203:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 204 = 0b011001100; causas activas: C3, C4, C7, C8.
#[test]
declaration scope Test_W107_Matrix_204:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_204:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 205 = 0b011001101; causas activas: C1, C3, C4, C7, C8.
#[test]
declaration scope Test_W107_Matrix_205:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_205:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 206 = 0b011001110; causas activas: C2, C3, C4, C7, C8.
#[test]
declaration scope Test_W107_Matrix_206:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_206:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 207 = 0b011001111; causas activas: C1, C2, C3, C4, C7, C8.
#[test]
declaration scope Test_W107_Matrix_207:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_207:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 208 = 0b011010000; causas activas: C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_208:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_208:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 209 = 0b011010001; causas activas: C1, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_209:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_209:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 210 = 0b011010010; causas activas: C2, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_210:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_210:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 211 = 0b011010011; causas activas: C1, C2, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_211:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_211:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 212 = 0b011010100; causas activas: C3, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_212:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_212:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 213 = 0b011010101; causas activas: C1, C3, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_213:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_213:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 214 = 0b011010110; causas activas: C2, C3, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_214:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_214:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 215 = 0b011010111; causas activas: C1, C2, C3, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_215:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_215:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 216 = 0b011011000; causas activas: C4, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_216:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_216:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 217 = 0b011011001; causas activas: C1, C4, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_217:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_217:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 218 = 0b011011010; causas activas: C2, C4, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_218:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_218:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 219 = 0b011011011; causas activas: C1, C2, C4, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_219:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_219:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 220 = 0b011011100; causas activas: C3, C4, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_220:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_220:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 221 = 0b011011101; causas activas: C1, C3, C4, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_221:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_221:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 222 = 0b011011110; causas activas: C2, C3, C4, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_222:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_222:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 223 = 0b011011111; causas activas: C1, C2, C3, C4, C5, C7, C8.
#[test]
declaration scope Test_W107_Matrix_223:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_223:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 224 = 0b011100000; causas activas: C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_224:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_224:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 225 = 0b011100001; causas activas: C1, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_225:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_225:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 226 = 0b011100010; causas activas: C2, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_226:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_226:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 227 = 0b011100011; causas activas: C1, C2, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_227:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_227:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 228 = 0b011100100; causas activas: C3, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_228:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_228:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 229 = 0b011100101; causas activas: C1, C3, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_229:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_229:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 230 = 0b011100110; causas activas: C2, C3, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_230:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_230:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 231 = 0b011100111; causas activas: C1, C2, C3, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_231:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_231:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 232 = 0b011101000; causas activas: C4, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_232:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_232:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 233 = 0b011101001; causas activas: C1, C4, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_233:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_233:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 234 = 0b011101010; causas activas: C2, C4, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_234:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_234:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 235 = 0b011101011; causas activas: C1, C2, C4, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_235:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_235:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 236 = 0b011101100; causas activas: C3, C4, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_236:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_236:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 237 = 0b011101101; causas activas: C1, C3, C4, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_237:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_237:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 238 = 0b011101110; causas activas: C2, C3, C4, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_238:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_238:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 239 = 0b011101111; causas activas: C1, C2, C3, C4, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_239:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_239:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 240 = 0b011110000; causas activas: C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_240:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_240:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 241 = 0b011110001; causas activas: C1, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_241:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_241:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 242 = 0b011110010; causas activas: C2, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_242:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_242:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 243 = 0b011110011; causas activas: C1, C2, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_243:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_243:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 244 = 0b011110100; causas activas: C3, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_244:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_244:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 245 = 0b011110101; causas activas: C1, C3, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_245:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_245:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 246 = 0b011110110; causas activas: C2, C3, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_246:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_246:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 247 = 0b011110111; causas activas: C1, C2, C3, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_247:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_247:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 248 = 0b011111000; causas activas: C4, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_248:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_248:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 249 = 0b011111001; causas activas: C1, C4, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_249:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_249:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 250 = 0b011111010; causas activas: C2, C4, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_250:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_250:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 251 = 0b011111011; causas activas: C1, C2, C4, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_251:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_251:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 252 = 0b011111100; causas activas: C3, C4, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_252:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_252:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 253 = 0b011111101; causas activas: C1, C3, C4, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_253:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_253:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 254 = 0b011111110; causas activas: C2, C3, C4, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_254:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_254:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 255 = 0b011111111; causas activas: C1, C2, C3, C4, C5, C6, C7, C8.
#[test]
declaration scope Test_W107_Matrix_255:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_255:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 256 = 0b100000000; causas activas: C9.
#[test]
declaration scope Test_W107_Matrix_256:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_256:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 257 = 0b100000001; causas activas: C1, C9.
#[test]
declaration scope Test_W107_Matrix_257:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_257:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 258 = 0b100000010; causas activas: C2, C9.
#[test]
declaration scope Test_W107_Matrix_258:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_258:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 259 = 0b100000011; causas activas: C1, C2, C9.
#[test]
declaration scope Test_W107_Matrix_259:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_259:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 260 = 0b100000100; causas activas: C3, C9.
#[test]
declaration scope Test_W107_Matrix_260:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_260:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 261 = 0b100000101; causas activas: C1, C3, C9.
#[test]
declaration scope Test_W107_Matrix_261:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_261:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 262 = 0b100000110; causas activas: C2, C3, C9.
#[test]
declaration scope Test_W107_Matrix_262:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_262:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 263 = 0b100000111; causas activas: C1, C2, C3, C9.
#[test]
declaration scope Test_W107_Matrix_263:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_263:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 264 = 0b100001000; causas activas: C4, C9.
#[test]
declaration scope Test_W107_Matrix_264:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_264:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 265 = 0b100001001; causas activas: C1, C4, C9.
#[test]
declaration scope Test_W107_Matrix_265:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_265:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 266 = 0b100001010; causas activas: C2, C4, C9.
#[test]
declaration scope Test_W107_Matrix_266:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_266:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 267 = 0b100001011; causas activas: C1, C2, C4, C9.
#[test]
declaration scope Test_W107_Matrix_267:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_267:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 268 = 0b100001100; causas activas: C3, C4, C9.
#[test]
declaration scope Test_W107_Matrix_268:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_268:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 269 = 0b100001101; causas activas: C1, C3, C4, C9.
#[test]
declaration scope Test_W107_Matrix_269:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_269:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 270 = 0b100001110; causas activas: C2, C3, C4, C9.
#[test]
declaration scope Test_W107_Matrix_270:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_270:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 271 = 0b100001111; causas activas: C1, C2, C3, C4, C9.
#[test]
declaration scope Test_W107_Matrix_271:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_271:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 272 = 0b100010000; causas activas: C5, C9.
#[test]
declaration scope Test_W107_Matrix_272:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_272:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 273 = 0b100010001; causas activas: C1, C5, C9.
#[test]
declaration scope Test_W107_Matrix_273:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_273:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 274 = 0b100010010; causas activas: C2, C5, C9.
#[test]
declaration scope Test_W107_Matrix_274:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_274:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 275 = 0b100010011; causas activas: C1, C2, C5, C9.
#[test]
declaration scope Test_W107_Matrix_275:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_275:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 276 = 0b100010100; causas activas: C3, C5, C9.
#[test]
declaration scope Test_W107_Matrix_276:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_276:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 277 = 0b100010101; causas activas: C1, C3, C5, C9.
#[test]
declaration scope Test_W107_Matrix_277:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_277:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 278 = 0b100010110; causas activas: C2, C3, C5, C9.
#[test]
declaration scope Test_W107_Matrix_278:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_278:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 279 = 0b100010111; causas activas: C1, C2, C3, C5, C9.
#[test]
declaration scope Test_W107_Matrix_279:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_279:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 280 = 0b100011000; causas activas: C4, C5, C9.
#[test]
declaration scope Test_W107_Matrix_280:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_280:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 281 = 0b100011001; causas activas: C1, C4, C5, C9.
#[test]
declaration scope Test_W107_Matrix_281:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_281:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 282 = 0b100011010; causas activas: C2, C4, C5, C9.
#[test]
declaration scope Test_W107_Matrix_282:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_282:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 283 = 0b100011011; causas activas: C1, C2, C4, C5, C9.
#[test]
declaration scope Test_W107_Matrix_283:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_283:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 284 = 0b100011100; causas activas: C3, C4, C5, C9.
#[test]
declaration scope Test_W107_Matrix_284:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_284:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 285 = 0b100011101; causas activas: C1, C3, C4, C5, C9.
#[test]
declaration scope Test_W107_Matrix_285:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_285:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 286 = 0b100011110; causas activas: C2, C3, C4, C5, C9.
#[test]
declaration scope Test_W107_Matrix_286:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_286:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 287 = 0b100011111; causas activas: C1, C2, C3, C4, C5, C9.
#[test]
declaration scope Test_W107_Matrix_287:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_287:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 288 = 0b100100000; causas activas: C6, C9.
#[test]
declaration scope Test_W107_Matrix_288:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_288:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 289 = 0b100100001; causas activas: C1, C6, C9.
#[test]
declaration scope Test_W107_Matrix_289:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_289:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 290 = 0b100100010; causas activas: C2, C6, C9.
#[test]
declaration scope Test_W107_Matrix_290:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_290:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 291 = 0b100100011; causas activas: C1, C2, C6, C9.
#[test]
declaration scope Test_W107_Matrix_291:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_291:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 292 = 0b100100100; causas activas: C3, C6, C9.
#[test]
declaration scope Test_W107_Matrix_292:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_292:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 293 = 0b100100101; causas activas: C1, C3, C6, C9.
#[test]
declaration scope Test_W107_Matrix_293:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_293:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 294 = 0b100100110; causas activas: C2, C3, C6, C9.
#[test]
declaration scope Test_W107_Matrix_294:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_294:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 295 = 0b100100111; causas activas: C1, C2, C3, C6, C9.
#[test]
declaration scope Test_W107_Matrix_295:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_295:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 296 = 0b100101000; causas activas: C4, C6, C9.
#[test]
declaration scope Test_W107_Matrix_296:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_296:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 297 = 0b100101001; causas activas: C1, C4, C6, C9.
#[test]
declaration scope Test_W107_Matrix_297:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_297:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 298 = 0b100101010; causas activas: C2, C4, C6, C9.
#[test]
declaration scope Test_W107_Matrix_298:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_298:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 299 = 0b100101011; causas activas: C1, C2, C4, C6, C9.
#[test]
declaration scope Test_W107_Matrix_299:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_299:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 300 = 0b100101100; causas activas: C3, C4, C6, C9.
#[test]
declaration scope Test_W107_Matrix_300:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_300:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 301 = 0b100101101; causas activas: C1, C3, C4, C6, C9.
#[test]
declaration scope Test_W107_Matrix_301:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_301:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 302 = 0b100101110; causas activas: C2, C3, C4, C6, C9.
#[test]
declaration scope Test_W107_Matrix_302:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_302:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 303 = 0b100101111; causas activas: C1, C2, C3, C4, C6, C9.
#[test]
declaration scope Test_W107_Matrix_303:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_303:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 304 = 0b100110000; causas activas: C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_304:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_304:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 305 = 0b100110001; causas activas: C1, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_305:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_305:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 306 = 0b100110010; causas activas: C2, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_306:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_306:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 307 = 0b100110011; causas activas: C1, C2, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_307:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_307:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 308 = 0b100110100; causas activas: C3, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_308:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_308:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 309 = 0b100110101; causas activas: C1, C3, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_309:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_309:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 310 = 0b100110110; causas activas: C2, C3, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_310:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_310:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 311 = 0b100110111; causas activas: C1, C2, C3, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_311:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_311:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 312 = 0b100111000; causas activas: C4, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_312:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_312:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 313 = 0b100111001; causas activas: C1, C4, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_313:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_313:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 314 = 0b100111010; causas activas: C2, C4, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_314:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_314:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 315 = 0b100111011; causas activas: C1, C2, C4, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_315:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_315:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 316 = 0b100111100; causas activas: C3, C4, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_316:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_316:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 317 = 0b100111101; causas activas: C1, C3, C4, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_317:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_317:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 318 = 0b100111110; causas activas: C2, C3, C4, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_318:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_318:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 319 = 0b100111111; causas activas: C1, C2, C3, C4, C5, C6, C9.
#[test]
declaration scope Test_W107_Matrix_319:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_319:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 320 = 0b101000000; causas activas: C7, C9.
#[test]
declaration scope Test_W107_Matrix_320:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_320:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 321 = 0b101000001; causas activas: C1, C7, C9.
#[test]
declaration scope Test_W107_Matrix_321:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_321:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 322 = 0b101000010; causas activas: C2, C7, C9.
#[test]
declaration scope Test_W107_Matrix_322:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_322:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 323 = 0b101000011; causas activas: C1, C2, C7, C9.
#[test]
declaration scope Test_W107_Matrix_323:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_323:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 324 = 0b101000100; causas activas: C3, C7, C9.
#[test]
declaration scope Test_W107_Matrix_324:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_324:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 325 = 0b101000101; causas activas: C1, C3, C7, C9.
#[test]
declaration scope Test_W107_Matrix_325:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_325:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 326 = 0b101000110; causas activas: C2, C3, C7, C9.
#[test]
declaration scope Test_W107_Matrix_326:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_326:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 327 = 0b101000111; causas activas: C1, C2, C3, C7, C9.
#[test]
declaration scope Test_W107_Matrix_327:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_327:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 328 = 0b101001000; causas activas: C4, C7, C9.
#[test]
declaration scope Test_W107_Matrix_328:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_328:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 329 = 0b101001001; causas activas: C1, C4, C7, C9.
#[test]
declaration scope Test_W107_Matrix_329:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_329:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 330 = 0b101001010; causas activas: C2, C4, C7, C9.
#[test]
declaration scope Test_W107_Matrix_330:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_330:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 331 = 0b101001011; causas activas: C1, C2, C4, C7, C9.
#[test]
declaration scope Test_W107_Matrix_331:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_331:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 332 = 0b101001100; causas activas: C3, C4, C7, C9.
#[test]
declaration scope Test_W107_Matrix_332:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_332:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 333 = 0b101001101; causas activas: C1, C3, C4, C7, C9.
#[test]
declaration scope Test_W107_Matrix_333:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_333:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 334 = 0b101001110; causas activas: C2, C3, C4, C7, C9.
#[test]
declaration scope Test_W107_Matrix_334:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_334:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 335 = 0b101001111; causas activas: C1, C2, C3, C4, C7, C9.
#[test]
declaration scope Test_W107_Matrix_335:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_335:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 336 = 0b101010000; causas activas: C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_336:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_336:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 337 = 0b101010001; causas activas: C1, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_337:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_337:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 338 = 0b101010010; causas activas: C2, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_338:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_338:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 339 = 0b101010011; causas activas: C1, C2, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_339:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_339:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 340 = 0b101010100; causas activas: C3, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_340:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_340:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 341 = 0b101010101; causas activas: C1, C3, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_341:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_341:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 342 = 0b101010110; causas activas: C2, C3, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_342:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_342:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 343 = 0b101010111; causas activas: C1, C2, C3, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_343:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_343:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 344 = 0b101011000; causas activas: C4, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_344:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_344:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 345 = 0b101011001; causas activas: C1, C4, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_345:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_345:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 346 = 0b101011010; causas activas: C2, C4, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_346:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_346:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 347 = 0b101011011; causas activas: C1, C2, C4, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_347:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_347:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 348 = 0b101011100; causas activas: C3, C4, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_348:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_348:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 349 = 0b101011101; causas activas: C1, C3, C4, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_349:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_349:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 350 = 0b101011110; causas activas: C2, C3, C4, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_350:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_350:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 351 = 0b101011111; causas activas: C1, C2, C3, C4, C5, C7, C9.
#[test]
declaration scope Test_W107_Matrix_351:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_351:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 352 = 0b101100000; causas activas: C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_352:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_352:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 353 = 0b101100001; causas activas: C1, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_353:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_353:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 354 = 0b101100010; causas activas: C2, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_354:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_354:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 355 = 0b101100011; causas activas: C1, C2, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_355:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_355:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 356 = 0b101100100; causas activas: C3, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_356:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_356:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 357 = 0b101100101; causas activas: C1, C3, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_357:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_357:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 358 = 0b101100110; causas activas: C2, C3, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_358:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_358:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 359 = 0b101100111; causas activas: C1, C2, C3, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_359:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_359:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 360 = 0b101101000; causas activas: C4, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_360:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_360:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 361 = 0b101101001; causas activas: C1, C4, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_361:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_361:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 362 = 0b101101010; causas activas: C2, C4, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_362:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_362:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 363 = 0b101101011; causas activas: C1, C2, C4, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_363:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_363:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 364 = 0b101101100; causas activas: C3, C4, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_364:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_364:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 365 = 0b101101101; causas activas: C1, C3, C4, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_365:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_365:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 366 = 0b101101110; causas activas: C2, C3, C4, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_366:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_366:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 367 = 0b101101111; causas activas: C1, C2, C3, C4, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_367:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_367:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 368 = 0b101110000; causas activas: C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_368:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_368:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 369 = 0b101110001; causas activas: C1, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_369:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_369:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 370 = 0b101110010; causas activas: C2, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_370:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_370:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 371 = 0b101110011; causas activas: C1, C2, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_371:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_371:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 372 = 0b101110100; causas activas: C3, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_372:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_372:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 373 = 0b101110101; causas activas: C1, C3, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_373:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_373:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 374 = 0b101110110; causas activas: C2, C3, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_374:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_374:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 375 = 0b101110111; causas activas: C1, C2, C3, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_375:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_375:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 376 = 0b101111000; causas activas: C4, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_376:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_376:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 377 = 0b101111001; causas activas: C1, C4, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_377:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_377:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 378 = 0b101111010; causas activas: C2, C4, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_378:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_378:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 379 = 0b101111011; causas activas: C1, C2, C4, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_379:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_379:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 380 = 0b101111100; causas activas: C3, C4, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_380:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_380:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 381 = 0b101111101; causas activas: C1, C3, C4, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_381:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_381:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 382 = 0b101111110; causas activas: C2, C3, C4, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_382:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_382:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 383 = 0b101111111; causas activas: C1, C2, C3, C4, C5, C6, C7, C9.
#[test]
declaration scope Test_W107_Matrix_383:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_383:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 384 = 0b110000000; causas activas: C8, C9.
#[test]
declaration scope Test_W107_Matrix_384:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_384:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 385 = 0b110000001; causas activas: C1, C8, C9.
#[test]
declaration scope Test_W107_Matrix_385:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_385:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 386 = 0b110000010; causas activas: C2, C8, C9.
#[test]
declaration scope Test_W107_Matrix_386:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_386:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 387 = 0b110000011; causas activas: C1, C2, C8, C9.
#[test]
declaration scope Test_W107_Matrix_387:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_387:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 388 = 0b110000100; causas activas: C3, C8, C9.
#[test]
declaration scope Test_W107_Matrix_388:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_388:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 389 = 0b110000101; causas activas: C1, C3, C8, C9.
#[test]
declaration scope Test_W107_Matrix_389:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_389:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 390 = 0b110000110; causas activas: C2, C3, C8, C9.
#[test]
declaration scope Test_W107_Matrix_390:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_390:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 391 = 0b110000111; causas activas: C1, C2, C3, C8, C9.
#[test]
declaration scope Test_W107_Matrix_391:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_391:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 392 = 0b110001000; causas activas: C4, C8, C9.
#[test]
declaration scope Test_W107_Matrix_392:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_392:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 393 = 0b110001001; causas activas: C1, C4, C8, C9.
#[test]
declaration scope Test_W107_Matrix_393:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_393:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 394 = 0b110001010; causas activas: C2, C4, C8, C9.
#[test]
declaration scope Test_W107_Matrix_394:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_394:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 395 = 0b110001011; causas activas: C1, C2, C4, C8, C9.
#[test]
declaration scope Test_W107_Matrix_395:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_395:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 396 = 0b110001100; causas activas: C3, C4, C8, C9.
#[test]
declaration scope Test_W107_Matrix_396:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_396:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 397 = 0b110001101; causas activas: C1, C3, C4, C8, C9.
#[test]
declaration scope Test_W107_Matrix_397:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_397:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 398 = 0b110001110; causas activas: C2, C3, C4, C8, C9.
#[test]
declaration scope Test_W107_Matrix_398:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_398:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 399 = 0b110001111; causas activas: C1, C2, C3, C4, C8, C9.
#[test]
declaration scope Test_W107_Matrix_399:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_399:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 400 = 0b110010000; causas activas: C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_400:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_400:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 401 = 0b110010001; causas activas: C1, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_401:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_401:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 402 = 0b110010010; causas activas: C2, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_402:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_402:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 403 = 0b110010011; causas activas: C1, C2, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_403:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_403:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 404 = 0b110010100; causas activas: C3, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_404:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_404:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 405 = 0b110010101; causas activas: C1, C3, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_405:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_405:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 406 = 0b110010110; causas activas: C2, C3, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_406:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_406:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 407 = 0b110010111; causas activas: C1, C2, C3, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_407:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_407:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 408 = 0b110011000; causas activas: C4, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_408:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_408:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 409 = 0b110011001; causas activas: C1, C4, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_409:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_409:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 410 = 0b110011010; causas activas: C2, C4, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_410:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_410:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 411 = 0b110011011; causas activas: C1, C2, C4, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_411:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_411:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 412 = 0b110011100; causas activas: C3, C4, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_412:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_412:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 413 = 0b110011101; causas activas: C1, C3, C4, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_413:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_413:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 414 = 0b110011110; causas activas: C2, C3, C4, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_414:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_414:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 415 = 0b110011111; causas activas: C1, C2, C3, C4, C5, C8, C9.
#[test]
declaration scope Test_W107_Matrix_415:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_415:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 416 = 0b110100000; causas activas: C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_416:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_416:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 417 = 0b110100001; causas activas: C1, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_417:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_417:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 418 = 0b110100010; causas activas: C2, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_418:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_418:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 419 = 0b110100011; causas activas: C1, C2, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_419:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_419:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 420 = 0b110100100; causas activas: C3, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_420:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_420:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 421 = 0b110100101; causas activas: C1, C3, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_421:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_421:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 422 = 0b110100110; causas activas: C2, C3, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_422:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_422:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 423 = 0b110100111; causas activas: C1, C2, C3, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_423:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_423:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 424 = 0b110101000; causas activas: C4, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_424:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_424:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 425 = 0b110101001; causas activas: C1, C4, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_425:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_425:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 426 = 0b110101010; causas activas: C2, C4, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_426:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_426:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 427 = 0b110101011; causas activas: C1, C2, C4, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_427:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_427:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 428 = 0b110101100; causas activas: C3, C4, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_428:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_428:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 429 = 0b110101101; causas activas: C1, C3, C4, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_429:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_429:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 430 = 0b110101110; causas activas: C2, C3, C4, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_430:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_430:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 431 = 0b110101111; causas activas: C1, C2, C3, C4, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_431:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_431:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 432 = 0b110110000; causas activas: C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_432:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_432:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 433 = 0b110110001; causas activas: C1, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_433:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_433:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 434 = 0b110110010; causas activas: C2, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_434:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_434:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 435 = 0b110110011; causas activas: C1, C2, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_435:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_435:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 436 = 0b110110100; causas activas: C3, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_436:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_436:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 437 = 0b110110101; causas activas: C1, C3, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_437:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_437:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 438 = 0b110110110; causas activas: C2, C3, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_438:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_438:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 439 = 0b110110111; causas activas: C1, C2, C3, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_439:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_439:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 440 = 0b110111000; causas activas: C4, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_440:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_440:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 441 = 0b110111001; causas activas: C1, C4, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_441:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_441:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 442 = 0b110111010; causas activas: C2, C4, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_442:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_442:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 443 = 0b110111011; causas activas: C1, C2, C4, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_443:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_443:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 444 = 0b110111100; causas activas: C3, C4, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_444:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_444:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 445 = 0b110111101; causas activas: C1, C3, C4, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_445:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_445:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 446 = 0b110111110; causas activas: C2, C3, C4, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_446:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_446:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 447 = 0b110111111; causas activas: C1, C2, C3, C4, C5, C6, C8, C9.
#[test]
declaration scope Test_W107_Matrix_447:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_447:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 448 = 0b111000000; causas activas: C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_448:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_448:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 449 = 0b111000001; causas activas: C1, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_449:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_449:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 450 = 0b111000010; causas activas: C2, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_450:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_450:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 451 = 0b111000011; causas activas: C1, C2, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_451:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_451:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 452 = 0b111000100; causas activas: C3, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_452:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_452:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 453 = 0b111000101; causas activas: C1, C3, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_453:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_453:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 454 = 0b111000110; causas activas: C2, C3, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_454:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_454:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 455 = 0b111000111; causas activas: C1, C2, C3, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_455:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_455:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 456 = 0b111001000; causas activas: C4, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_456:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_456:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 457 = 0b111001001; causas activas: C1, C4, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_457:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_457:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 458 = 0b111001010; causas activas: C2, C4, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_458:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_458:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 459 = 0b111001011; causas activas: C1, C2, C4, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_459:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_459:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 460 = 0b111001100; causas activas: C3, C4, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_460:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_460:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 461 = 0b111001101; causas activas: C1, C3, C4, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_461:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_461:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 462 = 0b111001110; causas activas: C2, C3, C4, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_462:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_462:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 463 = 0b111001111; causas activas: C1, C2, C3, C4, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_463:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_463:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 464 = 0b111010000; causas activas: C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_464:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_464:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 465 = 0b111010001; causas activas: C1, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_465:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_465:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 466 = 0b111010010; causas activas: C2, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_466:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_466:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 467 = 0b111010011; causas activas: C1, C2, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_467:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_467:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 468 = 0b111010100; causas activas: C3, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_468:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_468:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 469 = 0b111010101; causas activas: C1, C3, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_469:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_469:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 470 = 0b111010110; causas activas: C2, C3, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_470:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_470:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 471 = 0b111010111; causas activas: C1, C2, C3, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_471:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_471:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 472 = 0b111011000; causas activas: C4, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_472:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_472:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 473 = 0b111011001; causas activas: C1, C4, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_473:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_473:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 474 = 0b111011010; causas activas: C2, C4, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_474:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_474:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 475 = 0b111011011; causas activas: C1, C2, C4, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_475:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_475:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 476 = 0b111011100; causas activas: C3, C4, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_476:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_476:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 477 = 0b111011101; causas activas: C1, C3, C4, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_477:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_477:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 478 = 0b111011110; causas activas: C2, C3, C4, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_478:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_478:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 479 = 0b111011111; causas activas: C1, C2, C3, C4, C5, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_479:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_479:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 480 = 0b111100000; causas activas: C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_480:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_480:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 481 = 0b111100001; causas activas: C1, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_481:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_481:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 482 = 0b111100010; causas activas: C2, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_482:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_482:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 483 = 0b111100011; causas activas: C1, C2, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_483:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_483:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 484 = 0b111100100; causas activas: C3, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_484:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_484:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 485 = 0b111100101; causas activas: C1, C3, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_485:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_485:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 486 = 0b111100110; causas activas: C2, C3, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_486:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_486:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 487 = 0b111100111; causas activas: C1, C2, C3, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_487:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_487:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 488 = 0b111101000; causas activas: C4, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_488:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_488:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 489 = 0b111101001; causas activas: C1, C4, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_489:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_489:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 490 = 0b111101010; causas activas: C2, C4, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_490:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_490:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 491 = 0b111101011; causas activas: C1, C2, C4, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_491:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_491:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 492 = 0b111101100; causas activas: C3, C4, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_492:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_492:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 493 = 0b111101101; causas activas: C1, C3, C4, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_493:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_493:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 494 = 0b111101110; causas activas: C2, C3, C4, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_494:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_494:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 495 = 0b111101111; causas activas: C1, C2, C3, C4, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_495:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_495:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 496 = 0b111110000; causas activas: C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_496:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_496:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 497 = 0b111110001; causas activas: C1, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_497:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_497:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 498 = 0b111110010; causas activas: C2, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_498:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_498:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 499 = 0b111110011; causas activas: C1, C2, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_499:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_499:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 500 = 0b111110100; causas activas: C3, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_500:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_500:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 501 = 0b111110101; causas activas: C1, C3, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_501:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_501:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 502 = 0b111110110; causas activas: C2, C3, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_502:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_502:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 503 = 0b111110111; causas activas: C1, C2, C3, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_503:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_503:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 504 = 0b111111000; causas activas: C4, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_504:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_504:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 505 = 0b111111001; causas activas: C1, C4, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_505:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_505:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 506 = 0b111111010; causas activas: C2, C4, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_506:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_506:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 507 = 0b111111011; causas activas: C1, C2, C4, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_507:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_507:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 508 = 0b111111100; causas activas: C3, C4, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_508:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_508:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 509 = 0b111111101; causas activas: C1, C3, C4, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_509:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_509:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 510 = 0b111111110; causas activas: C2, C3, C4, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_510:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_510:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
```catala
# máscara 511 = 0b111111111; causas activas: C1, C2, C3, C4, C5, C6, C7, C8, C9.
#[test]
declaration scope Test_W107_Matrix_511:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Matrix_511:
  definition result.determines_any_activity_under_direct_estimation equals true
  definition result.prior_year_non_agricultural_gross_income equals $250,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $125,000.01
  definition result.prior_year_agricultural_gross_income equals $250,000.01
  definition result.prior_year_purchases_volume equals $250,000.01
  definition result.activities_performed_outside_tax_scope equals true
  definition result.waives_objective_estimation equals true
  definition result.waives_or_is_excluded_from_vat_special_regime equals true
  definition result.attribution_entity_has_non_individual_member equals true
  assertion result.objective_estimation_applies = false
```
## 8. Límites transitorios del ejercicio: las cifras del cuerpo del art. 31 quedan desplazadas

La duda está escalada en `docs/ADR/037-duda-oracle-limites-transitorios-w1-07.md`. La lista
`boundary_thresholds` del ticket en
`docs/WAVE1_BACKLOG.json` recoge `$75,000.00`, `$150,000.00` y `$250,000.00`, que son las magnitudes
del **cuerpo** del art. 31.1.3.b) a’), del párrafo segundo y de la letra c). Para el período
impositivo 2026 la DT 32.a, en la redacción que le dio el art. 2.3 del Real Decreto-ley 43/2026 con
efectos 1 de enero de 2026, fija esas tres magnitudes en 250.000, 125.000 y 250.000 euros y declara
la escala aplicable a «los ejercicios 2016 a 2027». Este Oracle congela la lectura de la norma
fijada, que es la única que `sources/` sostiene para 2026, y estos seis casos son su consecuencia:
importes que el cuerpo del artículo excluiría y que la DT 32.a **no** excluye.

```catala
# $150,000.00 supera la cifra del cuerpo del art. 31.1.3.b) a’) y no la de la DT 32.a ($250,000.00).
#[test]
declaration scope Test_W107_Transitory_Non_Agricultural_At_Statutory:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Transitory_Non_Agricultural_At_Statutory:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $150,000.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
# un céntimo por encima de la cifra del cuerpo: sigue por debajo de 250.000.
#[test]
declaration scope Test_W107_Transitory_Non_Agricultural_Above_Statutory:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Transitory_Non_Agricultural_Above_Statutory:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $150,000.01
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
# el párrafo segundo del art. 31.1.3.b) dice 75.000 y la DT 32.a dice 125.000.
#[test]
declaration scope Test_W107_Transitory_Invoicing_Above_Statutory:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Transitory_Invoicing_Above_Statutory:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $75,000.01
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
# entre las dos cifras: solo la lectura de la DT 32.a lo deja dentro.
#[test]
declaration scope Test_W107_Transitory_Invoicing_Between:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Transitory_Invoicing_Between:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $100,000.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $0.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
# la letra c) dice 150.000 y la DT 32.a dice 250.000.
#[test]
declaration scope Test_W107_Transitory_Purchases_Above_Statutory:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Transitory_Purchases_Above_Statutory:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $150,000.01
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
```catala
# entre las dos cifras de compras: aplica solo con la DT 32.a.
#[test]
declaration scope Test_W107_Transitory_Purchases_Between:
  output result scope Business_objective_and_reductions.ObjectiveEstimationLimits

scope Test_W107_Transitory_Purchases_Between:
  definition result.determines_any_activity_under_direct_estimation equals false
  definition result.prior_year_non_agricultural_gross_income equals $0.00
  definition result.prior_year_invoiced_to_business_customers_income equals $0.00
  definition result.prior_year_agricultural_gross_income equals $0.00
  definition result.prior_year_purchases_volume equals $200,000.00
  definition result.activities_performed_outside_tax_scope equals false
  definition result.waives_objective_estimation equals false
  definition result.waives_or_is_excluded_from_vat_special_regime equals false
  definition result.attribution_entity_has_non_individual_member equals false
  assertion result.objective_estimation_applies = true
```
## 9. Recuento y ejecución ciega

| Bloque | Escenarios |
| :--- | ---: |
| §3 aplicabilidad base y exclusiones individuales | 10 |
| §4 las 36 parejas | 36 |
| §5 las nueve simultáneas | 2 |
| §6 fronteras al céntimo | 12 |
| §7 las 512 combinaciones | 512 |
| §8 límites transitorios desplazados | 6 |
| **Total** | **578** |

### 9.1 Qué dio la ejecución ciega sobre la base

Run sobre `origin/main` en la base `d1a8107d`, sin abrir el módulo ni los tests del Coder, con
Catala 1.3.2 del `flake.nix` y `scripts/clerk_slot.sh`:

| Backend | Pasan | Fallan | Total | Comando |
| :--- | ---: | ---: | ---: | :--- |
| interpret | 27 | 551 | 578 | `clerk test src/lirpf/tests/test_business_objective_and_reductions_oracle.catala_en.md` |
| ocaml | 10 | 568 | 578 | ídem con `--backend=ocaml` |
| python | 10 | 568 | 578 | ídem con `--backend=python` |
| c | 10 | 568 | 578 | ídem con `--backend=c` |

Los 551 fallos de `interpret` se reparten en dos causas independientes, y ninguna de las dos se ha
acomodado aquí:

1. **540 conflictos de consecuencias** en los escenarios en que dos o más causas concurren: las 36
   parejas, 502 de las 512 combinaciones (todas las de dos o más causas activas) y los dos casos de
   §5. Las 512 combinaciones pasan exactamente cuando la máscara tiene cero o una causa activa y
   conflictúan en cuanto tiene dos, que es el patrón que `AGENTS.md` §1.2 prohíbe: la acumulación de
   causas no puede dejar la salida indefinida cuando el texto dice que basta «cualquiera».
2. **11 aserciones `false ≠ true`** en las tres magnitudes que la disposición transitoria 32.ª eleva
   por encima del cuerpo del art. 31: las fronteras `u - 0.01` y `u` de los límites no agrícola,
   de facturación a empresarios y de compras, y los cinco casos de §8 salvo el de `$150,000.00`. El
   patrón —`$150,000.00` aplica, `$150,000.01` no; `$249,999.99` no aplica— es el de las cuantías
   del cuerpo del artículo, y es lo que el ADR 037 somete al Planner.

El cierre `docs/ticket_reports/W1-07__oracle.json` se deposita con la ejecución del §9.2, no con
esta: `collect_reports.py --strict` rechaza un cierre con comprobaciones en rojo, y las de este
fichero estaban en rojo por las dos causas anteriores.

### 9.2 Ejecución tras la corrección del módulo

El ADR 037 se resolvió aceptando la lectura de este fichero y el Coder aplicó las cuatro cuantías en
`audit/objective-fix-20261214` (`32f6c14b`). Cruce ciego de esa rama con esta en un worktree temporal
sobre `main` `d1a8107d`, con Catala 1.3.2 del `flake.nix` y `scripts/clerk_slot.sh`:

| Backend | Pasan | Fallan | Total |
| :--- | ---: | ---: | ---: |
| interpret | 578 | 0 | 578 |
| ocaml | 578 | 0 | 578 |
| python | 578 | 0 | 578 |
| c | 578 | 0 | 578 |

Ningún esperado de este fichero cambió: los 578 escenarios son los del §3 a §8 tal como se
escribieron sin leer el módulo. La ejecución ciega del §9.1 queda como antecedente de los dos
defectos que el cruce destapó.

