> Using Lis_value_corrections

# Tests (Oracle) — W4-IS-01 Correcciones de valor: amortizaciones y pérdidas por deterioro

Escenarios independientes de los arts. 12 y 13 LIS (y de la remisión del art. 13.2.b) al art. 21.1),
calculados a mano desde el texto fijado del BOE y la `catala-metadata` congelada (huella
`a153e481fe5d4cd2e4eb6af151b5eb2fb2aa3e36e907d06bc2850a384fa62c0d`). Este fichero se deduce del
texto legal, no de la implementación del Coder: si un caso falla, el hallazgo es del módulo o de la
spec.

## 1. Texto legal de referencia

`sources/lis_27_2014/2026/BOE-A-2014-12328.md` (BOE-A-2014-12328, commit
`c6bcc005446b5bcac10ac4994040d0e6d7af09c1`), líneas 466–574 y 576–608, y líneas 1194 y 1202 para el
art. 21.1.

### Art. 12.1 y su tabla de coeficientes lineales (líneas 466–534)

```text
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
```

### Art. 12.1.b) y c) (líneas 535–544)

```text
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
```

### Art. 12.2 (líneas 545–548)

```text
2\. El inmovilizado intangible se amortizará atendiendo a su vida útil. Cuando la misma no pueda estimarse de manera fiable, la amortización será deducible con el límite anual máximo de la veinteava parte de su importe.

La amortización del fondo de comercio será deducible con el límite anual máximo de la veinteava parte de su importe.
```

### Art. 12.3.e) (líneas 568–570)

```text
e) Los elementos del inmovilizado material nuevos, cuyo valor unitario no exceda de 300 euros, hasta el límite de 25.000 euros referido al período impositivo. Si el período impositivo tuviera una duración inferior a un año, el límite señalado será el resultado de multiplicar 25.000 euros por la proporción existente entre la duración del período impositivo respecto del año.

Las cantidades aplicadas a la libertad de amortización minorarán, a efectos fiscales, el valor de los elementos amortizados.
```

### Art. 13.1 (líneas 576–596)

```text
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
```

### Art. 13.2 (líneas 598–608)

```text
2\. No serán deducibles:

a) Las pérdidas por deterioro del inmovilizado material, inversiones inmobiliarias e inmovilizado intangible, incluido el fondo de comercio.

b) Las pérdidas por deterioro de los valores representativos de la participación en el capital o en los fondos propios de entidades respecto de la que se den las siguientes circunstancias:

1.ª que, en el período impositivo en que se registre el deterioro, no se cumpla el requisito establecido en la letra a) del apartado 1 del artículo 21 de esta Ley, y

2.ª que, en caso de participación en el capital o en los fondos propios de entidades no residentes en territorio español, en dicho período impositivo se cumpla el requisito establecido en la letra b) del apartado 1 del citado artículo.

c) Las pérdidas por deterioro de los valores representativos de deuda.
```

### Art. 21.1.a) y b) (líneas 1194 y 1202)

```text
a) Que el porcentaje de participación, directa o indirecta, en el capital o en los fondos propios de la entidad sea, al menos, del 5 por ciento.

b) Adicionalmente, en el caso de participaciones en el capital o en los fondos propios de entidades no residentes en territorio español, que la entidad participada haya estado sujeta y no exenta por un impuesto extranjero de naturaleza idéntica o análoga a este Impuesto a un tipo nominal de, al menos, el 10 por ciento en el ejercicio en que se hayan obtenido los beneficios que se reparten o en los que se participa, con independencia de la aplicación de algún tipo de exención, bonificación, reducción o deducción sobre aquellos.
```

## 2. Reglas que se deducen del texto

1. **Art. 12.1.a)** — la amortización lineal es `valor del elemento × coeficiente lineal máximo`. El
   coeficiente es un tipo, así que la cadena se hace en `decimal` y se convierte a `money` una sola
   vez (ADR 003 §3.c.1 y §3.d). El importe no puede ser negativo: suelo `$0` (ADR 003 §4.1). Cada
   fila con cifras de la tabla es un elemento amortizable; las filas de cabecera («Obra civil»,
   «Centrales», «Edificios», «Instalaciones», «Elementos de transporte», «Mobiliario y enseres»,
   «Equipos electrónicos e informáticos. Sistemas y programas») no tienen coeficiente.
2. **Art. 12.1.b)** — «el coeficiente de amortización lineal obtenido a partir del período de
   amortización» es `100 ÷ años`. La ponderación tiene tres cortes: «inferior a 5 años» → 1,5;
   «igual o superior a 5 años e inferior a 8 años» → 2; «igual o superior a 8 años» → 2,5 (ADR 003
   §1.1: «inferior a» es menor estricto y «igual o superior» incluye el valor exacto). El suelo del
   11 por ciento se aplica después de ponderar, y «los edificios, mobiliario y enseres no podrán
   acogerse» deja el método inaplicable. El tipo se devuelve en **fracción** —37,5 % = 0,375, 11 % =
   0,11—, como manda ADR 003 §3.e.2 («un tipo es una fracción en [0, 1]») y fijó la divergencia D-4
   del mismo ADR: las `rounding_notes` del Planner describen la aritmética en porcentaje («100 ÷
   años × 1,5/2/2,5» y «no podrá ser inferior al 11 por ciento»), cuyos resultados son exactos con
   cuatro decimales de fracción, así que las dos lecturas solo difieren en la unidad del campo.
3. **Art. 12.1.c)** — «la suma de dígitos se determinará en función del período»: `n × (n + 1) ÷ 2`.
   El primer año consume el dígito mayor, `n`, de modo que su cuota es `n ÷ (n(n+1)/2) = 2/(n+1)`,
   una fracción en `[0, 1]` (ADR 003 §3.e.2). Mismo veto para edificios, mobiliario y enseres.
4. **Art. 12.2** — el límite anual es una sola división por 20 (`1/20 = 5 %`), compuesta en `decimal`
   y convertida a `money` una vez (ADR 003 §3.c.1), con suelo `$0`.
5. **Art. 12.3.e)** — dos topes acumulativos: el valor **unitario** no puede exceder de 300 euros
   («no exceda» es «no supere», ADR 003 §1.1) y la inversión total se corta en 25.000 euros
   prorrateados por la proporción que la duración del período impositivo guarda con el año
   (`25.000 × días ÷ 365`), prorrateo que va en `decimal` y se redondea una sola vez al pasar a
   `money`.
