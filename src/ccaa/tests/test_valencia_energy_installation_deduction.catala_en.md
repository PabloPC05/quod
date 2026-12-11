> Using Valencia_energy_installation_deduction

# Tests de frontera — W2-CV-12. Deducción por instalaciones de autoconsumo y de energía renovable en la vivienda (art. 4.Uno.o)

El único umbral en dinero del ticket, la base máxima anual de 8.800 euros, se prueba en `u-0.01`
(8.799,99), `u` (8.800,00) y `u+0.01` (8.800,01), y la base de la deducción en `$0` y `$0.01`. Los dos
porcentajes —el 40 % de la vivienda habitual y el 20 % de la segunda residencia— son coeficientes y no
umbrales: se prueban por el importe que producen (400,00 euros sobre 1.000,00 y 200,00 euros sobre los
mismos 1.000,00), porque la segunda residencia sustituye al 40 % y no se acumula con él.

Los tres puntos del umbral dejan la deducción en el mismo importe de 3.520,00 euros, y eso no es un
error de la prueba: el 40 % de 8.799,99 son 3.519,996 y el redondeo único de la conversión a `money`
los lleva a 3.520,00, mientras que el 40 % de 8.800,01 queda acotado en los mismos 8.800,00 euros de
base. El tope se comprueba además por el lado en que muerde de verdad: el caso de 20.000,00 euros de
inversión devuelve 1.760,00 al 20 % y no los 4.000,00 de la base sin acotar. La base acotada no se
puede afirmar directamente porque la `catala-metadata` congelada la declara `internal` y un test solo
lee las salidas del `scope`; por eso el orden de las operaciones del párrafo —restar la subvención y
acotar después— se discrimina con un caso cuyo resultado cambia si se invierte: 10.000,00 euros de
inversión con 1.500,00 de subvención dan 3.400,00 y no los 2.920,00 de acotar primero.

La clase de entrada que el ticket declara, `negative_money`, se cubre con una inversión negativa, que
el módulo deja en una deducción de `$0` porque el importe de una deducción en cuota nunca es negativo
(ADR 003 §4.1). La segunda frontera del `$0`, el céntimo de base, se prueba en la vivienda habitual.

Los importes esperados están calculados a mano desde el art. 4.Uno.o) de la Ley 13/1997, sin ejecutar
el módulo. Salvo donde se dice lo contrario, la instalación no es obligatoria por el Código técnico de
la edificación y la vivienda no está subvencionada.

```catala
#[test]
declaration scope Test_W2CV12_Habitual_Base_Cero:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Habitual_Base_Cero:
  definition result.investment_amount equals $0
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0
  # Base de la deducción a cero: el 40 % de nada es nada y no hay división que blindar.
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV12_Habitual_Base_Un_Centimo:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Habitual_Base_Un_Centimo:
  definition result.investment_amount equals $0.01
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0
  # Un céntimo de base: el 40 % son 0,004 euros y el redondeo único de la conversión a `money` los
  # deja en cero céntimos.
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV12_Habitual_Porcentaje_Cuarenta:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Habitual_Porcentaje_Cuarenta:
  definition result.investment_amount equals $1,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0
  # El 40 % del párrafo primero sobre 1.000,00 euros de inversión en la vivienda habitual: 400,00.
  assertion result.energy_installation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CV12_Segunda_Residencia_Porcentaje_Veinte:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Segunda_Residencia_Porcentaje_Veinte:
  definition result.investment_amount equals $1,000.00
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0
  # La segunda residencia sustituye el 40 % por el 20 %: los mismos 1.000,00 euros dan 200,00 y no
  # 400,00, y no se acumulan los dos porcentajes.
  assertion result.energy_installation_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CV12_Base_Maxima_U_Menos:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Base_Maxima_U_Menos:
  definition result.investment_amount equals $8,799.99
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0
  # u-0.01 del tope de 8.800 euros: la base no está acotada y el 40 % de 8.799,99 son 3.519,996,
  # que el redondeo único lleva a 3.520,00.
  assertion result.energy_installation_deduction = $3,520.00
```

