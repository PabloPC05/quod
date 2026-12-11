> Using BalearicIslands_rent_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-IB-04 Deducción por el arrendamiento de la vivienda habitual (art. 3 bis) y por el alquiler derivado del traslado temporal de residencia por motivos laborales (art. 4 quinquies)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (BOE-A-2014-6925, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), artículo **3 bis** (líneas 278-309) y artículo
**4 quinquies** (líneas 458-481). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/illes_balears.json`, con huella
`2da576e077f965cea424e35c90e20e7e57b7eb62bc34bbd8e44da3ee1aef7873`: dos scopes
(`BalearicIslandsPrimaryResidenceRentDeduction` y `BalearicIslandsJobRelocationRentDeduction`).

## 0. Texto literal de los artículos (cita del BOE, sin resumir)

### Artículo 3 bis — líneas 278-309

```text
###### Artículo 3 bis. Deducción autonómica por el arrendamiento de la vivienda habitual en el territorio de las Illes Balears.

1\. Los contribuyentes menores de treinta y seis años, y también los mayores de sesenta y cinco años que no ejerzan ninguna actividad laboral o profesional, que sean arrendatarios de una vivienda habitual en el territorio de las Illes Balears pueden deducir, de la cuota íntegra autonómica, el 15 % de los importes satisfechos en el periodo impositivo, con un máximo de 530 euros anuales, siempre que se cumplan los siguientes requisitos:

a) Que se trate del arrendamiento de la vivienda habitual del contribuyente, ocupada efectivamente por este, y que la duración del contrato de arrendamiento sea igual o superior a un año.

b) Que, durante al menos la mitad del periodo impositivo, ni el contribuyente ni ninguno de los miembros de su unidad familiar sean titulares, del pleno dominio o de un derecho real de uso o disfrute, de otra vivienda distante a menos de 70 quilómetros de la vivienda arrendada, excepto en los casos en que la otra vivienda esté ubicada fuera de las Illes Balears o en otra isla, o genere, por el contribuyente o el resto de miembros de su unidad familiar, rendimientos del capital inmobiliario durante el mismo periodo impositivo.

c) Que el contribuyente no tenga derecho en el mismo periodo impositivo a ninguna deducción por inversión en vivienda habitual.

2\. La aplicación de esta deducción exige que la base imponible total del contribuyente no supere el importe de 52.800 euros en el caso de tributación conjunta y de 33.000 euros en el de tributación individual. En caso de tributación conjunta, solo se pueden beneficiar de esta deducción los contribuyentes integrados en la unidad familiar que cumplan las condiciones establecidas en el apartado anterior y por el importe de las cuantías efectivamente satisfechas por estos.

3\. Cuando el contribuyente sea menor de treinta años, tenga reconocido un grado de discapacidad igual o superior al 33 %, tenga derecho al mínimo por discapacidad de ascendientes o descendentes en el impuesto sobre la renta de las personas físicas, o sea el padre, la madre o los padres que convivan con el hijo o los hijos sometidos a la patria potestad y que integren una familia numerosa, en los términos que establece el artículo 6 de la Ley 8/2018, de 31 de julio, de apoyo a las familias, o una familia monoparental de las previstas en el artículo 7.7 de la citada Ley 8/2018, o un trabajador autónomo que esté dado de alta en el régimen especial de trabajadores autónomos o por cuenta propia de la Seguridad Social que proceda durante un mínimo de 183 días a lo largo del periodo impositivo correspondiente, se podrá deducir el 20 % de los importes satisfechos en el periodo impositivo, con un máximo de 650 euros anuales, siempre que se cumplan los requisitos establecidos en el apartado 1 de este artículo, con los límites de renta a que se refiere el apartado 2 anterior.

Además, en el supuesto de familias numerosas o monoparentales de las previstas en el artículo 7.7 de la citada Ley 8/2018, los límites de renta a que se refiere el apartado 2 de este artículo se incrementarán en un 20 % y, en el caso particular de familias numerosas de categoría especial, en un 30 %.
```

### Artículo 4 quinquies — líneas 458-481

```text
###### Artículo 4 quinquies. Deducción autonómica por arrendamiento de vivienda en el territorio de las Illes Balears derivado del traslado temporal de residencia por motivos laborales.

1\. Se establece una deducción del 15 % de los gastos satisfechos por el contribuyente durante el ejercicio en concepto de renta de alquiler de vivienda por razón del traslado temporal de su isla de residencia a otra isla del archipiélago balear en el ámbito de una misma relación laboral por cuenta ajena, con un máximo de 440 euros anuales, siempre y cuando se cumplan los siguientes requisitos:

a) Que se trate del arrendamiento de un inmueble destinado a vivienda del contribuyente y ocupado efectivamente por este.

b) Que se haya constituido el depósito de la fianza a la que se refiere el artículo 36.1 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, a favor del Instituto Balear de la Vivienda.

c) Que la base imponible total del contribuyente no supere la cuantía de 33.000 euros en el caso de tributación individual y de 52.800 en el caso de tributación conjunta.

d) Que el contribuyente identifique al arrendador en la autoliquidación del impuesto.

e) Que el contribuyente pueda justificar documentalmente ante la administración tributaria el gasto constitutivo de la base de la deducción y el resto de requisitos exigibles para la deducción.

f) Que el traslado temporal no supere los tres años de duración.

