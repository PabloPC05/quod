> Using Murcia_energy_and_electric_vehicle_deductions
> Using Fiscal_types

# Tests (Coder) — W2-MU-08. Deducciones por instalaciones de energías renovables y por adquisición de vehículos eléctricos

Los diez umbrales en dinero del ticket se prueban en sus tres puntos de frontera
(`u - 0,01`, `u` y `u + 0,01`), y las dos bases de deducción se prueban además en `$0` y en
`$0.01`:

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$35,000.00` | art. 1.Cinco.5.a).1.º y 1.Diecinueve.3.a).1.º | suma de las bases imponibles, individual | renovables: 5.000,00 € en 34.999,99 € y 3.750,00 € desde 35.000,00 €; vehículos: 6.000,00 € también en 35.000,00 € (`no supera` es `<=`) y 4.500,00 € en 35.000,01 € |
| `$45,000.00` | art. 1.Cinco.5.a).3.º y 1.Diecinueve.3.a).3.º | suma de las bases imponibles, individual | renovables: 3.750,00 € → 2.500,00 €; vehículos: 4.500,00 € → 3.000,00 € |
| `$60,000.00` | art. 1.Cinco.5.a).4.º y 1.Diecinueve.3.a).4.º | suma de las bases imponibles, individual | el tramo de cierre: `$0.00` en el umbral y por encima |
| `$50,000.00` | art. 1.Cinco.5.b).2.º y 1.Diecinueve.3.b).2.º | suma de las bases imponibles, conjunta | renovables: 5.000,00 € → 3.750,00 €; vehículos: 6.000,00 € → 4.500,00 € |
| `$75,000.00` | art. 1.Cinco.5.b).3.º y 1.Diecinueve.3.b).3.º | suma de las bases imponibles, conjunta | renovables: 3.750,00 € → 2.500,00 €; vehículos: 4.500,00 € → 3.000,00 € |
| `$95,000.00` | art. 1.Cinco.5.b).4.º y 1.Diecinueve.3.b).4.º | suma de las bases imponibles, conjunta | `$0.00` en el umbral y por encima |
| `$7,000.00` | art. 1.Cinco.4 y 1.Diecinueve.3 | importe de la deducción | renovables: 6.999,99 € → 7.000,00 € → 7.000,00 € con 7.000,01 € de producto y 7.000,00 € de tope; vehículos: 9.000,00 € de producto acotados en 7.000,00 € |
| `$53,000.00` | art. 1.Diecinueve.2, BEV de 8 o 9 plazas | valor de adquisición | 52.999,99 €, 53.000,00 € y 53.000,01 € dan el mismo importe, porque el tope de 7.000 euros domina en todos los tipos (nota) |
| `$10,000.00` | art. 1.Diecinueve.2, motocicletas | valor de adquisición | 2.999,997 € → 3.000,00 € con 9.999,99 €; 3.000,00 € con 10.000,00 € y con 10.000,01 €; 3.000,00 € con 12.000,00 € (base acotada) |
| `$3,000.00` | art. 1.Diecinueve.2, ciclomotores | valor de adquisición | 900,00 € con 2.999,99 €, con 3.000,00 € y con 3.000,01 €; 900,00 € con 5.000,00 € (base acotada) |

Los porcentajes del ticket (50, 37,50, 25, 30, 22,50 y 15 por 100) se prueban en las mismas
fronteras, porque son el resultado del tramo que elige cada umbral: la tabla de arriba fija el
importe esperado de cada tipo.

Las dos clases de entrada del ticket se cubren así:

- `negative_money`: una cantidad satisfecha negativa en renovables (`-$1,000.00`) y un valor de
  adquisición negativo en vehículos (`-$1,000.00`) dan `$0.00`, porque la base se acota en `$0`
  (ADR 003 §4.1, regla de las deducciones en cuota); una base imponible general negativa —supuesto
  legal de los arts. 48.a y 50.3 LIRPF— se conserva con su signo y solo baja la suma.
- `zero_divisor`: `taxpayers_sharing_deduction` vale `0`, que es el divisor del reparto del
  vehículo; el módulo lo acota en 1 antes de dividir (`Integer.max of (n, 1)`, ADR 003 §4.4) y la
  deducción no se multiplica por la ausencia de titulares.

Los importes esperados están calculados a mano desde los arts. 1.Cinco y 1.Diecinueve del Texto
Refundido murciano con una sola conversión a `money` por deducción (ADR 003 §3.d.1): en renovables,
`min(base × tipo, 7.000 × cuota)` con la base igual al coste menos las subvenciones y la cuota de
titularidad acotada en `[0, 1]` (ADR 003 §3.e.2); en vehículos,
`min(min(valor − subvenciones, límite del tipo) × tipo, 7.000) ÷ titulares`.

Nota al umbral `$53,000.00`: el techo de base de los BEV de 8 o 9 plazas nunca llega a verse en el
importe, porque el 15 por 100 de 53.000,00 euros (7.950,00) ya supera el tope de 7.000 euros y los
tipos del 30 y del 22,50 por 100 lo superan antes. Las tres fronteras se prueban igual —el importe
exacto y el céntimo de más dan el mismo tope, que es lo que el precepto manda— y el techo de base se
observa en los otros tres límites del apartado 2, que sí quedan por debajo del tope.

## 1. Artículo 1.Cinco — instalaciones de recursos energéticos renovables

```catala
#[test]
declaration scope Test_W2MU08_Renovables_Individual_35000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Individual_35000_Frontera_Inferior:
  # Art. 1.Cinco.5.a).1.º: por debajo de 35.000 euros el tipo es el 50 por 100. Frontera
  # `u - 0,01` (ADR 003 §1.1, «es inferior a» es `<`): 10.000,00 euros de coste dan 5.000,00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $5,000.00

