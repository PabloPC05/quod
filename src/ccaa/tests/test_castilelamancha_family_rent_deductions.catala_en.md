> Using CastileLaMancha_family_rent_deductions
> Using Fiscal_types

# Tests de frontera — W2-CM-07. Arrendamiento de vivienda habitual por familias numerosas (art. 9 ter), familias monoparentales (art. 9 quáter) y personas con discapacidad (art. 9 quinquies)

Los dos umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01` sobre la magnitud que
compara el apartado 2.a) de los tres artículos: la suma de la base imponible general y la del ahorro
menos el mínimo por descendientes. Como «no supere la cuantía» es `<=` (ADR 003 §1.1), el importe
exacto del umbral da derecho a la deducción y es el céntimo siguiente el que la deja en cero; el punto
`u - 0,01` se incluye para fijar que el lado de dentro también concede la deducción. Los tres `scope`
del módulo llevan el mismo límite, así que las tres fronteras se prueban en los tres.

| Umbral del apartado 2.a) | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| Tributación individual | $12,499.99 | $12,500.00 | $12,500.01 |
| Tributación conjunta | $24,999.99 | $25,000.00 | $25,000.01 |

El tercer umbral del ticket, «65 %», es un hecho acreditado del llamador y no un importe
(`Fiscal_types.DisabilityLevel`), así que se prueba con sus tres constructores: `AtLeast65` concede la
deducción y `Between33And65` y `None` la dejan en cero. El cuarto, «15 %», es un porcentaje que el
texto fija y se contrasta por su valor exacto sobre bases redondas.

Las cuantías fijas se comprueban al céntimo: 150,00 euros sobre una base de 1.000,00 y el tope de
500,00 euros sobre bases que lo superan. El prorrateo del apartado 4 se prueba por separado y
combinado: 183 días de 365 dan un límite de 500,00 × 183 ÷ 365 = 250,68 euros, dos declarantes dejan
el límite en 250,00 euros y 182 días entre tres declarantes dan 500,00 × 182 ÷ 365 ÷ 3 = 83,11 euros.
Un caso fija la diferencia entre prorratear el límite y prorratear el porcentaje: una base de 2.000,00
euros con dos declarantes da 250,00 euros —el límite prorrateado— y no los 150,00 que saldrían de
prorratear también el 15 por 100.

El suelo en `$0` se fija en los dos extremos que pide el protocolo: en `$0` con una cantidad
satisfecha negativa y en `$0,01` con una base de un céntimo, que al 15 por 100 da 0,0015 euros y se
redondea a 0,00.

Las dos clases de entrada del ticket se cubren al final de cada bloque: `negative_money` con bases
imponibles negativas, mínimo por descendientes negativo y cantidades satisfechas negativas, y
`zero_divisor` con `period_days` y `taxpayers_sharing_deduction` a cero y con `lease_days_in_period` a
cero.

Los importes esperados están calculados a mano desde el texto de los artículos, sin ejecutar el
módulo.

## 1. Art. 9 ter. Límite de renta en tributación individual: 12.500,00 euros

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Individual_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Individual_Umbral_Menos_Un_Centimo:
  # 12.000,00 + 499,99 − 0,00 = 12.499,99 euros, dentro del límite individual del art. 9 ter.2.a): el
  # 15 por 100 de 2.000,00 euros es 300,00, por debajo del tope de 500,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $499.99
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Individual_En_El_Umbral:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Individual_En_El_Umbral:
  # 12.000,00 + 500,00 − 0,00 = 12.500,00 euros exactos: «no supere la cuantía de 12.500 euros» se
  # cumple en el valor exacto del umbral (ADR 003 §1.1) y la deducción es 300,00 euros.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $500.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Individual_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Individual_Umbral_Mas_Un_Centimo:
  # 12.000,00 + 500,01 − 0,00 = 12.500,01 euros: el céntimo de más retira la deducción del art.
  # 9 ter.1, que se queda en 0,00 euros.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $500.01
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

## 2. Art. 9 ter. Límite de renta en tributación conjunta: 25.000,00 euros

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Conjunta_Umbral_Menos_Un_Centimo:
  # 24.000,00 + 999,99 − 0,00 = 24.999,99 euros, dentro del límite de la tributación conjunta.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $24,000.00
  definition result.savings_tax_base equals $999.99
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Conjunta_En_El_Umbral:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Conjunta_En_El_Umbral:
  # 24.000,00 + 1.000,00 − 0,00 = 25.000,00 euros exactos: el umbral de la conjunta concede la
  # deducción en su valor exacto.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $24,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Conjunta_Umbral_Mas_Un_Centimo:
  # 24.000,00 + 1.000,01 − 0,00 = 25.000,01 euros: fuera del límite de la conjunta, sin deducción.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $24,000.00
  definition result.savings_tax_base equals $1,000.01
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

## 3. Art. 9 ter. La modalidad de tributación elige el umbral y la resta del mínimo por descendientes

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Conjunta_Sobre_El_Umbral_Individual:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Conjunta_Sobre_El_Umbral_Individual:
  # 20.000,00 euros superan los 12.500 de la individual y no los 25.000 de la conjunta: el mismo
  # importe da 300,00 euros en conjunta.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Individual_Sobre_El_Umbral_Individual:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Individual_Sobre_El_Umbral_Individual:
  # Los mismos 20.000,00 euros en tributación individual superan el límite de 12.500,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Minimo_Por_Descendientes_Baja_Al_Umbral:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Minimo_Por_Descendientes_Baja_Al_Umbral:
  # 12.000,00 + 2.000,00 − 1.500,00 = 12.500,00 euros: el mínimo por descendientes se resta de la
  # suma de las dos bases y deja la renta justo en el umbral de la individual.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $1,500.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Minimo_Por_Descendientes_Sube_Al_Umbral:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Minimo_Por_Descendientes_Sube_Al_Umbral:
  # 12.000,00 + 2.000,00 − 1.499,99 = 12.500,01 euros: con un céntimo menos de mínimo por
  # descendientes la renta supera el umbral y no hay deducción.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.descendants_allowance equals $1,499.99
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Sin_Titulo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Sin_Titulo:
  # Art. 9 ter.2.c): sin el título acreditativo de familia numerosa a la fecha de devengo no hay
  # deducción, aunque la renta esté dentro del límite y las cantidades satisfechas sean altas.
  definition result.rent_deduction_base equals $10,000.00
  definition result.large_family_title equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

## 4. Art. 9 ter. El 15 por 100 y el tope de 500,00 euros

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Quince_Por_Ciento:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Quince_Por_Ciento:
  # Art. 9 ter.1: el 15 por 100 de 1.000,00 euros satisfechos son 150,00 euros exactos, por debajo del
  # tope de 500,00.
  definition result.rent_deduction_base equals $1,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Justo_En_El_Tope:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Justo_En_El_Tope:
  # El 15 por 100 de 3.333,33 euros es 499,9995 y se redondea a 500,00 euros: coincide con el tope
  # íntegro de 500,00 y no lo supera.
  definition result.rent_deduction_base equals $3,333.33
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Por_Encima_Del_Tope:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Por_Encima_Del_Tope:
  # El 15 por 100 de 10.000,00 euros son 1.500,00 y el máximo del art. 9 ter.1 los deja en 500,00.
  definition result.rent_deduction_base equals $10,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $500.00
```

