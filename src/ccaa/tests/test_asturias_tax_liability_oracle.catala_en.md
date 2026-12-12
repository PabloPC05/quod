> Using Asturias_tax_liability

# Tests (Oracle) — W2-AS-20 Cierre de la comunidad: cuota íntegra y cuota líquida autonómicas (LIRPF 73 y 77) con el ajuste del mínimo del art. 56.3

Oracle ciego del ticket `W2-AS-20` (arts. 56.3, 73 y 77 LIRPF, con la escala del art. 2 del Decreto
Legislativo 2/2014 de Asturias como cuota íntegra que llega del subscope). Los valores esperados de
este fichero están deducidos a mano del texto fijado, con la aritmética escrita junto a cada caso, y
**no** proceden de ninguna ejecución del módulo ni de su test (`AGENTS.md` §5.2). Si un caso falla, el
hallazgo es que el módulo o la spec están mal y se escala con el cierre JSON: el caso no se ajusta.

Texto fijado: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (BOE-A-2015-945, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`) para la escala del art. 2 y el mínimo del art. 2 bis, y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.2, 56.3, 57 a
60, 73, 75, 76 y 77 LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/asturias.json`, con huella
`6cec928d31003dcf4a94f49abe737e16e64cf9d94ec8e6ef9a2e961d434a212c`: un `scope` `AsturiasTaxLiability`
con cuatro salidas de tipo `money` —`regional_allowance_adjustment`, `regional_general_gross_tax`,
`regional_savings_gross_tax` y `regional_net_tax_liability`— y tres `internal`.

`gross_tax_scope` es un subscope `Asturias_scale.AsturiasGrossTax` cuyas entradas tienen el mismo
nombre que las cinco homónimas de este `scope` (`general_taxable_base`, `savings_taxable_base`,
`regional_personal_and_family_allowance`, `food_annuities_to_children` y
`children_entitled_to_descendants_allowance`). Los casos definen **solo** las entradas de
`AsturiasTaxLiability`: que las cinco lleguen al subscope es contrato del módulo, y un caso que las
definiera dos veces no probaría nada sobre ese enlace.

## 1. Texto fijado

Art. 56.2 LIRPF, el reparto del mínimo entre las dos bases:

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

Art. 56.3 LIRPF, la modulación autonómica del mínimo:

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

Art. 73 LIRPF, la cuota íntegra autonómica:

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

Art. 75 LIRPF, anualidades por alimentos a favor de los hijos:

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

Art. 76 LIRPF, tipo de gravamen del ahorro; escala del ahorro:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

Art. 77 LIRPF, la cuota líquida autonómica:

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

Art. 2 del Decreto Legislativo 2/2014 de Asturias, la escala autonómica (texto fijado en el ADR 007 §5,
`sources/ccaa/2026/asturias/BOE-A-2015-945.md:172-187`):

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| – | 0,00 | 12 450,00 | 9,00 |
| 12 450,00 | 1 120,50 | 5 257,20 | 12,00 |
| 17 707,20 | 1 751,36 | 15 300,00 | 14,00 |
| 33 007,20 | 3 893,36 | 20 400,00 | 19,20 |
| 53 407,20 | 7 810,16 | 16 592,80 | 21,50 |
| 70 000,00 | 11 377,62 | 20 000,00 | 22,50 |
| 90 000,00 | 15 877,62 | 85 000,00 | 25,00 |
| 175 000,00 | 37 127,62 | En adelante | 26,00 |

Art. 2 bis del Decreto Legislativo 2/2014 de Asturias, el mínimo del contribuyente:

1\. El mínimo del contribuyente será, con carácter general, de 6.105 euros anuales.

2\. Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.265 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.540 euros anuales.

Los importes autonómicos del art. 2 bis a 2 quinquies frente a los estatales de los arts. 57 a 60, que
son las dos entradas del art. 56.3 (los estatales no se reconquistan aquí: llegan ya sumados desde
`Minimo_personal.TotalPersonalAndFamilyAllowance`, W1-11):

| Mínimo | Asturias (arts. 2 bis a 2 quinquies) | Estatal (arts. 57 a 60) |
| :--- | ---: | ---: |
| Contribuyente | 6.105,00 | 5.550,00 |
| Contribuyente mayor de 65 años | +1.265,00 | +1.150,00 |
| Contribuyente mayor de 75 años | +1.540,00 | +1.400,00 |
| Descendiente 1.º | 2.640,00 | 2.400,00 |
| Descendiente 2.º | 2.970,00 | 2.700,00 |
| Descendiente menor de 3 años | +3.080,00 | +2.800,00 |
| Ascendiente | 1.265,00 | 1.150,00 |
| Ascendiente mayor de 75 años | +1.540,00 | +1.400,00 |

## 2. Convenciones que fijan los valores esperados

1. **Ajuste del art. 56.3 = resta de dos importes legales.** «incrementados o disminuidos … en los
   importes … aprobados por la Comunidad Autónoma»: la magnitud es la diferencia entre el mínimo
   autonómico y el estatal, sin valor absoluto ni recorte. Asturias la produce positiva en 2026
   (6.105,00 > 5.550,00), y el signo negativo es un caso fuera de dominio que se conserva
   (ADR 003 §4.1: fuera de las deducciones en cuota el signo se ve).
2. **El ajuste no entra en la cuota líquida.** El mínimo autonómico modula la escala dentro de
   `gross_tax_scope` (art. 74.1.2.º, ticket `W2-AS-01`); `regional_allowance_adjustment` es una
   salida informativa para `Minimo_personal.TotalPersonalAndFamilyAllowance`. Los casos del §3 tienen
   bases a `$0` para aislar la resta sin fabricar una cuota.
3. **La cuota de la escala es la suma de los productos ya redondeados, no la columna «cuota
   íntegra».** ADR 007 §5 decide para toda la oleada que manda el cálculo por tramos de
   `Fiscal_math.ProgressiveScale` y no la cuota acumulada publicada: cada tramo redondea su producto
   a céntimos alejándose de cero (`src/core/fiscal_types.catala_en.md` §4) y la cuota es la suma de
   esos importes. Consecuencia que los casos del §4 fijan: en `$70,000.00` la escala da `$11,377.61`
   frente a los 11.377,62 del BOE, en `$90,000.00` `$15,877.61` frente a 15.877,62 y en
   `$175,000.00` `$37,127.61` frente a 37.127,62, mientras que en `$53,407.20` coincide con el BOE
   (`$7,810.16`), que es lo que prueba que la divergencia es de redondeo y no de escala.
4. **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2.2): en el límite `u` el
   exceso del tramo siguiente es cero y la cuota es la del tramo cerrado.
