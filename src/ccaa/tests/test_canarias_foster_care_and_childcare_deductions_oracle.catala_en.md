> Using Canarias_foster_care_and_childcare_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CA-13 Deducción por acogimiento de menores y por gastos de custodia en guarderías

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y **no procede de ninguna ejecución del módulo** (`AGENTS.md`
§2, fila 4, y §5.2). El Coder y este fichero se escriben en paralelo y no se ven: si un caso falla, el
hallazgo es que la implementación o la `catala-metadata` congelada no reproducen el BOE, y se escala
con `docs/ticket_reports/W2-CA-13__oracle.json` sin tocar la cifra del caso. El cruce mecánico lo corre
`scripts/cross_check_wave2.py`, que solo devuelve recuentos.

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`), **artículo 11 bis** (líneas 399-409) y **artículo 12**
(líneas 437-463). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/canarias.json`, huella
`3c54c47d18a0bf80b18c1cfff7e1fbf56002061f57917d05a980e2eea16c327d`.

La puerta de este fichero es `clerk typecheck` sobre esa `catala-metadata`: el ticket corre en paralelo
al Coder sobre un esqueleto sin lógica, así que `clerk test` fallaría por construcción y no es criterio
de entrega.

## 0. Texto de partida (cita literal)

**Artículo 11 bis.**

1\. Los contribuyentes podrán deducir la cantidad de 330 euros por cada menor en régimen de acogimiento familiar de urgencia, temporal o permanente previsto en el artículo 173 bis del Código Civil, siempre que convivan con el menor en la totalidad del periodo impositivo. Si la convivencia es inferior al periodo impositivo, la cuantía de la deducción se prorrateará por los días reales de convivencia en el periodo impositivo.

2\. No dará lugar a esta deducción cuando la adopción del menor se produzca durante el periodo impositivo.

3\. Cuando dos o más contribuyentes tengan derecho a esta deducción y no opten o no puedan optar por la tributación conjunta, la deducción se prorrateará entre ellos por partes iguales.

**Artículo 12, apartado 1.**

1\. Por los descendientes menores de 3 años, los progenitores o tutores con quienes convivan podrán deducirse el 18% de las cantidades satisfechas en el periodo impositivo por los gastos de custodia en guarderías autorizadas para su apertura y funcionamiento, con un máximo de 530 euros anuales por cada descendiente.

Se asimilan a descendientes aquellas personas vinculadas con el contribuyente por razón de tutela o acogimiento no remunerado, en los términos previstos en la legislación vigente.

**Artículo 12, apartado 2.**

2\. Son requisitos, para poder practicar esta deducción, que los contribuyentes no hayan obtenido rentas por importe superior a 46.455 euros en el periodo impositivo. En el supuesto de tributación conjunta, este requisito se entenderá cumplido si la renta de la unidad familiar no excede de 61.770 euros.

**Artículo 12, apartados 3 y 4.**

3\. Cuando dos o más contribuyentes tengan derecho a la deducción y no opten, o no puedan optar, por la tributación conjunta, su importe se prorrateará entre ellos por partes iguales.

La deducción y el límite a la misma en el periodo impositivo en el que el niño cumpla los 3 años se calcularán de forma proporcional al número de meses en que se cumplan los requisitos previstos en el presente artículo.

4\. La aplicación de la presente deducción queda condicionada a la declaración por parte del contribuyente del número de identificación fiscal de la guardería autorizada y del importe abonado en el periodo impositivo.

El art. 12.4 no es una magnitud: condiciona la práctica de la deducción a una obligación formal del
contribuyente y no entra en la `catala-metadata`. El art. 11 bis.1 remite al art. 173 bis del Código
Civil para los tipos de acogimiento (urgencia, temporal o permanente); esa clasificación es contrato
del llamador y no una entrada del *scope*: `fostered_minors` llega ya depurada con los menores que
están en alguno de esos regímenes.

## 1. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud del texto | Entrada del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| 11 bis.1 | «330 euros por cada menor» | `CanariasFosteredMinor` de la lista `fostered_minors` | 330,00 € por menor y período |
| 11 bis.1 | «convivan con el menor en la totalidad del periodo impositivo» / «se prorrateará por los días reales de convivencia» | `foster_care_days_in_period` | fracción de período `días ÷ 365` |
| 11 bis.2 | «No dará lugar a esta deducción cuando la adopción del menor se produzca durante el periodo impositivo» | `adopted_within_period` | booleano que anula el importe de ese menor |
| 11 bis.3 | «se prorrateará entre ellos por partes iguales» | `taxpayers_sharing_deduction` | divisor entero, mínimo 1 |
| 12.1 | «el 18% de las cantidades satisfechas» | `deductible_expenses` | 0,18 × gasto |
| 12.1 | «con un máximo de 530 euros anuales por cada descendiente» | tope por elemento de la lista | 530,00 € por descendiente, no por declaración |
| 12.2 | «rentas por importe superior a 46.455 euros» | `general_tax_base` + `savings_tax_base` con `filing_mode = Individual` | suma de bases imponibles ≤ 46.455,00 |
| 12.2 | «la renta de la unidad familiar no excede de 61.770 euros» | ídem con `filing_mode = Joint` | suma de bases imponibles ≤ 61.770,00 |
| 12.3 | «prorrateará entre ellos por partes iguales» | `taxpayers_sharing_deduction` del descendiente | divisor entero, mínimo 1 |
| 12.3 | «de forma proporcional al número de meses en que se cumplan los requisitos» | `months_meeting_requirements` | fracción `meses ÷ 12`, aplicada al 18 % **y** al tope de 530 |

Dos consecuencias del contrato, que se ven en los casos:

- **El divisor de días es el del año natural.** El período impositivo es el año natural (art. 12
  LIRPF) y **2026 no es bisiesto** (2026 ÷ 4 = 506,5), así que el período completo son **365 días**.
  Un llamador que entregue `foster_care_days_in_period = 365` está declarando convivencia en la
  totalidad del período.
- **«Rentas» es la suma de las dos bases imponibles.** El art. 17 del propio texto canario
  (`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:771`) ordena entender por «renta», en las normas
  reguladoras de las deducciones, «la base imponible general y del ahorro definida en la Ley 35/2006»,
  que es exactamente lo que entrega el par `general_tax_base` / `savings_tax_base` de la Oleada 1
  (W1-13). No se usa la base liquidable: el art. 12.2 dice «rentas».

## 2. Cálculo a mano de las dos deducciones

**Acogimiento (art. 11 bis).** Por cada menor `i` de la lista, con `días` = `foster_care_days_in_period`,
`a` = `adopted_within_period` y `t` = `taxpayers_sharing_deduction`:

