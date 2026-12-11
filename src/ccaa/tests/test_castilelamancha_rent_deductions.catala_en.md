> Using CastileLaMancha_rent_deductions
> Using Fiscal_types

# Tests (Coder) — W2-CM-06. Deducciones por arrendamiento de vivienda habitual de menores de 36 años y vinculado a dación en pago

Los umbrales del ticket se prueban en sus puntos de frontera. Los que se comparan en euros van en
`u - 0,01`, `u` y `u + 0,01`; los que se comparan en unidades enteras (habitantes, kilómetros y años
cumplidos) llevan el entero anterior, el entero del umbral y el siguiente, que es lo que el tipo del
campo permite:

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$12,500.00` | art. 9.3.b) y 9 bis.1.b), límite individual | suma de las bases menos el mínimo por descendientes | 300,00 € en 12.499,99 € y en 12.500,00 €; `$0.00` en 12.500,01 € (art. 9 bis: 500,00 € y `$0.00`) |
| `$25,000.00` | art. 9.3.b) y 9 bis.1.b), límite conjunto | idem, declaración conjunta | igual que el límite individual en los dos `scope` |
| 2.500 habitantes | art. 9.2.a), «hasta 2.500 habitantes» | `municipality_population` | 20 % en 2.499 y en 2.500; 15 % en 2.501 |
| 10.000 habitantes | art. 9.2.b), «hasta 10.000 habitantes» | `municipality_population` con distancia y municipio grande a favor | 20 % en 10.000; 15 % en 10.001 y en 2.501 sin los otros requisitos |
| 30 kilómetros | art. 9.2.b), «distancia mayor de 30 kilómetros» | `distance_to_large_municipality_km` | 15 % en 29 y en 30; 20 % en 31 |
| 50.000 habitantes | art. 9.2.b), municipio de referencia | `nearest_large_municipality_population` | 15 % en 49.999 y en 50.000; 20 % en 50.001 |
| 36 años | art. 9.3.a), «menor de treinta y seis años» | `taxpayer_age` | 20 %/15 % con 34 y 35 años; `$0.00` con 36 y 37 |
| 15 % | art. 9.1 y 9 bis.1 | base de 2.000,00 € | 300,00 € (y 500,00 € de tope con 4.000,00 € y 10.000,00 €) |
| 20 % | art. 9.2 | base de 2.000,00 € y de 2.001,00 € en municipio de 2.500 habitantes | 400,00 € y 400,20 €; 612,00 € de tope con 4.000,00 € |

Las bases se prueban además en `$0`, en `$0.01` y en negativo en los dos `scope`: el 15 % de un céntimo
no llega al céntimo de deducción y una cantidad satisfecha negativa es un dato fuera de dominio del
llamador que la deducción acota en `$0` (ADR 003 §4.1).

Las dos clases de entrada del ticket se cubren así:

- `negative_money`: cantidad satisfecha negativa (los dos `scope`), base imponible general negativa
  —supuesto legal de los arts. 48.a y 50.3 LIRPF, que se conserva con su signo y no recorta la
  deducción— y días de arrendamiento negativos en el art. 9 bis.3.
- `zero_divisor`: los dos divisores del prorrateo del art. 9 bis.3, `period_days` y
  `taxpayers_sharing_deduction`, en cero (ADR 003 §3.e.4).

Los importes esperados están calculados a mano desde los arts. 9 y 9 bis de la Ley 8/2013, de 21 de
noviembre, con una sola conversión a `money` por deducción (ADR 003 §3.d.1): art. 9,
`min(base × 15 % o 20 %; 500,00 o 612,00 €)` si se cumplen la edad y el límite de renta; art. 9 bis,
`min(base × 15 %; 500,00 × días vigentes ÷ días del período × 1 ÷ declarantes)` si el contrato está
vinculado a la dación en pago y la renta está dentro del límite.

## 1. Artículo 9 — límite de renta de la letra b) del apartado 3

```catala
#[test]
declaration scope Test_W2CM06_9_Limite_Individual_Frontera_Inferior:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Limite_Individual_Frontera_Inferior:
  # Frontera `u - 0,01` del límite individual: 12.499,99 euros dan derecho al 15 por 100 de
  # 2.000,00 euros.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Limite_Individual_En_El_Umbral:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Limite_Individual_En_El_Umbral:
  # Frontera `u` del límite individual: «no supere la cuantía de 12.500 euros» es `<=` (ADR 003
  # §1.1), así que 12.500,00 euros exactos dan derecho.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Limite_Individual_Frontera_Superior:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Limite_Individual_Frontera_Superior:
  # Frontera `u + 0,01` del límite individual: 12.500,01 euros retiran la deducción.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Limite_Conjunto_Frontera_Inferior:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Limite_Conjunto_Frontera_Inferior:
  # Frontera `u - 0,01` del límite de la declaración conjunta: 24.999,99 euros no superan el techo
  # de 25.000 del art. 9.3.b) y la deducción es el 15 % de 2.000,00 euros, es decir 300,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Limite_Conjunto_En_El_Umbral:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Limite_Conjunto_En_El_Umbral:
  # Frontera `u` del límite de la declaración conjunta: 25.000,00 euros exactos dan derecho.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Limite_Conjunto_Frontera_Superior:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Limite_Conjunto_Frontera_Superior:
  # Frontera `u + 0,01` del límite de la declaración conjunta: 25.000,01 euros retiran la
  # deducción.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Resta_Del_Minimo_Por_Descendientes:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Resta_Del_Minimo_Por_Descendientes:
  # El art. 9.3.b) resta el mínimo por descendientes de la suma de las dos bases: 14.000,00 -
  # 1.500,00 = 12.500,00 euros justos, que dan derecho.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $14,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $1,500.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Resta_Del_Minimo_Por_Descendientes_Frontera_Superior:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Resta_Del_Minimo_Por_Descendientes_Frontera_Superior:
  # La misma resta un céntimo por debajo: 14.000,00 - 1.499,99 = 12.500,01 euros, por encima del
  # límite individual.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $14,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $1,499.99
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Suma_De_Las_Dos_Bases_En_El_Umbral:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Suma_De_Las_Dos_Bases_En_El_Umbral:
  # El límite se compara con la suma de las bases general y del ahorro: 10.000,00 + 2.500,00 =
  # 12.500,00 euros dan derecho, aunque el ahorro por separado no diría nada.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,500.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $300.00
