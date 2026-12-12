> Using LaRioja_tax_liability

# Tests (Oracle) — W2-LR-16 Cuota líquida autonómica: mínimo autonómico, deducciones del art. 77 y suelo del art. 32.16 (LIRPF 56.3, 73 y 77)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket
(`docs/ticket_reports/W2-LR-16__oracle.json`).

Texto fijado: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006, BOE-A-2006-20764)
para los arts. 56.2, 56.3, 60.2, 73, 74.1, 76 y 77, y
`sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (Ley 10/2017, BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`) para los arts. 31, 31 bis y 32.16. La interfaz que se
prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/la_rioja.json`, con
huella `6d8238003f4dd4aa948d72770b305b4dba6d743fc8e9c37c0fb352e338c4b97a`: un *scope*
`LaRiojaTaxLiability` con siete entradas (`money`, salvo `regional_deductions`, que es
`list of money`), tres campos internos y cinco salidas `money`.

Nota sobre las citas: los `source_lines` del ticket apuntan a los bloques 2056-2075 (art. 54,
patrimonios protegidos), 2470-2490 (art. 68.4, rentas de Ceuta y Melilla) y 2604-2640 (arts. 72 a
74). Los dos primeros no contienen los artículos del ticket. Este fichero cita los párrafos por su
línea real en `sources/`, comprobada una a una, y la discrepancia queda abierta en `open_doubts`.

## 0. Texto literal de los preceptos (cita del BOE, sin resumir)

### Art. 56.2 y 56.3 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2104-2110`

```text
2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.
```

### Art. 73 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2632`

```text
La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.
```

### Art. 74.1 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2636-2640`

```text
1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.
```

### Art. 76 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2670-2682`

```text
La parte de base liquidable del ahorro que exceda, en su caso, del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta ley, será gravada de la siguiente forma:

1.º A la base liquidable del ahorro se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable del ahorro correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta ley, la escala prevista en el número 1.º anterior.
```

### Art. 77 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2706-2712`

```text
1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.
```

### Art. 31 de la Ley 10/2017 (La Rioja) — `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:390-401`

```text
Conforme a lo previsto en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, la escala autonómica en el impuesto sobre la renta de las personas físicas será la siguiente (en euros):

| Base liquidable hasta | Cuota íntegra | Resto base liquidable hasta | Tipo porcentaje aplicable |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.450,00 | 8,00 |
| 12.450,00 | 996,00 | 7.750,00 | 10,60 |
| 20.200,00 | 1.817,50 | 15.000,00 | 13,60 |
| 35.200,00 | 3.857,50 | 4.800,00 | 17,80 |
| 40.000,00 | 4.711,90 | 10.000,00 | 18,30 |
| 50.000,00 | 6.541,90 | 10.000,00 | 19,00 |
| 60.000,00 | 8.441,90 | 60.000,00 | 24,50 |
| 120.000,00 | 23.141,90 | En adelante | 27,00 |
```

### Art. 31 bis de la Ley 10/2017 (La Rioja) — `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:417-421`

```text
De conformidad con lo dispuesto en el artículo 46.1.a) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se incrementa en un 10 % el mínimo por discapacidad de descendientes establecido en el artículo 60.2 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

Así, el mínimo por discapacidad de descendientes será de 3.300 euros anuales. Dicho importe será de 9.900 euros anuales cuando se acredite un grado de discapacidad igual o superior al 65 %.

No se modifica la cuantía del concepto ‘gastos de asistencia’ regulado en el párrafo segundo del mencionado artículo 60.2 de la Ley del Impuesto sobre la Renta de las Personas Físicas.
```

### Art. 60.2 LIRPF, el mínimo estatal que el art. 31 bis incrementa — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2186-2188`

```text
2\. El mínimo por discapacidad de ascendientes o descendientes será de 3.000 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo a que se refieren los artículos 58 y 59 de esta Ley, que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.000 euros anuales, por cada uno de ellos que acrediten un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.000 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.
```

### Art. 32.16 de la Ley 10/2017 (La Rioja) — `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:737-741`

```text
16\. Límite a las deducciones de los apartados 14 y 15 anteriores e incompatibilidad.

La cuota líquida autonómica no podrá arrojar un resultado negativo como consecuencia del resultado de las operaciones derivadas de la aplicación de las deducciones recogidas en los apartados 14 y 15 de este artículo.

Las deducciones establecidas en este artículo resultarán incompatibles con el crédito fiscal a que se refiere la Ley de Mecenazgo de la Comunidad Autónoma de La Rioja, en tanto el referido crédito fiscal permanezca vigente.
```

## 1. Contrato de las entradas, con su cita

Tal como las entrega el llamador, y sin que este fichero las calcule:

- `-- general_base_regional_gross_tax`: cuota íntegra autonómica de la base liquidable general,
  art. 74.1 (escala del art. 31 de la Ley 10/2017 menos la misma escala sobre la parte de la base
  correspondiente al mínimo autonómico, art. 74.1.2.º). La calcula `LaRioja_scale` (W2-LR-01).
