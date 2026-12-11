> Using Aragon_birth_and_disability_deductions
> Using Fiscal_types

# Tests de frontera — W2-AR-02. Deducciones por nacimiento o adopción del tercer hijo (art. 110-2) y por discapacidad de los hijos (art. 110-3)

Los dos umbrales en dinero del ticket —21.000,00 euros en declaración individual y 35.000,00 en
conjunta— se prueban en `u - 0,01`, `u` y `u + 0,01` sobre la magnitud que la letra b) del art. 110-2
compara: la suma de las bases imponibles general y del ahorro menos el mínimo del contribuyente y el
mínimo por descendientes. Como «no sea superior a» es `<=` (ADR 003 §1.1), el importe exacto del
umbral da la cuantía de 600 euros y es el céntimo siguiente —`u + 0,01`— el que la deja en 500; el
punto `u - 0,01` se incluye para fijar que el lado de dentro también concede la cuantía reforzada.

En todos los casos se entrega `taxpayer_personal_allowance = $5,550.00` (art. 57.1 LIRPF) y
`descendants_allowance = $0.00`, de modo que la magnitud comparada es la base imponible general
menos 5.550,00 euros.

| Umbral del art. 110-2.b) | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| Declaración individual | $20,999.99 | $21,000.00 | $21,000.01 |
| Declaración conjunta | $34,999.99 | $35,000.00 | $35,000.01 |

El tercer umbral del ticket, «33 %», es una frontera de enumeración y no de
importe (`Fiscal_types.DisabilityLevel`: `None`, `Between33And65` y `AtLeast65`), así que se prueba
con los tres constructores y no con céntimos.

Las cuantías fijas de los arts. 110-2, 110-3, 160-2.1 y 160-2.2 se contrastan al céntimo: 500 y 600
euros por hijo en el régimen general, 600 y 720 en el diferenciado, y 200 y 240 euros por hijo con
discapacidad. El prorrateo «por partes iguales» de la letra c) y del párrafo tercero se prueba con
divisores distintos por hijo (600 ÷ 1 + 600 ÷ 2 + 600 ÷ 3 = 1.100,00 euros) y con la suma que
delata el redondeo por sumando (tres hijos de 500 euros compartidos por tres contribuyentes:
166,67 × 3 = 500,01 euros, no 500,00).

Las tres clases de entrada del ticket se cubren al final: `zero_divisor` con un hijo cuyo número de
contribuyentes es 0 —precondición «>= 1» del llamador, acotada con `Integer.max`—, `negative_money`
con una base del ahorro y una base general negativas, y `empty_and_singleton_list` con la lista
vacía y con listas de un solo elemento en los dos *scope*.

Los importes esperados están calculados a mano desde el texto de los artículos, sin ejecutar el
módulo.

## 1. Art. 110-2.b). Límite de renta en declaración individual: 21.000,00 euros

```catala
#[test]
declaration scope Test_W2AR02_Coder_Individual_En_El_Umbral:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Individual_En_El_Umbral:
  # Frontera superior del art. 110-2.b): 26.550,00 + 0,00 − 5.550,00 = 21.000,00 euros, que «no es
  # superior a 21.000 euros», así que cada hijo vale 600 euros: 600,00 × 2 = 1.200,00.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $26,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Individual_Umbral_Menos_Un_Centimo:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Individual_Umbral_Menos_Un_Centimo:
  # 26.549,99 + 0,00 − 5.550,00 = 20.999,99 euros, dentro del límite: 600,00 × 2 = 1.200,00.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $26,549.99
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Individual_Umbral_Mas_Un_Centimo:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Individual_Umbral_Mas_Un_Centimo:
  # 26.550,01 + 0,00 − 5.550,00 = 21.000,01 euros: un céntimo por encima del límite individual, de
  # modo que la letra b) no aplica y cada hijo se queda en los 500 euros de la letra a):
  # 500,00 × 2 = 1.000,00.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $26,550.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Individual_Muy_Por_Encima_Del_Umbral:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Individual_Muy_Por_Encima_Del_Umbral:
  # 35.550,00 + 0,00 − 5.550,00 = 30.000,00 euros: por debajo de los 35.000 de la declaración
  # conjunta y por encima de los 21.000 de la individual, así que la modalidad individual se queda
  # con la cuantía general (500,00 × 1 = 500,00). Es el caso que distingue los dos umbrales.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $35,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $500.00
```

