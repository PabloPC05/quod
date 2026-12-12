> Using LaRioja_vehicle_deductions

# Tests (Oracle) — W2-LR-08 Deducciones por adquisición de vehículos eléctricos nuevos
# y de bicicletas de pedaleo no asistido (art. 32.7 y 32.13)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el
texto legal fijado y desde el Manual práctico de Renta 2025 de la AEAT y el ADR 006 §11, con
la aritmética escrita al lado de cada caso, y no proceden de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que el módulo o la especificación están mal, y se escala con el cierre JSON del
ticket.

Texto fijado: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`), artículos **32.7** (líneas 521-566) y **32.13**
(líneas 669-674), y **disposición adicional tercera** (líneas 1779-1786). La interfaz que se
prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/la_rioja.json`,
con huella `13285aa2128930fdb52af385559211197b6ea56b39d86b5d17bcf42e48834523`.

## 1. Lo que dicen los preceptos, en corto

**Art. 32.7.1:** «Las adquisiciones de vehículos eléctricos nuevos darán derecho a practicar una
deducción del 15 % del importe de aquellas», con nueve categorías: a) turismos M1; b)
furgonetas o camiones ligeros N1; c) ciclomotores L1e; d) triciclos L2e; e) cuadriciclos
ligeros L6e; f) cuadriciclos pesados L7e; g) motocicletas L3e; h) categoría L5e; i) bicicletas
de pedaleo asistido por motor eléctrico.

**Art. 32.7.2:** requisitos del vehículo. El único que la interfaz congelada puede observar es
la letra d): «Vehículos cuyo importe de adquisición no supere los 50.000 euros». Los demás
(no afecto a actividades profesionales o empresariales, tipo de propulsión, baterías de litio
de 3 kW/h y 70 km de autonomía, Norma UNE-EN 15194:2009) son condición del derecho y viajan
en la composición de la lista que entrega el llamador, no en un campo de la estructura.

**Art. 32.7, párrafo final del apartado 2:** «El importe máximo deducible por declaración será
de 300 euros para los vehículos detallados en el punto 1, apartados a) a h); y de 225 euros
para los del apartado i). Asimismo, cada contribuyente solo podrá aplicar la deducción por un
vehículo por periodo impositivo».

**Disposición adicional tercera:** «Con efectos desde el 1 de enero de 2024 la deducción
prevista en el artículo 32.7 de esta ley, excepto para los vehículos comprendidos en los
párrafos b), c), d), i) del apartado 1, no será de aplicación en tanto esté vigente la
deducción por la adquisición de vehículos eléctricos “enchufables” y de pila de combustible y
puntos de recarga, prevista en la disposición adicional quincuagésima octava de la Ley
35/2006». Las excepciones son, por tanto, N1 (b), L1e (c), L2e (d) y bicicletas de pedaleo
asistido (i).

**Art. 32.13:** «Las adquisiciones de bicicletas de pedaleo no asistido darán derecho a
practicar una deducción del 15 % del importe de aquellas, con un límite máximo de 50 euros
por vehículo y, a su vez, de 2 vehículos por unidad familiar. En el caso de matrimonios en
régimen de gananciales que presenten declaraciones individuales, se prorrateará el importe de
las deducciones por partes iguales. La práctica de esta deducción quedará condicionada a su
justificación documental mediante la correspondiente factura».

## 2. Convenciones con las que se fijan los valores esperados

1. **Un producto sobre `decimal` y una sola conversión a `money`** (ADR 003 §3.d.1). El 15 % se
   aplica sobre el importe de adquisición, y las sumas, los topes y los prorrateos se arrastran en
   `decimal`: solo el último paso se convierte a `money`, con redondeo al céntimo más próximo y
   mitad al alza. Los casos `Tope_300_Redondeo_Mitad_Al_Alza` (150,015 -> 150,02),
   `Limite_50_Mitad_Al_Alza` (49,995 -> 50,00) y `Redondeo_Una_Sola_Vez_Sobre_La_Suma` (0,015 +
   0,015 = 0,03 y no 0,04) están elegidos para que truncar o redondear dos veces dé otro importe.
2. **Suelo en `$0.00` en cada sumando, por separado** (ADR 003 §4.1). El caso
   `Importe_Negativo_No_Resta_Al_Positivo` distingue la lectura correcta (150,00) de acotar la
   suma después de sumar (75,00) y de acotar el total (0,00).
3. **El tope por declaración es uno y se aplica a la suma**, no vehículo a vehículo, y se elige
   por la categoría de los vehículos que la declaración computa: 300,00 si computa algún vehículo
   de las letras a) a h) y 225,00 si todos son del apartado i) (ADR 006 §11, que resuelve el caso
   de dos bicicletas en conjunta y el mixto).
4. **La DA 3.ª excluye por vehículo, no por declaración:** el turismo M1 excluido aporta 0,00 y
   los vehículos de las letras b), c), d) e i) siguen deduciéndose en la misma declaración
   (`DA3_Exclusion_Por_Vehiculo_Y_No_Por_Declaracion`).
5. **El importe de adquisición es la base del 15 %, no un límite de deducción de 50.000,00:** por
   eso la frontera del art. 32.7.2.d) se ve como 300,00 frente a 0,00 y nunca como un importe
   intermedio, con la única excepción de las bases pequeñas (`Umbral_50000_*`).
