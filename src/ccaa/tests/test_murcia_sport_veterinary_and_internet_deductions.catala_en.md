> Using Murcia_sport_veterinary_and_internet_deductions
> Using Fiscal_types

# Tests de frontera — W2-MU-17. Acceso a internet en municipios pequeños, práctica deportiva y
# gastos veterinarios

Los umbrales en dinero del ticket —300, 150, 100, 25.000 y 40.000 euros— se prueban en `u-0.01`,
`u` y `u+0.01`, y las bases de las deducciones en `$0` y `$0.01`. Los tres topes (300, 150 y 100
euros) cortan el resultado por arriba, así que su `u+0.01` no es alcanzable como importe final: se
prueba sobre el producto sin tope, que el límite legal devuelve al importe del tope, y se comprueba
además con la cota `< tope + 0,01`. Los umbrales que no son importes se prueban como los trata el
módulo: los 15.000 habitantes en 14.999, 15.000 y 15.001 —«inferior a» deja fuera el valor exacto
(ADR 003 §1.1)—, los 65 años en 64, 65 y 66 —«mayores de» es `>= 65` (ADR 002)— y los porcentajes
del 30 % y del 100 % por el importe que producen sobre una misma base.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con cantidades satisfechas y
bases imponibles negativas en los tres `scope`; y `zero_divisor`, con
`taxpayers_sharing_deduction` a 0 —la precondición que el ADR 003 §4.4 deja al llamador y que el
módulo acota con `Integer.max`—. El prorrateo del art. 1.Dieciocho.3 se contrasta con dos y con tres
contribuyentes, que es donde el reparto deja de ser exacto en céntimos.

Los importes esperados están calculados a mano desde los arts. 1.Dieciocho, 1.Veintidós y
1.Veinticinco del Decreto Legislativo 1/2010, sin ejecutar el módulo.

## Artículo 1.Dieciocho — acceso a internet en municipios de menos de 15.000 habitantes

### Art. 1.Dieciocho.1.a) — frontera de los 15.000 habitantes

```catala
#[test]
declaration scope Test_W2MU17_Dieciocho_Poblacion_Inferior_Al_Umbral:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_W2MU17_Dieciocho_Poblacion_Inferior_Al_Umbral:
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 14999
  definition result.taxpayers_sharing_deduction equals 1
  # u-1 de la letra a): 14.999 habitantes es «inferior a 15.000» y la deducción es el 30 % de
  # 1.000,00 = 300,00, que coincide con el tope del apartado 1.
  assertion result.internet_access_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU17_Dieciocho_Poblacion_En_El_Umbral:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_W2MU17_Dieciocho_Poblacion_En_El_Umbral:
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 15000
  definition result.taxpayers_sharing_deduction equals 1
  # u de la letra a): la población de 15.000 habitantes exactos no es «inferior a 15.000», de modo
  # que el contribuyente no tiene derecho a la deducción aunque gaste 1.000,00 euros.
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU17_Dieciocho_Poblacion_Superior_Al_Umbral:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_W2MU17_Dieciocho_Poblacion_Superior_Al_Umbral:
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 15001
  definition result.taxpayers_sharing_deduction equals 1
  # u+1 de la letra a): por encima del umbral tampoco hay deducción.
  assertion result.internet_access_deduction = $0.00
```

### Art. 1.Dieciocho.1 y 2 — frontera del tope de 300 euros

```catala
#[test]
declaration scope Test_W2MU17_Dieciocho_Tope_Justo_Debajo:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_W2MU17_Dieciocho_Tope_Justo_Debajo:
  definition result.internet_access_amounts equals $999.97
  definition result.municipality_population equals 14999
  definition result.taxpayers_sharing_deduction equals 1
  # Frontera inferior del tope: el 30 % de 999,97 euros son 299,991, que redondeados al céntimo
  # dan 299,99 y se cobran íntegros porque no alcanzan los 300 euros del apartado 1.
  assertion result.internet_access_deduction = $299.99
```