6. **Art. 13.1** — hay deducción si concurre **alguna** de las cuatro circunstancias a) a d) **y** no
   opera ninguna de las tres exclusiones 1.º a 3.º. La exclusión 1.º cede ante un procedimiento
   arbitral o judicial «que verse sobre su existencia o cuantía»; la 2.º cede si la vinculada está en
   concurso con la fase de liquidación abierta; la 3.º no cede nunca. En el cómputo del plazo de seis
   meses se aplica el art. 5.1 CC tal como lo fija ADR 003 §2.1: el plazo de meses se cuenta de fecha
   a fecha y vence el día del aniversario, de modo que ha transcurrido a partir del día siguiente al
   aniversario (ADR 011 §11: `accrual_date > Date.add_round_down of due_date, 6 month`). El día
   exacto del aniversario **no** cuenta como transcurrido: es la frontera que fijan los casos de
   `|2025-07-15|`, `|2025-07-31|` y `|2024-08-29|`. Y cuando en el mes de vencimiento no existe el
   día equivalente al del vencimiento, el plazo vence el último día de ese mes (art. 5.1 CC y
   ADR 003 §2.2), de modo que `|2025-08-31|` vence el `|2026-02-28|` y no el 31 de febrero.
7. **Art. 13.2** — son no deducibles: a) el deterioro del inmovilizado material, las inversiones
   inmobiliarias y el intangible, incluido el fondo de comercio; c) el de los valores representativos
   de deuda; y b) el de las participaciones, cuando **no** se cumpla el requisito del art. 21.1.a)
   (5 %) y, tratándose de entidades no residentes, **sí** se cumpla el del art. 21.1.b). La doble
   condición de la letra b) hace deducible el deterioro de participaciones en dos supuestos: cuando
   se cumple el 5 % del art. 21.1.a) y cuando la participación es en no residente y **no** se cumple
   el art. 21.1.b).
8. **Escala y cuota íntegra:** los arts. 12 y 13 no contienen escala ni tramos; la escala del
   Impuesto sobre Sociedades (art. 29) es otro ticket. No hay límite de tramo que asignar en este
   fichero y la comprobación de ADR 003 §1.2 no se ejercita aquí.

## 3. Art. 12.1.a) — fidelidad de las 33 filas con cifras de la tabla

Cada fila se prueba con un valor que da un importe redondo: `importe = valor × coeficiente`.

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_CivilWorksGeneral:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_CivilWorksGeneral:
  # Fila «Obra civil general»: 2 %. $1,000,000.00 × 2 % = 20,000.00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.CivilWorksGeneral
  definition result.asset_value equals $1,000,000.00
  assertion result.maximum_linear_depreciation = $20,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Pavements:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Pavements:
  # Fila «Pavimentos»: 6 %. $1,500.00 × 6 % = 90,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.Pavements
  definition result.asset_value equals $1,500.00
  assertion result.maximum_linear_depreciation = $90.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_MiningWorks:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_MiningWorks:
  # Fila «Infraestructuras y obras mineras»: 7 %. $10,000.00 × 7 % = 700,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.MiningInfrastructureAndWorks
  definition result.asset_value equals $10,000.00
  assertion result.maximum_linear_depreciation = $700.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Hydroelectric:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Hydroelectric:
  # Fila «Centrales hidráulicas»: 2 %. $50,000.00 × 2 % = 1,000.00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.HydroelectricPowerPlants
  definition result.asset_value equals $50,000.00
  assertion result.maximum_linear_depreciation = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Nuclear:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Nuclear:
  # Fila «Centrales nucleares»: 3 %. $10,000.00 × 3 % = 300,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.NuclearPowerPlants
  definition result.asset_value equals $10,000.00
  assertion result.maximum_linear_depreciation = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Coal:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Coal:
  # Fila «Centrales de carbón»: 4 %. $25,000.00 × 4 % = 1,000.00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.CoalPowerPlants
  definition result.asset_value equals $25,000.00
  assertion result.maximum_linear_depreciation = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Renewable:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Renewable:
  # Fila «Centrales renovables»: 7 %. $10,000.00 × 7 % = 700,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.RenewablePowerPlants
  definition result.asset_value equals $10,000.00
  assertion result.maximum_linear_depreciation = $700.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_OtherPowerPlants:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_OtherPowerPlants:
  # Fila «Otras centrales»: 5 %. $4,000.00 × 5 % = 200,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.OtherPowerPlants
  definition result.asset_value equals $4,000.00
  assertion result.maximum_linear_depreciation = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_IndustrialBuildings:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_IndustrialBuildings:
  # Fila «Edificios industriales»: 3 %. $100,000.00 × 3 % = 3,000.00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.IndustrialBuildings
  definition result.asset_value equals $100,000.00
  assertion result.maximum_linear_depreciation = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_SlagHeaps:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_SlagHeaps:
  # Fila «Terrenos dedicados exclusivamente a escombreras»: 4 %. $5,000.00 × 4 % = 200,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.LandExclusivelyForSlagHeaps
  definition result.asset_value equals $5,000.00
  assertion result.maximum_linear_depreciation = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Warehouses:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Warehouses:
  # Fila «Almacenes y depósitos»: 7 %. $10,000.00 × 7 % = 700,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.WarehousesAndDeposits
  definition result.asset_value equals $10,000.00
  assertion result.maximum_linear_depreciation = $700.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_CommercialBuildings:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_CommercialBuildings:
  # Fila «Edificios comerciales, administrativos, de servicios y viviendas»: 2 %.
  # $500,000.00 × 2 % = 10,000.00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.CommercialAdministrativeServiceBuildingsAndDwellings
  definition result.asset_value equals $500,000.00
  assertion result.maximum_linear_depreciation = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Substations:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Substations:
  # Fila «Subestaciones. Redes de transporte y distribución de energía»: 5 %.
  # $4,000.00 × 5 % = 200,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.SubstationsTransmissionAndDistributionNetworks
  definition result.asset_value equals $4,000.00
  assertion result.maximum_linear_depreciation = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Cables:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Cables:
  # Fila «Cables»: 7 %. $1,000.00 × 7 % = 70,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.Cables
  definition result.asset_value equals $1,000.00
  assertion result.maximum_linear_depreciation = $70.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_OtherInstallations:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_OtherInstallations:
  # Fila «Resto instalaciones»: 10 %. $1,000.00 × 10 % = 100,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.OtherInstallations
  definition result.asset_value equals $1,000.00
  assertion result.maximum_linear_depreciation = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Machinery:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Machinery:
  # Fila «Maquinaria»: 12 %. $10,000.00 × 12 % = 1,200.00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.Machinery
  definition result.asset_value equals $10,000.00
  assertion result.maximum_linear_depreciation = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_MedicalEquipment:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_MedicalEquipment:
  # Fila «Equipos médicos y asimilados»: 15 %. $10,000.00 × 15 % = 1,500.00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.MedicalAndSimilarEquipment
  definition result.asset_value equals $10,000.00
  assertion result.maximum_linear_depreciation = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Locomotives:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Locomotives:
  # Fila «Locomotoras, vagones y equipos de tracción»: 8 %. $5,000.00 × 8 % = 400,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.LocomotivesWagonsAndTractionEquipment
  definition result.asset_value equals $5,000.00
  assertion result.maximum_linear_depreciation = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_ShipsAndAircraft:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_ShipsAndAircraft:
  # Fila «Buques, aeronaves»: 10 %. $2,050.00 × 10 % = 205,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.ShipsAndAircraft
  definition result.asset_value equals $2,050.00
  assertion result.maximum_linear_depreciation = $205.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_InternalTransport:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_InternalTransport:
  # Fila «Elementos de transporte interno»: 10 %. $1,000.00 × 10 % = 100,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.InternalTransportElements
  definition result.asset_value equals $1,000.00
  assertion result.maximum_linear_depreciation = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_ExternalTransport:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_ExternalTransport:
  # Fila «Elementos de transporte externo»: 16 %. $5,000.00 × 16 % = 800,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.ExternalTransportElements
  definition result.asset_value equals $5,000.00
  assertion result.maximum_linear_depreciation = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Lorries:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Lorries:
  # Fila «Autocamiones»: 20 %. $7,500.00 × 20 % = 1,500.00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.Lorries
  definition result.asset_value equals $7,500.00
  assertion result.maximum_linear_depreciation = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Furniture:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Furniture:
  # Fila «Mobiliario»: 10 %. $3,000.00 × 10 % = 300,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.Furniture
  definition result.asset_value equals $3,000.00
  assertion result.maximum_linear_depreciation = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Linen:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Linen:
  # Fila «Lencería»: 25 %. $100.00 × 25 % = 25,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.Linen
  definition result.asset_value equals $100.00
  assertion result.maximum_linear_depreciation = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Glassware:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Glassware:
  # Fila «Cristalería»: 50 %, el coeficiente máximo de la tabla. $1,000.00 × 50 % = 500,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.Glassware
  definition result.asset_value equals $1,000.00
  assertion result.maximum_linear_depreciation = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Tools:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Tools:
  # Fila «Útiles y herramientas»: 25 %. $300.00 × 25 % = 75,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.Tools
  definition result.asset_value equals $300.00
  assertion result.maximum_linear_depreciation = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Moulds:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Moulds:
  # Fila «Moldes, matrices y modelos»: 33 %. $1,500.00 × 33 % = 495,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.MouldsMatricesAndModels
  definition result.asset_value equals $1,500.00
  assertion result.maximum_linear_depreciation = $495.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_OtherFixtures:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_OtherFixtures:
  # Fila «Otros enseres»: 15 %. $2,000.00 × 15 % = 300,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.OtherFixtures
  definition result.asset_value equals $2,000.00
  assertion result.maximum_linear_depreciation = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_ElectronicEquipment:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_ElectronicEquipment:
  # Fila «Equipos electrónicos»: 20 %. $4,000.00 × 20 % = 800,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.ElectronicEquipment
  definition result.asset_value equals $4,000.00
  assertion result.maximum_linear_depreciation = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_DataProcessing:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_DataProcessing:
  # Fila «Equipos para procesos de información»: 25 %. $1,000.00 × 25 % = 250,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.DataProcessingEquipment
  definition result.asset_value equals $1,000.00
  assertion result.maximum_linear_depreciation = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_ComputerSystems:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_ComputerSystems:
  # Fila «Sistemas y programas informáticos»: 33 %. $1,000.00 × 33 % = 330,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.ComputerSystemsAndPrograms
  definition result.asset_value equals $1,000.00
  assertion result.maximum_linear_depreciation = $330.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_Audiovisual:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_Audiovisual:
  # Fila «Producciones cinematográficas, fonográficas, videos y series audiovisuales»: 33 %.
  # $10,000.00 × 33 % = 3,300.00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.CinematographicPhonographicVideoAndAudiovisualProductions
  definition result.asset_value equals $10,000.00
  assertion result.maximum_linear_depreciation = $3,300.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Table_OtherElements:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_Table_OtherElements:
  # Fila «Otros elementos»: 10 %. $1,000.00 × 10 % = 100,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.OtherElements
  definition result.asset_value equals $1,000.00
  assertion result.maximum_linear_depreciation = $100.00