## 5. Art. 9 ter.4. Prorrateo del límite por días y entre declarantes

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Prorrateo_Por_Dias:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Prorrateo_Por_Dias:
  # Art. 9 ter.4: el límite se prorratea por 183 días de 365, es decir 500,00 × 183 ÷ 365 = 250,6849
  # euros, que se redondea a 250,68; la base satisfecha es muy alta y la deducción queda en el límite.
  definition result.rent_deduction_base equals $10,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 183
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $250.68
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Prorrateo_Por_Declarantes:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Prorrateo_Por_Declarantes:
  # Art. 9 ter.4: dos declarantes con derecho por la misma vivienda reparten el límite a partes
  # iguales, 500,00 ÷ 2 = 250,00 euros.
  definition result.rent_deduction_base equals $10,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Prorrateo_Combinado:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Prorrateo_Combinado:
  # Art. 9 ter.4: 182 días de 365 entre tres declarantes dan 500,00 × 182 ÷ 365 ÷ 3 = 83,1050 euros,
  # que se redondea a 83,11.
  definition result.rent_deduction_base equals $10,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_rent_deduction = $83.11
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_El_Porcentaje_No_Se_Prorratea:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_El_Porcentaje_No_Se_Prorratea:
  # Art. 9 ter.4 prorratea «el límite» y no el porcentaje: con dos declarantes, el 15 por 100 de
  # 2.000,00 euros son 300,00 y el límite prorrateado de 250,00 es el que muerde, sin rebajar además
  # el porcentaje a 150,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Sin_Arrendamiento_En_El_Periodo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Sin_Arrendamiento_En_El_Periodo:
  # Art. 9 ter.4 con cero días de vigencia: el límite prorrateado es 0,00 y la deducción no puede
  # superarlo aunque las cantidades satisfechas sean altas.
  definition result.rent_deduction_base equals $10,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 0
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

