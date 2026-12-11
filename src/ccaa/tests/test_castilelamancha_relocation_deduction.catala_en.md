> Using CastileLaMancha_relocation_deduction
> Using Fiscal_types

# Tests de frontera — W2-CM-11. Deducción por traslado de vivienda habitual (art. 12 quater)

Los importes esperados están calculados a mano desde el texto del art. 12 quater, sin ejecutar el
módulo. La deducción son 500 euros «en el periodo impositivo en el que se produzca el cambio de
residencia, así como en el siguiente», acumulados «por cada uno de los contribuyentes que traslade su
residencia» en tributación conjunta (apartado 1.c), y el importe total se topa una sola vez con la
parte autonómica de la cuota íntegra procedente del trabajo y de las actividades económicas (apartado
1.b), que es la lectura del tope en conjunta del Manual de Renta 2025.

**Los dos umbrales de base liquidable (apartado 1.a).** Son 22.946 euros en tributación individual y
31.485 euros en conjunta, y se prueban en `u-0.01`, `u` y `u+0.01` para cada modalidad. «Inferior a»
es `<` en los dos (ADR 003 §1.1), de modo que el valor exacto queda fuera: 22.945,99 euros dan 500,00
y 22.946,00 dan 0,00; 31.484,99 dan 500,00 y 31.485,00 dan 0,00. La base que se compara es la suma de
la base liquidable general y la del ahorro, así que los casos reparten el importe entre las dos
entradas y prueban la suma, no una de las dos por separado. Un caso con la base conjunta y
`Individual` en `filing_mode` fija que la modalidad elige el umbral: los mismos 31.484,99 euros que
dan 500,00 en conjunta dan 0,00 en individual.

**El tope de la cuota íntegra (apartado 1.b), aplicado una sola vez sobre el total.** Con un
contribuyente, la cuantía legal son 500,00 euros y el tope muerde en 499,99; con dos, son 1.000,00 y
el tope único de la declaración muerde en 999,99 y recorta 1.000,01 a 1.000,00. El importe `$0` se
prueba en `$0` y en `$0.01`, y una cuota negativa deja la deducción en 0,00 (ADR 003 §4.1).

**El contador de contribuyentes.** Cero contribuyentes no generan deducción aunque la cuota sea
holgada, tres acumulan 1.500,00 euros y un contador negativo no resta cuantía a los que sí trasladan
su residencia.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con la cuota íntegra negativa y
el contador de contribuyentes negativo, que dejan la deducción en 0,00, y con una base liquidable
negativa —suma de una general y una del ahorro negativas— que el módulo conserva con su signo (ADR
003 §4.1) y que por tanto sí cumple el umbral y da 500,00.

**Lo que el módulo no puede probar.** El traslado «por motivos laborales» y la inclusión del municipio
de destino en las zonas del art. 12 de la Ley 2/2021 entran agregados en `relocating_taxpayers` por la
`catala-metadata` congelada: el módulo recibe un contador y no comprueba ni el motivo del traslado ni
el catálogo de zonas, que ni siquiera está en el texto fijado (ADR 003 §4.2). La permanencia de cuatro
años del apartado 1.d) y la devolución con intereses del apartado 2 operan en una liquidación
posterior y no condicionan el importe del ejercicio del devengo.