```

## 4. Art. 12.1.a) — fronteras del importe y redondeo único

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_StraightLine_Value_0_00:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_StraightLine_Value_0_00:
  # u = $0 del umbral inferior: valor 0,00 → 0,00 × 12 % = 0,00 ($0 se prueba en $0 y en $0.01).
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.Machinery
  definition result.asset_value equals $0.00
  assertion result.maximum_linear_depreciation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_StraightLine_Value_0_01:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_StraightLine_Value_0_01:
  # u + 0,01 del $0: 0,01 × 12 % = 0,0012 → el céntimo más próximo es 0,00.
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.Machinery
  definition result.asset_value equals $0.01
  assertion result.maximum_linear_depreciation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_StraightLine_Negative_Value:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_StraightLine_Negative_Value:
  # negative_money: un valor de elemento negativo no es base de amortización; suelo $0 (ADR 003 §4.1).
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.Machinery
  definition result.asset_value equals -$1,000.00
  assertion result.maximum_linear_depreciation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_StraightLine_NonRound_33:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_StraightLine_NonRound_33:
  # Redondeo único: 1,234.56 × 0,33 = 407,4048 → 407,40 (ADR 003 §3.d).
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.MouldsMatricesAndModels
  definition result.asset_value equals $1,234.56
  assertion result.maximum_linear_depreciation = $407.40
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_StraightLine_NonRound_12:
  output result scope Lis_value_corrections.LisStraightLineDepreciation
scope Test_Oracle_LIS_W4IS01_StraightLine_NonRound_12:
  # 1,234.56 × 0,12 = 148,1472 → 148,15 (el céntimo se alcanza alejándose de cero, ADR 003 §3.d).
  definition result.asset_class equals Lis_value_corrections.LisDepreciationAssetClass.Machinery
  definition result.asset_value equals $1,234.56
  assertion result.maximum_linear_depreciation = $148.15
```