## 6. Art. 9 ter. Suelo en `$0` de la deducción

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Suelo_En_Cero:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Suelo_En_Cero:
  # Art. 9 ter.1: una cantidad satisfecha negativa —dato fuera de dominio del llamador— no produce una
  # deducción negativa; el suelo en `$0` la deja en 0,00 euros (ADR 003 §4.1).
  definition result.rent_deduction_base equals -$100.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Suelo_En_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Suelo_En_Un_Centimo:
  # El 15 por 100 de 0,01 euros es 0,0015 y se redondea a 0,00: el extremo de un céntimo de base
  # confirma el suelo sin llegar a superarlo.
  definition result.rent_deduction_base equals $0.01
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

## 7. Art. 9 ter. Entradas extremas: `negative_money` y `zero_divisor`

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Bases_Negativas:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Bases_Negativas:
  # `negative_money`: −5.000,00 − 1.000,00 = −6.000,00 euros cumplen el límite de la letra a) sin
  # recortar las bases a cero (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1) y la deducción es 300,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Minimo_Negativo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Minimo_Negativo:
  # `negative_money`: un mínimo por descendientes de −1.000,00 se resta con su signo, la renta queda
  # en 13.000,00 euros y supera el umbral de la individual.
  definition result.rent_deduction_base equals $2,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Divisor_Periodo_Cero:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Divisor_Periodo_Cero:
  # `zero_divisor`: con `period_days` cero el divisor se acota a 1, la fracción de días se acota en 1
  # y el límite queda íntegro en 500,00 euros, sin dividir por cero.
  definition result.rent_deduction_base equals $10,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Divisor_Declarantes_Cero:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Divisor_Declarantes_Cero:
  # `zero_divisor`: con cero declarantes el divisor se acota a 1 y no hay reparto del límite, que
  # queda en 500,00 euros.
  definition result.rent_deduction_base equals $10,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Numerosas_Dias_Fuera_Del_Periodo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaLargeFamilyRentDeduction

scope Test_W2CM07_Coder_Numerosas_Dias_Fuera_Del_Periodo:
  # Un arrendamiento de 500 días en un período de 365 es un dato fuera de dominio: la fracción se acota
  # en 1 y el límite no supera los 500,00 euros.
  definition result.rent_deduction_base equals $10,000.00
  definition result.large_family_title equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 500
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_rent_deduction = $500.00
```

## 8. Art. 9 quáter. Límite de renta y condición de familia monoparental

```catala
#[test]
declaration scope Test_W2CM07_Coder_Monoparental_Individual_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction

scope Test_W2CM07_Coder_Monoparental_Individual_Umbral_Menos_Un_Centimo:
  # 12.000,00 + 499,99 − 0,00 = 12.499,99 euros, dentro del límite individual del art. 9 quáter.2.a).
  definition result.rent_deduction_base equals $2,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $499.99
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Monoparental_Individual_En_El_Umbral:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction

