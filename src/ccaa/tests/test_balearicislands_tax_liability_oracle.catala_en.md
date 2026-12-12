> Using BalearicIslands_tax_liability

# Tests (Oracle) — W2-IB-15 Cuota íntegra y cuota líquida autonómica del IRPF: cierre de la comunidad

Oracle ciego del ticket `W2-IB-15` (arts. 73 y 77 LIRPF, con el mínimo autonómico del art. 2 y la escala
del art. 1 del Decreto Legislativo 1/2014 de Illes Balears). Los valores esperados de este fichero están
deducidos a mano del texto fijado, con la aritmética escrita junto a cada caso, y **no** proceden de
ninguna ejecución del módulo ni de su test (`AGENTS.md` §5.2). Si un caso falla, el hallazgo es que el
módulo o la spec están mal y se escala con el cierre JSON: el caso no se ajusta.

Texto fijado: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 50, 56,
57 a 60, 73, 74, 75 y 77 LIRPF, y `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (BOE-A-2014-6925,
commit 7662a9e5c3e3b2220359bd58185c68a1ce678915) para los arts. 1 y 2 del Decreto Legislativo 1/2014. La
interfaz que se prueba es la `catala-metadata` congelada en `docs/wave2_backlog/illes_balears.json`, con
huella `077b5a7853d6503977980ac418565d3030f0e2b7a57e4ecc8e22c04d7fb1c961`: un *scope*
`BalearicIslandsTaxLiability` con cuatro salidas de tipo `money` —`regional_allowance_adjustment`,
`regional_general_gross_tax`, `regional_savings_gross_tax` y `regional_net_tax_liability`— y las tres
`internal` que el precepto nombra, una de ellas la lista de deducciones autonómicas.

`gross_tax_scope` es un subscope `BalearicIslands_scale.BalearicIslandsGrossTax` cuyas cinco entradas
tienen el mismo nombre que las cinco entradas homónimas de este *scope* (`general_taxable_base`,
`savings_taxable_base`, `regional_personal_and_family_allowance`, `food_annuities_to_children` y
`children_entitled_to_descendants_allowance`). Los casos definen **solo** las entradas de
`BalearicIslandsTaxLiability`: que las cinco lleguen al subscope es contrato del módulo y un caso que las
definiera dos veces no probaría nada sobre ese enlace. El reparto del mínimo del art. 56.2 y el mínimo
autonómico los publica ese subscope (`W2-IB-01` y `W2-IB-02`), de modo que aquí se prueba lo que este
ticket publica: el ajuste del art. 56.3, la suma del art. 73 y la cuota líquida del art. 77.

Contrato de las entradas, con su cita, tal como las entrega el llamador:

- `-- regional_personal_and_family_allowance`: mínimo personal y familiar **autonómico** ya sumado, art. 2
  del Decreto Legislativo 1/2014 (5.550,00 del contribuyente más sus incrementos del 10 %).
- `-- state_personal_and_family_allowance`: mínimo personal y familiar **estatal antes de la modulación**
  del art. 56.3, arts. 57 a 60 LIRPF (5.550,00 del contribuyente más sus incrementos).
- `-- general_taxable_base` y `-- savings_taxable_base`: bases liquidables de los arts. 50 y 56.2 LIRPF,
  tal como las entrega `W1-14`, con su signo (arts. 48.a y 50.1).
- `-- food_annuities_to_children`: anualidades por alimentos a favor de los hijos del art. 7.k) LIRPF
  (art. 75).
- `-- children_entitled_to_descendants_allowance`: verdadero si los hijos tienen derecho al mínimo por
  descendientes del art. 58, que es la condición negativa del art. 75.
- `-- article_68_2_to_68_5_deductions`: importe total de las deducciones de los apartados 2, 3, 4 y 5 del
  art. 68 LIRPF ya con los límites de los arts. 69 y 70 resueltos por quien llama (art. 77.1.a).
- `-- regional_deductions`: una lista con el importe de cada deducción autonómica del capítulo I del
  título I del Decreto Legislativo 1/2014 que el contribuyente aplica, cada una con sus límites y las
  incompatibilidades resueltas por quien llama (art. 77.1.b), en el orden que fijan los arts. 6 ter.7 y
  6 quater.6.

## 1. Texto fijado

Art. 73 LIRPF, la cuota íntegra autonómica, copiado literalmente de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2630–2633:

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

Art. 77 LIRPF, la cuota líquida autonómica, copiado literalmente de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2704–2723:

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

El extracto fijado de los dos artículos cierra con cinco notas de consolidación del BOE («Se modifica el
apartado 1 por el art. 1.52 de la Ley 26/2014…» y las cuatro restantes) que no son texto del precepto y
no se transcriben aquí: no aportan cuantía ni condición, y su copia con la marca de cita inicial rompería
el `typecheck` global.

Art. 56 LIRPF, apartados 2 y 3, copiado literalmente de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2102–2115, que es el precepto al que remite el
ajuste de este ticket:

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

Art. 2 del Decreto Legislativo 1/2014, copiado literalmente de
`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` líneas 226–236, que es el incremento autonómico de
los mínimos:

Se incrementan en un 10 % los importes correspondientes a los mínimos del contribuyente, por descendientes y por discapacidad, que forman parte del mínimo personal y familiar, siguientes:

a) El mínimo del contribuyente mayor de sesenta y cinco años y mayor de setenta y cinco años.

b) El mínimo por el segundo, el mínimo por el tercero y el mínimo por el cuarto y siguientes descendientes.

c) El mínimo por ascendientes.

d) El mínimo por discapacidad.

## 2. Las dos escalas que alimentan el art. 73

Escala autonómica del art. 1 del Decreto Legislativo 1/2014, copiada literalmente de
`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` líneas 200–221:

| Base liquidable desde – Euros | Cuota íntegra – Euros | Resto de base liquidable hasta – Euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 10.000 | 9 |
| 10.000 | 900 | 8.000 | 11,25 |
| 18.000 | 1.800 | 12.000 | 14,25 |
| 30.000 | 3.510 | 18.000 | 17,50 |
| 48.000 | 6.660 | 22.000 | 19 |
| 70.000 | 10.840 | 20.000 | 21,75 |
| 90.000 | 15.190 | 30.000 | 22,75 |
| 120.000 | 22.015 | 55.000 | 23,75 |
| 175.000 | 35.077,50 | En adelante | 24,75 |

Escala del ahorro del art. 76.1.º LIRPF, copiada literalmente de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, que no es competencia autonómica:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

Coherencia de la columna «Cuota íntegra» de la escala autonómica, que es la prueba aritmética de que el
límite de cada tramo pertenece al tramo inferior (ADR 003 §1.2.2): 10.000,00 × 9 % = 900,00; 8.000,00 ×
11,25 % = 900,00 y 900,00 + 900,00 = 1.800,00; 12.000,00 × 14,25 % = 1.710,00 y 1.800,00 + 1.710,00 =
3.510,00; 18.000,00 × 17,50 % = 3.150,00 y 3.510,00 + 3.150,00 = 6.660,00; 22.000,00 × 19 % = 4.180,00 y
6.660,00 + 4.180,00 = 10.840,00; 20.000,00 × 21,75 % = 4.350,00 y 10.840,00 + 4.350,00 = 15.190,00;
30.000,00 × 22,75 % = 6.825,00 y 15.190,00 + 6.825,00 = 22.015,00; 55.000,00 × 23,75 % = 13.062,50 y
22.015,00 + 13.062,50 = 35.077,50. Coherencia de la escala del ahorro: 6.000,00 × 9,5 % = 570,00;
44.000,00 × 10,5 % = 4.620,00 y 570,00 + 4.620,00 = 5.190,00; 150.000,00 × 11,5 % = 17.250,00 y 5.190,00 +
17.250,00 = 22.440,00; 100.000,00 × 13,5 % = 13.500,00 y 22.440,00 + 13.500,00 = 35.940,00.

## 3. Convenciones que fijan los valores esperados

1. **El mínimo general del contribuyente en Illes Balears es 5.550,00 y no se incrementa.** La enumeración
   del art. 2 es cerrada («siguientes:») y su letra a) solo nombra el mínimo del contribuyente mayor de 65
   y mayor de 75 años; el mínimo general no está en la lista (ADR 007 §4, que fija además el caso de
   control de este fichero: 66 años → `5.550,00 + 1.265,00 =` **6.815,00**). El 10 % alcanza solo a los
   incrementos por edad, al segundo, tercero y cuarto y siguientes descendientes, a los ascendientes y a la
   discapacidad.
2. **Las dos tablas de mínimos, cuantía a cuantía**, que usan los casos del §4:

| Mínimo | Illes Balears (art. 2, 10 % sobre la estatal) | Estatal (arts. 57 a 60) | Diferencia |
| :--- | ---: | ---: | ---: |
| Contribuyente general | 5.550,00 | 5.550,00 | 0,00 |
| Contribuyente > 65 años | +1.265,00 | +1.150,00 | 115,00 |
| Contribuyente > 75 años (adicional) | +1.540,00 | +1.400,00 | 140,00 |
| Descendiente 1.º | 2.400,00 | 2.400,00 | 0,00 |
| Descendiente 2.º | 2.970,00 | 2.700,00 | 270,00 |
| Descendiente 3.º | 4.400,00 | 4.000,00 | 400,00 |
| Descendiente 4.º y siguientes | 4.950,00 | 4.500,00 | 450,00 |
| Descendiente < 3 años (adicional) | +2.800,00 | +2.800,00 | 0,00 |
| Ascendiente | 1.265,00 | 1.150,00 | 115,00 |
| Ascendiente > 75 años (adicional) | +1.540,00 | +1.400,00 | 140,00 |
| Discapacidad del contribuyente (≥ 33 % / ≥ 65 %) | 3.300,00 / 9.900,00 | 3.000,00 / 9.000,00 | 300,00 / 900,00 |
| Gastos de asistencia (adicional) | +3.300,00 | +3.000,00 | 300,00 |

3. **El ajuste del art. 56.3 es la diferencia entre el mínimo autonómico y el estatal, con su signo y sin
   recorte.** El precepto dice «incrementados o disminuidos … en los importes … aprobados por la Comunidad
   Autónoma», de modo que la magnitud es la resta de los dos importes legales; la spec congelada la declara
   como «su diferencia es el ajuste del art. 56.3» y fija que no se redondea ni se acota. ADR 003 §4.1
   reserva el recorte a `$0` para las deducciones en cuota y para los supuestos que la ley acota
   expresamente: «Fuera de esos casos el signo se conserva y se ve».
4. **El ajuste no entra en la cuota líquida.** El mínimo autonómico modula la escala a través de
   `gross_tax_scope` (art. 74.1.2.º LIRPF); `regional_allowance_adjustment` es una salida informativa. Por
   eso los casos del §4 tienen bases a `$0`: aíslan la resta sin fabricar una cuota.
5. **La cuota íntegra autonómica es la suma de las cuotas general y del ahorro** (art. 73), y este *scope*
   la recibe del subscope sin recalcularla. La cuota general es, por el art. 74.1, la escala sobre la base
   liquidable general menos la escala sobre la parte de esa base que corresponde al mínimo autonómico
   (art. 56.2); la cuota del ahorro es la misma resta con la escala del art. 76.
6. **Redondeo por operación de `money`** (`src/core/fiscal_types.catala_en.md` §4 y ADR 003 §3.d): cada
   producto de una escala redondea a céntimos alejándose de cero, la cuota de una escala es la suma de
   importes ya redondeados y la cuota del art. 74 es la resta de dos importes de escala ya redondeados
   (ADR 003 §3.c.2): no hay cadena en `decimal` que arrastrar en la cuota.
7. **En el límite y en sus dos céntimos vecinos la cuota de la escala no se mueve.** El límite `u`
   pertenece al tramo inferior (ADR 003 §1.2.2) y en `u` la cuota es exactamente la columna «Cuota
   íntegra»; en `u + $0.01` el céntimo de más cae en el tramo siguiente y aporta `0,01 × tipo`, entre
   0,00090 y 0,002475 euros, que redondea a `$0.00`; en `u − $0.01` falta ese mismo céntimo del tramo
   inferior y el redondeo del producto de la escala lo absorbe (por ejemplo `17.999,99 × 11,25 % =
   2.024,998875 → $2,025.00`). Los tres literales valen, por tanto, la columna del BOE.
8. **El 50 % del art. 77.1.a) se lleva en `money`** —la spec congelada declara `internal
   regional_half_of_article_68_deductions content money`, igual que `State_deductions.StateNetTaxLiability`
   del art. 67.1.b), W1-16—: un solo producto, un solo redondeo a céntimos alejándose de cero, y el medio
   céntimo sube: `$0.01 × 50 % = 0,005 → $0.01` y `$1,234.57 × 50 % = 617,285 → $617.29` (ADR 004 §9, que
   fija el mismo criterio para las dos capas del art. 68).
9. **El 50 % no se duplica con el estatal.** El art. 67.1.b) resta el otro 50 % del mismo importe total a
   la cuota íntegra estatal (`State_deductions`, W1-16). Aquí solo se resta la mitad: con `$1,000.00` de
   deducciones del art. 68 la cuota baja `$500.00`, no `$1,000.00`.
10. **Datos fuera de dominio: acotado en `$0` documentado** (ADR 003 §4.1, regla de las deducciones de la
    Oleada 2: «toda deducción en cuota (estatal o autonómica) es una minoración y su importe nunca es
    negativo»). El acotado se aplica **a cada sumando** de `regional_deductions`, que son deducciones una a
    una, y al 50 % de `article_68_2_to_68_5_deductions`. No se aplica a `regional_allowance_adjustment`,
    que no es una deducción (§3.3).
11. **Suelo del art. 77.2.** «no podrá ser negativo» es una regla con su propio supuesto de hecho, no una
    condición negativa de la regla general: se modela con `label` y `exception` (`AGENTS.md` §1.2), y los
    arts. 6 ter.1 y 6 quater.1 del Decreto Legislativo 1/2014 le dan el mismo suelo a la cuota líquida
    autonómica. La frontera del umbral `$0` del backlog se prueba en `-$0.01`, `$0.00` y `$0.01` de cuota
    antes del suelo (§8 y §9).
12. **Bases negativas** (art. 50.1 y 50.2 LIRPF, «sin que pueda resultar negativa», y ADR 003 §4.1): una
    base general negativa equivale a «no existe base liquidable general» a efectos del art. 56.2, párrafo
    tercero, y su cuota es `$0.00`; el mínimo pasa entero al ahorro por el resto de la base. El signo no se
    recorta: lo que se acota es la cuota, no el dato.
13. **Art. 75 LIRPF** (anualidades por alimentos): con anualidades inferiores a la base liquidable general
    y sin derecho de los hijos al mínimo por descendientes, la escala del art. 1 se aplica por separado al
    importe de las anualidades y al resto de la base; la cuantía total se minora con la escala aplicada a
    la parte del mínimo «incrementado en 1.980 euros anuales» —acotada a la base, porque la parte no puede
    excederla— y el resultado «no puede resultar negativa como consecuencia de tal minoración».

## 4. Art. 56.3 — el ajuste del mínimo personal y familiar

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_General_Minimum:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_General_Minimum:
  # A1. Frontera del umbral $0 en el punto exacto: contribuyente menor de 65 años, sin
  # descendientes ni ascendientes. El mínimo general no se incrementa en Illes Balears
  # (ADR 007 §4): art. 57.1 = 5.550,00 en las dos capas y 5.550,00 - 5.550,00 = 0,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  # Sin bases no hay escala que aplicar: las tres cuotas son $0.00 (arts. 73 y 77).
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_Contributor_Over_65:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_Contributor_Over_65:
  # A2. Caso de control del ADR 007 §4: contribuyente de 66 años (nacido el 15-03-1960,
  # devengo 31-12-2026; arts. 57 y 61.3.ª LIRPF y ADR 002), sin descendientes ni
  # ascendientes. Mínimo autonómico 5.550,00 + 1.265,00 = 6.815,00 (art. 2.a: el 10 % de
  # 1.150,00); estatal 5.550,00 + 1.150,00 = 6.700,00 (art. 57.2).
  # 6.815,00 - 6.700,00 = 115,00.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $115.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_Complete_Minimum:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_Complete_Minimum:
  # A3. Mínimo completo: contribuyente de 68 años, dos descendientes (el primero de 2 años)
  # y un ascendiente de 78 años. Art. 2, cuantía a cuantía:
  #   5.550,00 + 1.265,00 (> 65) = 6.815,00
  #   + 2.400,00 (1.er descendiente) + 2.800,00 (< 3 años) = 12.015,00
  #   + 2.970,00 (2.º descendiente, 10 % sobre 2.700,00) = 14.985,00
  #   + 1.265,00 (ascendiente) + 1.540,00 (> 75) = 17.790,00
  # Arts. 57 a 60 LIRPF, cuantía a cuantía:
  #   5.550,00 + 1.150,00 = 6.700,00
  #   + 2.400,00 + 2.800,00 = 11.900,00
  #   + 2.700,00 = 14.600,00
  #   + 1.150,00 + 1.400,00 = 17.150,00
  # 17.790,00 - 17.150,00 = 640,00.
  definition result.regional_personal_and_family_allowance equals $17,790.00
  definition result.state_personal_and_family_allowance equals $17,150.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $640.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_Disability:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_Disability:
  # A4. Art. 2.d): el mínimo por discapacidad también se incrementa. Contribuyente con
  # discapacidad ≥ 33 % y con necesidad de ayuda de terceras personas (art. 60.1):
  #   autonómico: 5.550,00 + 3.300,00 + 3.300,00 = 12.150,00
  #   estatal:    5.550,00 + 3.000,00 + 3.000,00 = 11.550,00
  # 12.150,00 - 11.550,00 = 600,00.
  definition result.regional_personal_and_family_allowance equals $12,150.00
  definition result.state_personal_and_family_allowance equals $11,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $600.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_Plus_One_Cent:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_Plus_One_Cent:
  # A5. u + 0,01 del umbral $0: el mínimo autonómico excede el estatal en un céntimo.
  definition result.regional_personal_and_family_allowance equals $5,550.01
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.01

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_Minus_One_Cent:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_Minus_One_Cent:
  # A6. u - 0,01 del umbral $0: el mínimo autonómico queda un céntimo por debajo del
  # estatal y el ajuste es negativo (art. 56.3, «disminuidos»). 5.549,99 - 5.550,00 =
  # -0,01, sin recorte (ADR 003 §4.1).
  definition result.regional_personal_and_family_allowance equals $5,549.99
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$0.01

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_Negative_Not_Clamped:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Adjustment_Negative_Not_Clamped:
  # A7. Clase de entrada `negative_money`: mínimo autonómico inferior al estatal, que es un
  # dato fuera de dominio en Illes Balears pero que el art. 56.3 contempla
  # («disminuidos»). 5.550,00 - 5.790,00 = -240,00, y el signo se conserva: acotarlo en $0
  # falsearía la modulación del mínimo estatal (ADR 003 §4.1).
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$240.00
  assertion result.regional_net_tax_liability = $0.00
```

