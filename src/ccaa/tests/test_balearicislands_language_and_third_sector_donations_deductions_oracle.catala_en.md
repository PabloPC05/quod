> Using BalearicIslands_language_and_third_sector_donations_deductions

# Tests (Oracle) — W2-IB-09 Deducciones por donaciones al fomento de la lengua catalana y a entidades del tercer sector

Oracle ciego del ticket `W2-IB-09` (arts. 5 quater y 5 quinquies del texto refundido de las
Illes Balears). Los valores esperados de este fichero se deducen **a mano** del texto legal fijado,
con la aritmética escrita al lado de cada caso, y no proceden de ninguna ejecución del módulo
(`AGENTS.md` §5.2): no se ha leído el módulo del Coder ni su test. Texto fijado:
`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (BOE-A-2014-6925, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), líneas 560 a 591. La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave2_backlog/illes_balears.json`, con huella
`83d029968391fb3e65b4be39833bc3318caf2195638a4d3cbe68ff3af87c9018`.

## 1. El texto que fija las dos deducciones

Artículos 5 quater y 5 quinquies, copiados literalmente del texto fijado
(`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md`, líneas 560 a 591). Se omiten, como en el
módulo, las cuatro notas `<small>` de consolidación que el fijado intercala (líneas 578, 580, 588 y
590): son historial de reformas del editor y no texto articulado. En el epígrafe del art. 5 quinquies
el espacio ancho U+2003 del fijado se transcribe como espacio normal, que es la forma en que el bloque
`text` se lee sin desplazar los importes; el articulado no cambia una palabra.

```text
###### Artículo 5 quater. Deducción autonómica por donaciones a determinadas entidades que tengan por objeto el fomento de la lengua catalana.

1\. Se establece una deducción del 15 % de las donaciones dinerarias que se realicen durante el periodo impositivo, hasta el límite del 10 % de la cuota íntegra autonómica, a entidades que tengan por objeto el fomento de la lengua catalana, a favor de cualquiera de las siguientes entidades:

a) La Administración de la comunidad autónoma de las Illes Balears o las entidades instrumentales que dependen de ella cuya finalidad esencial sea el fomento de la lengua catalana.

b) La Universidad de las Illes Balears, los centros de investigación y los centros superiores de enseñanzas artísticas de la comunidad autónoma de las Illes Balears.

c) Las entidades sin finalidad lucrativa a las que se refieren los artículos 2 y 3 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin finalidades lucrativas y de los incentivos fiscales al mecenazgo, siempre que el fin exclusivo o principal que persigan sea en el territorio el fomento de la lengua catalana, y estén inscritas en el Registro de Fundaciones de la Administración de la comunidad autónoma de las Illes Balears.

d) Las entidades parcialmente exentas del impuesto sobre sociedades a que se refiere el artículo 9.3 de la Ley 27/2014, de 27 de noviembre, del Impuesto sobre Sociedades.

2\. La efectividad de dichas donaciones en cada periodo impositivo se deberá acreditar mediante un certificado de la entidad donataria.

Asimismo, en los casos de la letra c) del apartado anterior, la aplicación de la deducción exige que la consejería competente en materia de política lingüística declare, mediante una resolución, que la entidad donataria verifica los requisitos establecidos en la citada letra c).

3\. Esta deducción es incompatible con la deducción regulada en el artículo 5 bis del presente texto refundido.

###### Artículo 5 quinquies. Deducción por donaciones a entidades del tercer sector.

1\. Se establece una deducción del 25 %, aplicable sobre una base máxima de 165 euros, de las donaciones dinerarias que se hagan durante el periodo impositivo, a favor de las entidades sin ánimo de lucro a las que se refiere la Ley 3/2018, de 29 de mayo, del tercer sector de acción social, que estén inscritas en el registro correspondiente de la Consejería de Asuntos Sociales y Deportes, y que, además, cumplan los requisitos de los artículos 2 y 3 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, o estén parcialmente exentas del impuesto sobre sociedades de acuerdo con el artículo 9.3 de la Ley 27/2014, de 27 de noviembre, del impuesto sobre sociedades.

2\. La efectividad de la donación se ha de acreditar mediante la expedición, por parte de la entidad beneficiaria, del correspondiente certificado.
```