## Artículo 12 quater.1. Base liquidable por debajo del umbral (apartado 1.a)

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Individual_Uno_Menos:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Individual_Uno_Menos:
  # Art. 12 quater.1.a): «deberá ser inferior a 22.946 euros en tributación individual». Un céntimo
  # por debajo del umbral cumple el requisito y la deducción es la cuantía legal completa, 500,00
  # euros, porque la cuota íntegra del trabajo y de actividades económicas la cubre con holgura.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,945.99
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Individual_Exacta:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Individual_Exacta:
  # Art. 12 quater.1.a): el umbral exacto queda fuera del derecho, porque «inferior a» es `<`
  # (ADR 003 §1.1). Con 22.946,00 euros de base liquidable no hay deducción: 0,00 euros.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,946.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Individual_Uno_Mas:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Individual_Uno_Mas:
  # Art. 12 quater.1.a): un céntimo por encima del umbral individual tampoco da derecho, aunque la
  # cuota íntegra sea holgada: 22.946,01 euros de base liquidable dejan la deducción en 0,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,946.01
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Conjunta_Uno_Menos:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Conjunta_Uno_Menos:
  # Art. 12 quater.1.a): «o a 31.485 euros en tributación conjunta». En conjunta el umbral es el
  # doble y 31.484,99 euros de base liquidable sí dan derecho a los 500,00 euros de un contribuyente.
  definition result.general_taxable_base equals $25,000.00
  definition result.savings_taxable_base equals $6,484.99
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Conjunta_Exacta:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Conjunta_Exacta:
  # Art. 12 quater.1.a): los 31.485 euros exactos en conjunta quedan fuera del derecho (ADR 003
  # §1.1) y la deducción es 0,00.
  definition result.general_taxable_base equals $25,000.00
  definition result.savings_taxable_base equals $6,485.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Conjunta_Uno_Mas:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Conjunta_Uno_Mas:
  # Art. 12 quater.1.a): 31.485,01 euros en conjunta superan el umbral y la deducción es 0,00.
  definition result.general_taxable_base equals $25,000.00
  definition result.savings_taxable_base equals $6,485.01
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Conjunta_Declarada_En_Individual:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Conjunta_Declarada_En_Individual:
  # Art. 12 quater.1.a): la modalidad de tributación elige el umbral. Los 31.484,99 euros que en
  # conjunta dan 500,00 euros quedan por encima de los 22.946 euros del límite individual y no dan
  # derecho a nada en declaración individual.
  definition result.general_taxable_base equals $25,000.00
  definition result.savings_taxable_base equals $6,484.99
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $0.00
```

## Artículo 12 quater.1.b) y 1.c). La cuantía por contribuyente y el tope de la cuota

```catala
#[test]
declaration scope Test_W2CM11_Coder_Tres_Contribuyentes:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Tres_Contribuyentes:
  # Art. 12 quater.1.c): la deducción «se aplicará [...] por cada uno de los contribuyentes que
  # traslade su residencia». Tres contribuyentes acumulan 1.500,00 euros cuando la cuota íntegra
  # del trabajo y de actividades económicas los cubre.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 3
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Tope_Individual_Uno_Menos:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Tope_Individual_Uno_Menos:
  # Art. 12 quater.1.b): «El importe de la deducción no podrá exceder de la parte autonómica de la
  # cuota íntegra procedente de los rendimientos del trabajo y de las actividades económicas». Con
  # un contribuyente, 499,99 euros de cuota muerden antes que la cuantía legal de 500,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $499.99
  assertion result.relocation_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Tope_Individual_Exacto:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Tope_Individual_Exacto:
  # Art. 12 quater.1.b): 500,00 euros de cuota íntegra cubren exactamente la cuantía legal y la
  # deducción es 500,00, ni un céntimo más.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $500.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Tope_Individual_Uno_Mas:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Tope_Individual_Uno_Mas:
  # Art. 12 quater.1.b): con 500,01 euros de cuota la deducción se recorta a los 500,00 de la
  # cuantía legal: el tope deja de morder.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $500.01
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Tope_Conjunto_Uno_Menos:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Tope_Conjunto_Uno_Menos:
  # Art. 12 quater.1.b) y 1.c): en conjunta el tope es único para la declaración (Manual de Renta
  # 2025) y se aplica sobre el total acumulado por los dos contribuyentes. Con 999,99 euros de
  # cuota íntegra la deducción son esos 999,99 y no 500,00.
  definition result.general_taxable_base equals $25,000.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 2
  definition result.regional_gross_tax_on_employment_and_business_income equals $999.99
  assertion result.relocation_deduction = $999.99
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Tope_Conjunto_Exacto:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Tope_Conjunto_Exacto:
  # Art. 12 quater.1.c): 1.000,00 euros de cuota íntegra del trabajo y de actividades económicas
  # cubren exactamente los 500,00 euros de cada uno de los dos contribuyentes que trasladan su
  # residencia.
  definition result.general_taxable_base equals $25,000.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 2
  definition result.regional_gross_tax_on_employment_and_business_income equals $1,000.00
  assertion result.relocation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Tope_Conjunto_Uno_Mas:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Tope_Conjunto_Uno_Mas:
  # Art. 12 quater.1.b) y 1.c): 1.000,01 euros de cuota dejan la deducción en los 1.000,00 del total
  # acumulado. El tope se aplica una sola vez, no contribuyente a contribuyente: el Manual de Renta
  # 2025 precisa que en conjunta el límite es único para la declaración.
  definition result.general_taxable_base equals $25,000.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 2
  definition result.regional_gross_tax_on_employment_and_business_income equals $1,000.01
  assertion result.relocation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Cuota_Cero:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Cuota_Cero:
  # Art. 12 quater.1.b): el importe `$0` se prueba en `$0`. Sin cuota íntegra del trabajo y de
  # actividades económicas el tope es 0,00 y la deducción también, aunque el contador y la base
  # liquidable sean los de un derecho completo.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $0
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Cuota_Un_Centimo:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Cuota_Un_Centimo:
  # Art. 12 quater.1.b): el otro extremo del importe `$0`. Un céntimo de cuota íntegra da un céntimo
  # de deducción, porque el tope muerde antes que la cuantía legal de 500,00 euros.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $0.01
  assertion result.relocation_deduction = $0.01