## 5. Art. 73 — la escala autonómica del art. 1 en sus límites

Los casos de este apartado aíslan la escala con los dos mínimos a `$0.00`: el mínimo no aporta parte
alguna de la base (art. 56.2), de modo que la cuota general es la columna «Cuota íntegra» del art. 1 sin
más y el ajuste del art. 56.3 queda a `$0.00`. Cada uno de los ocho cortes lleva sus tres literales,
`u − $0.01`, `u` y `u + $0.01` (ADR 003 §1.2.2 y §3.7 de este fichero).

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Zero:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Zero:
  # B1. Frontera del umbral $0: base liquidable general de cero. La primera fila del art. 1
  # arranca en 0 con cuota 0 y no hay cuota que sumar: $0.00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_10000_Minus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_10000_Minus:
  # B2. 10.000,00 - 0,01 = 9.999,99 en el primer tramo (9 %): 9.999,99 x 9 % = 899,9991,
  # que redondea a $900.00, el valor de la columna en el límite.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $9,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $900.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_10000:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_10000:
  # B3. u = 10.000,00, corte del primer tramo: el límite pertenece al tramo inferior y la
  # cuota es la columna del BOE, 10.000,00 x 9 % = 900,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $900.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_10000_Plus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_10000_Plus:
  # B4. 10.000,00 + 0,01: el céntimo entra en el segundo tramo al 11,25 % y aporta
  # 0,01 x 11,25 % = 0,001125, que redondea a $0.00; la cuota sigue en 900,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $10,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $900.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_18000_Minus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_18000_Minus:
  # B5. 17.999,99: 900,00 + 7.999,99 x 11,25 % = 900,00 + 899,998875 -> 900,00 + 900,00
  # = 1.800,00, el valor de la columna en el límite.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $17,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,800.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_18000:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_18000:
  # B6. u = 18.000,00: 900,00 + 8.000,00 x 11,25 % = 900,00 + 900,00 = 1.800,00, que es
  # la columna «Cuota íntegra» de la fila con base 18.000 del art. 1.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $18,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,800.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_18000_Plus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_18000_Plus:
  # B7. 18.000,00 + 0,01 al 14,25 %: 0,01 x 14,25 % = 0,001425 -> $0.00; 1.800,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $18,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,800.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_30000_Minus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_30000_Minus:
  # B8. 29.999,99: 1.800,00 + 11.999,99 x 14,25 % = 1.800,00 + 1.709,998575 ->
  # 1.800,00 + 1.710,00 = 3.510,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $29,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $3,510.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_30000:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_30000:
  # B9. u = 30.000,00: 1.800,00 + 12.000,00 x 14,25 % = 1.800,00 + 1.710,00 = 3.510,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $3,510.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_30000_Plus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_30000_Plus:
  # B10. 30.000,00 + 0,01 al 17,50 %: 0,00175 -> $0.00; 3.510,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $30,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $3,510.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_48000_Minus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_48000_Minus:
  # B11. 47.999,99: 3.510,00 + 17.999,99 x 17,50 % = 3.510,00 + 3.149,99825 ->
  # 3.510,00 + 3.150,00 = 6.660,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $47,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $6,660.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_48000:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_48000:
  # B12. u = 48.000,00: 3.510,00 + 18.000,00 x 17,50 % = 3.510,00 + 3.150,00 = 6.660,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $48,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $6,660.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_48000_Plus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_48000_Plus:
  # B13. 48.000,00 + 0,01 al 19 %: 0,0019 -> $0.00; 6.660,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $48,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $6,660.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_70000_Minus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_70000_Minus:
  # B14. 69.999,99: 6.660,00 + 21.999,99 x 19 % = 6.660,00 + 4.179,9981 ->
  # 6.660,00 + 4.180,00 = 10.840,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $69,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $10,840.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_70000:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_70000:
  # B15. u = 70.000,00: 6.660,00 + 22.000,00 x 19 % = 6.660,00 + 4.180,00 = 10.840,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $10,840.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_70000_Plus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_70000_Plus:
  # B16. 70.000,00 + 0,01 al 21,75 %: 0,002175 -> $0.00; 10.840,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $70,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $10,840.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_90000_Minus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_90000_Minus:
  # B17. 89.999,99: 10.840,00 + 19.999,99 x 21,75 % = 10.840,00 + 4.349,997825 ->
  # 10.840,00 + 4.350,00 = 15.190,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $89,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $15,190.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_90000:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_90000:
  # B18. u = 90.000,00: 10.840,00 + 20.000,00 x 21,75 % = 10.840,00 + 4.350,00 =
  # 15.190,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $90,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $15,190.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_90000_Plus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_90000_Plus:
  # B19. 90.000,00 + 0,01 al 22,75 %: 0,002275 -> $0.00; 15.190,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $90,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $15,190.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_120000_Minus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_120000_Minus:
  # B20. 119.999,99: 15.190,00 + 29.999,99 x 22,75 % = 15.190,00 + 6.824,997725 ->
  # 15.190,00 + 6.825,00 = 22.015,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $119,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $22,015.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_120000:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_120000:
  # B21. u = 120.000,00: 15.190,00 + 30.000,00 x 22,75 % = 15.190,00 + 6.825,00 =
  # 22.015,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $120,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $22,015.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_120000_Plus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_120000_Plus:
  # B22. 120.000,00 + 0,01 al 23,75 %: 0,002375 -> $0.00; 22.015,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $120,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $22,015.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_175000_Minus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_175000_Minus:
  # B23. 174.999,99: 22.015,00 + 54.999,99 x 23,75 % = 22.015,00 + 13.062,497625 ->
  # 22.015,00 + 13.062,50 = 35.077,50, el valor de la columna en el último corte.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $174,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $35,077.50

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_175000:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_175000:
  # B24. u = 175.000,00: 22.015,00 + 55.000,00 x 23,75 % = 22.015,00 + 13.062,50 =
  # 35.077,50, la columna «Cuota íntegra» de la última fila con importe del art. 1.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $175,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $35,077.50

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_175000_Plus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Cut_175000_Plus:
  # B25. 175.000,00 + 0,01: el céntimo entra en el tramo «En adelante» al 24,75 % y
  # aporta 0,002475 -> $0.00; 35.077,50.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $175,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $35,077.50

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Last_Bracket:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_General_Scale_Last_Bracket:
  # B26. Tramo «En adelante» al 24,75 %: 35.077,50 + 25.000,00 x 24,75 % =
  # 35.077,50 + 6.187,50 = 41.265,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $200,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $41,265.00
