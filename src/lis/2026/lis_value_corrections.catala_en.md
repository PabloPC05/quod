> Module Lis_value_corrections
> Using Fiscal_types

# W4-IS-01 — Correcciones de valor: amortizaciones y pérdidas por deterioro de los elementos patrimoniales

Ley 27/2014 (LIS), artículos 12 y 13, con el artículo 21.1 como texto de apoyo del art. 13.2.b).
El artículo 12 fija las correcciones de valor por amortización: la tabla de coeficientes de
amortización lineal del art. 12.1.a) y los métodos de porcentaje constante y números dígitos de las
letras b) y c), el límite de la veinteava parte del art. 12.2 para el inmovilizado intangible y el
fondo de comercio, y la libertad de amortización del art. 12.3.e). El artículo 13 regula las
pérdidas por deterioro de los créditos del apartado 1 y las pérdidas por deterioro de los elementos
patrimoniales del apartado 2, que no son deducibles.

Texto literal copiado sin modificar de `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (norma
`LIS_27_2014` del `sources/MANIFEST.json`, commit
`c6bcc005446b5bcac10ac4994040d0e6d7af09c1`). Se omiten las notas de consolidación
`<small>…</small>` y el bloque «Redacción anterior» del art. 12.2, que son historial de reformas y
no texto articulado vigente en 2026; ninguna de ellas es una directiva de módulo de Catala.

Quedan fuera de este módulo, por ser materia de otros tickets de la oleada, el art. 12.1.b) en
cuanto al valor pendiente de amortización ejercicio a ejercicio (aquí se publica el porcentaje
aplicable y su elegibilidad), el resto de letras del art. 12.3, el art. 13.1 in fine sobre las
entidades financieras y los fondos de titulización, y el art. 13.2 in fine, que remite al art. 20
de la Ley.

## Los siete `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave4_backlog/sociedades.json`, ticket
`W4-IS-01`, huella `a153e481fe5d4cd2e4eb6af151b5eb2fb2aa3e36e907d06bc2850a384fa62c0d`). No se
modifica sin pasar por el Planner.

```catala-metadata
declaration enumeration LisDepreciationAssetClass:
  # Art. 12.1.a): tipos de elemento de la tabla de coeficientes de amortización lineal.
  -- CivilWorksGeneral
  -- Pavements
  -- MiningInfrastructureAndWorks
  -- HydroelectricPowerPlants
  -- NuclearPowerPlants
  -- CoalPowerPlants
  -- RenewablePowerPlants
  -- OtherPowerPlants
  -- IndustrialBuildings
  -- LandExclusivelyForSlagHeaps
  -- WarehousesAndDeposits
  -- CommercialAdministrativeServiceBuildingsAndDwellings
  -- SubstationsTransmissionAndDistributionNetworks
  -- Cables
  -- OtherInstallations
  -- Machinery
  -- MedicalAndSimilarEquipment
  -- LocomotivesWagonsAndTractionEquipment
  -- ShipsAndAircraft
  -- InternalTransportElements
  -- ExternalTransportElements
  -- Lorries
  -- Furniture
  -- Linen
  -- Glassware
  -- Tools
  -- MouldsMatricesAndModels
  -- OtherFixtures
  -- ElectronicEquipment
  -- DataProcessingEquipment
  -- ComputerSystemsAndPrograms
  -- CinematographicPhonographicVideoAndAudiovisualProductions
  -- OtherElements

declaration scope LisStraightLineDepreciation:
  # Art. 12.1.a): coeficiente lineal máximo y período de años máximo de la tabla.
  input asset_class content LisDepreciationAssetClass
  input asset_value content money
  internal maximum_linear_coefficient content decimal
  internal maximum_amortisation_years content integer
  output maximum_linear_depreciation content money

declaration scope LisConstantPercentageDepreciation:
  # Art. 12.1.b): porcentaje constante sobre el valor pendiente de amortización.
  input amortisation_years content integer
  input asset_is_building_furniture_or_fixtures content boolean
  internal weighting_factor content decimal
  internal constant_percentage content decimal
  output constant_percentage_applicable content boolean
  output constant_amortisation_percentage content decimal

declaration scope LisSumOfDigitsDepreciation:
  # Art. 12.1.c): método de los números dígitos.
  input amortisation_years content integer
  input asset_is_building_furniture_or_fixtures content boolean
  internal sum_of_digits content integer
  output sum_of_digits_applicable content boolean
  output first_year_depreciation_share content decimal

declaration scope LisIntangibleDepreciationLimit:
  # Art. 12.2: límite anual máximo de la veinteava parte del importe.
  input intangible_or_goodwill_amount content money
  output annual_depreciation_limit content money

declaration scope LisFreeDepreciation:
  # Art. 12.3.e): elementos nuevos de valor unitario no superior a 300 euros, hasta 25.000 euros
  # referidos al período impositivo.
  input new_asset_unit_value content money
  input investment_in_new_assets content money
  input tax_period_days content integer
  internal free_depreciation_period_limit content money
  output deductible_free_depreciation content money

declaration scope LisCreditImpairmentDeduction:
  # Art. 13.1: pérdidas por deterioro de los créditos derivadas de las posibles insolvencias.
  input impairment_loss_amount content money
  input due_date content date
  input accrual_date content date
  input debtor_declared_in_insolvency_proceedings content boolean
  input debtor_prosecuted_for_asset_concealment content boolean
  input obligations_claimed_judicially_or_in_litigation content boolean
  input credit_owed_by_public_law_entity content boolean
  input credit_subject_to_arbitral_or_judicial_proceedings content boolean
  input credit_owed_by_related_party content boolean
  input related_party_liquidation_phase_opened content boolean
  input global_estimate_of_insolvency_risk content boolean
  internal six_month_period_elapsed content boolean
  internal circumstance_concurring content boolean
  output deductible_impairment_loss content money
  output non_deductible_impairment_loss content money