```

## 2. Artículo 9 — edad de la letra a) del apartado 3

```catala
#[test]
declaration scope Test_W2CM06_9_Edad_Frontera_Inferior:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Edad_Frontera_Inferior:
  # 34 años cumplidos a la fecha del devengo: menor de 36, con derecho.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 34
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Edad_En_El_Umbral:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Edad_En_El_Umbral:
  # 35 años cumplidos: sigue siendo menor de 36 y da derecho.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Edad_Frontera_Superior:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Edad_Frontera_Superior:
  # 36 años cumplidos: ya no es «menor de treinta y seis años», sin deducción.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 36
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Edad_Muy_Por_Encima_Del_Umbral:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Edad_Muy_Por_Encima_Del_Umbral:
  # 37 años cumplidos: la frontera superior no depende de un año de más o de menos.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 37
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

## 3. Artículo 9.2.a) — municipio de hasta 2.500 habitantes

```catala
#[test]
declaration scope Test_W2CM06_9_Poblacion_Un_Habitante_Por_Debajo:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Poblacion_Un_Habitante_Por_Debajo:
  # 2.499 habitantes: municipio «de hasta 2.500 habitantes», 20 por 100 de 2.000,00 euros =
  # 400,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 2499
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Poblacion_En_El_Umbral:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Poblacion_En_El_Umbral:
  # 2.500 habitantes exactos: «hasta» es `<=` (ADR 003 §1.1) y no hace falta distancia ni
  # municipio grande para la letra a).
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 2500
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Poblacion_Un_Habitante_Por_Encima:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Poblacion_Un_Habitante_Por_Encima:
  # 2.501 habitantes: sale de la letra a) y, sin distancia ni municipio grande, vuelve al 15 por
  # 100 con tope de 500,00 euros.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 2501
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Porcentaje_Reforzado_Sobre_Base_Con_Centimos:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Porcentaje_Reforzado_Sobre_Base_Con_Centimos:
  # 20 por 100 de 2.001,00 euros = 400,20: el producto se redondea una sola vez al céntimo (ADR
  # 003 §3.d.1).
  definition result.rent_deduction_base equals $2,001.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 1000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $400.20
```

