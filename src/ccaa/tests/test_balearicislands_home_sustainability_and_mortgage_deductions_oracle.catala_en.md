> Using BalearicIslands_home_sustainability_and_mortgage_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-IB-03 Deducción por inversiones de mejora de la sostenibilidad de la vivienda habitual y por el incremento del coste de préstamos hipotecarios a tipo variable

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (BOE-A-2014-6925, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), artículo **3** (líneas 242-277) y artículo **3 quater**
(líneas 318-337). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/illes_balears.json`, con huella
`ca656a410cd3049fc6e44b5f13ca44256ce44b7c149c8fe78bf178c797df76c7`: dos scopes
(`BalearicIslandsSustainabilityInvestmentDeduction` y `BalearicIslandsVariableMortgageInterestDeduction`).

## 0. Texto literal de los artículos (cita del BOE, sin resumir)

### Artículo 3 — Deducción por sostenibilidad de la vivienda habitual (líneas 242-277)

```text
#### Sección 3.ª Deducciones autonómicas sobre la cuota íntegra

> <small>Se añade por la disposición final 2.4 de la Ley 13/2014, de 29 de diciembre. [Ref. BOE-A-2015-1059](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1059).</small>

###### Artículo 3. Deducción autonómica por determinadas inversiones de mejora de la sostenibilidad de la vivienda habitual.

1\. Se establece una deducción del 50% del importe de las inversiones que mejoren la calidad y la sostenibilidad de las viviendas, que se hagan en el inmueble, situado en las Illes Balears, que constituya o vaya a constituir la vivienda habitual del contribuyente o de un arrendatario en virtud de un contrato de alquiler suscrito con el contribuyente sometido a la legislación de arrendamientos urbanos. A este efecto, se entiende que mejoran la calidad y la sostenibilidad de las viviendas las siguientes inversiones:

a) La instalación de equipos de generación o que permitan utilizar energías renovables como la energía solar, la biomasa o la geotermia que reduzcan el consumo de energía convencional térmica o eléctrica del edificio. Incluirá la instalación de cualquier tecnología, sistema o equipo de energía renovable, como instalaciones de generación solar fotovoltaica para autoconsumo, paneles solares térmicos, a fin de contribuir a la producción de agua caliente sanitaria demandada por las viviendas, o la producción de agua caliente para las instalaciones de climatización.

b) Las de mejora de las instalaciones de suministro e instalación de mecanismos que favorezcan el ahorro de agua, así como la implantación de redes de saneamiento separativas en el edificio y otros sistemas que favorezcan la reutilización de las aguas grises y pluviales en el mismo edificio o en la parcela o que reduzcan el volumen de vertido al sistema público de alcantarillado.

2\. La base de la deducción por inversiones en la vivienda corresponderá al importe realmente satisfecho por el contribuyente para realizar las inversiones a que se refiere el apartado anterior, con un límite máximo de 10.000 euros por periodo impositivo.

3\. En todo caso, para la aplicación de la deducción se mejorará como mínimo en un nivel la calificación de la eficiencia energética de la vivienda habitual. A tal efecto, se requerirá el registro de los certificados de eficiencia energética de la vivienda conforme a lo dispuesto en el Real decreto 235/2013, de 5 de abril, por el que se aprueba el procedimiento básico para la certificación energética de los edificios, antes y después de realizar las inversiones.

4\. Para poder aplicar esta deducción, la base imponible total del contribuyente no podrá superar el importe de 33.000 euros en el caso de tributación individual, ni el importe de 52.800 euros en el caso de tributación conjunta.

Asimismo, cuando, de acuerdo con lo previsto en el apartado 1 anterior, el contribuyente sea el arrendador de la vivienda, la aplicación de la deducción requiere que se cumplan los siguientes requisitos:

a) Que la duración del contrato de arrendamiento de la vivienda con un mismo arrendatario sea igual o superior a un año.

b) Que se haya constituido el depósito de la fianza a que se refiere el artículo 36.1 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, a favor del Instituto Balear de la Vivienda.

c) Que el contribuyente declare en el impuesto sobre la renta de las personas físicas el rendimiento derivado de las rentas del arrendamiento de la vivienda como rendimientos del capital inmobiliario.

d) Que el contribuyente no repercuta en el arrendatario el coste de las inversiones citadas en el apartado 1 anterior.