```text
importe_i = 0                                        si a
importe_i = 330,00 × (min(días, 365) ÷ 365) ÷ max(t, 1)   si no a
importe_i = money(importe_i)                          (una sola conversión por menor)
deducción = Σ importe_i   (suma exacta de importes en `money`)
```

El redondeo a céntimos es **uno por menor**, no uno por el total: el art. 11 bis.1 define la
«cuantía de la deducción» **por cada menor** y la prorratea menor a menor, de modo que el importe de
cada menor es él mismo un importe legal y no un paso intermedio de una cadena más larga (ADR 003
§3.c.2; `rounding_notes` congeladas del Planner: «se convierten a `money` una sola vez por menor»).
La suma de importes en `money` es exacta y no vuelve a redondear.

La fracción `días ÷ 365` se acota en `[0, 1]` (una convivencia no puede exceder el período) y el
divisor se protege con `max(t, 1)`; el suelo `$0` se aplica a cada sumando (ADR 003 §4.1).

**Guarderías (art. 12).** Por cada descendiente `i`, con `g` = `deductible_expenses`,
`m` = `months_meeting_requirements` y `t` = `taxpayers_sharing_deduction`:

```text
importe_i = min(0,18 × max(g, 0) , 530,00) × (min(max(m, 0), 12) ÷ 12) ÷ max(t, 1)
importe_i = money(importe_i)   (una sola conversión por descendiente)
deducción = Σ importe_i    si income_limit_met   (suma exacta de importes en `money`)
deducción = 0,00           si no income_limit_met
```

Con el mismo criterio del art. 11 bis: el tope de 530,00 € es «**por cada descendiente**» y el 18 %
grava las cantidades satisfechas por cada menor, así que el importe de cada descendiente es un importe
legal con su propio redondeo al céntimo (ADR 003 §3.c.2 y `rounding_notes` congeladas del Planner).

`income_limit_met` es `base_general + base_ahorro ≤ 46.455,00` en individual y
`≤ 61.770,00` en conjunta: el art. 12.2 excluye a quien haya obtenido rentas «**superior a** 46.455
euros» y admite la conjunta cuando la renta «**no excede de** 61.770 euros», de modo que los dos
umbrales se comparan con `≤` y el valor exacto queda dentro (ADR 003 §1.1, fila «no supere / no
exceda»).

El tope se prorratea con los meses porque el art. 12.3 prorratea «**la deducción y el límite a la
misma**»: con 6 meses el tope es 530,00 × 6 ÷ 12 = 265,00 y no 530,00. Como el mínimo de dos
magnitudes positivas es monótono, `min(0,18 × g, 530) × m ÷ 12` = `min(0,18 × g × m ÷ 12, 530 × m ÷ 12)`.

## 3. Fronteras declaradas en el backlog

Los umbrales del ticket son `$330.00`, `$530.00`, `$46,455.00`, `$61,770.00`, «18 %» y «tres años».

### 3.1 `$330.00` (art. 11 bis.1)

La frontera **no está en el céntimo sino en el día**: el importe por menor solo alcanza 330,00 con los
365 días del período, y el día anterior da 330,00 × 364 ÷ 365 = **329,10**. Ni `$329.99` ni `$330.01`
son alcanzables, porque la cuantía es 330,00 € × una fracción de días enteros y el máximo legal no se
puede rebasar: las dos cotas reales de la frontera son `$329.10` (364 días) y `$330.00` (365 días), y
esas dos se prueban. El céntimo se prueba además donde sí lo hay, en el reparto entre titulares
(`Foster_Sharing_Seven` = 330,00 ÷ 7 = 47,14) y en el tope de `$530.00` de §3.2.

### 3.2 `$530.00` (art. 12.1)

El tope se ata con cualquier gasto desde 530,00 ÷ 0,18 = **2.944,4444…** euros. Los tres puntos:

| Gasto | 18 % exacto | Deducción | Caso |
| ---: | ---: | ---: | :--- |
| 2.944,38 | 529,9884 | **529,99** (`u − 0,01`) | `Child_Cap_Just_Below` |
| 2.944,44 | 529,9992 | **530,00** (`u`) | `Child_Cap_At_Threshold` |
| 2.944,45 | 530,001 | **530,00** (`u`), ya topado | `Child_Cap_Just_Above` |

Un resultado de `$530.01` es inalcanzable: el tope lo impide. La frontera superior se prueba, por
tanto, comprobando que 2.944,45 no rebasa el tope, y el tope atado se prueba con 3.000,00 (540,00 →
530,00) y con 10.000,00 (1.800,00 → 530,00).

### 3.3 `$46,455.00` y `$61,770.00` (art. 12.2)

Se miden en el céntimo sobre la suma de las dos bases, y los dos son `≤`:

| Suma de bases | Individual | Conjunta |
| ---: | ---: | ---: |
| 46.454,99 | cumple | cumple |
| 46.455,00 | **cumple** | cumple |
| 46.455,01 | **no cumple** | cumple |
| 61.769,99 | no cumple | cumple |
| 61.770,00 | no cumple | **cumple** |
| 61.770,01 | no cumple | **no cumple** |

### 3.4 «18 %» y «tres años»

El 18 % se prueba con importes que lo dejan exacto al céntimo (1.000,00 → 180,00; 2.900,00 → 522,00;
10.000,00 → 1.800,00 antes del tope) y con el importe mínimo de un céntimo (0,01 → 0,0018 → 0,00).
«Tres años» no entra como fecha: entra como `months_meeting_requirements`, con los doce meses del
menor que no cumple los 3 años en el período, los meses del período en que el niño cumple los 3 años
(1, 3, 6, 8 y 11) y el cero del descendiente que ya los había cumplido al empezar el período.

## 4. Clases de entrada obligatorias (`edge_classes_strict: true`)

### 4.1 `negative_money`

Un gasto ni unas bases negativas existen en el texto —«cantidades satisfechas», «rentas»—, pero la
regla de las deducciones en cuota exige suelo `$0` en **cada sumando** por separado y en el total
(ADR 003 §4.1). Se prueba con el importe negativo literal `-$1,000.00` y `-$100.00`, solo y junto a un
descendiente positivo, para distinguir el suelo por sumando (180,00, no 0,00) del suelo global, y con
bases negativas (`-$5,000.00`), que en el art. 12.2 son una suma de rentas que **cumple** el requisito.

### 4.2 `zero_divisor`