## 2. Art. 110-2.b). Límite de renta en declaración conjunta: 35.000,00 euros

```catala
#[test]
declaration scope Test_W2AR02_Coder_Conjunta_En_El_Umbral:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Conjunta_En_El_Umbral:
  # 40.550,00 + 0,00 − 5.550,00 = 35.000,00 euros, exactamente el umbral de la declaración
  # conjunta: cada hijo vale 600 euros y dos hijos dan 1.200,00.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $40,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Conjunta_Umbral_Menos_Un_Centimo:
  # 40.549,99 + 0,00 − 5.550,00 = 34.999,99 euros, dentro del límite conjunto: 600,00 × 1 = 600,00.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $40,549.99
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Conjunta_Umbral_Mas_Un_Centimo:
  # 40.550,01 + 0,00 − 5.550,00 = 35.000,01 euros: fuera del límite conjunto, cuantía general de
  # 500,00 por hijo y dos hijos dan 1.000,00.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $40,550.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Conjunta_Treinta_Mil_Si_Cumple:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Conjunta_Treinta_Mil_Si_Cumple:
  # 35.550,00 + 0,00 − 5.550,00 = 30.000,00 euros: con 30.000 euros la declaración conjunta sí está
  # dentro de los 35.000 del art. 110-2.b) —la individual, con la misma cifra, no— y cada hijo vale
  # 600 euros: 600,00 × 1 = 600,00.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $35,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```

## 3. Arts. 110-2.b), 160-2.1 y 160-2.2. Régimen de fiscalidad diferenciada

```catala
#[test]
declaration scope Test_W2AR02_Coder_Diferenciada_Individual_En_El_Umbral:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Diferenciada_Individual_En_El_Umbral:
  # Art. 160-2.1 con el límite del art. 110-2.b) cumplido: 600 × 1,2 = 720 euros por hijo, y dos
  # hijos dan 1.440,00.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $26,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.third_or_later_child_deduction = $1,440.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Diferenciada_Individual_Sin_Limite:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Diferenciada_Individual_Sin_Limite:
  # Art. 160-2.1 sobre la cuantía de la letra a), sin el límite de renta: 500 × 1,2 = 600 euros por
  # hijo, y dos hijos dan 1.200,00. Es la cuarta cifra del cuadro del Manual de Renta 2025.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $26,550.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.third_or_later_child_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Diferenciada_Conjunta_En_El_Umbral:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Diferenciada_Conjunta_En_El_Umbral:
  # 35.000,00 euros exactos del umbral conjunto con el régimen diferenciado: 600 × 1,2 = 720,00.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $40,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals true
  assertion result.third_or_later_child_deduction = $720.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Diferenciada_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Diferenciada_Conjunta_Umbral_Mas_Un_Centimo:
  # 35.000,01 euros: fuera del límite conjunto y con el régimen diferenciado, 500 × 1,2 = 600,00.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $40,550.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals true
  assertion result.third_or_later_child_deduction = $600.00
```

## 4. Art. 110-2.c), párrafo segundo. Prorrateo por hijo y por partes iguales