> <small>Se modifica el apartado 4 por la disposición final 2.1 del Decreto-ley 4/2022, de 30 de marzo de 2022. [Ref. BOE-A-2022-9389#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-9389)</small>

> <small>Se modifica por la disposición final 2.1 de la Ley 13/2017, de 29 de diciembre. [Ref. BOE-A-2018-929](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-929)</small>

> <small>Se modifica el apartado 1 por la disposición final 2.2 de la Ley 12/2015, de 29 de diciembre. [Ref. BOE-A-2016-824](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-824).</small>

> <small>Se modifica por la disposición final 2.5 de la Ley 13/2014, de 29 de diciembre. [Ref. BOE-A-2015-1059](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1059).</small>

```

### Artículo 3 quater — Incremento del coste de préstamos hipotecarios a tipo variable (líneas 318-337)

```text
###### Artículo 3 quater. Deducción temporal para compensar el incremento del coste de los préstamos o créditos hipotecarios con tipo de interés variable.

1\. Para el ejercicio fiscal de 2026, se establece una deducción por el coste de los intereses abonados por los contribuyentes en contratos de préstamos o créditos con garantía hipotecaria y con tipo de interés variable suscritos para financiar la adquisición de vivienda, con las condiciones siguientes:

1.ª El inmueble para cuya adquisición se haya constituido la hipoteca es la vivienda habitual del contribuyente.

2.ª El importe de la deducción es la diferencia entre los intereses abonados el año 2026 y los intereses abonados el 2025, con el límite máximo de 400 euros por contribuyente.

2\. Esta deducción será incompatible con la deducción estatal por inversión en vivienda habitual a que se refiere la disposición transitoria decimoctava de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio.

3\. El incremento del coste a que se refiere el apartado 1 debe justificarse mediante un certificado bancario, el cual debe mantenerse a disposición de la administración tributaria.

4\. En todo caso, la aplicación de esta deducción exige que la base imponible total no supere el importe de 52.800 euros en el caso de tributación conjunta y de 33.000 euros en el caso de tributación individual, así como la justificación documental, mediante las facturas o los documentos equivalentes correspondientes, los cuales deben mantenerse a disposición de la administración tributaria.

> <small>Se modifica el apartado 1 por la disposición final 1.1 del Decreto-ley 1/2026, de 1 de abril. [Ref. BOE-A-2026-9525](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-9525)</small>

> <small>Se modifican los apartados 1 y 2 por el art. 3 de la Ley 11/2023, de 23 de noviembre. [Ref. BOE-A-2023-24913](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-24913)</small>

> <small>Se añade por la disposición final 4.3 de la Ley 11/2022, de 28 de diciembre. [Ref. BOE-A-2023-2980](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-2980)</small>

```

## 1. Regla que este fichero deduce a mano del texto del BOE

### 1.1 Art. 3 (`BalearicIslandsSustainabilityInvestmentDeduction`)

El apartado 1 fija el **50 % del importe de las inversiones**; el apartado 2 fija que la **base** de
la deducción es «el importe realmente satisfecho por el contribuyente», «con un límite máximo de
10.000 euros por periodo impositivo». El tope del apartado 2 muerde sobre la **base**, antes del
porcentaje, no sobre el resultado: es el tope de la magnitud que el propio apartado llama «base de la
deducción». Por tanto

```
base     = max(0, min(importe satisfecho, 10.000,00))
deducción = 50 % × base
```

y son dos cantidades distintas: con 25.000,00 de inversión la base es 10.000,00 y la deducción
5.000,00, no 10.000,00 (que es lo que saldría si el tope se aplicara al resultado del 50 %).

Tres condiciones copulativas, todas ellas hechos que el llamador acredita:

- **apartado 3:** «se mejorará como mínimo en un nivel la calificación de la eficiencia energética»
  (`energy_rating_improved`). Si no se acredita, no hay deducción.
- **apartado 4, párrafo primero:** la base imponible **total** no puede superar 33.000 euros en
  individual ni 52.800 en conjunta. «No podrá superar» es `<=` (ADR 003 §1.1): el valor exacto del
  umbral **sí** cumple el límite. «Base imponible total» es la suma de la base general y la del
  ahorro (arts. 48 y 49 LIRPF), de ahí las dos entradas `general_tax_base` y `savings_tax_base`.
- **apartado 4, párrafo segundo:** cuando el contribuyente es el arrendador, los cuatro requisitos
  de las letras a) a d) (`landlord_requirements_met`). Si no se acreditan, no hay deducción.

Y el suelo `$0` de toda deducción (ADR 003 §4.1): una inversión negativa no genera una deducción
negativa.

### 1.2 Art. 3 quater (`BalearicIslandsVariableMortgageInterestDeduction`)

La condición 2.ª define el importe como **diferencia** entre los intereses de 2026 y los de 2025,
«con el límite máximo de 400 euros por contribuyente»:

```
deducción = max(0, min(intereses_2026 − intereses_2025, 400,00))
```

El suelo en `$0` no está en el texto con esas palabras, pero una minoración en cuota no puede ser
negativa (ADR 003 §4.1) y el precepto solo prevé la deducción cuando el coste **se incrementa**: si
los intereses de 2026 son iguales o menores que los de 2025, la deducción es `$0.00`. Además:

- el inmueble debe ser la vivienda habitual y el préstamo debe ser **a tipo variable** (apartado 1,
  hechos del llamador: el scope no recibe campo para ninguno de los dos);
- el incremento se justifica con **certificado bancario** (apartado 3, `bank_certificate_available`);
- la base imponible total no puede superar 33.000 / 52.800 euros (apartado 4), con la misma lectura
  `<=` y la misma suma general + ahorro que el art. 3.4.

### 1.3 Redondeo

La cadena del art. 3 se hace en `decimal` (50 % × base, base ya acotada) y se convierte a `money` una
sola vez, al céntimo más próximo y **mitad al alza** (ADR 003 §3.c.1 y §3.d). De ahí las dos únicas
fronteras de redondeo de este fichero: 50 % × 9.999,99 = 4.999,995 → `$5,000.00`, y 50 % × 0,01 =
0,005 → `$0.01`. La diferencia de intereses del art. 3 quater es una resta de dos `money`: no
introduce fracción de céntimo y no se redondea.

## 2. Art. 3.2 — frontera del tope de la base: 10.000,00

En todo el bloque: `energy_rating_improved = true`, `landlord_requirements_met = true`,
`general_tax_base = $20,000.00`, `savings_tax_base = $0.00` (total 20.000,00 ≤ 33.000,00, límite
del art. 3.4 cumplido) y `filing_mode = Individual`. Lo único que se mueve es la inversión.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_2_Cap_Under_9_999_99:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_2_Cap_Under_9_999_99:
  # u − 0,01 del tope: la base es 9.999,99 (el tope no muerde) y el 50 % da
  # 4.999,995, que al céntimo más próximo y mitad al alza (ADR 003 §3.d) es
  # $5,000.00. Una implementación que truncara daría $4,999.99.
  definition result.investment_amount equals $9,999.99
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_2_Cap_At_10_000_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_2_Cap_At_10_000_00:
  # u del tope: base 10.000,00 exacta, 50 % × 10.000,00 = $5,000.00. El tope es
  # un máximo, no un importe fijo: la deducción no es 10.000,00.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_2_Cap_Over_10_000_01:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_2_Cap_Over_10_000_01:
  # u + 0,01 del tope: la base se acota a 10.000,00 y la deducción es
  # 50 % × 10.000,00 = $5,000.00, no 50 % × 10.000,01 = $5,000.005 → 5.000,01.
  definition result.investment_amount equals $10,000.01
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_2_Cap_Applied_Before_Rate_25_000_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_2_Cap_Applied_Before_Rate_25_000_00:
  # Discrimina el orden tope/porcentaje. Art. 3.2 topa la *base*: base = 10.000,00,
  # deducción = $5,000.00. Topar el resultado daría min(12.500,00; 10.000,00) = $10,000.00.
  definition result.investment_amount equals $25,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_2_Cap_Exactly_Half_Of_20_000_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_2_Cap_Exactly_Half_Of_20_000_00:
  # 20.000,00 es el importe en que el 50 % coincide con el tope: la base es
  # 10.000,00 y la deducción $5,000.00 por el tope y por el porcentaje a la vez.
  definition result.investment_amount equals $20,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_2_No_Cap_8_000_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_2_No_Cap_8_000_00:
  # El tope no muerde: 50 % × 8.000,00 = $4,000.00.
  definition result.investment_amount equals $8,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $4,000.00
```

## 3. Art. 3.1 — el 50 % y las dos fronteras de redondeo del céntimo

Mismas entradas que §2 salvo la inversión. El porcentaje del texto es exacto (50 %), así que la
frontera no es un `±0,01` del tipo, sino los dos puntos donde el 50 % cae en la mitad de un céntimo.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_1_Rate_1_000_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_1_Rate_1_000_00:
  # 50 % × 1.000,00 = $500.00 exactos.
  definition result.investment_amount equals $1,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_1_Rate_0_01:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_1_Rate_0_01:
  # Frontera del céntimo: 50 % × 0,01 = 0,005, que al céntimo más próximo y mitad
  # al alza es $0.01 (ADR 003 §3.d.4). Con truncamiento saldría $0.00.
  definition result.investment_amount equals $0.01
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_1_Rate_0_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_1_Rate_0_00:
  # Umbral $0: inversión nula, 50 % × 0,00 = $0.00. Sin inversión no hay
  # deducción, y el resultado no puede ser negativo.
  definition result.investment_amount equals $0.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_1_Rate_3_000_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_1_Rate_3_000_00:
  # 50 % × 3.000,00 = $1,500.00.
  definition result.investment_amount equals $3,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $1,500.00
```

## 4. Art. 3.3 y art. 3.4, párrafo segundo — las dos condiciones de acreditación

Inversión 10.000,00 (deducción 5.000,00 si se cumplen todas las condiciones) y límite de renta
holgado, para que lo único que decida sea la condición que se apaga.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_3_Energy_Rating_Not_Improved:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_3_Energy_Rating_Not_Improved:
  # Art. 3.3: «para la aplicación de la deducción se mejorará como mínimo en un
  # nivel la calificación de la eficiencia energética». Sin mejora acreditada no
  # hay deducción aunque la inversión y la renta cumplan: $0.00, no $5,000.00.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals false
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Landlord_Requirements_Not_Met:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Landlord_Requirements_Not_Met:
  # Art. 3.4, párrafo segundo: «la aplicación de la deducción requiere que se
  # cumplan los siguientes requisitos» (un año de contrato, fianza, capital
  # inmobiliario y no repercusión). Sin ellos: $0.00.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_3_And_3_4_Both_Fail:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_3_And_3_4_Both_Fail:
  # Las dos condiciones a la vez: $0.00. Aquí no hay reparto ni incompatibilidad
  # que decidir, solo una conjunción que falla por dos lados.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals false
  definition result.landlord_requirements_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $0.00
```

## 5. Art. 3.4, párrafo primero — frontera de la base imponible total en individual: 33.000,00

Inversión 10.000,00 en todo el bloque (5.000,00 si el límite se cumple), condiciones del art. 3.3 y
del párrafo segundo acreditadas. «No podrá superar» es `<=` (ADR 003 §1.1), luego 33.000,00
exactos **sí** cumplen. La base imponible total es general + ahorro (arts. 48 y 49 LIRPF).

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Individual_Under_32_999_99:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Individual_Under_32_999_99:
  # u − 0,01 del límite: 20.000,00 + 12.999,99 = 32.999,99 ≤ 33.000,00 → la
  # deducción es 50 % × 10.000,00 = $5,000.00.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $12,999.99
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Individual_At_33_000_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Individual_At_33_000_00:
  # u del límite: 20.000,00 + 13.000,00 = 33.000,00. «No podrá superar» → 33.000,00
  # no supera 33.000,00: el límite se cumple y la deducción es $5,000.00.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Individual_Over_33_000_01:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Individual_Over_33_000_01:
  # u + 0,01: 20.000,00 + 13.000,01 = 33.000,01 > 33.000,00 → la deducción no
  # nace: $0.00. Un céntimo por encima del límite la apaga del todo, no la reduce.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Individual_General_At_33_000_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Individual_General_At_33_000_00:
  # La base de ahorro a $0,00 y la general exactamente en el límite:
  # 33.000,00 + 0,00 = 33.000,00 ≤ 33.000,00 → $5,000.00. Prueba además que la
  # base de ahorro a cero no dispara ningún cociente.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Individual_General_Over_33_000_01:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Individual_General_Over_33_000_01:
  # La base general sola ya supera el límite: 33.000,01 + 0,00 > 33.000,00 → $0.00.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Individual_General_Under_32_999_99:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Individual_General_Under_32_999_99:
  # Art. 3.4, párrafo primero: «la base imponible total del contribuyente no podrá
  # superar el importe de 33.000 euros en el caso de tributación individual».
  # Punto u − 0,01 de ese umbral medido sobre la base general sola:
  # 32.999,99 + 0,00 = 32.999,99, que no supera el límite → la deducción es
  # 50 % × min(10.000,00; 10.000,00) = 50 % × 10.000,00 = $5,000.00.
  # El mismo montaje con 33.000,01 da $0.00 (General_Over_33_000_01): un céntimo
  # de base decide la deducción entera, que es lo que este caso discrimina.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $5,000.00
```

## 6. Art. 3.4, párrafo primero — frontera de la base imponible total en conjunta: 52.800,00

Mismo bloque con `filing_mode = Joint`.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Joint_Under_52_799_99:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Joint_Under_52_799_99:
  # u − 0,01 del límite conjunto: 40.000,00 + 12.799,99 = 52.799,99 ≤ 52.800,00
  # → $5,000.00.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,799.99
  definition result.filing_mode equals Joint
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Joint_At_52_800_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Joint_At_52_800_00:
  # u del límite conjunto: 40.000,00 + 12.800,00 = 52.800,00 → no supera, luego
  # el límite se cumple y la deducción es $5,000.00.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.00
  definition result.filing_mode equals Joint
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Joint_Over_52_800_01:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Joint_Over_52_800_01:
  # u + 0,01: 40.000,00 + 12.800,01 = 52.800,01 > 52.800,00 → $0.00.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.01
  definition result.filing_mode equals Joint
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Joint_General_At_52_800_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Joint_General_At_52_800_00:
  # Base de ahorro a $0,00 y base general exactamente en el límite conjunto:
  # 52.800,00 + 0,00 = 52.800,00 → $5,000.00.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Joint_General_Under_52_799_99:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Joint_General_Under_52_799_99:
  # Art. 3.4, párrafo primero: «ni el importe de 52.800 euros en el caso de
  # tributación conjunta». Punto u − 0,01 sobre la base general sola:
  # 52.799,99 + 0,00 = 52.799,99, que no supera el límite → 50 % × 10.000,00 =
  # $5,000.00. Un céntimo más (52.800,01, caso siguiente) apaga la deducción
  # entera: el par discrimina el umbral y no solo su entorno.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Joint_General_Over_52_800_01:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Income_Joint_General_Over_52_800_01:
  # Art. 3.4, párrafo primero: punto u + 0,01 del límite conjunto sobre la base
  # general sola: 52.800,01 + 0,00 = 52.800,01 > 52.800,00 → la deducción no
  # nace: $0.00 aunque la inversión sea 10.000,00 y el 50 % diera 5.000,00.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.sustainability_investment_deduction = $0.00
```

## 7. Art. 3.4 — el modo de tributación decide qué umbral se aplica

Tres casos que solo se resuelven bien leyendo los dos umbrales del párrafo primero, cada uno con el
modo que le toca.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Mode_Individual_At_52_800_00_Not_Met:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Mode_Individual_At_52_800_00_Not_Met:
  # 52.800,00 es el límite de la conjunta. En individual el límite es 33.000,00,
  # luego 52.800,00 lo supera y la deducción es $0.00 pese a estar en la cifra
  # que el texto nombra para la otra modalidad.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Mode_Joint_Over_Individual_Limit_Met:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Mode_Joint_Over_Individual_Limit_Met:
  # 33.000,01 supera el límite individual pero no el conjunto: en conjunta la
  # deducción es $5,000.00.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Joint
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3_4_Mode_Joint_Low_Base:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3_4_Mode_Joint_Low_Base:
  # Base conjunta baja (10.000,00 total): el límite no muerde y la deducción es
  # $5,000.00. El modo no cambia el importe cuando el límite está holgado.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Joint
  assertion result.sustainability_investment_deduction = $5,000.00
```

## 8. Clase de entrada `negative_money`: importes negativos literales

La única clase declarada por el ticket (`docs/wave2_backlog/illes_balears.json`,
`edge_classes: ["negative_money"]`). Una base del ahorro negativa es un dato fuera de dominio del
llamador (ADR 003 §4.4), pero el módulo no puede inventar un resultado ni una excepción: la suma
aritmética y la comparación con el límite funcionan igual. Una inversión negativa, en cambio, sí
tiene consecuencia legal: la deducción es una minoración y su suelo es `$0` (ADR 003 §4.1).

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Negative_Savings_Within_Income_Limit:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Negative_Savings_Within_Income_Limit:
  # Importe negativo literal (clase negative_money): 20.000,00 + (−500,00) =
  # 19.500,00 ≤ 33.000,00 → la deducción sigue siendo $5,000.00. El signo no se
  # recorta antes de sumar.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Negative_Savings_Over_Income_Limit:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Negative_Savings_Over_Income_Limit:
  # Importe negativo literal (clase negative_money): 34.000,00 + (−500,00) =
  # 33.500,00 > 33.000,00 → el límite se supera y la deducción es $0.00. Con el
  # signo recortado a $0 la suma sería 34.000,00 y el resultado el mismo: el caso
  # discrimina el valor de la suma, no el suelo.
  definition result.investment_amount equals $10,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $34,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Negative_Investment_Floor_Zero:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Negative_Investment_Floor_Zero:
  # Importe negativo literal (clase negative_money): la inversión es −1.000,00.
  # 50 % × (−1.000,00) sería −500,00, y una deducción no puede ser negativa: el
  # suelo $0 de ADR 003 §4.1 da $0.00, no −$500.00.
  definition result.investment_amount equals -$1,000.00
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Negative_Investment_One_Cent_Floor_Zero:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_Oracle_BalearicIslands_IB03_Negative_Investment_One_Cent_Floor_Zero:
  # Importe negativo literal en la frontera del céntimo: 50 % × (−0,01) = −0,005,
  # que redondeado mitad al alza en valor absoluto sería −0,01. El suelo $0 da
  # $0.00, nunca −$0.01.
  definition result.investment_amount equals -$0.01
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sustainability_investment_deduction = $0.00
```

## 9. Art. 3 quater.1, condición 2.ª — frontera del tope de 400,00 y suelo $0

En todo el bloque: `bank_certificate_available = true`, `general_tax_base = $20,000.00`,
`savings_tax_base = $0.00`, `filing_mode = Individual` (19.500,00 ≤ 33.000,00: el límite del
apartado 4 se cumple). Lo único que se mueve son los dos intereses. Se fija siempre el de 2025 en
4.000,00 —salvo en `Art3Quater_Cap_PreCap_Exactly_400_01`, que lo fija en 4.100,00 para que el importe
previo al tope sea exactamente 400,01— para que el caso diga cuál es el sustraendo: invertir el orden
daría un negativo y el suelo `$0` lo escondería.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Cap_Under_399_99:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Cap_Under_399_99:
  # u − 0,01 del tope: 4.399,99 − 4.000,00 = 399,99, que es menor que el tope y
  # por tanto es la deducción: $399.99.
  definition result.interest_paid_in_tax_year equals $4,399.99
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $399.99
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Cap_At_400_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Cap_At_400_00:
  # u del tope: 4.400,00 − 4.000,00 = 400,00 exactos. El tope es un máximo, no un
  # importe fijo, y aquí coincide con la diferencia: $400.00.
  definition result.interest_paid_in_tax_year equals $4,400.00
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Cap_Over_400_01:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Cap_Over_400_01:
  # u + 0,01 del tope: 4.400,01 − 4.000,00 = 400,01 → «límite máximo de 400
  # euros»: $400.00, no $400.01.
  definition result.interest_paid_in_tax_year equals $4,400.01
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Cap_PreCap_Exactly_400_01:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Cap_PreCap_Exactly_400_01:
  # Art. 3 quater.1, condición 2.ª: el importe es «la diferencia entre los intereses
  # abonados el año 2026 y los intereses abonados el 2025, con el límite máximo de
  # 400 euros por contribuyente». Punto u + 0,01 escrito como el importe PREVIO al
  # tope: 4.500,01 − 4.100,00 = 400,01 (la resta es exacta: los dos sumandos son
  # `money` y no hay fracción de céntimo que redondear). Sin el límite la deducción
  # sería $400.01 y con el límite el importe aseverado es $400.00: el céntimo que
  # separa los dos resultados es justo el que este caso discrimina.
  definition result.interest_paid_in_tax_year equals $4,500.01
  definition result.interest_paid_in_previous_year equals $4,100.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Cap_Binding_9_000_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Cap_Binding_9_000_00:
  # 10.000,00 − 1.000,00 = 9.000,00 de incremento real, muy por encima del tope:
  # la deducción es $400.00 y no una parte proporcional del exceso.
  definition result.interest_paid_in_tax_year equals $10,000.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Difference_Zero:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Difference_Zero:
  # Umbral $0: 4.000,00 − 4.000,00 = 0,00. No hay incremento del coste y la
  # deducción es $0.00.
  definition result.interest_paid_in_tax_year equals $4,000.00
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Difference_One_Cent:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Difference_One_Cent:
  # $0,01 por encima: 4.000,01 − 4.000,00 = 0,01 → la deducción es $0.01. La
  # frontera inferior del suelo se prueba en $0 y en $0,01.
  definition result.interest_paid_in_tax_year equals $4,000.01
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Difference_Negative:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Difference_Negative:
  # 3.900,00 − 4.000,00 = −100,00: el coste bajó. El art. 3 quater solo prevé la
  # deducción cuando el coste se incrementa y una minoración nunca es negativa
  # (ADR 003 §4.1): $0.00, no −$100.00.
  definition result.interest_paid_in_tax_year equals $3,900.00
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Negative_Interest_Literal:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Negative_Interest_Literal:
  # Importe negativo literal (clase negative_money): −500,00 − 0,00 = −500,00 →
  # suelo $0: $0.00.
  definition result.interest_paid_in_tax_year equals -$500.00
  definition result.interest_paid_in_previous_year equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Negative_Previous_Year_Literal:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Negative_Previous_Year_Literal:
  # Importe negativo literal en el sustraendo: 100,00 − (−300,00) = 400,00 → el
  # tope no muerde y la deducción es $400.00. Fija el orden de la resta: con el
  # orden invertido saldría −400,00 y el suelo daría $0.00.
  definition result.interest_paid_in_tax_year equals $100.00
  definition result.interest_paid_in_previous_year equals -$300.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Difference_With_Cents_234_56:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Difference_With_Cents_234_56:
  # Intereses corrientes: 1.234,56 − 1.000,00 = 234,56. Al ser una resta de dos
  # importes en `money` no hay fracción de céntimo que redondear: $234.56.
  definition result.interest_paid_in_tax_year equals $1,234.56
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $234.56
```

## 10. Art. 3 quater.3 — el certificado bancario

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_No_Bank_Certificate:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_No_Bank_Certificate:
  # Art. 3 quater.3: «el incremento del coste [...] debe justificarse mediante un
  # certificado bancario». Sin certificado no hay deducción aunque la diferencia
  # sea de 1.000,00 y la renta esté holgada: $0.00.
  definition result.interest_paid_in_tax_year equals $5,000.00
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals false
  assertion result.variable_mortgage_interest_deduction = $0.00
```

## 11. Art. 3 quater.4 — frontera de la base imponible total

Diferencia fija de 300,00 en todo el bloque (4.300,00 − 4.000,00), por debajo del tope de 400,00:
cuando el límite de renta se cumple, la deducción es `$300.00`, de modo que un `$0.00` señala el
límite y no el tope. Certificado bancario acreditado.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Individual_At_33_000_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Individual_At_33_000_00:
  # 20.000,00 + 13.000,00 = 33.000,00: «no supere [...] 33.000 euros en el caso de
  # tributación individual» → el valor exacto se cumple y la deducción es $300.00.
  definition result.interest_paid_in_tax_year equals $4,300.00
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Individual_Over_33_000_01:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Individual_Over_33_000_01:
  # 20.000,00 + 13.000,01 = 33.000,01 > 33.000,00 → «exige que la base imponible
  # total no supere»: $0.00.
  definition result.interest_paid_in_tax_year equals $4,300.00
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Individual_At_52_800_00_Not_Met:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Individual_At_52_800_00_Not_Met:
  # 52.800,00 + 0,00 con `filing_mode = Individual`: ese es el límite de la
  # conjunta, en individual el tope es 33.000,00 → $0.00.
  definition result.interest_paid_in_tax_year equals $4,300.00
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Joint_At_52_800_00:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Joint_At_52_800_00:
  # 40.000,00 + 12.800,00 = 52.800,00 en conjunta: no supera el límite, luego la
  # deducción es $300.00.
  definition result.interest_paid_in_tax_year equals $4,300.00
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.00
  definition result.filing_mode equals Joint
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Joint_Over_52_800_01:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Joint_Over_52_800_01:
  # 40.000,00 + 12.800,01 = 52.800,01 > 52.800,00 → $0.00.
  definition result.interest_paid_in_tax_year equals $4,300.00
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.01
  definition result.filing_mode equals Joint
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Joint_Over_Individual_Limit_Met:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Joint_Over_Individual_Limit_Met:
  # 33.000,01 supera el límite individual pero no el conjunto: en conjunta la
  # deducción es $300.00. Discrimina el modo de tributación.
  definition result.interest_paid_in_tax_year equals $4,300.00
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Joint
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Under_Individual_Limit:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Under_Individual_Limit:
  # u − 0,01 del límite individual y base de ahorro negativa (clase
  # negative_money): 20.000,00 + (−500,00) = 19.500,00 ≤ 33.000,00 → $300.00.
  definition result.interest_paid_in_tax_year equals $4,300.00
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Individual_Under_32_999_99:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_Oracle_BalearicIslands_IB03_Art3Quater_Income_Individual_Under_32_999_99:
  # u − 0,01 del límite individual: 20.000,00 + 12.999,99 = 32.999,99 ≤ 33.000,00
  # → $300.00.
  definition result.interest_paid_in_tax_year equals $4,300.00
  definition result.interest_paid_in_previous_year equals $4,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $12,999.99
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  assertion result.variable_mortgage_interest_deduction = $300.00
```

## 12. Cobertura y cálculo a mano

| Umbral del backlog | Casos | Cálculo a mano |
| :--- | :--- | :--- |
| `$10,000.00` (art. 3.2) | §2 completo | base = min(inversión; 10.000,00); deducción = 50 % × base: 5.000,00 en 9.999,99 · 10.000,00 · 10.000,01 · 20.000,00 · 25.000,00 |
| `$33,000.00` (art. 3.4 y 3 quater.4) | §5, §7, §11 | 32.999,99 ≤ 33.000,00 · 33.000,00 ≤ 33.000,00 · 33.000,01 > 33.000,00 |
| `$52,800.00` (art. 3.4 y 3 quater.4) | §6, §7, §11 | 52.799,99 ≤ 52.800,00 · 52.800,00 ≤ 52.800,00 · 52.800,01 > 52.800,00 |
| `$400.00` (art. 3 quater.1) | §9 | tope de la diferencia: previa 399,99 → $399.99 · previa 400,00 → $400.00 · previa 400,01 → $400.00 · previa 9.000,00 → $400.00 |
| `$0` (suelo de la deducción) | §3, §8, §9 | 50 % × 0,00 = 0,00 · 50 % × 0,01 = 0,005 → 0,01 · diferencia 0,00 y 0,01 · diferencia negativa → 0,00 |
| `50 %` (art. 3.1) | §3 | 50 % × 1.000,00 = 500,00 · 50 % × 3.000,00 = 1.500,00 · 50 % × 8.000,00 = 4.000,00 |

Los tres puntos de cada umbral en dinero están dentro de este fichero como importe literal del
`definition` que fija la entrada, no solo como cifra de la prosa:

| Umbral | u − 0,01 | u | u + 0,01 |
| ---: | :--- | :--- | :--- |
| `$10,000.00` | `Art3_2_Cap_Under_9_999_99` (`investment_amount = $9,999.99`) | `Art3_2_Cap_At_10_000_00` | `Art3_2_Cap_Over_10_000_01` (`investment_amount = $10,000.01`) |
| `$33,000.00` | `Art3_4_Income_Individual_General_Under_32_999_99` (`general_tax_base = $32,999.99`) y `Art3_4_Income_Individual_Under_32_999_99` (12.999,99 + 20.000,00) | `Art3_4_Income_Individual_At_33_000_00` | `Art3_4_Income_Individual_Over_33_000_01` |
| `$52,800.00` | `Art3_4_Income_Joint_General_Under_52_799_99` (`general_tax_base = $52,799.99`) y `Art3_4_Income_Joint_Under_52_799_99` (12.799,99 + 40.000,00) | `Art3_4_Income_Joint_At_52_800_00` | `Art3_4_Income_Joint_General_Over_52_800_01` (`general_tax_base = $52,800.01`) y `Art3_4_Income_Joint_Over_52_800_01` (12.800,01 + 40.000,00) |
| `$400.00` | `Art3Quater_Cap_Under_399_99` (previa 399,99) | `Art3Quater_Cap_At_400_00` (previa 400,00) | `Art3Quater_Cap_PreCap_Exactly_400_01` (previa 400,01) y `Art3Quater_Cap_Over_400_01` (previa 400,01) |
| `$0` | — (el punto inferior sería un importe negativo; `check_boundaries.py` prueba `$0` en `$0.00` y `$0.01`) | `Art3_1_Rate_0_00` | `Art3_1_Rate_0_01` |

| Clase de entrada | Evidencia |
| :--- | :--- |
| `negative_money` (la única declarada por el ticket) | `savings_tax_base = -$500.00` (§8, §11), `investment_amount = -$1,000.00` y `-$0.01` (§8), `interest_paid_in_tax_year = -$500.00` e `interest_paid_in_previous_year = -$300.00` (§9) |
| `zero_divisor` | no declarada y no procede: ninguno de los dos scopes divide por un campo del llamador (ni cuotas de titularidad, ni meses, ni miembros) |
| `empty_and_singleton_list` | no declarada y no procede: la `catala-metadata` congelada no tiene ninguna entrada de tipo lista |
| `boundary_dates` | no declarada y no procede: la `catala-metadata` congelada no tiene ninguna entrada de fecha; el «ejercicio fiscal de 2026» del art. 3 quater.1 es del llamador (duda abierta en el cierre del ticket) |

No hay escala autonómica en estos dos scopes: ni `BalearicIslandsSustainabilityInvestmentDeduction`
ni `BalearicIslandsVariableMortgageInterestDeduction` reciben base liquidable ni tramos, así que la
comprobación de los límites de tramo y de la columna «cuota íntegra» del cuadro del BOE (ADR 003 §1.2)
no tiene objeto aquí; la cubre el ticket de la escala (`W2-IB-*` de la escala autonómica).

Tampoco hay cadena de `label` / `exception`: los dos scopes devuelven `$0.00` por conjunción de
condiciones (art. 3.3, art. 3.4 párrafo segundo, art. 3.4 párrafo primero y art. 3 quater.3 y .4), no
por una prelación entre supuestos de la que el texto haga prevalecer uno sobre otro. La
incompatibilidad del art. 3 quater.2 con la deducción estatal de la DT 18.ª LIRPF no se resuelve con
un `label` interno sino en el llamador (entrega `$0` a la que no aplica), y por eso se prueba
únicamente entregando `$0.00` al scope que no corresponde.
