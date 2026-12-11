> Using BalearicIslands_birth_and_adoption_deductions
> Using Fiscal_types

# Tests de frontera — W2-IB-12. Deducción por nacimiento (art. 6 ter) y deducción por adopción
# (art. 6 quater)

Los cuatro límites de renta de los dos artículos se prueban en `u-0.01`, `u` y `u+0.01`: 52.800 y
84.480 euros del art. 6 ter.3.b) y su incremento del 20 % (63.360 y 101.376), y 33.000 y 52.800
euros del art. 6 quater.5 y su incremento del 20 % (39.600 y 63.360). Las dos bases de la deducción
—la imponible general y la del ahorro— se prueban en `$0` y `$0.01`. El 50 % del art. 6 ter.3.b),
párrafo tercero, y del art. 6 ter.4 no es un umbral monetario sino una fracción legal fija: se fija
en su valor exacto y en las dos combinaciones que la hacen cambiar de lado (por encima del límite
sí/no, dos progenitores en individual sí/no).

Los importes esperados están calculados a mano desde el texto de los dos artículos, sin ejecutar el
módulo. La cadena del nacimiento es `cuantía del orden × (1 o 0,5 por el límite de renta) × (1 o
0,5 por los dos progenitores)`; la de la adopción es `cuantía del orden ÷ contribuyentes con
derecho`, sin deducción por encima del límite. Las cuantías por orden son las de la redacción de la
disposición final 67.11 de la Ley 4/2026: 900, 1.200, 1.500 y 1.800 euros.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con bases imponibles
negativas que se conservan con su signo (arts. 48.a y 50.3 LIRPF; ADR 003 §4.1) —una base negativa
está holgadamente dentro del límite y no recorta la deducción— y con la base del ahorro también
negativa; y `zero_divisor`, con cero y menos uno en `taxpayers_sharing_deduction`, que el
`Integer.max of (n, 1)` del art. 6 quater.3 convierte en un reparto por uno sin dividir por cero
(ADR 003 §4.4).

## Artículo 6 ter. Deducción por nacimiento