```catala
#[test]
declaration scope Test_W2AR02_Coder_Prorrateo_Distinto_Por_Hijo:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Prorrateo_Distinto_Por_Hijo:
  # El prorrateo es por hijo, no del total: con la cuantía reforzada (600 euros) y tres hijos
  # compartidos por 1, 2 y 3 contribuyentes, 600 ÷ 1 + 600 ÷ 2 + 600 ÷ 3 = 600,00 + 300,00 + 200,00
  # = 1.100,00 euros. Repartir los 1.800 euros del total entre los tres daría otra cifra.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 2 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 3 }]
  definition result.general_tax_base equals $26,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Prorrateo_Redondeo_Por_Sumando:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Prorrateo_Redondeo_Por_Sumando:
  # Redondeo único por sumando (ADR 003 §3.d.1 y §4.1): 500 ÷ 3 = 166,666… → 166,67 euros por hijo
  # y 166,67 × 3 = 500,01 euros. Una sola conversión del total daría 500,00; el ADR fija el redondeo
  # en cada sumando, que es el importe que reclama cada contribuyente.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 3 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 3 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 3 }]
  definition result.general_tax_base equals $26,550.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $500.01
```

## 5. Art. 110-3 y art. 160-2.2. Hijos con discapacidad igual o superior al 33 por 100

```catala
#[test]
declaration scope Test_W2AR02_Coder_Discapacidad_En_El_33_Por_Ciento:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction

scope Test_W2AR02_Coder_Discapacidad_En_El_33_Por_Ciento:
  # Frontera inferior del art. 110-3: «igual o superior al 33 por 100» es `Between33And65`, el
  # primer valor de `DisabilityLevel` que acredita el grado. Un hijo y un contribuyente: 200,00.
  definition result.children_with_disability equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Discapacidad_Sin_Grado_Reconocido:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction

scope Test_W2AR02_Coder_Discapacidad_Sin_Grado_Reconocido:
  # Frontera inferior del 33 por 100 por debajo: un grado inferior al 33 no da derecho a la
  # deducción, así que el hijo con `None` no aporta sumando y el resultado es $0.00.
  definition result.children_with_disability equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Discapacidad_Igual_O_Superior_Al_65:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction

scope Test_W2AR02_Coder_Discapacidad_Igual_O_Superior_Al_65:
  # El art. 110-3 no distingue grados por encima del 33 por 100: `AtLeast65` cobra los mismos 200
  # euros y no se duplica.
  definition result.children_with_disability equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: AtLeast65 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Discapacidad_Diferenciada:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction

scope Test_W2AR02_Coder_Discapacidad_Diferenciada:
  # Art. 160-2.2: 200 × 1,2 = 240 euros por hijo con el régimen de fiscalidad diferenciada.
  # Compatible con la del art. 110-2 (art. 110-3), así que el llamador suma las dos.
  definition result.children_with_disability equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.disabled_child_birth_deduction = $240.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Discapacidad_Varios_Hijos_Y_Prorrateo:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction

scope Test_W2AR02_Coder_Discapacidad_Varios_Hijos_Y_Prorrateo:
  # Art. 110-3, párrafo tercero: solo aportan sumando los hijos con grado reconocido. Con un hijo de
  # 33 a 65 compartido por un contribuyente, otro de 65 o más compartido por dos y un tercero sin
  # grado: 200 ÷ 1 + 200 ÷ 2 = 300,00 euros. Redondeo por sumando: 100,00 exactos en el segundo.
  definition result.children_with_disability equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 1 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: AtLeast65 -- taxpayers_sharing_deduction: 2 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 3 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Discapacidad_Redondeo_Por_Sumando:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction

scope Test_W2AR02_Coder_Discapacidad_Redondeo_Por_Sumando:
  # Dos hijos con grado compartidos por tres contribuyentes cada uno: 200 ÷ 3 = 66,666… → 66,67 y
  # 66,67 × 2 = 133,34 euros (ADR 003 §3.d.1 y §4.1).
  definition result.children_with_disability equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 3 };
     Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: AtLeast65 -- taxpayers_sharing_deduction: 3 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $133.34
```