- `-- savings_base_regional_gross_tax`: cuota íntegra autonómica de la base liquidable del ahorro,
  art. 76 (escala del 9,5 % al 15 % menos la misma escala sobre la parte del mínimo que cae en el
  ahorro, art. 76.2.º). También de `LaRioja_scale`.
- `-- regional_personal_and_family_allowance`: mínimo personal y familiar **autonómico** del art.
  56.3, con el incremento del art. 31 bis de La Rioja (3.300,00 y 9.900,00 euros). `LaRioja_minimum`
  (W2-LR-02).
- `-- state_personal_and_family_allowance`: mínimo personal y familiar **estatal** de los arts. 57 a
  60 LIRPF antes de la modulación del art. 56.3 (3.000,00 y 9.000,00 euros por discapacidad de
  descendientes, art. 60.2). `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11).
- `-- article_68_2_to_68_5_deductions`: importe total de las deducciones de los apartados 2, 3, 4 y 5
  del art. 68 LIRPF, ya con los límites y los requisitos de situación patrimonial de los arts. 69 y
  70 resueltos por quien llama (art. 77.1.a).
- `-- regional_deductions`: una lista con el importe de cada deducción autonómica del art. 32 de la
  Ley 10/2017 que el contribuyente aplica, cada una ya con su límite y con las incompatibilidades
  resueltas por quien llama (art. 77.1.b).
- `-- patronage_and_heritage_deductions_total`: el subtotal de las deducciones de los apartados 14 y
  15 del art. 32 ya acotado por `LaRiojaPatronageDeductionsLimit` (W2-LR-11), incluido el tope del
  30 % de la cuota íntegra autonómica del art. 32.14.g).

## 2. Convenciones que fijan los valores esperados

1. **El ajuste del art. 56.3 es `mínimo autonómico − mínimo estatal`, con su signo y sin recorte.**
   El precepto dice «incrementados o disminuidos … en los importes … aprobados por la Comunidad
   Autónoma», de modo que la magnitud es la resta de los dos importes legales y la spec congelada la
   publica como el ajuste que consume la Oleada 1. El sentido de la resta no es una elección de este
   fichero: `Minimo_personal.TotalPersonalAndFamilyAllowance` integra el campo sumándolo al mínimo
   estatal (`state_personal_and_family_allowance + regional_allowance_adjustment`,
   `src/lirpf/2026/minimo_personal.catala_en.md:92`), así que el ajuste vale exactamente lo que el
   mínimo autonómico excede al estatal; con la resta invertida la Oleada 1 obtendría un mínimo que
   no es el de La Rioja. No se acota en `$0` (ADR 003 §4.1: fuera de las deducciones en cuota el
   signo se conserva y se ve), y los casos A6 y A8 lo prueban con `-$300.00` y `-$0.01`.
2. **Las dos cuotas de base son entradas y este *scope* no las recalcula.** El art. 73 suma, no
   modula: `regional_general_gross_tax` y `regional_savings_gross_tax` valen lo que entrega
   `LaRioja_scale` y `regional_gross_tax` es su suma. La modulación del mínimo del art. 74.1.2.º y
   del art. 76.2.º está ya dentro de las dos entradas (§8 lo comprueba con la aritmética completa).
3. **El 50 % del art. 77.1.a) se lleva en `decimal`** —la spec congelada declara
   `internal half_of_article_68_2_to_68_5_deductions content decimal`— y entra en el único redondeo
   de la cuota líquida. Los casos C3 y C4 están elegidos para que las dos lecturas discrepen: con un
   agregado de 1.001,01 la mitad exacta es 500,505 y la mitad redondeada a céntimos, 500,51.
4. **La mitad se acota en `$0` cuando el agregado es negativo** (ADR 003 §4.1, regla de las
   deducciones de la Oleada 2: una deducción en cuota nunca es negativa). Caso C7.
5. **Cada sumando de `regional_deductions` se acota en `$0` por separado**, no la suma (ADR 003
   §4.1). Casos D4 y D5: `[-$250.00; $100.00]` resta 100,00 y no −150,00.
6. **El suelo de la cuota líquida es del resultado entero, no solo de las deducciones de los
   apartados 14 y 15.** El art. 77.2 dice «El resultado de las operaciones a que se refiere el
   apartado anterior no podrá ser negativo», y el apartado anterior es la resta de **la suma** de las
   letras a) y b); el art. 32.16 de La Rioja es la misma regla para el caso particular de los
   apartados 14 y 15. Por eso la cadena se calcula entera y el suelo se aplica al final (el campo
   interno se llama, en la spec congelada, `regional_net_tax_liability_before_floor`). Casos D6, D8,
   E4, E6, E9 y F3.
7. **Redondeo único al céntimo más próximo, mitad alejándose de cero** (ADR 003 §3.c.1 y §3.d.1,
   `src/core/fiscal_types.catala_en.md:208`): la cadena va en `decimal` y se convierte a `money` una
   sola vez. Medio céntimo exacto en C3 (1.574,495 → 1.574,50), C4 (1.574,485 → 1.574,49), C5
   (99,995 → 100,00) y C6 (99,985 → 99,99).
8. **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2.2): en el límite `u` la
   cuota es exactamente la de la columna «Cuota íntegra» del BOE, y la columna cierra la comprobación
   porque cada fila es la anterior más «resto × tipo» (§4). La cuota es además continua en el
   límite, que es la forma aritmética de la misma regla (§4, notas).
9. **Datos fuera de dominio.** Una entrada negativa que la ley no contempla no inventa un resultado
   (ADR 003 §4.3): los casos A6, A8, C7, D4, D5 y E7 prueban que el signo se conserva en el ajuste y
   que las deducciones se acotan en `$0`.

## 3. Art. 56.3 — el ajuste del mínimo personal y familiar

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Adjustment_Taxpayer_Only:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Adjustment_Taxpayer_Only:
  # A1. Contribuyente sin descendientes con discapacidad: los dos mínimos son el estatal
  # del art. 57.1 (5.550,00) y el art. 31 bis no añade nada. 5.550,00 − 5.550,00 = 0,00.
  # Sin bases ni deducciones las otras cuatro salidas son cero.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Adjustment_Disabled_Descendant_Between33And65:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Adjustment_Disabled_Descendant_Between33And65:
  # A2. Un descendiente con discapacidad del 33 % al 64 %. Art. 31 bis: 3.300,00;
  # art. 60.2 LIRPF: 3.000,00. Autonómico 5.550,00 + 3.300,00 = 8.850,00;
  # estatal 5.550,00 + 3.000,00 = 8.550,00. Ajuste = 8.850,00 − 8.550,00 = 300,00.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $8,850.00
  definition result.state_personal_and_family_allowance equals $8,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_allowance_adjustment = $300.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Adjustment_Disabled_Descendant_AtLeast65:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Adjustment_Disabled_Descendant_AtLeast65:
  # A3. Un descendiente con grado igual o superior al 65 %. Art. 31 bis: 9.900,00;
  # art. 60.2 LIRPF: 9.000,00. Autonómico 5.550,00 + 9.900,00 = 15.450,00;
  # estatal 5.550,00 + 9.000,00 = 14.550,00. Ajuste = 900,00.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $15,450.00
  definition result.state_personal_and_family_allowance equals $14,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_allowance_adjustment = $900.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Adjustment_Two_Disabled_Descendants:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Adjustment_Two_Disabled_Descendants:
  # A4. Dos descendientes con discapacidad del 33 % al 64 %: el mínimo es «por cada uno»
  # (art. 60.2 LIRPF). Autonómico 5.550,00 + 2 × 3.300,00 = 12.150,00; estatal
  # 5.550,00 + 2 × 3.000,00 = 11.550,00. Ajuste = 600,00.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $12,150.00
  definition result.state_personal_and_family_allowance equals $11,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_allowance_adjustment = $600.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Adjustment_With_Assistance_Expenses:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Adjustment_With_Assistance_Expenses:
  # A5. El art. 31 bis no toca los «gastos de asistencia»: siguen en 3.000,00 en las dos
  # capas (art. 60.2, párrafo segundo). Autonómico 5.550,00 + 3.300,00 + 3.000,00 =
  # 11.850,00; estatal 5.550,00 + 3.000,00 + 3.000,00 = 11.550,00. Ajuste = 300,00.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $11,850.00
  definition result.state_personal_and_family_allowance equals $11,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_allowance_adjustment = $300.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Adjustment_Negative_Not_Clamped:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Adjustment_Negative_Not_Clamped:
  # A6. Clase de entrada `negative_money`: el art. 56.3 dice «incrementados o
  # disminuidos», así que una diferencia negativa se conserva con su signo y no se acota
  # (ADR 003 §4.1). 5.550,00 − 5.850,00 = −300,00. La Rioja no produce este caso en 2026
  # (el art. 31 bis solo incrementa), pero el contrato de la resta no se puede silenciar.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,850.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_allowance_adjustment = -$300.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Adjustment_Leaves_One_Cent:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Adjustment_Leaves_One_Cent:
  # A7. Frontera `$0` del ajuste, punto u + 0,01: 5.550,01 − 5.550,00 = 0,01.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.01
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_allowance_adjustment = $0.01

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Adjustment_Short_By_One_Cent:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Adjustment_Short_By_One_Cent:
  # A8. Frontera `$0` del ajuste, punto u − 0,01: 5.549,99 − 5.550,00 = −0,01.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,549.99
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_allowance_adjustment = -$0.01
```

