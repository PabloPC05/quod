> Using CastileLaMancha_assistance_dog_deduction
> Using Fiscal_types

# Tests de frontera — W2-CM-13. Deducción por gastos veterinarios y vacunación de perros de asistencia (art. 12 nonies)

Los dos umbrales en dinero del ticket —27.000,00 euros en tributación individual y 36.000,00 en
conjunta— se prueban en `u - 0,01`, `u` y `u + 0,01` sobre la magnitud que compara el art. 12
nonies.5.d) con el art. 13.2: la suma de la base imponible general y la del ahorro. Como «no se
superen» es `<=` (ADR 003 §1.1), el importe exacto del umbral da derecho a la deducción y es el
céntimo siguiente —`u + 0,01`— el que la deja en cero; el punto `u - 0,01` se incluye para fijar que
el lado de dentro también concede la deducción.

| Umbral del art. 13.2 | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| Tributación individual | $26,999.99 | $27,000.00 | $27,000.01 |
| Tributación conjunta | $35,999.99 | $36,000.00 | $36,000.01 |

El tercer umbral del ticket, el 30 por 100 del apartado 1, no separa dos importes de gasto en un
céntimo: 100,00 ÷ 0,30 = 333,3333…, así que el tipo se prueba por la frontera en la que el porcentaje
alcanza el tope del apartado 2. El primer céntimo de gasto cuyo 30 por 100 redondea a 100,00 euros es
$333.32 —el anterior, $333.31, da 99,99— y a partir de ahí el tope recorta: $333.37 da 100,011 euros,
que sin el apartado 2 serían 100,01. Los tres puntos se prueban, y además se fijan dos importes que
discriminan el tipo exacto por debajo del tope: $300.00 da 90,00 euros (un 29 % daría 87,00 y un 31 %
daría 93,00) y $60.00 da 18,00 euros.

El tope del apartado 2 se prueba en su valor exacto —$100.00— por los dos lados: un importe que llega
justo a 100,00 euros por el 30 por 100 ($333.32 y $333.33) y dos que lo rebasarían si no existiera el
tope ($333.37, que daría 100,01, y $1,000.00, que daría 300,00).

El suelo en `$0` se fija en los dos extremos que pide el protocolo: la deducción en `$0` —gastos de
`$0.00` y también de `$0.01`, cuyo 30 por 100 es 0,003 euros y redondea a cero— y en `$0.01` —gastos
de `$0.04`, cuyo 30 por 100 es 0,012 euros—.

La clase de entrada del ticket es `negative_money` (backlog `castilla_la_mancha`, `edge_classes_strict`):
se cubren gastos negativos, que el suelo de `$0` convierte en cero, y bases imponibles negativas en las
dos bases y en las dos modalidades de tributación, que conservan su signo al sumarse y siguen cumpliendo
el límite.

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

## 1. Art. 13.2, remitido por el art. 12 nonies.5.d). Límite individual: 27.000,00 euros

```catala
#[test]
declaration scope Test_W2CM13_Coder_Individual_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Individual_Umbral_Menos_Un_Centimo:
  # 26.999,99 + 0,00 = 26.999,99 euros, dentro del límite individual del art. 13.2: el 30 por 100 de
  # 1.000,00 euros son 300,00, recortados por el tope de 100 euros del apartado 2.
  definition result.veterinary_expenses_paid equals $1,000.00
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Individual_En_El_Umbral:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Individual_En_El_Umbral:
  # 20.000,00 + 7.000,00 = 27.000,00 euros exactos: «no se superen» es `<=` (ADR 003 §1.1), así que el
  # importe exacto del umbral da derecho a la deducción.
  definition result.veterinary_expenses_paid equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Individual_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Individual_Umbral_Mas_Un_Centimo:
  # 26.000,00 + 1.000,01 = 27.000,01 euros: un céntimo por encima del límite individual deja la
  # deducción en cero aunque los gastos sean de 1.000,00 euros.
  definition result.veterinary_expenses_paid equals $1,000.00
  definition result.general_tax_base equals $26,000.00
  definition result.savings_tax_base equals $1,000.01
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```

## 2. Art. 13.2, remitido por el art. 12 nonies.5.d). Límite conjunto: 36.000,00 euros

```catala
#[test]
declaration scope Test_W2CM13_Coder_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Conjunta_Umbral_Menos_Un_Centimo:
  # 30.000,00 + 5.999,99 = 35.999,99 euros, dentro del límite conjunto del art. 13.2.
  definition result.veterinary_expenses_paid equals $200.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,999.99
  definition result.filing_mode equals Joint
  # El 30 por 100 de 200,00 euros son 60,00, por debajo del tope de 100 euros.
  assertion result.assistance_dog_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Conjunta_En_El_Umbral:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Conjunta_En_El_Umbral:
  # 30.000,00 + 6.000,00 = 36.000,00 euros exactos: el umbral conjunto da derecho a la deducción.
  definition result.veterinary_expenses_paid equals $200.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  assertion result.assistance_dog_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Conjunta_Umbral_Mas_Un_Centimo:
  # 30.000,00 + 6.000,01 = 36.000,01 euros: un céntimo por encima del límite conjunto deja la
  # deducción en cero.
  definition result.veterinary_expenses_paid equals $200.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.01
  definition result.filing_mode equals Joint
  assertion result.assistance_dog_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Conjunta_Sin_Limite_Propio_Individual:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Conjunta_Sin_Limite_Propio_Individual:
  # La modalidad de tributación elige el umbral: una base de 30.000,00 euros está fuera del límite
  # individual (27.000,00) y dentro del conjunto (36.000,00), y da 30,00 euros de deducción.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.assistance_dog_deduction = $30.00
```

