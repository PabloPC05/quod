> Using Murcia_birth_and_disability_deductions
> Using Fiscal_types

# Tests de frontera — W2-MU-11. Deducción por nacimiento o adopción (art. 1.Nueve) y deducción para contribuyentes con discapacidad (art. 1.Diez)

Los umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01` sobre la magnitud que
compara cada artículo, la suma de la base imponible general y de la base imponible del ahorro
(arts. 48 y 49 LIRPF). Como «no supere» y «no sea superior a» son `<=` (ADR 003 §1.1), el importe
exacto del umbral da derecho a la deducción y es el céntimo siguiente —`u + 0,01`— el que la deja en
cero; el punto `u - 0,01` fija que el lado de dentro también concede la deducción.

| Umbral | Artículo | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- | :--- |
| $30,000.00 | 1.Nueve.2, declaración individual | $29,999.99 | $30,000.00 | $30,000.01 |
| $50,000.00 | 1.Nueve.2, declaración conjunta | $49,999.99 | $50,000.00 | $50,000.01 |
| $40,000.00 | 1.Diez.2, individual o conjunta | $39,999.99 | $40,000.00 | $40,000.01 |

El cuarto umbral, «33 %», es una frontera de enumeración y no de importe
(`Fiscal_types.DisabilityLevel`: `None`, `Between33And65` y `AtLeast65`), así que se prueba con los
tres constructores y no con céntimos.

Las cuantías fijas de los arts. 1.Nueve.1 y 1.Diez.1 se contrastan al céntimo: 100, 200 y 300 euros
según el orden del hijo, y 150 euros para el contribuyente con discapacidad. El reparto «por mitad»
del art. 1.Nueve.3 se prueba con un divisor de dos (300 ÷ 2 = 150,00) y con uno de tres
(100 ÷ 3 = 33,33), donde el céntimo se fija en la única conversión a `money` (ADR 003 §3.d.1).

Las dos clases de entrada del ticket se cubren al final: `zero_divisor` con
`taxpayers_sharing_deduction = 0` —precondición entero ≥ 1 del llamador, acotada con `Integer.max`—
y `negative_money` con una base general y una base del ahorro negativas en los dos *scope*. El punto
`$0` se prueba en `$0,00` y en `$0,01`.

Los importes esperados están calculados a mano desde el texto de los dos artículos, sin ejecutar el
módulo.

## 1. Art. 1.Nueve.2. Límite de base imponible en declaración individual: 30.000,00 euros

```catala
#[test]
declaration scope Test_W2MU11_Coder_Individual_Umbral_Menos_Un_Centimo:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Individual_Umbral_Menos_Un_Centimo:
  # 29.999,99 + 0,00 = 29.999,99 euros, por debajo del umbral individual del art. 1.Nueve.2: el
  # primer hijo vale 100,00 euros.
  definition result.child_birth_order equals 1
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Individual_En_El_Umbral:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Individual_En_El_Umbral:
  # Frontera del art. 1.Nueve.2 en declaración individual: 30.000,00 + 0,00 = 30.000,00 euros, que
  # «no supera» el umbral, así que la deducción del primer hijo se aplica: 100,00 euros.
  definition result.child_birth_order equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Individual_Umbral_Mas_Un_Centimo:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Individual_Umbral_Mas_Un_Centimo:
  # 30.000,01 + 0,00 = 30.000,01 euros: un céntimo por encima del umbral individual del
  # art. 1.Nueve.2, de modo que no hay deducción.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Individual_Umbral_Con_Base_Del_Ahorro:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Individual_Umbral_Con_Base_Del_Ahorro:
  # El umbral del art. 1.Nueve.2 se mide sobre la suma de las dos bases: 29.999,99 + 0,01 =
  # 30.000,00 euros exactos, dentro del límite, y el segundo hijo vale 200,00 euros. Un céntimo más
  # de base del ahorro dejaría la suma en 30.000,01 y la deducción en cero.
  definition result.child_birth_order equals 2
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $200.00
```

## 2. Art. 1.Nueve.2. Límite de base imponible en declaración conjunta: 50.000,00 euros

```catala
#[test]
declaration scope Test_W2MU11_Coder_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Conjunta_Umbral_Menos_Un_Centimo:
  # 49.999,99 + 0,00 = 49.999,99 euros, dentro del umbral conjunto del art. 1.Nueve.2: el tercer
  # hijo vale 300,00 euros.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $49,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Conjunta_En_El_Umbral:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Conjunta_En_El_Umbral:
  # Frontera del art. 1.Nueve.2 en declaración conjunta: 30.000,00 + 20.000,00 = 50.000,00 euros
  # exactos, dentro del límite, así que el tercer hijo vale 300,00 euros. La misma suma en
  # declaración individual estaría fuera del umbral de 30.000 euros.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Conjunta_Umbral_Mas_Un_Centimo:
  # 50.000,01 + 0,00 = 50.000,01 euros: un céntimo por encima del umbral conjunto del
  # art. 1.Nueve.2 y la deducción es cero.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $50,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $0.00