2\. En caso de tributación conjunta, la deducción será aplicable a cada uno de los contribuyentes que trasladen su residencia en los términos establecidos en el apartado anterior.
```

## 1. Regla que este fichero deduce a mano del texto del BOE

### 1.1 Art. 3 bis.1 y 3 bis.3 (`BalearicIslandsPrimaryResidenceRentDeduction`)

**Condición de edad del apartado 1 (chapeau).** «Los contribuyentes menores de treinta y seis años,
y también los mayores de sesenta y cinco años que no ejerzan ninguna actividad laboral o
profesional» es una disyunción de dos ramas: `taxpayer_age < 36` **o** (`taxpayer_age >= 65` **y**
`not taxpayer_carries_out_labour_or_professional_activity`). «Menores de» es `<` estricto y «mayores
de» es `>=` (ADR 003 §1.1 y §1.3): 35 entra, 36 no; 65 entra, 64 no. La edad llega ya calculada en
años cumplidos a la fecha de devengo (`Fiscal_types.CompletedAge`, ADR 002), así que este scope no
maneja fechas.

**Base de la deducción y tipo.** El importe satisfecho se multiplica por el tipo del tramo y se
recorta con el tope del tramo:

- tramo del apartado 1: `min(0,15 × rent_paid, $530)`.
- tramo del apartado 3: `min(0,20 × rent_paid, $650)`.

**Los dos tramos son alternativos, no acumulables** (D-IB-02 de la spec congelada, y el Manual de la
AEAT los presenta como dos cuantías de la misma deducción): si
`enhanced_tier_circumstances_met` es cierto se aplica el tramo del 20 % y, si no, el del 15 %; nunca
la suma de ambos. El apartado 3 reenvía a los requisitos del apartado 1 y a los límites de renta del
apartado 2 («siempre que se cumplan los requisitos establecidos en el apartado 1 de este artículo,
con los límites de renta a que se refiere el apartado 2 anterior»): el tramo del 20 % no exime de la
letra a), la b) ni la c), que la spec entrega agregadas en `requirements_met`, ni de la base
imponible.

**Límite de renta del apartado 2, con los incrementos del párrafo segundo del apartado 3.** «La base
imponible total» es la suma de las dos bases imponibles, la general y la del ahorro. El límite es
33.000,00 en individual y 52.800,00 en conjunta, y el párrafo segundo del apartado 3 lo incrementa
«en un 20 %» para las familias numerosas o monoparentales del art. 7.7 de la Ley 8/2018 y «en un
30 %» para las familias numerosas de categoría especial. Las cuatro cifras incrementadas son, por
aritmética directa: 33.000,00 × 1,2 = **39.600,00**; 52.800,00 × 1,2 = **63.360,00**; 33.000,00 × 1,3
= **42.900,00** y 52.800,00 × 1,3 = **68.640,00**. El incremento alcanza a los dos modos de
tributación, no solo al de la conjunta, y el de la categoría especial sustituye al del 20 % (una
familia numerosa de categoría especial es también una familia numerosa; el texto dice «en el caso
particular ... en un 30 %», no «un 30 % adicional»). El límite es un requisito de **no superar**, es
decir `<=` (ADR 003 §1.1, fila «no supere»): la base exactamente igual al límite queda dentro.

**Suelo y requisitos.** «Se podrá deducir» no crea deducción cuando falta cualquier requisito: si
`requirements_met` es falso, o la edad no encaja, o la base imponible total supera el límite, la
deducción es `$0.00` (suelo de ADR 003 §4.1, que además impide que un `rent_paid` negativo genere
una deducción negativa).

Fórmula deducida: `tramo = min(tipo × rent_paid, tope)`;
`deducción = max($0, tramo)` si (edad **y** `requirements_met` **y** base total `<=` límite) y
`$0.00` en cualquier otro caso. El tipo y el tope son los del tramo que elige
`enhanced_tier_circumstances_met`.

**Redondeo.** La cadena `tipo × rent_paid` y el recorte del tope van en `decimal` y hay **una sola**
conversión a `money` al final (ADR 003 §3.d), con la mitad alejándose de cero
(`fiscal_types.catala_en.md:208`). Los casos de §2 y §12 están elegidos para que el redondeo se vea:
150,015 → 150,02 y no 150,01.

### 1.2 Art. 4 quinquies (`BalearicIslandsJobRelocationRentDeduction`)

Mismo esquema, con un único tramo: `min(0,15 × rent_paid, $440)`; el límite de renta de la letra c)
es el del art. 3 bis.2 **sin incrementos** (33.000,00 en individual y 52.800,00 en conjunta: el
art. 4 quinquies no tiene párrafo de incremento), y los requisitos de las letras a) a f) —vivienda
ocupada, fianza en el Instituto Balear de la Vivienda, identificación del arrendador, justificación
documental y traslado de tres años como máximo— llegan agregados en `requirements_met`.

`deducción = max($0, min(0,15 × rent_paid, $440))` si `requirements_met` y base total `<=` límite;
`$0.00` si no. La spec congela el art. 4 quinquies.2 sin prorrateo: en conjunta la deducción se
aplica entera a cada contribuyente que traslada su residencia, así que el modo de tributación solo
mueve el límite de renta, nunca divide la cuantía.

### 1.3 Lo que este ticket no puede probar (y por qué)

- **No hay escala autonómica en este módulo.** La escala del IRPF balear es el art. 1 y vive en
  `BalearicIslands_scale` (W2-IB-01); aquí no hay tramos ni «cuota íntegra» que comprobar.
- **No hay `label` ni `exception`.** Ninguno de los dos artículos declara incompatibilidades entre
  sí: el art. 3 bis regula la vivienda habitual en las islas y el art. 4 quinquies el traslado
  temporal a otra isla. La única exclusión del texto (art. 3 bis.1.c) frente a la deducción por
  inversión en vivienda habitual) es estatal y entra por `requirements_met`, no es un conflicto
  entre deducciones de este fragmento.
- **Los umbrales de 30 años, 183 días, 70 quilómetros y un año de contrato no tienen frontera
  numérica en estos scopes.** La spec congelada los agrega en dos booleanos del llamador
  (`enhanced_tier_circumstances_met` para los 30 años y los 183 días; `requirements_met` para el año
  de contrato y los 70 quilómetros). Este fichero prueba su efecto (el booleano cambia el tramo y
  el importe), no su cálculo: la frontera de esas magnitudes pertenece al llamador y a
  `Fiscal_types.CompletedAge`. Queda anotado como duda en el cierre del ticket.
- **`boundary_dates` no es ejercitable dentro de los scopes**, porque ninguno de los dos recibe una
  fecha: la edad llega como entero ya cumplido. La evidencia de fecha se deja documentada en §11 con
  los literales `|1960-02-29|`, `|2026-02-28|` y `|2024-02-29|`, que son los que rompen el cómputo
  de `CompletedAge` (29 de febrero en año no bisiesto y fin de mes), pero la aritmética de esa fecha
  se prueba en `W1-11`, no aquí.

## 2. Art. 3 bis.1 — el tipo del 15 % y su redondeo

Perfil del tramo estándar que se repite en §2, §3, §6, §7 y §4: 30 años cumplidos
(`taxpayer_age = 30`, menor de 36), sin actividad laboral, sin circunstancias del apartado 3
(`enhanced_tier_circumstances_met = false`), sin familia numerosa, `requirements_met = true`,
`general_tax_base = $20,000.00` y `savings_tax_base = $0.00` (base total 20.000,00, muy por debajo
de los 33.000,00 del límite individual) y tributación individual.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tipo_1_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tipo_1_000_00:
  # 15 % × 1.000,00 = 150,00 exactos → $150.00.
  definition result.rent_paid equals $1,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tipo_Mitad_Al_Alza:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tipo_Mitad_Al_Alza:
  # 15 % × 1.000,10 = 150,015 → el tercer decimal es justo la mitad: se redondea
  # alejándose de cero (fiscal_types.catala_en.md:208) → $150.02, no $150.01.
  definition result.rent_paid equals $1,000.10
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $150.02
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tipo_1_234_55:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tipo_1_234_55:
  # 15 % × 1.234,55 = 185,1825 → tercer decimal 2, se queda en $185.18.
  definition result.rent_paid equals $1,234.55
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $185.18
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tipo_1_234_57:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tipo_1_234_57:
  # 15 % × 1.234,57 = 185,1855 → por encima de la mitad del céntimo → $185.19.
  definition result.rent_paid equals $1,234.57
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $185.19
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Base_0_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Base_0_00:
  # Base $0.00: 15 % × 0,00 = 0,00 → $0.00, y no un importe negativo ni el tope.
  definition result.rent_paid equals $0.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Base_0_01:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Base_0_01:
  # $0.01 de alquiler: 15 % × 0,01 = 0,0015 → por debajo del céntimo → $0.00.
  definition result.rent_paid equals $0.01
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Base_0_10:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Base_0_10:
  # $0.10 de alquiler: 15 % × 0,10 = 0,015 → mitad al alza → $0.02. Es el céntimo
  # más pequeño que la deducción puede llegar a producir.
  definition result.rent_paid equals $0.10
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.02
```