## 2. Los dos scopes que se prueban

| Scope | Entradas (`catala-metadata` congelada) | Salidas |
| :--- | :--- | :--- |
| `BalearicIslandsCatalanLanguageDonationsDeduction` | `donations_amount` (`money`, art. 5 quater.1), `regional_gross_tax` (`money`, cuota íntegra autonómica del 10 % de 5 quater.1), `requirements_met` (`boolean`, art. 5 quater.2) | `catalan_language_donations_deduction` (`money`) |
| `BalearicIslandsThirdSectorDonationsDeduction` | `donations_amount` (`money`, art. 5 quinquies.1), `certificate_available` (`boolean`, art. 5 quinquies.2) | `third_sector_donations_deduction` (`money`) |

Los `internal` (`donation_deduction`, `gross_tax_cap`, `deductible_base`) no se prueban: la
`catala-metadata` los declara `internal` y la puerta del rol es el comportamiento de la salida.

Ninguna de las dos deducciones tiene límite de renta, condición personal, familiar ni de
discapacidad: dependen solo del importe donado (art. 5 quater.1 y art. 5 quinquies.1) y, en el
art. 5 quater, de la cuota íntegra autonómica por el tope del 10 %.

## 3. Convenciones con las que se calculan los esperados

- **Art. 5 quater: `min(15 % × donación, 10 % × cuota íntegra autonómica)`, acotado en `$0`.**
  El texto da un tipo («una deducción del 15 % de las donaciones dinerarias») y un tope («hasta el
  límite del 10 % de la cuota íntegra autonómica»), de modo que la salida es el menor de los dos
  importes. Es literal: «hasta el límite» es un techo, no un tramo.
- **Art. 5 quinquies: `25 % × min(donación, 165)`, acotado en `$0`.** «aplicable sobre una base
  máxima de 165 euros» acota la **base**, no la deducción: la deducción máxima del precepto es
  `25 % × 165,00 = 41,25`. Se comprueba con `$165.50` (41,375 sin tope → 41,38; con tope → 41,25)
  y con `$1,650.00` (412,50 sin tope → 41,25).
- **La cadena va en `decimal` y se convierte a `money` una sola vez** (ADR 003 §3.c.1 y §3.d.1, y
  las `rounding_notes` del backlog): `0,15 × D` y `0,10 × C` en `decimal`, se toma el mínimo y solo
  el resultado se convierte a `money`. Prohibido redondear el producto parcial y volver a operar
  sobre él.
- **La comparación con los porcentajes se hace en `decimal`** (ADR 003 §3.a). No hay caso que la
  discrimine, y se demuestra: el redondeo al céntimo es monótono no decreciente, de modo que
  `round(min(a, b)) = min(round(a), round(b))`; comparar en `decimal` o comparar los dos importes
  ya redondeados da el mismo céntimo. Por eso los casos del §5 atacan la frontera del mínimo y no
  la del modo de comparación.
- **Redondeo al céntimo más próximo, mitad alejándose de cero** (`src/core/fiscal_types.catala_en.md`
  §4.2; ADR 003 §3.d.1). Los casos `$0.30 → $0.05` (0,045), `$0.02 → $0.01` (0,005) y
  `$0.98 → $0.25` (0,245) aíslan el medio céntimo exacto y descartan el redondeo al par, que daría
  0,04, 0,00 y 0,24.
- **Suelo en `$0` de cada deducción** (ADR 003 §4.1: una deducción en cuota es una minoración y su
  importe nunca es negativo). Un importe donado o una cuota íntegra negativos son datos fuera de
  dominio del llamador (ADR 003 §4.4) y el *scope* solo se compromete a no devolver una deducción
  negativa; los casos de los §7 y §11 lo comprueban.