```

## 3. Art. 1.Nueve.1. Cuantías por el orden del hijo

```catala
#[test]
declaration scope Test_W2MU11_Coder_Primer_Hijo:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Primer_Hijo:
  # Art. 1.Nueve.1.a): «100 euros si se trata del primer hijo».
  definition result.child_birth_order equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Segundo_Hijo:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Segundo_Hijo:
  # Art. 1.Nueve.1.b): «200 euros si se trata del segundo hijo».
  definition result.child_birth_order equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Tercer_Hijo:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Tercer_Hijo:
  # Art. 1.Nueve.1.c): «300 euros si se trata del tercer hijo o sucesivos», frontera del ordinal en
  # 3 con un céntimo de base por debajo del umbral individual.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Cuarto_Hijo:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Cuarto_Hijo:
  # Art. 1.Nueve.1.c): el tercero y los sucesivos comparten cuantía, de modo que el cuarto hijo
  # vale también 300,00 euros. Art. 1.Nueve.4: el ordinal es el de los hijos preexistentes.
  definition result.child_birth_order equals 4
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Ordinal_Fuera_De_Dominio:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Ordinal_Fuera_De_Dominio:
  # El ordinal 0 está fuera de la precondición entero ≥ 1 del contrato y se trata como primer hijo
  # (ADR 003 §4.4): 100,00 euros, nunca un importe negativo.
  definition result.child_birth_order equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $100.00
  assertion result.birth_or_adoption_deduction > -$0.01
```

## 4. Art. 1.Nueve.3. Reparto por mitad entre los declarantes con derecho

```catala
#[test]
declaration scope Test_W2MU11_Coder_Por_Mitad_Dos_Declarantes:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Por_Mitad_Dos_Declarantes:
  # Art. 1.Nueve.3: el tercer hijo se practica «por mitad en la declaración de cada uno de los
  # progenitores»: 300,00 ÷ 2 = 150,00 euros en cada declaración individual.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Por_Mitad_Tres_Declarantes:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Por_Mitad_Tres_Declarantes:
  # Reparto entre tres declarantes con derecho: 100,00 ÷ 3 = 33,333… y el único redondeo a `money`
  # deja 33,33 euros en cada declaración (ADR 003 §3.d.1), no 33,34.
  definition result.child_birth_order equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.birth_or_adoption_deduction = $33.33
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Declaracion_Conjunta_Sin_Reparto:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Declaracion_Conjunta_Sin_Reparto:
  # Art. 1.Nueve.3, último inciso: «salvo que estos tributen presentando una única declaración
  # conjunta, en cuyo caso se aplicará en la misma la totalidad del importe». El llamador entrega
  # un solo declarante con derecho y la deducción del segundo hijo se aplica entera: 200,00 euros.
  definition result.child_birth_order equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $200.00
```

## 5. Clases de entrada del ticket

```catala
#[test]
declaration scope Test_W2MU11_Coder_Divisor_Cero:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Divisor_Cero:
  # Clase `zero_divisor`: el número de declarantes con derecho es una precondición entero ≥ 1 del
  # llamador y aquí llega 0. El divisor se blinda con `Integer.max of (…, 1)`, así que no hay
  # división por cero y la deducción del tercer hijo es la cuantía íntegra: 300,00 euros.
  definition result.child_birth_order equals 3
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Bases_Negativas:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Bases_Negativas:
  # Clase `negative_money` con las dos bases en negativo (art. 48.a LIRPF): −1.000,00 + −0,01 =
  # −1.000,01 euros, muy por debajo del umbral del art. 1.Nueve.2, así que el segundo hijo vale
  # 200,00 euros. La base conserva su signo (ADR 003 §4.1) y la deducción nunca es negativa.
  definition result.child_birth_order equals 2
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$0.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $200.00
  assertion result.birth_or_adoption_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Bases_En_Cero:
  output result scope Murcia_birth_and_disability_deductions.MurciaBirthOrAdoptionDeduction