Los dos divisores del cálculo son `taxpayers_sharing_deduction` (arts. 11 bis.3 y 12.3) y
`months_meeting_requirements` (art. 12.3). La spec congelada no les impone precondición, así que se
prueba la convención `Integer.max of (n, 1)` —un divisor nulo **no reparte, no anula**—, que es la que
fija la chuleta de la oleada, y `foster_care_days_in_period = 0`, que sí anula el importe porque cero
días de convivencia no generan derecho. El caso de `months_meeting_requirements = 0` pertenece a un
descendiente que ya cumplió los tres años: anula su importe por el número de meses, no por el divisor.
Queda como duda del cierre JSON.

| Caso | Divisor nulo | Lectura | Esperado |
| :--- | :--- | :--- | ---: |
| `Foster_Sharing_Zero` | `taxpayers_sharing_deduction = 0`, 365 días | el importe queda íntegro | $330.00 |
| `Foster_Days_180_Sharing_Zero` | 180 días y reparto 0 | 162,74 sin reparto | $162.74 |
| `Foster_Days_Zero` | `foster_care_days_in_period = 0` | cero días, cero importe | $0.00 |
| `Child_Sharing_Zero` | reparto 0 | 180,00 sin reparto | $180.00 |
| `Child_Sharing_Zero_Cap_Binding` | reparto 0, tope atado | 530,00 sin reparto | $530.00 |
| `Child_Months_Zero` | `months_meeting_requirements = 0` | cero meses, cero importe | $0.00 |
| `Child_Zero_Bases` | bases 0,00 (y ninguna división) | 0 ≤ 46.455, cumple | $180.00 |

### 4.3 `empty_and_singleton_list`

Las dos listas del contrato son `fostered_minors` y `childcare_expenses`. Se prueban los dos extremos:
`[]` —la suma de la lista vacía es `$0.00` en los dos *scopes*— y las listas de un solo elemento, que
son la mayoría de §5, más las de dos y tres elementos que discriminan el tope por descendiente, el
orden de los prorrateos y el redondeo por elemento.

### 4.4 Fechas de frontera

El contrato congelado **no tiene entradas de tipo `date`**: los tres años entran ya resueltos como
número de meses. La clase se acredita con las fechas que deciden esos meses, anotadas en el bloque
`catala` del caso: el menor que cumple los 3 años el **31 de agosto** de 2026 (`|2026-08-31|`, fin de
mes) lleva **8** meses del período con los requisitos; el nacido el **29 de febrero** de un año
bisiesto (`|2024-02-29|`) los cumple el 28 de febrero de 2027 (`|2027-02-28|`), fuera del período, y
conserva los **12** meses; el nacido el **31 de diciembre** de 2022 los cumple el 31 de diciembre de
2025, antes del período, y lleva **0** meses.

## 5. Escenarios

Cada caso fija **todas** las entradas de su `scope`, aunque repitan el valor del anterior, para que el
escenario se lea sin mirar el vecino. En `CanariasFosterCareDeduction` la única entrada es
`fostered_minors`; en `CanariasChildcareDeduction` son `childcare_expenses`, `general_tax_base`,
`savings_tax_base` y `filing_mode`.

### 5.A Acogimiento: `$330.00` y los días reales de convivencia (art. 11 bis.1)

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Full_Period:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Full_Period:
  # Art. 11 bis.1: convivencia en la totalidad del período (365 días de 2026, no bisiesto).
  # 330,00 × (365 ÷ 365) ÷ 1 = 330,00.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.foster_care_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Days_364:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Days_364:
  # Un día menos de convivencia: 330,00 × (364 ÷ 365) = 329,0958904… → 329,10.
  # Es la cota inferior real del umbral de 330,00 (el día es más grueso que el céntimo).
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 364 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.foster_care_deduction = $329.10
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Days_182:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Days_182:
  # Medio período, 182 días: 330,00 × (182 ÷ 365) = 164,5479452… → 164,55.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 182 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.foster_care_deduction = $164.55
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Days_One:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Days_One:
  # El mínimo positivo: 1 día. 330,00 × (1 ÷ 365) = 0,904109589… → 0,90.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 1 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.foster_care_deduction = $0.90
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Days_Zero:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Days_Zero:
  # Cero días de convivencia: la fracción es 0 y el importe es 0,00, no 330,00.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 0 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Days_400:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Days_400:
  # Una convivencia no puede exceder el período: la fracción se acota en [0, 1], de modo que
  # 400 días dan la cuantía íntegra (330,00) y nunca 330,00 × 400 ÷ 365 = 361,64.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 400 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.foster_care_deduction = $330.00
```

### 5.B Acogimiento: prorrateo por partes iguales entre contribuyentes (art. 11 bis.3)

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Sharing_Two:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Sharing_Two:
  # Dos contribuyentes con derecho, período completo: 330,00 ÷ 2 = 165,00.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: false -- taxpayers_sharing_deduction: 2 }]
  assertion result.foster_care_deduction = $165.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Sharing_Three:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Sharing_Three:
  # 330,00 ÷ 3 = 110,00.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: false -- taxpayers_sharing_deduction: 3 }]
  assertion result.foster_care_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Sharing_Seven:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Sharing_Seven:
  # 330,00 ÷ 7 = 47,1428571… → 47,14 (un solo redondeo, en el último paso).
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: false -- taxpayers_sharing_deduction: 7 }]
  assertion result.foster_care_deduction = $47.14
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Sharing_Zero:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Sharing_Zero:
  # Divisor nulo: no reparte, no anula (Integer.max of (n, 1)). 330,00 ÷ 1 = 330,00.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: false -- taxpayers_sharing_deduction: 0 }]
  assertion result.foster_care_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Days_180_Sharing_Three:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Days_180_Sharing_Three:
  # Los dos prorrateos a la vez, compuestos en decimal y convertidos una sola vez:
  # 330,00 × (180 ÷ 365) ÷ 3 = 54,2465753… → 54,25.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 180 -- adopted_within_period: false -- taxpayers_sharing_deduction: 3 }]
  assertion result.foster_care_deduction = $54.25
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Days_180_Sharing_One:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Days_180_Sharing_One:
  # 330,00 × (180 ÷ 365) = 162,7397260… → 162,74.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 180 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.foster_care_deduction = $162.74
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Days_180_Sharing_Zero:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Days_180_Sharing_Zero:
  # Con el divisor a cero el prorrateo por días se mantiene: 162,7397260… → 162,74.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 180 -- adopted_within_period: false -- taxpayers_sharing_deduction: 0 }]
  assertion result.foster_care_deduction = $162.74
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Days_200_Sharing_Two:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Days_200_Sharing_Two:
  # 330,00 × (200 ÷ 365) ÷ 2 = 90,4109589… → 90,41.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 200 -- adopted_within_period: false -- taxpayers_sharing_deduction: 2 }]
  assertion result.foster_care_deduction = $90.41
```