declaration scope LisAssetImpairmentDeduction:
  # Art. 13.2: pérdidas por deterioro de los elementos patrimoniales no deducibles.
  input asset_impairment_loss_amount content money
  input relates_to_property_plant_equipment_or_investment_property content boolean
  input relates_to_intangible_assets_including_goodwill content boolean
  input relates_to_equity_instruments content boolean
  input relates_to_debt_securities content boolean
  input article_21_1_a_requirement_met content boolean
  input article_21_1_b_requirement_met content boolean
  input participation_in_non_resident_entity content boolean
  output deductible_asset_impairment_loss content money
  output non_deductible_asset_impairment_loss content money
```

Cada entrada lleva en el `scope` el contrato de lo que entrega el llamador y con qué cita del BOE.

## Artículo 12. Correcciones de valor: amortizaciones.

###### Artículo 12. Correcciones de valor: amortizaciones.

1\. Serán deducibles las cantidades que, en concepto de amortización del inmovilizado material, intangible y de las inversiones inmobiliarias, correspondan a la depreciación efectiva que sufran los distintos elementos por funcionamiento, uso, disfrute u obsolescencia.

Se considerará que la depreciación es efectiva cuando:

a) Sea el resultado de aplicar los coeficientes de amortización lineal establecidos en la siguiente tabla:

|  |  |  |
| --- | --- | --- |
| Tipo de elemento | Coeficiente lineal máximo | Periodo de años máximo |
| Obra civil |  |  |
| Obra civil general | 2% | 100 |
| Pavimentos | 6% | 34 |
| Infraestructuras y obras mineras | 7% | 30 |
| Centrales |  |  |
| Centrales hidráulicas | 2% | 100 |
| Centrales nucleares | 3% | 60 |
| Centrales de carbón | 4% | 50 |
| Centrales renovables | 7% | 30 |
| Otras centrales | 5% | 40 |
| Edificios |  |  |
| Edificios industriales | 3% | 68 |
| Terrenos dedicados exclusivamente a escombreras | 4% | 50 |
| Almacenes y depósitos (gaseosos, líquidos y sólidos) | 7% | 30 |
| Edificios comerciales, administrativos, de servicios y viviendas | 2% | 100 |
| Instalaciones |  |  |
| Subestaciones. Redes de transporte y distribución de energía | 5% | 40 |
| Cables | 7% | 30 |
| Resto instalaciones | 10% | 20 |
| Maquinaria | 12% | 18 |
| Equipos médicos y asimilados | 15% | 14 |
| Elementos de transporte |  |  |
| Locomotoras, vagones y equipos de tracción | 8% | 25 |
| Buques, aeronaves | 10% | 20 |
| Elementos de transporte interno | 10% | 20 |
| Elementos de transporte externo | 16% | 14 |
| Autocamiones | 20% | 10 |
| Mobiliario y enseres |  |  |
| Mobiliario | 10% | 20 |
| Lencería | 25% | 8 |
| Cristalería | 50% | 4 |
| Útiles y herramientas | 25% | 8 |
| Moldes, matrices y modelos | 33% | 6 |
| Otros enseres | 15% | 14 |
| Equipos electrónicos e informáticos. Sistemas y programas |  |  |
| Equipos electrónicos | 20% | 10 |
| Equipos para procesos de información | 25% | 8 |
| Sistemas y programas informáticos. | 33% | 6 |
| Producciones cinematográficas, fonográficas, videos y series audiovisuales | 33% | 6 |
| Otros elementos | 10% | 20 |

Reglamentariamente se podrán modificar los coeficientes y períodos previstos en esta letra o establecer coeficientes y períodos adicionales.

b) Sea el resultado de aplicar un porcentaje constante sobre el valor pendiente de amortización.

El porcentaje constante se determinará ponderando el coeficiente de amortización lineal obtenido a partir del período de amortización según tablas de amortización oficialmente aprobadas, por los siguientes coeficientes:

1.º 1,5, si el elemento tiene un período de amortización inferior a 5 años.

2.º 2, si el elemento tiene un período de amortización igual o superior a 5 años e inferior a 8 años.

3.º 2,5, si el elemento tiene un período de amortización igual o superior a 8 años.

El porcentaje constante no podrá ser inferior al 11 por ciento.

Los edificios, mobiliario y enseres no podrán acogerse a la amortización mediante porcentaje constante.

c) Sea el resultado de aplicar el método de los números dígitos.

La suma de dígitos se determinará en función del período de amortización establecido en las tablas de amortización oficialmente aprobadas.

Los edificios, mobiliario y enseres no podrán acogerse a la amortización mediante números dígitos.

d) Se ajuste a un plan formulado por el contribuyente y aceptado por la Administración tributaria.

e) El contribuyente justifique su importe.

Reglamentariamente se aprobará el procedimiento para la resolución del plan a que se refiere la letra d).

2\. El inmovilizado intangible se amortizará atendiendo a su vida útil. Cuando la misma no pueda estimarse de manera fiable, la amortización será deducible con el límite anual máximo de la veinteava parte de su importe.

La amortización del fondo de comercio será deducible con el límite anual máximo de la veinteava parte de su importe.

3\. No obstante, podrán amortizarse libremente:

a) Los elementos del inmovilizado material, intangible e inversiones inmobiliarias de las sociedades anónimas laborales y de las sociedades limitadas laborales afectos a la realización de sus actividades, adquiridos durante los cinco primeros años a partir de la fecha de su calificación como tales.

b) Los elementos del inmovilizado material e intangible, excluidos los edificios, afectos a las actividades de investigación y desarrollo.

Los edificios podrán amortizarse de forma lineal durante un período de 10 años, en la parte que se hallen afectos a las actividades de investigación y desarrollo.

c) Los gastos de investigación y desarrollo activados como inmovilizado intangible, excluidas las amortizaciones de los elementos que disfruten de libertad de amortización.

d) Los elementos del inmovilizado material o intangible de las entidades que tengan la calificación de explotaciones asociativas prioritarias de acuerdo con lo dispuesto en la Ley 19/1995, de 4 de julio, de modernización de las explotaciones agrarias, adquiridos durante los cinco primeros años a partir de la fecha de su reconocimiento como explotación prioritaria.

e) Los elementos del inmovilizado material nuevos, cuyo valor unitario no exceda de 300 euros, hasta el límite de 25.000 euros referido al período impositivo. Si el período impositivo tuviera una duración inferior a un año, el límite señalado será el resultado de multiplicar 25.000 euros por la proporción existente entre la duración del período impositivo respecto del año.

Las cantidades aplicadas a la libertad de amortización minorarán, a efectos fiscales, el valor de los elementos amortizados.

### Decisiones de modelado del artículo 12

1. **La tabla del art. 12.1.a) entra como dos listas cerradas paralelas.** `maximum_linear_coefficient`
   y `maximum_amortisation_years` se resuelven con un `match` sobre la enumeración `asset_class` y
   transcriben la columna «Coeficiente lineal máximo» y la columna «Periodo de años máximo» fila por
   fila, en el mismo orden del BOE. Los porcentajes se escriben como literales `decimal` (`2%`, `6%`,
   …), que es el tipo en que se compara y multiplica (ADR 003 §3.c.1). Las filas de cabecera de la
   tabla («Obra civil», «Centrales», «Edificios», …) no son elementos amortizables: no tienen
   coeficiente ni período y no generan rama del `match`.
2. **El coeficiente lineal se aplica una sola vez, en `decimal`, y la conversión a `money` es
   única.** `asset_value` es el valor de adquisición del elemento y la depreciación lineal máxima del
   ejercicio es un solo producto sobre la cadena `decimal`, con el suelo `0` para que un valor de
   entrada fuera de dominio no devuelva una amortización negativa (AGENTS.md §5.4 y ADR 003 §3.d.1 y
   §4.1). El art. 12.1.a) remite a los coeficientes «establecidos en la siguiente tabla», de modo que
   el porcentaje no se compone con ningún otro factor.
3. **El coeficiente lineal del art. 12.1.b) se obtiene del período: `1 / período`.** El precepto
   ordena ponderar «el coeficiente de amortización lineal obtenido a partir del período de
   amortización según tablas de amortización oficialmente aprobadas», y el `scope` recibe ese período
   —no el tipo de elemento—, así que el coeficiente es el inverso del período. El período es un dato
   del llamador y **no se blinda el divisor**: sustituirlo por un período de un año cuando llega cero
   —lo que hacía `Integer.max of (amortisation_years, 1)`— es enmascarar un dato fuera de dominio y
   fabricar con él una cifra, que es justo lo que prohíbe ADR 003 §4.4 («el *scope* no lo corrige ni
   inventa un resultado»). Con un período de cero años no hay cociente que calcular.
4. **Los tres tramos del art. 12.1.b) son los del texto, y el 11 por ciento es un suelo.** El
   coeficiente de ponderación es `1,5` si el período es inferior a 5 años, `2` si es igual o superior
   a 5 años e inferior a 8, y `2,5` si es igual o superior a 8; «inferior» es `<` y «igual o
   superior» es `>=` (ADR 003 §1.1). El porcentaje constante resultante se acota por abajo con
   `Decimal.max of (0.11, …)` porque el propio precepto fija que «no podrá ser inferior al 11 por
   ciento». No se acota por arriba **ni se recorta a cien**: la ley no fija techo al porcentaje
   constante. Lo que sí fija ADR 003 §3.e.2 es que un tipo es una fracción en `[0, 1]`, y con eso se
   distingue el cálculo correcto del dato fuera de dominio: con un período de un año la fórmula
   literal daría `1,5` y con cero años no hay fórmula, de modo que en los dos casos el llamador está
   fuera del dominio del método —ningún elemento de la tabla del art. 12.1.a) tiene un período máximo
   inferior a cuatro años— y el `scope` no publica un tipo: deja
   `constant_amortisation_percentage` en `0` y `constant_percentage_applicable` en `false`. El `0` no
   es un tipo del cero por ciento, es la ausencia de método —el contrato congelado declara la salida
   `decimal` y no `optional`, así que no hay otra forma de no publicar una cifra—; el contrato
   definitivo, por clase de activo y período legal, está propuesto al Planner en
   `docs/wave4_backlog/W4-IS-01_recongelado_art_12_1_b.md`, sin aprobar y sin aplicar aquí. El
   umbral no es un recorte arbitrario: es la frontera del propio método (`período >= coeficiente de
   ponderación`, es decir, porcentaje `<= 1`), y por eso un período de dos años sí es de dominio y
   devuelve `0,75`.
5. **La exclusión de los edificios, mobiliario y enseres es una sola entrada booleana.** El art.
   12.1.b) y el art. 12.1.c) repiten la misma exclusión («Los edificios, mobiliario y enseres no
   podrán acogerse…»), y el contrato congelado la da como
   `asset_is_building_furniture_or_fixtures` en los dos `scope`: el llamador pasa `true` cuando el
   elemento es de cualquiera de las tres clases y el resultado es que el método no es aplicable
   (`constant_percentage_applicable` y `sum_of_digits_applicable` en `false`). La negación se escribe
   `not (…)` con paréntesis.
6. **La suma de dígitos es la del art. 12.1.c) y el primer ejercicio se lleva tantos dígitos como
   años.** `sum_of_digits` es `n × (n + 1) / 2` para un período de `n` años, que es la suma de la
   serie que el precepto manda determinar «en función del período de amortización». La cuota del
   primer ejercicio es `n / suma`, es decir `2 / (n + 1)`, una fracción acotada en `[0, 1]`
   (ADR 003 §3.e.2), con el 0 para un período no positivo —que el art. 12.1.c) no regula— y con la
   suma blindada por si el llamador entrega un período fuera de dominio.
7. **El límite del art. 12.2 es la veinteava parte y se calcula en una sola cadena.** «la
   amortización será deducible con el límite anual máximo de la veinteava parte de su importe» y «La
   amortización del fondo de comercio será deducible con el límite anual máximo de la veinteava
   parte de su importe» son el mismo 5 por ciento, que es el porcentaje que se aplica sobre el
   importe recibido, con el suelo `0` y una única conversión a `money` (ADR 003 §3.d.1 y §4.1). El
   `scope` no distingue el intangible con vida útil estimable del fondo de comercio porque el
   contrato congelado da un solo importe; el límite de la veinteava parte es el del supuesto en que
   la vida útil no puede estimarse de manera fiable y el del fondo de comercio.
8. **La libertad de amortización del art. 12.3.e) tiene dos puertas y un tope prorrateado.** La
   primera puerta es el valor unitario: «cuyo valor unitario no exceda de 300 euros» es
   `new_asset_unit_value <= $300.00` (ADR 003 §1.1), y por encima de ese valor la regla general del
   `scope` —una `exception` sobre un `label` con importe `$0`— deja la libertad de amortización en
   cero. La segunda es el tope del período: 25.000 euros, y «Si el período impositivo tuviera una
   duración inferior a un año, el límite señalado será el resultado de multiplicar 25.000 euros por
   la proporción existente entre la duración del período impositivo respecto del año», de modo que el
   tope es `25.000 × días / 365`, acotado en `[0, 1]` en los dos extremos (ADR 003 §3.e.2): el
   divisor es la constante de 365 días del precepto, no un dato del llamador, así que no necesita
   blindaje, y el suelo `0` de la proporción deja el tope en `$0` cuando el período no tiene días ni
   lo supera cuando dura más de un año. El importe deducible es el menor entre lo
   invertido en el período y ese tope, con suelo `0`: el precepto habla de cantidades «aplicadas» a
   la libertad de amortización, no de un importe que se sume al tope.
9. **Las notas de consolidación del art. 12.2 no se transcriben.** Las dos notas `<small>` y el
   bloque «Redacción anterior» del apartado 2 describen la reforma de la Ley 22/2015 y su entrada en
   vigor; la redacción vigente en 2026 es la del cuerpo del artículo y es la que se copia.
   `sources/README.md` no marca este precepto con redacción 2027.

```catala
scope LisStraightLineDepreciation:
  # Art. 12.1.a), tabla de coeficientes de amortización lineal: columna «Coeficiente lineal
  # máximo». Las filas de cabecera de la tabla no son elementos amortizables (nota 1).
  definition maximum_linear_coefficient equals
    match asset_class with pattern
    -- CivilWorksGeneral: 2%
    -- Pavements: 6%
    -- MiningInfrastructureAndWorks: 7%
    -- HydroelectricPowerPlants: 2%
    -- NuclearPowerPlants: 3%
    -- CoalPowerPlants: 4%
    -- RenewablePowerPlants: 7%
    -- OtherPowerPlants: 5%
    -- IndustrialBuildings: 3%
    -- LandExclusivelyForSlagHeaps: 4%
    -- WarehousesAndDeposits: 7%
    -- CommercialAdministrativeServiceBuildingsAndDwellings: 2%
    -- SubstationsTransmissionAndDistributionNetworks: 5%
    -- Cables: 7%
    -- OtherInstallations: 10%
    -- Machinery: 12%
    -- MedicalAndSimilarEquipment: 15%
    -- LocomotivesWagonsAndTractionEquipment: 8%
    -- ShipsAndAircraft: 10%
    -- InternalTransportElements: 10%
    -- ExternalTransportElements: 16%
    -- Lorries: 20%
    -- Furniture: 10%
    -- Linen: 25%
    -- Glassware: 50%
    -- Tools: 25%
    -- MouldsMatricesAndModels: 33%
    -- OtherFixtures: 15%
    -- ElectronicEquipment: 20%
    -- DataProcessingEquipment: 25%
    -- ComputerSystemsAndPrograms: 33%
    -- CinematographicPhonographicVideoAndAudiovisualProductions: 33%
    -- OtherElements: 10%

  # Art. 12.1.a), tabla de coeficientes de amortización lineal: columna «Periodo de años máximo».
  definition maximum_amortisation_years equals
    match asset_class with pattern
    -- CivilWorksGeneral: 100
    -- Pavements: 34
    -- MiningInfrastructureAndWorks: 30
    -- HydroelectricPowerPlants: 100
    -- NuclearPowerPlants: 60
    -- CoalPowerPlants: 50
    -- RenewablePowerPlants: 30
    -- OtherPowerPlants: 40
    -- IndustrialBuildings: 68
    -- LandExclusivelyForSlagHeaps: 50
    -- WarehousesAndDeposits: 30
    -- CommercialAdministrativeServiceBuildingsAndDwellings: 100
    -- SubstationsTransmissionAndDistributionNetworks: 40
    -- Cables: 30
    -- OtherInstallations: 20
    -- Machinery: 18
    -- MedicalAndSimilarEquipment: 14
    -- LocomotivesWagonsAndTractionEquipment: 25
    -- ShipsAndAircraft: 20
    -- InternalTransportElements: 20
    -- ExternalTransportElements: 14
    -- Lorries: 10
    -- Furniture: 20
    -- Linen: 8
    -- Glassware: 4
    -- Tools: 8
    -- MouldsMatricesAndModels: 6
    -- OtherFixtures: 14
    -- ElectronicEquipment: 10
    -- DataProcessingEquipment: 8
    -- ComputerSystemsAndPrograms: 6
    -- CinematographicPhonographicVideoAndAudiovisualProductions: 6
    -- OtherElements: 20

  # Art. 12.1.a): el coeficiente lineal máximo sobre el valor del elemento, un solo producto sobre
  # `decimal`, el suelo de 0 y una única conversión a `money` (nota 2 y ADR 003 §3.d.1 y §4.1).
  definition maximum_linear_depreciation equals
    $1.00 * (Decimal.max of (0.0, (decimal of asset_value) * maximum_linear_coefficient))