5. **El mínimo se reparte entre las bases como manda el art. 56.2**, y cada cuota resta la escala
   aplicada a la parte del mínimo que le corresponde (art. 74.1.2.º para la general y art. 76 para la
   del ahorro). Con el mínimo cubierto por la base general la cuota general es
   `escala(base) − escala(mínimo)`; con el mínimo mayor que la base general, la general resta la
   escala de la base entera (y da `$0`) y el ahorro resta la escala del resto del mínimo.
6. **El 50 % del art. 77.1.a) se arrastra en `decimal`.** La spec congelada tipa
   `internal regional_half_of_article_68_deductions content decimal` y
   `internal regional_net_tax_liability_before_floor content decimal`, de modo que la cadena del
   art. 77.1 no redondea y hay **una sola** conversión a `money` al final (ADR 003 §3.d.1). Los casos
   `C2` y `C3` discriminan esta spec de la de Galicia y Madrid, que llevan el 50 % en `money`: un
   medio céntimo arrastrado en `decimal` desaparece en la conversión final, y redondeado a `money`
   antes de restar movería la cuota un céntimo.
7. **Acotado en `$0` por sumando.** ADR 003 §4.1: toda deducción en cuota es una minoración y su
   importe nunca es negativo. El acotado se aplica a cada elemento de `regional_deductions` y al
   50 % de `article_68_2_to_68_5_deductions`, no a `regional_allowance_adjustment`, que no es una
   deducción (§2.1).
8. **Suelo del art. 77.2.** «no podrá ser negativo» es una regla con supuesto de hecho propio, no una
   condición negativa de la regla general: se modela con `label` y `exception` (`AGENTS.md` §1.2). La
   frontera del umbral `$0` se prueba en `-$0.01`, `$0.00` y `$0.01` de cuota antes del suelo (§7).
9. **El 50 % no se duplica con el estatal.** El art. 67.1.b) resta el otro 50 % del mismo importe
   total a la cuota íntegra estatal (`State_deductions`, W1-16). Aquí solo se resta la mitad: el caso
   `C1` cae de `$7,810.16` a `$7,310.16` con `$1,000.00` de deducciones del art. 68, no a `$6,810.16`.