### 5.C Acogimiento: la adopción en el período anula la deducción (art. 11 bis.2)

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Adopted_Full_Period:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Adopted_Full_Period:
  # Art. 11 bis.2: «No dará lugar a esta deducción cuando la adopción del menor se produzca
  # durante el periodo impositivo». 365 días de convivencia no salvan la deducción: 0,00.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: true -- taxpayers_sharing_deduction: 1 }]
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Adopted_Days_And_Sharing:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Adopted_Days_And_Sharing:
  # Adopción con convivencia parcial y dos titulares: sigue siendo 0,00; el prorrateo no revive
  # una deducción que el apartado 2 excluye.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 200 -- adopted_within_period: true -- taxpayers_sharing_deduction: 2 }]
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Two_Minors_One_Adopted:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Two_Minors_One_Adopted:
  # Dos menores: el adoptado en el período no da derecho y el otro sí. 0,00 + 330,00 = 330,00.
  # El apartado 2 se aplica menor a menor, no a la lista entera.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: true -- taxpayers_sharing_deduction: 1 };
       Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.foster_care_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Two_Minors_Both_Adopted:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Two_Minors_Both_Adopted:
  # Ninguno de los dos da derecho: 0,00 + 0,00 = 0,00.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: true -- taxpayers_sharing_deduction: 1 };
       Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 120 -- adopted_within_period: true -- taxpayers_sharing_deduction: 3 }]
  assertion result.foster_care_deduction = $0.00
```

### 5.D Acogimiento: lista vacía, varios menores y redondeo por menor

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Empty_List:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Empty_List:
  # Sin menores en acogimiento: la suma de la lista vacía es 0,00.
  definition result.fostered_minors equals []
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Three_Minors_Full_Period:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Three_Minors_Full_Period:
  # «330 euros por cada menor», sin tope conjunto en el art. 11 bis: 330,00 × 3 = 990,00.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 };
       Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 };
       Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.foster_care_deduction = $990.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Three_Minors_Mixed_Sharing:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Three_Minors_Mixed_Sharing:
  # Un divisor distinto por menor: 330,00 (÷1) + 165,00 (÷2) + 330,00 × (100 ÷ 365) ÷ 2 =
  # 330,00 + 165,00 + 45,2054794… = 540,2054794… → 540,21.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 };
       Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 365 -- adopted_within_period: false -- taxpayers_sharing_deduction: 2 };
       Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 100 -- adopted_within_period: false -- taxpayers_sharing_deduction: 2 }]
  assertion result.foster_care_deduction = $540.21
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Foster_Two_Minors_150_Days_Single_Rounding:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction
scope Test_Oracle_Canarias_W2CA13_Foster_Two_Minors_150_Days_Single_Rounding:
  # Redondeo único por menor (ADR 003 §3.c.2 y `rounding_notes` congeladas: «una sola vez por
  # menor»): el art. 11 bis.1 prorratea «la cuantía de la deducción» de cada menor, así que cada
  # importe se convierte a céntimos una vez — 330,00 × 150 ÷ 365 = 135,6164383… → 135,62 — y la
  # suma de importes en `money` es exacta: 135,62 + 135,62 = 271,24.
  # Un solo redondeo sobre la suma exacta 271,2328767… daría 271,23: el céntimo que este caso
  # discrimina a propósito, y el que descarta arrastrar el total en `decimal`.
  definition result.fostered_minors equals
      [Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 150 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 };
       Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor { -- foster_care_days_in_period: 150 -- adopted_within_period: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.foster_care_deduction = $271.24
```

### 5.E Guarderías: el 18 % y el tope de `$530.00` por descendiente (art. 12.1)

Salvo donde el caso diga otra cosa, las bases son `$0.00` + `$0.00` y `filing_mode` es `Individual`, de
modo que el requisito de renta del art. 12.2 se cumple (0 ≤ 46.455,00) y lo único que se mide es el
18 % y su tope.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Expense_1000:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Expense_1000:
  # 18 % × 1.000,00 = 180,00 < 530,00 → 180,00. Doce meses y un titular.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Expense_2900:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Expense_2900:
  # 18 % × 2.900,00 = 522,00 < 530,00 → 522,00: el tope aún no ata.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $2,900.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $522.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Cap_Just_Below:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Cap_Just_Below:
  # u − 0,01 del tope: 18 % × 2.944,38 = 529,9884 → 529,99, todavía sin topar.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $2,944.38 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $529.99
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Cap_At_Threshold:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Cap_At_Threshold:
  # u del tope: 18 % × 2.944,44 = 529,9992, que redondea a 530,00. El gasto que ata el tope
  # exactamente es 530,00 ÷ 0,18 = 2.944,4444…, así que este caso es el último céntimo de gasto
  # que sigue por debajo del máximo legal y aun así paga 530,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $2,944.44 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $530.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Cap_Just_Above:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Cap_Just_Above:
  # u + 0,01: 18 % × 2.944,45 = 530,001 → el tope lo recorta a 530,00 (nunca 530,01).
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $2,944.45 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $530.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Cap_Binding_3000:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Cap_Binding_3000:
  # Tope atado: 18 % × 3.000,00 = 540,00, que el máximo de 530,00 recorta a 530,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $3,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $530.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Cap_Binding_10000:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Cap_Binding_10000:
  # 18 % × 10.000,00 = 1.800,00 → 530,00. El tope es un máximo absoluto por descendiente.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $10,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $530.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Expense_Zero:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Expense_Zero:
  # Gasto cero (suelo $0 probado en $0): 18 % × 0,00 = 0,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $0.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Expense_One_Cent:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Expense_One_Cent:
  # Gasto de un céntimo (suelo $0 probado en $0,01): 18 % × 0,01 = 0,0018 → 0,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $0.01 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

### 5.F Guarderías: el prorrateo por meses del período en que el niño cumple los 3 años (art. 12.3)

