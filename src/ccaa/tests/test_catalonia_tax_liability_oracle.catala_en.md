> Using Catalonia_tax_liability

# Tests (Oracle) — W2-CT-13 Cierre de la comunidad: ajuste del mínimo del art. 56.3 y cuota líquida autonómica del art. 77

Oracle ciego del ticket `W2-CT-13` (arts. 73 y 77 LIRPF, con los arts. 56.2 y 56.3 LIRPF y el mínimo
autonómico del art. 611-2 del Decreto Legislativo 1/2024 como piezas de la cadena). Los valores
esperados de este fichero están deducidos a mano del texto fijado, con la aritmética escrita junto a
cada caso, y **no** proceden de ninguna ejecución del módulo ni de su test (`AGENTS.md` §5.2). El
módulo del Coder y su test no se han leído: si un caso falla, el hallazgo es que el módulo o la spec
están mal y se escala con el cierre JSON, no se ajusta el caso.

Texto fijado: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56,
57.1, 58.1, 73, 74, 75, 76 y 77 LIRPF, y `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md`
(BOE-A-2024-6951, commit `af00db0c3136bc6b6758ca2cd20807994b70f6c2`) para los arts. 611-1 y 611-2 del
Decreto Legislativo 1/2024. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/cataluna.json`, con huella
`b853ae4895ac86c36b0e837179430e7326fd81ce4868d3b41a6b6690b9111265`: un `scope`
`CataloniaTaxLiability` con cuatro salidas de tipo `money` —`regional_allowance_adjustment`,
`regional_general_gross_tax`, `regional_savings_gross_tax` y `regional_net_tax_liability`— y las tres
`internal` que el precepto nombra.

`gross_tax_scope` es un subscope `Catalonia_scale.CataloniaGrossTax` cuyas cinco entradas
(`general_taxable_base`, `savings_taxable_base`, `regional_personal_and_family_allowance`,
`food_annuities_to_children` y `children_entitled_to_descendants_allowance`) tienen el mismo nombre
que las cinco entradas homónimas de este `scope`. Los casos definen **solo** las entradas de
`CataloniaTaxLiability`: que las cinco lleguen al subscope es contrato del módulo, y un caso que las
definiera dos veces no probaría nada sobre ese enlace.

Notas de método, aplicadas en todos los casos:

1. **El mínimo que se declara es el legal.** El art. 611-2 fija 5.550,00 euros anuales y el art. 57.1
   LIRPF la misma cuantía, de modo que los casos usan 5.550,00 (contribuyente solo) o 7.950,00
   (5.550,00 más los 2.400,00 del primer descendiente del art. 58.1) y el ajuste del art. 56.3 sale
   cero. La única excepción es B1, que pone las dos cuantías a `$0.00` como sonda del elemento neutro
   del art. 73: no es una cuantía que Cataluña publique, y el caso integrado H1 usa la legal.
2. **Redondeo de `money`** (`src/core/fiscal_types.catala_en.md` §4): cada producto y cada suma
   redondean a céntimos alejándose de cero, así que la cuota de una escala es la suma de los productos
   de tramo ya redondeados (`src/core/fiscal_math.catala_en.md` §4). Los casos de medio céntimo del
   art. 77.1.a) (E2 y E3) existen precisamente para fijar ese criterio.
3. **Suelo del art. 77.2:** recae sobre el resultado de las dos restas del apartado 1, no sobre cada
   una, y no toca una cuota positiva (G1, G2 y G3).
4. **Deducciones fuera de dominio:** el importe de una deducción en cuota nunca es negativo y, en una
   lista, se acota **cada sumando** (ADR 003 §4.1, regla de las deducciones de la Oleada 2). E4, F4 y
   F5 fijan esa lectura.

## 1. Texto fijado

### Art. 56.2 y 56.3 LIRPF — reparto del mínimo y ajuste autonómico

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

### Art. 57.1 y 58.1 LIRPF — las dos cuantías que entran en el mínimo

1\. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.

1\. El mínimo por descendientes será, por cada uno de ellos menor de veinticinco años o con discapacidad cualquiera que sea su edad, siempre que conviva con el contribuyente y no tenga rentas anuales, excluidas las exentas, superiores a 8.000 euros, de:

2.400 euros anuales por el primero.

### Art. 73 LIRPF — cuota íntegra autonómica

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

### Art. 74.1 LIRPF — escala autonómica de la base general

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

### Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

### Art. 76 LIRPF — escala del ahorro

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

### Art. 77 LIRPF — cuota líquida autonómica

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

### Art. 611-1 del Decreto Legislativo 1/2024 — escala autonómica de Cataluña

La escala autonómica del impuesto sobre la renta de las personas físicas es la siguiente:

| Base liquidable Hasta (euros) | Cuota íntegra (Euros) | Resto base liquidable Hasta (euros) | Tipo aplicable porcentaje (%) |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.500,00 | 9,50 |
| 12.500,00 | 1.187,50 | 9.500,00 | 12,50 |
| 22.000,00 | 2.375,00 | 11.000,00 | 16,00 |
| 33.000,00 | 4.135,00 | 20.000,00 | 19,00 |
| 53.000,00 | 7.935,00 | 37.000,00 | 21,50 |
| 90.000,00 | 15.890,00 | 30.000,00 | 23,50 |
| 120.000,00 | 22.940,00 | 55.000,00 | 24,50 |
| 175.000,00 | 36.415,00 | En adelante | 25,50 |

### Art. 611-2 del Decreto Legislativo 1/2024 — mínimo del contribuyente

El importe del mínimo personal del contribuyente es, con carácter general, de 5.550 euros anuales.

## 2. La columna «Cuota íntegra» del cuadro del BOE, comprobada a mano

La escala del art. 611-1 se cierra tramo a tramo: cada amplitud es un número entero de euros y cada
tipo produce un importe exacto en céntimos, así que la suma de los productos de tramo coincide al
céntimo con la columna del BOE y ningún redondeo puede desviarla.

| Límite | Suma hasta el límite | Columna del BOE |
| --- | --- | --- |
| 12.500,00 | 12.500,00 x 9,50 % = 1.187,50 | 1.187,50 |
| 22.000,00 | 1.187,50 + 9.500,00 x 12,50 % = 1.187,50 + 1.187,50 | 2.375,00 |
| 33.000,00 | 2.375,00 + 11.000,00 x 16,00 % = 2.375,00 + 1.760,00 | 4.135,00 |
| 53.000,00 | 4.135,00 + 20.000,00 x 19,00 % = 4.135,00 + 3.800,00 | 7.935,00 |
| 90.000,00 | 7.935,00 + 37.000,00 x 21,50 % = 7.935,00 + 7.955,00 | 15.890,00 |
| 120.000,00 | 15.890,00 + 30.000,00 x 23,50 % = 15.890,00 + 7.050,00 | 22.940,00 |
| 175.000,00 | 22.940,00 + 55.000,00 x 24,50 % = 22.940,00 + 13.475,00 | 36.415,00 |

Y la del ahorro del art. 76: 6.000,00 x 9,5 % = 570,00; 570,00 + 44.000,00 x 10,5 % = 570,00 +
4.620,00 = 5.190,00; 5.190,00 + 150.000,00 x 11,5 % = 5.190,00 + 17.250,00 = 22.440,00; 22.440,00 +
100.000,00 x 13,5 % = 22.440,00 + 13.500,00 = 35.940,00. Las cinco cuantías de la columna cuadran.

En ambos cuadros el límite pertenece al tramo inferior (ADR 003 §1.2.2): el tramo siguiente arranca en
el límite con exceso cero, que es lo que prueban los puntos `u - 0,01` y `u + 0,01` de cada límite.

## 3. Art. 56.3 — el ajuste del mínimo autonómico

La salida es la diferencia entre el mínimo autonómico y el mínimo estatal antes de la modulación, con
el signo conservado: el precepto dice «incrementados o disminuidos», y ADR 003 §4.1 reserva el recorte
a `$0` para las deducciones en cuota, entre las que no está este dato. El umbral `$0` del backlog se
prueba en sus tres puntos: `$0.01` (A3), `$0.00` (A1 y A2) y `-$0.01` (A4).

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Adjustment_Published_Figures:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Adjustment_Published_Figures:
  # A1. Mínimo publicado por Cataluña frente al estatal: 5.550,00 - 5.550,00 = 0,00,
  # punto u del umbral $0. El art. 611-2 fija 5.550,00 y el art. 57.1 LIRPF la misma
  # cuantía, así que para un contribuyente sin descendientes el ajuste es cero.
  # Cuota de la base general (art. 74.1.2.º): 10.000,00 x 9,50 % = 950,00;
  # 5.550,00 x 9,50 % = 527,25; 950,00 - 527,25 = 422,75. Sin base del ahorro y sin
  # deducciones, el art. 73 deja la cuota íntegra en 422,75 y el art. 77 no la minora.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $422.75
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $422.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Adjustment_With_First_Descendant:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Adjustment_With_First_Descendant:
  # A2. Contribuyente con un descendiente: el mínimo es 5.550,00 + 2.400,00 (art. 58.1,
  # primer descendiente) = 7.950,00 en las dos capas, porque Cataluña no aprueba
  # cuantías propias de descendientes y el ajuste sigue siendo 0,00.
  # Cuota: 10.000,00 x 9,50 % = 950,00 menos 7.950,00 x 9,50 % = 755,25 -> 194,75.
  definition result.regional_personal_and_family_allowance equals $7,950.00
  definition result.state_personal_and_family_allowance equals $7,950.00
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $194.75
  assertion result.regional_net_tax_liability = $194.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Adjustment_Plus_One_Cent:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Adjustment_Plus_One_Cent:
  # A3. Punto u + 0,01 del umbral $0: 5.550,01 - 5.550,00 = 0,01. La cuota no se mueve
  # al céntimo por la décima de céntimo del mínimo: 5.550,01 x 9,50 % = 527,250950 ->
  # 527,25, de modo que la cuota sigue en 950,00 - 527,25 = 422,75.
  definition result.regional_personal_and_family_allowance equals $5,550.01
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.01
  assertion result.regional_general_gross_tax = $422.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Adjustment_Minus_One_Cent:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Adjustment_Minus_One_Cent:
  # A4. Punto u - 0,01 del umbral $0: 5.549,99 - 5.550,00 = -0,01. Es el supuesto
  # «disminuidos» del art. 56.3, que Cataluña no produce en 2026 pero que el precepto
  # contempla: el signo se conserva (ADR 003 §4.1) y recortarlo a $0 falsearía el dato
  # que suma TotalPersonalAndFamilyAllowance en la Oleada 1.
  definition result.regional_personal_and_family_allowance equals $5,549.99
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$0.01
  assertion result.regional_general_gross_tax = $422.75
```