## 4. Artículo 9.2.b) — municipio de más de 2.500 y hasta 10.000 habitantes, a más de 30 kilómetros de uno de más de 50.000

```catala
#[test]
declaration scope Test_W2CM06_9_Segundo_Supuesto_Completo:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Segundo_Supuesto_Completo:
  # 7.000 habitantes, 31 kilómetros y municipio de referencia de 60.000 habitantes: se cumplen
  # las tres condiciones de la letra b) y el porcentaje es el 20 por 100.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 7000
  definition result.distance_to_large_municipality_km equals 31
  definition result.nearest_large_municipality_population equals 60000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Poblacion_10_000_En_El_Umbral:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Poblacion_10_000_En_El_Umbral:
  # 10.000 habitantes exactos con distancia y municipio grande a favor: «hasta 10.000» es `<=`.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 10000
  definition result.distance_to_large_municipality_km equals 31
  definition result.nearest_large_municipality_population equals 60000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Poblacion_10_001_Frontera_Superior:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Poblacion_10_001_Frontera_Superior:
  # 10.001 habitantes: fuera de la letra b), 15 por 100.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 10001
  definition result.distance_to_large_municipality_km equals 31
  definition result.nearest_large_municipality_population equals 60000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Distancia_29_Kilometros:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Distancia_29_Kilometros:
  # 29 kilómetros: no es «distancia mayor de 30 kilómetros».
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 7000
  definition result.distance_to_large_municipality_km equals 29
  definition result.nearest_large_municipality_population equals 60000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Distancia_30_Kilometros_En_El_Umbral:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Distancia_30_Kilometros_En_El_Umbral:
  # 30 kilómetros exactos: la letra b) pide una distancia «mayor de 30», así que el umbral no
  # basta.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 7000
  definition result.distance_to_large_municipality_km equals 30
  definition result.nearest_large_municipality_population equals 60000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Distancia_31_Kilometros_Frontera_Superior:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Distancia_31_Kilometros_Frontera_Superior:
  # 31 kilómetros: la primera distancia entera que supera los 30.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 7000
  definition result.distance_to_large_municipality_km equals 31
  definition result.nearest_large_municipality_population equals 60000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Municipio_Grande_49_999:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Municipio_Grande_49_999:
  # Un municipio de referencia de 49.999 habitantes no es «un municipio con población superior a
  # 50.000 habitantes».
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 7000
  definition result.distance_to_large_municipality_km equals 50
  definition result.nearest_large_municipality_population equals 49999
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Municipio_Grande_50_000_En_El_Umbral:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Municipio_Grande_50_000_En_El_Umbral:
  # 50.000 habitantes exactos: «superior a 50.000» es `>`, así que el umbral no identifica al
  # municipio de referencia.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 7000
  definition result.distance_to_large_municipality_km equals 50
  definition result.nearest_large_municipality_population equals 50000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Municipio_Grande_50_001_Frontera_Superior:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Municipio_Grande_50_001_Frontera_Superior:
  # 50.001 habitantes: ya es un municipio de más de 50.000 y, con la distancia, el 20 por 100.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 7000
  definition result.distance_to_large_municipality_km equals 50
  definition result.nearest_large_municipality_population equals 50001
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $400.00
```

## 5. Artículo 9.1 y 9.2 — porcentaje y tope