```catala
#[test]
declaration scope Test_W2MU17_Dieciocho_Tope_En_El_Umbral:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_W2MU17_Dieciocho_Tope_En_El_Umbral:
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 14999
  definition result.taxpayers_sharing_deduction equals 1
  # u del tope: el 30 % de 1.000,00 euros son exactamente 300,00, el límite máximo del apartado 1.
  assertion result.internet_access_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU17_Dieciocho_Tope_Justo_Encima:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_W2MU17_Dieciocho_Tope_Justo_Encima:
  definition result.internet_access_amounts equals $1,000.03
  definition result.municipality_population equals 14999
  definition result.taxpayers_sharing_deduction equals 1
  # Frontera superior del tope: el 30 % de 1.000,03 euros son 300,009, es decir 300,01 antes de
  # acotar; el límite máximo del apartado 1 lo deja en 300,00.
  assertion result.internet_access_deduction < $300.01
  assertion result.internet_access_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU17_Dieciocho_Tope_Se_Aplica_Al_Conjunto_Del_Ejercicio:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_W2MU17_Dieciocho_Tope_Se_Aplica_Al_Conjunto_Del_Ejercicio:
  definition result.internet_access_amounts equals $2,000.00
  definition result.municipality_population equals 14999
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 1.Dieciocho.2: el tope se aplica «respecto a todas las cantidades satisfechas durante el
  # ejercicio». Con dos contratos simultáneos el 30 % serían 600,00 y la deducción es 300,00.
  assertion result.internet_access_deduction = $300.00
```

### Art. 1.Dieciocho.3 — prorrateo entre los contribuyentes de la vivienda

```catala
#[test]
declaration scope Test_W2MU17_Dieciocho_Prorrateo_Dos_Contribuyentes:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_W2MU17_Dieciocho_Prorrateo_Dos_Contribuyentes:
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 14999
  definition result.taxpayers_sharing_deduction equals 2
  # Art. 1.Dieciocho.3: la deducción de 300,00 se prorratea «a partes iguales» entre dos
  # contribuyentes y cada uno aplica 150,00.
  assertion result.internet_access_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2MU17_Dieciocho_Prorrateo_Tres_Contribuyentes:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_W2MU17_Dieciocho_Prorrateo_Tres_Contribuyentes:
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 14999
  definition result.taxpayers_sharing_deduction equals 3
  # Art. 1.Dieciocho.3 con tres contribuyentes: 300,00 entre tres son 100,00 para cada uno. El
  # reparto se compone en `decimal` y la conversión a `money` es única (nota 1 del módulo).
  assertion result.internet_access_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2MU17_Dieciocho_Prorrateo_Divisor_Cero:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_W2MU17_Dieciocho_Prorrateo_Divisor_Cero:
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 14999
  definition result.taxpayers_sharing_deduction equals 0
  # Clase `zero_divisor`: cero contribuyentes es un dato fuera de contrato (el llamador entrega un
  # entero >= 1). El divisor se acota con `Integer.max` y la deducción del único contribuyente con
  # derecho no se ve alterada: 300,00.
  assertion result.internet_access_deduction = $300.00
```

### `$0`, `$0.01` y cantidades negativas