## 4. Art. 73 — la suma de las dos cuotas y la columna «Cuota íntegra» del BOE

La columna «Cuota íntegra» del art. 31 se comprueba fila a fila: cada fila es la anterior más
«resto base liquidable × tipo».

- 12.450,00 × 8,00 % = 996,00.
- 996,00 + 7.750,00 × 10,60 % = 996,00 + 821,50 = 1.817,50.
- 1.817,50 + 15.000,00 × 13,60 % = 1.817,50 + 2.040,00 = 3.857,50.
- 3.857,50 + 4.800,00 × 17,80 % = 3.857,50 + 854,40 = 4.711,90.
- 4.711,90 + 10.000,00 × 18,30 % = 4.711,90 + 1.830,00 = 6.541,90.
- 6.541,90 + 10.000,00 × 19,00 % = 6.541,90 + 1.900,00 = 8.441,90.
- 8.441,90 + 60.000,00 × 24,50 % = 8.441,90 + 14.700,00 = 23.141,90.

La escala del ahorro del art. 76 cierra igual: 6.000 × 9,5 % = 570; 570 + 44.000 × 10,5 % = 5.190;
5.190 + 150.000 × 11,5 % = 22.440; 22.440 + 100.000 × 13,5 % = 35.940.

En los nueve casos siguientes las dos entradas son el importe que `LaRioja_scale` entrega cuando la
base coincide con el límite de un tramo (art. 74.1 con mínimo autonómico cero, o art. 76 con la
totalidad de la base en la primera fila): el límite pertenece al tramo inferior, así que la cuota es
la de la columna del BOE (ADR 003 §1.2.2). Las demás entradas quedan neutras —mínimos iguales, sin
deducciones— para que lo único que se mueva sea la suma del art. 73.

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_First_Bracket:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_First_Bracket:
  # B1. Base liquidable general 0,00 y base del ahorro 0,00: las dos cuotas son 0,00
  # (primera fila de las dos escalas: 0,00 hasta 12.450,00 al 8,00 % y 0 hasta 6.000 al
  # 9,5 %). La suma del art. 73 es 0,00.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_12450_And_6000:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_12450_And_6000:
  # B2. Límite 12.450,00 de la escala autonómica: 996,00 (columna del art. 31). Límite
  # 6.000 de la escala del ahorro: 570 (columna del art. 76). 996,00 + 570,00 = 1.566,00.
  definition result.general_base_regional_gross_tax equals $996.00
  definition result.savings_base_regional_gross_tax equals $570.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_general_gross_tax = $996.00
  assertion result.regional_savings_gross_tax = $570.00
  assertion result.regional_gross_tax = $1,566.00
  assertion result.regional_net_tax_liability = $1,566.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_20200_And_50000:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_20200_And_50000:
  # B3. Límite 20.200,00: 1.817,50. Límite 50.000,00 del ahorro: 5.190. Suma =
  # 1.817,50 + 5.190,00 = 7.007,50.
  definition result.general_base_regional_gross_tax equals $1,817.50
  definition result.savings_base_regional_gross_tax equals $5,190.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_gross_tax = $7,007.50
  assertion result.regional_net_tax_liability = $7,007.50

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_35200_And_200000:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_35200_And_200000:
  # B4. Límite 35.200,00: 3.857,50. Límite 200.000,00 del ahorro: 22.440. Suma =
  # 3.857,50 + 22.440,00 = 26.297,50.
  definition result.general_base_regional_gross_tax equals $3,857.50
  definition result.savings_base_regional_gross_tax equals $22,440.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_gross_tax = $26,297.50

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_40000_And_300000:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_40000_And_300000:
  # B5. Límite 40.000,00: 4.711,90. Último límite del ahorro, 300.000,00: 35.940. Suma =
  # 4.711,90 + 35.940,00 = 40.651,90.
  definition result.general_base_regional_gross_tax equals $4,711.90
  definition result.savings_base_regional_gross_tax equals $35,940.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_gross_tax = $40,651.90

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_50000:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_50000:
  # B6. Límite 50.000,00: 6.541,90, sin base del ahorro. Suma = 6.541,90.
  definition result.general_base_regional_gross_tax equals $6,541.90
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_gross_tax = $6,541.90

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_60000:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_60000:
  # B7. Límite 60.000,00: 8.441,90, sin base del ahorro. Suma = 8.441,90.
  definition result.general_base_regional_gross_tax equals $8,441.90
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_gross_tax = $8,441.90

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_120000:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Bracket_120000:
  # B8. Último límite de la escala autonómica, 120.000,00: 23.141,90. Suma = 23.141,90.
  definition result.general_base_regional_gross_tax equals $23,141.90
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_gross_tax = $23,141.90

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Last_Brackets:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Gross_Tax_Last_Brackets:
  # B9. Base general 150.000,00: 23.141,90 + 30.000,00 × 27,00 % = 23.141,90 + 8.100,00
  # = 31.241,90. Base del ahorro 500.000,00: 35.940 + 200.000 × 15 % = 35.940,00 +
  # 30.000,00 = 65.940,00. Suma del art. 73 = 31.241,90 + 65.940,00 = 97.181,90.
  definition result.general_base_regional_gross_tax equals $31,241.90
  definition result.savings_base_regional_gross_tax equals $65,940.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_gross_tax = $97,181.90
  assertion result.regional_net_tax_liability = $97,181.90