```

```catala
scope LisConstantPercentageDepreciation:
  # Art. 12.1.b): el coeficiente de ponderación de los tres tramos del período de amortización
  # (nota 4): 1,5 por debajo de 5 años, 2 de 5 a 7 años y 2,5 desde 8 años.
  definition weighting_factor equals
    if amortisation_years < 5 then 1.5
    else if amortisation_years < 8 then 2.0
    else 2.5

  # Art. 12.1.b): «el coeficiente de amortización lineal obtenido a partir del período de
  # amortización» ponderado por el coeficiente del tramo (notas 3 y 4). No hay blindaje del divisor:
  # el cociente solo existe cuando el período es de dominio (`período >= coeficiente de ponderación`,
  # es decir, porcentaje `<= 1`), que es el caso de todo período de dos años o más; con 0 o 1 años el
  # llamador está fuera del dominio del método y no se fabrica una cifra (nota 4 y ADR 003 §4.4).
  # Cuando el cociente existe, el resultado no baja del 11 por ciento que fija el propio precepto.
  definition constant_percentage equals
    if (decimal of amortisation_years) >= weighting_factor then
      Decimal.max of (0.11, (1.0 / (decimal of amortisation_years)) * weighting_factor)
    else 0.0

  # Art. 12.1.b): «Los edificios, mobiliario y enseres no podrán acogerse a la amortización mediante
  # porcentaje constante» (nota 5). El método tampoco es aplicable cuando el período del llamador
  # cae fuera de su dominio (nota 4).
  definition constant_percentage_applicable equals
    not (asset_is_building_furniture_or_fixtures)
    and (decimal of amortisation_years) >= weighting_factor

  definition constant_amortisation_percentage equals constant_percentage