## 3. Art. 56.3 — ajuste del mínimo

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Adjustment_Single_Taxpayer:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Adjustment_Single_Taxpayer:
  # A1. Contribuyente menor de 65 años, sin descendientes ni ascendientes.
  # Art. 2 bis.1: 6.105,00. Art. 57.1: 5.550,00. 6.105,00 - 5.550,00 = 555,00.
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $555.00
  # Sin bases no hay escala que aplicar: las dos cuotas son $0.00 (art. 73).
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Adjustment_Complete_Minimum:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Adjustment_Complete_Minimum:
  # A2. Contribuyente de 68 años (art. 2 bis.2: 6.105,00 + 1.265,00), descendiente
  # 1.º de 2 años (art. 2 ter.1: 2.640,00 + 3.080,00 del art. 2 ter.2) y ascendiente
  # de 78 años (art. 2 quater: 1.265,00 + 1.540,00).
  #   autonómico: 7.370,00 + 5.720,00 + 2.805,00 = 15.895,00
  #   estatal:    6.700,00 + 5.200,00 + 2.550,00 = 14.450,00
  # El ajuste se mide entre las dos sumas: 15.895,00 - 14.450,00 = 1.445,00.
  definition result.regional_personal_and_family_allowance equals $15,895.00
  definition result.state_personal_and_family_allowance equals $14,450.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $1,445.00

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Adjustment_Zero:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Adjustment_Zero:
  # A3. Mínimos iguales: 5.550,00 - 5.550,00 = 0,00. Punto u del umbral $0 del
  # ajuste: sin modulación, que es el supuesto en el que la cuota íntegra autonómica
  # se calcula con la escala estatal sin corregir.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Adjustment_Negative_Out_Of_Domain:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Adjustment_Negative_Out_Of_Domain:
  # A4. Mínimo autonómico menor que el estatal, que Asturias no produce en 2026 pero
  # que el art. 56.3 contempla («disminuidos»): 5.550,00 - 6.105,00 = -555,00. El
  # signo se conserva (ADR 003 §4.1): recortarlo a $0 falsearía el dato que suma
  # TotalPersonalAndFamilyAllowance.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $6,105.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$555.00

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Adjustment_Plus_One_Cent:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Adjustment_Plus_One_Cent:
  # A5. Punto u + 0,01 del umbral: 6.105,01 - 6.105,00 = 0,01.
  definition result.regional_personal_and_family_allowance equals $6,105.01
  definition result.state_personal_and_family_allowance equals $6,105.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.01

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Adjustment_Minus_One_Cent:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Adjustment_Minus_One_Cent:
  # A6. Punto u - 0,01 del umbral: 6.104,99 - 6.105,00 = -0,01.
  definition result.regional_personal_and_family_allowance equals $6,104.99
  definition result.state_personal_and_family_allowance equals $6,105.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$0.01