```catala
#[test]
declaration scope Test_W2MU17_Dieciocho_Cantidades_Cero:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_W2MU17_Dieciocho_Cantidades_Cero:
  definition result.internet_access_amounts equals $0.00
  definition result.municipality_population equals 14999
  definition result.taxpayers_sharing_deduction equals 1
  # Sin cantidades satisfechas el 30 % es 0,00.
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU17_Dieciocho_Cantidades_Un_Centimo:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_W2MU17_Dieciocho_Cantidades_Un_Centimo:
  definition result.internet_access_amounts equals $0.01
  definition result.municipality_population equals 14999
  definition result.taxpayers_sharing_deduction equals 1
  # Un céntimo de cuota: el 30 % son 0,003 y el redondeo a céntimos deja 0,00.
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU17_Dieciocho_Cantidades_Negativas:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_W2MU17_Dieciocho_Cantidades_Negativas:
  definition result.internet_access_amounts equals -$500.00
  definition result.municipality_population equals 14999
  definition result.taxpayers_sharing_deduction equals 1
  # Clase `negative_money`: el 30 % de (-500,00) son -150,00; sin el suelo, la deducción restaría
  # 150 euros de la cuota en lugar de añadir nada (ADR 003 §4.1).
  assertion result.internet_access_deduction = $0.00
```

## Artículo 1.Veintidós — práctica del deporte y actividades saludables

### Art. 1.Veintidós.1 — el 30 % y el 100 % de las cantidades

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Porcentaje_General:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Porcentaje_General:
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Art. 1.Veintidós.1: el 30 % de 100,00 euros son 30,00, por debajo del tope de 150.
  assertion result.sport_and_healthy_activities_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Edad_Justo_Debajo_De_Sesenta_Y_Cinco:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Edad_Justo_Debajo_De_Sesenta_Y_Cinco:
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 64
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Frontera inferior del umbral de edad: con 64 años cumplidos el contribuyente no es «mayor de
  # sesenta y cinco» y la deducción se queda en el 30 %, 30,00.
  assertion result.sport_and_healthy_activities_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Edad_En_El_Umbral:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Edad_En_El_Umbral:
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 65
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u del umbral de edad: 65 años cumplidos ya son «mayores de sesenta y cinco» (ADR 002) y la
  # deducción asciende al 100 % de las cantidades, 100,00.
  assertion result.sport_and_healthy_activities_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Edad_Justo_Encima_Del_Umbral:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Edad_Justo_Encima_Del_Umbral:
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 66
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u+1 del umbral de edad: el 100 % se mantiene por encima de los 65 años.
  assertion result.sport_and_healthy_activities_deduction = $100.00
```

### Art. 1.Veintidós.1, párrafo cuarto — frontera del tope de 150 euros

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Tope_Justo_Debajo:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Tope_Justo_Debajo:
  definition result.sport_expenses equals $499.97
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Frontera inferior del tope: el 30 % de 499,97 euros son 149,991, que redondeados dan 149,99.
  assertion result.sport_and_healthy_activities_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Tope_En_El_Umbral:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Tope_En_El_Umbral:
  definition result.sport_expenses equals $500.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u del tope: el 30 % de 500,00 euros son exactamente los 150,00 del límite máximo anual.
  assertion result.sport_and_healthy_activities_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Tope_Justo_Encima:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Tope_Justo_Encima:
  definition result.sport_expenses equals $500.03
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Frontera superior del tope: el 30 % de 500,03 euros son 150,009, es decir 150,01 antes de
  # acotar; el límite máximo anual lo deja en 150,00.
  assertion result.sport_and_healthy_activities_deduction < $150.01
  assertion result.sport_and_healthy_activities_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Cien_Por_Ciento_Con_Tope:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Cien_Por_Ciento_Con_Tope:
  definition result.sport_expenses equals $200.00
  definition result.taxpayer_age equals 65
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Art. 1.Veintidós.1: para un mayor de sesenta y cinco años el 100 % de 200,00 euros serían
  # 200,00, pero el tope anual de 150,00 lo recorta.
  assertion result.sport_and_healthy_activities_deduction = $150.00
```