## 4. Art. 73 — cuota íntegra autonómica y límites de la escala del art. 611-1

El art. 73 no introduce ninguna operación propia: suma las cuantías de los arts. 74 y 76 que calcula
`gross_tax_scope`. Los casos de esta sección ponen la base liquidable general en el límite de cada
tramo con el mínimo legal de 5.550,00, de modo que la cuota es la columna del BOE (sección 2) menos la
escala del mínimo del art. 74.1.2.º, 5.550,00 x 9,50 % = 527,25.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Gross_Tax_Zero:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Gross_Tax_Zero:
  # B1. Sonda del elemento neutro: las dos bases y las dos cuantías del mínimo a 0,00.
  # Todos los tramos aportan cero porque ningún exceso es positivo, la minoración del
  # art. 74.1.2.º es cero y la cuota líquida también. Fija el extremo inferior de la
  # cadena; la cuantía legal del mínimo (5.550,00) la usan los demás casos.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_12500:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_12500:
  # B2a. Primer límite: 12.500,00 x 9,50 % = 1.187,50, la columna del BOE. El tramo
  # del 12,50 % arranca aquí con exceso cero: el límite es del tramo inferior
  # (ADR 003 §1.2.2). Cuota: 1.187,50 - 5.550,00 x 9,50 % (527,25) = 660,25.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $12,500.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $660.25
  assertion result.regional_net_tax_liability = $660.25

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_12500_Minus_One_Cent:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_12500_Minus_One_Cent:
  # B2b. Punto u - 0,01 del primer límite: 12.499,99 x 9,50 % = 1.187,49905, que
  # redondea a 1.187,50; la cuota no distingue el céntimo anterior al límite y sigue
  # en 660,25.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $12,499.99
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $660.25

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_12500_Plus_One_Cent:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_12500_Plus_One_Cent:
  # B2c. Punto u + 0,01 del primer límite: el céntimo de exceso entra en el tramo del
  # 12,50 % y aporta 0,01 x 12,50 % = 0,00125 -> 0,00, así que la cuota no se mueve:
  # 1.187,50 + 0,00 - 527,25 = 660,25.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $12,500.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $660.25

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_22000:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_22000:
  # B2d. Segundo límite: 1.187,50 + 9.500,00 x 12,50 % = 1.187,50 + 1.187,50 =
  # 2.375,00, la columna del BOE. Cuota: 2.375,00 - 527,25 = 1.847,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $22,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,847.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_33000:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_33000:
  # B2e. Tercer límite: 2.375,00 + 11.000,00 x 16,00 % = 2.375,00 + 1.760,00 =
  # 4.135,00, la columna del BOE. Cuota: 4.135,00 - 527,25 = 3.607,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $33,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $3,607.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_53000:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_53000:
  # B2f. Cuarto límite: 4.135,00 + 20.000,00 x 19,00 % = 4.135,00 + 3.800,00 =
  # 7.935,00, la columna del BOE. Cuota: 7.935,00 - 527,25 = 7.407,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $53,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $7,407.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_90000:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_90000:
  # B2g. Quinto límite: 7.935,00 + 37.000,00 x 21,50 % = 7.935,00 + 7.955,00 =
  # 15.890,00, la columna del BOE. Cuota: 15.890,00 - 527,25 = 15.362,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $90,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $15,362.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_120000:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_120000:
  # B2h. Sexto límite: 15.890,00 + 30.000,00 x 23,50 % = 15.890,00 + 7.050,00 =
  # 22.940,00, la columna del BOE. Cuota: 22.940,00 - 527,25 = 22.412,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $120,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $22,412.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_175000:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_175000:
  # B2i. Séptimo límite: 22.940,00 + 55.000,00 x 24,50 % = 22.940,00 + 13.475,00 =
  # 36.415,00, la columna del BOE. El último tramo del 25,50 % arranca aquí «en
  # adelante». Cuota: 36.415,00 - 527,25 = 35.887,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $175,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $35,887.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_175000_Plus_One_Cent:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Bracket_Limit_175000_Plus_One_Cent:
  # B2j. Punto u + 0,01 del último límite: 0,01 x 25,50 % = 0,00255 -> 0,00, así que
  # la cuota no se mueve: 36.415,00 + 0,00 - 527,25 = 35.887,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $175,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $35,887.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Top_Bracket_200000:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Top_Bracket_200000:
  # B2k. Último tramo con exceso: 36.415,00 + 25.000,00 x 25,50 % = 36.415,00 +
  # 6.375,00 = 42.790,00. Cuota: 42.790,00 - 527,25 = 42.262,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $200,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $42,262.75