## 5. Art. 12.1.b) — ponderación, cortes de 5 y 8 años y suelo del 11 por ciento

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_2:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_2:
  # 2 años: 100 ÷ 2 = 50; 50 × 1,5 = 75 % = 0,75 (el tipo se devuelve en fracción, ADR 003 §3.e.2).
  definition result.amortisation_years equals 2
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 0.75
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_3:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_3:
  # 3 años: sigue en el tramo de 1,5; 100 ÷ 3 no es decimal exacto, así que solo se afirma que el
  # método es aplicable.
  definition result.amortisation_years equals 3
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_4_Below_5:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_4_Below_5:
  # u − 1 del corte de 5 años: 4 años, «inferior a 5» → 1,5. 100 ÷ 4 = 25; 25 × 1,5 = 37,5 % = 0,375.
  definition result.amortisation_years equals 4
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 0.375
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_5_Exact:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_5_Exact:
  # u exacto del corte de 5 años: «igual o superior a 5 años e inferior a 8» → 2.
  # 100 ÷ 5 = 20; 20 × 2 = 40 % = 0,4.
  definition result.amortisation_years equals 5
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 0.4
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_6:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_6:
  # Interior del tramo central: 6 años. 100 ÷ 6 = 16,666… no es exacto, así que solo se afirma la
  # aplicabilidad del método.
  definition result.amortisation_years equals 6
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_7_Below_8:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_7_Below_8:
  # u − 1 del corte de 8 años: 7 años, «inferior a 8» → factor 2, pero 100 ÷ 7 = 14,285714… no es
  # decimal exacto: solo se afirma la aplicabilidad.
  definition result.amortisation_years equals 7
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_8_Exact:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_8_Exact:
  # u exacto del corte de 8 años: «igual o superior a 8» → 2,5. 100 ÷ 8 = 12,5; 12,5 × 2,5 = 31,25 % =
  # 0,3125.
  definition result.amortisation_years equals 8
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 0.3125
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_9_Above_8:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_9_Above_8:
  # u + 1 del corte de 8 años: 9 años sigue en «igual o superior a 8» → 2,5, pero 100 ÷ 9 = 11,111…
  # no es exacto: solo se afirma la aplicabilidad.
  definition result.amortisation_years equals 9
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_10:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_10:
  # 10 años: 100 ÷ 10 = 10; 10 × 2,5 = 25 % = 0,25, por encima del suelo del 11 % = 0,11.
  definition result.amortisation_years equals 10
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 0.25
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_20_Above_Floor:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_20_Above_Floor:
  # 20 años: 100 ÷ 20 = 5; 5 × 2,5 = 12,5 % = 0,125, todavía por encima del suelo del 11 %.
  definition result.amortisation_years equals 20
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 0.125
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_25_Floored_11:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_25_Floored_11:
  # «El porcentaje constante no podrá ser inferior al 11 por ciento»: 25 años → 100 ÷ 25 = 4;
  # 4 × 2,5 = 10 % = 0,10, que sube al 11 % = 0,11.
  definition result.amortisation_years equals 25
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 0.11
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_50_Floored_11:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_50_Floored_11:
  # 50 años: 100 ÷ 50 = 2; 2 × 2,5 = 5 % = 0,05 → suelo del 11 % = 0,11.
  definition result.amortisation_years equals 50
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 0.11
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_100_Floored_11:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_100_Floored_11:
  # 100 años —el período máximo de la tabla del art. 12.1.a)—: 100 ÷ 100 = 1; 1 × 2,5 = 2,5 % = 0,025 →
  # suelo del 11 % = 0,11.
  definition result.amortisation_years equals 100
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 0.11
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Building_10_Years:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Building_10_Years:
  # «Los edificios, mobiliario y enseres no podrán acogerse a la amortización mediante porcentaje
  # constante»: con 10 años el método quedaría en el 25 % = 0,25, pero no es aplicable.
  definition result.amortisation_years equals 10
  definition result.asset_is_building_furniture_or_fixtures equals true
  assertion result.constant_percentage_applicable = false
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Building_8_Years:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Building_8_Years:
  # Mismo veto en el corte de 8 años (factor 2,5): edificio, mobiliario o enseres → no aplicable.
  definition result.amortisation_years equals 8
  definition result.asset_is_building_furniture_or_fixtures equals true
  assertion result.constant_percentage_applicable = false
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Constant_Years_0_Divisor_Safe:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation
scope Test_Oracle_LIS_W4IS01_Constant_Years_0_Divisor_Safe:
  # zero_divisor: el divisor `amortisation_years` a 0 no puede romper el cociente. Blindaje con
  # Integer.max of (n, 1) (ADR 003 §3.e): 100 ÷ 1 = 100; 100 × 1,5 = 150 % = 1,5.
  definition result.amortisation_years equals 0
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 1.5
```

## 6. Art. 12.1.c) — números dígitos

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Digits_Years_1:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation
scope Test_Oracle_LIS_W4IS01_Digits_Years_1:
  # 1 año: suma 1×2÷2 = 1; primer año 1 ÷ 1 = 1,0 (el único dígito se lo lleva entero).
  definition result.amortisation_years equals 1
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.sum_of_digits_applicable = true
  assertion result.first_year_depreciation_share = 1.0
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Digits_Years_3:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation
scope Test_Oracle_LIS_W4IS01_Digits_Years_3:
  # 3 años: suma 3×4÷2 = 6; primer año 3 ÷ 6 = 0,5.
  definition result.amortisation_years equals 3
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.sum_of_digits_applicable = true
  assertion result.first_year_depreciation_share = 0.5
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Digits_Years_4:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation
scope Test_Oracle_LIS_W4IS01_Digits_Years_4:
  # 4 años: suma 4×5÷2 = 10; primer año 4 ÷ 10 = 0,4.
  definition result.amortisation_years equals 4
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.sum_of_digits_applicable = true
  assertion result.first_year_depreciation_share = 0.4
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Digits_Years_5:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation
scope Test_Oracle_LIS_W4IS01_Digits_Years_5:
  # u = 5 años del corte de 5: el método de números dígitos no tiene el veto del porcentaje constante
  # y la cuota del primer año 5 ÷ 15 = 0,333… no es decimal exacta: se afirma la aplicabilidad.
  definition result.amortisation_years equals 5
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.sum_of_digits_applicable = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Digits_Years_8:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation
scope Test_Oracle_LIS_W4IS01_Digits_Years_8:
  # u = 8 años: 8 ÷ 36 = 0,222… no es decimal exacto, así que solo se afirma la aplicabilidad.
  definition result.amortisation_years equals 8
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.sum_of_digits_applicable = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Digits_Years_9:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation
scope Test_Oracle_LIS_W4IS01_Digits_Years_9:
  # 9 años: suma 9×10÷2 = 45; primer año 9 ÷ 45 = 0,2.
  definition result.amortisation_years equals 9
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.sum_of_digits_applicable = true
  assertion result.first_year_depreciation_share = 0.2
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Digits_Years_19:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation
scope Test_Oracle_LIS_W4IS01_Digits_Years_19:
  # 19 años: suma 19×20÷2 = 190; primer año 19 ÷ 190 = 0,1.
  definition result.amortisation_years equals 19
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.sum_of_digits_applicable = true
  assertion result.first_year_depreciation_share = 0.1
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Digits_Years_39:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation
scope Test_Oracle_LIS_W4IS01_Digits_Years_39:
  # 39 años: suma 39×40÷2 = 780; primer año 39 ÷ 780 = 0,05.
  definition result.amortisation_years equals 39
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.sum_of_digits_applicable = true
  assertion result.first_year_depreciation_share = 0.05
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Digits_Building_10_Years:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation
scope Test_Oracle_LIS_W4IS01_Digits_Building_10_Years:
  # «Los edificios, mobiliario y enseres no podrán acogerse a la amortización mediante números
  # dígitos»: con 10 años el método no es aplicable.
  definition result.amortisation_years equals 10
  definition result.asset_is_building_furniture_or_fixtures equals true
  assertion result.sum_of_digits_applicable = false
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Digits_Years_0_Divisor_Safe:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation
scope Test_Oracle_LIS_W4IS01_Digits_Years_0_Divisor_Safe:
  # zero_divisor: con 0 años la suma de dígitos es 0×1÷2 = 0 y el cociente se blinda con
  # Integer.max of (suma, 1) (ADR 003 §3.e): primer año 0 ÷ 1 = 0,0; no hay cuota que repartir.
  definition result.amortisation_years equals 0
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.first_year_depreciation_share = 0.0
```