## 3. Art. 12 nonies.1. El 30 por 100 y su frontera con el tope del apartado 2

```catala
#[test]
declaration scope Test_W2CM13_Coder_Tipo_Discrimina_29_y_31:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Tipo_Discrimina_29_y_31:
  # 30 por 100 de 300,00 euros = 90,00. Un 29 por 100 daría 87,00 y un 31 por 100 daría 93,00, así que
  # el caso fija el tipo del apartado 1 con independencia del tope del apartado 2.
  definition result.veterinary_expenses_paid equals $300.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $90.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Tipo_Antes_Del_Tope:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Tipo_Antes_Del_Tope:
  # 333,31 × 0,30 = 99,993 euros, que redondea a 99,99: el último céntimo de gasto cuyo 30 por 100
  # todavía no alcanza el tope del apartado 2.
  definition result.veterinary_expenses_paid equals $333.31
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Tipo_En_El_Tope:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Tipo_En_El_Tope:
  # 333,32 × 0,30 = 99,996 euros, que redondea a 100,00: el primer céntimo de gasto que alcanza el tope.
  definition result.veterinary_expenses_paid equals $333.32
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Tipo_Sobre_El_Tope:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Tipo_Sobre_El_Tope:
  # 333,37 × 0,30 = 100,011 euros, que sin el apartado 2 serían 100,01: el tope de 100 euros recorta.
  definition result.veterinary_expenses_paid equals $333.37
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```

## 4. Art. 12 nonies.2. El tope de 100 euros por contribuyente, en su valor exacto

```catala
#[test]
declaration scope Test_W2CM13_Coder_Tope_Exacto:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Tope_Exacto:
  # 333,33 × 0,30 = 99,999 euros: redondea a los 100,00 del tope, que es el importe máximo del
  # apartado 2 y no se supera.
  definition result.veterinary_expenses_paid equals $333.33
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Tope_Recorta_Un_Importe_Mayor:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Tope_Recorta_Un_Importe_Mayor:
  # 1.000,00 × 0,30 = 300,00 euros, recortados a los 100,00 del apartado 2.
  definition result.veterinary_expenses_paid equals $1,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Tope_Con_Base_Negativa:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Tope_Con_Base_Negativa:
  # La base imponible negativa se conserva con su signo (ADR 003 §4.1) y cumple el límite: −10.000,00
  # + 0,00 = −10.000,00 euros, así que el tope de 100 euros es lo único que opera.
  definition result.veterinary_expenses_paid equals $5,000.00
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```

## 5. Suelo en `$0`: gastos de cero euros y de un céntimo

```catala
#[test]
declaration scope Test_W2CM13_Coder_Gastos_Cero:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Gastos_Cero:
  # Sin gastos satisfechos en el período no hay cantidad sobre la que aplicar el 30 por 100: 0,00 euros.
  definition result.veterinary_expenses_paid equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Gastos_Un_Centimo:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Gastos_Un_Centimo:
  # 0,01 × 0,30 = 0,003 euros, que redondea al céntimo más próximo: 0,00 euros.
  definition result.veterinary_expenses_paid equals $0.01
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Gastos_Cuatro_Centimos:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Gastos_Cuatro_Centimos:
  # El primer importe de gasto cuya deducción es positiva: 0,04 × 0,30 = 0,012 euros, que redondea al
  # céntimo más próximo, 0,01 euros.
  definition result.veterinary_expenses_paid equals $0.04
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Gastos_Cero_Fuera_Del_Limite:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Gastos_Cero_Fuera_Del_Limite:
  # Las dos condiciones de cero coinciden —sin gastos y con la base imponible por encima del límite— y
  # la deducción es 0,00 euros sin que ninguna de las dos reglas entre en conflicto.
  definition result.veterinary_expenses_paid equals $0.00
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```

## 6. `negative_money`: gastos negativos y bases imponibles negativas

```catala
#[test]
declaration scope Test_W2CM13_Coder_Gastos_Negativos:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Gastos_Negativos:
  # −50,00 × 0,30 = −15,00 euros, que el suelo de `$0` convierte en cero (ADR 003 §4.1): una deducción
  # en cuota nunca es negativa. Unos gastos negativos son un dato fuera de contrato del llamador.
  definition result.veterinary_expenses_paid equals -$50.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Gastos_Negativos_Conservan_Suelo:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Gastos_Negativos_Conservan_Suelo:
  # −1.000,00 × 0,30 = −300,00 euros: el suelo actúa antes que el tope y el resultado sigue siendo cero.
  definition result.veterinary_expenses_paid equals -$1,000.00
  definition result.general_tax_base equals -$500.00
  definition result.savings_tax_base equals -$250.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Bases_Negativas_En_Conjunta:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Bases_Negativas_En_Conjunta:
  # −20.000,00 + −10.000,00 = −30.000,00 euros: la suma conserva el signo de las dos bases (ADR 003
  # §4.1), cumple el límite conjunto y da los 30,00 euros del 30 por 100 de 100,00 euros.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals -$20,000.00
  definition result.savings_tax_base equals -$10,000.00
  definition result.filing_mode equals Joint
  assertion result.assistance_dog_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2CM13_Coder_Base_Ahorro_Negativa_En_Individual:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction

scope Test_W2CM13_Coder_Base_Ahorro_Negativa_En_Individual:
  # 27.000,01 + −0,01 = 27.000,00 euros exactos: la base del ahorro negativa minora la suma y deja la
  # base imponible justo en el umbral individual, que concede la deducción.
  definition result.veterinary_expenses_paid equals $1,000.00
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals -$0.01
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```