6. **Bicicletas: el prorrateo divide importe y límite, y el divisor es el mayor de los dos
   recuentos.** El Manual de Renta 2025 prorratea entre los titulares de la factura «el importe
   satisfecho y el límite máximo de deducción por vehículo», y el art. 32.13 prorratea «por partes
   iguales» entre los cónyuges en gananciales con declaración individual. Pero `invoice_holders` y
   `taxpayers_sharing_deduction` describen **el mismo** reparto entre las **mismas** personas y no
   se multiplican (ADR 009 §5): el importe por vehículo es
   `min(15 % × importe, 50,00) / max(titulares; contribuyentes; 1)`. Caso de control del ADR:
   bicicleta de 400,00 con 2 titulares de la factura y 2 cónyuges en gananciales -> 25,00 (no
   12,50). `Prorrateo_Alcanza_Al_Limite` distingue esta lectura (25,00) de prorratear solo el
   importe (30,00), y `ADR009S5_*` fija la diferencia entre dividir por el mayor (25,00) y
   multiplicar los dos recuentos (12,50).
7. **Divisores blindados:** `invoice_holders` y `taxpayers_sharing_deduction` a 0 se comportan
   como 1 porque el divisor lleva el suelo de 1 (`max(titulares; contribuyentes; 1)`, ADR 003
   §3.e y ADR 009 §5), que es la precondición del llamador (`>= 1`) vista desde fuera de
   contrato.
8. **El tope de 2 vehículos por unidad familiar del art. 32.13 no tiene entrada propia:** es una
   precondición del llamador (dos bicicletas como máximo en la lista), de modo que su frontera
   no es observable con esta interfaz y no se prueba con un tercer elemento.

## 3. Tabla de cálculo a mano — vehículos eléctricos

| Caso | Compras | Estatal vigente | Cálculo a mano | Esperado |
| :--- | :--- | :---: | :--- | ---: |
| `Umbral_50000_Justo_Debajo` | M1 49.999,99 | no | 15 % = 7.499,9985 -> tope 300,00 | `$300.00` |
| `Umbral_50000_Exacto` | M1 50.000,00 | no | 15 % = 7.500,00 -> tope 300,00 | `$300.00` |
| `Umbral_50000_Justo_Encima` | M1 50.000,01 | no | supera 50.000 -> fuera -> 0,00 | `$0.00` |
| `Umbral_50000_Exacto_Bicicleta_Asistida` | i) 50.000,00 | no | 15 % = 7.500,00 -> tope 225,00 | `$225.00` |
| `Umbral_50000_Justo_Encima_Bicicleta_Asistida` | i) 50.000,01 | no | fuera -> 0,00 | `$0.00` |
| `Tope_300_Justo_Debajo` | M1 1.900,00 | no | 15 % = 285,00 | `$285.00` |
| `Tope_300_Justo_Debajo_Redondeo_Al_Alza` | M1 1.999,99 | no | 15 % = 299,9985 -> 300,00 | `$300.00` |
| `Tope_300_Exacto` | M1 2.000,00 | no | 15 % = 300,00 (exacto) | `$300.00` |
| `Tope_300_Justo_Encima` | M1 2.000,01 | no | 15 % = 300,0015 -> 300,00 | `$300.00` |
| `Tope_300_Mordiendo_Con_Holgura` | M1 20.000,00 | no | 15 % = 3.000,00 -> 300,00 | `$300.00` |
| `Tope_300_Redondeo_Mitad_Al_Alza` | M1 1.000,10 | no | 15 % = 150,015 -> 150,02 | `$150.02` |
| `Tope_225_Justo_Debajo` | i) 1.400,00 | no | 15 % = 210,00 | `$210.00` |
| `Tope_225_Exacto` | i) 1.500,00 | no | 15 % = 225,00 (exacto) | `$225.00` |
| `Tope_225_Justo_Encima` | i) 1.500,01 | no | 15 % = 225,0015 -> 225,00 | `$225.00` |
| `Tope_225_Bicicleta_Pequena` | i) 1.000,00 | no | 15 % = 150,00 | `$150.00` |
| `ADR006S11_Dos_Bicicletas_Conjunta` | i) 2.000,00 + i) 2.500,00 | no | 300,00 + 375,00 = 675,00 -> tope 225,00 | `$225.00` |
| `ADR006S11_Mixta_Turismo_Y_Bicicleta` | M1 20.000,00 + i) 2.000,00 | no | 3.000,00 + 300,00 = 3.300,00 -> tope 300,00 | `$300.00` |
| `Categoria_N1_Furgoneta` | N1 20.000,00 | no | 15 % = 3.000,00 -> 300,00 | `$300.00` |
| `Categoria_L1e_Ciclomotor` | L1e 20.000,00 | no | 15 % = 3.000,00 -> 300,00 | `$300.00` |
| `Categoria_L2e_Triciclo` | L2e 20.000,00 | no | 15 % = 3.000,00 -> 300,00 | `$300.00` |
| `Categoria_L6e_Cuadriciclo_Ligero` | L6e 20.000,00 | no | 15 % = 3.000,00 -> 300,00 | `$300.00` |
| `Categoria_L7e_Cuadriciclo_Pesado` | L7e 20.000,00 | no | 15 % = 3.000,00 -> 300,00 | `$300.00` |
| `Categoria_L3e_Motocicleta` | L3e 20.000,00 | no | 15 % = 3.000,00 -> 300,00 | `$300.00` |
| `Categoria_L5e_Triciclo_Simetrico` | L5e 20.000,00 | no | 15 % = 3.000,00 -> 300,00 | `$300.00` |
| `DA3_Turismo_M1_Excluido` | M1 20.000,00 | sí | letra a) excluida -> 0,00 | `$0.00` |
| `DA3_L6e_Excluido` | L6e 20.000,00 | sí | letra e) excluida -> 0,00 | `$0.00` |
| `DA3_L7e_Excluido` | L7e 20.000,00 | sí | letra f) excluida -> 0,00 | `$0.00` |
| `DA3_L3e_Excluido` | L3e 10.000,00 | sí | letra g) excluida -> 0,00 | `$0.00` |
| `DA3_L5e_Excluido` | L5e 10.000,00 | sí | letra h) excluida -> 0,00 | `$0.00` |
| `DA3_N1_Excepcion` | N1 20.000,00 | sí | letra b) exceptuada -> 300,00 | `$300.00` |
| `DA3_L1e_Excepcion` | L1e 20.000,00 | sí | letra c) exceptuada -> 300,00 | `$300.00` |
| `DA3_L2e_Excepcion` | L2e 20.000,00 | sí | letra d) exceptuada -> 300,00 | `$300.00` |
| `DA3_Bicicleta_Asistida_Excepcion` | i) 2.000,00 | sí | letra i) exceptuada: 300,00 -> tope 225,00 | `$225.00` |
| `DA3_Exclusion_Por_Vehiculo_Y_No_Por_Declaracion` | M1 20.000,00 + N1 1.000,00 | sí | 0,00 + 150,00 = 150,00 | `$150.00` |
| `DA3_Tope_Sobre_Los_Vehiculos_Que_Computan` | M1 20.000,00 + i) 2.000,00 | sí | 0,00 + 300,00 -> tope 225,00 | `$225.00` |
| `Lista_Vacia` | — | no | sin adquisiciones -> 0,00 | `$0.00` |
| `Lista_Vacia_Con_Deduccion_Estatal_Vigente` | — | sí | sin adquisiciones -> 0,00 | `$0.00` |
| `Singleton_Turismo` | M1 1.000,00 | no | 15 % = 150,00 | `$150.00` |
| `Singleton_Bicicleta_Asistida_Estatal_Vigente` | i) 1.000,00 | sí | 15 % = 150,00 | `$150.00` |
| `Importe_Negativo_Turismo` | M1 -1.000,00 | no | -150,00 -> suelo 0,00 | `$0.00` |
| `Importe_Negativo_Bicicleta_Asistida` | i) -1.000,00 | sí | -150,00 -> suelo 0,00 | `$0.00` |
| `Importe_Negativo_No_Resta_Al_Positivo` | M1 1.000,00 + M1 -500,00 | no | 150,00 + 0,00 = 150,00 | `$150.00` |
| `Redondeo_Una_Sola_Vez_Sobre_La_Suma` | M1 0,10 + M1 0,10 | no | 0,015 + 0,015 = 0,03 | `$0.03` |
| `Importe_Cero` | M1 0,00 | no | 0,00 | `$0.00` |
| `Importe_Un_Centimo` | M1 0,01 | no | 0,0015 -> 0,00 | `$0.00` |