## 7. Art. 12.2 — límite de la veinteava parte (5 %) del intangible y del fondo de comercio

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Intangible_100000:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit
scope Test_Oracle_LIS_W4IS01_Intangible_100000:
  # «el límite anual máximo de la veinteava parte de su importe»: 100,000.00 ÷ 20 = 5,000.00 (5 %).
  definition result.intangible_or_goodwill_amount equals $100,000.00
  assertion result.annual_depreciation_limit = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Intangible_25000:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit
scope Test_Oracle_LIS_W4IS01_Intangible_25000:
  # El 5 % del art. 12.2 en su valor exacto: 25,000.00 × 5 % = 1,250.00.
  definition result.intangible_or_goodwill_amount equals $25,000.00
  assertion result.annual_depreciation_limit = $1,250.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Intangible_20:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit
scope Test_Oracle_LIS_W4IS01_Intangible_20:
  # 20,00 ÷ 20 = 1,00 exacto.
  definition result.intangible_or_goodwill_amount equals $20.00
  assertion result.annual_depreciation_limit = $1.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Intangible_20_10:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit
scope Test_Oracle_LIS_W4IS01_Intangible_20_10:
  # 20,10 ÷ 20 = 1,005 → céntimo más próximo, mitad al alza: 1,01 (ADR 003 §3.d).
  definition result.intangible_or_goodwill_amount equals $20.10
  assertion result.annual_depreciation_limit = $1.01
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Intangible_1234_56:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit
scope Test_Oracle_LIS_W4IS01_Intangible_1234_56:
  # 1,234.56 ÷ 20 = 61,728 → 61,73.
  definition result.intangible_or_goodwill_amount equals $1,234.56
  assertion result.annual_depreciation_limit = $61.73
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Intangible_0_00:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit
scope Test_Oracle_LIS_W4IS01_Intangible_0_00:
  # u = $0: sin importe que amortizar el límite es 0,00.
  definition result.intangible_or_goodwill_amount equals $0.00
  assertion result.annual_depreciation_limit = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Intangible_0_01:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit
scope Test_Oracle_LIS_W4IS01_Intangible_0_01:
  # u + 0,01: 0,01 ÷ 20 = 0,0005 → el céntimo más próximo es 0,00.
  definition result.intangible_or_goodwill_amount equals $0.01
  assertion result.annual_depreciation_limit = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Intangible_Negative:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit
scope Test_Oracle_LIS_W4IS01_Intangible_Negative:
  # negative_money: un importe negativo no genera límite deducible; suelo $0 (ADR 003 §4.1).
  definition result.intangible_or_goodwill_amount equals -$1,000.00
  assertion result.annual_depreciation_limit = $0.00
```

## 8. Art. 12.3.e) — libertad de amortización: 300 euros por elemento y 25.000 por período

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Unit_300_Exact:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Unit_300_Exact:
  # u = $300.00: «cuyo valor unitario no exceda de 300 euros» admite el valor exacto. Período de 365
  # días → límite 25,000.00 × 365 ÷ 365 = 25,000.00; la inversión de 10,000.00 cabe entera.
  definition result.new_asset_unit_value equals $300.00
  definition result.investment_in_new_assets equals $10,000.00
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Unit_299_99:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Unit_299_99:
  # u − 0,01 del umbral de 300 euros: por debajo del tope, la inversión cabe entera → 10,000.00.
  definition result.new_asset_unit_value equals $299.99
  definition result.investment_in_new_assets equals $10,000.00
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Unit_300_01:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Unit_300_01:
  # u + 0,01: 300,01 excede de 300 euros, el elemento se sale de la letra e) → nada deducible.
  definition result.new_asset_unit_value equals $300.01
  definition result.investment_in_new_assets equals $10,000.00
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Unit_0_00:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Unit_0_00:
  # u = $0 del valor unitario: no excede de 300 euros, así que el tope no impide la deducción.
  definition result.new_asset_unit_value equals $0.00
  definition result.investment_in_new_assets equals $10,000.00
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Investment_0_00:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Investment_0_00:
  # u = $0 de la inversión: sin inversión no hay cantidad que deducir.
  definition result.new_asset_unit_value equals $100.00
  definition result.investment_in_new_assets equals $0.00
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Investment_0_01:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Investment_0_01:
  # u + 0,01 sobre el $0 de la inversión: 0,01 cabe en el límite del período → 0,01.
  definition result.new_asset_unit_value equals $100.00
  definition result.investment_in_new_assets equals $0.01
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Limit_24999_99:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Limit_24999_99:
  # u − 0,01 del límite: 24,999.99 cabe entero en el límite del período → 24,999.99.
  definition result.new_asset_unit_value equals $100.00
  definition result.investment_in_new_assets equals $24,999.99
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $24,999.99
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Limit_25000_Exact:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Limit_25000_Exact:
  # u = $25,000.00: 25,000.00 × 365 ÷ 365 = 25,000.00, la inversión entera.
  definition result.new_asset_unit_value equals $100.00
  definition result.investment_in_new_assets equals $25,000.00
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $25,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Limit_25000_01:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Limit_25000_01:
  # u + 0,01: la inversión excede el límite del período y se corta en 25,000.00.
  definition result.new_asset_unit_value equals $100.00
  definition result.investment_in_new_assets equals $25,000.01
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $25,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Prorated_73_Days:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Prorated_73_Days:
  # «Si el período impositivo tuviera una duración inferior a un año»: 73 ÷ 365 = 0,2;
  # 25,000.00 × 0,2 = 5,000.00. La inversión de 10,000.00 se corta en el límite prorrateado.
  definition result.new_asset_unit_value equals $100.00
  definition result.investment_in_new_assets equals $10,000.00
  definition result.tax_period_days equals 73
  assertion result.deductible_free_depreciation = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Prorated_73_Days_Below_Limit:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Prorated_73_Days_Below_Limit:
  # El límite prorrateado es 5,000.00 y la inversión de 4,000.00 queda por debajo → 4,000.00.
  definition result.new_asset_unit_value equals $100.00
  definition result.investment_in_new_assets equals $4,000.00
  definition result.tax_period_days equals 73
  assertion result.deductible_free_depreciation = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Prorated_182_Days_Rounding:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Prorated_182_Days_Rounding:
  # Prorrateo con redondeo único: 25,000.00 × 182 ÷ 365 = 12.465,753424… → 12,465.75
  # (cadena en decimal y una sola conversión a money, ADR 003 §3.c.1 y §3.d).
  definition result.new_asset_unit_value equals $100.00
  definition result.investment_in_new_assets equals $20,000.00
  definition result.tax_period_days equals 182
  assertion result.deductible_free_depreciation = $12,465.75
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Days_0_Divisor_Safe:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Days_0_Divisor_Safe:
  # zero_divisor: un período de 0 días no puede romper el prorrateo; la proporción es 0 y el límite
  # del período queda en 0,00, así que no hay libertad de amortización que aplicar.
  definition result.new_asset_unit_value equals $100.00
  definition result.investment_in_new_assets equals $10,000.00
  definition result.tax_period_days equals 0
  assertion result.deductible_free_depreciation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Free_Negative_Investment:
  output result scope Lis_value_corrections.LisFreeDepreciation
scope Test_Oracle_LIS_W4IS01_Free_Negative_Investment:
  # negative_money: sin inversión positiva no hay libertad de amortización; suelo $0 (ADR 003 §4.1).
  definition result.new_asset_unit_value equals $100.00
  definition result.investment_in_new_assets equals -$1,000.00
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $0.00
```