## 3. Art. 3 bis.1 — tope de 530 euros anuales

El tope muerde cuando 15 % × alquiler supera 530,00. El alquiler que lo iguala es
530 ÷ 0,15 = 3.533,3333…, que no es un importe en céntimos: la frontera se prueba por los dos
lados, con el redondeo como tercer caso.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tope_530_Bajo:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tope_530_Bajo:
  # 15 % × 3.500,00 = 525,00, por debajo del tope → $525.00.
  definition result.rent_paid equals $3,500.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $525.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tope_530_Redondeo:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tope_530_Redondeo:
  # 15 % × 3.533,30 = 529,995 → mitad al alza → $530.00: el redondeo llega al tope
  # sin que el tope haya recortado nada (529,995 < 530).
  definition result.rent_paid equals $3,533.30
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $530.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tope_530_Rasante:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tope_530_Rasante:
  # 15 % × 3.533,33 = 529,9995 → $530.00, justo por debajo del tope.
  definition result.rent_paid equals $3,533.33
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $530.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tope_530_Muerde:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tope_530_Muerde:
  # 15 % × 3.533,40 = 530,01 → el tope lo recorta a $530.00 (el céntimo de más no
  # se deduce; sin tope saldría $530.01).
  definition result.rent_paid equals $3,533.40
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $530.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tope_530_4_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tope_530_4_000_00:
  # 15 % × 4.000,00 = 600,00 → tope → $530.00. Descartado el tope del tramo del
  # 20 % (650,00) y la suma de ambos tramos (1.180,00).
  definition result.rent_paid equals $4,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $530.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tope_530_10_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tope_530_10_000_00:
  # 15 % × 10.000,00 = 1.500,00 → tope → $530.00, por mucho que el alquiler crezca.
  definition result.rent_paid equals $10,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $530.00