#[test]
declaration scope Test_W2MU08_Renovables_Individual_35000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Individual_35000_En_El_Umbral:
  # Art. 1.Cinco.5.a).1.º: «inferior a 35.000 euros» deja fuera el importe exacto, así que
  # en 35.000,00 euros entra el 37,50 por 100 de la letra 2.º: 3.750,00 euros.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00

#[test]
declaration scope Test_W2MU08_Renovables_Individual_35000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Individual_35000_Frontera_Superior:
  # Frontera `u + 0,01` del mismo umbral: el tramo del 37,50 por 100 sigue siendo el que se
  # aplica y el tipo no vuelve al 50 por 100.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00

#[test]
declaration scope Test_W2MU08_Renovables_Individual_35000_Suma_De_Las_Dos_Bases:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Individual_35000_Suma_De_Las_Dos_Bases:
  # Art. 1.Cinco.5: el tramo se elige con «la suma de la base imponible general y de la base
  # imponible del ahorro». 30.000,00 + 5.000,00 llega al umbral aunque la base general esté
  # muy por debajo: 3.750,00 euros y no 5.000,00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00

#[test]
declaration scope Test_W2MU08_Renovables_Individual_45000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Individual_45000_Frontera_Inferior:
  # Art. 1.Cinco.5.a).2.º: hasta el céntimo anterior al umbral el tipo es el 37,50 por 100.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00

#[test]
declaration scope Test_W2MU08_Renovables_Individual_45000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Individual_45000_En_El_Umbral:
  # Art. 1.Cinco.5.a).2.º: «igual o superior a 45.000 euros» (ADR 003 §1.1) y la letra 3.º lo
  # repite, así que en 45.000,00 euros exactos el tipo baja al 25 por 100: 2.500,00 euros.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $2,500.00

#[test]
declaration scope Test_W2MU08_Renovables_Individual_45000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Individual_45000_Frontera_Superior:
  # Frontera `u + 0,01`: sigue el 25 por 100.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $2,500.00

#[test]
declaration scope Test_W2MU08_Renovables_Individual_60000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Individual_60000_Frontera_Inferior:
  # Art. 1.Cinco.5.a).3.º: el último tramo con derecho, el 25 por 100, alcanza hasta el
  # céntimo anterior a los 60.000 euros: 2.500,00 euros.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $59,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $2,500.00

