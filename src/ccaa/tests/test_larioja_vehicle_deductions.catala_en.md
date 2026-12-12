> Using LaRioja_vehicle_deductions

# Tests (Coder) — W2-LR-08. Deducciones por adquisición de vehículos eléctricos nuevos y de bicicletas de pedaleo no asistido (art. 32.7 y 32.13)

El único umbral en dinero del ticket se prueba en sus tres puntos de frontera (`u - 0,01`, `u` y
`u + 0,01`) y las dos bases se prueban además en `$0` y en `$0.01`:

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$50,000.00` | art. 32.7.2.d) | importe de adquisición de un turismo M1 | 300,00 € en 49.999,99 € y en 50.000,00 € —«no supere» es `<=`— y `$0.00` en 50.000,01 € |
| `$0` y `$0.01` | art. 32.7.1 y 32.13 | importe de adquisición | `$0.00` en los dos: el 15 % de un céntimo no llega al céntimo de deducción |

Las cuantías fijas del precepto se fijan también en sus dos topes y en el límite por vehículo:
300,00 euros por declaración cuando hay algún vehículo de las letras a) a h), 225,00 euros cuando
todos los computados son bicicletas de pedaleo asistido del apartado i) (ADR 006 §11) y 50,00 euros
por bicicleta del art. 32.13.

Los importes esperados están calculados a mano desde los dos artículos y el ADR 006 §11, con una
sola conversión a `money` por declaración (ADR 003 §3.d.1):

- art. 32.7: `min(Σ 15 % × importe acotado; tope de la categoría)`, donde el tope es 300,00 euros si
  la declaración computa algún vehículo de las letras a) a h) y 225,00 euros si todos son del
  apartado i), y donde no computan los vehículos de más de 50.000,00 euros ni, con la deducción
  estatal vigente, los de las categorías que la disposición adicional tercera exceptúa.
- art. 32.13: `Σ min(15 % × importe; 50,00) × (1 ÷ max(titulares; declarantes; 1))`, con la
  fracción acotada en `[0, 1]`. Los dos repartos del artículo son el mismo reparto entre las mismas
  personas y no se multiplican (ADR 009 §5).

Las tres clases de entrada del ticket se cubren así:

- `negative_money`: un importe de adquisición negativo en cada uno de los dos *scope*. Es un dato
  fuera de dominio del llamador: el sumando se acota en cero y no resta de ningún otro vehículo
  (ADR 003 §4.1).
- `zero_divisor`: `invoice_holders` y `taxpayers_sharing_deduction` valen 0 por separado y a la vez,
  fuera de la precondición «>= 1» de la spec congelada. El divisor se acota a 1 antes de dividir y
  el límite entero recae sobre el contribuyente en lugar de llevar el cero al denominador (ADR 003
  §3.e.2 y §4.4).
- `empty_and_singleton_list`: la lista vacía y la lista de un solo elemento en los dos *scope*.

## 1. Artículo 32.7 — umbral de 50.000 euros del apartado 2.d)

```catala
#[test]
declaration scope Test_W2LR08_327_Umbral_Frontera_Inferior:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_327_Umbral_Frontera_Inferior:
  # Frontera `u - 0,01` del requisito «Vehículos cuyo importe de adquisición no supere los 50.000
  # euros»: 49.999,99 euros conservan el derecho y el 15 % (7.499,99) queda por encima del tope por
  # declaración, que es de 300,00 euros.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $49,999.99
       -- category: PassengerCarM1
     }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR08_327_Umbral_En_El_Limite:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_327_Umbral_En_El_Limite:
  # Frontera `u`: «no supere los 50.000 euros» es `<=` (ADR 003 §1.1), así que los 50.000,00 euros
  # exactos conservan el derecho y la deducción sigue topada en 300,00 euros.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $50,000.00
       -- category: PassengerCarM1
     }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR08_327_Umbral_Frontera_Superior:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_327_Umbral_Frontera_Superior:
  # Frontera `u + 0,01`: 50.000,01 euros incumplen el requisito de la letra d) del apartado 2, el
  # vehículo no entra en el cómputo y la declaración se queda sin deducción.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $50,000.01
       -- category: PassengerCarM1
     }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR08_327_Importe_Cero:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_327_Importe_Cero:
  # Límite inferior de la base en `$0`: el 15 % de cero es cero y la salida es `$0.00`.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $0.00
       -- category: PassengerCarM1
     }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR08_327_Importe_De_Un_Centimo:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_327_Importe_De_Un_Centimo:
  # Segundo punto de la base: un céntimo de importe da 0,0015 euros de deducción, que no llega al
  # céntimo y se redondea a `$0.00` en la conversión única (ADR 003 §3.d.1).
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $0.01
       -- category: PassengerCarM1
     }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $0.00