```

```catala
scope LisSumOfDigitsDepreciation:
  # Art. 12.1.c): «La suma de dígitos se determinará en función del período de amortización», es
  # decir n × (n + 1) / 2 para un período de n años (nota 6). La suma se calcula en `decimal` y se
  # trunca a entero, que es exacto porque el producto de dos enteros consecutivos es par.
  definition sum_of_digits equals
    integer of
      ((decimal of (Integer.max of (amortisation_years, 0)))
        * (decimal of (Integer.max of (amortisation_years, 0) + 1))
        / 2.0)

  # Art. 12.1.c): «Los edificios, mobiliario y enseres no podrán acogerse a la amortización mediante
  # números dígitos» (nota 5).
  definition sum_of_digits_applicable equals not (asset_is_building_furniture_or_fixtures)

  # Art. 12.1.c): la cuota del primer ejercicio son los n dígitos del período sobre la suma de
  # dígitos, acotada en [0, 1] (nota 6 y ADR 003 §3.e.2).
  definition first_year_depreciation_share equals
    if amortisation_years <= 0 then 0.0
    else
      Decimal.max of
        (0.0,
         Decimal.min of
           (1.0,
            (decimal of amortisation_years) / (decimal of (Integer.max of (sum_of_digits, 1)))))
```

```catala
scope LisIntangibleDepreciationLimit:
  # Art. 12.2: «el límite anual máximo de la veinteava parte de su importe», el mismo para el
  # inmovilizado intangible y para el fondo de comercio (nota 7). Un solo producto sobre `decimal`,
  # suelo de 0 y una única conversión a `money` (ADR 003 §3.d.1 y §4.1).
  definition annual_depreciation_limit equals
    $1.00 * (Decimal.max of (0.0, (decimal of intangible_or_goodwill_amount) * 5%))