```catala
#[test]
declaration scope Test_W2CV12_Base_Maxima_U:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Base_Maxima_U:
  definition result.investment_amount equals $8,800.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0
  # u del tope de 8.800 euros: la base entra exacta en el máximo y el 40 % son 3.520,00.
  assertion result.energy_installation_deduction = $3,520.00
```

```catala
#[test]
declaration scope Test_W2CV12_Base_Maxima_U_Mas:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Base_Maxima_U_Mas:
  definition result.investment_amount equals $8,800.01
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0
  # u+0.01 del tope de 8.800 euros: la base sin acotar serían 8.800,01 y el máximo la devuelve a
  # 8.800,00, de modo que la deducción sigue en 3.520,00 y no en 3.520,004.
  assertion result.energy_installation_deduction = $3,520.00
```

```catala
#[test]
declaration scope Test_W2CV12_Base_Maxima_Segunda_Residencia:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Base_Maxima_Segunda_Residencia:
  definition result.investment_amount equals $20,000.00
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0
  # El tope muerde sobre una inversión muy superior —20.000,00 euros dan 8.800,00— y sobre esa base
  # acotada la segunda residencia aplica el 20 %: 1.760,00, no los 8.000,00 del 40 % sin tope.
  assertion result.energy_installation_deduction = $1,760.00
```

```catala
#[test]
declaration scope Test_W2CV12_Subvencion_Restada_De_La_Base:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Subvencion_Restada_De_La_Base:
  definition result.investment_amount equals $6,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $1,500.00
  # La parte subvencionada no da derecho a deducción: 6.000,00 menos 1.500,00 dejan 4.500,00 de base
  # y el 40 % son 1.800,00, no los 2.400,00 de la inversión íntegra.
  assertion result.energy_installation_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2CV12_Subvencion_Antes_Del_Tope:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Subvencion_Antes_Del_Tope:
  definition result.investment_amount equals $10,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $3,000.00
  # Primero se excluye la subvención y después se acota el máximo: 10.000,00 menos 3.000,00 son
  # 7.000,00, por debajo del tope, y el 40 % son 2.800,00. Acotar antes de restar daría 5.800,00 de
  # base y 2.320,00.
  assertion result.energy_installation_deduction = $2,800.00
```

```catala
#[test]
declaration scope Test_W2CV12_Subvencion_Con_La_Base_Por_Encima_Del_Tope:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Subvencion_Con_La_Base_Por_Encima_Del_Tope:
  definition result.investment_amount equals $10,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $1,500.00
  # Caso que discrimina el orden de las dos operaciones del párrafo: 10.000,00 menos 1.500,00 son
  # 8.500,00 de base neta, por debajo del tope, y el 40 % son 3.400,00. Acotar primero en 8.800,00 y
  # restar después la subvención daría 7.300,00 de base y 2.920,00.
  assertion result.energy_installation_deduction = $3,400.00
```

```catala
#[test]
declaration scope Test_W2CV12_Subvencion_Mayor_Que_La_Inversion:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Subvencion_Mayor_Que_La_Inversion:
  definition result.investment_amount equals $1,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $2,500.00
  # Una subvención superior a la inversión es un dato fuera de dominio del llamador: la base se acota
  # en cero y no hay deducción (ADR 003 §4.1 y §4.4).
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV12_Inversion_Negativa:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Inversion_Negativa:
  definition result.investment_amount equals -$1,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0
  # Clase `negative_money`: una inversión negativa fuera de dominio deja la base en cero y la
  # deducción en 0,00, nunca en una minoración negativa de la cuota (ADR 003 §4.1).
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV12_Instalacion_Obligatoria_CTE:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_W2CV12_Instalacion_Obligatoria_CTE:
  definition result.investment_amount equals $5,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals true
  definition result.public_subsidy_amount equals $0
  # «No darán derecho a practicar esta deducción aquellas instalaciones que sean de carácter
  # obligatorio en virtud de la aplicación del Real decreto 314/2006»: aunque la base sea de 5.000,00
  # euros y el 40 % sean 2.000,00, la deducción es 0,00.
  assertion result.energy_installation_deduction = $0.00
```