```

## 4. Art. 3 bis.3 — el tramo del 20 %: tipo, tope de 650 euros y alternatividad

Perfil del tramo reforzado: 25 años, sin actividad, `enhanced_tier_circumstances_met = true`, sin
familia numerosa, `requirements_met = true`, base 20.000,00 en individual. El alquiler que iguala el
tope es 650 ÷ 0,20 = 3.250,00 exactos, de modo que aquí la frontera sí cae en céntimos.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_Tipo_1_000_10:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_Tipo_1_000_10:
  # 20 % × 1.000,10 = 200,020 → $200.02. Discrimina el tipo del apartado 3 frente
  # al 15 % de §2, que con la misma base daría $150.02.
  definition result.rent_paid equals $1,000.10
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $200.02
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_3_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_3_000_00:
  # 20 % × 3.000,00 = 600,00 < 650,00 → $600.00 (con el 15 % serían $450.00).
  definition result.rent_paid equals $3,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_Tope_649_99:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_Tope_649_99:
  # u − 0,01 del tope del apartado 3: 20 % × 3.249,95 = 649,99 exactos → $649.99.
  definition result.rent_paid equals $3,249.95
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $649.99
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_Tope_650_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_Tope_650_00:
  # u del tope: 20 % × 3.250,00 = 650,00 exactos → $650.00. Es el único alquiler en
  # céntimos que coincide con el tope sin que este recorte nada.
  definition result.rent_paid equals $3,250.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $650.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_Tope_650_01:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_Tope_650_01:
  # u + 0,01 del tope: 20 % × 3.250,05 = 650,01 → $650.01 y el tope lo recorta a $650.00.
  definition result.rent_paid equals $3,250.05
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $650.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_Tope_3_500_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_Tope_3_500_00:
  # 20 % × 3.500,00 = 700,00 → tope → $650.00. Con este mismo alquiler el tramo del
  # 15 % (§3) daría $525.00, así que el caso separa los dos topes.
  definition result.rent_paid equals $3,500.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $650.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tramos_Alternativos:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Tramos_Alternativos:
  # Mismo alquiler de 2.000,00 que en el tramo reforzado pero con enhanced = false:
  # la deducción es el 15 %, $300.00, y no la suma 300,00 + 400,00 = 700,00 ni el
  # 20 %. La edad es 35 y no 25 porque el art. 3 bis.3 hace menor de treinta años al
  # contribuyente de 25 y ese supuesto obliga al 20 %: con 35 años sigue entrando por
  # el art. 3 bis.1 («menores de treinta y seis») y puede no tener ninguna de las
  # circunstancias del apartado 3 (sin discapacidad, sin familia numerosa, sin alta
  # en el RETA), que es el único estado en el que el texto permite el 15 %.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 35
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_No_Suma:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art3bis_Reforzado_No_Suma:
  # Con enhanced = true y el alquiler holgado (4.000,00) el resultado es el tope del
  # tramo reforzado, $650.00: no 650,00 + 530,00 = 1.180,00 (D-IB-02).
  definition result.rent_paid equals $4,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $650.00
```

## 5. Art. 3 bis.1 — condición de edad: 36 años y 65 años