```

```catala
scope LisFreeDepreciation:
  # Art. 12.3.e): tope de 25.000 euros del período impositivo, prorrateado por la proporción entre
  # la duración del período y el año cuando el período es inferior a un año (nota 8). El divisor es
  # la constante de 365 días del precepto y no un dato del llamador; la proporción se acota en
  # [0, 1] en los dos extremos, de modo que un período de cero días deja el tope en `$0` y uno de
  # más de un año no lo supera (ADR 003 §3.e.2). La conversión a `money` es única.
  definition free_depreciation_period_limit equals
    $1.00 * (25000.0
             * Decimal.max of
                 (0.0,
                  Decimal.min of (1.0, (decimal of tax_period_days) / 365.0)))

  # Regla general del art. 12.3.e): un elemento cuyo valor unitario excede de 300 euros no puede
  # acogerse a la libertad de amortización (nota 8).
  label no_free_depreciation_art_12_3_e
  definition deductible_free_depreciation equals $0

  # Art. 12.3.e): «Los elementos del inmovilizado material nuevos, cuyo valor unitario no exceda de
  # 300 euros, hasta el límite de 25.000 euros referido al período impositivo» (nota 8). El importe
  # deducible es el menor entre lo invertido en el período y el tope prorrateado, con suelo 0
  # (ADR 003 §4.1).
  label free_depreciation_art_12_3_e
  exception no_free_depreciation_art_12_3_e
  definition deductible_free_depreciation
  under condition new_asset_unit_value <= $300.00
  consequence equals
    Money.max of $0, (Money.min of (investment_in_new_assets, free_depreciation_period_limit))