```

## 2. Artículo 32.7 — tope por declaración de la categoría (ADR 006 §11)

```catala
#[test]
declaration scope Test_W2LR08_327_Tope_De_300_Con_Turismo:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_327_Tope_De_300_Con_Turismo:
  # Art. 32.7, párrafo final: un turismo M1 de 20.000,00 euros da 3.000,00 euros de deducción y el
  # tope de la letra a) la reduce a 300,00 euros.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $20,000.00
       -- category: PassengerCarM1
     }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR08_327_Caso_Mixto_Tope_De_300:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_327_Caso_Mixto_Tope_De_300:
  # Caso de control del ADR 006 §11: turismo M1 de 20.000,00 euros (3.000,00) y bicicleta de
  # pedaleo asistido de 2.000,00 euros (300,00). La suma es 3.300,00 euros y el tope se elige por la
  # categoría más alta presente, la de las letras a) a h): 300,00 euros.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $20,000.00
       -- category: PassengerCarM1
     };
     LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $2,000.00
       -- category: PowerAssistedBicycle
     }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR08_327_Dos_Bicicletas_Asistidas_Tope_De_225:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_327_Dos_Bicicletas_Asistidas_Tope_De_225:
  # Caso de control del ADR 006 §11: dos bicicletas de pedaleo asistido en declaración conjunta,
  # 2.000,00 y 2.500,00 euros, dan 300,00 y 375,00 euros (675,00 en total) y el tope del apartado i)
  # deja la deducción en 225,00 euros.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $2,000.00
       -- category: PowerAssistedBicycle
     };
     LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $2,500.00
       -- category: PowerAssistedBicycle
     }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $225.00
```

```catala
#[test]
declaration scope Test_W2LR08_327_Una_Bicicleta_Asistida_Bajo_El_Tope:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_327_Una_Bicicleta_Asistida_Bajo_El_Tope:
  # Art. 32.7.1: una bicicleta de pedaleo asistido de 1.000,00 euros da 150,00 euros, por debajo del
  # tope de 225,00 euros de su categoría.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $1,000.00
       -- category: PowerAssistedBicycle
     }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $150.00
```

## 3. Disposición adicional tercera — incompatibilidad con la deducción estatal

```catala
#[test]
declaration scope Test_W2LR08_DA3_Turismo_Excluido:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_DA3_Turismo_Excluido:
  # Disposición adicional tercera: con la deducción estatal vigente, el turismo M1 no está en los
  # párrafos b), c), d) e i) del apartado 1 y la deducción riojana no se aplica: `$0.00`.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $20,000.00
       -- category: PassengerCarM1
     }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR08_DA3_Furgoneta_N1_Exceptuada:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_DA3_Furgoneta_N1_Exceptuada:
  # Disposición adicional tercera, párrafo b): la furgoneta N1 queda exceptuada de la
  # incompatibilidad, así que con la deducción estatal vigente da 3.000,00 euros topados en 300,00.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $20,000.00
       -- category: LightTruckN1
     }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR08_DA3_Ciclomotor_L1e_Exceptuado:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_DA3_Ciclomotor_L1e_Exceptuado:
  # Disposición adicional tercera, párrafo c): el ciclomotor L1e de 100,00 euros da 15,00 euros con
  # la deducción estatal vigente, sin llegar al tope de su categoría.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $100.00
       -- category: MopedL1e
     }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2LR08_DA3_Triciclo_L2e_Exceptuado:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_DA3_Triciclo_L2e_Exceptuado:
  # Disposición adicional tercera, párrafo d): el triciclo L2e de 100,00 euros da 15,00 euros con la
  # deducción estatal vigente.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $100.00
       -- category: TricycleL2e
     }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2LR08_DA3_Bicicleta_Asistida_Exceptuada:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_DA3_Bicicleta_Asistida_Exceptuada:
  # Disposición adicional tercera, párrafo i): la bicicleta de pedaleo asistido queda exceptuada y
  # da 150,00 euros con la deducción estatal vigente.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $1,000.00
       -- category: PowerAssistedBicycle
     }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR08_DA3_Cuadriciclo_Pesado_Excluido:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_DA3_Cuadriciclo_Pesado_Excluido:
  # Disposición adicional tercera: el cuadriciclo pesado L7e no está entre los párrafos exceptuados,
  # así que con la deducción estatal vigente la deducción es `$0.00`.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $20,000.00
       -- category: HeavyQuadricycleL7e
     }]
  definition result.state_electric_vehicle_deduction_in_force equals true
  assertion result.electric_vehicle_deduction = $0.00