«Menores de treinta y seis años» es `< 36`. «Mayores de sesenta y cinco años que no ejerzan ninguna
actividad laboral o profesional» se lee aquí como `>= 65` **y** `not` actividad, que es la frontera
que fija ADR 002 para «mayores de» con el Manual de la AEAT como evidencia; el texto literal dice
«mayores de» y no «de sesenta y cinco o más», así que la frontera queda como duda con `needs_adr` en
el cierre del ticket. Salvo los dos casos que prueban el tramo del apartado 3
(`Edad_30_Reforzado` y `Edad_0`), en todos `requirements_met = true`, base 20.000,00 individual,
alquiler 2.000,00 (15 % = 300,00) y `enhanced_tier_circumstances_met = false`.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Edad_35:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Edad_35:
  # u − 1 año del umbral de 36: 35 < 36, entra → $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 35
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Edad_36:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Edad_36:
  # u del umbral de 36: «menores de» es estricto, así que 36 años quedan fuera de la
  # primera rama y, al no llegar a 65, no hay deducción → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 36
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Edad_64_Sin_Actividad:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Edad_64_Sin_Actividad:
  # u − 1 año del umbral de 65: 64 años, sin actividad, pero todavía no es «mayor de
  # sesenta y cinco» ni menor de 36 → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 64
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Edad_65_Sin_Actividad:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Edad_65_Sin_Actividad:
  # u del umbral de 65: «mayores de sesenta y cinco años» entra desde los 65 y sin
  # actividad laboral o profesional → $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 65
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Edad_65_Con_Actividad:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Edad_65_Con_Actividad:
  # A los 65 años la segunda rama exige «que no ejerzan ninguna actividad laboral o
  # profesional»: con actividad, $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 65
  definition result.taxpayer_carries_out_labour_or_professional_activity equals true
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Edad_70_Con_Actividad:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Edad_70_Con_Actividad:
  # 70 años con actividad: fuera de las dos ramas de edad → $0.00, aunque el alquiler
  # y la base imponible estén en regla.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 70
  definition result.taxpayer_carries_out_labour_or_professional_activity equals true
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Edad_30_Reforzado:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Edad_30_Reforzado:
  # u del umbral de 30 años del apartado 3: con 30 años exactos el contribuyente ya no
  # es «menor de treinta años», así que el tramo del 20 % solo puede venir de otra de
  # las circunstancias del apartado 3 (aquí, por ejemplo, una discapacidad del 33 %),
  # que es lo que declara el llamador en enhanced_tier_circumstances_met. La condición
  # de edad del apartado 1 se sigue cumpliendo (30 < 36) y la deducción es el 20 % de
  # 2.000,00 = $400.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Edad_0:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Edad_0:
  # Límite inferior del dominio entero de la edad: 0 años cumplidos es «menor de
  # treinta y seis» (art. 3 bis.1) y también «menor de treinta años» (art. 3 bis.3,
  # primera circunstancia), así que el tramo es el del 20 % y no el del 15 %:
  # 20 % × 1.000,00 = $200.00. El scope no tiene que proteger la edad (la entrega
  # calculada el llamador), pero no puede dar un importe negativo ni rechazar el 0.
  definition result.rent_paid equals $1,000.00
  definition result.taxpayer_age equals 0
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $200.00
```

## 6. Art. 3 bis.2 — límite de 33.000 euros en tributación individual

La base imponible total es la suma de la general y la del ahorro, y el requisito es «no supere», es
decir `<=`: 33.000,00 exactos quedan dentro. Perfil estándar de §2 (30 años, alquiler 2.000,00,
`enhanced_tier_circumstances_met = false`, sin familia numerosa).

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_32_999_99:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_32_999_99:
  # u − 0,01 del límite individual: 32.999,99 no lo supera → $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_33_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_33_000_00:
  # u del límite individual: 33.000,00 es «no superar» el límite (ADR 003 §1.1) →
  # $300.00 y no $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_33_000_01:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_33_000_01:
  # u + 0,01 del límite individual: 33.000,01 ya lo supera → $0.00, aunque el alquiler
  # y la edad estén en regla.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_Suma_Exacta:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_Suma_Exacta:
  # La base imponible total es la suma: 20.000,00 + 13.000,00 = 33.000,00 → dentro
  # del límite → $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_Suma_Un_Centimo:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_Suma_Un_Centimo:
  # 20.000,00 + 13.000,01 = 33.000,01, un céntimo por encima del límite → $0.00. Si
  # el módulo mirase solo la base general, daría $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_Solo_Ahorro:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_Solo_Ahorro:
  # Base general $0.00 y base del ahorro 33.000,01: el límite también se supera con
  # la base del ahorro sola → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $33,000.01
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

## 7. Art. 3 bis.2 — límite de 52.800 euros en tributación conjunta

`filing_mode = Joint`, sin familia numerosa, perfil estándar (30 años, alquiler 2.000,00).

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Limite_Conj_52_799_99:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Limite_Conj_52_799_99:
  # u − 0,01 del límite conjunto: 30.000,00 + 22.799,99 = 52.799,99 → $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $22,799.99
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Limite_Conj_52_800_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Limite_Conj_52_800_00:
  # u del límite conjunto: 30.000,00 + 22.800,00 = 52.800,00, exactamente el límite
  # y por tanto dentro («no supere») → $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $22,800.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Limite_Conj_52_800_01:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Limite_Conj_52_800_01:
  # u + 0,01 del límite conjunto: 52.800,01 → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $22,800.01
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Limite_Conj_40_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Limite_Conj_40_000_00:
  # La misma base de 40.000,00 conyugal: en conjunta no supera 52.800,00 → $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_40_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Limite_Ind_40_000_00:
  # Mismo caso que el anterior en tributación individual: 40.000,00 supera los
  # 33.000,00 → $0.00. Es el par que discrimina el modo de tributación.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

## 8. Art. 3 bis.3, párrafo segundo — límites incrementados en un 20 %: 39.600 y 63.360

Familia numerosa o monoparental del art. 7.7 de la Ley 8/2018 sin categoría especial
(`large_family_general_or_single_parent_category = true`, `large_family_special_category = false`),
contribuyente de 25 años con `enhanced_tier_circumstances_met = true` (la pertenencia a la familia
numerosa es una de las circunstancias del apartado 3) y alquiler 2.000,00, cuyo 20 % es 400,00.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr20_Ind_39_599_99:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr20_Ind_39_599_99:
  # u − 0,01 del límite incrementado en individual: 33.000,00 × 1,20 = 39.600,00, y
  # 39.599,99 queda por debajo → 20 % × 2.000,00 = $400.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $39,599.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr20_Ind_39_600_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr20_Ind_39_600_00:
  # u del límite incrementado en individual: 39.600,00 exactos quedan dentro → $400.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $39,600.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr20_Ind_39_600_01:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr20_Ind_39_600_01:
  # u + 0,01 del límite incrementado en individual: 39.600,01 → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $39,600.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr20_Ind_35_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr20_Ind_35_000_00:
  # 35.000,00 supera el límite básico de 33.000,00 pero no el incrementado; con el
  # incremento del 20 % hay deducción → $400.00. Sin él saldría $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr20_Conj_63_359_99:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr20_Conj_63_359_99:
  # u − 0,01 del límite conjunto incrementado: 52.800,00 × 1,20 = 63.360,00; base
  # 40.000,00 + 23.359,99 = 63.359,99 → $400.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $23,359.99
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr20_Conj_63_360_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr20_Conj_63_360_00:
  # u del límite conjunto incrementado: 40.000,00 + 23.360,00 = 63.360,00 → $400.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $23,360.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr20_Conj_63_360_01:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr20_Conj_63_360_01:
  # u + 0,01 del límite conjunto incrementado: 63.360,01 → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $23,360.01
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr20_Conj_55_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr20_Conj_55_000_00:
  # 55.000,00 supera el límite básico de la conjunta (52.800,00) y no el
  # incrementado (63.360,00) → $400.00, lo que prueba que el 20 % también se aplica
  # al modo conjunto y no solo al individual.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

## 9. Art. 3 bis.3, párrafo segundo — límites incrementados en un 30 %: 42.900 y 68.640

Familia numerosa de categoría especial: `large_family_special_category = true`. El párrafo segundo
dice «en el caso particular de familias numerosas de categoría especial, en un 30 %», de modo que el
30 % sustituye al 20 % (no se suma: 33.000,00 × 1,5 = 49.500,00 no está en el texto) y el límite es
33.000,00 × 1,30 = 42.900,00 en individual y 52.800,00 × 1,30 = 68.640,00 en conjunta.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr30_Ind_42_899_99:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr30_Ind_42_899_99:
  # u − 0,01 del límite del 30 % en individual: 42.899,99 → $400.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,899.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr30_Ind_42_900_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr30_Ind_42_900_00:
  # u del límite del 30 % en individual: 33.000,00 × 1,30 = 42.900,00 exactos → $400.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,900.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr30_Ind_42_900_01:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr30_Ind_42_900_01:
  # u + 0,01 del límite del 30 % en individual: 42.900,01 → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,900.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr30_Ind_41_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr30_Ind_41_000_00:
  # 41.000,00 está por encima del límite del 20 % (39.600,00) y por debajo del del
  # 30 % (42.900,00): con categoría especial hay deducción → $400.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $41,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr30_Conj_68_639_99:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr30_Conj_68_639_99:
  # u − 0,01 del límite del 30 % en conjunta: 52.800,00 × 1,30 = 68.640,00; base
  # 40.000,00 + 28.639,99 = 68.639,99 → $400.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $28,639.99
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr30_Conj_68_640_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr30_Conj_68_640_00:
  # u del límite del 30 % en conjunta: 40.000,00 + 28.640,00 = 68.640,00 → $400.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $28,640.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr30_Conj_68_640_01:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr30_Conj_68_640_01:
  # u + 0,01 del límite del 30 % en conjunta: 68.640,01 → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $28,640.01
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr30_Prevalece_Sobre_20:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr30_Prevalece_Sobre_20:
  # Los dos booleanos a cierto (una familia numerosa de categoría especial lo es
  # también «sin» categoría especial): el límite es 42.900,00 (× 1,30) y no 39.600,00
  # (× 1,20) ni 49.500,00 (× 1,50). Aquí la base de 42.900,00 exactos → $400.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,900.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr30_Prevalece_Conj_65_000:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr30_Prevalece_Conj_65_000:
  # Los dos booleanos a cierto en conjunta con 65.000,00: por encima de 63.360,00 y
  # por debajo de 68.640,00 → $400.00. Prueba que el 30 % prevalece y que el límite
  # conjunto no se queda en el incremento del 20 %.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $65,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Incr30_Prevalece_Conj_68_640_01:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Incr30_Prevalece_Conj_68_640_01:
  # Los dos booleanos a cierto en conjunta: el límite es 68.640,00 y 68.640,01 ya lo
  # supera → $0.00. Si el módulo sumara los dos incrementos (33.000,00 + 20 % + 30 %
  # = × 1,50 → 79.200,00 en conjunta) este caso daría $400.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $28,640.01
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

## 10. Art. 3 bis.1 letras a) a c) — `requirements_met` manda sobre todo lo demás

El llamador agrega en `requirements_met` el contrato de un año o más (letra a), la ausencia de otra
vivienda a menos de 70 quilómetros durante al menos la mitad del periodo (letra b) y la ausencia de
deducción por inversión en vivienda habitual (letra c). Si falta, no hay deducción aunque todo lo
demás esté en regla.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Requisitos_No_Cumplidos:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Requisitos_No_Cumplidos:
  # Contribuyente de 30 años, alquiler 2.000,00 y base imponible holgada, pero
  # requirements_met = false → $0.00 (ni $300.00 ni el tope).
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals false
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Requisitos_No_Reforzado:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Requisitos_No_Reforzado:
  # El apartado 3 exige «que se cumplan los requisitos establecidos en el apartado 1»:
  # con enhanced = true y el alquiler por encima del tope (4.000,00), la falta de
  # requisitos deja la deducción en $0.00 y no en $650.00.
  definition result.rent_paid equals $4,000.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals false
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Requisitos_No_Conjunta:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Requisitos_No_Conjunta:
  # El apartado 2 solo deja deducir en conjunta a los contribuyentes «que cumplan
  # las condiciones establecidas en el apartado anterior»: con requirements_met =
  # false y base 30.000,00 en conjunta → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.requirements_met equals false
  assertion result.primary_residence_rent_deduction = $0.00
```