## 9. Art. 13.1 — deterioro de créditos: circunstancias a) a d) y exclusiones 1.º a 3.º

Los escenarios neutros usan `due_date = |2025-01-15|` y `accrual_date = |2025-06-30|` (cinco meses y
medio: el plazo de seis meses no ha transcurrido) con todas las circunstancias y exclusiones a
`false`.

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_No_Circumstance:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_No_Circumstance:
  # Sin ninguna de las circunstancias a) a d) no hay pérdida deducible: 10,000.00 no deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-06-30|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Six_Months_Elapsed:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Six_Months_Elapsed:
  # a) «haya transcurrido el plazo de 6 meses desde el vencimiento»: de 2025-01-15 a 2025-07-16 el
  # plazo está vencido (art. 5.1 CC: de fecha a fecha, vence el 2025-07-15) → deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-07-16|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $10,000.00
  assertion result.non_deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Six_Months_Exact_Day:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Six_Months_Exact_Day:
  # Frontera del plazo, día del vencimiento (2025-07-15, seis meses de fecha a fecha): el plazo vence
  # ese día y todavía no ha transcurrido (ADR 003 §2.1, «superior a» estricto) → no deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-07-15|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Six_Months_One_Day_Short:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Six_Months_One_Day_Short:
  # Un día antes del vencimiento (2025-07-14): falta un día de los seis meses → no deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-07-14|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Leap_Day_Plus_One:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Leap_Day_Plus_One:
  # boundary_dates: vencimiento el 29 de febrero bisiesto (|2024-02-29|). Seis meses de fecha a
  # fecha vencen el 2024-08-29; el devengo el 2024-08-30 ya los tiene transcurridos → deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2024-02-29|
  definition result.accrual_date equals |2024-08-30|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Leap_Day_Exact_Month:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Leap_Day_Exact_Month:
  # boundary_dates: mismo vencimiento el 2024-02-29 y devengo el día del aniversario (2024-08-29):
  # el plazo vence ese día y aún no ha transcurrido → no deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2024-02-29|
  definition result.accrual_date equals |2024-08-29|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Month_End_Vencimiento:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Month_End_Vencimiento:
  # boundary_dates: vencimiento en fin de mes (|2025-01-31|) y devengo en fin de mes (|2025-06-30|).
  # De 31 de enero a 30 de junio faltan seis meses menos un día → no deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-31|
  definition result.accrual_date equals |2025-06-30|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Month_End_Expiry_Day:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Month_End_Expiry_Day:
  # Mismo vencimiento en fin de mes: 2025-01-31 + 6 meses = 2025-07-31 (julio tiene día 31, así que
  # no hay recorte al último del mes). Ese día el plazo vence y todavía no ha transcurrido, porque
  # «haya transcurrido» exige el día siguiente (ADR 011 §11: accrual_date > add_round_down 6 meses).
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-31|
  definition result.accrual_date equals |2025-07-31|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Month_End_Day_After_Expiry:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Month_End_Day_After_Expiry:
  # El día siguiente al vencimiento del fin de mes (2025-08-01 > 2025-07-31): el plazo ha
  # transcurrido → deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-31|
  definition result.accrual_date equals |2025-08-01|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $10,000.00
  assertion result.non_deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Month_End_Clipped_Expiry_Day:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Month_End_Clipped_Expiry_Day:
  # boundary_dates: vencimiento el último día de agosto (|2025-08-31|). En febrero no existe el día
  # 31, así que el art. 5.1 CC hace vencer el plazo el último día del mes, |2026-02-28| (2026 no es
  # bisiesto; ADR 003 §2.2: Date.add_round_down of |2025-08-31|, 6 month). Ese día el plazo vence y
  # todavía no ha transcurrido → no deducible (ADR 011 §11).
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-08-31|
  definition result.accrual_date equals |2026-02-28|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Month_End_Clipped_Day_After:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Month_End_Clipped_Day_After:
  # El día siguiente al vencimiento recortado al último de febrero (|2026-03-01| > |2026-02-28|): el
  # plazo ha transcurrido → deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-08-31|
  definition result.accrual_date equals |2026-03-01|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $10,000.00
  assertion result.non_deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Insolvency_Proceedings:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Insolvency_Proceedings:
  # b) «Que el deudor esté declarado en situación de concurso»: basta la circunstancia, sin esperar
  # los seis meses → deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-06-30|
  definition result.debtor_declared_in_insolvency_proceedings equals true
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Asset_Concealment:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Asset_Concealment:
  # c) «Que el deudor esté procesado por el delito de alzamiento de bienes» → deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-06-30|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals true
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Judicial_Claim:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Judicial_Claim:
  # d) «reclamadas judicialmente o sean objeto de un litigio judicial o procedimiento arbitral» →
  # deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-06-30|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals true
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Public_Entity_Excluded:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Public_Entity_Excluded:
  # Exclusión 1.º: crédito adeudado por entidad de derecho público sin procedimiento sobre su
  # existencia o cuantía, aunque hayan pasado los seis meses → no deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-07-16|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals true
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Public_Entity_Exception:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Public_Entity_Exception:
  # «excepto que sean objeto de un procedimiento arbitral o judicial que verse sobre su existencia o
  # cuantía»: la exclusión 1.º cede y el crédito vuelve a ser deducible.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-07-16|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals true
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals true
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $10,000.00
  assertion result.non_deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Related_Party_Excluded:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Related_Party_Excluded:
  # Exclusión 2.º: crédito adeudado por entidad vinculada que no está en concurso con liquidación
  # abierta → no deducible aunque hayan pasado los seis meses.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-07-16|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals true
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Related_Party_Exception:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Related_Party_Exception:
  # «salvo que estén en situación de concurso y se haya producido la apertura de la fase de
  # liquidación»: la exclusión 2.º cede y el concurso (circunstancia b) sostiene la deducción.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-06-30|
  definition result.debtor_declared_in_insolvency_proceedings equals true
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals true
  definition result.related_party_liquidation_phase_opened equals true
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $10,000.00
  assertion result.non_deductible_impairment_loss = $0.00