- **La frontera del tope del 10 % se expresa en la donación que la produce.** Con
  `cuota íntegra = $1,500.00` el tope es `0,10 × 1.500,00 = 150,00`, y el mínimo cambia de rama en
  `0,15 × D = 150,00`, es decir en `D = 1.000,00`. Como `0,15` mueve un céntimo de deducción cada
  6,67 céntimos de donación, los tres puntos se eligen con donaciones múltiplos de `$0.20`, que dan
  deducciones de céntimo exacto: `$999.80` → `149,97`; `$1,000.00` → `150,00`; `$1,000.20` →
  `150,03`, que el tope devuelve a `150,00` (ADR 003 §1.2: el límite —aquí, el tope— absorbe el
  exceso).
- **La justificación documental (art. 5 quater.2 y art. 5 quinquies.2) no es aritmética.** Es un
  hecho del llamador (`requirements_met`, `certificate_available`) y se prueba con sus dos valores.

## 4. Artículo 5 quater: la base, el 15 % y el suelo en cero

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Zero_Donation:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Zero_Donation:
  # donations_amount = 0,00 y regional_gross_tax = 3.000,00 (tope 300,00).
  # Art. 5 quater.1: 15 % × 0,00 = 0,00 → $0.00.
  definition result.donations_amount equals $0.00
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_One_Cent_Donation:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_One_Cent_Donation:
  # donations_amount = 0,01 (frontera inferior más un céntimo) y cuota 3.000,00.
  # Art. 5 quater.1: 0,15 × 0,01 = 0,0015 → al céntimo, $0.00 (y no $0.01).
  definition result.donations_amount equals $0.01
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Five_Cent_Donation:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Five_Cent_Donation:
  # donations_amount = 0,05 y cuota 3.000,00.
  # Art. 5 quater.1: 0,15 × 0,05 = 0,0075 → tercera decimal 7 → sube → $0.01.
  definition result.donations_amount equals $0.05
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Half_Cent_Away_From_Zero:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Half_Cent_Away_From_Zero:
  # donations_amount = 0,30 y cuota 3.000,00.
  # Art. 5 quater.1: 0,15 × 0,30 = 0,045, medio céntimo exacto → alejándose de cero → $0.05
  # (el redondeo al par daría 0,04).
  definition result.donations_amount equals $0.30
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $0.05
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Fifteen_Percent_One_Euro:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Fifteen_Percent_One_Euro:
  # donations_amount = 1,00 y cuota 3.000,00 (tope 300,00, que no ata).
  # Art. 5 quater.1: 15 % × 1,00 = 0,15 → $0.15.
  definition result.donations_amount equals $1.00
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $0.15
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Fifteen_Percent_Hundred:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Fifteen_Percent_Hundred:
  # donations_amount = 100,00 y cuota 3.000,00.
  # Art. 5 quater.1: 15 % × 100,00 = 15,00, y el tope (300,00) no ata → $15.00.
  definition result.donations_amount equals $100.00
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $15.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Not_Ten_Percent:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Not_Ten_Percent:
  # donations_amount = 100,00 y cuota 10.000,00 (tope 1.000,00, que no ata).
  # Art. 5 quater.1: el tipo de la base es el 15 % → $15.00; un 10 % daría $10.00 y un 25 %, $25.00.
  definition result.donations_amount equals $100.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $15.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Round_Down_Third_Decimal:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Round_Down_Third_Decimal:
  # donations_amount = 100,02 y cuota 3.000,00.
  # Art. 5 quater.1: 0,15 × 100,02 = 15,0030 → tercera decimal 3 → baja → $15.00.
  definition result.donations_amount equals $100.02
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $15.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Round_Up_Third_Decimal:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Round_Up_Third_Decimal:
  # donations_amount = 100,06 y cuota 3.000,00.
  # Art. 5 quater.1: 0,15 × 100,06 = 15,0090 → tercera decimal 9 → sube → $15.01.
  definition result.donations_amount equals $100.06
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $15.01
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Single_Conversion_Large:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Single_Conversion_Large:
  # donations_amount = 1.234,57 y cuota 10.000,00 (tope 1.000,00, que no ata).
  # Art. 5 quater.1: 0,15 × 1.234,57 = 185,1855 → $185.19. Una sola conversión a `money`
  # (ADR 003 §3.c.1): nada de 185,185 truncado ni de productos intermedios redondeados.
  definition result.donations_amount equals $1,234.57
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $185.19
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Single_Conversion_Lower_Third_Decimal:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Single_Conversion_Lower_Third_Decimal:
  # donations_amount = 1.234,51 y cuota 10.000,00.
  # Art. 5 quater.1: 0,15 × 1.234,51 = 185,1765 → tercera decimal 6 → sube → $185.18.
  definition result.donations_amount equals $1,234.51
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $185.18
```

## 5. Artículo 5 quater: la frontera del tope del 10 % de la cuota íntegra autonómica

Con `regional_gross_tax = $1,500.00` el tope es `0,10 × 1.500,00 = 150,00` y el mínimo cambia de
rama en `donations_amount = 1.000,00` (`0,15 × 1.000,00 = 150,00`).

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Below_One_Cent:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Below_One_Cent:
  # donations_amount = 999,80 (u - 0,20) y cuota 1.500,00 (tope 150,00).
  # Art. 5 quater.1: 0,15 × 999,80 = 149,97 < 150,00 → manda el tipo → $149.97.
  definition result.donations_amount equals $999.80
  definition result.regional_gross_tax equals $1,500.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $149.97
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Exactly:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Exactly:
  # donations_amount = 1.000,00 (u, la donación en la que el 15 % iguala el tope) y cuota 1.500,00.
  # Art. 5 quater.1: 0,15 × 1.000,00 = 150,00 = 0,10 × 1.500,00 → $150.00 en las dos ramas.
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $1,500.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Above_One_Cent:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Above_One_Cent:
  # donations_amount = 1.000,01 (u + 0,01) y cuota 1.500,00 (tope 150,00).
  # Art. 5 quater.1: 0,15 × 1.000,01 = 150,0015 → el tope lo devuelve a 150,00 → $150.00.
  definition result.donations_amount equals $1,000.01
  definition result.regional_gross_tax equals $1,500.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Above_One_Euro:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Above_One_Euro:
  # donations_amount = 1.001,00 y cuota 1.500,00 (tope 150,00).
  # Art. 5 quater.1: 0,15 × 1.001,00 = 150,15 → tope → $150.00.
  definition result.donations_amount equals $1,001.00
  definition result.regional_gross_tax equals $1,500.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Ten_Times:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Ten_Times:
  # donations_amount = 10.000,00 y cuota 1.500,00 (tope 150,00).
  # Art. 5 quater.1: 0,15 × 10.000,00 = 1.500,00 → manda el tope → $150.00 (diez veces menos).
  definition result.donations_amount equals $10,000.00
  definition result.regional_gross_tax equals $1,500.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Equals_Type_At_Crossing:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Equals_Type_At_Crossing:
  # donations_amount = 2.000,00 y cuota 3.000,00 (tope 0,10 × 3.000,00 = 300,00).
  # Art. 5 quater.1: 0,15 × 2.000,00 = 300,00, exactamente el tope → $300.00.
  definition result.donations_amount equals $2,000.00
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Binds_One_Cent_Over:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Binds_One_Cent_Over:
  # donations_amount = 2.000,01 y cuota 3.000,00 (tope 300,00).
  # Art. 5 quater.1: 0,15 × 2.000,01 = 300,0015 → tope → $300.00 (y no $300.01).
  definition result.donations_amount equals $2,000.01
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Is_Not_Ten_Percent_Of_Donation:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_Is_Not_Ten_Percent_Of_Donation:
  # donations_amount = 4.000,00 y cuota 3.000,00.
  # Art. 5 quater.1: el 10 % del precepto se mide sobre la cuota íntegra autonómica (300,00), no
  # sobre la donación: 0,15 × 4.000,00 = 600,00 → tope → $300.00; un 10 % de la donación daría 400,00.
  definition result.donations_amount equals $4,000.00
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_With_Zero_Gross_Tax:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_With_Zero_Gross_Tax:
  # donations_amount = 1.000,00 y cuota íntegra autonómica = 0,00 (tope 0,00).
  # Art. 5 quater.1: 0,10 × 0,00 = 0,00, de modo que la deducción no puede superar 0,00 → $0.00.
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $0.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_With_One_Cent_Gross_Tax:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_With_One_Cent_Gross_Tax:
  # donations_amount = 1.000,00 y cuota íntegra autonómica = 0,01 (tope 0,001).
  # Art. 5 quater.1: el tope es 0,001 → al céntimo, $0.00; una sola conversión a `money` del mínimo
  # (ADR 003 §3.c.1 y §3.a).
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $0.01
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_With_Zero_Gross_Tax_Was_Fifteen:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Cap_With_Zero_Gross_Tax_Was_Fifteen:
  # donations_amount = 100,00 y cuota íntegra autonómica = 0,00.
  # Art. 5 quater.1: el 15 % daría 15,00, pero el tope del 10 % de 0,00 es 0,00 → $0.00.
  definition result.donations_amount equals $100.00
  definition result.regional_gross_tax equals $0.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Requirements_Met_At_Cap:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Requirements_Met_At_Cap:
  # donations_amount = 5.000,00, cuota 1.000,00 (tope 100,00) y art. 5 quater.2 acreditado.
  # Art. 5 quater.1: 0,15 × 5.000,00 = 750,00 → tope del 10 % → $100.00.
  definition result.donations_amount equals $5,000.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $100.00
```