```

Notas sobre las fronteras de los tramos: en el límite exacto la cuota es la de la columna y la
función es continua, porque el tramo que empieza no aporta nada con base cero. Un céntimo por encima
del límite 12.450,00 el exceso tributa al 10,60 %, 0,00106 euros, que redondeado a céntimos sigue
dando 996,00; un céntimo por debajo, 12.449,99 × 8,00 % = 995,9992, redondea a 996,00. Ese par no
distingue nada a nivel de `money` y por eso no se escribe como caso: la frontera que este ticket
tiene que probar con sus tres literales es la del suelo en `$0` (§6 y §7), no la de los tramos, que
pertenece a `LaRioja_scale` (W2-LR-01).

## 5. Art. 77.1.a) — el 50 % del importe total de las deducciones del art. 68

Cuota íntegra autonómica 2.075,00 (base general) en C1 a C4, C7 y C8; 100,00 en C5 y C6. Las
deducciones autonómicas y el mecenazgo quedan a cero para aislar la letra a).

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Half_Of_Even_Total:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Half_Of_Even_Total:
  # C1. 1.000,00 × 50 % = 500,00. 2.075,00 − 500,00 = 1.575,00. El art. 67.1.b) resta la
  # otra mitad en la capa estatal (W1-16): aquí solo se resta una.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $1,575.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Half_Of_Odd_Total_With_Cents:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Half_Of_Odd_Total_With_Cents:
  # C2. 1.001,00 × 50 % = 500,50. 2.075,00 − 500,50 = 1.574,50.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,001.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $1,574.50

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Half_Third_Decimal_Rounds_Up:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Half_Third_Decimal_Rounds_Up:
  # C3. La mitad en `decimal` (spec congelada) frente a la mitad en `money`. Agregado
  # 1.001,01: mitad exacta 500,505 y mitad redondeada 500,51. Cadena única:
  # 2.075,00 − 500,505 = 1.574,495 → 1.574,50 (mitad alejándose de cero). Con la mitad
  # redondeada antes daría 1.574,49: el caso distingue las dos lecturas.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,001.01
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $1,574.50

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Half_Third_Decimal_Rounds_Down:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Half_Third_Decimal_Rounds_Down:
  # C4. Agregado 1.001,03: mitad exacta 500,515 y mitad redondeada 500,52. Cadena única:
  # 2.075,00 − 500,515 = 1.574,485 → 1.574,49. Con la mitad redondeada antes daría
  # 1.574,48.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,001.03
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $1,574.49

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Half_Of_One_Cent:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Half_Of_One_Cent:
  # C5. Agregado 0,01: mitad 0,005. 100,00 − 0,005 = 99,995 → 100,00 (medio céntimo
  # alejándose de cero). Con la mitad redondeada antes (0,01) daría 99,99.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $100.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Half_Of_Three_Cents:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Half_Of_Three_Cents:
  # C6. Agregado 0,03: mitad 0,015. 100,00 − 0,015 = 99,985 → 99,99. Con la mitad
  # redondeada antes (0,02) daría 99,98.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $99.99

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Half_Negative_Clamped:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Half_Negative_Clamped:
  # C7. Clase de entrada `negative_money`: un agregado fuera de dominio no puede subir la
  # cuota. La mitad se acota en 0,00 (ADR 003 §4.1) y la cuota queda en 2.075,00; sin el
  # acotado, −1.000,00 × 50 % = −500,00 la subiría a 2.575,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $2,075.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Half_Of_Zero:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Half_Of_Zero:
  # C8. Agregado 0,00: la cuota líquida es la íntegra, 2.075,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $2,075.00
```