```

## 4. Art. 73 — cuota íntegra autonómica

El art. 73 no introduce ninguna operación propia: suma las cuantías de los arts. 74 y 76 que calcula
`gross_tax_scope`. Estos casos fijan que las dos cuotas llegan a las salidas con el importe que resulta
de la escala del art. 2 y de la del art. 76. Salvo en `B1`, `B20`, `B21` y `B22`, el mínimo autonómico
va a `$0` para aislar la escala: es un valor de laboratorio, y el mínimo real (6.105,00) ya está
probado en `A1`, `B1`, `B20`, `B21` y `F1`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Gross_Tax_General_And_Savings:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Gross_Tax_General_And_Savings:
  # B1. Base general 40.000,00 con el mínimo autonómico real 6.105,00, y base del
  # ahorro 10.000,00 que se grava sin mínimo porque éste cabe entero en la general
  # (art. 56.2, párrafo primero: 6.105,00 < 40.000,00).
  # Art. 2, escala de 40.000,00:
  #   12.450,00 x 9 % = 1.120,50
  #    5.257,20 x 12 % = 630,864 -> 630,86
  #   15.300,00 x 14 % = 2.142,00
  #    6.992,80 x 19,20 % = 1.342,6176 -> 1.342,62
  #   suma 5.235,98
  # Art. 74.1.2.º, escala de 6.105,00: 6.105,00 x 9 % = 549,45.
  #   5.235,98 - 549,45 = 4.686,53.
  # Art. 76, escala de 10.000,00: 6.000,00 x 9,5 % = 570,00 y
  #   4.000,00 x 10,5 % = 420,00; suma 990,00.
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $4,686.53
  assertion result.regional_savings_gross_tax = $990.00
  # Art. 77.1 sin deducciones: la cuota líquida es la íntegra del art. 73,
  # 4.686,53 + 990,00 = 5.676,53.
  assertion result.regional_net_tax_liability = $5,676.53

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_12450_Minus_One_Cent:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_12450_Minus_One_Cent:
  # B2. Punto u - 0,01 del primer límite: 12.449,99 x 9 % = 1.120,4991 ->
  # 1.120,50. La cuota no distingue el céntimo anterior al límite: la escala es una
  # función escalonada del céntimo (fiscal_math.catala_en.md §4.2).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,449.99
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,120.50

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_12450:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_12450:
  # B3. Límite del primer tramo: 12.450,00 x 9 % = 1.120,50, que es la columna
  # «Cuota íntegra» del BOE. El límite pertenece al tramo inferior: el tramo del
  # 12 % arranca en 12.450,00 con exceso cero (ADR 003 §1.2.2).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,120.50

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_12450_Plus_One_Cent:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_12450_Plus_One_Cent:
  # B4. Punto u + 0,01 del primer límite: el céntimo de exceso al 12 % aporta
  # 0,01 x 12 % = 0,0012 -> 0,00, así que la cuota sigue en 1.120,50.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,120.50

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_17707_20_Minus_One_Cent:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_17707_20_Minus_One_Cent:
  # B5. Punto u - 0,01 del segundo límite: 1.120,50 + 5.257,19 x 12 %
  # (630,8628 -> 630,86) = 1.751,36.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $17,707.19
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,751.36

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_17707_20:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_17707_20:
  # B6. Límite del segundo tramo: 1.120,50 + 5.257,20 x 12 % (630,864 -> 630,86) =
  # 1.751,36, la columna del BOE. El producto exacto es una fracción de céntimo y
  # se redondea por tramo (ADR 007 §5), no al final.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $17,707.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,751.36

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_17707_20_Plus_One_Cent:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_17707_20_Plus_One_Cent:
  # B7. Punto u + 0,01 del segundo límite: el céntimo de exceso ya no cae en el tramo
  # del 12 % (su amplitud es 5.257,20 y el tramo cierra en 17.707,20), sino en el del
  # 14 %, donde 0,01 x 14 % = 0,0014 -> 0,00. La cuota no se mueve: el tramo del 12 %
  # aporta su amplitud entera (630,864 -> 630,86) y la cuota sigue en
  # 1.120,50 + 630,86 = 1.751,36. Prueba que la amplitud recorta el tramo y que un
  # incremento por debajo del céntimo desaparece (fiscal_math §4.2).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $17,707.21
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,751.36

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_33007_20:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_33007_20:
  # B8. Límite del tercer tramo: 1.751,36 + 15.300,00 x 14 % (2.142,00) = 3.893,36,
  # la columna del BOE.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $33,007.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $3,893.36

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_53407_20:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_53407_20:
  # B9. Límite del cuarto tramo: 3.893,36 + 20.400,00 x 19,20 % (3.916,80) =
  # 7.810,16, la columna del BOE. Es el caso de control del ADR 007 §5 que fija que
  # la divergencia de un céntimo es de redondeo y no de escala: aquí el modelo y el
  # BOE coinciden.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $7,810.16

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_70000_Minus_One_Cent:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_70000_Minus_One_Cent:
  # B10. Punto u - 0,01 del quinto límite: 7.810,16 + 16.592,79 x 21,50 %
  # (3.567,44985 -> 3.567,45) = 11.377,61.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $69,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $11,377.61

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_70000:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_70000:
  # B11. Límite del quinto tramo y caso de control numérico obligatorio del ADR 007
  # §5: 1.120,50 + 630,86 + 2.142,00 + 3.916,80 + 3.567,45 = 11.377,61, frente a los
  # 11.377,62 de la columna del BOE. La divergencia de un céntimo se debe a que
  # 5.257,20 x 12 % = 630,864 y 16.592,80 x 21,50 % = 3.567,452 se redondean por
  # tramo; el acumulado exacto 11.377,616 sí daría 11.377,62, y por eso el caso no se
  # puede deducir de la columna publicada.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $11,377.61

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_70000_Plus_One_Cent:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_70000_Plus_One_Cent:
  # B12. Punto u + 0,01 del quinto límite: 7.810,16 + 16.592,81 x 21,50 %
  # (3.567,45415 -> 3.567,45) = 11.377,61, más el céntimo de exceso al 22,50 %
  # (0,01 x 22,50 % = 0,00225 -> 0,00) = 11.377,61. La cuota no se mueve en el límite.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $70,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $11,377.61

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_90000:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_90000:
  # B13. Límite del sexto tramo: 11.377,61 + 20.000,00 x 22,50 % (4.500,00) =
  # 15.877,61, frente a los 15.877,62 de la columna del BOE: el céntimo que se perdió
  # en el quinto tramo se arrastra (ADR 007 §5).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $90,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $15,877.61

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_175000:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Bracket_Limit_175000:
  # B14. Último límite publicado: 15.877,61 + 85.000,00 x 25 % (21.250,00) =
  # 37.127,61, frente a los 37.127,62 del BOE. A partir de aquí el tramo final grava
  # «en adelante» al 26 %.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $175,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $37,127.61

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Base_20000_Rounding_Diverges:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Base_20000_Rounding_Diverges:
  # B15. La divergencia no vive solo en los límites publicados: con 20.000,00 los
  # tramos dan 1.120,50 + 630,86 + (2.292,80 x 14 % = 320,992 -> 320,99) = 2.072,35,
  # mientras que el acumulado exacto de la tabla sería 2.072,36 (ADR 007 §5).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,072.35

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Savings_Limit_6000:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Savings_Limit_6000:
  # B16. Límite del primer tramo del ahorro (art. 76.1.º): 6.000,00 x 9,5 % =
  # 570,00, la columna del BOE. La base general a $0 hace que el mínimo ($0) no
  # tenga nada que restar en el ahorro.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Savings_Limit_6000_Plus_One_Cent:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Savings_Limit_6000_Plus_One_Cent:
  # B17. Punto u + 0,01 del primer tramo del ahorro: 6.000,01 x 9,5 % = 570,00095 ->
  # 570,00. El céntimo de exceso no mueve la cuota.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Savings_Limit_50000:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Savings_Limit_50000:
  # B18. Límite del segundo tramo del ahorro: 570,00 + 44.000,00 x 10,5 %
  # (4.620,00) = 5.190,00, la columna del BOE.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Savings_Limit_300000:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Savings_Limit_300000:
  # B19. Límite del cuarto tramo del ahorro: 570,00 + 4.620,00 + 17.250,00
  # (150.000,00 x 11,5 %) + 13.500,00 (100.000,00 x 13,5 %) = 35.940,00, la columna
  # del BOE. Desde aquí el ahorro va al 15 % «en adelante».
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $300,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Minimum_Exceeds_General_Base:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Minimum_Exceeds_General_Base:
  # B20. Art. 56.2, párrafo segundo: base general 2.000,00 menor que el mínimo
  # 6.105,00, de modo que el mínimo forma parte de la general por 2.000,00 y del
  # ahorro por el resto, 4.105,00.
  #   general: 2.000,00 x 9 % (180,00) menos la misma escala, 180,00 -> 0,00.
  #   ahorro: 10.000,00 -> 990,00; menos 4.105,00 x 9,5 % = 389,975 -> 389,98;
  #           990,00 - 389,98 = 600,02.
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $600.02

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_No_General_Base:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_No_General_Base:
  # B21. Art. 56.2, párrafo tercero: sin base liquidable general, el mínimo entero
  # forma parte de la base liquidable del ahorro.
  #   ahorro 10.000,00: 6.000,00 x 9,5 % = 570,00 y 4.000,00 x 10,5 % = 420,00 -> 990,00.
  #   mínimo en el ahorro 6.105,00: 6.000,00 x 9,5 % = 570,00 y 105,00 x 10,5 % =
  #   11,025 -> 11,03 -> 581,03.
  #   990,00 - 581,03 = 408,97.
  # El mínimo atraviesa el límite de 6.000,00 de la escala del ahorro: aplicarle el
  # 9,5 % a los 6.105,00 enteros daría 579,98 y una cuota de 410,02, que es la lectura
  # que el art. 76 (escala por tramos) no sostiene.
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $408.97

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Food_Annuities_Art_75:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Food_Annuities_Art_75:
  # B22. Art. 75 LIRPF: anualidades de 5.000,00 con hijos sin derecho al mínimo por
  # descendientes y con anualidades (5.000,00) inferiores a la base general
  # (30.000,00). La escala del art. 2 va por separado a las anualidades y al resto:
  #   anualidades: 5.000,00 x 9 % = 450,00
  #   resto: 25.000,00 -> 1.120,50 + 630,86 + (7.292,80 x 14 % = 1.020,992 ->
  #          1.020,99) = 2.772,35
  #   total: 450,00 + 2.772,35 = 3.222,35
  # Y se minora en la escala del mínimo incrementado en 1.980,00:
  #   6.105,00 + 1.980,00 = 8.085,00 x 9 % = 727,65
  #   3.222,35 - 727,65 = 2.494,70
  # Ahorro 20.000,00: 570,00 + 14.000,00 x 10,5 % = 2.040,00, sin parte del mínimo
  # que restar (el mínimo autonómico cabe entero en la general).
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,494.70
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_net_tax_liability = $4,534.70

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Food_Annuities_Not_Applicable:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Food_Annuities_Not_Applicable:
  # B23. Los mismos importes que B22 pero con los hijos con derecho al mínimo por
  # descendientes: el art. 75 no se aplica, de modo que la escala va de una vez sobre
  # la base general y se resta la del mínimo sin el incremento de 1.980,00.
  #   30.000,00 -> 1.120,50 + 630,86 + (12.292,80 x 14 % = 1.720,992 -> 1.720,99) =
  #     3.472,35; menos 6.105,00 x 9 % = 549,45 -> 2.922,90.
  #   ahorro 20.000,00 -> 2.040,00.
  # El caso discrimina la condición del art. 75: aplicarla con derecho al mínimo por
  # descendientes daría 2.494,70, que es el valor de B22.
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,922.90
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_net_tax_liability = $4,962.90
```