```

## 5. Art. 76 y art. 56.2 — la cuota del ahorro

Sin base liquidable general, el art. 56.2 (párrafo tercero) manda que el mínimo forme parte de la base
liquidable del ahorro; el art. 76.2.º lo minora aplicando la misma escala. Con 5.550,00 de mínimo,
5.550,00 x 9,5 % = 527,25, que es la minoración común de todos los casos de esta sección.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Savings_Limit_6000_Minus_One_Cent:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Savings_Limit_6000_Minus_One_Cent:
  # C1. Punto u - 0,01 del primer límite del ahorro: 5.999,99 x 9,5 % = 569,99905 ->
  # 570,00; 570,00 - 527,25 = 42,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $5,999.99
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Savings_Limit_6000:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Savings_Limit_6000:
  # C2. Punto u del primer límite del ahorro: 6.000,00 x 9,5 % = 570,00, la columna
  # del BOE del art. 76. El tramo del 10,5 % arranca aquí con exceso cero.
  # 570,00 - 527,25 = 42,75, sin base general (art. 56.2, párrafo tercero).
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $42.75
  assertion result.regional_net_tax_liability = $42.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Savings_Limit_6000_Plus_One_Cent:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Savings_Limit_6000_Plus_One_Cent:
  # C3. Punto u + 0,01 del primer límite del ahorro: 0,01 x 10,5 % = 0,00105 -> 0,00,
  # así que la cuota no se mueve: 570,00 + 0,00 - 527,25 = 42,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Savings_Limit_50000:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Savings_Limit_50000:
  # C4. Segundo límite del ahorro: 570,00 + 44.000,00 x 10,5 % = 570,00 + 4.620,00 =
  # 5.190,00, la columna del BOE. Cuota: 5.190,00 - 527,25 = 4.662,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Savings_Limit_200000:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Savings_Limit_200000:
  # C5. Tercer límite del ahorro: 5.190,00 + 150.000,00 x 11,5 % = 5.190,00 +
  # 17.250,00 = 22.440,00, la columna del BOE. Cuota: 22.440,00 - 527,25 = 21.912,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $200,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Savings_Limit_300000:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Savings_Limit_300000:
  # C6. Cuarto límite del ahorro: 22.440,00 + 100.000,00 x 13,5 % = 22.440,00 +
  # 13.500,00 = 35.940,00, la columna del BOE. Cuota: 35.940,00 - 527,25 = 35.412,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $300,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Savings_Top_Bracket_350000:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Savings_Top_Bracket_350000:
  # C7. Último tramo del ahorro, «en adelante» al 15 %: 35.940,00 + 50.000,00 x 15 %
  # = 35.940,00 + 7.500,00 = 43.440,00. Cuota: 43.440,00 - 527,25 = 42.912,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $350,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $42,912.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Minimum_Split_Between_Bases:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Minimum_Split_Between_Bases:
  # C8. Art. 56.2, párrafo segundo: la base general 3.000,00 es menor que el mínimo
  # 7.950,00, así que el mínimo entra en la general por 3.000,00 y en el ahorro «por el
  # resto», 7.950,00 - 3.000,00 = 4.950,00.
  # Cuota general: 3.000,00 x 9,5 % = 285,00 menos 285,00 = 0,00.
  # Cuota del ahorro: 570,00 + 14.000,00 x 10,5 % (1.470,00) = 2.040,00 menos
  # 4.950,00 x 9,5 % = 470,25, es decir 1.569,75.
  # Ajuste: 7.950,00 - 7.950,00 = 0,00. Sin deducciones, la cuota líquida es 1.569,75.
  definition result.regional_personal_and_family_allowance equals $7,950.00
  definition result.state_personal_and_family_allowance equals $7,950.00
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,569.75
  assertion result.regional_net_tax_liability = $1,569.75
```