```

## 6. Art. 76 LIRPF — la escala del ahorro en sus límites

La escala del ahorro no es competencia autonómica (art. 76 LIRPF) y este *scope* la recibe del subscope.
Los casos la aíslan con la base general y los dos mínimos a `$0.00`, de modo que el mínimo no deja parte
en el ahorro (art. 56.2) y la cuota es la columna del art. 76.1.º.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Savings_Scale_Cut_6000:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Savings_Scale_Cut_6000:
  # C1. u = 6.000,00, corte del primer tramo del ahorro: 6.000,00 x 9,5 % = 570,00.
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
declaration scope Test_Oracle_BalearicIslands_W2IB15_Savings_Scale_Cut_6000_Plus:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Savings_Scale_Cut_6000_Plus:
  # C2. 6.000,00 + 0,01 al 10,5 %: 570,00 + 0,00105 -> $570.00.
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
declaration scope Test_Oracle_BalearicIslands_W2IB15_Savings_Scale_Cut_50000:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Savings_Scale_Cut_50000:
  # C3. u = 50.000,00: 570,00 + 44.000,00 x 10,5 % = 570,00 + 4.620,00 = 5.190,00.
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
declaration scope Test_Oracle_BalearicIslands_W2IB15_Savings_Scale_Cut_200000:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Savings_Scale_Cut_200000:
  # C4. u = 200.000,00: 5.190,00 + 150.000,00 x 11,5 % = 5.190,00 + 17.250,00 =
  # 22.440,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $200,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Savings_Scale_Cut_300000:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Savings_Scale_Cut_300000:
  # C5. u = 300.000,00, último corte con importe: 22.440,00 + 100.000,00 x 13,5 % =
  # 22.440,00 + 13.500,00 = 35.940,00, la columna de la última fila con cuota del art. 76.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $300,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $35,940.00
```