```

## Artículo 13. Correcciones de valor: pérdida por deterioro del valor de los elementos patrimoniales.

###### Artículo 13. Correcciones de valor: pérdida por deterioro del valor de los elementos patrimoniales.

1\. Serán deducibles las pérdidas por deterioro de los créditos derivadas de las posibles insolvencias de los deudores, cuando en el momento del devengo del Impuesto concurra alguna de las siguientes circunstancias:

a) Que haya transcurrido el plazo de 6 meses desde el vencimiento de la obligación.

b) Que el deudor esté declarado en situación de concurso.

c) Que el deudor esté procesado por el delito de alzamiento de bienes.

d) Que las obligaciones hayan sido reclamadas judicialmente o sean objeto de un litigio judicial o procedimiento arbitral de cuya solución dependa su cobro.

No serán deducibles las siguientes pérdidas por deterioro de créditos:

1.º Las correspondientes a créditos adeudados por entidades de derecho público, excepto que sean objeto de un procedimiento arbitral o judicial que verse sobre su existencia o cuantía.

2.º Las correspondientes a créditos adeudados por personas o entidades vinculadas, salvo que estén en situación de concurso y se haya producido la apertura de la fase de liquidación por el juez, en los términos establecidos en la Ley 22/2003, de 9 de julio, Concursal.

3.º Las correspondientes a estimaciones globales del riesgo de insolvencias de clientes y deudores.

Reglamentariamente se establecerán las normas relativas a las circunstancias determinantes de la deducibilidad de las dotaciones por deterioro de los créditos y otros activos derivados de las posibles insolvencias de los deudores de las entidades financieras y las concernientes al importe de las pérdidas para la cobertura del citado riesgo. Dichas normas resultarán igualmente de aplicación en relación con la deducibilidad de las correcciones valorativas por deterioro de valor de los instrumentos de deuda valorados por su coste amortizado que posean los fondos de titulización hipotecaria y los fondos de titulización de activos a que se refieren las letras h) e i), respectivamente, del apartado 1 del artículo 7 de la presente Ley.

2\. No serán deducibles:

a) Las pérdidas por deterioro del inmovilizado material, inversiones inmobiliarias e inmovilizado intangible, incluido el fondo de comercio.

b) Las pérdidas por deterioro de los valores representativos de la participación en el capital o en los fondos propios de entidades respecto de la que se den las siguientes circunstancias:

1.ª que, en el período impositivo en que se registre el deterioro, no se cumpla el requisito establecido en la letra a) del apartado 1 del artículo 21 de esta Ley, y

2.ª que, en caso de participación en el capital o en los fondos propios de entidades no residentes en territorio español, en dicho período impositivo se cumpla el requisito establecido en la letra b) del apartado 1 del citado artículo.

c) Las pérdidas por deterioro de los valores representativos de deuda.

### Decisiones de modelado del artículo 13

1. **Las cuatro circunstancias del art. 13.1 concurren de forma alternativa.** El precepto exige que
   «en el momento del devengo del Impuesto concurra alguna de las siguientes circunstancias», así que
   `circumstance_concurring` es la disyunción de las letras a) a d) y basta una para que la pérdida
   sea deducible: el transcurso de los seis meses, el concurso del deudor, el procesamiento por
   alzamiento de bienes y la reclamación judicial o el litigio.
2. **Los seis meses se cuentan desde el vencimiento con el criterio del art. 5.1 del Código Civil.**
   «Que haya transcurrido el plazo de 6 meses desde el vencimiento de la obligación»
   (`sources/lis_27_2014/2026/BOE-A-2014-12328.md:580`) es un plazo de meses, así que se computa «de
   fecha a fecha» y vence el día del sexto mes equivalente o, si no existe, el último del mes
   (`sources/aux/2026/BOE-A-1889-4763.md:128`, art. 5.1 CC): `Date.add_round_down of due_date, 6
   month`, que lleva el vencimiento al último día del mes cuando el día equivalente no existe (31 de
   agosto más seis meses). «Haya transcurrido» exige que el día de vencimiento haya quedado atrás, de
   modo que la condición es `accrual_date > vencimiento + 6 meses` (ADR 011 §11, con el mismo
   operador estricto que ADR 003 §2.1 fija para «el período transcurrido entre F y G sea superior al
   año»): el día del aniversario es el último día del plazo y se cuenta entero, no transcurrido. Es
   el criterio ya fusionado para el plazo de seis meses del art. 27.2.a) LGT
   (`src/lgt/2026/lgt_late_filing_surcharge.catala_en.md:269`, ADR 018 §9). La fecha de devengo la
   entrega el llamador y es la que decide si el plazo ha transcurrido (ADR 003 §2.4).
3. **Las tres exclusiones del art. 13.1 son las de los ordinales 1.º a 3.º del párrafo final.** La
   pérdida no es deducible si el crédito lo adeuda una entidad de derecho público —«excepto que sean
   objeto de un procedimiento arbitral o judicial que verse sobre su existencia o cuantía»—, si lo
   adeuda una persona o entidad vinculada —«salvo que estén en situación de concurso y se haya
   producido la apertura de la fase de liquidación»— o si la pérdida es una estimación global del
   riesgo de insolvencias. Cada «excepto» y cada «salvo» es una negación del presupuesto de la
   exclusión, y por eso las dos primeras se escriben con `and not (…)` sobre el hecho que las salva:
   no son condiciones artificiales, son el texto del ordinal (AGENTS.md §1.2).
4. **El «salvo» del ordinal 2.º es una conjunción de dos hechos, no uno.** El texto
   (`sources/lis_27_2014/2026/BOE-A-2014-12328.md:592`) exige que la entidad vinculada «esté en
   situación de concurso **y** se haya producido la apertura de la fase de liquidación por el juez»,
   y el contrato congelado da los dos hechos por separado:
   `debtor_declared_in_insolvency_proceedings` (el concurso, que es además la circunstancia b) del
   art. 13.1) y `related_party_liquidation_phase_opened` (la apertura de la fase de liquidación). La
   exclusión cede con los dos a la vez y solo con los dos: con la apertura de la fase de liquidación
   y sin el concurso, el «salvo» no se cumple y el crédito vinculado sigue excluido. Las cuatro
   combinaciones de la tabla siguiente están en los tests y no hay quinta:

   | Concurso (art. 13.1.b) | Apertura de la fase de liquidación | Efecto del ordinal 2.º |
   | :---: | :---: | :--- |
   | No | No | Excluye: la pérdida no es deducible (aunque hayan pasado los seis meses). |
   | Sí | No | Excluye: el concurso abre la deducción por la letra b) y la exclusión la cierra. |
   | No | Sí | Excluye: el «salvo» pide los dos hechos, y la apertura sin concurso no es un supuesto regulado. |
   | Sí | Sí | No excluye: la pérdida es deducible por concurrir además la circunstancia b). |

   La última fila es el único caso en que el ordinal 2.º deja pasar la pérdida de un crédito
   vinculado. La fila tercera es un estado que el proceso concursal no produce —la apertura de la
   fase de liquidación presupone el concurso— y el módulo no la rechaza con una condición artificial
   ni la convierte en deducible: la resuelve con la conjunción del texto, que es lo que la letra
   dice. Si el Planner quiere declarar además que
   `related_party_liquidation_phase_opened` implica el concurso, o rechazar la pareja incoherente en
   el contrato, es una decisión suya sobre el contrato de la entrada y no cambia esta condición; la
   propuesta está en `docs/wave4_backlog/W4-IS-01_recongelado_art_12_1_b.md` (§4).
5. **La exclusión se encadena sobre la deducción, no se hermana con ella.** La regla general del
   `scope` es el `$0` (sin circunstancia del art. 13.1 no hay pérdida deducible), la circunstancia
   concurrente abre la deducción del importe íntegro y las exclusiones del párrafo final la cierran
   con un tercer `label` que es `exception` del segundo. Es una cadena en el orden de prelación del
   texto y no dos `exception` hermanas del mismo `label`, que lanzarían `Conflict` cuando el crédito
   de una entidad pública estuviera además en litigio (CATALA_1X_SPEC §3.3 y §6).
6. **El importe no deducible es el resto.** `non_deductible_impairment_loss` es la diferencia entre
   el importe de la pérdida y la parte deducible, con suelo `0` en los dos sumandos por separado
   (ADR 003 §4.1): un importe negativo del llamador no genera una pérdida deducible ni una no
   deducible positivas.
7. **El art. 13.2 invierte la regla general: la pérdida es deducible salvo que el apartado la
   excluya.** El apartado 2 empieza por «No serán deducibles», de modo que la regla base del `scope`
   es la deducción del importe íntegro y la exclusión es una `exception` de un solo `label` con la
   disyunción de las letras a) a c) del apartado.
8. **Las letras a) y c) del art. 13.2 son exclusiones de clase y la letra b) lo es por requisitos.**
   La letra a) excluye las pérdidas del inmovilizado material, las inversiones inmobiliarias y el
   inmovilizado intangible, «incluido el fondo de comercio»; la letra c) las de los valores
   representativos de deuda. Las tres entran como hechos del llamador y la disyunción es la de la
   exclusión.
9. **La letra b) se lee literalmente: el requisito del art. 21.1.b) tiene que **cumplirse**.** La
   1.ª exige que en el período en que se registra el deterioro «no se cumpla el requisito establecido
   en la letra a) del apartado 1 del artículo 21» (participación de al menos el 5 por ciento poseída
   el año anterior), y la 2.ª que «en caso de participación en el capital o en los fondos propios de
   entidades no residentes en territorio español, en dicho período impositivo se cumpla el requisito
   establecido en la letra b) del apartado 1» (sujeción y no exención en el extranjero a un tipo
   nominal de al menos el 10 por ciento). La 2.ª es una condición positiva y así se modela: la
   exclusión de la letra b) pide el incumplimiento de la letra a) del art. 21.1 y, solo cuando la
   participación es en una entidad no residente, el cumplimiento de su letra b). Las dos letras del
   art. 21.1 se copian al final de este módulo como texto de apoyo.
10. **El importe no deducible del art. 13.2 es el resto, con suelo `0` en cada sumando.** Igual que en
   el apartado 1, `non_deductible_asset_impairment_loss` es la diferencia entre el importe de la
   pérdida y la parte deducible (ADR 003 §4.1). El apartado 2 in fine, que remite al art. 20 de la
   Ley para la deducibilidad posterior, es materia de otro ticket.

```catala
scope LisCreditImpairmentDeduction:
  # Art. 13.1.a): «Que haya transcurrido el plazo de 6 meses desde el vencimiento de la obligación».
  # El vencimiento se lleva seis meses con `Date.add_round_down`, que recorta al último día del mes
  # cuando el día equivalente no existe, y «haya transcurrido» es el operador estricto: el día del
  # aniversario es el último día del plazo y se cuenta entero (nota 2, ADR 003 §2.1 y §2.2 y ADR 011
  # §11).
  definition six_month_period_elapsed equals
    accrual_date > (Date.add_round_down of due_date, 6 month)

  # Art. 13.1: «cuando en el momento del devengo del Impuesto concurra alguna de las siguientes
  # circunstancias», letras a) a d) (notas 1 y 2).
  definition circumstance_concurring equals
    six_month_period_elapsed
    or debtor_declared_in_insolvency_proceedings
    or debtor_prosecuted_for_asset_concealment
    or obligations_claimed_judicially_or_in_litigation

  # Regla general del art. 13.1: sin ninguna de las circunstancias de las letras a) a d) la pérdida
  # no es deducible (nota 5).
  label no_deductible_impairment_loss_art_13_1
  definition deductible_impairment_loss equals $0

  # Art. 13.1: con una circunstancia concurrente la pérdida por deterioro del crédito es deducible,
  # con suelo 0 para un importe fuera de dominio (notas 5 y 6 y ADR 003 §4.1).
  label deductible_impairment_loss_art_13_1
  exception no_deductible_impairment_loss_art_13_1
  definition deductible_impairment_loss
  under condition circumstance_concurring
  consequence equals Money.max of $0, impairment_loss_amount

  # Art. 13.1, párrafo final, ordinales 1.º a 3.º: los créditos de entidades de derecho público
  # —salvo que sean objeto de un procedimiento arbitral o judicial sobre su existencia o cuantía—,
  # los de personas o entidades vinculadas —«salvo que estén en situación de concurso y se haya
  # producido la apertura de la fase de liquidación por el juez»: DOS hechos, no uno (nota 4)— y las
  # estimaciones globales del riesgo de insolvencias no son deducibles. La exclusión se encadena
  # sobre la deducción en el orden de prelación del texto (notas 3 y 5).
  label excluded_impairment_loss_art_13_1
  exception deductible_impairment_loss_art_13_1
  definition deductible_impairment_loss
  under condition
    (credit_owed_by_public_law_entity
     and not (credit_subject_to_arbitral_or_judicial_proceedings))
    or (credit_owed_by_related_party
        and not (debtor_declared_in_insolvency_proceedings
                 and related_party_liquidation_phase_opened))
    or global_estimate_of_insolvency_risk
  consequence equals $0

  # Art. 13.1: el resto del importe es la pérdida no deducible, con suelo 0 en cada sumando
  # (nota 6 y ADR 003 §4.1).
  definition non_deductible_impairment_loss equals
    Money.max of $0, (impairment_loss_amount - deductible_impairment_loss)