## 6. Art. 75 — anualidades por alimentos (la entrada y el flag, no el cálculo)

Este `scope` no reimplementa el art. 75: entrega `food_annuities_to_children` y
`children_entitled_to_descendants_allowance` al subscope y publica la cuota que este devuelve. Los
casos fijan las tres condiciones del precepto con la aritmética del art. 75 escrita a mano, para que el
enlace se vea: anualidades positivas, hijos sin derecho al mínimo por descendientes del art. 58 y
anualidades **inferiores** a la base liquidable general.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Food_Annuities_Applies:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Food_Annuities_Applies:
  # D1. Las tres condiciones se cumplen: 6.000,00 de anualidades, hijos sin derecho al
  # mínimo por descendientes y 6.000,00 < 30.000,00 de base general.
  #   escala(6.000,00) = 6.000,00 x 9,50 % = 570,00
  #   escala(24.000,00) = 2.375,00 + 2.000,00 x 16,00 % (320,00) = 2.695,00
  #   suma = 3.265,00
  #   escala(7.530,00) = 7.530,00 x 9,50 % = 715,35, con el mínimo 5.550,00
  #   incrementado en 1.980,00
  #   cuota = 3.265,00 - 715,35 = 2.549,65, que no es negativa.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,549.65
  assertion result.regional_net_tax_liability = $2,549.65

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Food_Annuities_Children_Entitled:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Food_Annuities_Children_Entitled:
  # D2. Los hijos tienen derecho al mínimo por descendientes del art. 58, así que el
  # art. 75 no se aplica y manda el art. 74.1: 30.000,00 x la escala (2.375,00 +
  # 8.000,00 x 16,00 % = 2.375,00 + 1.280,00 = 3.655,00) menos 5.550,00 x 9,50 %
  # (527,25) = 3.127,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $3,127.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Food_Annuities_Equal_To_Base:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Food_Annuities_Equal_To_Base:
  # D3. Frontera de la condición «inferior a la base liquidable general» (ADR 003
  # §1.1): con anualidades de 6.000,00 y base general de 6.000,00 la condición no se
  # cumple, porque el texto no dice «inferior o igual». Manda el art. 74.1:
  # 6.000,00 x 9,50 % = 570,00 menos 527,25 = 42,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $42.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Food_Annuities_Zero:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Food_Annuities_Zero:
  # D4. Anualidades de 0,00 con hijos sin derecho al mínimo: la especialidad exige que
  # se satisfagan anualidades, así que manda el art. 74.1 y la cuota coincide con D2:
  # 3.655,00 - 527,25 = 3.127,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $3,127.75