```

**Matriz del ordinal 2.º del párrafo final del art. 13.1.** Para un crédito adeudado por una persona
o entidad vinculada cuyo plazo de seis meses ya ha transcurrido —de modo que la circunstancia a) del
apartado 1 concurre y la deducción se abre—, el «salvo» exige las dos cosas a la vez: «que estén en
situación de concurso **y** se haya producido la apertura de la fase de liquidación por el juez». Las
cuatro combinaciones de `debtor_declared_in_insolvency_proceedings` (concurso) y
`related_party_liquidation_phase_opened` (apertura de la fase de liquidación) son:

| concurso | liquidación | ordinal 2.º | resultado | caso |
| --- | --- | --- | --- | --- |
| `false` | `false` | excluye: la vinculación basta | 0,00 deducible | `..._Related_Party_Excluded` |
| `true` | `true` | el «salvo» cede: concurso y apertura | 10.000,00 deducible | `..._Related_Party_Exception` |
| `true` | `false` | excluye: falta la apertura de la fase | 0,00 deducible | `..._Related_Party_Insolvency_Only` |
| `false` | `true` | excluye: falta la declaración de concurso | 0,00 deducible | `..._Related_Party_Liquidation_Only` |

Con uno solo de los dos hechos no cede la exclusión: la pérdida vuelve a ser íntegramente no
deducible aunque el crédito esté vencido desde hace más de seis meses. Los dos casos siguientes fijan
las dos combinaciones mixtas.

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Related_Party_Insolvency_Only:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Related_Party_Insolvency_Only:
  # Salvedad incompleta: (concurso, liquidación) = (true, false). El ordinal 2.º del párrafo final del
  # art. 13.1 pide «estén en situación de concurso y se haya producido la apertura de la fase de
  # liquidación por el juez»; con la declaración de concurso pero sin la apertura de la fase, la
  # exclusión de los créditos de vinculadas no cede. La circunstancia a) del apartado 1 sí concurre
  # (de 2025-01-15 a 2025-07-16 el plazo de seis meses ha transcurrido), así que la deducción se abre
  # y solo el ordinal 2.º la cierra → 10,000.00 no deducibles.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-07-16|
  definition result.debtor_declared_in_insolvency_proceedings equals true
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals true
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Related_Party_Liquidation_Only:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Related_Party_Liquidation_Only:
  # Salvedad incompleta: (concurso, liquidación) = (false, true). La apertura de la fase de
  # liquidación sin la declaración de concurso del deudor no completa la conjunción del ordinal 2.º
  # («estén en situación de concurso Y se haya producido la apertura…»): sigue sin ceder la exclusión
  # de los créditos de vinculadas. La circunstancia a) del apartado 1 concurre (de 2025-01-15 a
  # 2025-07-16 han transcurrido los seis meses) y la b) no, de modo que la deducción se abre por a) y
  # la cierra el ordinal 2.º → 10,000.00 no deducibles.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-07-16|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals true
  definition result.related_party_liquidation_phase_opened equals true
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Global_Estimate_Excluded:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Global_Estimate_Excluded:
  # Exclusión 3.º: «estimaciones globales del riesgo de insolvencias» no son deducibles en ningún
  # caso, ni con los seis meses transcurridos ni con el deudor en concurso.
  definition result.impairment_loss_amount equals $10,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-07-16|
  definition result.debtor_declared_in_insolvency_proceedings equals true
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals true
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Amount_0_00:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Amount_0_00:
  # u = $0 del importe del deterioro: no hay pérdida que repartir entre las dos salidas.
  definition result.impairment_loss_amount equals $0.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-07-16|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Amount_0_01:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Amount_0_01:
  # u + 0,01: con el plazo transcurrido, el céntimo entero es deducible.
  definition result.impairment_loss_amount equals $0.01
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-07-16|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.01
  assertion result.non_deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Credit_Negative_Amount:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Credit_Negative_Amount:
  # negative_money: una pérdida negativa no es un gasto; la salida deducible se acota en $0
  # (ADR 003 §4.1) pese a que el plazo esté transcurrido.
  definition result.impairment_loss_amount equals -$1,000.00
  definition result.due_date equals |2025-01-15|
  definition result.accrual_date equals |2025-07-16|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
```