scope Test_W2MU11_Coder_Bases_En_Cero:
  # Punto `$0` en `$0,00` y en `$0,01`: con las dos bases a cero la suma es 0,00 euros y el primer
  # hijo vale 100,00 euros; un céntimo de base del ahorro no cambia la conclusión.
  definition result.child_birth_order equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $100.00
```

## 6. Art. 1.Diez.2. Límite de base imponible: 40.000,00 euros

```catala
#[test]
declaration scope Test_W2MU11_Coder_Discapacidad_Umbral_Menos_Un_Centimo:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction

scope Test_W2MU11_Coder_Discapacidad_Umbral_Menos_Un_Centimo:
  # 39.999,99 + 0,00 = 39.999,99 euros, dentro del umbral del art. 1.Diez.2: la deducción es de
  # 150,00 euros.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Discapacidad_En_El_Umbral:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction

scope Test_W2MU11_Coder_Discapacidad_En_El_Umbral:
  # Frontera del art. 1.Diez.2: 30.000,00 + 10.000,00 = 40.000,00 euros exactos, que «no es
  # superior a 40.000 euros», así que la deducción se aplica: 150,00 euros.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Discapacidad_Umbral_Mas_Un_Centimo:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction

scope Test_W2MU11_Coder_Discapacidad_Umbral_Mas_Un_Centimo:
  # 40.000,01 + 0,00 = 40.000,01 euros: un céntimo por encima del umbral del art. 1.Diez.2, de modo
  # que la deducción es cero aunque el grado sea el máximo.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $0.00
```

## 7. Art. 1.Diez.1. Frontera de enumeración del 33 % y cuantía

```catala
#[test]
declaration scope Test_W2MU11_Coder_Discapacidad_Grado_33:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction

scope Test_W2MU11_Coder_Discapacidad_Grado_33:
  # «igual o superior al 33 %» es `DisabilityLevel` distinto de `None`: el tramo inferior, que
  # empieza en el 33 % exacto, da derecho a los 150,00 euros.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Discapacidad_Grado_65:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction

scope Test_W2MU11_Coder_Discapacidad_Grado_65:
  # El grado igual o superior al 65 % da la misma cuantía: el art. 1.Diez.1 no la gradúa.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Discapacidad_Sin_Grado:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction

scope Test_W2MU11_Coder_Discapacidad_Sin_Grado:
  # Por debajo del 33 % (`None`) no hay derecho aunque la base imponible esté muy por debajo del
  # umbral del art. 1.Diez.2.
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.taxpayer_disability_deduction = $0.00
```

## 8. Clases de entrada del ticket en el segundo *scope*

```catala
#[test]
declaration scope Test_W2MU11_Coder_Discapacidad_Bases_Negativas:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction

scope Test_W2MU11_Coder_Discapacidad_Bases_Negativas:
  # Clase `negative_money` en el art. 1.Diez.2: −900,00 + −0,01 = −900,01 euros, dentro del umbral,
  # de modo que la deducción es de 150,00 euros. La base conserva su signo (ADR 003 §4.1) y la
  # deducción no se vuelve negativa.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals -$900.00
  definition result.savings_tax_base equals -$0.01
  assertion result.taxpayer_disability_deduction = $150.00
  assertion result.taxpayer_disability_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2MU11_Coder_Discapacidad_Bases_En_Cero:
  output result scope Murcia_birth_and_disability_deductions.MurciaTaxpayerDisabilityDeduction

scope Test_W2MU11_Coder_Discapacidad_Bases_En_Cero:
  # Punto `$0` en `$0,00` y en `$0,01`: con las dos bases a cero la suma es 0,00 euros, dentro del
  # umbral del art. 1.Diez.2, y la deducción es de 150,00 euros.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  assertion result.taxpayer_disability_deduction = $150.00
```