```

## 7. Art. 77.1.a) — el 50 por ciento de las deducciones del art. 68.2 a 68.5

Cuota de partida de toda la sección: base general 20.000,00 con mínimo 5.550,00, es decir
(1.187,50 + 7.500,00 x 12,50 % = 2.125,00) - 527,25 = 1.597,75. El 50 % se lleva en `money` (la spec
lo declara `internal regional_half_of_article_68_deductions content money`), así que redondea una
sola vez a céntimos alejándose de cero, y el otro 50 % no se resta aquí: lo resta el art. 67.1.b) a la
cuota íntegra estatal.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Half_Of_Article_68:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Half_Of_Article_68:
  # E1. El 50 % no es el 100 %: 1.000,00 x 50 % = 500,00 y
  # 1.597,75 - 500,00 = 1.097,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,597.75
  assertion result.regional_net_tax_liability = $1,097.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Half_Of_One_Cent:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Half_Of_One_Cent:
  # E2. Medio céntimo: 0,01 x 50 % = 0,005, que sube a 0,01 (money redondea
  # alejándose de cero). La cuota queda en 1.597,75 - 0,01 = 1.597,74; arrastrar el
  # medio céntimo en `decimal` daría 1.597,745 -> 1.597,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,597.74

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Half_Of_Three_Cents:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Half_Of_Three_Cents:
  # E3. 0,03 x 50 % = 0,015 -> 0,02 (y no 0,01, que daría el truncamiento). Cuota:
  # 1.597,75 - 0,02 = 1.597,73.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,597.73

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Half_Negative_Total_Clamped:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Half_Negative_Total_Clamped:
  # E4. Importe del art. 68 fuera de dominio: -1.000,00. Su 50 % sería -500,00 y una
  # deducción en cuota no puede ser negativa (ADR 003 §4.1, regla de las deducciones de
  # la Oleada 2), así que se acota a 0,00 y la cuota no sube: queda en 1.597,75. Sin el
  # acotado subiría a 2.097,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,597.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Half_Annulls_Tax:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Half_Annulls_Tax:
  # E5. El 50 % anula la cuota exactamente: 3.195,50 x 50 % = 1.597,75 y
  # 1.597,75 - 1.597,75 = 0,00. La cuota antes del suelo es exactamente cero, así que
  # manda la regla general del art. 77.1 y no la excepción del 77.2.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $3,195.50
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Half_Exceeds_By_One_Cent:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Half_Exceeds_By_One_Cent:
  # E6. Punto u - 0,01 del suelo del art. 77.2 alcanzado por el apartado a):
  # 3.195,52 x 50 % = 1.597,76 y 1.597,75 - 1.597,76 = -0,01 -> 0,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $3,195.52
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00
```