## 6. Artículo 5 quater.2: el certificado y la resolución son hechos del llamador

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Requirements_Not_Met:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Requirements_Not_Met:
  # donations_amount = 1.000,00, cuota 3.000,00 y requirements_met = false (sin el certificado de
  # la entidad donataria, o sin la resolución de la consejería en el caso de la letra c)).
  # Art. 5 quater.2: la efectividad de la donación «se deberá acreditar» → sin acreditación, $0.00.
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals false
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Requirements_Not_Met_At_Maximum:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Requirements_Not_Met_At_Maximum:
  # donations_amount = 10.000,00, cuota 10.000,00 (tope 1.000,00, que no ata) y requirements_met = false.
  # Art. 5 quater.2: 15 % × 10.000,00 = 1.500,00 sin acreditar no da derecho a nada → $0.00.
  definition result.donations_amount equals $10,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals false
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Requirements_Not_Met_Zero_Cap:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Requirements_Not_Met_Zero_Cap:
  # donations_amount = 0,00, cuota 0,00 y requirements_met = false.
  # Art. 5 quater.1 y .2: 0,00 por las dos vías → $0.00.
  definition result.donations_amount equals $0.00
  definition result.regional_gross_tax equals $0.00
  definition result.requirements_met equals false
  assertion result.catalan_language_donations_deduction = $0.00