Gasto de 1.000,00 y un titular en toda la sección, para que lo único que cambie sea el número de meses.
El tope también se prorratea: 530,00 × meses ÷ 12.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Months_One:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Months_One:
  # Un mes con los requisitos: 18 % × 1.000,00 × (1 ÷ 12) = 15,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $15.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Months_Three:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Months_Three:
  # Tres meses: 180,00 × (3 ÷ 12) = 45,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 3 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $45.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Months_Six:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Months_Six:
  # Medio año: 180,00 × (6 ÷ 12) = 90,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 6 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $90.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Months_Eight:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Months_Eight:
  # Descendiente nacido el 31 de agosto de 2023: cumple los 3 años el 31 de agosto de 2026
  # (|2026-08-31|, fin de mes), luego enero a agosto son los 8 meses del período con requisitos.
  # 180,00 × (8 ÷ 12) = 120,00.
  # Fecha de nacimiento: |2023-08-31|; fecha del tercer aniversario: |2026-08-31|.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 8 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Months_Eleven:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Months_Eleven:
  # Cumple los 3 años en diciembre: 180,00 × (11 ÷ 12) = 165,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 11 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $165.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Months_Zero:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Months_Zero:
  # Descendiente nacido el 31 de diciembre de 2022: cumple los 3 años el 31 de diciembre de 2025,
  # antes del período, luego ningún mes de 2026 cumple el requisito de «menor de 3 años».
  # 180,00 × (0 ÷ 12) = 0,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 0 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Months_Thirteen:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Months_Thirteen:
  # Un número de meses fuera del año: la fracción se acota en [0, 1] y da los doce meses, 180,00,
  # nunca 180,00 × 13 ÷ 12 = 195,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 13 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Months_Six_Cap_Binding:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Months_Six_Cap_Binding:
  # El art. 12.3 prorratea «la deducción y el límite»: con 6 meses el tope es 530,00 × 6 ÷ 12 =
  # 265,00 y el 18 % de 3.000,00 es 540,00 × 6 ÷ 12 = 270,00 → manda el tope: 265,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $3,000.00 -- months_meeting_requirements: 6 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Months_Eleven_Cap_Binding:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Months_Eleven_Cap_Binding:
  # Once meses con tope: 530,00 × 11 ÷ 12 = 485,8333… → 485,83; el 18 % prorrateado sería
  # 540,00 × 11 ÷ 12 = 495,00, luego manda el tope prorrateado.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $3,000.00 -- months_meeting_requirements: 11 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $485.83
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Months_Six_Below_Cap:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Months_Six_Below_Cap:
  # Seis meses sin atar el tope: 18 % × 2.900,00 = 522,00 × (6 ÷ 12) = 261,00 < 265,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $2,900.00 -- months_meeting_requirements: 6 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $261.00
```

### 5.G Guarderías: prorrateo entre contribuyentes (art. 12.3)

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Two:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Two:
  # Dos contribuyentes: 180,00 ÷ 2 = 90,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $90.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Three:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Three:
  # 180,00 ÷ 3 = 60,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 3 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $60.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Seven:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Seven:
  # 180,00 ÷ 7 = 25,7142857… → 25,71 (un solo redondeo, al final).
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 7 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $25.71
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Zero:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Zero:
  # Divisor nulo: no reparte, no anula (Integer.max of (n, 1)). 180,00 ÷ 1 = 180,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 0 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Two_Cap_Binding:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Two_Cap_Binding:
  # Tope atado y dos contribuyentes: el tope es por descendiente y el reparto es posterior.
  # min(540,00; 530,00) ÷ 2 = 265,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $3,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Three_Cap_Binding:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Three_Cap_Binding:
  # 530,00 ÷ 3 = 176,6666… → 176,67.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $3,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 3 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $176.67
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Zero_Cap_Binding:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Sharing_Zero_Cap_Binding:
  # Divisor nulo con el tope atado: 530,00 ÷ 1 = 530,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $3,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 0 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $530.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Months_Six_Sharing_Three_Cap:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Months_Six_Sharing_Three_Cap:
  # Los tres prorrateos en una sola cadena decimal: 530,00 × (6 ÷ 12) ÷ 3 = 88,3333… → 88,33.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $3,000.00 -- months_meeting_requirements: 6 -- taxpayers_sharing_deduction: 3 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $88.33
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Months_Six_Sharing_Two:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Months_Six_Sharing_Two:
  # 180,00 × (6 ÷ 12) ÷ 2 = 45,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 6 -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $45.00
```

### 5.H Guarderías: el límite de renta del art. 12.2

Gasto de 1.000,00, doce meses y un titular en toda la sección: lo único que cambia es la suma de bases
y la modalidad. Con la deducción viva el valor es siempre 180,00; cuando el requisito no se cumple, 0,00
aunque el gasto esté justificado.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Income_Individual_Just_Below_46455:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Income_Individual_Just_Below_46455:
  # u − 0,01 en individual: 40.000,00 + 6.454,99 = 46.454,99 ≤ 46.455,00 → cumple → 180,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,454.99
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Income_Individual_At_46455:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Income_Individual_At_46455:
  # u en individual: 40.000,00 + 6.455,00 = 46.455,00. El texto excluye a quien haya obtenido
  # rentas «superior a 46.455 euros», luego el valor exacto mantiene la deducción → 180,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Income_Individual_Just_Above_46455:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Income_Individual_Just_Above_46455:
  # u + 0,01: 46.455,01 es «superior a 46.455 euros» → no hay derecho → 0,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Income_Joint_Just_Below_61770:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Income_Joint_Just_Below_61770:
  # u − 0,01 en conjunta: 50.000,00 + 11.769,99 = 61.769,99 ≤ 61.770,00 → cumple → 180,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,769.99
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Income_Joint_At_61770:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Income_Joint_At_61770:
  # u en conjunta: 50.000,00 + 11.770,00 = 61.770,00. «No excede de 61.770 euros» → cumple → 180,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Income_Joint_Just_Above_61770:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Income_Joint_Just_Above_61770:
  # u + 0,01: 61.770,01 excede el límite de la unidad familiar → 0,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.01
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Income_Joint_Above_Individual_Threshold:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Income_Joint_Above_Individual_Threshold:
  # La modalidad cambia el umbral con la misma suma: 30.000,00 + 20.000,00 = 50.000,00. En
  # conjunta 50.000,00 ≤ 61.770,00 → cumple → 180,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Income_Individual_Above_Individual_Threshold:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Income_Individual_Above_Individual_Threshold:
  # La misma suma de 50.000,00 en individual supera 46.455,00 → 0,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Zero_Bases:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Zero_Bases:
  # Bases a cero en las dos modalidades: 0,00 ≤ 46.455,00 y ≤ 61.770,00, cumple siempre → 180,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $180.00