## 6. Clases de entrada del ticket

```catala
#[test]
declaration scope Test_W2AR02_Coder_Tercer_Hijo_Lista_Vacia:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Tercer_Hijo_Lista_Vacia:
  # Clase `empty_and_singleton_list`, extremo vacío: sin hijos terceros o sucesivos no hay sumando
  # y `Money.sum` de una lista vacía es cero, así que la salida es $0.00 sin regla aparte.
  definition result.children_from_third_onward equals []
  definition result.general_tax_base equals $26,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Discapacidad_Lista_Vacia:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction

scope Test_W2AR02_Coder_Discapacidad_Lista_Vacia:
  # Clase `empty_and_singleton_list`, extremo vacío del segundo *scope*: con el régimen diferenciado
  # aplicable pero sin hijos, la deducción es $0.00.
  definition result.children_with_disability equals []
  definition result.differentiated_taxation_regime equals true
  assertion result.disabled_child_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Tercer_Hijo_Sin_Contribuyentes_Acotado_A_Uno:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Tercer_Hijo_Sin_Contribuyentes_Acotado_A_Uno:
  # Clase `zero_divisor`: el número de contribuyentes con derecho a la deducción de ese hijo es 0,
  # fuera de la precondición «>= 1» del dato congelado. El módulo acota el divisor a 1 antes de
  # dividir (ADR 003 §4.4) y los 600 euros recaen enteros sobre el contribuyente. Es además la
  # lista de un solo elemento de la clase `empty_and_singleton_list`.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 0 }]
  definition result.general_tax_base equals $26,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Discapacidad_Sin_Contribuyentes_Acotado_A_Uno:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction

scope Test_W2AR02_Coder_Discapacidad_Sin_Contribuyentes_Acotado_A_Uno:
  # Clase `zero_divisor` en el segundo *scope* y lista de un solo elemento: con 0 contribuyentes el
  # divisor se acota a 1 y los 200 euros no se pierden.
  definition result.children_with_disability equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: AtLeast65 -- taxpayers_sharing_deduction: 0 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Base_Del_Ahorro_Negativa:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Base_Del_Ahorro_Negativa:
  # Clase `negative_money`: la base del ahorro entra en negativo (art. 50.3 LIRPF, ADR 003 §4.1) y
  # el módulo la conserva con su signo: 26.550,00 − 5.000,00 − 5.550,00 = 16.000,00 euros, dentro
  # del límite individual, de modo que el hijo vale 600,00 y la salida no baja de cero.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $26,550.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Base_Imponible_Negativa:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Base_Imponible_Negativa:
  # Clase `negative_money` con las dos bases en negativo (art. 48.a LIRPF): −1.000,00 + 0,00 −
  # 5.550,00 = −6.550,00 euros, muy por debajo del umbral, así que el hijo vale 600,00 euros. La
  # deducción nunca es negativa aunque la base lo sea (ADR 003 §4.1).
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$0.01
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
  assertion result.third_or_later_child_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Descendientes_Con_Minimo:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Descendientes_Con_Minimo:
  # Art. 110-2.b): el mínimo por descendientes también se resta. Con 26.550,00 de base general,
  # 5.550,00 de mínimo del contribuyente y 1.000,00 de mínimo por descendientes la cantidad es
  # 20.000,00 euros, dentro del límite: 600,00 euros por hijo.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $26,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AR02_Coder_Descendientes_Con_Minimo_Fuera_Del_Limite:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction

scope Test_W2AR02_Coder_Descendientes_Con_Minimo_Fuera_Del_Limite:
  # El mismo mínimo por descendientes con una base 21.000,00 euros mayor: 47.550,00 + 0,00 −
  # 5.550,00 − 1.000,00 = 41.000,00 euros, fuera del límite individual, de modo que el hijo se queda
  # en 500,00 euros.
  definition result.children_from_third_onward equals
    [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $47,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $500.00
```