```

## 7. Artículo 5 quater: importes negativos (`negative_money`)

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Negative_One_Cent:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Negative_One_Cent:
  # donations_amount = -0,01 (importe negativo literal mínimo) y cuota 3.000,00.
  # Art. 5 quater.1 y ADR 003 §4.1: 0,15 × (-0,01) = -0,0015 → la deducción no puede ser negativa
  # → $0.00 (ni -$0.00).
  definition result.donations_amount equals -$0.01
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Negative_Ordinary:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Negative_Ordinary:
  # donations_amount = -1.000,00 y cuota 3.000,00.
  # Art. 5 quater.1: 0,15 × (-1.000,00) = -150,00 → ADR 003 §4.1, suelo en $0 → $0.00.
  definition result.donations_amount equals -$1,000.00
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Negative_Gross_Tax:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Negative_Gross_Tax:
  # donations_amount = 1.000,00 y cuota íntegra autonómica = -1.000,00 (tope -100,00).
  # Art. 5 quater.1: min(150,00, -100,00) = -100,00 → ADR 003 §4.1 → $0.00.
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Negative_Both:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Negative_Both:
  # donations_amount = -1.000,00 y cuota = -1.000,00.
  # Art. 5 quater.1: min(-150,00, -100,00) = -150,00 → ADR 003 §4.1 → $0.00.
  definition result.donations_amount equals -$1,000.00
  definition result.regional_gross_tax equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Negative_Without_Requirements:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_Oracle_BalearicIslands_Catalan_Art5quater_Negative_Without_Requirements:
  # donations_amount = -1.000,00, cuota 3.000,00 y requirements_met = false.
  # Art. 5 quater.2: sin acreditación no hay deducción, y con donación negativa tampoco → $0.00.
  definition result.donations_amount equals -$1,000.00
  definition result.regional_gross_tax equals $3,000.00
  definition result.requirements_met equals false
  assertion result.catalan_language_donations_deduction = $0.00
```