```

## 4. Artículo 32.7 — clases de entrada `negative_money` y `empty_and_singleton_list`

```catala
#[test]
declaration scope Test_W2LR08_327_Importe_Negativo:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_327_Importe_Negativo:
  # Clase `negative_money`: un importe de adquisición negativo está fuera de dominio del llamador;
  # el sumando se acota en cero y la declaración se queda en `$0.00` (ADR 003 §4.1).
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: -$5,000.00
       -- category: PassengerCarM1
     }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR08_327_Lista_Vacia:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_327_Lista_Vacia:
  # Clase `empty_and_singleton_list`, extremo inferior: sin vehículos en la declaración no hay
  # deducción y la suma de una lista vacía es cero, sin una regla aparte.
  definition result.purchases equals []
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR08_327_Lista_De_Un_Vehiculo:
  output result scope LaRioja_vehicle_deductions.LaRiojaElectricVehicleDeduction

scope Test_W2LR08_327_Lista_De_Un_Vehiculo:
  # Clase `empty_and_singleton_list`, extremo superior del recorrido mínimo: un turismo de 100,00
  # euros —el caso de «un vehículo por contribuyente y periodo impositivo»— da 15,00 euros.
  definition result.purchases equals
    [LaRioja_vehicle_deductions.LaRiojaElectricVehiclePurchase {
       -- acquisition_amount: $100.00
       -- category: PassengerCarM1
     }]
  definition result.state_electric_vehicle_deduction_in_force equals false
  assertion result.electric_vehicle_deduction = $15.00
```

## 5. Artículo 32.13 — 15 % con el límite de 50 euros por vehículo

```catala
#[test]
declaration scope Test_W2LR08_3213_Limite_De_50_Por_Vehiculo:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Limite_De_50_Por_Vehiculo:
  # Art. 32.13: una bicicleta de 400,00 euros da 60,00 euros y «un límite máximo de 50 euros por
  # vehículo» la reduce a 50,00 euros.
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $400.00
     }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2LR08_3213_Bajo_El_Limite:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Bajo_El_Limite:
  # Art. 32.13: una bicicleta de 200,00 euros da 30,00 euros, por debajo del límite de 50,00 euros.
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $200.00
     }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2LR08_3213_Limite_Justo:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Limite_Justo:
  # Art. 32.13: 333,33 euros dan 49,9995 euros, que la conversión única a `money` lleva a los 50,00
  # euros del límite (ADR 003 §3.d.1).
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $333.33
     }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2LR08_3213_Importe_Cero:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Importe_Cero:
  # Límite inferior de la base en `$0`: el 15 % de cero es cero y la salida es `$0.00`.
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $0.00
     }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR08_3213_Importe_De_Un_Centimo:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Importe_De_Un_Centimo:
  # Segundo punto de la base: un céntimo da 0,0015 euros de deducción, que no llega al céntimo y se
  # redondea a `$0.00` en la conversión única (ADR 003 §3.d.1).
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $0.01
     }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $0.00