## 5. Art. 77.1.a) — el 50 % de las deducciones del art. 68.2 a 68.5

Los casos de esta sección aíslan el 50 % sobre una cuota íntegra conocida: base general
`$53,407.20` con mínimo autonómico `$0`, de forma que `regional_general_gross_tax` es la columna
«Cuota íntegra» del art. 2, `$7,810.16` (caso B9). El mínimo a `$0` es un valor de laboratorio para
aislar la resta.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Half_Of_Article_68_Deductions:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Half_Of_Article_68_Deductions:
  # C1. «El 50 por ciento del importe total»: 1.000,00 x 50 % = 500,00.
  #   7.810,16 - 500,00 = 7.310,16. Restar el 100 % (duplicar el 50 % del art. 67.1.b
  # estatal) daría 6.810,16; no restar nada, 7.810,16: el caso fija el 50 %.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $7,310.16

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Half_Cent_Of_One_Cent:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Half_Cent_Of_One_Cent:
  # C2. Medio céntimo: 0,01 x 50 % = 0,005. La spec congelada lleva
  # `regional_half_of_article_68_deductions` y `regional_net_tax_liability_before_floor`
  # en `decimal`, de modo que la cadena no redondea y hay una sola conversión a
  # `money` al final: 7.810,16 - 0,005 = 7.810,155 -> 7.810,16.
  # Redondear el 50 % a `money` antes de restar (spec de Galicia y Madrid) daría
  # 7.810,15: el caso discrimina las dos specs.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $7,810.16

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Half_Cent_Of_Three_Cents:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Half_Cent_Of_Three_Cents:
  # C3. Otro medio céntimo, con el empate al alza: 0,03 x 50 % = 0,015.
  #   7.810,16 - 0,015 = 7.810,145 -> 7.810,15 (redondeo alejándose de cero).
  # Truncar a céntimos daría 7.810,14 y redondear el 50 % a `money` (0,02) daría
  # también 7.810,14: el caso fija el redondeo único al final.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $7,810.15

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Negative_Article_68_Clamped:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Negative_Article_68_Clamped:
  # C4. Importe del art. 68 fuera de dominio: -1.000,00. El 50 % sería -500,00 y la
  # deducción en cuota no puede ser negativa (ADR 003 §4.1), así que se acota a 0,00
  # y la cuota queda en 7.810,16; sin el acotado subiría a 8.310,16.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $7,810.16

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Half_Cancels_The_Tax:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Half_Cancels_The_Tax:
  # C5. El 50 % que anula exactamente la cuota: 15.620,32 x 50 % = 7.810,16 y
  #   7.810,16 - 7.810,16 = 0,00. La cuota antes del suelo es exactamente cero, de
  #   modo que manda la regla general del art. 77.1 y no la excepción del 77.2.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $15,620.32
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00
```

## 6. Art. 77.1.b) — deducciones autonómicas como lista

El art. 77.1.b) resta «el importe de las deducciones establecidas por la Comunidad Autónoma». La lista
llega con cada deducción ya cuantificada y con las incompatibilidades de los arts. 14 bis.7, 14
duodecies.5, 14 septies.4 y 14 octies.5 resueltas por el llamador, así que aquí solo se suma y se
resta. El acotado en `$0` es por sumando: cada elemento es una deducción, y una deducción negativa no
puede aumentar la cuota ni anular la de otro concepto (ADR 003 §4.1).

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Empty_Deductions_List:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Empty_Deductions_List:
  # D1. Lista vacía: el contribuyente no aplica ninguna deducción autonómica. La suma
  # es 0,00 y la cuota líquida queda en la íntegra, 7.810,16. Extremo inferior del
  # recorrido de la lista (clase empty_and_singleton_list).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $7,810.16

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Singleton_Deductions_List:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Singleton_Deductions_List:
  # D2. Lista de un solo elemento: los 1.000,00 de la deducción por familia numerosa
  # de categoría general del art. 11.1.a. 7.810,16 - 1.000,00 = 6.810,16. Extremo
  # inferior del recorrido de un solo elemento (clase empty_and_singleton_list).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,000.00]
  assertion result.regional_net_tax_liability = $6,810.16

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Several_Deductions_And_Half:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Several_Deductions_And_Half:
  # D3. Tres deducciones autonómicas y una estatal en la misma cuota:
  #   1.000,00 (art. 11.1.a) + 700,00 + 300,00 = 2.000,00; y 100,00 x 50 % = 50,00
  #   del art. 68. 7.810,16 - 50,00 - 2.000,00 = 5.760,16. La suma de la lista es
  #   exacta y el orden de las dos restas no altera el resultado.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $100.00
  definition result.regional_deductions equals [$1,000.00; $700.00; $300.00]
  assertion result.regional_net_tax_liability = $5,760.16

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Negative_Deduction_Clamped:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Negative_Deduction_Clamped:
  # D4. Deducción autonómica fuera de dominio: -250,00. El importe se acota a 0,00
  # (ADR 003 §4.1) y la cuota queda en 7.810,16; sin el acotado la resta de -250,00
  # la subiría a 8.060,16.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00]
  assertion result.regional_net_tax_liability = $7,810.16

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Mixed_Deductions_Clamped_Per_Item:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Mixed_Deductions_Clamped_Per_Item:
  # D5. Lista mixta, con el acotado por sumando y no por el total: -250,00 aporta
  # 0,00 y 100,00 aporta 100,00, así que se restan 100,00 y la cuota es 7.710,16.
  # Acotar la suma en lugar de cada sumando daría 100,00 - 250,00 = -150,00 -> 0,00
  # y la cuota quedaría en 7.810,16: el caso fija la lectura por sumando.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00; $100.00]
  assertion result.regional_net_tax_liability = $7,710.16
```