### Art. 1.Veintidós.2 — frontera de 25.000 euros en individual y de 40.000 en conjunta

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Base_Individual_Justo_Debajo:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Base_Individual_Justo_Debajo:
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u-0,01 del límite individual: la suma de bases es 24.999,99, inferior a 25.000, y el
  # contribuyente tiene derecho al 30 % de 100,00 euros.
  assertion result.sport_and_healthy_activities_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Base_Individual_En_El_Umbral:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Base_Individual_En_El_Umbral:
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u del límite individual: «no supere» es `<=` (ADR 003 §1.1), así que 25.000,00 exactos dan
  # derecho a la deducción.
  assertion result.sport_and_healthy_activities_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Base_Individual_Justo_Encima:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Base_Individual_Justo_Encima:
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u+0,01 del límite individual: 25.000,01 ya supera el umbral y no hay deducción.
  assertion result.sport_and_healthy_activities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Base_Individual_Repartida_En_El_Umbral:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Base_Individual_Repartida_En_El_Umbral:
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  # Art. 1.Veintidós.2: el límite se mide sobre «la cantidad resultante de la suma» de las dos
  # bases. 20.000 más 5.000,00 son 25.000,00 exactos y el derecho se conserva.
  assertion result.sport_and_healthy_activities_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Base_Conjunta_Justo_Debajo:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Base_Conjunta_Justo_Debajo:
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # u-0,01 del límite conjunto: 39.999,99 es inferior a 40.000 y da derecho a la deducción. La
  # misma base en individual superaría el límite de 25.000.
  assertion result.sport_and_healthy_activities_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Base_Conjunta_En_El_Umbral:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Base_Conjunta_En_El_Umbral:
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  # u del límite conjunto: 30.000 más 10.000,00 son 40.000,00 exactos y «no supere» mantiene el
  # derecho en la declaración conjunta.
  assertion result.sport_and_healthy_activities_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Base_Conjunta_Justo_Encima:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Base_Conjunta_Justo_Encima:
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # u+0,01 del límite conjunto: 40.000,01 supera el umbral de la declaración conjunta.
  assertion result.sport_and_healthy_activities_deduction = $0.00
```

### `$0`, `$0.01` y bases o cantidades negativas

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Gastos_Cero:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Gastos_Cero:
  definition result.sport_expenses equals $0.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Sin cantidades satisfechas el 30 % es 0,00.
  assertion result.sport_and_healthy_activities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Gastos_Un_Centimo:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Gastos_Un_Centimo:
  definition result.sport_expenses equals $0.01
  definition result.taxpayer_age equals 65
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Un céntimo de gasto al 100 % son 0,01 euros de deducción, el punto superior del cero.
  assertion result.sport_and_healthy_activities_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Gastos_Negativos:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Gastos_Negativos:
  definition result.sport_expenses equals -$1,000.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Clase `negative_money`: el 30 % de (-1.000,00) son -300,00, que el suelo en 0,0 deja en 0,00
  # (ADR 003 §4.1).
  assertion result.sport_and_healthy_activities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veintidos_Base_Negativa:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_W2MU17_Veintidos_Base_Negativa:
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Clase `negative_money`: una base imponible general negativa (dato fuera de dominio del
  # llamador, ADR 003 §4.4) se suma con su signo y el límite del apartado 2 se cumple igual.
  assertion result.sport_and_healthy_activities_deduction = $30.00
```

## Artículo 1.Veinticinco — gastos veterinarios

### Art. 1.Veinticinco.1 — frontera del tope de 100 euros

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Tope_Justo_Debajo:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Tope_Justo_Debajo:
  definition result.veterinary_expenses equals $333.30
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Frontera inferior del tope: el 30 % de 333,30 euros son 99,99, que se cobran íntegros.
  assertion result.veterinary_expenses_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Tope_En_El_Umbral:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Tope_En_El_Umbral:
  definition result.veterinary_expenses equals $333.33
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u del tope: el 30 % de 333,33 euros son 99,999, que redondeados al céntimo son los 100,00 del
  # importe máximo de la deducción.
  assertion result.veterinary_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Tope_Justo_Encima:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Tope_Justo_Encima:
  definition result.veterinary_expenses equals $333.37
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Frontera superior del tope: el 30 % de 333,37 euros son 100,011, es decir 100,01 antes de
  # acotar; el importe máximo del art. 1.Veinticinco.1 lo deja en 100,00.
  assertion result.veterinary_expenses_deduction < $100.01
  assertion result.veterinary_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Porcentaje_General:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Porcentaje_General:
  definition result.veterinary_expenses equals $100.00
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Art. 1.Veinticinco.1: el 30 % de 100,00 euros son 30,00, por debajo del tope.
  assertion result.veterinary_expenses_deduction = $30.00