## 7. Arts. 73 y 56.2 — el mínimo modula la escala y el art. 75 la aparta

Los casos usan el mínimo de un contribuyente de 66 años, `$6,815.00` (art. 2.a y ADR 007 §4), y su pareja
estatal `$6,700.00`, de modo que el ajuste del art. 56.3 vale `$115.00` salvo donde el caso dice otra cosa.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Gross_Tax_General_Only:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Gross_Tax_General_Only:
  # D1. Liquidación de solo base general con el mínimo autonómico.
  # Art. 74.1.1.º: escala de 30.000,00 = 3.510,00.
  # Art. 74.1.2.º: la parte de la base que corresponde al mínimo es 6.815,00 (art. 56.2,
  # párrafo primero) y su escala es 6.815,00 x 9 % = 613,35.
  # Cuota general: 3.510,00 - 613,35 = 2.896,65. Sin base del ahorro el art. 73 suma lo
  # mismo; sin deducciones, la cuota líquida del art. 77 es también 2.896,65.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,896.65
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $2,896.65
  assertion result.regional_allowance_adjustment = $115.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Gross_Tax_Savings_Only:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Gross_Tax_Savings_Only:
  # D2. Sin base general: el art. 56.2, párrafo tercero, manda el mínimo íntegro al ahorro.
  # Escala del ahorro de 10.000,00 = 570,00 + 4.000,00 x 10,5 % = 990,00.
  # Escala de la parte del mínimo, 6.815,00 = 570,00 + 815,00 x 10,5 % =
  # 570,00 + 85,575 -> 85,58; total 655,58.
  # Cuota del ahorro: 990,00 - 655,58 = 334,42; el art. 73 no suma nada más.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $334.42
  assertion result.regional_net_tax_liability = $334.42

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Net_Liability_Both_Bases_and_Deductions:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Net_Liability_Both_Bases_and_Deductions:
  # D3. Las dos bases y las dos minoraciones del art. 77.1 en la misma liquidación.
  # El mínimo cabe entero en la general (30.000,00 > 6.815,00), así que no deja parte en el
  # ahorro y su escala se resta una sola vez de la cuota general:
  #   general 3.510,00 - 613,35 = 2.896,65; ahorro 990,00 - 0,00 = 990,00.
  #   Art. 73: 2.896,65 + 990,00 = 3.886,65.
  #   Art. 77.1.a): 1.000,00 x 50 % = 500,00.
  #   Art. 77.1.b): 1.234,56 + 0,44 = 1.235,00.
  #   3.886,65 - 500,00 - 1.235,00 = 2.151,65.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$1,234.56; $0.44]
  assertion result.regional_general_gross_tax = $2,896.65
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_net_tax_liability = $2,151.65

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Food_Annuities_Art_75:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Food_Annuities_Art_75:
  # D4. Art. 75: anualidades de 6.000,00 < base general de 30.000,00 y sin derecho de los
  # hijos al mínimo por descendientes, así que la escala se aplica por separado.
  #   Anualidades: 6.000,00 x 9 % = 540,00.
  #   Resto 24.000,00: 900,00 + 8.000,00 x 11,25 % = 900,00 + 900,00 = 1.800,00;
  #     + 6.000,00 x 14,25 % = 855,00 -> 2.655,00.
  #   Cuantía total: 540,00 + 2.655,00 = 3.195,00.
  #   Minoración: el mínimo de 6.815,00 incrementado en 1.980,00 son 8.795,00, que cabe en
  #   la base; su escala es 8.795,00 x 9 % = 791,55.
  #   3.195,00 - 791,55 = 2.403,45.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,403.45
  assertion result.regional_net_tax_liability = $2,403.45

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Food_Annuities_With_Descendants_Allowance:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Food_Annuities_With_Descendants_Allowance:
  # D5. La misma liquidación que D4 con los hijos con derecho al mínimo por descendientes:
  # el art. 75 no se aplica y rige el art. 74.1, 3.510,00 - 613,35 = 2.896,65. El booleano
  # es la condición negativa que el texto pone al art. 75.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,896.65

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Food_Annuities_Equal_To_Base:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Food_Annuities_Equal_To_Base:
  # D6. Frontera del art. 75: «cuando el importe de aquellas sea inferior a la base
  # liquidable general». Con anualidades iguales a la base (6.000,00) no se cumple el
  # supuesto y rige el art. 74.1: escala de 6.000,00 = 540,00; la parte del mínimo que cabe
  # en la base es la base entera (6.815,00 > 6.000,00), con escala 540,00;
  # 540,00 - 540,00 = 0,00.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Food_Annuities_Minus_One_Cent:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Food_Annuities_Minus_One_Cent:
  # D7. Frontera del art. 75 por abajo: 5.999,99 < 6.000,00, así que la especialidad sí se
  # aplica.
  #   Anualidades 5.999,99 x 9 % = 539,9991 -> 540,00.
  #   Resto 0,01 x 9 % = 0,0009 -> 0,00. Cuantía total: 540,00.
  #   Minoración: el mínimo incrementado, 8.795,00, no cabe en la base de 6.000,00 y la
  #   parte que corresponde es la base entera; escala de 6.000,00 = 540,00.
  #   540,00 - 540,00 = 0,00, «sin que pueda resultar negativa».
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $5,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Minimum_Split_Between_Bases:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Minimum_Split_Between_Bases:
  # D8. Art. 56.2, párrafo segundo: la base general (3.000,00) es inferior al mínimo
  # (6.815,00), así que el mínimo forma parte de la general por 3.000,00 y del ahorro por
  # el resto, 3.815,00.
  #   General: escala(3.000,00) - escala(3.000,00) = 0,00.
  #   Ahorro: escala(10.000,00) = 990,00 menos escala(3.815,00) = 3.815,00 x 9,5 % =
  #   362,425 -> 362,43 (el medio céntimo se aleja de cero); 990,00 - 362,43 = 627,57.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $627.57
  assertion result.regional_net_tax_liability = $627.57

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Minimum_Split_Savings_Limit:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Minimum_Split_Savings_Limit:
  # D9. El resto del mínimo que pasa al ahorro se acota en la base del ahorro: 6.815,00 -
  # 2.000,00 = 4.815,00, que cabe en 10.000,00.
  #   General: escala(2.000,00) - escala(2.000,00) = 180,00 - 180,00 = 0,00.
  #   Ahorro: 990,00 - escala(4.815,00) = 990,00 - 457,425 -> 457,43 = 532,57.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $532.57

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Minimum_Exceeds_Both_Bases:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Minimum_Exceeds_Both_Bases:
  # D10. El mínimo (6.815,00) excede las dos bases juntas (2.000,00 + 1.000,00): el
  # excedente de 3.815,00 no genera cuota negativa, porque la parte del mínimo que entra en
  # cada base no puede excederla (art. 56.2). Las dos cuotas quedan a 0,00.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Negative_General_Base:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Negative_General_Base:
  # D11. Clase de entrada `negative_money`: base general negativa (art. 50.1 y ADR 003
  # §4.1). Es el supuesto del art. 56.2, párrafo tercero, «cuando no exista base liquidable
  # general»: el mínimo íntegro pasa al ahorro y la cuota general es 0,00.
  #   Ahorro: 990,00 - 655,58 = 334,42, igual que en D2.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $334.42
  assertion result.regional_net_tax_liability = $334.42

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Negative_Savings_Base:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Negative_Savings_Base:
  # D12. Clase de entrada `negative_money`: base del ahorro negativa (art. 50.2, «sin que
  # pueda resultar negativa»). No hay cuota del ahorro que sumar y el mínimo no deja parte
  # en ella porque cabe entero en la general: cuota general 2.896,65, ahorro 0,00.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,896.65
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $2,896.65
```

## 8. Art. 77.1.a) — el 50 % de las deducciones de los apartados 2 a 5 del art. 68

Liquidación aislada: base general de `$30,000.00` y mínimo autonómico de `$6,815.00`, de modo que la cuota
íntegra es `$2,896.65`, sin base del ahorro y sin deducciones autonómicas. Sobre ella se prueba la mitad
del art. 77.1.a), el medio céntimo y la frontera del suelo del art. 77.2 en `u − $0.01`, `u` y `u + $0.01`.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Half_Plain:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Half_Plain:
  # E1. El 50 % del art. 77.1.a): 1.000,00 x 50 % = 500,00 y la cuota baja de 2.896,65 a
  # 2.396,65. La mitad se resta una sola vez: el otro 50 % lo resta el art. 67.1.b) a la
  # cuota íntegra estatal (W1-16).
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,396.65

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Half_Zero:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Half_Zero:
  # E2. Frontera del umbral $0 en el punto exacto: sin deducciones del art. 68 la mitad es
  # 0,00 x 50 % = 0,00 y la cuota líquida es la íntegra.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,896.65

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Half_One_Cent:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Half_One_Cent:
  # E3. u + 0,01: 0,01 x 50 % = 0,005, y el medio céntimo sube porque `money` redondea
  # alejándose de cero: la mitad es 0,01 y la cuota 2.896,64 (ADR 004 §9).
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,896.64

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Half_Three_Cents:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Half_Three_Cents:
  # E4. 0,03 x 50 % = 0,015 -> 0,02 (otra vez el medio céntimo hacia arriba) y la cuota
  # 2.896,63.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,896.63

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Half_Odd_Total:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Half_Odd_Total:
  # E5. Agregado impar: 1.234,57 x 50 % = 617,285 -> 617,29 (medio céntimo alejándose de
  # cero) y la cuota 2.896,65 - 617,29 = 2.279,36. Es la misma magnitud que el art. 67.1.b)
  # resta a la cuota estatal con la misma fórmula (ADR 004 §9).
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,234.57
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,279.36

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Half_Negative_Deductions:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Half_Negative_Deductions:
  # E6. Clase de entrada `negative_money`: un agregado negativo del art. 68 está fuera de
  # dominio y el 50 % se acota en $0, porque es una deducción y su importe nunca es
  # negativo (ADR 003 §4.1). Sin el acotado, -1.000,00 al 50 % subiría la cuota a 3.396,65.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,896.65

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Half_Leaves_One_Cent:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Half_Leaves_One_Cent:
  # E7. u + 0,01 del suelo del art. 77.2: 5.793,28 x 50 % = 2.896,64 exactos y la cuota
  # queda en 0,01.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $5,793.28
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Half_Exhausts_Liability:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Half_Exhausts_Liability:
  # E8. u = $0 del suelo: 5.793,30 x 50 % = 2.896,65 y la cuota líquida queda exactamente
  # en 0,00, que es el mínimo que admite el art. 77.2.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $5,793.30
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Half_Exceeds_Liability_By_Cent:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Half_Exceeds_Liability_By_Cent:
  # E9. u - 0,01 del suelo: 5.793,32 x 50 % = 2.896,66, la resta previa al suelo da -0,01
  # y el art. 77.2 la acota en 0,00.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $5,793.32
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Half_Far_Above_Liability:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Half_Far_Above_Liability:
  # E10. La mitad supera la cuota íntegra con holgura: 100.000,00 x 50 % = 50.000,00 y el
  # suelo del art. 77.2 deja la cuota líquida en 0,00, nunca negativa.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $100,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00
```