```catala
#[test]
declaration scope Test_W2CM06_9_Tope_612_En_El_Tramo_Reforzado:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Tope_612_En_El_Tramo_Reforzado:
  # 20 por 100 de 4.000,00 euros = 800,00, acotado en el máximo de 612 euros del apartado 2.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 1000
  definition result.distance_to_large_municipality_km equals 0
  definition result.nearest_large_municipality_population equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $612.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Tope_500_Fuera_De_Los_Supuestos:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Tope_500_Fuera_De_Los_Supuestos:
  # Fuera de los dos supuestos del apartado 2 el 15 por 100 de 4.000,00 euros = 600,00 se acota
  # en el máximo de 500 euros del apartado 1.
  definition result.rent_deduction_base equals $4,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Tope_500_Con_La_Base_Justo_Encima:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Tope_500_Con_La_Base_Justo_Encima:
  # 15 por 100 de 3.333,34 euros = 500,001, que redondea a 500,00 y coincide con el tope; el
  # tope no se supera aunque el producto se redondee hacia arriba.
  definition result.rent_deduction_base equals $3,333.34
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $500.00
```

## 6. Artículo 9 — base en cero, en un céntimo y en negativo

```catala
#[test]
declaration scope Test_W2CM06_9_Base_Cero:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Base_Cero:
  # Cantidades satisfechas de 0,00 euros: la deducción es 0,00.
  definition result.rent_deduction_base equals $0.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Base_Un_Centimo:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Base_Un_Centimo:
  # El 15 por 100 de 0,01 euros es 0,0015 y no llega al céntimo de deducción.
  definition result.rent_deduction_base equals $0.01
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Base_Negativa:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Base_Negativa:
  # Una cantidad satisfecha negativa es un dato fuera de dominio del llamador: la deducción se
  # acota en 0,00 (ADR 003 §4.1).
  definition result.rent_deduction_base equals -$2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM06_9_Base_Imponible_General_Negativa:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaYoungTenantRentDeduction

scope Test_W2CM06_9_Base_Imponible_General_Negativa:
  # Una base imponible general negativa es el supuesto de los arts. 48.a y 50.3 LIRPF: se
  # conserva con su signo, la suma queda en -1.000,00 euros, el límite de renta se cumple y la
  # deducción es la del 15 por 100 de 2.000,00 euros.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 20000
  definition result.distance_to_large_municipality_km equals 100
  definition result.nearest_large_municipality_population equals 100000
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_rent_deduction = $300.00
```

## 7. Artículo 9 bis — requisitos y porcentaje del apartado 1

```catala
#[test]
declaration scope Test_W2CM06_9bis_Sin_Dacion_En_Pago:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Sin_Dacion_En_Pago:
  # Sin la vinculación a la operación de adjudicación en pago de la letra a) no hay deducción,
  # aunque la renta y el arrendamiento estén en regla.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals false
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Quince_Por_Ciento:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Quince_Por_Ciento:
  # 15 por 100 de 2.000,00 euros = 300,00, por debajo del tope de 500 euros.
  definition result.rent_deduction_base equals $2,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Tope_500:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Tope_500:
  # 15 por 100 de 10.000,00 euros = 1.500,00, acotado en el máximo de 500 euros del apartado 1
  # con el arrendamiento vigente todo el período y un solo declarante.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Base_Un_Centimo:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Base_Un_Centimo:
  # El 15 por 100 de 0,01 euros no llega al céntimo de deducción.
  definition result.rent_deduction_base equals $0.01
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Base_Cero:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Base_Cero:
  # Cantidades satisfechas de 0,00 euros con el resto de condiciones cumplidas: 0,00.
  definition result.rent_deduction_base equals $0.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Base_Negativa:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Base_Negativa:
  # Una cantidad satisfecha negativa es un dato fuera de dominio del llamador y la deducción se
  # acota en 0,00 (ADR 003 §4.1).
  definition result.rent_deduction_base equals -$2,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

## 8. Artículo 9 bis.1.b) — límite de renta

```catala
#[test]
declaration scope Test_W2CM06_9bis_Limite_Individual_Frontera_Inferior:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Limite_Individual_Frontera_Inferior:
  # Frontera `u - 0,01` del límite individual: 12.499,99 euros dan derecho al tope íntegro.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Limite_Individual_En_El_Umbral:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Limite_Individual_En_El_Umbral:
  # Frontera `u`: «no supere la cuantía de 12.500 euros» es `<=` (ADR 003 §1.1).
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Limite_Individual_Frontera_Superior:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Limite_Individual_Frontera_Superior:
  # Frontera `u + 0,01`: 12.500,01 euros retiran la deducción.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Limite_Conjunto_En_El_Umbral:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Limite_Conjunto_En_El_Umbral:
  # Frontera `u` del límite de la declaración conjunta: 25.000,00 euros exactos dan derecho.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.debt_relief_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Limite_Conjunto_Frontera_Superior:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Limite_Conjunto_Frontera_Superior:
  # Frontera `u + 0,01` del límite conjunto: 25.000,01 euros retiran la deducción.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Resta_Del_Minimo_Por_Descendientes:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Resta_Del_Minimo_Por_Descendientes:
  # El art. 9 bis.1.b) resta el mínimo por descendientes: 14.000,00 - 1.500,00 = 12.500,00
  # euros, justo en el límite individual.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $14,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $1,500.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Base_Imponible_General_Negativa:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Base_Imponible_General_Negativa:
  # Una base imponible general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF):
  # -1.000,00 euros están dentro del límite y la deducción es la del 15 por 100 acotada en el
  # tope.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```

