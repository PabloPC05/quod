> Using Galicia_empty_dwelling_deductions

# Tests de frontera — W2-GA-12. Deducción por adecuación de inmuebles vacíos (art. 5.Veintidós) y
# por el arrendamiento de viviendas vacías (art. 5.Veintitrés)

Los importes esperados están calculados a mano desde el Decreto Legislativo 1/2011, sin ejecutar el
módulo.

**Art. 5.Veintidós: los dos topes de la base.** El apartado 2 fija la base máxima en 9.000 euros por
vivienda y el apartado 3 la base máxima anual en 3.000 euros por vivienda, y el Manual práctico de
Renta 2025 de la AEAT (epígrafe «Por gastos derivados de la adecuación de un inmueble vacío con
destino al arrendamiento como vivienda», «Cuantía y base máxima de la deducción») reproduce los dos
importes y manda arrastrar el exceso de la base anual «en los 2 ejercicios siguientes». 3.000 × 3 =
9.000, de modo que en un período impositivo solo muerde el tope anual y el de 9.000 euros se agota en
el arrastre: los tres puntos de 9.000 —8.999,99, 9.000,00 y 9.000,01 euros de base con una sola
vivienda— dan 450,00 euros de deducción, no los 1.350,00 que daría leer el 9.000 como tope del
período.

El tope anual se prueba con una vivienda en 2.999,99 euros (el 15 % es 449,9985, que redondea a
450,00), 3.000,00 y 3.000,01 euros, y con 2.900,00 euros de base, que queda por debajo y da 435,00; el
caso que separa el tope de su ausencia es 4.000,00 euros, cuyo 15 % serían 600,00 y queda en 450,00.
El tope total del apartado 5 —6.000 euros cuando conviven dos o las tres viviendas— se prueba con dos
viviendas en 5.999,99, 6.000,00 y 6.000,01 euros de base, con 5.000,00 euros de base (750,00, por
debajo del tope) y con tres viviendas y 7.000,00 euros de base, que quedan en 900,00 y no en los
1.050,00 ni 1.350,00 que daría un tope por vivienda. El producto con fracción de céntimo se fija con
2.345,67 euros, cuyo 15 % es 351,8505 y redondea una sola vez a 351,85.

**Art. 5.Veintidós: la cuota autonómica y los importes extremos.** La deducción se acota en la cuota
con `Money.min` (apartados 1 y 7): 450,00 euros de deducción con una cuota de 100,00 euros dan 100,00,
y con una cuota de 450,00 dan los 450,00 íntegros. La base `$0` se prueba en `$0` y en `$0.01`, que
redondea a cero, y la base negativa de −1.000,00 euros fija que la deducción nunca es negativa
(ADR 003 §4.1). Con cero viviendas arrendadas en el período no hay arrendamiento constituido y la
deducción es nula aunque se acrediten los requisitos.

**Art. 5.Veintitrés: los 500 euros, el prorrateo y los 700 euros de renta.** La cuantía legal se
prueba por el importe que produce: una vivienda da 500,00 euros, dos dan 1.000,00 y tres 1.500,00, con
la mitad de la propiedad 250,00 y con un cuarto 125,00. Los tres puntos de los 500 euros se prueban a
través del prorrateo de dos viviendas —1.000,00 euros de cuantía legal—: el 49,999 % da 499,99, el
50 % da 500,00 y el 50,001 % da 500,01, que es el único redondeo de la cadena. La letra b) del
apartado 3 se compara en el módulo y sus tres puntos son 699,99 euros de renta (dentro), 700,00
(dentro, porque «no supere» es `<=`) y 700,01 (fuera). La cuota autonómica se acota igual que en el
art. 5.Veintidós y la participación cero da una deducción nula.

**Umbrales que el módulo no puede probar.** El valor del inmueble de la letra d) del art. 5.Veintidós.4
—cuyos tres puntos serían $249,999.99; $250,000.00; $250,000.01—, la vacancia de al menos un año, la
conclusión de las obras en dos años, el arrendamiento en seis meses, la duración mínima de tres años,
el máximo de tres viviendas y el parentesco hasta el tercer grado entran agregados en
`requirements_met` por la `catala-metadata` congelada: el módulo no recibe ni fechas ni el valor del
inmueble y no los compara, de modo que sus fronteras se documentan aquí y las acredita el llamador
(ADR 003 §4.2). El cómputo «de fecha a fecha» que el Manual práctico de Renta 2025 hace de la vacancia
—un inmueble vacío desde |2025-12-31| cumple el año en |2026-12-31|— es justamente el tipo de frontera
que queda fuera del módulo.