```catala
#[test]
declaration scope Test_W2IB12_Birth_Base_Cero:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Base_Cero:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Base imponible total `$0`: el límite de 52.800 euros se cumple con holgura y la deducción del primer hijo es la cuantía entera de la letra a).
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Base_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Base_Un_Centimo:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Un céntimo de base imponible general: el límite `<= 52.800` se cumple y la cuantía no cambia.
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Base_General_Negativa:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Base_General_Negativa:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Una base imponible general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF; ADR 003 §4.1): la suma queda en -1.000,00, muy por debajo del límite, y la deducción es la entera.
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Individual_Menos_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Individual_Menos_Un_Centimo:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Un céntimo por debajo del límite del art. 6 ter.3.b) en tributación individual (52.800): la deducción es el 100 % de la cuantía, no el 50 %.
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Individual_Exacto:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Individual_Exacto:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # «No supere» es `<=` (ADR 003 §1.1): 52.800,00 euros exactos dan derecho a la deducción entera.
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Individual_Mas_Un_Centimo:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Art. 6 ter.3.b), párrafo tercero: por encima del límite «tendrán derecho a aplicar el 50 % de la deducción correspondiente»; 50 % de 900 son 450.
  assertion result.birth_deduction = $450.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Sobre_La_Suma_De_Las_Dos_Bases:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Sobre_La_Suma_De_Las_Dos_Bases:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # El límite se aplica sobre la «base imponible total»: 40.000,00 + 12.800,00 = 52.800,00 exactos, dentro del límite individual.
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Sobre_La_Suma_Mas_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Sobre_La_Suma_Mas_Un_Centimo:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.01
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Un céntimo más en la base del ahorro (52.800,01) supera el límite: la deducción se reduce a la mitad.
  assertion result.birth_deduction = $450.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Base_Ahorro_Negativa:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Base_Ahorro_Negativa:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals -$0.02
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # La base del ahorro negativa se conserva con su signo: 52.800,01 - 0,02 = 52.799,99 vuelve a estar dentro del límite y recupera el 100 % de la cuantía (ADR 003 §4.1).
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Familia_Numerosa_Individual_Menos_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Familia_Numerosa_Individual_Menos_Un_Centimo:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $63,359.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Familias numerosas o monoparentales del art. 7.7 de la Ley 8/2018: 52.800 × 1,2 = 63.360 euros de límite. Un céntimo por debajo, deducción entera.
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Familia_Numerosa_Individual_Exacto:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Familia_Numerosa_Individual_Exacto:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $63,360.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # El límite incrementado en un 20 % es exactamente 63.360,00 euros: «no supere» lo admite (ADR 003 §1.1).
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Familia_Numerosa_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Familia_Numerosa_Individual_Mas_Un_Centimo:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $63,360.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Superado el límite incrementado (63.360,00) la deducción se queda en el 50 %: 450,00.
  assertion result.birth_deduction = $450.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Conjunto_Menos_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Conjunto_Menos_Un_Centimo:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $84,479.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  # Límite de la tributación conjunta (84.480) menos un céntimo: deducción entera.
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Conjunto_Exacto:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Conjunto_Exacto:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $84,480.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  # «No supere» el límite de 84.480 euros de la tributación conjunta: el valor exacto da derecho a la cuantía entera (ADR 003 §1.1).
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Conjunto_Mas_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Conjunto_Mas_Un_Centimo:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $84,480.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  # Superado el límite conjunto, el 50 % de la cuantía del primer hijo: 450,00.
  assertion result.birth_deduction = $450.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Familia_Numerosa_Conjunto_Menos_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Familia_Numerosa_Conjunto_Menos_Un_Centimo:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $101,375.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  # 84.480 × 1,2 = 101.376 euros de límite en conjunta para familias numerosas o monoparentales; un céntimo menos, deducción entera.
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Familia_Numerosa_Conjunto_Exacto:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Familia_Numerosa_Conjunto_Exacto:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $101,376.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  # El límite incrementado en conjunta es exactamente 101.376,00 euros y se cumple con el valor exacto.
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Limite_Familia_Numerosa_Conjunto_Mas_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Limite_Familia_Numerosa_Conjunto_Mas_Un_Centimo:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $101,376.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  # Superado el límite incrementado en conjunta, la deducción del primer hijo se reduce al 50 %: 450,00.
  assertion result.birth_deduction = $450.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Segundo_Hijo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Segundo_Hijo:
  definition result.newborn_child_order equals 2
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Art. 6 ter.1.b): «Por el segundo hijo o hija: 1.200 euros».
  assertion result.birth_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Tercer_Hijo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Tercer_Hijo:
  definition result.newborn_child_order equals 3
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Art. 6 ter.1.c): «Por el tercer hijo o hija: 1.500 euros».
  assertion result.birth_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Cuarto_Hijo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Cuarto_Hijo:
  definition result.newborn_child_order equals 4
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Art. 6 ter.1.d): «Por el cuarto hijo o hija y siguientes: 1.800 euros».
  assertion result.birth_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Septimo_Hijo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Septimo_Hijo:
  definition result.newborn_child_order equals 7
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # «Y siguientes»: a partir del cuarto la cuantía no crece y se queda en 1.800 euros.
  assertion result.birth_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Orden_Cero:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Orden_Cero:
  definition result.newborn_child_order equals 0
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Precondición del llamador (ADR 003 §4.4): sin nacimiento que ordene el hijo no hay cuantía legal en el apartado 1 y la deducción queda en `$0`.
  assertion result.birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Dos_Progenitores_Segundo_Hijo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Dos_Progenitores_Segundo_Hijo:
  definition result.newborn_child_order equals 2
  definition result.both_parents_entitled_and_separate_filing equals true
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Art. 6 ter.4: «el importe de la deducción que corresponda a cada uno de los que tienen derecho … será del 50% de este importe»: la mitad de 1.200 son 600, que es lo que declara cada progenitor.
  assertion result.birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Dos_Progenitores_Por_Encima_Del_Limite:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Dos_Progenitores_Por_Encima_Del_Limite:
  definition result.newborn_child_order equals 2
  definition result.both_parents_entitled_and_separate_filing equals true
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Las dos mitades se acumulan sobre la misma magnitud: 50 % del límite de renta y 50 % de los dos progenitores dan 1.200 × 0,5 × 0,5 = 300,00.
  assertion result.birth_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2IB12_Birth_Ayuda_Autonomica_Percibida:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_W2IB12_Birth_Ayuda_Autonomica_Percibida:
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals true
  # Art. 6 ter.8: la deducción «será incompatible con la percepción de ayudas y prestaciones públicas … por causa de nacimiento»; con la ayuda percibida no se deduce nada.
  assertion result.birth_deduction = $0.00
```

## Artículo 6 quater. Deducción por adopción