## 11. Art. 3 bis — `negative_money` y `boundary_dates`

Clase de entrada `negative_money`: un importe negativo literal no puede producir una deducción
negativa (suelo de ADR 003 §4.1) ni desbordar el tope. Clase `boundary_dates`: los dos scopes de este
ticket no reciben fechas —la edad llega ya cumplida en años enteros, `Fiscal_types.CompletedAge`
(ADR 002)—, así que la evidencia de fecha se deja documentada aquí con los literales que rompen el
cómputo de plazos: el 29 de febrero de un año bisiesto `|1960-02-29|` que en 2026 cae en
`|2026-02-28|` (fin de mes, año no bisiesto) y el propio `|2024-02-29|`. El caso que sigue comprueba
lo único que este scope puede comprobar de esa cadena: que 66 años cumplidos, que es lo que devuelve
`CompletedAge` para ese contribuyente, entran por la rama de «mayores de sesenta y cinco años».

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Negativo_Alquiler:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Negativo_Alquiler:
  # Alquiler negativo -$100.00: el suelo $0 hace que la deducción sea $0.00 y no
  # -$15.00 (ADR 003 §4.1).
  definition result.rent_paid equals -$100.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Negativo_Alquiler_Reforzado:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Negativo_Alquiler_Reforzado:
  # Alquiler -$10.00 en el tramo del 20 %: 20 % × (-10,00) = -2,00 → suelo → $0.00.
  definition result.rent_paid equals -$10.00
  definition result.taxpayer_age equals 25
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Negativo_Base_General:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Negativo_Base_General:
  # Base imponible general negativa (-$5.000,00) y base del ahorro $0.00: la base
  # total es -5.000,00, no supera el límite y la deducción del 15 % del alquiler
  # sigue siendo $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Negativo_Base_Ahorro:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Negativo_Base_Ahorro:
  # La base del ahorro negativa (-$3.000,00) compensa la general: 33.000,00 -
  # 3.000,00 = 30.000,00 ≤ 33.000,00 → $300.00. Si el módulo tomara el valor
  # absoluto de cada base o rechazara el negativo, cambiaría el resultado.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals -$3,000.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Edad_66_Desde_29_Febrero:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Edad_66_Desde_29_Febrero:
  # Frontera de fecha documentada: nacido el 29 de febrero de un año bisiesto, a la
  # fecha de devengo de 2026 (año no bisiesto) el aniversario se recorta al último
  # día de febrero y el contribuyente tiene 66 años cumplidos (ADR 003 §1.4, art. 5.1
  # CC). Este scope recibe esos 66 años ya calculados y, sin actividad, entra por la
  # rama «mayores de sesenta y cinco años»: 15 % × 2.000,00 = $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.taxpayer_age equals 66
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  assertion result.primary_residence_rent_deduction = $300.00
```

## 12. Art. 4 quinquies — el tipo del 15 %, el tope de 440 euros y el redondeo

Perfil de este bloque: `requirements_met = true`, `general_tax_base = $20,000.00`,
`savings_tax_base = $0.00` (base total 20.000,00, por debajo de los 33.000,00 individuales) y
tributación individual. El alquiler que iguala el tope es 440 ÷ 0,15 = 2.933,3333…

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tipo_1_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tipo_1_000_00:
  # 15 % × 1.000,00 = 150,00 → $150.00.
  definition result.rent_paid equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tipo_Mitad_Al_Alza:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tipo_Mitad_Al_Alza:
  # 15 % × 1.000,10 = 150,015 → mitad al alza → $150.02.
  definition result.rent_paid equals $1,000.10
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $150.02
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Base_0_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Base_0_00:
  # Sin gasto de alquiler: 15 % × 0,00 = $0.00.
  definition result.rent_paid equals $0.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Base_0_01:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Base_0_01:
  # $0.01 de alquiler: 15 % × 0,01 = 0,0015 → $0.00.
  definition result.rent_paid equals $0.01
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_2_900_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_2_900_00:
  # 15 % × 2.900,00 = 435,00, por debajo del tope → $435.00.
  definition result.rent_paid equals $2,900.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $435.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tope_440_Redondeo:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tope_440_Redondeo:
  # 15 % × 2.933,30 = 439,995 → mitad al alza → $440.00.
  definition result.rent_paid equals $2,933.30
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $440.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tope_440_Rasante:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tope_440_Rasante:
  # 15 % × 2.933,33 = 439,9995 → $440.00, justo por debajo del tope.
  definition result.rent_paid equals $2,933.33
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $440.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tope_440_Muerde:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tope_440_Muerde:
  # 15 % × 2.933,40 = 440,01 → $440.01 y el tope lo recorta a $440.00.
  definition result.rent_paid equals $2,933.40
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $440.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tope_3_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tope_3_000_00:
  # 15 % × 3.000,00 = 450,00 → $440.00, y no los 450,00 ni los 650,00 del art. 3 bis.
  definition result.rent_paid equals $3,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $440.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tope_10_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Tope_10_000_00:
  # 15 % × 10.000,00 = 1.500,00 → $440.00.
  definition result.rent_paid equals $10,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $440.00
```