## Art. 5.Veintidós. Deducción por gastos derivados de la adecuación de un inmueble vacío con destino al arrendamiento como vivienda

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Cero:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Cero:
  # Importe `$0`: sin cantidades satisfechas no hay deducción. Art. 5.Veintidós.1.
  definition result.works_deduction_base equals $0
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Un_Centimo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Un_Centimo:
  # El otro extremo del importe `$0`: un céntimo satisfecho da 0,0015 euros de deducción, que
  # redondea a cero. Art. 5.Veintidós.1.
  definition result.works_deduction_base equals $0.01
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Sin_Requisitos:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Sin_Requisitos:
  # Art. 5.Veintidós.4: sin la vacancia de un año, sin las obras concluidas en dos años, sin el
  # arrendamiento en seis meses, con un valor del inmueble superior a 250.000 euros, con un
  # arrendatario pariente hasta el tercer grado o con más de tres viviendas no hay deducción, aunque
  # la base agote el tope anual.
  definition result.works_deduction_base equals $3,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals false
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Requisitos_Acreditados:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Requisitos_Acreditados:
  # Los requisitos con fecha del apartado 4 entran como un solo hecho acreditado: el módulo no
  # recibe fechas. Un inmueble vacío desde |2025-12-31| que se arrienda el |2026-12-31| cumple el año
  # de la letra a) computado «de fecha a fecha» (Manual práctico de Renta 2025), las obras de la
  # letra b) concluyeron dentro de los dos años y el arrendamiento de la letra c) se formalizó dentro
  # de los seis meses; con todo ello la base del período se acota en 3.000 euros y da 450,00.
  definition result.works_deduction_base equals $3,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Anual_Menos_Un_Centimo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Anual_Menos_Un_Centimo:
  # `u - 0,01` de la base máxima anual por vivienda: el 15 % de 2.999,99 euros es 449,9985, que
  # redondea a 450,00. Art. 5.Veintidós.3.
  definition result.works_deduction_base equals $2,999.99
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Anual_Exacta:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Anual_Exacta:
  # `u` de la base máxima anual por vivienda: 3.000,00 euros de base dan el 15 % exacto, 450,00.
  # Art. 5.Veintidós.3.
  definition result.works_deduction_base equals $3,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Anual_Mas_Un_Centimo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Anual_Mas_Un_Centimo:
  # `u + 0,01` de la base máxima anual por vivienda: el 15 % de 3.000,01 euros es 450,0015 y la base
  # se acota antes del porcentaje, así que la deducción sigue siendo 450,00. Art. 5.Veintidós.3.
  definition result.works_deduction_base equals $3,000.01
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Anual_Por_Debajo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Anual_Por_Debajo:
  # Base claramente por debajo del tope anual: el 15 % de 2.900,00 euros es 435,00 y no lo alcanza.
  # Art. 5.Veintidós.3.
  definition result.works_deduction_base equals $2,900.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $435.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Anual_Aplica:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Anual_Aplica:
  # La base que separa el tope de su ausencia con una sola vivienda: el 15 % de 4.000,00 euros es
  # 600,00 y el apartado 3 lo acota en los 3.000 euros de base, es decir, 450,00 de deducción.
  definition result.works_deduction_base equals $4,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Fraccion_De_Centimo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Fraccion_De_Centimo:
  # Redondeo único (ADR 003 §3.d.1): el 15 % de 2.345,67 euros es 351,8505, que redondea una sola vez
  # al céntimo, 351,85. Art. 5.Veintidós.1.
  definition result.works_deduction_base equals $2,345.67
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $351.85
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Total_Menos_Un_Centimo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Total_Menos_Un_Centimo:
  # `u - 0,01` de la base máxima total anual con dos viviendas: el 15 % de 5.999,99 euros es
  # 899,9985, que redondea a 900,00. Art. 5.Veintidós.5.
  definition result.works_deduction_base equals $5,999.99
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Total_Exacta:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Total_Exacta:
  # `u` de la base máxima total anual con dos viviendas: 6.000,00 euros de base dan el 15 % exacto,
  # 900,00. Art. 5.Veintidós.5.
  definition result.works_deduction_base equals $6,000.00
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Total_Mas_Un_Centimo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Total_Mas_Un_Centimo:
  # `u + 0,01` de la base máxima total anual con dos viviendas: el 15 % de 6.000,01 euros es
  # 900,0015 y la base se acota antes del porcentaje, así que la deducción sigue siendo 900,00.
  # Art. 5.Veintidós.5.
  definition result.works_deduction_base equals $6,000.01
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Total_Por_Debajo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Total_Por_Debajo:
  # Con dos viviendas y 5.000,00 euros de base, el 15 % son 750,00 y el tope total no llega a
  # aplicarse. Art. 5.Veintidós.5.
  definition result.works_deduction_base equals $5,000.00
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Total_Tres_Viviendas:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Maxima_Total_Tres_Viviendas:
  # El tope del apartado 5 es total y anual: con tres viviendas y 7.000,00 euros de base la
  # deducción es el 15 % de 6.000 euros, 900,00, y no el 15 % de 7.000 (1.050,00) ni de 9.000
  # (1.350,00) que daría un tope por vivienda. Art. 5.Veintidós.5.
  definition result.works_deduction_base equals $7,000.00
  definition result.dwellings_leased_in_period equals 3
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Cero_Viviendas:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Cero_Viviendas:
  # Art. 5.Veintidós.1: la deducción es del «periodo impositivo en que se constituya el
  # arrendamiento». Sin vivienda arrendada en el período no hay base y la deducción es nula aunque
  # se acrediten los requisitos.
  definition result.works_deduction_base equals $3,000.00
  definition result.dwellings_leased_in_period equals 0
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Total_Nueve_Mil_Menos_Un_Centimo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Total_Nueve_Mil_Menos_Un_Centimo:
  # `u - 0,01` de la base máxima del apartado 2: 8.999,99 euros de base con una vivienda se acotan
  # en los 3.000 euros anuales del apartado 3 y dan 450,00. Art. 5.Veintidós.2 y 3.
  definition result.works_deduction_base equals $8,999.99
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Total_Nueve_Mil_Exacta:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Total_Nueve_Mil_Exacta:
  # `u` de la base máxima del apartado 2: 9.000,00 euros con una vivienda dan 450,00 y no los
  # 1.350,00 que daría leer los 9.000 como tope del período. Art. 5.Veintidós.2 y 3.
  definition result.works_deduction_base equals $9,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Total_Nueve_Mil_Mas_Un_Centimo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Total_Nueve_Mil_Mas_Un_Centimo:
  # `u + 0,01` de la base máxima del apartado 2: 9.000,01 euros con una vivienda siguen dando
  # 450,00 porque muerde el tope anual y el exceso se arrastra. Art. 5.Veintidós.2 y 3.
  definition result.works_deduction_base equals $9,000.01
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Cuota_Autonomica_Menor:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Cuota_Autonomica_Menor:
  # Art. 5.Veintidós.1 y 7: «La aplicación de la deducción no podrá dar como resultado una cuota
  # autonómica negativa». Con 100,00 euros de cuota la deducción de 450,00 se acota en 100,00.
  definition result.works_deduction_base equals $3,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $100.00
  assertion result.empty_dwelling_refurbishment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Cuota_Autonomica_Exacta:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Cuota_Autonomica_Exacta:
  # El punto exacto del suelo de la cuota: con 450,00 euros de cuota la deducción cabe entera.
  # Art. 5.Veintidós.1 y 7.
  definition result.works_deduction_base equals $3,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $450.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Adecuacion_Base_Negativa:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_W2GA12_Coder_Adecuacion_Base_Negativa:
  # La deducción en cuota nunca es negativa (ADR 003 §4.1): una base fuera de dominio de −1.000,00
  # euros daría −150,00 y la salida se acota en `$0`. Art. 5.Veintidós.1.
  definition result.works_deduction_base equals -$1,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $0.00