## 6. Art. 77.1.b) — la lista de deducciones autonómicas y la frontera del suelo

Cuota íntegra autonómica 2.075,00 en todos los casos de esta sección, con la letra a) y el mecenazgo
a cero: lo único que se resta es la lista. Los importes de la lista son los que el llamador entrega
ya topados por el módulo de cada deducción (§1): 600,00 y 500,00 son los topes del art. 32.3 y del
art. 32.6, 452,00 el del art. 32.2, 300,00 el del art. 32.7 para los vehículos de las letras a) a h)
y 105,00 el del art. 32.18.

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Regional_Empty_List:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Regional_Empty_List:
  # D1. Clase de entrada `empty_and_singleton_list`, extremo inferior: lista vacía. Sin
  # deducciones autonómicas la cuota líquida es la íntegra, 2.075,00. La suma de una lista
  # vacía vale 0,00 y no es un error de dominio.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $2,075.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Regional_Singleton_List:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Regional_Singleton_List:
  # D2. Clase de entrada `empty_and_singleton_list`, extremo superior: una sola deducción
  # de 250,00. 2.075,00 − 250,00 = 1.825,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$250.00]
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $1,825.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Regional_Three_Deductions:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Regional_Three_Deductions:
  # D3. Tres deducciones: 250,00 + 300,00 + 105,00 = 655,00.
  # 2.075,00 − 655,00 = 1.420,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$250.00; $300.00; $105.00]
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $1,420.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Regional_Negative_Deduction_Clamped:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Regional_Negative_Deduction_Clamped:
  # D4. Clase de entrada `negative_money`: una deducción fuera de dominio (−250,00) se
  # acota en 0,00 (ADR 003 §4.1) y la cuota queda en 2.075,00; sin el acotado la resta de
  # −250,00 la subiría a 2.325,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00]
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $2,075.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Regional_Mixed_List_Clamped_Per_Item:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Regional_Mixed_List_Clamped_Per_Item:
  # D5. El acotado es por sumando y no por el total: −250,00 aporta 0,00 y 100,00 aporta
  # 100,00, así que se restan 100,00 y la cuota es 1.975,00. Acotar la suma daría
  # 100,00 − 250,00 = −150,00 → 0,00 y la cuota quedaría en 2.075,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00; $100.00]
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $1,975.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Regional_Exhausts_Liability:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Regional_Exhausts_Liability:
  # D6. Frontera del suelo en su punto u: 2.075,00 de deducciones agotan la cuota
  # exactamente y el art. 32.16 no tiene nada que recortar. 2.075,00 − 2.075,00 = 0,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$2,075.00]
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Regional_Leaves_One_Cent:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Regional_Leaves_One_Cent:
  # D7. Frontera del suelo, punto u − 0,01: 2.074,99 de deducciones dejan 0,01 de cuota.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$2,074.99]
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Regional_Exceeds_By_One_Cent:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Regional_Exceeds_By_One_Cent:
  # D8. Frontera del suelo, punto u + 0,01: 2.075,01 de deducciones dejan la cuota en
  # −0,01 antes del suelo y el art. 32.16 la lleva a 0,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$2,075.01]
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Regional_Five_Real_Deductions:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Regional_Five_Real_Deductions:
  # D9. Cinco deducciones con los topes del art. 32: 600,00 (32.3, escuelas infantiles),
  # 500,00 (32.6, escolarización de 0 a 3 años), 452,00 (32.2, vivienda habitual en
  # pequeño municipio), 300,00 (32.7, vehículo de las letras a) a h)) y 105,00 (32.18).
  # Suma = 1.957,00. 2.075,00 − 1.957,00 = 118,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$600.00; $500.00; $452.00; $300.00; $105.00]
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_net_tax_liability = $118.00
```

## 7. Arts. 32.16 y 77.2 — el suelo en `$0` con las dos letras y el mecenazgo

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Patronage_Subtracted:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Patronage_Subtracted:
  # E1. 2.075,00 − 300,00 de los apartados 14 y 15 = 1.775,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $300.00
  assertion result.regional_net_tax_liability = $1,775.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Patronage_Exhausts_Liability:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Patronage_Exhausts_Liability:
  # E2. 1.000,00 − 1.000,00 = 0,00: el mecenazgo consume la cuota entera y el art. 32.16
  # no tiene nada que recortar.
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $1,000.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Patronage_Leaves_One_Cent:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Patronage_Leaves_One_Cent:
  # E3. Frontera del suelo, u − 0,01: 1.000,00 − 999,99 = 0,01.
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $999.99
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Patronage_Exceeds_By_One_Cent:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Patronage_Exceeds_By_One_Cent:
  # E4. Frontera del suelo, u + 0,01: 1.000,00 − 1.000,01 = −0,01 → 0,00 (art. 32.16).
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $1,000.01
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_All_Subtractions_Combined:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_All_Subtractions_Combined:
  # E5. Las dos letras del art. 77.1 y el mecenazgo a la vez: cuota 3.000,00; letra a)
  # 1.000,00 × 50 % = 500,00; letra b) 200,00 + 100,00 = 300,00; apartados 14 y 15
  # 500,00. 3.000,00 − 500,00 − 300,00 − 500,00 = 1.700,00.
  definition result.general_base_regional_gross_tax equals $3,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$200.00; $100.00]
  definition result.patronage_and_heritage_deductions_total equals $500.00
  assertion result.regional_net_tax_liability = $1,700.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_All_Subtractions_Floor:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_All_Subtractions_Floor:
  # E6. 1.000,00 − 500,00 − 600,00 − 400,00 = −500,00 → 0,00. El suelo del art. 77.2 es
  # del resultado entero y no solo del mecenazgo: con los apartados 14 y 15 solos, el
  # resultado antes del suelo sería 1.000,00 − 400,00 = 600,00 y el suelo no actuaría.
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$600.00]
  definition result.patronage_and_heritage_deductions_total equals $400.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Patronage_Negative_Clamped:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Patronage_Negative_Clamped:
  # E7. Clase de entrada `negative_money`: el subtotal de los apartados 14 y 15 es una
  # deducción en cuota y se acota en 0,00 (ADR 003 §4.1); la cuota se queda en 1.000,00 y
  # no sube a 1.100,00.
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals -$100.00
  assertion result.regional_net_tax_liability = $1,000.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Combined_Frontier_Leaves_One_Cent:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Combined_Frontier_Leaves_One_Cent:
  # E8. Frontera del suelo con la cadena completa, u − 0,01:
  # 2.075,00 − 500,00 − 574,99 − 1.000,00 = 0,01.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$574.99]
  definition result.patronage_and_heritage_deductions_total equals $1,000.00
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Combined_Frontier_Exceeds_By_One_Cent:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Combined_Frontier_Exceeds_By_One_Cent:
  # E9. Frontera del suelo con la cadena completa, u + 0,01:
  # 2.075,00 − 500,00 − 575,01 − 1.000,00 = −0,01 → 0,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$575.01]
  definition result.patronage_and_heritage_deductions_total equals $1,000.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Floor_From_Zero_Gross_Tax:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Floor_From_Zero_Gross_Tax:
  # E10. Cuota íntegra 0,00 (base del ahorro sin cuota y base general consumida por el
  # mínimo, art. 74.1.2.º) y agregado del art. 68 de 0,01: mitad 0,005.
  # 0,00 − 0,005 = −0,005 → 0,00. Ningún resultado negativo sobre cuota cero.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00
```