## 13. Art. 4 quinquies.1.c) — límites de 33.000 y 52.800 euros, sin incrementos

El art. 4 quinquies no tiene párrafo de incremento del límite: sus cifras se quedan en 33.000,00
(individual) y 52.800,00 (conjunta). Alquiler 2.000,00 → 15 % = 300,00.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Limite_Ind_32_999_99:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Limite_Ind_32_999_99:
  # u − 0,01 del límite individual: 20.000,00 + 12.999,99 = 32.999,99 → $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $12,999.99
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Limite_Ind_33_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Limite_Ind_33_000_00:
  # u del límite individual: 20.000,00 + 13.000,00 = 33.000,00 → $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Limite_Ind_33_000_01:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Limite_Ind_33_000_01:
  # u + 0,01 del límite individual: 33.000,01 → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Limite_Conj_52_799_99:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Limite_Conj_52_799_99:
  # u − 0,01 del límite conjunto: 30.000,00 + 22.799,99 = 52.799,99 → $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $22,799.99
  definition result.filing_mode equals Joint
  assertion result.job_relocation_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Limite_Conj_52_800_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Limite_Conj_52_800_00:
  # u del límite conjunto: 30.000,00 + 22.800,00 = 52.800,00 → $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $22,800.00
  definition result.filing_mode equals Joint
  assertion result.job_relocation_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Limite_Conj_52_800_01:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Limite_Conj_52_800_01:
  # u + 0,01 del límite conjunto: 52.800,01 → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $22,800.01
  definition result.filing_mode equals Joint
  assertion result.job_relocation_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Conj_40_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Conj_40_000_00:
  # 40.000,00 en conjunta no supera 52.800,00 → 15 % × 2.000,00 = $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.job_relocation_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Ind_40_000_00:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Ind_40_000_00:
  # El mismo caso en individual: 40.000,00 supera 33.000,00 → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Sin_Incremento:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Sin_Incremento:
  # 39.600,00, que es el límite incrementado del art. 3 bis.3 para familias
  # numerosas, aquí no vale: el art. 4 quinquies no incrementa nada y la base supera
  # los 33.000,00 individuales → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $39,600.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $0.00