## 7. Art. 77.2 — el resultado no puede ser negativo

La frontera del umbral `$0` se prueba en los tres puntos: `u - 0,01` (cuota antes del suelo `-0,01`),
`u` (`0,00`) y `u + 0,01` (`0,01`). La cuota antes del suelo es `$7,810.16` menos las deducciones, así
que los tres puntos se alcanzan con una lista de un solo elemento de `$7,810.17`, `$7,810.16` y
`$7,810.15`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Floor_Minus_One_Cent:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Floor_Minus_One_Cent:
  # E1. Punto u - 0,01: 7.810,16 - 7.810,17 = -0,01, que el art. 77.2 recorta a 0,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$7,810.17]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Floor_Exactly_Zero:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Floor_Exactly_Zero:
  # E2. Punto u: 7.810,16 - 7.810,16 = 0,00. «no podrá ser negativo» no se activa
  # porque no hay resultado negativo que corregir; el valor es el mismo por las dos
  # ramas, que es lo que comprueba el caso.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$7,810.16]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Floor_Plus_One_Cent:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Floor_Plus_One_Cent:
  # E3. Punto u + 0,01: 7.810,16 - 7.810,15 = 0,01, que el suelo no toca. Es la
  # prueba de que el art. 77.2 no recorta a cero una cuota positiva.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$7,810.15]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Floor_Far_Below_Zero:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Floor_Far_Below_Zero:
  # E4. Las dos deducciones del apartado 1 juntas exceden la cuota con holgura:
  #   7.810,16 - 500,00 (50 % de 1.000,00) - 10.000,00 = -2.689,84 -> 0,00. El suelo
  #   se aplica al resultado de las dos restas, no a cada una.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$10,000.00]
  assertion result.regional_net_tax_liability = $0.00