## 8. Artículo 5 quinquies: la base máxima de 165 euros y el 25 %

Frontera del tope de la base: `u - 0,01 = 164,99`, `u = 165,00` y `u + 0,01 = 165,01`; el tope
absorbe todo lo que exceda de 165,00, de modo que `165,01` y `1.650,00` dan la misma deducción que
`165,00` (ADR 003 §1.2).

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Zero:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Zero:
  # donations_amount = 0,00 y certificado del art. 5 quinquies.2 emitido.
  # Art. 5 quinquies.1: 25 % × 0,00 = 0,00 → $0.00.
  definition result.donations_amount equals $0.00
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_One_Cent:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_One_Cent:
  # donations_amount = 0,01 (un céntimo sobre el suelo).
  # Art. 5 quinquies.1: 0,25 × 0,01 = 0,0025 → $0.00.
  definition result.donations_amount equals $0.01
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Two_Cents_Half_Cent_Up:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Two_Cents_Half_Cent_Up:
  # donations_amount = 0,02.
  # Art. 5 quinquies.1: 0,25 × 0,02 = 0,005, medio céntimo exacto → alejándose de cero → $0.01
  # (el redondeo al par daría 0,00).
  definition result.donations_amount equals $0.02
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Ten_Cents_Half_Cent_Up:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Ten_Cents_Half_Cent_Up:
  # donations_amount = 0,10.
  # Art. 5 quinquies.1: 0,25 × 0,10 = 0,025, medio céntimo exacto → $0.03 (al par daría 0,02).
  definition result.donations_amount equals $0.10
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $0.03
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Ninety_Eight_Cents_Half_Cent_Up:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Ninety_Eight_Cents_Half_Cent_Up:
  # donations_amount = 0,98.
  # Art. 5 quinquies.1: 0,25 × 0,98 = 0,245, medio céntimo exacto → $0.25 (al par daría 0,24).
  definition result.donations_amount equals $0.98
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $0.25
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Not_Fifteen_Percent:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Not_Fifteen_Percent:
  # donations_amount = 66,00 (muy por debajo de la base máxima, que no ata).
  # Art. 5 quinquies.1: el tipo es el 25 % → 0,25 × 66,00 = 16,50 → $16.50; el 15 % del art. 5 quater
  # daría 9,90.
  definition result.donations_amount equals $66.00
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $16.50
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_100_Down:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_100_Down:
  # donations_amount = 100,01.
  # Art. 5 quinquies.1: 0,25 × 100,01 = 25,0025 → tercera decimal 2 → baja → $25.00.
  definition result.donations_amount equals $100.01
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $25.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_100_Up:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_100_Up:
  # donations_amount = 100,03.
  # Art. 5 quinquies.1: 0,25 × 100,03 = 25,0075 → tercera decimal 7 → sube → $25.01.
  definition result.donations_amount equals $100.03
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $25.01
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Cap_Minus_One_Cent:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Cap_Minus_One_Cent:
  # donations_amount = 164,99 (u - 0,01 de la base máxima de 165,00).
  # Art. 5 quinquies.1: 0,25 × 164,99 = 41,2475 → tercera decimal 7 → sube → $41.25,
  # un céntimo por debajo del máximo teórico 41,25 pero redondeado al mismo céntimo.
  definition result.donations_amount equals $164.99
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $41.25
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Cap_Exactly:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Cap_Exactly:
  # donations_amount = 165,00 (u de la base máxima).
  # Art. 5 quinquies.1: 0,25 × 165,00 = 41,25, la deducción máxima del precepto → $41.25.
  definition result.donations_amount equals $165.00
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $41.25
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Cap_Plus_One_Cent:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Cap_Plus_One_Cent:
  # donations_amount = 165,01 (u + 0,01).
  # Art. 5 quinquies.1: el céntimo de más no entra en la base («base máxima de 165 euros»):
  # 0,25 × 165,00 = 41,25 → $41.25.
  definition result.donations_amount equals $165.01
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $41.25
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Cap_Binds_Half_Euro:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Cap_Binds_Half_Euro:
  # donations_amount = 165,50.
  # Art. 5 quinquies.1: el 25 % de 165,50 sería 41,375 → 41,38; sobre la base máxima de 165,00 es
  # 41,25 → $41.25. Este caso separa «tope de la base» de «tope de la deducción».
  definition result.donations_amount equals $165.50
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $41.25
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Cap_Ten_Times:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Cap_Ten_Times:
  # donations_amount = 1.650,00 (diez veces la base máxima).
  # Art. 5 quinquies.1: 0,25 × 165,00 = 41,25 → $41.25 (sin tope serían 412,50).
  definition result.donations_amount equals $1,650.00
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $41.25
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Cap_Far_Above:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Base_Cap_Far_Above:
  # donations_amount = 100.000,00.
  # Art. 5 quinquies.1: la base sigue siendo 165,00 → $41.25.
  definition result.donations_amount equals $100,000.00
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $41.25
```

## 9. Artículo 5 quinquies.2: el certificado de la entidad beneficiaria

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_No_Certificate:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_No_Certificate:
  # donations_amount = 100,00 y certificate_available = false.
  # Art. 5 quinquies.2: la efectividad «se ha de acreditar» con el certificado de la entidad → $0.00.
  definition result.donations_amount equals $100.00
  definition result.certificate_available equals false
  assertion result.third_sector_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_No_Certificate_At_Maximum:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_No_Certificate_At_Maximum:
  # donations_amount = 165,00 (la base máxima) y certificate_available = false.
  # Art. 5 quinquies.2: la deducción máxima de 41,25 exige certificado → $0.00.
  definition result.donations_amount equals $165.00
  definition result.certificate_available equals false
  assertion result.third_sector_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_No_Certificate_Zero_Donation:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_No_Certificate_Zero_Donation:
  # donations_amount = 0,00 y certificate_available = false.
  # Art. 5 quinquies.1 y .2: 0,00 por las dos vías → $0.00.
  definition result.donations_amount equals $0.00
  definition result.certificate_available equals false
  assertion result.third_sector_donations_deduction = $0.00
```