#[test]
declaration scope Test_W2MU08_Renovables_Individual_60000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Individual_60000_En_El_Umbral:
  # Art. 1.Cinco.5.a).4.º: «igual o superior a 60.000 euros, no habrá derecho a la
  # deducción». En el umbral exacto la deducción es 0,00 (regla base rotulada del módulo).
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Renovables_Individual_60000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Individual_60000_Frontera_Superior:
  # Frontera `u + 0,01` del cierre: tampoco hay deducción.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $60,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Renovables_Conjunta_50000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Conjunta_50000_Frontera_Inferior:
  # Art. 1.Cinco.5.b).1.º: en la declaración conjunta el 50 por 100 llega hasta 49.999,99
  # euros, y la misma suma en individual ya estaría en el 37,50 por 100.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $49,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $5,000.00

#[test]
declaration scope Test_W2MU08_Renovables_Conjunta_50000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Conjunta_50000_En_El_Umbral:
  # Art. 1.Cinco.5.b).1.º: «inferior a 50.000 euros» es `<`, así que en el umbral exacto
  # entra el 37,50 por 100 de la letra 2.º: 3.750,00 euros.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00

#[test]
declaration scope Test_W2MU08_Renovables_Conjunta_50000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Conjunta_50000_Frontera_Superior:
  # Frontera `u + 0,01` del umbral conjunto: sigue el 37,50 por 100.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $50,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00

#[test]
declaration scope Test_W2MU08_Renovables_Conjunta_75000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Conjunta_75000_Frontera_Inferior:
  # Art. 1.Cinco.5.b).2.º: hasta 74.999,99 euros el tipo es el 37,50 por 100.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $74,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,750.00

#[test]
declaration scope Test_W2MU08_Renovables_Conjunta_75000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Conjunta_75000_En_El_Umbral:
  # Art. 1.Cinco.5.b).3.º: «igual o superior a 75.000 euros e inferior 95.000 euros», el 25
  # por 100 (el texto fijado omite la preposición «a» y el tipo es el mismo): 2.500,00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $75,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $2,500.00

#[test]
declaration scope Test_W2MU08_Renovables_Conjunta_75000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Conjunta_75000_Frontera_Superior:
  # Frontera `u + 0,01`: sigue el 25 por 100.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $75,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $2,500.00

#[test]
declaration scope Test_W2MU08_Renovables_Conjunta_95000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Conjunta_95000_Frontera_Inferior:
  # Art. 1.Cinco.5.b).3.º: el 25 por 100 alcanza hasta el céntimo anterior al cierre.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $94,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $2,500.00

#[test]
declaration scope Test_W2MU08_Renovables_Conjunta_95000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Conjunta_95000_En_El_Umbral:
  # Art. 1.Cinco.5.b).4.º: «igual o superior a 95.000 euros, no habrá derecho a la
  # deducción»: 0,00 en el umbral exacto.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $95,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Renovables_Conjunta_95000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Conjunta_95000_Frontera_Superior:
  # Frontera `u + 0,01` del cierre conjunto: tampoco hay deducción.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $95,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Renovables_Tope_7000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Tope_7000_Frontera_Inferior:
  # Art. 1.Cinco.4: el tope son 7.000 euros del importe. Con el 50 por 100, una base de
  # 13.999,98 euros da un producto de 6.999,99, que cabe entero bajo el tope.
  definition result.installation_amounts equals $13,999.98
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $6,999.99

#[test]
declaration scope Test_W2MU08_Renovables_Tope_7000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Tope_7000_En_El_Umbral:
  # Base de 14.000,00 euros: el producto es exactamente el tope, 7.000,00 euros.
  definition result.installation_amounts equals $14,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $7,000.00

#[test]
declaration scope Test_W2MU08_Renovables_Tope_7000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Tope_7000_Frontera_Superior:
  # Base de 14.000,02 euros: el producto sería 7.000,01 y el tope lo deja en 7.000,00; el
  # céntimo de más no se deduce.
  definition result.installation_amounts equals $14,000.02
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $7,000.00