## 8. Art. 77.1.b) — las deducciones autonómicas, sumadas y acotadas por sumando

La lista `regional_deductions` es «el importe de las deducciones establecidas por la Comunidad
Autónoma», cada una ya con sus límites y ya resuelta la incompatibilidad del art. 612-1.3 por quien
llama. Se prueba con la cuota de partida de la sección anterior (1.597,75): la lista vacía, la de un
solo elemento, tres deducciones y las dos formas de un elemento fuera de dominio.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Regional_Deductions_Empty_List:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Regional_Deductions_Empty_List:
  # F1. Lista vacía: la suma es 0,00 y la cuota líquida es la íntegra, 1.597,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,597.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Regional_Deductions_Singleton_List:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Regional_Deductions_Singleton_List:
  # F2. Lista de un solo elemento: 1.000,00; 1.597,75 - 1.000,00 = 597,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,000.00]
  assertion result.regional_net_tax_liability = $597.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Regional_Deductions_Three_Items:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Regional_Deductions_Three_Items:
  # F3. Tres deducciones con el 50 % del art. 68 en la misma cuota:
  # 250,00 + 300,00 + 105,00 = 655,00; 500,00 de la mitad; 1.597,75 - 500,00 -
  # 655,00 = 442,75. La lista vacía y la de un elemento están en F1 y F2.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$250.00; $300.00; $105.00]
  assertion result.regional_net_tax_liability = $442.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Regional_Deduction_Negative_Clamped:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Regional_Deduction_Negative_Clamped:
  # F4. Deducción autonómica fuera de dominio: -250,00. Se acota a 0,00 (ADR 003 §4.1)
  # y la cuota queda en 1.597,75; sin el acotado, restar -250,00 la subiría a 1.847,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00]
  assertion result.regional_net_tax_liability = $1,597.75

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Regional_Deductions_Mixed_Clamped_Per_Item:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Regional_Deductions_Mixed_Clamped_Per_Item:
  # F5. Lista mixta con el acotado por sumando, no por el total: -250,00 aporta 0,00 y
  # 100,00 aporta 100,00, así que se restan 100,00 y la cuota es 1.497,75. Acotar la
  # suma daría 100,00 - 250,00 = -150,00 -> 0,00 y la cuota quedaría en 1.597,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00; $100.00]
  assertion result.regional_net_tax_liability = $1,497.75