## 4. Tabla de cálculo a mano — bicicletas de pedaleo no asistido

El prorrateo divide el importe **y** el límite de 50,00 por vehículo, y el divisor es el **mayor**
de los dos recuentos con suelo de 1, no su producto (ADR 009 §5): `invoice_holders` y
`taxpayers_sharing_deduction` son la misma lista de personas vista desde la factura y desde la
declaración.

| Caso | Bicicletas | Titulares | Contribuyentes | Cálculo a mano | Esperado |
| :--- | :--- | ---: | ---: | :--- | ---: |
| `Bicicleta_Simple` | 1.000,00 | 1 | 1 | 15 % = 150,00 -> límite 50,00 | `$50.00` |
| `Limite_50_Por_Debajo_Que_Redondea_Al_Limite` | 333,33 | 1 | 1 | 49,9995 -> 50,00 | `$50.00` |
| `Limite_50_Mitad_Al_Alza` | 333,30 | 1 | 1 | 49,995 -> 50,00 | `$50.00` |
| `Limite_50_Justo_Encima` | 333,34 | 1 | 1 | 50,001 -> 50,00 | `$50.00` |
| `Limite_50_Mordiendo` | 400,00 | 1 | 1 | 60,00 -> 50,00 | `$50.00` |
| `Bicicleta_Pequena` | 50,00 | 1 | 1 | 7,50 | `$7.50` |
| `Dos_Vehiculos_Tope_Por_Vehiculo` | 2.000,00 y 2.500,00 | 1 | 1 | 50,00 + 50,00 | `$100.00` |
| `Prorrateo_Dos_Titulares` | 1.000,00 | 2 | 1 | min(150,00; 50,00) / 2 = 25,00 | `$25.00` |
| `Prorrateo_Gananciales_Individuales` | 1.000,00 | 1 | 2 | min(150,00; 50,00) / 2 = 25,00 | `$25.00` |
| `Prorrateo_Dos_Titulares_Y_Gananciales` | 1.000,00 | 2 | 2 | min(150,00; 50,00) / max(2; 2; 1) = 25,00 | `$25.00` |
| `ADR009S5_Control_400_Dos_Titulares_Gananciales` | 400,00 | 2 | 2 | min(60,00; 50,00) / max(2; 2; 1) = 25,00 | `$25.00` |
| `Prorrateo_El_Divisor_Es_El_Mayor` | 1.000,00 | 2 | 3 | min(150,00; 50,00) / max(2; 3; 1) = 16,666… -> 16,67 | `$16.67` |
| `Prorrateo_Alcanza_Al_Limite` | 400,00 | 2 | 1 | min(30,00; 25,00) | `$25.00` |
| `Prorrateo_Limite_Entre_Gananciales` | 400,00 | 1 | 2 | min(60,00; 50,00) / 2 | `$25.00` |
| `Prorrateo_Dos_Bicicletas_Dos_Por_Dos` | 100,00 y 200,00 | 2 | 2 | (15,00 + 30,00) / max(2; 2; 1) = 22,50 | `$22.50` |
| `Redondeo_Mitad_Al_Alza` | 200,10 | 1 | 1 | 30,015 -> 30,02 | `$30.02` |
| `Redondeo_Una_Sola_Vez_Sobre_La_Suma` | 0,10 y 0,10 | 1 | 1 | 0,015 + 0,015 = 0,03 | `$0.03` |
| `Lista_Vacia` | — | 1 | 1 | 0,00 | `$0.00` |
| `Lista_Vacia_Con_Prorrateo` | — | 2 | 2 | 0,00 | `$0.00` |
| `Singleton_Con_Prorrateo` | 1.000,00 | 2 | 1 | min(150,00; 50,00) / 2 = 25,00 | `$25.00` |
| `Importe_Negativo` | -500,00 | 1 | 1 | -75,00 -> suelo 0,00 | `$0.00` |
| `Importe_Negativo_Con_Prorrateo` | -500,00 | 2 | 1 | -37,50 -> suelo 0,00 | `$0.00` |
| `Divisor_Cero_Titulares` | 1.000,00 | 0 | 1 | min(150,00; 50,00) / 1 = 50,00 | `$50.00` |
| `Divisor_Cero_Contribuyentes` | 1.000,00 | 1 | 0 | min(150,00; 50,00) / 1 = 50,00 | `$50.00` |
| `Divisor_Cero_Los_Dos` | 1.000,00 | 0 | 0 | min(150,00; 50,00) / 1 = 50,00 | `$50.00` |
| `Importe_Cero` | 0,00 | 1 | 1 | 0,00 | `$0.00` |
| `Importe_Un_Centimo` | 0,01 | 1 | 1 | 0,0015 -> 0,00 | `$0.00` |