```

```catala
scope LisAssetImpairmentDeduction:
  # Art. 13.2: el apartado invierte la regla del art. 13.1 y parte de que la pérdida es deducible,
  # con suelo 0 para un importe fuera de dominio (notas 7 y 10 y ADR 003 §4.1).
  label deductible_asset_impairment_loss_art_13_2
  definition deductible_asset_impairment_loss equals
    Money.max of $0, asset_impairment_loss_amount

  # Art. 13.2, letras a) a c): no son deducibles las pérdidas del inmovilizado material, las
  # inversiones inmobiliarias y el inmovilizado intangible incluido el fondo de comercio (letra a),
  # las de los valores representativos de la participación en el capital o en los fondos propios en
  # los supuestos de la letra b) —incumplimiento del art. 21.1.a) y, en entidades no residentes,
  # cumplimiento del art. 21.1.b)— y las de los valores representativos de deuda (letra c)
  # (notas 8 y 9).
  label non_deductible_asset_impairment_loss_art_13_2
  exception deductible_asset_impairment_loss_art_13_2
  definition deductible_asset_impairment_loss
  under condition
    relates_to_property_plant_equipment_or_investment_property
    or relates_to_intangible_assets_including_goodwill
    or relates_to_debt_securities
    or (relates_to_equity_instruments
        and not (article_21_1_a_requirement_met)
        and (if participation_in_non_resident_entity
             then article_21_1_b_requirement_met
             else true))
  consequence equals $0

  # Art. 13.2: el resto del importe es la pérdida no deducible, con suelo 0 en cada sumando
  # (nota 10 y ADR 003 §4.1).
  definition non_deductible_asset_impairment_loss equals
    Money.max of $0, (asset_impairment_loss_amount - deductible_asset_impairment_loss)