```

## 14. Art. 4 quinquies.1 letras a) a f) y `negative_money`

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Requisitos_No:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Requisitos_No:
  # Sin fianza en el Instituto Balear de la Vivienda, sin identificar al arrendador o
  # con un traslado de más de tres años, requirements_met = false → $0.00.
  definition result.rent_paid equals $2,000.00
  definition result.requirements_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Requisitos_No_Tope:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Requisitos_No_Tope:
  # Con el alquiler por encima del tope (5.000,00) y los requisitos incumplidos, el
  # resultado es $0.00 y no $440.00.
  definition result.rent_paid equals $5,000.00
  definition result.requirements_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Negativo_Alquiler:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Negativo_Alquiler:
  # Alquiler negativo -$250.00: 15 % × (-250,00) = -37,50 → suelo → $0.00.
  definition result.rent_paid equals -$250.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Negativo_Base:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Art4quinquies_Negativo_Base:
  # Base general negativa (-$5.000,00): la base total no supera el límite y la
  # deducción del 15 % de 2.000,00 sigue siendo $300.00.
  definition result.rent_paid equals $2,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.job_relocation_rent_deduction = $300.00
```

## 15. Compatibilidad de las dos deducciones

El art. 3 bis y el art. 4 quinquies responden a supuestos distintos (vivienda habitual en las illes
frente al traslado temporal a otra isla) y ningún precepto los declara incompatibles: dos scopes
independientes pueden dar deducción a la misma persona, y la spec no declara ningún `label` ni
`exception` entre ellos. Los dos casos siguientes fijan los dos importes a la vez para que la
auditoría compruebe que ninguno de los dos scopes contamina al otro.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Compatibilidad_15:
  output result_a scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
  output result_b scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Compatibilidad_15:
  # Contribuyente de 30 años que alquila su vivienda habitual en la isla de origen y
  # además alquila vivienda en otra isla por traslado laboral: art. 3 bis → 15 % ×
  # 2.000,00 = $300.00; art. 4 quinquies → 15 % × 2.000,00 = $300.00. Ninguno resta.
  definition result_a.rent_paid equals $2,000.00
  definition result_a.taxpayer_age equals 30
  definition result_a.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result_a.enhanced_tier_circumstances_met equals false
  definition result_a.large_family_general_or_single_parent_category equals false
  definition result_a.large_family_special_category equals false
  definition result_a.general_tax_base equals $20,000.00
  definition result_a.savings_tax_base equals $0.00
  definition result_a.filing_mode equals Individual
  definition result_a.requirements_met equals true
  definition result_b.rent_paid equals $2,000.00
  definition result_b.requirements_met equals true
  definition result_b.general_tax_base equals $20,000.00
  definition result_b.savings_tax_base equals $0.00
  definition result_b.filing_mode equals Individual
  assertion result_a.primary_residence_rent_deduction = $300.00
  assertion result_b.job_relocation_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB04_Compatibilidad_Topes:
  output result_a scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
  output result_b scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_Oracle_BalearicIslands_IB04_Compatibilidad_Topes:
  # Con 25 años, tramo reforzado y el mismo alquiler de 4.000,00 en los dos scopes:
  # art. 3 bis → min(20 % × 4.000,00 = 800,00, 650,00) = $650.00; art. 4 quinquies →
  # min(15 % × 4.000,00 = 600,00, 440,00) = $440.00. Cada tope muerde en su scope y
  # el tope de 650,00 no se traslada a la deducción por traslado.
  definition result_a.rent_paid equals $4,000.00
  definition result_a.taxpayer_age equals 25
  definition result_a.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result_a.enhanced_tier_circumstances_met equals true
  definition result_a.large_family_general_or_single_parent_category equals false
  definition result_a.large_family_special_category equals false
  definition result_a.general_tax_base equals $20,000.00
  definition result_a.savings_tax_base equals $0.00
  definition result_a.filing_mode equals Individual
  definition result_a.requirements_met equals true
  definition result_b.rent_paid equals $4,000.00
  definition result_b.requirements_met equals true
  definition result_b.general_tax_base equals $20,000.00
  definition result_b.savings_tax_base equals $0.00
  definition result_b.filing_mode equals Individual
  assertion result_a.primary_residence_rent_deduction = $650.00
  assertion result_b.job_relocation_rent_deduction = $440.00
```