```catala
#[test]
declaration scope Test_W2IB12_Adoption_Base_Cero:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Base_Cero:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Base imponible total `$0`: el límite de 33.000 euros del art. 6 quater.5 se cumple y la adopción del primer hijo da la cuantía entera, 900 euros.
  assertion result.adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Base_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Base_Un_Centimo:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Un céntimo de base imponible general sigue dentro del límite de 33.000 y no altera la cuantía.
  assertion result.adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Base_Negativa:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Base_Negativa:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$2,000.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Las dos bases negativas se conservan con su signo (arts. 48.a y 50.3 LIRPF; ADR 003 §4.1): la suma es -3.000,00, dentro del límite, y la deducción es la entera.
  assertion result.adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Limite_Individual_Menos_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Limite_Individual_Menos_Un_Centimo:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Un céntimo por debajo de los 33.000 euros del art. 6 quater.5 en individual: deducción entera.
  assertion result.adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Limite_Individual_Exacto:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Limite_Individual_Exacto:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # «No supere» es `<=` (ADR 003 §1.1): 33.000,00 euros exactos dan derecho a la deducción.
  assertion result.adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Limite_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Limite_Individual_Mas_Un_Centimo:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # El art. 6 quater.5 no prevé la reducción a la mitad del art. 6 ter.3.b): superado el límite, la deducción por adopción es cero.
  assertion result.adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Limite_Familia_Numerosa_Individual_Menos_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Limite_Familia_Numerosa_Individual_Menos_Un_Centimo:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $39,599.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # 33.000 × 1,2 = 39.600 euros de límite para familias numerosas o monoparentales en tributación individual; un céntimo menos, deducción entera.
  assertion result.adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Limite_Familia_Numerosa_Individual_Exacto:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Limite_Familia_Numerosa_Individual_Exacto:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $39,600.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # El límite incrementado en un 20 % es exactamente 39.600,00 euros y admite el valor exacto (ADR 003 §1.1).
  assertion result.adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Limite_Familia_Numerosa_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Limite_Familia_Numerosa_Individual_Mas_Un_Centimo:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $39,600.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Superado el límite incrementado, la adopción no da deducción: 0,00 euros, sin reducción a la mitad.
  assertion result.adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Limite_Conjunto_Menos_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Limite_Conjunto_Menos_Un_Centimo:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  # Un céntimo por debajo de los 52.800 euros del art. 6 quater.5 en tributación conjunta: deducción entera.
  assertion result.adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Limite_Conjunto_Exacto:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Limite_Conjunto_Exacto:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  # El límite conjunto del art. 6 quater.5 es 52.800,00 euros exactos y se cumple con el valor exacto.
  assertion result.adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Limite_Conjunto_Mas_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Limite_Conjunto_Mas_Un_Centimo:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  # Superado el límite conjunto, la deducción por adopción es cero.
  assertion result.adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Limite_Familia_Numerosa_Conjunto_Menos_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Limite_Familia_Numerosa_Conjunto_Menos_Un_Centimo:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $63,359.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  # 52.800 × 1,2 = 63.360 euros de límite en conjunta para familias numerosas o monoparentales; un céntimo menos, deducción entera.
  assertion result.adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Limite_Familia_Numerosa_Conjunto_Exacto:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Limite_Familia_Numerosa_Conjunto_Exacto:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $63,360.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  # El límite conjunto incrementado es exactamente 63.360,00 euros y admite el valor exacto.
  assertion result.adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Limite_Familia_Numerosa_Conjunto_Mas_Un_Centimo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Limite_Familia_Numerosa_Conjunto_Mas_Un_Centimo:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $63,360.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  # Superado el límite conjunto incrementado, la deducción por adopción es cero.
  assertion result.adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Segundo_Hijo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Segundo_Hijo:
  definition result.adopted_child_order equals 2
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Art. 6 quater.1.b): «Por el segundo hijo o hija: 1.200 euros».
  assertion result.adoption_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Tercer_Hijo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Tercer_Hijo:
  definition result.adopted_child_order equals 3
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Art. 6 quater.1.c): «Por el tercer hijo o hija: 1.500 euros».
  assertion result.adoption_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Cuarto_Hijo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Cuarto_Hijo:
  definition result.adopted_child_order equals 4
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Art. 6 quater.1.d): «Por el cuarto hijo o hija y siguientes: 1.800 euros».
  assertion result.adoption_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Prorrateo_Dos_Contribuyentes_Primer_Hijo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Prorrateo_Dos_Contribuyentes_Primer_Hijo:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 2
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Art. 6 quater.3: «el importe se prorrateará entre estos a partes iguales»; 900 ÷ 2 = 450,00 euros.
  assertion result.adoption_deduction = $450.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Prorrateo_Cuatro_Contribuyentes_Tercer_Hijo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Prorrateo_Cuatro_Contribuyentes_Tercer_Hijo:
  definition result.adopted_child_order equals 3
  definition result.taxpayers_sharing_deduction equals 4
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Partes iguales entre cuatro: 1.500 ÷ 4 = 375,00 euros, con una sola conversión a `money` y sin fracción de céntimo.
  assertion result.adoption_deduction = $375.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Divisor_Cero:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Divisor_Cero:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 0
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Cero contribuyentes con derecho es un dato fuera de dominio: el divisor se blinda con `Integer.max of (n, 1)` (ADR 003 §4.4) y el reparto por uno deja la cuantía entera, 900 euros, sin dividir por cero.
  assertion result.adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Divisor_Negativo:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Divisor_Negativo:
  definition result.adopted_child_order equals 2
  definition result.taxpayers_sharing_deduction equals -1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  # Un número negativo de contribuyentes también es un dato fuera de dominio: `Integer.max of (n, 1)` lo lleva a uno y la cuantía del segundo hijo no se reparte (1.200 euros).
  assertion result.adoption_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_W2IB12_Adoption_Ayuda_Autonomica_Percibida:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_W2IB12_Adoption_Ayuda_Autonomica_Percibida:
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals true
  # Art. 6 quater.8: «esta deducción es incompatible con la percepción de ayudas y prestaciones públicas … por causa de nacimiento»; con la ayuda percibida, 0,00 euros aunque se cumpla el límite.
  assertion result.adoption_deduction = $0.00
```