#[test]
declaration scope Test_W2MU08_Renovables_Tope_7000_Producto_Muy_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Tope_7000_Producto_Muy_Superior:
  # El tope se ve con claridad en una base de 20.000,00 euros: el 50 por 100 serían 10.000,00
  # euros y la deducción queda en 7.000,00.
  definition result.installation_amounts equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $7,000.00

#[test]
declaration scope Test_W2MU08_Renovables_Frontera_Tope_7000_U_Mas:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Frontera_Tope_7000_U_Mas:
  # Primer tramo del art. 1.Cinco.5.a).1.º (50 por 100) sobre una instalación de 30.000,00
  # euros: el producto serían 15.000,00 y el tope de 7.000 euros del art. 1.Cinco.4 lo deja en
  # el máximo legal. La deducción no alcanza nunca el céntimo siguiente al tope, 7.000,01.
  definition result.installation_amounts equals $30,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction < $7,000.01
  assertion result.renewable_energy_installation_deduction = $7,000.00

#[test]
declaration scope Test_W2MU08_Renovables_Subvenciones_Minoran_La_Base:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Subvenciones_Minoran_La_Base:
  # Art. 1.Cinco.4: la base excluye «las ayudas y subvenciones percibidas para esta
  # finalidad»: 10.000,00 − 3.000,00 = 7.000,00 y el 50 por 100 son 3.500,00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $3,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $3,500.00

#[test]
declaration scope Test_W2MU08_Renovables_Subvenciones_Superiores_Al_Coste:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Subvenciones_Superiores_Al_Coste:
  # Art. 1.Cinco.4 y ADR 003 §4.1: unas subvenciones mayores que el coste no pueden producir
  # una base negativa; la base se acota en 0,00 y la deducción es 0,00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $12,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Renovables_Cantidad_Satisfecha_Negativa:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Cantidad_Satisfecha_Negativa:
  # Clase `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio del
  # llamador y la base se acota en 0,00 (ADR 003 §4.1, regla de las deducciones en cuota).
  definition result.installation_amounts equals -$1,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Renovables_Base_Cero:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Base_Cero:
  # Frontera inferior de la base: un coste de 0,00 euros da una deducción de 0,00.
  definition result.installation_amounts equals $0.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Renovables_Base_Un_Centimo:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Base_Un_Centimo:
  # Frontera superior de la base cero: el 50 por 100 de 0,01 euros es 0,005, que el redondeo
  # de `money` sube al céntimo (mitad al alza): 0,01 euros.
  definition result.installation_amounts equals $0.01
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $0.01

#[test]
declaration scope Test_W2MU08_Renovables_Prorrateo_Mitad:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Prorrateo_Mitad:
  # Art. 1.Cinco.5, párrafo final: «el importe y el límite máximo … se prorrateará … en
  # proporción a la cantidad invertida». Con una cuota de 0,5, 5.000,00 euros dan 2.500,00.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 0.5
  assertion result.renewable_energy_installation_deduction = $2,500.00

#[test]
declaration scope Test_W2MU08_Renovables_Prorrateo_Tope_Entero:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Prorrateo_Tope_Entero:
  # La cuota prorratea también el tope: con 20.000,00 euros de base el importe toca los
  # 7.000,00 y la mitad son 3.500,00, no la mitad de los 10.000,00 del producto.
  definition result.installation_amounts equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 0.5
  assertion result.renewable_energy_installation_deduction = $3,500.00

#[test]
declaration scope Test_W2MU08_Renovables_Prorrateo_Cuota_Cero:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Prorrateo_Cuota_Cero:
  # Cuota de titularidad 0,0: no hay cantidad invertida por el contribuyente y no hay
  # deducción.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 0.0
  assertion result.renewable_energy_installation_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Renovables_Prorrateo_Cuota_Mayor_Que_Uno:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Prorrateo_Cuota_Mayor_Que_Uno:
  # ADR 003 §3.e.2: la cuota se acota en `[0, 1]`, así que una cuota de 1,5 no eleva la
  # deducción por encima del importe del contribuyente único: 5.000,00 euros.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.5
  assertion result.renewable_energy_installation_deduction = $5,000.00