## 9. Artículo 9 bis.3 — prorrateo del límite por días de vigencia

```catala
#[test]
declaration scope Test_W2CM06_9bis_Prorrateo_Por_Dias:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Prorrateo_Por_Dias:
  # 73 de los 365 días del período: el tope de 500,00 euros baja a 500,00 × 73 ÷ 365 = 100,00
  # euros, por debajo del 15 por 100 de la base.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 73
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Dias_De_Mas_Que_El_Periodo:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Dias_De_Mas_Que_El_Periodo:
  # 366 días de arrendamiento en un período de 365: la fracción se acota en 1 (ADR 003 §3.e.2) y
  # el tope no se amplía.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 366
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Dias_Negativos:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Dias_Negativos:
  # Días de vigencia negativos: dato fuera de dominio del llamador; la fracción se acota en 0 y
  # el límite prorrateado es 0,00.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals -10
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

## 10. Artículo 9 bis.3 — prorrateo entre declarantes

```catala
#[test]
declaration scope Test_W2CM06_9bis_Dos_Declarantes:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Dos_Declarantes:
  # Dos contribuyentes con derecho por la misma vivienda: el tope se reparte «a partes iguales»,
  # 500,00 ÷ 2 = 250,00 euros.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Tres_Declarantes:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Tres_Declarantes:
  # Tres declarantes: 500,00 ÷ 3 = 166,666… redondea a 166,67 euros.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $166.67
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Prorrateo_Combinado:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Prorrateo_Combinado:
  # 183 de 366 días y dos declarantes: 500,00 × 0,5 × 0,5 = 125,00 euros.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 183
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $125.00
```

## 11. Artículo 9 bis.3 — divisores en cero

```catala
#[test]
declaration scope Test_W2CM06_9bis_Periodo_Cero_Con_Dias_Vigentes:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Periodo_Cero_Con_Dias_Vigentes:
  # `period_days` en cero es el divisor del prorrateo por días: el llamador ha entregado un
  # período sin días con cien días de arrendamiento, la fracción se acota en 1 y el módulo no
  # divide por cero (ADR 003 §3.e.4).
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 100
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Periodo_Cero_Sin_Dias_Vigentes:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Periodo_Cero_Sin_Dias_Vigentes:
  # Período y días de vigencia en cero: la fracción es 0 y no hay límite que aplicar.
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 0
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM06_9bis_Declarantes_Cero:
  output result scope CastileLaMancha_rent_deductions.CastileLaManchaDebtReliefTenantRentDeduction

scope Test_W2CM06_9bis_Declarantes_Cero:
  # `taxpayers_sharing_deduction` en cero es el divisor del reparto entre declarantes: se trata
  # como un declarante y el tope queda entero (ADR 003 §3.e.4).
  definition result.rent_deduction_base equals $10,000.00
  definition result.debt_relief_adjudication equals true
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.debt_relief_rent_deduction = $500.00
```