## 8. Casos de conjunto con cifras riojanas

Los tres casos parten del mínimo autonómico de 8.850,00 (contribuyente 5.550,00 más un descendiente
con discapacidad del 33 % al 64 %, 3.300,00) frente al estatal de 8.550,00, así que el ajuste del
art. 56.3 es 300,00 en los tres. La cuota de cada base se calcula a mano con la columna del art. 31 y
la del art. 76, que es lo que `LaRioja_scale` entrega como entrada.

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Joint_Case_General_Above_Minimum:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Joint_Case_General_Above_Minimum:
  # F1. Base liquidable general 30.000,00 (mayor que el mínimo de 8.850,00; art. 56.2,
  # párrafo primero) y base del ahorro 5.000,00.
  # General: escala(30.000,00) = 996,00 + 7.750,00 × 10,60 % + 9.800,00 × 13,60 %
  # = 996,00 + 821,50 + 1.332,80 = 3.150,30; escala(8.850,00) = 8.850,00 × 8,00 %
  # = 708,00; art. 74.1.2.º → 3.150,30 − 708,00 = 2.442,30.
  # Ahorro: 5.000,00 × 9,5 % = 475,00 y no hay parte del mínimo en el ahorro.
  # Cuota íntegra = 2.442,30 + 475,00 = 2.917,30. Deducciones autonómicas 600,00 + 500,00
  # = 1.100,00. 2.917,30 − 1.100,00 = 1.817,30.
  definition result.general_base_regional_gross_tax equals $2,442.30
  definition result.savings_base_regional_gross_tax equals $475.00
  definition result.regional_personal_and_family_allowance equals $8,850.00
  definition result.state_personal_and_family_allowance equals $8,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$600.00; $500.00]
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_allowance_adjustment = $300.00
  assertion result.regional_general_gross_tax = $2,442.30
  assertion result.regional_savings_gross_tax = $475.00
  assertion result.regional_gross_tax = $2,917.30
  assertion result.regional_net_tax_liability = $1,817.30

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Joint_Case_General_Below_Minimum:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Joint_Case_General_Below_Minimum:
  # F2. Base liquidable general 5.000,00, inferior al mínimo de 8.850,00 (art. 56.2,
  # párrafo segundo): 5.000,00 van a la base general y 3.850,00 al ahorro. Base del
  # ahorro 10.000,00.
  # General: escala(5.000,00) − escala(5.000,00) = 0,00, porque toda la base corresponde
  # al mínimo (art. 74.1.2.º).
  # Ahorro: escala(10.000,00) = 570,00 (6.000 al 9,5 %) + 4.000,00 × 10,5 % = 570,00 +
  # 420,00 = 990,00; escala(3.850,00) = 3.850,00 × 9,5 % = 365,75; art. 76.2.º →
  # 990,00 − 365,75 = 624,25.
  # Cuota íntegra = 0,00 + 624,25 = 624,25, sin deducciones → 624,25.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $624.25
  definition result.regional_personal_and_family_allowance equals $8,850.00
  definition result.state_personal_and_family_allowance equals $8,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_allowance_adjustment = $300.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $624.25
  assertion result.regional_gross_tax = $624.25
  assertion result.regional_net_tax_liability = $624.25