```

## Art. 5.Veintitrés. Deducción por el arrendamiento de viviendas vacías

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Cero_Viviendas:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Cero_Viviendas:
  # Sin vivienda puesta en arrendamiento no hay cuantía: 500 euros por cero viviendas son 0,00.
  # Art. 5.Veintitrés.1.
  definition result.vacant_dwellings_leased equals 0
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Una_Vivienda:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Una_Vivienda:
  # Art. 5.Veintitrés.1: «500 euros por vivienda» con la propiedad íntegra.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Dos_Viviendas:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Dos_Viviendas:
  # Art. 5.Veintitrés.1: la cuantía «se aplicará por cada uno de los bienes inmuebles radicados en
  # Galicia»: dos viviendas con la propiedad íntegra dan 1.000,00.
  definition result.vacant_dwellings_leased equals 2
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $650.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Tres_Viviendas:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Tres_Viviendas:
  # Art. 5.Veintitrés.1 y 3.d): el máximo de tres viviendas del requisito de la letra d) es también
  # el máximo de cuantías: tres viviendas dan 1.500,00.
  definition result.vacant_dwellings_leased equals 3
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Prorrateo_Mitad:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Prorrateo_Mitad:
  # Art. 5.Veintitrés.2: «El importe de la deducción se prorrateará en función del porcentaje de
  # participación en la propiedad del inmueble». El 50 % de 500,00 son 250,00.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 0.5
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Prorrateo_Un_Cuarto:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Prorrateo_Un_Cuarto:
  # Art. 5.Veintitrés.2: el 25 % de 500,00 son 125,00.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 0.25
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Prorrateo_Cero:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Prorrateo_Cero:
  # El extremo inferior del prorrateo del art. 5.Veintitrés.2: un porcentaje de participación nulo
  # no da derecho a ninguna parte de la deducción, 0,00.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 0.0
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Importe_Quinientos_Menos_Un_Centimo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Importe_Quinientos_Menos_Un_Centimo:
  # `u - 0,01` de la cuantía por vivienda a través del prorrateo: la cuantía legal de dos viviendas
  # son 1.000,00 euros y el 49,999 % da 499,99. Art. 5.Veintitrés.1 y 2.
  definition result.vacant_dwellings_leased equals 2
  definition result.ownership_share equals 0.49999
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Importe_Quinientos_Exacto:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Importe_Quinientos_Exacto:
  # `u` de la cuantía por vivienda: dos viviendas al 50 % dan 500,00, la cuantía de una vivienda.
  # Art. 5.Veintitrés.1 y 2.
  definition result.vacant_dwellings_leased equals 2
  definition result.ownership_share equals 0.5
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Importe_Quinientos_Mas_Un_Centimo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Importe_Quinientos_Mas_Un_Centimo:
  # `u + 0,01` de la cuantía por vivienda a través del prorrateo: el 50,001 % de 1.000,00 euros da
  # 500,01, con un solo producto sobre `money` (ADR 003 §3.d.1). Art. 5.Veintitrés.1 y 2.
  definition result.vacant_dwellings_leased equals 2
  definition result.ownership_share equals 0.50001
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $500.01
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Alquiler_Menos_Un_Centimo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Alquiler_Menos_Un_Centimo:
  # `u - 0,01` del precio mensual de la letra b): 699,99 euros de renta están dentro del límite y la
  # deducción es la cuantía íntegra. Art. 5.Veintitrés.3.b).
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $699.99
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Alquiler_Exacto:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Alquiler_Exacto:
  # `u` del precio mensual de la letra b): «no supere los 700 euros» es `<=` (ADR 003 §1.1), así
  # que una renta de 700,00 euros está dentro y la deducción es 500,00. Art. 5.Veintitrés.3.b).
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Alquiler_Mas_Un_Centimo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Alquiler_Mas_Un_Centimo:
  # `u + 0,01` del precio mensual de la letra b): una renta de 700,01 euros supera el límite y no
  # hay deducción. Art. 5.Veintitrés.3.b).
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.01
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Sin_Requisitos:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Sin_Requisitos:
  # Art. 5.Veintitrés.3.a), c) y d): sin la vacancia de un año anterior a la formalización del
  # contrato, con un arrendatario pariente hasta el tercer grado o con más de tres viviendas no hay
  # deducción aunque la renta esté dentro del límite.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals false
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Cuota_Autonomica_Menor:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Cuota_Autonomica_Menor:
  # Art. 5.Veintitrés.5: «La aplicación de la deducción no podrá dar como resultado una cuota
  # autonómica negativa». Con 100,00 euros de cuota la deducción de 500,00 se acota en 100,00.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $100.00
  assertion result.empty_dwelling_lease_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Cuota_Autonomica_Exacta:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Cuota_Autonomica_Exacta:
  # El punto exacto del suelo de la cuota: con 500,00 euros de cuota la deducción cabe entera.
  # Art. 5.Veintitrés.5.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $500.00
  assertion result.empty_dwelling_lease_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2GA12_Coder_Arrendamiento_Tres_Viviendas_Prorrateo_Mitad:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Coder_Arrendamiento_Tres_Viviendas_Prorrateo_Mitad:
  # Las dos reglas del artículo a la vez: tres viviendas (1.500,00 de cuantía legal) con el 50 % de
  # la propiedad dan 750,00 en un solo producto. Art. 5.Veintitrés.1 y 2.
  definition result.vacant_dwellings_leased equals 3
  definition result.ownership_share equals 0.5
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2GA12_Audit_Dos_Negativos_No_Dan_Deduccion_Positiva:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Audit_Dos_Negativos_No_Dan_Deduccion_Positiva:
  # Auditoría de la Oleada 2A: dos datos fuera de contrato no pueden multiplicarse y producir una
  # deducción positiva. El número de viviendas se acota en 0 (`Integer.max`) y la titularidad en 0.0
  # (`Decimal.max`), así que −2 viviendas al −100 % dan $0.00 (ADR 003 §4.1 y §4.4).
  definition result.vacant_dwellings_leased equals -2
  definition result.ownership_share equals -1.0
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA12_Audit_Titularidad_Negativa:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_W2GA12_Audit_Titularidad_Negativa:
  # Una titularidad negativa con una vivienda sí válida tampoco genera deducción: el porcentaje se
  # acota en 0.0 antes de multiplicarlo por los 500 euros.
  definition result.vacant_dwellings_leased equals 2
  definition result.ownership_share equals -0.5
  definition result.monthly_rent equals $600.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```