## 9. Art. 77.1.b) — la lista de deducciones autonómicas

La misma liquidación aislada del §8 (cuota íntegra de `$2,896.65`, sin mitad del art. 68) sirve aquí para
probar la suma de la lista, el suelo por sumando y las dos clases de entrada de la lista.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Regional_Empty_List:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Regional_Empty_List:
  # F1. Clase de entrada `empty_and_singleton_list`, lista vacía: el contribuyente no
  # aplica ninguna deducción autonómica y la cuota líquida es la íntegra, 2.896,65.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,896.65
  assertion result.regional_allowance_adjustment = $115.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Regional_Singleton_List:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Regional_Singleton_List:
  # F2. Clase de entrada `empty_and_singleton_list`, lista de un solo elemento: una
  # deducción de 500,00 y la cuota 2.896,65 - 500,00 = 2.396,65.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$500.00]
  assertion result.regional_net_tax_liability = $2,396.65

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Regional_Several_Deductions:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Regional_Several_Deductions:
  # F3. Tres deducciones autonómicas: 1.000,00 + 500,00 + 100,00 = 1.600,00;
  # 2.896,65 - 1.600,00 = 1.296,65. La suma de la lista es exacta y el orden no altera el
  # resultado: el llamador la entrega como la ordenan los arts. 6 ter.7 y 6 quater.6.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,000.00; $500.00; $100.00]
  assertion result.regional_net_tax_liability = $1,296.65

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Regional_Negative_Deduction_Clamped:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Regional_Negative_Deduction_Clamped:
  # F4. Clase de entrada `negative_money`: una deducción autonómica fuera de dominio
  # (-500,00) es una lista de un elemento y se acota en $0 en su propio sumando (ADR 003
  # §4.1), así que la cuota queda en 2.896,65; sin el acotado la resta de -500,00 la
  # subiría a 3.396,65.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$500.00]
  assertion result.regional_net_tax_liability = $2,896.65

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Regional_Mixed_List_Clamped_Per_Item:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Regional_Mixed_List_Clamped_Per_Item:
  # F5. El acotado es por sumando y no por el total: -250,00 aporta 0,00 y 400,00 aporta
  # 400,00, así que se restan 400,00 y la cuota es 2.496,65. Acotar la suma daría
  # 400,00 - 250,00 = 150,00 y la cuota quedaría en 2.746,65.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00; $400.00]
  assertion result.regional_net_tax_liability = $2,496.65

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Regional_Leaves_One_Cent:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Regional_Leaves_One_Cent:
  # F6. u + 0,01 del suelo del art. 77.2: deducciones de 2.896,64 y cuota de 0,01.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$2,896.64]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Regional_Exhausts_Liability:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Regional_Exhausts_Liability:
  # F7. u = $0 del suelo: deducciones de 2.896,65 y cuota líquida de 0,00.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$2,896.65]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Regional_Exceeds_Liability_By_Cent:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Regional_Exceeds_Liability_By_Cent:
  # F8. u - 0,01 del suelo: deducciones de 2.896,66, la resta previa da -0,01 y el art.
  # 77.2 la acota en 0,00.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$2,896.66]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB15_Both_Letters_Combined:
  output result scope BalearicIslands_tax_liability.BalearicIslandsTaxLiability

scope Test_Oracle_BalearicIslands_W2IB15_Both_Letters_Combined:
  # F9. Las dos letras del art. 77.1 a la vez sobre las dos bases: 3.886,65 - 500,00
  # (art. 68) - 1.235,00 (lista autonómica) = 2.151,65. Es la liquidación de D3, repetida
  # aquí para dejar la suma de las dos minoraciones en el apartado de la lista.
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$1,234.56; $0.44]
  assertion result.regional_net_tax_liability = $2,151.65
```