#[test]
declaration scope Test_W2MU08_Renovables_Prorrateo_Cuota_Negativa:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Prorrateo_Cuota_Negativa:
  # Clase `negative_money`: una cuota negativa se acota en 0,0 (ADR 003 §3.e.2) y la
  # deducción es 0,00 en lugar de restar.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals -0.5
  assertion result.renewable_energy_installation_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Renovables_Base_Imponible_Negativa:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaRenewableEnergyInstallationDeduction

scope Test_W2MU08_Renovables_Base_Imponible_Negativa:
  # Arts. 48.a y 50.3 LIRPF: una base imponible general negativa se conserva con su signo, la
  # suma queda por debajo de 35.000 euros y el tipo es el 50 por 100.
  definition result.installation_amounts equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $500.00
  definition result.filing_mode equals Individual
  definition result.invested_share equals 1.0
  assertion result.renewable_energy_installation_deduction = $5,000.00
```

## 2. Artículo 1.Diecinueve — adquisición de vehículos eléctricos

```catala
#[test]
declaration scope Test_W2MU08_Vehiculos_Individual_35000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Individual_35000_Frontera_Inferior:
  # Art. 1.Diecinueve.3.a).1.º: por debajo de 35.000 euros el tipo es el 30 por 100.
  # Frontera `u - 0,01`: 20.000,00 euros de base dan 6.000,00.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Individual_35000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Individual_35000_En_El_Umbral:
  # Art. 1.Diecinueve.3.a).1.º: aquí el texto dice «no supera los 35.000 euros», que es `<=`
  # (ADR 003 §1.1), así que el importe exacto conserva el 30 por 100: 6.000,00 euros, y no
  # los 4.500,00 que daría el art. 1.Cinco con la misma suma.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Individual_35000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Individual_35000_Frontera_Superior:
  # Frontera `u + 0,01`: el céntimo de más ya entra en la letra 2.º y el tipo baja al 22,50
  # por 100: 4.500,00 euros.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $4,500.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Individual_35000_Suma_De_Las_Dos_Bases:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Individual_35000_Suma_De_Las_Dos_Bases:
  # Art. 1.Diecinueve.3: el tramo se elige con la suma de la base imponible general y de la
  # del ahorro. 20.000,00 + 15.000,00 no supera el umbral y da 6.000,00 euros.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Individual_45000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Individual_45000_Frontera_Inferior:
  # Art. 1.Diecinueve.3.a).2.º: hasta el céntimo anterior al umbral, el 22,50 por 100.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $4,500.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Individual_45000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Individual_45000_En_El_Umbral:
  # Art. 1.Diecinueve.3.a).3.º: «igual o superior a 45.000 euros e inferior a 60.000», el 15
  # por 100: 3.000,00 euros.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Individual_45000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Individual_45000_Frontera_Superior:
  # Frontera `u + 0,01`: sigue el 15 por 100.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Individual_60000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Individual_60000_Frontera_Inferior:
  # Art. 1.Diecinueve.3.a).3.º: el 15 por 100 llega hasta el céntimo anterior al cierre.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $59,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Individual_60000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Individual_60000_En_El_Umbral:
  # Art. 1.Diecinueve.3.a).4.º: «igual o superior a 60.000 euros, no habrá derecho a la
  # deducción»: 0,00 en el umbral exacto.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Individual_60000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Individual_60000_Frontera_Superior:
  # Frontera `u + 0,01` del cierre individual: tampoco hay deducción.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $60,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Conjunta_50000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Conjunta_50000_Frontera_Inferior:
  # Art. 1.Diecinueve.3.b).1.º: en la declaración conjunta el 30 por 100 llega hasta
  # 49.999,99 euros.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $49,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Conjunta_50000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Conjunta_50000_En_El_Umbral:
  # Art. 1.Diecinueve.3.b).1.º: «inferior a los 50.000 euros» es `<`, así que en el umbral
  # exacto entra el 22,50 por 100 de la letra 2.º: 4.500,00 euros.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $4,500.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Conjunta_50000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Conjunta_50000_Frontera_Superior:
  # Frontera `u + 0,01` del umbral conjunto: sigue el 22,50 por 100.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $50,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $4,500.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Conjunta_75000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Conjunta_75000_Frontera_Inferior:
  # Art. 1.Diecinueve.3.b).2.º: hasta 74.999,99 euros el tipo es el 22,50 por 100.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $74,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $4,500.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Conjunta_75000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Conjunta_75000_En_El_Umbral:
  # Art. 1.Diecinueve.3.b).3.º: desde 75.000 euros, el 15 por 100: 3.000,00 euros.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $75,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Conjunta_75000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Conjunta_75000_Frontera_Superior:
  # Frontera `u + 0,01`: sigue el 15 por 100.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $75,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Conjunta_95000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Conjunta_95000_Frontera_Inferior:
  # Art. 1.Diecinueve.3.b).3.º: el 15 por 100 alcanza hasta el céntimo anterior al cierre.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $94,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Conjunta_95000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Conjunta_95000_En_El_Umbral:
  # Art. 1.Diecinueve.3.b).4.º: «igual o superior a 95.000 euros, no habrá derecho a la
  # deducción»: 0,00.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $95,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Conjunta_95000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Conjunta_95000_Frontera_Superior:
  # Frontera `u + 0,01` del cierre conjunto: tampoco hay deducción.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $95,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Tope_7000_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Tope_7000_Frontera_Inferior:
  # Art. 1.Diecinueve.3: «en ningún caso podrá superar los 7.000 euros por vehículo». Con el
  # 30 por 100, una base de 23.333,30 euros da 6.999,99 y cabe entera bajo el tope.
  definition result.vehicle_acquisition_value equals $23,333.30
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,999.99