```

## 6. Artículo 32.13 — prorrateo entre titulares de la factura y entre cónyuges

```catala
#[test]
declaration scope Test_W2LR08_3213_Prorrateo_Entre_Dos_Titulares:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Prorrateo_Entre_Dos_Titulares:
  # Manual de Renta 2025: con dos titulares de la factura se prorratean el importe satisfecho y el
  # límite por vehículo; 50,00 euros entre dos dan 25,00 euros.
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $400.00
     }]
  definition result.invoice_holders equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2LR08_3213_Prorrateo_Entre_Dos_Conyuges:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Prorrateo_Entre_Dos_Conyuges:
  # Art. 32.13: «En el caso de matrimonios en régimen de gananciales que presenten declaraciones
  # individuales, se prorrateará el importe de las deducciones por partes iguales»: 25,00 euros.
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $400.00
     }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.bicycle_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2LR08_3213_Prorrateo_Unico_Entre_Dos_Conyuges:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Prorrateo_Unico_Entre_Dos_Conyuges:
  # Caso de control del ADR 009 §5: bicicleta de 400,00 euros con el límite de 50,00 y dos cónyuges
  # en gananciales que son a la vez los dos titulares de la factura y los dos declarantes. Los dos
  # campos describen el mismo reparto entre las mismas personas y no se multiplican: la fracción es
  # `1 ÷ max(2; 2; 1)` y la deducción es 25,00 euros por cónyuge (no 12,50).
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $400.00
     }]
  definition result.invoice_holders equals 2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.bicycle_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2LR08_3213_Prorrateo_El_Mayor_De_Los_Dos_Manda:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Prorrateo_El_Mayor_De_Los_Dos_Manda:
  # ADR 009 §5: la fracción es `1 ÷ max(titulares; declarantes; 1)`, así que con tres titulares de
  # la factura y dos declarantes el reparto es entre tres partes: 30,00 euros de deducción dan
  # 10,00 euros por contribuyente.
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $200.00
     }]
  definition result.invoice_holders equals 3
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.bicycle_deduction = $10.00
```

```catala
#[test]
declaration scope Test_W2LR08_3213_Prorrateo_Entre_Tres_Titulares:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Prorrateo_Entre_Tres_Titulares:
  # El reparto es por partes iguales: 30,00 euros de deducción entre tres titulares dan 10,00 euros.
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $200.00
     }]
  definition result.invoice_holders equals 3
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $10.00
```

## 7. Artículo 32.13 — clases de entrada `zero_divisor`, `negative_money` y `empty_and_singleton_list`

```catala
#[test]
declaration scope Test_W2LR08_3213_Divisor_Titulares_Cero:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Divisor_Titulares_Cero:
  # Clase `zero_divisor`: `invoice_holders` vale 0, fuera de la precondición «>= 1» de la spec
  # congelada. El divisor se acota a 1 antes de dividir y el límite entero recae sobre el
  # contribuyente (ADR 003 §3.e.2 y §4.4): 50,00 euros.
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $400.00
     }]
  definition result.invoice_holders equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2LR08_3213_Divisor_Declarantes_Cero:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Divisor_Declarantes_Cero:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` vale 0, fuera de la precondición del
  # reparto. Se acota a 1 antes de dividir y la deducción queda en 50,00 euros (ADR 003 §4.4).
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $400.00
     }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.bicycle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2LR08_3213_Divisores_Cero_Los_Dos:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Divisores_Cero_Los_Dos:
  # Clase `zero_divisor` en los dos campos a la vez: el divisor acotado `max(0; 0; 1)` vale 1 y la
  # deducción queda en el límite entero de 50,00 euros (ADR 003 §4.4 y ADR 009 §5).
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $400.00
     }]
  definition result.invoice_holders equals 0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.bicycle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2LR08_3213_Importe_Negativo:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Importe_Negativo:
  # Clase `negative_money`: una bicicleta con importe negativo está fuera de dominio del llamador;
  # el sumando se acota en cero y la deducción es `$0.00` (ADR 003 §4.1).
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: -$400.00
     }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR08_3213_Lista_Vacia:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Lista_Vacia:
  # Clase `empty_and_singleton_list`, extremo inferior: sin bicicletas no hay deducción y la suma de
  # una lista vacía es cero, sin una regla aparte.
  definition result.bicycles equals []
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR08_3213_Lista_De_Una_Bicicleta:
  output result scope LaRioja_vehicle_deductions.LaRiojaBicycleDeduction

scope Test_W2LR08_3213_Lista_De_Una_Bicicleta:
  # Clase `empty_and_singleton_list`, extremo superior del recorrido mínimo: una sola bicicleta de
  # 100,00 euros da 15,00 euros.
  definition result.bicycles equals
    [LaRioja_vehicle_deductions.LaRiojaBicyclePurchase {
       -- acquisition_amount: $100.00
     }]
  definition result.invoice_holders equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.bicycle_deduction = $15.00
```