```

## 9. Art. 77.2 — el resultado no puede ser negativo

El umbral `$0` del backlog se prueba en los tres puntos sobre la cuota antes del suelo: `-0,01`
(G1), `0,00` (G2) y `0,01` (G3). La cuota de partida es la del ahorro con base 6.000,00 y mínimo
5.550,00, es decir 42,75 (C2), y los tres puntos se alcanzan con una lista de un solo elemento de
42,76, 42,75 y 42,74.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Floor_Minus_One_Cent:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Floor_Minus_One_Cent:
  # G1. Punto u - 0,01: 42,75 - 42,76 = -0,01, que el art. 77.2 recorta a 0,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$42.76]
  assertion result.regional_savings_gross_tax = $42.75
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Floor_Exactly_Zero:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Floor_Exactly_Zero:
  # G2. Punto u: 42,75 - 42,75 = 0,00. «no podrá ser negativo» no se activa porque no
  # hay resultado negativo que corregir; las dos ramas dan el mismo importe.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$42.75]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Floor_Plus_One_Cent:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Floor_Plus_One_Cent:
  # G3. Punto u + 0,01: 42,75 - 42,74 = 0,01, que el suelo no toca.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$42.74]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Floor_Far_Below_Zero:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Floor_Far_Below_Zero:
  # G4. Las dos deducciones juntas exceden la cuota con holgura:
  # 42,75 - 500,00 (50 % de 1.000,00) - 500,00 = -957,25 -> 0,00. El suelo recae
  # sobre el resultado de las dos restas, no sobre cada una.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$500.00]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Floor_Medium_Income:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Floor_Medium_Income:
  # G5. Suelo con cuantías corrientes: base general 15.000,00 y mínimo 5.550,00 dan
  # 1.187,50 + 2.500,00 x 12,50 % = 1.500,00 menos 527,25 = 972,75; con 1.000,00 del
  # art. 68 (500,00) y 600,00 de deducción autonómica la cuota antes del suelo es
  # 972,75 - 500,00 - 600,00 = -127,25 -> 0,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $15,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$600.00]
  assertion result.regional_general_gross_tax = $972.75
  assertion result.regional_net_tax_liability = $0.00
```

## 10. Caso integrado

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT13_Integrated_Settlement:
  output result scope Catalonia_tax_liability.CataloniaTaxLiability