#[test]
declaration scope Test_W2MU08_Vehiculos_Tope_7000_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Tope_7000_En_El_Umbral:
  # Base de 23.333,33 euros: el 30 por 100 es 6.999,999, que el redondeo de `money` sube al
  # tope de 7.000,00 euros (mitad al alza, el único redondeo de la cadena).
  definition result.vehicle_acquisition_value equals $23,333.33
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $7,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Tope_7000_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Tope_7000_Frontera_Superior:
  # El producto del 30 por 100 sobre 23.333,34 euros es 7.000,002 y el tope lo deja en
  # 7.000,00: un importe de 7.000,01 euros o más no se deduce nunca.
  definition result.vehicle_acquisition_value equals $23,333.34
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $7,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Tope_7000_Producto_Muy_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Tope_7000_Producto_Muy_Superior:
  # El tope se ve con claridad en un turismo de 30.000,00 euros: el 30 por 100 serían
  # 9.000,00 y la deducción queda en 7.000,00.
  definition result.vehicle_acquisition_value equals $30,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $7,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Turismo_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Turismo_Frontera_Inferior:
  # Art. 1.Diecinueve.2: la base de un turismo se acota en 45.000 euros. Se mide con el 15
  # por 100 (suma de 46.000,00 euros) para que el tope de 7.000 no enmascare el límite de
  # base: 44.999,99 × 15 % = 6.749,9985, que redondea a 6.750,00.
  definition result.vehicle_acquisition_value equals $44,999.99
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $46,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,750.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Turismo_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Turismo_En_El_Umbral:
  # 45.000,00 euros exactos de valor de adquisición: 15 % = 6.750,00 euros.
  definition result.vehicle_acquisition_value equals $45,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $46,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,750.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Turismo_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Turismo_Frontera_Superior:
  # 45.000,01 euros de valor y el límite de base lo deja en 45.000,00: 15 % = 6.750,00, que
  # es la prueba de que el céntimo de más no entra en la base.
  definition result.vehicle_acquisition_value equals $45,000.01
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $46,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,750.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Turismo_Muy_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Turismo_Muy_Superior:
  # Un turismo de 50.000,00 euros: el 15 por 100 serían 7.500,00 y la base acotada da
  # 6.750,00 euros.
  definition result.vehicle_acquisition_value equals $50,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $46,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,750.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_BEV_Ocho_Nueve_Plazas_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_BEV_Ocho_Nueve_Plazas_Frontera_Inferior:
  # Art. 1.Diecinueve.2: 53.000 euros «si se trata de vehículos BEV de 8 o 9 plazas».
  # 52.999,99 euros de valor con el 30 por 100 serían 15.899,997 y el tope de 7.000,00 euros
  # del art. 1.Diecinueve.3 domina, así que el límite de base no llega a verse en el importe
  # (nota del preámbulo).
  definition result.vehicle_acquisition_value equals $52,999.99
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: true }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $7,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_BEV_Ocho_Nueve_Plazas_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_BEV_Ocho_Nueve_Plazas_En_El_Umbral:
  # 53.000,00 euros exactos: el tope de importe lo deja igualmente en 7.000,00.
  definition result.vehicle_acquisition_value equals $53,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: true }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $7,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_BEV_Ocho_Nueve_Plazas_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_BEV_Ocho_Nueve_Plazas_Frontera_Superior:
  # 53.000,01 euros: tampoco hay deducción por encima del tope, así que el resultado es el
  # mismo 7.000,00 y el límite de base del BEV no puede rebasarse.
  definition result.vehicle_acquisition_value equals $53,000.01
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: true }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $7,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Turismo_No_BEV_Ocho_Nueve_Plazas:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Turismo_No_BEV_Ocho_Nueve_Plazas:
  # El límite de 53.000 euros no alcanza a un turismo al que el llamador no acredita como BEV
  # de 8 o 9 plazas: con 50.000,00 euros de valor y el 15 por 100 del tramo, la base se acota
  # en 45.000,00 y la deducción es 6.750,00, no los 7.000,00 del tope.
  definition result.vehicle_acquisition_value equals $50,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $46,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,750.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Motocicleta_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Motocicleta_Frontera_Inferior:
  # Art. 1.Diecinueve.1.b) y 2: las motocicletas (L3e, L4e y L5e) se acotan en 10.000 euros
  # de base. 9.999,99 × 30 % = 2.999,997, que redondea a 3.000,00.
  definition result.vehicle_acquisition_value equals $9,999.99
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Motorcycle -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Motocicleta_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Motocicleta_En_El_Umbral:
  # 10.000,00 euros exactos: 30 % = 3.000,00 euros.
  definition result.vehicle_acquisition_value equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Motorcycle -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Motocicleta_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Motocicleta_Frontera_Superior:
  # 10.000,01 euros: el límite de base lo deja en 10.000,00 y la deducción sigue en 3.000,00.
  definition result.vehicle_acquisition_value equals $10,000.01
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Motorcycle -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Motocicleta_Muy_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Motocicleta_Muy_Superior:
  # Una motocicleta de 12.000,00 euros: el 30 por 100 serían 3.600,00 y la base acotada da
  # 3.000,00 euros.
  definition result.vehicle_acquisition_value equals $12,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Motorcycle -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $3,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Ciclomotor_Frontera_Inferior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Ciclomotor_Frontera_Inferior:
  # Art. 1.Diecinueve.1.b) y 2: los ciclomotores (categoría L1e) se acotan en 3.000 euros de
  # base. 2.999,99 × 30 % = 899,997, que redondea a 900,00.
  definition result.vehicle_acquisition_value equals $2,999.99
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $900.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Ciclomotor_En_El_Umbral:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Ciclomotor_En_El_Umbral:
  # 3.000,00 euros exactos: 30 % = 900,00 euros.
  definition result.vehicle_acquisition_value equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $900.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Ciclomotor_Frontera_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Ciclomotor_Frontera_Superior:
  # 3.000,01 euros: el límite de base lo deja en 3.000,00 y la deducción sigue en 900,00.
  definition result.vehicle_acquisition_value equals $3,000.01
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $900.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Ciclomotor_Muy_Superior:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Ciclomotor_Muy_Superior:
  # Un ciclomotor de 5.000,00 euros: el 30 por 100 serían 1.500,00 y la base acotada da
  # 900,00 euros.
  definition result.vehicle_acquisition_value equals $5,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: Moped -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $900.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Subvenciones_Minoran_La_Base:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Subvenciones_Minoran_La_Base:
  # Art. 1.Diecinueve.2: la base se minora en «las subvenciones o ayudas públicas percibidas
  # por la citada adquisición»: 20.000,00 − 5.000,00 = 15.000,00 y el 30 % son 4.500,00.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $5,000.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $4,500.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Subvenciones_Superiores_Al_Valor:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Subvenciones_Superiores_Al_Valor:
  # ADR 003 §4.1: unas subvenciones mayores que el valor del vehículo no producen una base
  # negativa; la base se acota en 0,00 y la deducción es 0,00.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $25,000.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Valor_Negativo:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Valor_Negativo:
  # Clase `negative_money`: un valor de adquisición negativo es un dato fuera de dominio del
  # llamador y la base se acota en 0,00 (ADR 003 §4.1).
  definition result.vehicle_acquisition_value equals -$1,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Cero:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Cero:
  # Frontera inferior de la base: un valor de 0,00 euros da una deducción de 0,00.
  definition result.vehicle_acquisition_value equals $0.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Un_Centimo:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Un_Centimo:
  # Frontera superior de la base cero: el 30 por 100 de 0,01 euros es 0,003, que redondea a
  # 0,00 euros.
  definition result.vehicle_acquisition_value equals $0.01
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $0.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Prorrateo_Dos_Titulares:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Prorrateo_Dos_Titulares:
  # Art. 1.Diecinueve.5 y Manual de Renta 2025 (duda D-10 del Planner): la deducción se
  # prorratea entre los titulares del contrato. 6.000,00 entre dos son 3.000,00.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.electric_vehicle_purchase_deduction = $3,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Prorrateo_Tres_Titulares:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Prorrateo_Tres_Titulares:
  # Tres titulares: 6.000,00 ÷ 3 = 2.000,00 euros.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.electric_vehicle_purchase_deduction = $2,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Prorrateo_Tope_Entre_Dos:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Prorrateo_Tope_Entre_Dos:
  # El reparto alcanza también al tope de 7.000 euros (nota D-10): con 30.000,00 euros de
  # valor el 30 por 100 serían 9.000,00, el tope deja el importe en 7.000,00 y la mitad son
  # 3.500,00 euros.
  definition result.vehicle_acquisition_value equals $30,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.electric_vehicle_purchase_deduction = $3,500.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Prorrateo_Un_Titular:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Prorrateo_Un_Titular:
  # Un solo titular: la deducción no se reparte.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Prorrateo_Sin_Titulares:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Prorrateo_Sin_Titulares:
  # Clase `zero_divisor`: el número de titulares del contrato es el divisor del reparto. Con
  # 0 el módulo lo acota en 1 antes de dividir (`Integer.max of (n, 1)`, ADR 003 §4.4) y la
  # deducción del contribuyente único son los 6.000,00 euros íntegros.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.electric_vehicle_purchase_deduction = $6,000.00

#[test]
declaration scope Test_W2MU08_Vehiculos_Base_Imponible_Negativa:
  output result scope Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehiclePurchaseDeduction

scope Test_W2MU08_Vehiculos_Base_Imponible_Negativa:
  # Arts. 48.a y 50.3 LIRPF: una base imponible general negativa se conserva con su signo y
  # la suma queda por debajo de 35.000 euros: el tipo del 30 por 100 da 6.000,00 euros.
  definition result.vehicle_acquisition_value equals $20,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.vehicle_kind equals Murcia_energy_and_electric_vehicle_deductions.MurciaElectricVehicleKind { -- vehicle_category: PassengerCar -- eight_or_nine_seat_bev: false }
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $500.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_purchase_deduction = $6,000.00
```