#[test]
declaration scope Test_Oracle_LaRioja_W2LR16_Joint_Case_Deduction_Above_Net:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_Oracle_LaRioja_W2LR16_Joint_Case_Deduction_Above_Net:
  # F3. Las mismas entradas que F2 con dos deducciones autonómicas: 600,00 (el tope del
  # art. 32.3 por menor) + 105,00 = 705,00. 624,25 − 705,00 = −80,75 → 0,00 por el art.
  # 77.2. Las deducciones no se recortan a 624,25 en la entrada —eso es del llamador— y el
  # suelo es del cierre.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $624.25
  definition result.regional_personal_and_family_allowance equals $8,850.00
  definition result.state_personal_and_family_allowance equals $8,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$600.00; $105.00]
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_gross_tax = $624.25
  assertion result.regional_net_tax_liability = $0.00
```

## 9. Cobertura de las clases de entrada del backlog

- `negative_money`: importes negativos literales en A6 y A8 (ajuste, `-$300.00` y `-$0.01`), C7
  (`-$1,000.00` de deducciones del art. 68), D4 y D5 (`-$250.00` dentro de la lista) y E7
  (`-$100.00` de mecenazgo).
- `empty_and_singleton_list`: lista vacía en A1, B1 a B9, C1 a C8, D1, E1 a E4, E7 y E10, y lista
  de un solo elemento en D2 (`[$250.00]`), D6, D7, D8, E8 y E9.
- `zero_divisor` y `boundary_dates` no las declara el ticket: la interfaz congelada no tiene
  divisores —las dos fracciones del fichero son el 50 % del art. 77.1.a) y la suma de una lista, sin
  reparto entre cotitulares— ni fechas, de modo que no hay divisor que blindar ni fecha de devengo
  que probar.

## 10. Resumen de valores esperados

| Caso | Entradas (base general / ahorro / mín. autonómico / mín. estatal / art. 68 / lista / 14-15) | Esperado |
| :--- | :--- | ---: |
| A1 | 0,00 / 0,00 / 5.550,00 / 5.550,00 / 0,00 / [] / 0,00 | ajuste 0,00 |
| A2 | 0,00 / 0,00 / 8.850,00 / 8.550,00 / 0,00 / [] / 0,00 | ajuste 300,00 |
| A3 | 0,00 / 0,00 / 15.450,00 / 14.550,00 / 0,00 / [] / 0,00 | ajuste 900,00 |
| A4 | 0,00 / 0,00 / 12.150,00 / 11.550,00 / 0,00 / [] / 0,00 | ajuste 600,00 |
| A5 | 0,00 / 0,00 / 11.850,00 / 11.550,00 / 0,00 / [] / 0,00 | ajuste 300,00 |
| A6 | 0,00 / 0,00 / 5.550,00 / 5.850,00 / 0,00 / [] / 0,00 | ajuste −300,00 |
| A7 | 0,00 / 0,00 / 5.550,01 / 5.550,00 / 0,00 / [] / 0,00 | ajuste 0,01 |
| A8 | 0,00 / 0,00 / 5.549,99 / 5.550,00 / 0,00 / [] / 0,00 | ajuste −0,01 |
| B1-B9 | columna «Cuota íntegra» del art. 31 y del art. 76 | íntegra = suma |
| C1 | 2.075,00 / 0,00 / 5.550,00 / 5.550,00 / 1.000,00 / [] / 0,00 | líquida 1.575,00 |
| C2 | ídem con 1.001,00 | líquida 1.574,50 |
| C3 | ídem con 1.001,01 | líquida 1.574,50 |
| C4 | ídem con 1.001,03 | líquida 1.574,49 |
| C5 | 100,00 / 0,00 / 5.550,00 / 5.550,00 / 0,01 / [] / 0,00 | líquida 100,00 |
| C6 | 100,00 / 0,00 / 5.550,00 / 5.550,00 / 0,03 / [] / 0,00 | líquida 99,99 |
| C7 | 2.075,00 / 0,00 / 5.550,00 / 5.550,00 / −1.000,00 / [] / 0,00 | líquida 2.075,00 |
| C8 | 2.075,00 / 0,00 / 5.550,00 / 5.550,00 / 0,00 / [] / 0,00 | líquida 2.075,00 |
| D1 | 2.075,00 / 0,00 / 5.550,00 / 5.550,00 / 0,00 / [] / 0,00 | líquida 2.075,00 |
| D2 | ídem con [250,00] | líquida 1.825,00 |
| D3 | ídem con [250,00; 300,00; 105,00] | líquida 1.420,00 |
| D4 | ídem con [−250,00] | líquida 2.075,00 |
| D5 | ídem con [−250,00; 100,00] | líquida 1.975,00 |
| D6 | ídem con [2.075,00] | líquida 0,00 |
| D7 | ídem con [2.074,99] | líquida 0,01 |
| D8 | ídem con [2.075,01] | líquida 0,00 |
| D9 | ídem con los cinco topes del art. 32 | líquida 118,00 |
| E1 | 2.075,00 / 0,00 / 5.550,00 / 5.550,00 / 0,00 / [] / 300,00 | líquida 1.775,00 |
| E2 | 1.000,00 / 0,00 / 5.550,00 / 5.550,00 / 0,00 / [] / 1.000,00 | líquida 0,00 |
| E3 | 1.000,00 / 0,00 / 5.550,00 / 5.550,00 / 0,00 / [] / 999,99 | líquida 0,01 |
| E4 | 1.000,00 / 0,00 / 5.550,00 / 5.550,00 / 0,00 / [] / 1.000,01 | líquida 0,00 |
| E5 | 3.000,00 / 0,00 / 5.550,00 / 5.550,00 / 1.000,00 / [200,00; 100,00] / 500,00 | líquida 1.700,00 |
| E6 | 1.000,00 / 0,00 / 5.550,00 / 5.550,00 / 1.000,00 / [600,00] / 400,00 | líquida 0,00 |
| E7 | 1.000,00 / 0,00 / 5.550,00 / 5.550,00 / 0,00 / [] / −100,00 | líquida 1.000,00 |
| E8 | 2.075,00 / 0,00 / 5.550,00 / 5.550,00 / 1.000,00 / [574,99] / 1.000,00 | líquida 0,01 |
| E9 | 2.075,00 / 0,00 / 5.550,00 / 5.550,00 / 1.000,00 / [575,01] / 1.000,00 | líquida 0,00 |
| E10 | 0,00 / 0,00 / 5.550,00 / 5.550,00 / 0,01 / [] / 0,00 | líquida 0,00 |
| F1 | 2.442,30 / 475,00 / 8.850,00 / 8.550,00 / 0,00 / [600,00; 500,00] / 0,00 | íntegra 2.917,30 · líquida 1.817,30 |
| F2 | 0,00 / 624,25 / 8.850,00 / 8.550,00 / 0,00 / [] / 0,00 | íntegra 624,25 · líquida 624,25 |
| F3 | 0,00 / 624,25 / 8.850,00 / 8.550,00 / 0,00 / [600,00; 105,00] / 0,00 | íntegra 624,25 · líquida 0,00 |