## 10. Art. 13.2 — deterioro de elementos patrimoniales no deducible

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Asset_PPE:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Asset_PPE:
  # a) «Las pérdidas por deterioro del inmovilizado material, inversiones inmobiliarias e
  # inmovilizado intangible» → 10,000.00 no deducibles.
  definition result.asset_impairment_loss_amount equals $10,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals true
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals false
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals false
  definition result.article_21_1_b_requirement_met equals false
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.00
  assertion result.non_deductible_asset_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Asset_Intangible_Including_Goodwill:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Asset_Intangible_Including_Goodwill:
  # a) in fine: «incluido el fondo de comercio» → no deducible.
  definition result.asset_impairment_loss_amount equals $10,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals true
  definition result.relates_to_equity_instruments equals false
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals false
  definition result.article_21_1_b_requirement_met equals false
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.00
  assertion result.non_deductible_asset_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Asset_Debt_Securities:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Asset_Debt_Securities:
  # c) «Las pérdidas por deterioro de los valores representativos de deuda» → no deducible, sin
  # excepción alguna (ni con el 5 % ni con el 10 %).
  definition result.asset_impairment_loss_amount equals $10,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals false
  definition result.relates_to_debt_securities equals true
  definition result.article_21_1_a_requirement_met equals true
  definition result.article_21_1_b_requirement_met equals true
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.00
  assertion result.non_deductible_asset_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Asset_Equity_5_Percent_Met:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Asset_Equity_5_Percent_Met:
  # 13.2.b) 1.ª: se cumple el art. 21.1.a) (participación de al menos el 5 %), así que la exclusión
  # no se cierra y el deterioro de la participación es deducible.
  definition result.asset_impairment_loss_amount equals $10,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals true
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals true
  definition result.article_21_1_b_requirement_met equals false
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $10,000.00
  assertion result.non_deductible_asset_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Asset_Equity_Below_5_Percent:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Asset_Equity_Below_5_Percent:
  # 13.2.b) 1.ª: no se cumple el 5 % del art. 21.1.a) y la participada es residente, así que la 2.ª
  # condición no se examina → no deducible.
  definition result.asset_impairment_loss_amount equals $10,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals true
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals false
  definition result.article_21_1_b_requirement_met equals false
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.00
  assertion result.non_deductible_asset_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Asset_Equity_Non_Resident_Both:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Asset_Equity_Non_Resident_Both:
  # 13.2.b) 1.ª y 2.ª a la vez: no se cumple el 5 % y, siendo la participada no residente, sí se
  # cumple el art. 21.1.b) (tributó al menos al 10 %) → no deducible.
  definition result.asset_impairment_loss_amount equals $10,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals true
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals false
  definition result.article_21_1_b_requirement_met equals true
  definition result.participation_in_non_resident_entity equals true
  assertion result.deductible_asset_impairment_loss = $0.00
  assertion result.non_deductible_asset_impairment_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Asset_Equity_Non_Resident_No_Foreign_Tax:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Asset_Equity_Non_Resident_No_Foreign_Tax:
  # 13.2.b) 2.ª no se cumple (la participada no residente no tributó al 10 %), así que la exclusión
  # no se cierra aunque falte el 5 % → el deterioro es deducible.
  definition result.asset_impairment_loss_amount equals $10,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals true
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals false
  definition result.article_21_1_b_requirement_met equals false
  definition result.participation_in_non_resident_entity equals true
  assertion result.deductible_asset_impairment_loss = $10,000.00
  assertion result.non_deductible_asset_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Asset_No_Letter_Applies:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Asset_No_Letter_Applies:
  # Sin ninguna de las tres letras del art. 13.2 (no es inmovilizado, ni participación, ni deuda) la
  # pérdida no está en la lista de no deducibles → deducible.
  definition result.asset_impairment_loss_amount equals $10,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals false
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals false
  definition result.article_21_1_b_requirement_met equals false
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $10,000.00
  assertion result.non_deductible_asset_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Asset_Amount_0_00:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Asset_Amount_0_00:
  # u = $0: sin pérdida registrada, las dos salidas son 0,00.
  definition result.asset_impairment_loss_amount equals $0.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals true
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals false
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals false
  definition result.article_21_1_b_requirement_met equals false
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.00
  assertion result.non_deductible_asset_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Asset_Amount_0_01_Deductible:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Asset_Amount_0_01_Deductible:
  # u + 0,01: un céntimo de deterioro de una participación con el 5 % cumplido → deducible.
  definition result.asset_impairment_loss_amount equals $0.01
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals true
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals true
  definition result.article_21_1_b_requirement_met equals false
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.01
  assertion result.non_deductible_asset_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS01_Asset_Negative_Amount:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction
scope Test_Oracle_LIS_W4IS01_Asset_Negative_Amount:
  # negative_money: una reversión del deterioro no es una pérdida deducible; la salida se acota en
  # $0 (ADR 003 §4.1).
  definition result.asset_impairment_loss_amount equals -$1,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals true
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals true
  definition result.article_21_1_b_requirement_met equals false
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.00
```

## 11. Cobertura declarada

- **Art. 12.1.a):** las 33 filas con cifras de la tabla, una por elemento amortizable, con
  `importe = valor × coeficiente`; más las fronteras de `$0` (`$0` y `$0.01`), un valor negativo y dos
  importes con fracción de céntimo para fijar el redondeo único.
- **Art. 12.1.b):** los cortes de 5 y 8 años en `u − 1`, `u` y `u + 1` (4, 5, 7, 8 y 9 años; 6 años
  añade el interior del tramo central), el suelo del 11 % = 0,11 (25, 50 y 100 años), el veto de
  edificios, mobiliario y enseres y el divisor `amortisation_years` a 0. El 11 % exacto no es
  alcanzable con un número entero de años (`100 × k ÷ n = 11` no tiene solución entera para k = 1,5,
  2 ni 2,5), por eso el suelo se prueba por exceso (12,5 % = 0,125) y por defecto (10 % = 0,10,
  5 % = 0,05 y 2,5 % = 0,025, todos al 0,11).
- **Art. 12.1.c):** la suma de dígitos y la cuota del primer año en 1, 3, 4, 9, 19 y 39 años, la
  aplicabilidad en 5 y 8 años, el veto de edificios y enseres y la suma cero.
- **Art. 12.2:** la veinteava parte con importes redondos y con fracción de céntimo, `$0`, `$0.01` y un
  importe negativo; el 5 % exacto se prueba con 25.000,00 → 1.250,00.
- **Art. 12.3.e):** `$299.99`, `$300.00` y `$300.01` del valor unitario; `$24,999.99`, `$25,000.00` y
  `$25,000.01` de la inversión; el prorrateo a 73 y 182 días (0,2 exacto y 12.465,753424… que redondea
  a 12.465,75); `tax_period_days` a 0 y una inversión negativa.
- **Art. 13.1:** las cuatro circunstancias por separado, las tres exclusiones y las dos excepciones
  del texto; el plazo de seis meses en `u − 1`, `u` y `u + 1` días con dos fechas de fin de mes
  (`|2025-01-31|`, `|2025-06-30|`, `|2025-07-31|`), el 29 de febrero bisiesto (`|2024-02-29|`,
  `|2024-08-29|`, `|2024-08-30|`) y el vencimiento en fin de mes que se recorta al último día de
  febrero (`|2025-08-31|` → `|2026-02-28|`, `|2026-03-01|`); `$0`, `$0.01` y un importe negativo.
- **Art. 13.2:** las tres letras, la doble condición de la letra b) en sus combinaciones de
  participación (residente y no residente, con y sin el 5 % y el 10 %), `$0`, `$0.01` y un importe
  negativo.
- **Escala y cuota íntegra:** no aplican. Los arts. 12 y 13 no fijan escala ni tramos; la escala del
  Impuesto sobre Sociedades (art. 29) y el contraste de la columna «cuota íntegra» del cuadro del BOE
  son de otro ticket, y ADR 003 §1.2 no se ejercita aquí.
- **`empty_and_singleton_list`:** no aplica; ningún contrato del ticket recibe una lista.