```

## Artículo 21. Apartado 1. Requisitos de la exención que el art. 13.2.b) toma por referencia

Texto de apoyo de las dos letras que el art. 13.2.b) cita. No se modela aquí: la exención del
art. 21 es materia de su propio ticket y este módulo solo recibe el hecho ya resuelto en
`article_21_1_a_requirement_met` y `article_21_1_b_requirement_met`.

###### Artículo 21. Exención sobre dividendos y rentas derivadas de la transmisión de valores representativos de los fondos propios de entidades residentes y no residentes en territorio español.

1\. Estarán exentos los dividendos o participaciones en beneficios de entidades, cuando se cumplan los siguientes requisitos:

a) Que el porcentaje de participación, directa o indirecta, en el capital o en los fondos propios de la entidad sea, al menos, del 5 por ciento.

La participación correspondiente se deberá poseer de manera ininterrumpida durante el año anterior al día en que sea exigible el beneficio que se distribuya o, en su defecto, se deberá mantener posteriormente durante el tiempo necesario para completar dicho plazo. Para el cómputo del plazo se tendrá también en cuenta el período en que la participación haya sido poseída ininterrumpidamente por otras entidades que reúnan las circunstancias a que se refiere el artículo 42 del Código de Comercio para formar parte del mismo grupo de sociedades, con independencia de la residencia y de la obligación de formular cuentas anuales consolidadas.

En el supuesto de que la entidad participada obtenga dividendos, participaciones en beneficios o rentas derivadas de la transmisión de valores representativos del capital o de los fondos propios de entidades en más del 70 por ciento de sus ingresos, la aplicación de esta exención respecto de dichas rentas requerirá que el contribuyente tenga una participación indirecta en esas entidades que cumpla los requisitos señalados en esta letra. El referido porcentaje de ingresos se calculará sobre el resultado consolidado del ejercicio, en el caso de que la entidad directamente participada sea dominante de un grupo según los criterios establecidos en el artículo 42 del Código de Comercio, y formule cuentas anuales consolidadas. No obstante, la participación indirecta en filiales de segundo o ulterior nivel deberá respetar el porcentaje mínimo del 5 por ciento, salvo que dichas filiales reúnan las circunstancias a que se refiere el artículo 42 del Código de Comercio para formar parte del mismo grupo de sociedades con la entidad directamente participada y formulen estados contables consolidados.

El requisito exigido en el párrafo anterior no resultará de aplicación cuando el contribuyente acredite que los dividendos o participaciones en beneficios percibidos se han integrado en la base imponible de la entidad directa o indirectamente participada como dividendos, participaciones en beneficios o rentas derivadas de la transmisión de valores representativos del capital o de los fondos propios de entidades sin tener derecho a la aplicación de un régimen de exención o de deducción por doble imposición.

b) Adicionalmente, en el caso de participaciones en el capital o en los fondos propios de entidades no residentes en territorio español, que la entidad participada haya estado sujeta y no exenta por un impuesto extranjero de naturaleza idéntica o análoga a este Impuesto a un tipo nominal de, al menos, el 10 por ciento en el ejercicio en que se hayan obtenido los beneficios que se reparten o en los que se participa, con independencia de la aplicación de algún tipo de exención, bonificación, reducción o deducción sobre aquellos.