```

### Art. 1.Veinticinco.2 — frontera de 25.000 euros en individual y de 40.000 en conjunta

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Base_Individual_Justo_Debajo:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Base_Individual_Justo_Debajo:
  definition result.veterinary_expenses equals $100.00
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u-0,01 del límite individual: 24.999,99 da derecho al 30 % de 100,00 euros.
  assertion result.veterinary_expenses_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Base_Individual_En_El_Umbral:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Base_Individual_En_El_Umbral:
  definition result.veterinary_expenses equals $100.00
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u del límite individual: «no supere» es `<=`, así que 25.000,00 exactos conservan el derecho.
  assertion result.veterinary_expenses_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Base_Individual_Justo_Encima:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Base_Individual_Justo_Encima:
  definition result.veterinary_expenses equals $100.00
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u+0,01 del límite individual: 25.000,01 supera el umbral y la deducción es 0,00.
  assertion result.veterinary_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Base_Conjunta_Justo_Debajo:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Base_Conjunta_Justo_Debajo:
  definition result.veterinary_expenses equals $100.00
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # u-0,01 del límite conjunto: 39.999,99 da derecho a la deducción en tributación conjunta.
  assertion result.veterinary_expenses_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Base_Conjunta_En_El_Umbral:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Base_Conjunta_En_El_Umbral:
  definition result.veterinary_expenses equals $100.00
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  # u del límite conjunto: 30.000 más 10.000,00 son 40.000,00 exactos y el derecho se conserva.
  assertion result.veterinary_expenses_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Frontera_Conjunta_U_Literal:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Frontera_Conjunta_U_Literal:
  definition result.veterinary_expenses equals $100.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # u del límite conjunto del art. 1.Veinticinco.2 con la suma de bases en un solo importe:
  # 40.000,00 euros de base general y 0,00 del ahorro no superan el umbral («no supere» es
  # `<=`), así que el 30 % de 100,00 euros son 30,00.
  assertion result.veterinary_expenses_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Base_Conjunta_Justo_Encima:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Base_Conjunta_Justo_Encima:
  definition result.veterinary_expenses equals $100.00
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # u+0,01 del límite conjunto: 40.000,01 supera el umbral de la declaración conjunta.
  assertion result.veterinary_expenses_deduction = $0.00
```

### `$0`, `$0.01` y cantidades negativas

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Gastos_Cero:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Gastos_Cero:
  definition result.veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Sin gastos veterinarios el 30 % es 0,00.
  assertion result.veterinary_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Gastos_Un_Centimo:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Gastos_Un_Centimo:
  definition result.veterinary_expenses equals $0.01
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Un céntimo de gasto: el 30 % son 0,003 y el redondeo a céntimos deja 0,00.
  assertion result.veterinary_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Gastos_Negativos:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Gastos_Negativos:
  definition result.veterinary_expenses equals -$500.00
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Clase `negative_money`: el 30 % de (-500,00) son -150,00 y el suelo en 0,0 deja 0,00.
  assertion result.veterinary_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU17_Veinticinco_Base_Negativa:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_W2MU17_Veinticinco_Base_Negativa:
  definition result.veterinary_expenses equals $100.00
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Clase `negative_money`: la base negativa no supera el límite del apartado 2 y la deducción se
  # practica con normalidad.
  assertion result.veterinary_expenses_deduction = $30.00
```