```

## 8. Caso integrado

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS20_Integrated_Settlement:
  output result scope Asturias_tax_liability.AsturiasTaxLiability

scope Test_Oracle_Asturias_W2AS20_Integrated_Settlement:
  # F1. Liquidación completa con las cuatro salidas: base general 40.000,00, base del
  # ahorro 10.000,00, mínimo autonómico 6.105,00 y estatal 5.550,00, 1.000,00 de
  # deducciones de los apartados 2 a 5 del art. 68 y dos deducciones autonómicas
  # (1.000,00 del art. 11.1.a y 700,00 de otro concepto).
  #   ajuste 56.3: 6.105,00 - 5.550,00 = 555,00
  #   cuota íntegra general: 5.235,98 - 549,45 = 4.686,53 (B1)
  #   cuota íntegra del ahorro: 990,00 (B1)
  #   art. 73: 4.686,53 + 990,00 = 5.676,53
  #   art. 77.1.a): 1.000,00 x 50 % = 500,00
  #   art. 77.1.b): 1.000,00 + 700,00 = 1.700,00
  #   art. 77.1: 5.676,53 - 500,00 - 1.700,00 = 3.476,53, que no es negativo (77.2).
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$1,000.00; $700.00]
  assertion result.regional_allowance_adjustment = $555.00
  assertion result.regional_general_gross_tax = $4,686.53
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_net_tax_liability = $3,476.53
```