```

### 5.I Guarderías: importes y bases negativos (`negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Negative_Expense_Only:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Negative_Expense_Only:
  # Gasto negativo literal: 18 % × (−1.000,00) = −180,00 → suelo $0,00 (ADR 003 §4.1).
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: -$1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Negative_And_Positive:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Negative_And_Positive:
  # El suelo es por sumando: (−180,00 → 0,00) + 180,00 = 180,00, y no 0,00 ni −180,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: -$1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 };
       Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Negative_Expense_Shared:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Negative_Expense_Shared:
  # Gasto negativo con dos titulares: (−180,00 ÷ 2 = −90,00) → 0,00. El suelo va antes del reparto
  # y el reparto no puede reintroducir el signo.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: -$1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Negative_Expense_Income_Failed:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Negative_Expense_Income_Failed:
  # Gasto negativo y requisito de renta incumplido: −100,00 con 50.000,00 en individual. Las dos
  # causas de importe nulo conviven sin conflicto → 0,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: -$100.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Negative_Bases:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Negative_Bases:
  # Bases negativas: −5.000,00 + 1.000,00 = −4.000,00 de rentas, que no son «superior a 46.455
  # euros» → el requisito se cumple y la deducción es 180,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00
```

### 5.J Guarderías: lista vacía, varios descendientes y redondeo por descendiente

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_No_Children:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_No_Children:
  # Sin descendientes: la suma de la lista vacía es 0,00.
  definition result.childcare_expenses equals []
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Two_Children_Below_Cap:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Two_Children_Below_Cap:
  # Dos descendientes sin atar el tope: 180,00 + 180,00 = 360,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 };
       Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $360.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Two_Children_One_Above_Cap:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Two_Children_One_Above_Cap:
  # El tope es «por cada descendiente», no por declaración: 180,00 + 530,00 = 710,00.
  # Un tope único de 530,00 daría 530,00: este caso lo discrimina.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 };
       Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $5,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $710.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Two_Children_Both_Above_Cap:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Two_Children_Both_Above_Cap:
  # Dos descendientes con el tope atado: 530,00 + 530,00 = 1.060,00. El límite de 530 euros no se
  # agota con el primero: se aplica a cada descendiente por separado.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $3,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 };
       Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $4,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $1,060.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Two_Children_Mixed_Months:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Two_Children_Mixed_Months:
  # Los meses son por descendiente: 180,00 × (12 ÷ 12) + 180,00 × (6 ÷ 12) = 180,00 + 90,00 = 270,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 };
       Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 6 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $270.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Two_Children_Mixed_Sharing:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Two_Children_Mixed_Sharing:
  # El reparto es por descendiente: 180,00 ÷ 1 + min(540,00; 530,00) ÷ 2 = 180,00 + 265,00 = 445,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 };
       Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $3,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $445.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Two_Children_Single_Rounding:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Two_Children_Single_Rounding:
  # Redondeo único por descendiente (ADR 003 §3.c.2 y `rounding_notes` congeladas): el tope del
  # art. 12.1 es «por cada descendiente», así que cada importe se convierte a céntimos una vez —
  # 18 % × 1.234,57 = 222,2226 → 222,22 — y la suma en `money` es exacta: 222,22 + 222,22 = 444,44.
  # Un solo redondeo sobre la suma exacta 444,4452 daría 444,45: el céntimo que este caso
  # discrimina a propósito, y el que descarta arrastrar el total en `decimal`.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,234.57 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 };
       Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,234.57 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $444.44
```

### 5.K Guarderías: las fechas que deciden los meses (29 de febrero y 1 de enero)

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Born_29_February:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Born_29_February:
  # Nacido el 29 de febrero de un año bisiesto (|2024-02-29|): el tercer aniversario cae el
  # 28 de febrero de 2027 (|2027-02-28|, último día de un febrero no bisiesto y ya fuera del
  # período), luego los doce meses de 2026 cumplen el requisito de «menor de 3 años»:
  # 180,00 × (12 ÷ 12) = 180,00.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA13_Child_Turns_Three_On_January_1:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction
scope Test_Oracle_Canarias_W2CA13_Child_Turns_Three_On_January_1:
  # Nacido el 1 de enero de 2023 (|2023-01-01|): cumple los 3 años el primer día del período
  # (|2026-01-01|), luego no hay ningún mes de 2026 con el requisito: 180,00 × (0 ÷ 12) = 0,00.
  # Es la frontera inferior de los «tres años», en el día exacto en que el período se abre.
  definition result.childcare_expenses equals
      [Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense { -- deductible_expenses: $1,000.00 -- months_meeting_requirements: 0 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

## 6. Escala autonómica y cadena de excepciones

- **Escala autonómica:** ni el art. 11 bis ni el art. 12 aplican tramo alguno. Las dos deducciones se
  restan de la cuota íntegra autonómica ya calculada por el ticket de la escala (W2-CA-01,
  `Canarias_scale`, a partir del cuadro de la escala del texto refundido), y la coherencia límite a
  límite de su columna «Cuota íntegra» se contrasta en
  `src/ccaa/tests/test_canarias_scale_oracle.catala_en.md`. Por eso este fichero no tiene ningún umbral
  que asignar al tramo inferior: **ADR 003 §1.2 no tiene objeto aquí**. Los tres umbrales del art. 12.2
  no son tramos de escala sino requisitos de renta, y entran por `general_tax_base`, `savings_tax_base`
  y `filing_mode`, no por una cuota. El límite del art. 18.1 («la suma de las deducciones […] en ningún
  caso podrá superar el importe de la cuota íntegra autonómica») y la incompatibilidad del art. 18.2 se
  aplican fuera de estos dos *scopes*, en `Canarias_deduction_limits`, y su tope del 15 % no alcanza a
  los arts. 11 bis ni 12, que no están en la lista de los arts. 6, 14, 14 bis y 14 ter (ADR 006 §4).
- **Cadena de excepciones:** los dos *scopes* congelados **no declaran ningún `label` ni `exception`**.
  El único supuesto que el texto hace prevalecer es el del art. 11 bis.2 —la adopción en el período
  anula la deducción— y llega como el booleano `adopted_within_period`, no como un conflicto entre
  reglas: no hay dos consecuencias legales simultáneas que dirimir, sino un supuesto excluido, y por eso
  no hace falta `label`. Ensanchar eso a un `exception` inventaría una prelación que el texto no
  escribe (`AGENTS.md` §1.2). Lo que sí se fija es que (i) el apartado 2 opera menor a menor y no sobre
  la lista entera (`Foster_Two_Minors_One_Adopted`), (ii) ninguna otra entrada puede revivir el importe
  de un menor adoptado (`Foster_Adopted_Days_And_Sharing`), y (iii) las dos causas de importe nulo del
  art. 12 —gasto negativo y requisito de renta incumplido— conviven sin conflicto
  (`Negative_Expense_Income_Failed`).

## 7. Resumen de valores esperados

### Acogimiento (art. 11 bis)

| Caso | Días | Adoptado | Titulares | Cálculo a mano | Esperado |
| :--- | ---: | :--- | ---: | :--- | ---: |
| `Foster_Full_Period` | 365 | no | 1 | 330,00 × 365 ÷ 365 | $330.00 |
| `Foster_Days_364` | 364 | no | 1 | 330,00 × 364 ÷ 365 = 329,0958… | $329.10 |
| `Foster_Days_182` | 182 | no | 1 | 330,00 × 182 ÷ 365 = 164,5479… | $164.55 |
| `Foster_Days_One` | 1 | no | 1 | 330,00 × 1 ÷ 365 = 0,9041… | $0.90 |
| `Foster_Days_Zero` | 0 | no | 1 | 330,00 × 0 ÷ 365 | $0.00 |
| `Foster_Days_400` | 400 | no | 1 | fracción acotada a 1 | $330.00 |
| `Foster_Sharing_Two` | 365 | no | 2 | 330,00 ÷ 2 | $165.00 |
| `Foster_Sharing_Three` | 365 | no | 3 | 330,00 ÷ 3 | $110.00 |
| `Foster_Sharing_Seven` | 365 | no | 7 | 330,00 ÷ 7 = 47,1428… | $47.14 |
| `Foster_Sharing_Zero` | 365 | no | 0 | 330,00 ÷ 1 | $330.00 |
| `Foster_Days_180_Sharing_Three` | 180 | no | 3 | 330,00 × 180 ÷ 365 ÷ 3 = 54,2465… | $54.25 |
| `Foster_Days_180_Sharing_One` | 180 | no | 1 | 162,7397… | $162.74 |
| `Foster_Days_180_Sharing_Zero` | 180 | no | 0 | 162,7397… ÷ 1 | $162.74 |
| `Foster_Days_200_Sharing_Two` | 200 | no | 2 | 330,00 × 200 ÷ 365 ÷ 2 = 90,4109… | $90.41 |
| `Foster_Adopted_Full_Period` | 365 | sí | 1 | art. 11 bis.2 | $0.00 |
| `Foster_Adopted_Days_And_Sharing` | 200 | sí | 2 | art. 11 bis.2 | $0.00 |
| `Foster_Two_Minors_One_Adopted` | 365/365 | sí/no | 1/1 | 0,00 + 330,00 | $330.00 |
| `Foster_Two_Minors_Both_Adopted` | 365/120 | sí/sí | 1/3 | 0,00 + 0,00 | $0.00 |
| `Foster_Empty_List` | — | — | — | suma vacía | $0.00 |
| `Foster_Three_Minors_Full_Period` | 365 ×3 | no | 1 | 330,00 × 3 | $990.00 |
| `Foster_Three_Minors_Mixed_Sharing` | 365/365/100 | no | 1/2/2 | 330,00 + 165,00 + 45,2054… | $540.21 |
| `Foster_Two_Minors_150_Days_Single_Rounding` | 150/150 | no | 1/1 | 135,6164… → 135,62 cada uno = 271,24 | $271.24 |

### Guarderías (art. 12)

| Caso | Gasto | Meses | Titulares | Bases / modalidad | Cálculo a mano | Esperado |
| :--- | ---: | ---: | ---: | :--- | :--- | ---: |
| `Child_Expense_1000` | 1.000,00 | 12 | 1 | 0 / ind. | 18 % × 1.000,00 | $180.00 |
| `Child_Expense_2900` | 2.900,00 | 12 | 1 | 0 / ind. | 18 % × 2.900,00 = 522,00 | $522.00 |
| `Child_Cap_Just_Below` | 2.944,38 | 12 | 1 | 0 / ind. | 529,9884 | $529.99 |
| `Child_Cap_At_Threshold` | 2.944,44 | 12 | 1 | 0 / ind. | 529,9992 | $530.00 |
| `Child_Cap_Just_Above` | 2.944,45 | 12 | 1 | 0 / ind. | 530,001 → tope | $530.00 |
| `Child_Cap_Binding_3000` | 3.000,00 | 12 | 1 | 0 / ind. | 540,00 → tope | $530.00 |
| `Child_Cap_Binding_10000` | 10.000,00 | 12 | 1 | 0 / ind. | 1.800,00 → tope | $530.00 |
| `Child_Expense_Zero` | 0,00 | 12 | 1 | 0 / ind. | 0,00 | $0.00 |
| `Child_Expense_One_Cent` | 0,01 | 12 | 1 | 0 / ind. | 0,0018 | $0.00 |
| `Child_Months_One` | 1.000,00 | 1 | 1 | 0 / ind. | 180,00 × 1 ÷ 12 | $15.00 |
| `Child_Months_Three` | 1.000,00 | 3 | 1 | 0 / ind. | 180,00 × 3 ÷ 12 | $45.00 |
| `Child_Months_Six` | 1.000,00 | 6 | 1 | 0 / ind. | 180,00 × 6 ÷ 12 | $90.00 |
| `Child_Months_Eight` | 1.000,00 | 8 | 1 | 0 / ind. | 180,00 × 8 ÷ 12 | $120.00 |
| `Child_Months_Eleven` | 1.000,00 | 11 | 1 | 0 / ind. | 180,00 × 11 ÷ 12 | $165.00 |
| `Child_Months_Zero` | 1.000,00 | 0 | 1 | 0 / ind. | 180,00 × 0 ÷ 12 | $0.00 |
| `Child_Months_Thirteen` | 1.000,00 | 13 | 1 | 0 / ind. | fracción acotada a 1 | $180.00 |
| `Child_Months_Six_Cap_Binding` | 3.000,00 | 6 | 1 | 0 / ind. | 530,00 × 6 ÷ 12 | $265.00 |
| `Child_Months_Eleven_Cap_Binding` | 3.000,00 | 11 | 1 | 0 / ind. | 530,00 × 11 ÷ 12 = 485,8333… | $485.83 |
| `Child_Months_Six_Below_Cap` | 2.900,00 | 6 | 1 | 0 / ind. | 522,00 × 6 ÷ 12 | $261.00 |
| `Child_Sharing_Two` | 1.000,00 | 12 | 2 | 0 / ind. | 180,00 ÷ 2 | $90.00 |
| `Child_Sharing_Three` | 1.000,00 | 12 | 3 | 0 / ind. | 180,00 ÷ 3 | $60.00 |
| `Child_Sharing_Seven` | 1.000,00 | 12 | 7 | 0 / ind. | 180,00 ÷ 7 = 25,7142… | $25.71 |
| `Child_Sharing_Zero` | 1.000,00 | 12 | 0 | 0 / ind. | 180,00 ÷ 1 | $180.00 |
| `Child_Sharing_Two_Cap_Binding` | 3.000,00 | 12 | 2 | 0 / ind. | 530,00 ÷ 2 | $265.00 |
| `Child_Sharing_Three_Cap_Binding` | 3.000,00 | 12 | 3 | 0 / ind. | 530,00 ÷ 3 = 176,6666… | $176.67 |
| `Child_Sharing_Zero_Cap_Binding` | 3.000,00 | 12 | 0 | 0 / ind. | 530,00 ÷ 1 | $530.00 |
| `Child_Months_Six_Sharing_Three_Cap` | 3.000,00 | 6 | 3 | 0 / ind. | 530,00 × 6 ÷ 12 ÷ 3 = 88,3333… | $88.33 |
| `Child_Months_Six_Sharing_Two` | 1.000,00 | 6 | 2 | 0 / ind. | 180,00 × 6 ÷ 12 ÷ 2 | $45.00 |
| `Income_Individual_Just_Below_46455` | 1.000,00 | 12 | 1 | 46.454,99 / ind. | cumple | $180.00 |
| `Income_Individual_At_46455` | 1.000,00 | 12 | 1 | 46.455,00 / ind. | cumple | $180.00 |
| `Income_Individual_Just_Above_46455` | 1.000,00 | 12 | 1 | 46.455,01 / ind. | no cumple | $0.00 |
| `Income_Joint_Just_Below_61770` | 1.000,00 | 12 | 1 | 61.769,99 / conj. | cumple | $180.00 |
| `Income_Joint_At_61770` | 1.000,00 | 12 | 1 | 61.770,00 / conj. | cumple | $180.00 |
| `Income_Joint_Just_Above_61770` | 1.000,00 | 12 | 1 | 61.770,01 / conj. | no cumple | $0.00 |
| `Income_Joint_Above_Individual_Threshold` | 1.000,00 | 12 | 1 | 50.000,00 / conj. | cumple | $180.00 |
| `Income_Individual_Above_Individual_Threshold` | 1.000,00 | 12 | 1 | 50.000,00 / ind. | no cumple | $0.00 |
| `Child_Zero_Bases` | 1.000,00 | 12 | 1 | 0,00 / conj. | cumple | $180.00 |
| `Negative_Expense_Only` | −1.000,00 | 12 | 1 | 0 / ind. | −180,00 → 0,00 | $0.00 |
| `Negative_And_Positive` | −1.000,00 y 1.000,00 | 12 | 1 | 0 / ind. | 0,00 + 180,00 | $180.00 |
| `Negative_Expense_Shared` | −1.000,00 | 12 | 2 | 0 / ind. | −90,00 → 0,00 | $0.00 |
| `Negative_Expense_Income_Failed` | −100,00 | 12 | 1 | 50.000,00 / ind. | no cumple y suelo | $0.00 |
| `Negative_Bases` | 1.000,00 | 12 | 1 | −4.000,00 / ind. | cumple | $180.00 |
| `No_Children` | — | — | — | 0 / ind. | suma vacía | $0.00 |
| `Two_Children_Below_Cap` | 1.000,00 ×2 | 12 | 1 | 0 / ind. | 180,00 + 180,00 | $360.00 |
| `Two_Children_One_Above_Cap` | 1.000,00 y 5.000,00 | 12 | 1 | 0 / ind. | 180,00 + 530,00 | $710.00 |
| `Two_Children_Both_Above_Cap` | 3.000,00 y 4.000,00 | 12 | 1 | 0 / ind. | 530,00 + 530,00 | $1,060.00 |
| `Two_Children_Mixed_Months` | 1.000,00 ×2 | 12 y 6 | 1 | 0 / ind. | 180,00 + 90,00 | $270.00 |
| `Two_Children_Mixed_Sharing` | 1.000,00 y 3.000,00 | 12 | 1 y 2 | 0 / ind. | 180,00 + 265,00 | $445.00 |
| `Two_Children_Single_Rounding` | 1.234,57 ×2 | 12 | 1 | 0 / ind. | 222,2226 → 222,22 cada uno = 444,44 | $444.44 |
| `Child_Born_29_February` | 1.000,00 | 12 | 1 | 0 / ind. | 180,00 × 12 ÷ 12 | $180.00 |
| `Child_Turns_Three_On_January_1` | 1.000,00 | 0 | 1 | 0 / ind. | 180,00 × 0 ÷ 12 | $0.00 |

## 8. Dudas que este fichero deja abiertas

Se detallan en `docs/ticket_reports/W2-CA-13__oracle.json` (`open_doubts`). En resumen:

1. **Redondeo por menor o por resultado legal: resuelto por menor.** Las `rounding_notes` del
   fragmento del Planner dicen que el importe «se convierte a `money` una sola vez **por menor**», y
   ADR 003 §3.c.2 admite un `money` intermedio cuando el importe intermedio es él mismo un importe
   legal — que es el caso: el art. 11 bis.1 define «la cuantía de la deducción» **por cada menor** y
   el art. 12.1 pone el tope de 530,00 «**por cada descendiente**». La regla de §3.c.1 y §3.d es para
   una sola magnitud compuesta, no para la suma de varios derechos independientes. Los dos casos con
   dos elementos fijan esa lectura (`Foster_Two_Minors_150_Days_Single_Rounding` = 135,62 + 135,62 =
   **271,24** y `Two_Children_Single_Rounding` = 222,22 + 222,22 = **444,44**), que es la que separa
   el redondeo por elemento del arrastre del total en `decimal` (271,23 y 444,45).
2. **`taxpayers_sharing_deduction = 0`.** La spec congelada no le impone la precondición «entero >= 1»
   que sí lleva el art. 11 bis.3 («dos o más contribuyentes»). Se prueba `Integer.max of (n, 1)`, que
   no reparte ni anula, y no un resultado legal aseverable distinto.
3. **`months_meeting_requirements = 0`.** Un descendiente que ya había cumplido los tres años al abrirse
   el período no es un supuesto del art. 12.3 —que habla del período en que el niño cumple los años—,
   pero la entrada lo admite y el resultado coherente es `$0.00`.
4. **Fracciones fuera de `[0, 1]`.** `foster_care_days_in_period = 400` y
   `months_meeting_requirements = 13` son datos fuera de dominio. ADR 003 §4.4 dice que el *scope* no
   corrige al llamador; la chuleta de la oleada manda acotar en `[0, 1]`. Se prueba la acotación y la
   duda queda abierta, sin efecto en ningún dato dentro de dominio.
5. **El año natural es de 365 días en 2026.** El contrato no recibe el ejercicio: si algún día se
   instancia un período bisiesto, el divisor de días tendría que ser el del año natural de la
   declaración, no 365 fijo. Hoy no afecta a ningún caso de este fichero.