## 10. Artículo 5 quinquies: importes negativos (`negative_money`)

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Negative_One_Cent:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Negative_One_Cent:
  # donations_amount = -0,01 (importe negativo literal mínimo) y certificado emitido.
  # Art. 5 quinquies.1 y ADR 003 §4.1: 0,25 × (-0,01) = -0,0025 → suelo en $0 → $0.00.
  definition result.donations_amount equals -$0.01
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Negative_Ordinary:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Negative_Ordinary:
  # donations_amount = -1.000,00 y certificado emitido.
  # Art. 5 quinquies.1: la base máxima acota por arriba, no por abajo; 0,25 × (-1.000,00) = -250,00
  # → ADR 003 §4.1, suelo en $0 → $0.00.
  definition result.donations_amount equals -$1,000.00
  definition result.certificate_available equals true
  assertion result.third_sector_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Negative_No_Certificate:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_Oracle_BalearicIslands_ThirdSector_Art5quinquies_Negative_No_Certificate:
  # donations_amount = -165,00 y certificate_available = false.
  # Art. 5 quinquies.2: sin certificado no hay deducción, y con donación negativa tampoco → $0.00.
  definition result.donations_amount equals -$165.00
  definition result.certificate_available equals false
  assertion result.third_sector_donations_deduction = $0.00