## 5. `LaRiojaElectricVehicleDeduction` (art. 32.7 y DA 3.ª)

45 casos: las tres fronteras del importe de adquisición de 50.000,00, los
topes por declaración de 300,00 y 225,00 con sus dos lados, las nueve categorías del
apartado 1, las cuatro excepciones de la DA 3.ª y las clases de entrada `negative_money` y
`empty_and_singleton_list` (la clase `zero_divisor` del ticket no tiene sentido en este scope,
que no divide: se cubre en el scope de bicicletas).

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Umbral_50000_Justo_Debajo:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Umbral_50000_Justo_Debajo:
  # Art. 32.7.2.d): «Vehículos cuyo importe de adquisición no supere los 50.000 euros».
  # u - 0,01 = 49.999,99: el vehículo entra. Cálculo a mano: 15 % x 49.999,99 =
  # 7.499,9985, que el tope por declaración de las letras a) a h) acota en 300,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $49,999.99 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Umbral_50000_Exacto:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Umbral_50000_Exacto:
  # u = 50.000,00: «no supere» admite el valor exacto, así que el tope pertenece al
  # lado que concede (ADR 003 §1.2). Cálculo: 15 % x 50.000,00 = 7.500,00 -> tope 300,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $50,000.00 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Umbral_50000_Justo_Encima:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Umbral_50000_Justo_Encima:
  # u + 0,01 = 50.000,01: «no supere los 50.000 euros» excluye el vehículo, así que no
  # hay importe que deducir. Cálculo: 15 % x 50.000,01 = 7.500,0015 -> vehículo fuera -> 0,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $50,000.01 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Umbral_50000_Exacto_Bicicleta_Asistida:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Umbral_50000_Exacto_Bicicleta_Asistida:
  # El mismo umbral en la categoría i), que lleva el tope de 225,00: 15 % x 50.000,00 =
  # 7.500,00 acotado en 225,00. El requisito del art. 32.7.2.d) no distingue categorías.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $50,000.00 -- category: PowerAssistedBicycle }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Umbral_50000_Justo_Encima_Bicicleta_Asistida:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Umbral_50000_Justo_Encima_Bicicleta_Asistida:
  # 50.000,01 en la categoría i): fuera por el art. 32.7.2.d) y, sin importe, la
  # deducción es 0,00 aunque quede tope de 225,00 sin usar.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $50,000.01 -- category: PowerAssistedBicycle }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Tope_300_Justo_Debajo:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Tope_300_Justo_Debajo:
  # Sin llegar al tope: 15 % x 1.900,00 = 285,00 exactos, que es 15,00 por debajo de los
  # 300,00 del art. 32.7 (párrafo final del apartado 2).
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $1,900.00 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $285.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Tope_300_Justo_Debajo_Redondeo_Al_Alza:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Tope_300_Justo_Debajo_Redondeo_Al_Alza:
  # Justo por debajo del tope con redondeo: 15 % x 1.999,99 = 299,9985, que al céntimo
  # más próximo y mitad al alza es 300,00 (ADR 003 §3.d.1). El tope no cambia el
  # resultado, pero un truncamiento daría 299,99 y se vería aquí.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $1,999.99 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Tope_300_Exacto:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Tope_300_Exacto:
  # 15 % x 2.000,00 = 300,00 exactos: el tope se alcanza con el producto, sin recortar.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $2,000.00 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Tope_300_Justo_Encima:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Tope_300_Justo_Encima:
  # 15 % x 2.000,01 = 300,0015: el tope de 300,00 muerde y la deducción se queda en
  # 300,00 (ADR 003 §1.2: el límite es del tramo inferior y aquí el tramo es único).
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $2,000.01 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Tope_300_Mordiendo_Con_Holgura:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Tope_300_Mordiendo_Con_Holgura:
  # Turismo M1 de 20.000,00: 15 % x 20.000,00 = 3.000,00, acotado en 300,00. Es el
  # importe máximo que la norma permite por declaración con vehículos de a) a h).
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Tope_300_Redondeo_Mitad_Al_Alza:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Tope_300_Redondeo_Mitad_Al_Alza:
  # Caso de redondeo puro: 15 % x 1.000,10 = 150,015, que al céntimo más próximo y
  # mitad al alza es 150,02 (truncar daría 150,01). El arrastre es decimal y la
  # conversión a money es única y final (ADR 003 §3.d.1).
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $1,000.10 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $150.02
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Tope_225_Justo_Debajo:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Tope_225_Justo_Debajo:
  # Bicicleta de pedaleo asistido de 1.400,00: 15 % x 1.400,00 = 210,00, por debajo de
  # los 225,00 del apartado i).
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $1,400.00 -- category: PowerAssistedBicycle }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $210.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Tope_225_Exacto:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Tope_225_Exacto:
  # Bicicleta de 1.500,00: 15 % x 1.500,00 = 225,00 exactos, que es justo el tope del
  # apartado i) sin recortar.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $1,500.00 -- category: PowerAssistedBicycle }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Tope_225_Justo_Encima:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Tope_225_Justo_Encima:
  # Bicicleta de 1.500,01: 15 % x 1.500,01 = 225,0015 -> tope de 225,00. El céntimo de
  # más no se deduce.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $1,500.01 -- category: PowerAssistedBicycle }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Tope_225_Bicicleta_Pequena:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Tope_225_Bicicleta_Pequena:
  # Bicicleta de 1.000,00: 15 % x 1.000,00 = 150,00, dentro del tope de la categoría i).
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $1,000.00 -- category: PowerAssistedBicycle }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_ADR006S11_Dos_Bicicletas_Conjunta:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_ADR006S11_Dos_Bicicletas_Conjunta:
  # Caso de control del ADR 006 §11: dos bicicletas de pedaleo asistido, 2.000,00 y
  # 2.500,00, en una sola declaración. Cálculo a mano: 15 % x 2.000,00 = 300,00 y
  # 15 % x 2.500,00 = 375,00, suma 675,00 -> sin ningún vehículo de las letras a) a h)
  # el tope es el del apartado i) -> 225,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $2,000.00 -- category: PowerAssistedBicycle }; LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $2,500.00 -- category: PowerAssistedBicycle }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_ADR006S11_Mixta_Turismo_Y_Bicicleta:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_ADR006S11_Mixta_Turismo_Y_Bicicleta:
  # Caso mixto del ADR 006 §11: turismo M1 de 20.000,00 (15 % -> 3.000,00) y bicicleta
  # de 2.000,00 (15 % -> 300,00); suma 3.300,00. Al haber un vehículo de las letras
  # a) a h) el tope es 300,00, aunque el otro vehículo sea de la categoría i).
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: PassengerCarM1 }; LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $2,000.00 -- category: PowerAssistedBicycle }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Categoria_N1_Furgoneta:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Categoria_N1_Furgoneta:
  # Letra b), furgonetas o camiones ligeros N1: 15 % x 20.000,00 = 3.000,00 -> 300,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: LightTruckN1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Categoria_L1e_Ciclomotor:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Categoria_L1e_Ciclomotor:
  # Letra c), ciclomotores L1e: 15 % x 20.000,00 = 3.000,00 -> 300,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: MopedL1e }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Categoria_L2e_Triciclo:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Categoria_L2e_Triciclo:
  # Letra d), triciclos L2e: 15 % x 20.000,00 = 3.000,00 -> 300,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: TricycleL2e }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Categoria_L6e_Cuadriciclo_Ligero:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Categoria_L6e_Cuadriciclo_Ligero:
  # Letra e), cuadriciclos ligeros L6e: 15 % x 20.000,00 = 3.000,00 -> 300,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: LightQuadricycleL6e }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Categoria_L7e_Cuadriciclo_Pesado:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Categoria_L7e_Cuadriciclo_Pesado:
  # Letra f), cuadriciclos pesados L7e: 15 % x 20.000,00 = 3.000,00 -> 300,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: HeavyQuadricycleL7e }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Categoria_L3e_Motocicleta:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Categoria_L3e_Motocicleta:
  # Letra g), motocicletas L3e: 15 % x 20.000,00 = 3.000,00 -> 300,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: MotorcycleL3e }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Categoria_L5e_Triciclo_Simetrico:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Categoria_L5e_Triciclo_Simetrico:
  # Letra h), L5e: 15 % x 20.000,00 = 3.000,00 -> 300,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: TricycleL5e }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_DA3_Turismo_M1_Excluido:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_DA3_Turismo_M1_Excluido:
  # Disposición adicional tercera: con la deducción estatal de la DA 58.ª LIRPF vigente,
  # la del art. 32.7 «no será de aplicación» para los vehículos de la letra a), que no
  # está entre las excepciones b), c), d), i). 15 % x 20.000,00 = 3.000,00 -> no aplica -> 0,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_DA3_L6e_Excluido:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_DA3_L6e_Excluido:
  # Letra e) L6e, fuera de las excepciones de la DA 3.ª: con la deducción estatal vigente
  # no se aplica -> 0,00 (sin la DA 3.ª serían 300,00).
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: LightQuadricycleL6e }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_DA3_L7e_Excluido:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_DA3_L7e_Excluido:
  # Letra f) L7e: excluida por la DA 3.ª mientras rija la deducción estatal -> 0,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: HeavyQuadricycleL7e }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_DA3_L3e_Excluido:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_DA3_L3e_Excluido:
  # Letra g) L3e: excluida por la DA 3.ª -> 0,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $10,000.00 -- category: MotorcycleL3e }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_DA3_L5e_Excluido:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_DA3_L5e_Excluido:
  # Letra h) L5e: excluida por la DA 3.ª -> 0,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $10,000.00 -- category: TricycleL5e }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_DA3_N1_Excepcion:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_DA3_N1_Excepcion:
  # Letra b) N1, excepción literal de la DA 3.ª: se aplica aunque la deducción estatal
  # esté vigente. 15 % x 20.000,00 = 3.000,00 -> 300,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: LightTruckN1 }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_DA3_L1e_Excepcion:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_DA3_L1e_Excepcion:
  # Letra c) L1e, excepción de la DA 3.ª: 15 % x 20.000,00 = 3.000,00 -> 300,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: MopedL1e }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_DA3_L2e_Excepcion:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_DA3_L2e_Excepcion:
  # Letra d) L2e, excepción de la DA 3.ª: 15 % x 20.000,00 = 3.000,00 -> 300,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: TricycleL2e }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_DA3_Bicicleta_Asistida_Excepcion:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_DA3_Bicicleta_Asistida_Excepcion:
  # Letra i) bicicleta de pedaleo asistido, excepción de la DA 3.ª: 15 % x 2.000,00 =
  # 300,00 -> tope de la categoría i) -> 225,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $2,000.00 -- category: PowerAssistedBicycle }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_DA3_Exclusion_Por_Vehiculo_Y_No_Por_Declaracion:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_DA3_Exclusion_Por_Vehiculo_Y_No_Por_Declaracion:
  # La DA 3.ª excluye «la deducción prevista en el artículo 32.7 [...] excepto para los
  # vehículos comprendidos en los párrafos b), c), d), i)»: la exclusión es del vehículo,
  # no de la declaración. Turismo M1 de 20.000,00 (excluido -> 0,00) y furgoneta N1 de
  # 1.000,00 (15 % -> 150,00): total 150,00 y tope de 300,00 porque hay un vehículo de
  # las letras a) a h).
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: PassengerCarM1 }; LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $1,000.00 -- category: LightTruckN1 }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_DA3_Tope_Sobre_Los_Vehiculos_Que_Computan:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_DA3_Tope_Sobre_Los_Vehiculos_Que_Computan:
  # Turismo M1 excluido (0,00) y bicicleta de pedaleo asistido de 2.000,00 (300,00).
  # El ADR 006 §11 fija el tope por «la categoría de los vehículos que la declaración
  # computa», y el turismo excluido no computa: la declaración solo computa la categoría
  # i), así que el tope es 225,00 y la suma 300,00 se acota en 225,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $20,000.00 -- category: PassengerCarM1 }; LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $2,000.00 -- category: PowerAssistedBicycle }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Lista_Vacia:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Lista_Vacia:
  # empty_and_singleton_list: sin ninguna adquisición no hay importe que sumar, ni
  # siquiera con la deducción estatal no vigente -> 0,00.
  definition result.purchases equals []
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Lista_Vacia_Con_Deduccion_Estatal_Vigente:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Lista_Vacia_Con_Deduccion_Estatal_Vigente:
  # empty_and_singleton_list: la lista vacía da 0,00 también cuando la deducción estatal
  # está vigente (no queda ninguna categoría exceptuada que rescatar).
  definition result.purchases equals []
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Singleton_Turismo:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Singleton_Turismo:
  # empty_and_singleton_list (un solo elemento): turismo M1 de 1.000,00 -> 15 % = 150,00,
  # por debajo del tope de 300,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $1,000.00 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Singleton_Bicicleta_Asistida_Estatal_Vigente:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Singleton_Bicicleta_Asistida_Estatal_Vigente:
  # empty_and_singleton_list (un solo elemento) con la deducción estatal vigente: la
  # categoría i) es excepción de la DA 3.ª y 15 % x 1.000,00 = 150,00, bajo el tope de 225,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $1,000.00 -- category: PowerAssistedBicycle }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Importe_Negativo_Turismo:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Importe_Negativo_Turismo:
  # negative_money: un importe de adquisición negativo está fuera de contrato, pero el
  # suelo en 0,00 de cada sumando (ADR 003 §4.1) impide una deducción negativa:
  # 15 % x (-1.000,00) = -150,00 -> 0,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: -$1,000.00 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Importe_Negativo_Bicicleta_Asistida:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Importe_Negativo_Bicicleta_Asistida:
  # negative_money en la categoría i): 15 % x (-1.000,00) = -150,00 -> suelo 0,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: -$1,000.00 -- category: PowerAssistedBicycle }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Importe_Negativo_No_Resta_Al_Positivo:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Importe_Negativo_No_Resta_Al_Positivo:
  # negative_money con un vehículo positivo y otro negativo: el suelo se aplica a cada
  # sumando (ADR 003 §4.1), así que el negativo aporta 0,00 y no resta. Cálculo a mano:
  # 15 % x 1.000,00 = 150,00; 15 % x (-500,00) = -75,00 -> 0,00; total 150,00, que no es
  # 75,00 (sumar antes de acotar) ni 0,00 (acotar el total).
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $1,000.00 -- category: PassengerCarM1 }; LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: -$500.00 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Importe_Cero:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Importe_Cero:
  # Suelo en 0,00: un vehículo de importe 0,00 da 15 % x 0,00 = 0,00.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $0.00 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Redondeo_Una_Sola_Vez_Sobre_La_Suma:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Redondeo_Una_Sola_Vez_Sobre_La_Suma:
  # Redondeo único sobre la suma de la declaración: dos turismos M1 de 0,10. Cálculo a
  # mano: 15 % x 0,10 = 0,015 cada uno, suma 0,03 -> una sola conversión a money -> 0,03.
  # Redondear vehículo a vehículo daría 0,02 + 0,02 = 0,04 (ADR 003 §3.d.1).
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $0.10 -- category: PassengerCarM1 }; LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $0.10 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Ev_Importe_Un_Centimo:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction
scope Test_Oracle_LR_W2LR08_Ev_Importe_Un_Centimo:
  # Un céntimo de base: 15 % x 0,01 = 0,0015, que al céntimo más próximo es 0,00. La
  # deducción existe pero no llega al céntimo.
  definition result.purchases equals [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase { -- acquisition_amount: $0.01 -- category: PassengerCarM1 }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $0.00
```

## 6. `LaRiojaBicycleDeduction` (art. 32.13)

28 casos: el límite de 50,00 por vehículo en sus dos lados, el prorrateo
entre titulares de la factura y entre cónyuges en gananciales (también sobre el límite, con el
divisor `max(titulares; contribuyentes; 1)` del ADR 009 §5 y su caso de control), el
redondeo único y las clases de entrada `negative_money`, `zero_divisor` y
`empty_and_singleton_list`.

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Bicicleta_Simple:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Bicicleta_Simple:
  # Art. 32.13: 15 % x 1.000,00 = 150,00, pero la deducción lleva «un límite máximo de 50
  # euros por vehículo», así que se queda en 50,00. Un titular de la factura y una sola
  # declaración, de modo que el límite no se prorratea.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $1,000.00 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Limite_50_Por_Debajo_Que_Redondea_Al_Limite:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Limite_50_Por_Debajo_Que_Redondea_Al_Limite:
  # Un céntimo de base por debajo del punto en que el límite empieza a morder:
  # 15 % x 333,33 = 49,9995, que al céntimo más próximo y mitad al alza es 50,00. La
  # base más baja que llega al límite de 50,00 por vehículo es 333,30 (caso siguiente).
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $333.33 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Limite_50_Mitad_Al_Alza:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Limite_50_Mitad_Al_Alza:
  # Caso de redondeo: 15 % x 333,30 = 49,995, que con mitad al alza es 50,00. Truncar
  # daría 49,99 y se vería aquí (ADR 003 §3.d.1).
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $333.30 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Limite_50_Justo_Encima:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Limite_50_Justo_Encima:
  # 15 % x 333,34 = 50,001 -> el límite de 50,00 por vehículo muerde y deja 50,00.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $333.34 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Limite_50_Mordiendo:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Limite_50_Mordiendo:
  # 15 % x 400,00 = 60,00, acotado en los 50,00 del art. 32.13.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $400.00 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Bicicleta_Pequena:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Bicicleta_Pequena:
  # 15 % x 50,00 = 7,50, muy por debajo del límite de 50,00 por vehículo.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $50.00 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $7.50
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Dos_Vehiculos_Tope_Por_Vehiculo:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Dos_Vehiculos_Tope_Por_Vehiculo:
  # Art. 32.13: «un límite máximo de 50 euros por vehículo y, a su vez, de 2 vehículos
  # por unidad familiar». Dos bicicletas de 2.000,00 y 2.500,00: 15 % -> 300,00 y 375,00,
  # cada una acotada en 50,00 -> 100,00. El límite de 50,00 es por vehículo, no por
  # declaración, así que se suman los dos.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $2,000.00 }; LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $2,500.00 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_Dos_Titulares:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_Dos_Titulares:
  # Manual de Renta 2025: «Cuando haya más de un titular de la factura, el importe
  # satisfecho y el límite máximo de deducción por vehículo se prorrateará entre ellos».
  # 15 % x 1.000,00 = 150,00, que el límite de 50,00 acota, y los dos se dividen entre los
  # 2 titulares: min(150,00; 50,00) / 2 = 25,00. Prorratear solo el importe daría 75,00 y
  # no prorratear el límite, 50,00.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $1,000.00 }]
  definition result.invoice_holders equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_Gananciales_Individuales:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_Gananciales_Individuales:
  # Art. 32.13: «En el caso de matrimonios en régimen de gananciales que presenten
  # declaraciones individuales, se prorrateará el importe de las deducciones por partes
  # iguales». 15 % x 1.000,00 = 150,00, acotado en el límite de 50,00 por vehículo; entre
  # los 2 cónyuges -> 25,00.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $1,000.00 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.bicycle_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_Dos_Titulares_Y_Gananciales:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_Dos_Titulares_Y_Gananciales:
  # ADR 009 §5: «`invoice_holders` y `taxpayers_sharing_deduction` describen **el mismo** reparto
  # entre las mismas personas: no se multiplican», así que la fracción es
  # 1 / max(titulares; contribuyentes; 1) = 1 / max(2; 2; 1) = 1/2. Cálculo a mano:
  # 15 % x 1.000,00 = 150,00, acotado en el límite de 50,00 por vehículo -> 50,00; / 2 = 25,00.
  # Multiplicar los dos recuentos daría 50,00 / 4 = 12,50, que es lo que el ADR prohíbe.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $1,000.00 }]
  definition result.invoice_holders equals 2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.bicycle_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_ADR009S5_Control_400_Dos_Titulares_Gananciales:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_ADR009S5_Control_400_Dos_Titulares_Gananciales:
  # Caso de control obligatorio del ADR 009 §5: «bicicleta de 400,00 €, límite de 50,00, dos
  # cónyuges en gananciales titulares de la factura -> 25,00 por cónyuge (no 12,50)».
  # 15 % x 400,00 = 60,00 -> límite 50,00; / max(2; 2; 1) = 25,00.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $400.00 }]
  definition result.invoice_holders equals 2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.bicycle_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_El_Divisor_Es_El_Mayor:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_El_Divisor_Es_El_Mayor:
  # Cuando los dos recuentos no coinciden, el divisor es el mayor (ADR 009 §5):
  # max(2; 3; 1) = 3. Cálculo a mano: 15 % x 1.000,00 = 150,00 -> límite 50,00;
  # 50,00 / 3 = 16,666... -> 16,67 al céntimo más próximo. El producto (2 x 3 = 6) daría 8,33
  # y el menor (2) daría 25,00, de modo que el caso separa las tres lecturas.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $1,000.00 }]
  definition result.invoice_holders equals 2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.bicycle_deduction = $16.67
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_Alcanza_Al_Limite:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_Alcanza_Al_Limite:
  # El prorrateo del Manual alcanza también al límite de 50,00 por vehículo. Cálculo a
  # mano con 2 titulares: min(15 % x 400,00 / 2 = 30,00, 50,00 / 2 = 25,00) = 25,00.
  # Si el límite no se prorratease, el resultado sería 30,00.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $400.00 }]
  definition result.invoice_holders equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_Limite_Entre_Gananciales:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_Limite_Entre_Gananciales:
  # El límite de 50,00 también se prorratea por partes iguales entre los cónyuges:
  # min(15 % x 400,00 = 60,00, 50,00) = 50,00; / 2 = 25,00.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $400.00 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.bicycle_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_Dos_Bicicletas_Dos_Por_Dos:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Prorrateo_Dos_Bicicletas_Dos_Por_Dos:
  # Dos bicicletas de 100,00 y 200,00 con 2 titulares de la factura y 2 cónyuges en gananciales,
  # que por el ADR 009 §5 son las mismas dos personas: el divisor es max(2; 2; 1) = 2, no 4.
  # Cálculo a mano: 15 % x 100,00 = 15,00 y 15 % x 200,00 = 30,00, ninguna llega al límite de
  # 50,00 -> suma 45,00; / 2 = 22,50. La cadena va en decimal y se convierte una sola vez
  # (ADR 003 §3.d.1).
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $100.00 }; LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $200.00 }]
  definition result.invoice_holders equals 2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.bicycle_deduction = $22.50
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Redondeo_Mitad_Al_Alza:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Redondeo_Mitad_Al_Alza:
  # Caso de redondeo con el límite de 50,00 fuera de juego: 15 % x 200,10 = 30,015, que al
  # céntimo más próximo y mitad al alza es 30,02 (truncar daría 30,01, ADR 003 §3.d.1). Con
  # una base mayor el límite de 50,00 borraría el redondeo y el caso no probaría nada.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $200.10 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $30.02
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Redondeo_Una_Sola_Vez_Sobre_La_Suma:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Redondeo_Una_Sola_Vez_Sobre_La_Suma:
  # Caso que separa el redondeo único del doble: dos bicicletas de 0,10. Cálculo a mano:
  # 15 % x 0,10 = 0,015 cada una; la suma 0,03 se convierte una sola vez -> 0,03. Redondear
  # vehículo a vehículo daría 0,02 + 0,02 = 0,04, que es el doble redondeo que prohíbe
  # ADR 003 §3.d.1.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $0.10 }; LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $0.10 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Lista_Vacia:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Lista_Vacia:
  # empty_and_singleton_list: sin bicicletas adquiridas no hay importe que deducir -> 0,00.
  definition result.bicycles equals []
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Lista_Vacia_Con_Prorrateo:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Lista_Vacia_Con_Prorrateo:
  # empty_and_singleton_list con divisores mayores que uno: la lista vacía sigue dando
  # 0,00 y ningún prorrateo inventa un importe.
  definition result.bicycles equals []
  definition result.invoice_holders equals 2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.bicycle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Singleton_Con_Prorrateo:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Singleton_Con_Prorrateo:
  # empty_and_singleton_list (un solo elemento) con 2 titulares: 15 % x 1.000,00 = 150,00,
  # acotado en el límite de 50,00 por vehículo y dividido entre los 2 titulares -> 25,00.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $1,000.00 }]
  definition result.invoice_holders equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Importe_Negativo:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Importe_Negativo:
  # negative_money: 15 % x (-500,00) = -75,00 -> suelo de 0,00 en el sumando (ADR 003 §4.1).
  # Una factura de importe negativo no puede minorar la cuota con signo contrario.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: -$500.00 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Importe_Negativo_Con_Prorrateo:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Importe_Negativo_Con_Prorrateo:
  # negative_money con 2 titulares: -75,00 / 2 = -37,50 -> suelo de 0,00.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: -$500.00 }]
  definition result.invoice_holders equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Divisor_Cero_Titulares:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Divisor_Cero_Titulares:
  # zero_divisor: el número de titulares de la factura a 0 está fuera de contrato, pero
  # el divisor se blinda con Integer.max of (n, 1) y se comporta como un titular:
  # min(15 % x 1.000,00 = 150,00; 50,00) / 1 = 50,00 (nunca un importe indefinido ni 0,00).
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $1,000.00 }]
  definition result.invoice_holders equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Divisor_Cero_Contribuyentes:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Divisor_Cero_Contribuyentes:
  # zero_divisor: el número de contribuyentes que comparten la deducción a 0 se blinda
  # igual con Integer.max of (n, 1): min(150,00; 50,00) / 1 = 50,00.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $1,000.00 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.bicycle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Divisor_Cero_Los_Dos:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Divisor_Cero_Los_Dos:
  # zero_divisor en los dos divisores a la vez: Integer.max of (n, 1) en cada uno deja el
  # importe por vehículo sin prorratear: min(15 % x 1.000,00 = 150,00; 50,00) = 50,00.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $1,000.00 }]
  definition result.invoice_holders equals 0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.bicycle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Importe_Cero:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Importe_Cero:
  # Suelo en 0,00: una bicicleta de importe 0,00 da 0,00.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $0.00 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LR_W2LR08_Bi_Importe_Un_Centimo:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction
scope Test_Oracle_LR_W2LR08_Bi_Importe_Un_Centimo:
  # Un céntimo de base: 15 % x 0,01 = 0,0015, que al céntimo más próximo es 0,00.
  definition result.bicycles equals [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase { -- acquisition_amount: $0.01 }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $0.00
```