```

## Clases de frontera fuera de dominio

```catala
#[test]
declaration scope Test_W2CM11_Coder_Cuota_Negativa:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Cuota_Negativa:
  # Clase `negative_money`: una cuota íntegra del trabajo y de actividades económicas de -1.000,00
  # euros es un dato fuera de dominio del llamador (ADR 003 §4.4). El tope se acota en `$0`, así que
  # la deducción —una minoración que nunca es negativa— queda en 0,00 y no en -1.000,00 ni en 500,00
  # (ADR 003 §4.1).
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals -$1,000.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Sin_Contribuyentes:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Sin_Contribuyentes:
  # Art. 12 quater.1: sin ningún contribuyente que traslade su residencia por motivos laborales a un
  # municipio de las zonas del art. 12 de la Ley 2/2021 no concurre el supuesto de hecho de la
  # deducción y el importe es 0,00, aunque la base liquidable y la cuota sean holgadas.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 0
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Contribuyentes_Negativos:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Contribuyentes_Negativos:
  # Clase `negative_money`: un contador de -1 contribuyentes es un dato fuera de dominio. Se acota
  # con `Integer.max of (…, 0)` para que no reste cuantía a los contribuyentes que sí trasladan su
  # residencia, así que la deducción es 0,00 y nunca un importe a ingresar (ADR 003 §4.1).
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals -1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Negativa:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Negativa:
  # Clase `negative_money`: el art. 48.a) LIRPF admite una base liquidable general negativa, así que
  # la suma de las dos bases conserva su signo (ADR 003 §4.1) y -1.500,00 euros quedan por debajo del
  # umbral de 22.946: el requisito del apartado 1.a) se cumple y la deducción es la cuantía legal.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals -$500.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $500.00
```

## Artículo 12 quater.1.a) — el umbral con la base liquidable en una sola casilla

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Individual_22945_99_Base_Unica:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Individual_22945_99_Base_Unica:
  # Art. 12 quater.1.a), u - 0.01 del umbral individual con la base liquidable en una sola
  # casilla: $22,945.99 es «inferior a 22.946 euros» y la deducción es la cuantía legal de 500,00.
  definition result.general_taxable_base equals $22,945.99
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Individual_22946_00_Base_Unica:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Individual_22946_00_Base_Unica:
  # Art. 12 quater.1.a), valor exacto del umbral individual en una sola casilla: «inferior a» es
  # `<` (ADR 003 §1.1), de modo que $22,946.00 no da derecho y la deducción es 0,00.
  definition result.general_taxable_base equals $22,946.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Individual_22946_01_Base_Unica:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Individual_22946_01_Base_Unica:
  # Art. 12 quater.1.a), u + 0.01 del umbral individual en una sola casilla: $22,946.01 supera el
  # límite y la deducción es 0,00.
  definition result.general_taxable_base equals $22,946.01
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Conjunta_31484_99_Base_Unica:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Conjunta_31484_99_Base_Unica:
  # Art. 12 quater.1.a), u - 0.01 del umbral de la conjunta con la base liquidable en una sola
  # casilla: $31,484.99 es inferior a 31.485 euros y da los 500,00 de un contribuyente.
  definition result.general_taxable_base equals $31,484.99
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Conjunta_31485_00_Base_Unica:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Conjunta_31485_00_Base_Unica:
  # Art. 12 quater.1.a), valor exacto del umbral de la conjunta en una sola casilla: $31,485.00
  # queda fuera del derecho y la deducción es 0,00.
  definition result.general_taxable_base equals $31,485.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM11_Coder_Base_Conjunta_31485_01_Base_Unica:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_W2CM11_Coder_Base_Conjunta_31485_01_Base_Unica:
  # Art. 12 quater.1.a), u + 0.01 del umbral de la conjunta en una sola casilla: $31,485.01 supera
  # el límite y la deducción es 0,00.
  definition result.general_taxable_base equals $31,485.01
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $0.00
```