```

## 11. Cobertura de las clases de entrada y de las estructuras ausentes

- **`negative_money` (la única clase declarada en el backlog, `edge_classes_strict: true`).** Un
  importe negativo literal en cada campo monetario de las dos interfaces y en el suelo del `$0`: §7
  (`donations_amount`, `regional_gross_tax`, los dos a la vez) y §10 (`donations_amount`), siempre
  con esperado `$0.00` (ADR 003 §4.1 y §4.4).
- **`zero_divisor`.** No hay ningún divisor en la interfaz congelada —ni cociente, ni prorrateo, ni
  tipo medio—, así que la clase no tiene objeto. El único «cero peligroso» del precepto es el tope
  del 10 % de una cuota íntegra de `$0.00`, que no divide sino que multiplica: se prueba en
  `Art5quater_Cap_With_Zero_Gross_Tax` y `Art5quater_Cap_With_Zero_Gross_Tax_Was_Fifteen`.
- **`empty_and_singleton_list`.** Ninguna entrada es una lista: las dos interfaces reciben un
  importe y un booleano (art. 5 quater.1 y .2, art. 5 quinquies.1 y .2), sin enumeración que
  promediar ni suma de donaciones múltiples. La clase no aplica.
- **`boundary_dates`.** Ninguna fecha: el «periodo impositivo» del art. 5 quater.1 y del
  art. 5 quinquies.1 es un periodo anual que el llamador ya entrega resuelto y no hay devengo dentro
  del *scope*. Ni fin de mes ni 29 de febrero tienen cabida.
- **Escala autonómica.** Ninguno de los dos artículos trae tabla de tramos ni columna «cuota
  íntegra»: el art. 5 quater.1 se limita a tomar la cuota íntegra autonómica como un dato
  (`regional_gross_tax`) y las fronteras de la escala balear son del ticket `balearicislands_scale`.
  Aquí solo se prueba su uso como tope (§5).
- **Cadena de excepciones.** No hay ninguna en la `catala-metadata` congelada ni en el texto que
  haga prevalecer un supuesto sobre otro: los arts. 5 quater y 5 quinquies son dos deducciones
  acumulables entre sí (bases y beneficiarios distintos, nota del backlog) y sus condiciones
  documentales son hechos del llamador. La única prelación del precepto es la incompatibilidad del
  art. 5 quater.3 con la deducción del art. 5 bis, que el fragmento declara en `incompatibilities`
  con `chooser: "contribuyente"` (tickets `W2-IB-08` y `W2-IB-09`) y que **no** vive en ninguno de
  los dos *scopes*: la resuelve el llamador entregando `$0` en la que no aplique (ADR 004 §2), nunca
  con una condición negativa dentro del modelo (`AGENTS.md` §1.2). Por eso no hay `label` /
  `exception` que probar y el caso de abstención se cubre por la vía que el *scope* sí publica:
  `requirements_met = false` (§6).