scope Test_Oracle_Catalonia_W2CT13_Integrated_Settlement:
  # H1. Liquidación con las cuatro salidas y las cuantías legales: base general
  # 40.000,00, base del ahorro 10.000,00, mínimo autonómico y estatal 7.950,00
  # (5.550,00 del art. 611-2 más 2.400,00 del primer descendiente), 1.500,00 de
  # deducciones de los apartados 2 a 5 del art. 68 y dos deducciones autonómicas
  # (300,00 del art. 612-2 y 250,00 del art. 612-7, como importes ya resueltos).
  #   ajuste 56.3: 7.950,00 - 7.950,00 = 0,00
  #   cuota general: escala(40.000,00) = 4.135,00 + 7.000,00 x 19,00 % (1.330,00) =
  #     5.465,00; escala(7.950,00) = 755,25; 5.465,00 - 755,25 = 4.709,75
  #   cuota del ahorro: escala(10.000,00) = 570,00 + 4.000,00 x 10,5 % (420,00) =
  #     990,00, sin parte del mínimo en el ahorro porque la base general absorbe el
  #     mínimo entero (art. 56.2, párrafo primero)
  #   art. 73: 4.709,75 + 990,00 = 5.699,75
  #   art. 77.1.a): 1.500,00 x 50 % = 750,00
  #   art. 77.1.b): 300,00 + 250,00 = 550,00
  #   art. 77.1: 5.699,75 - 750,00 - 550,00 = 4.399,75, que no es negativo (77.2)
  definition result.regional_personal_and_family_allowance equals $7,950.00
  definition result.state_personal_and_family_allowance equals $7,950.00
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $1,500.00
  definition result.regional_deductions equals [$300.00; $250.00]
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $4,709.75
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_net_tax_liability = $4,399.75
```

## 11. Índice de casos

| Caso | Precepto | Qué fija |
| :--- | :--- | :--- |
| A1 | 56.3 | Ajuste cero con las cuantías publicadas: 5.550,00 − 5.550,00 |
| A2 | 56.3 / 58.1 | Ajuste cero con un descendiente: 7.950,00 − 7.950,00 |
| A3 | 56.3 | Frontera `u + 0,01`: 5.550,01 − 5.550,00 = 0,01 |
| A4 | 56.3 | Frontera `u − 0,01`, el supuesto «disminuidos»: −0,01, signo conservado |
| B1 | 73 | Sonda del elemento neutro: las dos bases y el mínimo a 0,00 |
| B2a | 73 / 611-1 | Límite 12.500,00 = 1.187,50 (columna del BOE) − 527,25 = 660,25 |
| B2b | 611-1 | Límite − 0,01: la cuota no se mueve |
| B2c | 611-1 | Límite + 0,01: 0,01 × 12,50 % = 0,00, la cuota no se mueve |
| B2d | 611-1 | Límite 22.000,00 = 2.375,00 − 527,25 = 1.847,75 |
| B2e | 611-1 | Límite 33.000,00 = 4.135,00 − 527,25 = 3.607,75 |
| B2f | 611-1 | Límite 53.000,00 = 7.935,00 − 527,25 = 7.407,75 |
| B2g | 611-1 | Límite 90.000,00 = 15.890,00 − 527,25 = 15.362,75 |
| B2h | 611-1 | Límite 120.000,00 = 22.940,00 − 527,25 = 22.412,75 |
| B2i | 611-1 | Límite 175.000,00 = 36.415,00 − 527,25 = 35.887,75 |
| B2j | 611-1 | Último límite + 0,01: 0,01 × 25,50 % = 0,00, la cuota no se mueve |
| B2k | 611-1 | Tramo «en adelante»: 42.790,00 − 527,25 = 42.262,75 |
| C1 | 76 / 56.2 | Ahorro 5.999,99: 570,00 − 527,25 = 42,75 |
| C2 | 76 / 56.2 | Ahorro 6.000,00 = 570,00 (columna) − 527,25 = 42,75 |
| C3 | 76 | Ahorro 6.000,01: 0,01 × 10,5 % = 0,00, la cuota no se mueve |
| C4 | 76 | Ahorro 50.000,00 = 5.190,00 − 527,25 = 4.662,75 |
| C5 | 76 | Ahorro 200.000,00 = 22.440,00 − 527,25 = 21.912,75 |
| C6 | 76 | Ahorro 300.000,00 = 35.940,00 − 527,25 = 35.412,75 |
| C7 | 76 | Tramo «en adelante» del ahorro: 43.440,00 − 527,25 = 42.912,75 |
| C8 | 56.2 | Mínimo que desborda al ahorro: 3.000,00 + 4.950,00, cuota 1.569,75 |
| D1 | 75 | Anualidades: 3.265,00 − 715,35 = 2.549,65 |
| D2 | 75 / 58 | Hijos con derecho al mínimo: manda el art. 74.1, 3.127,75 |
| D3 | 75 | Anualidades iguales a la base: no se aplica la especialidad, 42,75 |
| D4 | 75 | Anualidades de 0,00: manda el art. 74.1, 3.127,75 |
| E1 | 77.1.a) | El 50 % no es el 100 %: 1.000,00 → 500,00 |
| E2 | 77.1.a) | Medio céntimo: 0,01 → 0,005 → 0,01 |
| E3 | 77.1.a) | Medio céntimo al alza: 0,03 → 0,015 → 0,02 |
| E4 | 77.1.a) | Importe negativo acotado: la cuota no sube |
| E5 | 77.1.a) | El 50 % anula la cuota exactamente: 3.195,50 → 1.597,75 |
| E6 | 77.1.a) / 77.2 | La mitad excede en un céntimo: −0,01 → 0,00 |
| F1 | 77.1.b) | Lista vacía: la cuota es la íntegra |
| F2 | 77.1.b) | Lista de un elemento: 1.597,75 − 1.000,00 = 597,75 |
| F3 | 77.1.b) | Tres deducciones y el 50 % del art. 68: 442,75 |
| F4 | 77.1.b) | Deducción negativa acotada: la cuota no sube |
| F5 | 77.1.b) | Acotado por sumando en una lista mixta: 1.497,75 |
| G1 | 77.2 | Cuota antes del suelo −0,01 → 0,00 |
| G2 | 77.2 | Cuota antes del suelo 0,00 → 0,00 |
| G3 | 77.2 | Cuota antes del suelo 0,01 → 0,01 |
| G4 | 77.2 | Deducciones que exceden la cuota con holgura: −957,25 → 0,00 |
| G5 | 77.2 | Suelo con cuantías corrientes: −127,25 → 0,00 |
| H1 | 56.3, 73, 77 | Liquidación integrada con las cuatro salidas: 4.399,75 |