scope Test_W2CM07_Coder_Monoparental_Individual_En_El_Umbral:
  # 12.500,00 euros exactos: el umbral concede la deducción en su valor exacto (ADR 003 §1.1).
  definition result.rent_deduction_base equals $2,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $500.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Monoparental_Individual_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction

scope Test_W2CM07_Coder_Monoparental_Individual_Umbral_Mas_Un_Centimo:
  # 12.500,01 euros superan el umbral de la individual: sin deducción.
  definition result.rent_deduction_base equals $2,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $500.01
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Monoparental_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction

scope Test_W2CM07_Coder_Monoparental_Conjunta_Umbral_Menos_Un_Centimo:
  # 24.000,00 + 999,99 − 0,00 = 24.999,99 euros, dentro del límite de la conjunta.
  definition result.rent_deduction_base equals $2,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $24,000.00
  definition result.savings_tax_base equals $999.99
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Monoparental_Conjunta_En_El_Umbral:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction

scope Test_W2CM07_Coder_Monoparental_Conjunta_En_El_Umbral:
  # 25.000,00 euros exactos: el umbral de la conjunta concede la deducción en su valor exacto.
  definition result.rent_deduction_base equals $2,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $24,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Monoparental_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction

scope Test_W2CM07_Coder_Monoparental_Conjunta_Umbral_Mas_Un_Centimo:
  # 25.000,01 euros superan el umbral de la conjunta: sin deducción.
  definition result.rent_deduction_base equals $2,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $24,000.00
  definition result.savings_tax_base equals $1,000.01
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Monoparental_Sin_Condicion:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction

scope Test_W2CM07_Coder_Monoparental_Sin_Condicion:
  # Arts. 9 quáter.5 y 2 bis.2 y 3: sin la condición de familia monoparental acreditada por el
  # llamador no hay deducción, aunque la renta esté dentro del límite.
  definition result.rent_deduction_base equals $10,000.00
  definition result.single_parent_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $0.00
```

## 9. Art. 9 quáter. El 15 por 100, el tope y el prorrateo

```catala
#[test]
declaration scope Test_W2CM07_Coder_Monoparental_Quince_Por_Ciento:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction

scope Test_W2CM07_Coder_Monoparental_Quince_Por_Ciento:
  # Art. 9 quáter.1: el 15 por 100 de 1.000,00 euros son 150,00 euros.
  definition result.rent_deduction_base equals $1,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Monoparental_Tope_De_Quinientos:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction

scope Test_W2CM07_Coder_Monoparental_Tope_De_Quinientos:
  # Art. 9 quáter.1: el 15 por 100 de 10.000,00 euros son 1.500,00 y el máximo los deja en 500,00.
  definition result.rent_deduction_base equals $10,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Monoparental_Prorrateo_Combinado:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction

scope Test_W2CM07_Coder_Monoparental_Prorrateo_Combinado:
  # Art. 9 quáter.4: 182 días de 365 entre tres declarantes dan 500,00 × 182 ÷ 365 ÷ 3 = 83,11 euros.
  definition result.rent_deduction_base equals $10,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.single_parent_rent_deduction = $83.11
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Monoparental_Negativo_Y_Divisores_Cero:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaSingleParentRentDeduction

scope Test_W2CM07_Coder_Monoparental_Negativo_Y_Divisores_Cero:
  # `negative_money` y `zero_divisor` juntos: la base imponible general negativa cumple la letra a),
  # la cantidad satisfecha negativa no produce deducción negativa y los dos divisores se protegen con
  # `Integer.max of (n, 1)`.
  definition result.rent_deduction_base equals -$2,000.00
  definition result.single_parent_family equals true
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.single_parent_rent_deduction = $0.00
```

## 10. Art. 9 quinquies. Límite de renta y grado de discapacidad

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Individual_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Individual_Umbral_Menos_Un_Centimo:
  # 12.000,00 + 499,99 − 0,00 = 12.499,99 euros, dentro del límite individual del art. 9
  # quinquies.2.a), con el grado del 65 por 100 acreditado.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $499.99
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Individual_En_El_Umbral:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Individual_En_El_Umbral:
  # 12.500,00 euros exactos: el umbral concede la deducción en su valor exacto (ADR 003 §1.1).
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $500.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Individual_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Individual_Umbral_Mas_Un_Centimo:
  # 12.500,01 euros superan el umbral de la individual: sin deducción aunque el grado concurra.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $500.01
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Conjunta_Umbral_Menos_Un_Centimo:
  # 24.000,00 + 999,99 − 0,00 = 24.999,99 euros, dentro del límite de la conjunta.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $24,000.00
  definition result.savings_tax_base equals $999.99
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Conjunta_En_El_Umbral:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Conjunta_En_El_Umbral:
  # 25.000,00 euros exactos: el umbral de la conjunta concede la deducción en su valor exacto.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $24,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Conjunta_Umbral_Mas_Un_Centimo:
  # 25.000,01 euros superan el umbral de la conjunta: sin deducción.
  definition result.rent_deduction_base equals $2,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $24,000.00
  definition result.savings_tax_base equals $1,000.01
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $0.00
```

## 11. Art. 9 quinquies.1. El umbral del 65 por 100 en sus tres constructores

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Grado_Entre_33_Y_65:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Grado_Entre_33_Y_65:
  # Art. 9 quinquies.1: un grado superior al 33 por 100 e inferior al 65 no es «igual o superior al 65
  # por ciento», así que no hay deducción aunque la renta esté dentro del límite.
  definition result.rent_deduction_base equals $10,000.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Sin_Grado:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Sin_Grado:
  # Art. 9 quinquies.1: sin grado de discapacidad acreditado tampoco hay deducción.
  definition result.rent_deduction_base equals $10,000.00
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $0.00
```

## 12. Art. 9 quinquies. El 15 por 100, el tope y el prorrateo

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Quince_Por_Ciento:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Quince_Por_Ciento:
  # Art. 9 quinquies.1: el 15 por 100 de 1.000,00 euros son 150,00 euros.
  definition result.rent_deduction_base equals $1,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Tope_De_Quinientos:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Tope_De_Quinientos:
  # Art. 9 quinquies.1: el 15 por 100 de 10.000,00 euros son 1.500,00 y el máximo los deja en 500,00.
  definition result.rent_deduction_base equals $10,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Prorrateo_Combinado:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Prorrateo_Combinado:
  # Art. 9 quinquies.4: 182 días de 365 entre tres declarantes dan 500,00 × 182 ÷ 365 ÷ 3 = 83,11.
  definition result.rent_deduction_base equals $10,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.disabled_tenant_rent_deduction = $83.11
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Suelo_Y_Negativos:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Suelo_Y_Negativos:
  # `negative_money` y suelo en `$0`: la cantidad satisfecha negativa no produce una deducción
  # negativa, y la base imponible negativa cumple la letra a) sin recortarse a cero.
  definition result.rent_deduction_base equals -$500.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Suelo_En_Un_Centimo:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Suelo_En_Un_Centimo:
  # Una base de 0,01 euros da 0,0015 al 15 por 100 y se redondea a 0,00: el extremo superior del suelo.
  definition result.rent_deduction_base equals $0.01
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_tenant_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM07_Coder_Discapacidad_Divisores_Cero:
  output result scope CastileLaMancha_family_rent_deductions.CastileLaManchaDisabledTenantRentDeduction

scope Test_W2CM07_Coder_Discapacidad_Divisores_Cero:
  # `zero_divisor`: con `period_days` y declarantes a cero los dos divisores se acotan a 1 y el límite
  # queda íntegro en 500,00 euros, sin división por cero.
  definition result.rent_deduction_base equals $10,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.lease_days_in_period equals 365
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.disabled_tenant_rent_deduction = $500.00
```