## 9. Índice de casos

| Caso | Precepto | Qué fija |
| :--- | :--- | :--- |
| A1 | 56.3 | Ajuste del mínimo general: 6.105,00 − 5.550,00 = 555,00 |
| A2 | 56.3 | Ajuste del mínimo completo: 15.895,00 − 14.450,00 = 1.445,00 |
| A3 | 56.3 | Ajuste cero y bases cero (evidencia de `zero_divisor`) |
| A4 | 56.3 | Ajuste negativo (fuera de dominio): el signo se conserva |
| A5 | 56.3 | Frontera `u + 0,01` del ajuste |
| A6 | 56.3 | Frontera `u − 0,01` del ajuste |
| B1 | 73 | Suma de las cuotas general y del ahorro con el mínimo real |
| B2 | 73 / art. 2 | Límite 12.450,00 − 0,01 = 1.120,50 |
| B3 | 73 / art. 2 | Límite 12.450,00 = 1.120,50 (columna del BOE) |
| B4 | 73 / art. 2 | Límite 12.450,00 + 0,01: la cuota no se mueve |
| B5 | 73 / art. 2 | Límite 17.707,20 − 0,01 = 1.751,36 |
| B6 | 73 / art. 2 | Límite 17.707,20 = 1.751,36 (columna del BOE) |
| B7 | 73 / art. 2 | Límite 17.707,20 + 0,01: el céntimo cae al 14 % y la cuota sigue en 1.751,36 |
| B8 | 73 / art. 2 | Límite 33.007,20 = 3.893,36 (columna del BOE) |
| B9 | 73 / art. 2 | Límite 53.407,20 = 7.810,16 (columna del BOE) |
| B10 | 73 / art. 2 | Límite 70.000,00 − 0,01 = 11.377,61 |
| B11 | 73 / art. 2 | Límite 70.000,00 = 11.377,61 (BOE 11.377,62, ADR 007 §5) |
| B12 | 73 / art. 2 | Límite 70.000,00 + 0,01 = 11.377,61 |
| B13 | 73 / art. 2 | Límite 90.000,00 = 15.877,61 (BOE 15.877,62) |
| B14 | 73 / art. 2 | Límite 175.000,00 = 37.127,61 (BOE 37.127,62) |
| B15 | 73 / art. 2 | La divergencia de redondeo fuera de los límites: 20.000,00 → 2.072,35 |
| B16 | 73 / 76 | Límite del ahorro 6.000,00 = 570,00 |
| B17 | 73 / 76 | Límite del ahorro 6.000,00 + 0,01 = 570,00 |
| B18 | 73 / 76 | Límite del ahorro 50.000,00 = 5.190,00 |
| B19 | 73 / 76 | Límite del ahorro 300.000,00 = 35.940,00 |
| B20 | 56.2 / 73 | Mínimo que desborda a la base del ahorro: 600,02 |
| B21 | 56.2 / 73 | Sin base general, todo el mínimo en el ahorro: 408,97 |
| B22 | 75 / 73 | Anualidades por alimentos: 2.494,70 + 2.040,00 |
| B23 | 75 / 73 | Anualidades sin derecho al mínimo por descendientes no: 2.922,90 + 2.040,00 |
| C1 | 77.1.a) | El 50 % no es el 100 %: 1.000,00 → 500,00 |
| C2 | 77.1.a) | Medio céntimo en `decimal`: 0,005 se absorbe en la conversión final |
| C3 | 77.1.a) | Medio céntimo al alza: 0,015 → la cuota baja un céntimo |
| C4 | 77.1.a) | Importe negativo acotado: la cuota no sube |
| C5 | 77.1.a) | El 50 % anula la cuota exactamente |
| D1 | 77.1.b) | Lista vacía (extremo inferior) |
| D2 | 77.1.b) | Lista de un elemento (1.000,00 del art. 11.1.a) |
| D3 | 77.1.b) | Tres deducciones (2.000,00) con el 50 % del art. 68 |
| D4 | 77.1.b) | Deducción negativa acotada |
| D5 | 77.1.b) | Acotado por sumando en una lista mixta |
| E1 | 77.2 | Cuota antes del suelo −0,01 → 0,00 |
| E2 | 77.2 | Cuota antes del suelo 0,00 → 0,00 |
| E3 | 77.2 | Cuota antes del suelo 0,01 → 0,01 |
| E4 | 77.2 | Deducciones que exceden la cuota con holgura |
| F1 | 56.3, 73, 77 | Liquidación integrada con las cuatro salidas |
