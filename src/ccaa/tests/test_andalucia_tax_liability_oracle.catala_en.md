> Using Andalucia_tax_liability

# Tests (Oracle) — W2-AN-12 Cierre de la comunidad: ajuste del mínimo del art. 56.3 y cuota líquida autonómica del art. 77

Oracle ciego del ticket `W2-AN-12` (arts. 56.3, 73 y 77 LIRPF, con el mínimo autonómico del art. 23 bis
de la Ley 5/2021 de Andalucía). Los valores esperados de este fichero están deducidos a mano del texto
fijado, con la aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del módulo ni
de su test (`AGENTS.md` §5.2). Si un caso falla, el hallazgo es que el módulo o la spec están mal y se
escala con el cierre JSON: el caso no se ajusta.

Texto fijado: `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (BOE-A-2021-17915, commit
`feeb17585f1e3df312b83aae43ad8f81ce6f41f2`) para el art. 23 bis de la Ley 5/2021, y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56, 57 a 60, 73 y 77
LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en `docs/wave2_backlog/andalucia.json`,
con huella `6e93dd1f720287e30d13f043c595c93c578a5cc2db7dda959a1e07fe04ce8eb5`: un *scope*
`AndaluciaTaxLiability` con cuatro salidas de tipo `money` —`regional_allowance_adjustment`,
`regional_general_gross_tax`, `regional_savings_gross_tax` y `regional_net_tax_liability`— y las tres
`internal` que el precepto nombra.

`gross_tax_scope` es un subscope `Andalucia_scale.AndaluciaGrossTax` cuyas cinco entradas tienen el mismo
nombre que las cinco entradas homónimas de este *scope* (`general_taxable_base`, `savings_taxable_base`,
`regional_personal_and_family_allowance`, `food_annuities_to_children` y
`children_entitled_to_descendants_allowance`). Los casos definen **solo** las entradas de
`AndaluciaTaxLiability`: que las cinco lleguen al subscope es contrato del módulo, y un caso que las
definiera dos veces no probaría nada sobre ese enlace. El reparto del mínimo del art. 56.2 lo hace ese
subscope (`W2-AN-01`), de modo que aquí se prueba lo que este ticket publica: el ajuste del art. 56.3, la
suma del art. 73 y la cuota líquida del art. 77.

Contrato de las entradas, con su cita, tal como las entrega el llamador:

- `-- regional_personal_and_family_allowance`: mínimo personal y familiar **autonómico** ya sumado, art.
  23 bis de la Ley 5/2021 (5.790,00 del contribuyente más sus incrementos).
- `-- state_personal_and_family_allowance`: mínimo personal y familiar **estatal antes de la modulación**
  del art. 56.3, arts. 57 a 60 LIRPF (5.550,00 del contribuyente más sus incrementos).
- `-- general_taxable_base` y `-- savings_taxable_base`: bases liquidables de los arts. 50 y 56.2 LIRPF,
  tal como las entrega `W1-14`, con su signo (arts. 48.a y 50.3).
- `-- food_annuities_to_children`: anualidades por alimentos a favor de los hijos del art. 7.k) LIRPF
  (art. 75).
- `-- children_entitled_to_descendants_allowance`: verdadero si los hijos tienen derecho al mínimo por
  descendientes del art. 58, que es la condición negativa del art. 75.
- `-- article_68_2_to_68_5_deductions`: importe total de las deducciones de los apartados 2, 3, 4 y 5 del
  art. 68 LIRPF ya con los límites de los arts. 69 y 70 resueltos por quien llama (art. 77.1.a).
- `-- regional_deductions`: una lista con el importe de cada deducción autonómica del capítulo I del
  título I de la Ley 5/2021 que el contribuyente aplica, cada una con sus límites y las incompatibilidades
  resueltas por quien llama (art. 77.1.b).

## 1. Texto fijado

Art. 77 LIRPF, la cuota líquida autonómica, copiado literalmente de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2704–2723:

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

Art. 73 LIRPF, la cuota íntegra autonómica, copiado literalmente de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2630–2633:

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

Art. 56 LIRPF, apartado 3, copiado literalmente de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`
líneas 2112–2115:

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

Art. 23 bis de la Ley 5/2021, copiado literalmente de `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`
líneas 539–590, en los apartados que usa este ticket:

1\. El mínimo del contribuyente regulado por el artículo 57 de la Ley 35/2006, de 28 de noviembre, será:

a) Con carácter general, 5.790 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.200 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.460 euros anuales.

2\. El mínimo por descendientes regulado por el artículo 58 de la Ley 35/2006, de 28 de noviembre, será:

a) En los supuestos previstos en el apartado 1 del artículo 58 de la Ley 35/2006, de 28 de noviembre:

1.º 2.510 euros anuales por el primer descendiente.

2.º 2.820 euros anuales por el segundo descendiente.

3.º 4.170 euros anuales por el tercer descendiente.

4.º 4.700 euros anuales por el cuarto descendiente y siguientes.

b) Cuando el descendiente sea menor de tres años, el mínimo a que se refiere el apartado a) anterior se aumentará en 2.920 euros anuales.

3\. El mínimo por ascendientes regulado en el artículo 59 de la Ley 35/2006, de 28 de noviembre, será:

a) En el supuesto previsto en el apartado 1 del artículo 59 de la Ley 35/2006, de 28 de noviembre, 1.200 euros anuales.

b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere el apartado a) anterior se aumentará en 1.460 euros anuales.

## 2. Las dos tablas que alimentan el art. 73

Escala autonómica del art. 23 de la Ley 5/2021 (`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`):

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 13.000,00 | 9,50% |
| 13.000,00 | 1.235,00 | 8.100,00 | 12,00% |
| 21.100,00 | 2.207,00 | 14.100,00 | 15,00% |
| 35.200,00 | 4.322,00 | 24.800,00 | 18,50% |
| 60.000,00 | 8.910,00 | En adelante | 22,50% |

Escala del ahorro del art. 76.1.º LIRPF (`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`):

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

Coherencia de la columna «Cuota íntegra», que es la prueba aritmética de que el límite de cada tramo
pertenece al tramo inferior (ADR 003 §1.2.2). Art. 23: 13.000,00 × 9,50 % = 1.235,00; 8.100,00 × 12,00 % =
972,00 y 1.235,00 + 972,00 = 2.207,00; 14.100,00 × 15,00 % = 2.115,00 y 2.207,00 + 2.115,00 = 4.322,00;
24.800,00 × 18,50 % = 4.588,00 y 4.322,00 + 4.588,00 = 8.910,00. Art. 76: 6.000,00 × 9,5 % = 570,00;
44.000,00 × 10,5 % = 4.620,00 y 570,00 + 4.620,00 = 5.190,00; 150.000,00 × 11,5 % = 17.250,00 y 5.190,00 +
17.250,00 = 22.440,00; 100.000,00 × 13,5 % = 13.500,00 y 22.440,00 + 13.500,00 = 35.940,00.

## 3. Convenciones que fijan los valores esperados

1. **El ajuste del art. 56.3 es la diferencia entre el mínimo autonómico y el estatal, con su signo y sin
   recorte.** El precepto dice «incrementados o disminuidos … en los importes … aprobados por la Comunidad
   Autónoma», de modo que la magnitud es la resta de los dos importes legales; la spec congelada la declara
   como «su diferencia es el ajuste del art. 56.3» y fija que no se redondea ni se acota. ADR 003 §4.1
   reserva el recorte a `$0` para las deducciones en cuota y para los supuestos que la ley acota
   expresamente: «Fuera de esos casos el signo se conserva y se ve». Un ajuste negativo sería una
   comunidad con mínimos inferiores a los estatales, supuesto que la letra contempla («disminuidos»)
   aunque Andalucía no lo produzca en 2026.
2. **El ajuste no entra en la cuota líquida.** El mínimo autonómico modula la escala a través de
   `gross_tax_scope` (art. 74.1.2.º LIRPF); `regional_allowance_adjustment` es una salida informativa para
   `Minimo_personal.TotalPersonalAndFamilyAllowance`. Por eso los casos del §4 tienen bases a `$0`: aíslan
   la resta sin fabricar una cuota.
3. **La cuota íntegra autonómica es la suma de las cuotas general y del ahorro** (art. 73), y este *scope*
   la recibe del subscope sin recalcularla. La cuota general es, por el art. 74.1, la escala sobre la base
   liquidable general menos la escala sobre la parte de esa base que corresponde al mínimo autonómico
   (art. 56.2); la cuota del ahorro es la misma resta con la escala del art. 76.
4. **Redondeo por operación de `money`** (`src/core/fiscal_types.catala_en.md` §4 y ADR 003 §3.d): cada
   producto de una escala redondea a céntimos alejándose de cero, la cuota de una escala es la suma de
   importes ya redondeados y la cuota del art. 74 es la resta de dos importes de escala ya redondeados
   (ADR 003 §3.c.2): no hay cadena en `decimal` que arrastrar en ninguna de las dos operaciones.
5. **El 50 % del art. 77.1.a) se lleva en `money`** —la spec congelada declara `internal
   regional_half_of_article_68_deductions content money`, igual que `State_deductions.StateNetTaxLiability`
   del art. 67.1.b), W1-16—, así que redondea una sola vez a céntimos alejándose de cero y el medio céntimo
   sube: `$0.01 × 50 % = 0,005 → $0.01` y `$0.03 × 50 % = 0,015 → $0.02` (ADR 004 §9).
6. **El 50 % no se duplica con el estatal.** El art. 67.1.b) resta el otro 50 % del mismo importe total a
   la cuota íntegra estatal (`State_deductions`, W1-16). Aquí solo se resta la mitad: con `$1,000.00` de
   deducciones del art. 68 la cuota baja `$500.00`, no `$1,000.00`.
7. **Datos fuera de dominio: acotado en `$0` documentado** (ADR 003 §4.1, regla de las deducciones de la
   Oleada 2: «toda deducción en cuota (estatal o autonómica) es una minoración y su importe nunca es
   negativo»). El acotado se aplica **a cada sumando** de `regional_deductions`, que son deducciones una a
   una, y al 50 % de `article_68_2_to_68_5_deductions`. No se aplica a `regional_allowance_adjustment`, que
   no es una deducción (§3.1).
8. **Suelo del art. 77.2.** «no podrá ser negativo» es una regla con su propio supuesto de hecho, no una
   condición negativa de la regla general: se modela con `label` y `exception` (`AGENTS.md` §1.2). La
   frontera del umbral `$0` del backlog se prueba en `-$0.01`, `$0.00` y `$0.01` de cuota antes del suelo
   (§8 y §9).
9. **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2.2): en el límite `u` la cuota es
   exactamente la de la columna «Cuota íntegra» del BOE. Con mínimo autonómico a `$0` la cuota general es
   esa columna sin más, que es lo que usan los casos del §5.
10. **La tabla de los dos mínimos**, cuantía a cuantía: art. 23 bis de la Ley 5/2021 frente a los arts. 57
    a 60 LIRPF. Es la que usa el caso `A2`.

| Mínimo | Andalucía (art. 23 bis) | Estatal (arts. 57 a 60) | Diferencia |
| :--- | ---: | ---: | ---: |
| Contribuyente | 5.790,00 | 5.550,00 | 240,00 |
| Contribuyente > 65 años | +1.200,00 | +1.150,00 | 50,00 |
| Contribuyente > 75 años (adicional) | +1.460,00 | +1.400,00 | 60,00 |
| Descendiente 1.º | 2.510,00 | 2.400,00 | 110,00 |
| Descendiente 2.º | 2.820,00 | 2.700,00 | 120,00 |
| Descendiente 3.º | 4.170,00 | 4.000,00 | 170,00 |
| Descendiente 4.º y siguientes | 4.700,00 | 4.500,00 | 200,00 |
| Descendiente < 3 años (adicional) | +2.920,00 | +2.800,00 | 120,00 |
| Ascendiente | 1.200,00 | 1.150,00 | 50,00 |
| Ascendiente > 75 años (adicional) | +1.460,00 | +1.400,00 | 60,00 |
| Discapacidad del contribuyente (≥ 33 % / ≥ 65 %) | 3.130,00 / 9.390,00 | 3.000,00 / 9.000,00 | 130,00 / 390,00 |
| Gastos de asistencia (adicional) | +3.130,00 | +3.000,00 | 130,00 |
| Discapacidad de ascendientes y descendientes | 3.130,00 / 9.390,00 | 3.000,00 / 9.000,00 | 130,00 / 390,00 |

## 4. Art. 56.3 — el ajuste del mínimo personal y familiar

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Adjustment_General_Minimum:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Adjustment_General_Minimum:
  # A1. Contribuyente menor de 65 años, sin descendientes ni ascendientes.
  # Art. 23 bis.1.a): 5.790,00. Art. 57.1: 5.550,00. 5.790,00 - 5.550,00 = 240,00.
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $240.00
  # Sin bases no hay escala que aplicar: las tres cuotas son $0.00 (arts. 73 y 77).
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Adjustment_Complete_Minimum:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Adjustment_Complete_Minimum:
  # A2. Mínimo completo: contribuyente de 68 años, dos descendientes (el primero de 2
  # años) y un ascendiente de 78 años. Art. 23 bis, cuantía a cuantía:
  #   5.790,00 + 1.200,00 (> 65) = 6.990,00
  #   + 2.510,00 (1.er descendiente) + 2.920,00 (< 3 años) = 12.420,00
  #   + 2.820,00 (2.º descendiente) = 15.240,00
  #   + 1.200,00 (ascendiente) + 1.460,00 (> 75) = 17.900,00
  # Arts. 57 a 60 LIRPF, cuantía a cuantía:
  #   5.550,00 + 1.150,00 = 6.700,00
  #   + 2.400,00 + 2.800,00 = 11.900,00
  #   + 2.700,00 = 14.600,00
  #   + 1.150,00 + 1.400,00 = 17.150,00
  # 17.900,00 - 17.150,00 = 750,00.
  definition result.regional_personal_and_family_allowance equals $17,900.00
  definition result.state_personal_and_family_allowance equals $17,150.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $750.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Adjustment_Zero_Threshold:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Adjustment_Zero_Threshold:
  # A3. Frontera del umbral $0 en el punto exacto: los dos mínimos coinciden.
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
declaration scope Test_Oracle_Andalucia_W2AN12_Adjustment_Plus_One_Cent:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Adjustment_Plus_One_Cent:
  # A4. u + 0,01: el mínimo autonómico excede el estatal en un céntimo.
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
declaration scope Test_Oracle_Andalucia_W2AN12_Adjustment_Minus_One_Cent:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Adjustment_Minus_One_Cent:
  # A5. u - 0,01: el mínimo autonómico queda un céntimo por debajo del estatal.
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
declaration scope Test_Oracle_Andalucia_W2AN12_Adjustment_Negative_Not_Clamped:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Adjustment_Negative_Not_Clamped:
  # A6. Clase de entrada `negative_money`: el art. 56.3 dice «incrementados o
  # disminuidos», así que un mínimo autonómico inferior al estatal produce un ajuste
  # negativo que se conserva, no se acota (ADR 003 §4.1). 5.550,00 - 5.790,00 = -240,00.
  # Acotarlo en $0 falsearía la modulación del mínimo estatal.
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

## 5. Art. 73 — de dónde salen las cuotas íntegras y los límites de la escala del art. 23

Los casos de este apartado aíslan la escala con `regional_personal_and_family_allowance` a `$0.00`: el
mínimo no aporta parte alguna de la base (art. 56.2), de modo que la cuota general es la columna «Cuota
íntegra» del art. 23 sin más y el ajuste del art. 56.3 quedará a `$0.00` mientras los dos mínimos coincidan.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_13000:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_13000:
  # B1. Límite del primer tramo: 13.000,00 x 9,50 % = 1.235,00, la columna del BOE.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $13,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,235.00
  assertion result.regional_net_tax_liability = $1,235.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_13000_Plus_Cent:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_13000_Plus_Cent:
  # B2. u + 0,01 del primer límite: 0,01 x 9,50 % = 0,00095 -> $0.00; el límite
  # pertenece al tramo inferior (ADR 003 §1.2.2) y la cuota no se mueve.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $13,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,235.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_21100:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_21100:
  # B3. Segundo límite: 1.235,00 + 8.100,00 x 12,00 % = 1.235,00 + 972,00 = 2.207,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $21,100.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,207.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_21100_Plus_Cent:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_21100_Plus_Cent:
  # B4. u + 0,01: 0,01 x 15,00 % = 0,0015 -> $0.00 y la cuota sigue en 2.207,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $21,100.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,207.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_35200:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_35200:
  # B5. Tercer límite: 2.207,00 + 14.100,00 x 15,00 % = 2.207,00 + 2.115,00 = 4.322,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $35,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $4,322.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_35200_Plus_Cent:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_35200_Plus_Cent:
  # B6. u + 0,01: 0,01 x 18,50 % = 0,00185 -> $0.00 y la cuota sigue en 4.322,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $35,200.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $4,322.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_60000:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_60000:
  # B7. Último límite de la tabla: 4.322,00 + 24.800,00 x 18,50 % = 4.322,00 +
  # 4.588,00 = 8.910,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $8,910.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_60000_Plus_Cent:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_General_Scale_Limit_60000_Plus_Cent:
  # B8. u + 0,01: el último tramo es «En adelante» al 22,50 %; 0,01 x 22,50 % =
  # 0,00225 -> $0.00 y la cuota sigue en 8.910,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $60,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $8,910.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Savings_Scale_Limit_6000:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Savings_Scale_Limit_6000:
  # B9. Primer límite del ahorro, sin base general y con mínimo a $0,00: la base pasa
  # entera a la escala del art. 76 y 6.000,00 x 9,5 % = 570,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $570.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Savings_Scale_Limit_50000:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Savings_Scale_Limit_50000:
  # B10. Segundo límite del ahorro: 570,00 + 44.000,00 x 10,5 % = 570,00 + 4.620,00 =
  # 5.190,00.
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
declaration scope Test_Oracle_Andalucia_W2AN12_Savings_Scale_Limit_200000:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Savings_Scale_Limit_200000:
  # B11. Tercer límite del ahorro: 5.190,00 + 150.000,00 x 11,5 % = 5.190,00 +
  # 17.250,00 = 22.440,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $200,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $22,440.00
```

## 6. Arts. 73 y 56.2 — el mínimo modula la escala y el art. 75 la aparta

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Gross_Tax_General_Only:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Gross_Tax_General_Only:
  # C1. Liquidación de solo base general con el mínimo del art. 23 bis.1.a).
  # Art. 74.1.1.º: escala de 30.000,00 = 2.207,00 + 8.900,00 x 15,00 % = 2.207,00 +
  # 1.335,00 = 3.542,00.
  # Art. 74.1.2.º: la parte de la base que corresponde al mínimo es 5.790,00 (art. 56.2,
  # párrafo primero) y su escala es 5.790,00 x 9,50 % = 550,05.
  # Cuota general: 3.542,00 - 550,05 = 2.991,95. Sin base del ahorro, el art. 73 suma lo
  # mismo; sin deducciones, la cuota líquida del art. 77 es 2.991,95.
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,991.95
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $2,991.95
  assertion result.regional_allowance_adjustment = $240.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Gross_Tax_Savings_Only:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Gross_Tax_Savings_Only:
  # C2. Sin base general: el art. 56.2, párrafo tercero, manda el mínimo íntegro al
  # ahorro. Escala del ahorro de 10.000,00 = 570,00 + 4.000,00 x 10,5 % = 570,00 + 420,00
  # = 990,00; escala de la parte del mínimo, 5.790,00 x 9,5 % = 550,05.
  # Cuota del ahorro: 990,00 - 550,05 = 439,95; el art. 73 no tiene nada que sumar.
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $439.95
  assertion result.regional_net_tax_liability = $439.95

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Net_Liability_Both_Bases_and_Deductions:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Net_Liability_Both_Bases_and_Deductions:
  # C3. Las dos bases y las dos minoraciones del art. 77.1 en la misma liquidación.
  # El mínimo cabe entero en la general (30.000,00 > 5.790,00), así que no deja parte en
  # el ahorro y su escala se resta una sola vez de la cuota general:
  #   general 3.542,00 - 550,05 = 2.991,95; ahorro 990,00 - 0,00 = 990,00.
  #   Art. 73: 2.991,95 + 990,00 = 3.981,95.
  #   Art. 77.1.a): 1.000,00 x 50 % = 500,00.
  #   Art. 77.1.b): 1.234,56 + 0,44 = 1.235,00.
  #   3.981,95 - 500,00 - 1.235,00 = 2.246,95.
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$1,234.56; $0.44]
  assertion result.regional_general_gross_tax = $2,991.95
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_net_tax_liability = $2,246.95

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Food_Annuities_Art_75:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Food_Annuities_Art_75:
  # C4. Art. 75: anualidades de 6.000,00 < base general de 30.000,00 y sin derecho de los
  # hijos al mínimo por descendientes, así que la escala se aplica por separado.
  #   Anualidades: 6.000,00 x 9,50 % = 570,00.
  #   Resto 24.000,00: 2.207,00 + 2.900,00 x 15,00 % = 2.207,00 + 435,00 = 2.642,00.
  #   Cuantía total: 570,00 + 2.642,00 = 3.212,00.
  #   Minoración: el mínimo de 5.790,00 incrementado en 1.980,00 son 7.770,00, que cabe en
  #   la base; su escala es 7.770,00 x 9,50 % = 738,15.
  #   3.212,00 - 738,15 = 2.473,85.
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,473.85
  assertion result.regional_net_tax_liability = $2,473.85

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Food_Annuities_With_Descendants_Allowance:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Food_Annuities_With_Descendants_Allowance:
  # C5. La misma liquidación que C4 con los hijos con derecho al mínimo por
  # descendientes: el art. 75 no se aplica y rige el art. 74.1, 3.542,00 - 550,05 =
  # 2.991,95. El booleano es la condición negativa que el texto pone al art. 75.
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,991.95

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Food_Annuities_Equal_To_Base:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Food_Annuities_Equal_To_Base:
  # C6. Frontera del art. 75: «cuando el importe de aquellas sea inferior a la base
  # liquidable general». Con anualidades iguales a la base (6.000,00) no se cumple el
  # supuesto y rige el art. 74.1: escala de 6.000,00 = 570,00; escala de la parte del
  # mínimo, 5.790,00 x 9,50 % = 550,05; 570,00 - 550,05 = 19,95.
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $19.95

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Food_Annuities_Minus_One_Cent:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Food_Annuities_Minus_One_Cent:
  # C7. Frontera del art. 75 por abajo: 5.999,99 < 6.000,00, así que la especialidad sí se
  # aplica y la cuota cambia de 19,95 a 0,00.
  #   Anualidades 5.999,99 x 9,50 % = 569,99905 -> 570,00.
  #   Resto 0,01 x 9,50 % = 0,00095 -> 0,00. Cuantía total: 570,00.
  #   Minoración: el mínimo incrementado, 7.770,00, no cabe en la base de 6.000,00 y la
  #   parte que corresponde es la base entera (art. 74.1.2.º); escala de 6.000,00 = 570,00.
  #   570,00 - 570,00 = 0,00, «sin que pueda resultar negativa».
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $5,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
```

## 7. Art. 56.2 — el reparto del mínimo entre las dos bases y el signo de las bases

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Negative_General_Base:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Negative_General_Base:
  # D1. Clase de entrada `negative_money`: base general negativa (arts. 48.a y 50.3
  # LIRPF). Es el supuesto del art. 56.2, párrafo tercero, «cuando no exista base
  # liquidable general»: el mínimo íntegro pasa al ahorro y la cuota general es 0,00.
  #   Ahorro: 990,00 - 550,05 = 439,95.
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $439.95
  assertion result.regional_net_tax_liability = $439.95
  assertion result.regional_allowance_adjustment = $240.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Negative_Savings_Base:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Negative_Savings_Base:
  # D2. Clase de entrada `negative_money`: base del ahorro negativa. La cuota del ahorro
  # es 0,00 y la general no se toca: 3.542,00 - 550,05 = 2.991,95.
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,991.95
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $2,991.95

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Minimum_Split_Between_Bases:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Minimum_Split_Between_Bases:
  # D3. Art. 56.2, párrafo segundo: la base general (2.000,00) es inferior al mínimo
  # (5.790,00), así que el mínimo forma parte de ella por 2.000,00 «y de la base
  # liquidable del ahorro por el resto», 3.790,00.
  #   General: escala de 2.000,00 - escala de 2.000,00 = 190,00 - 190,00 = 0,00.
  #   Ahorro: escala de 10.000,00 = 990,00; escala de 3.790,00 = 3.790,00 x 9,5 % =
  #   360,05; 990,00 - 360,05 = 629,95.
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $629.95
  assertion result.regional_net_tax_liability = $629.95

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Minimum_Exceeds_Both_Bases:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Minimum_Exceeds_Both_Bases:
  # D4. El mínimo (5.790,00) supera también la base del ahorro: el resto que no cabe en la
  # general, 3.790,00, se recorta a la base del ahorro (1.000,00), de modo que la parte
  # del mínimo en cada base es la base entera y las dos cuotas son 0,00.
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.state_personal_and_family_allowance equals $5,550.00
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
declaration scope Test_Oracle_Andalucia_W2AN12_Minimum_Equal_To_General_Base:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Minimum_Equal_To_General_Base:
  # D5. Frontera del art. 56.2 entre sus párrafos primero y segundo: base general igual al
  # mínimo (5.790,00). El mínimo forma parte de la general por su importe entero y la
  # cuota general es escala(5.790,00) - escala(5.790,00) = 550,05 - 550,05 = 0,00; no
  # queda resto para el ahorro.
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $5,790.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_allowance_adjustment = $240.00
```

## 8. Art. 77.1.a) — el 50 % de las deducciones de los apartados 2 a 5 del art. 68

Todos los casos de este apartado aíslan la mitad con la misma liquidación: base general de `$20,000.00`,
mínimo autonómico y estatal a `$0.00`, sin base del ahorro y sin deducciones autonómicas. La cuota íntegra
es la del art. 74.1.1.º, `1.235,00 + 7.000,00 × 12,00 % = 1.235,00 + 840,00 = 2.075,00`, y con el mínimo a
`$0.00` el art. 74.1.2.º no resta nada.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Half_Plain:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Half_Plain:
  # E1. 1.000,00 x 50 % = 500,00; 2.075,00 - 500,00 = 1.575,00. La cuota no cae a
  # 1.075,00 porque el otro 50 % lo resta el art. 67.1.b) a la cuota íntegra estatal.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,075.00
  assertion result.regional_net_tax_liability = $1,575.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Half_Zero:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Half_Zero:
  # E2. Frontera del umbral $0 en el punto exacto: sin deducciones del art. 68 no hay
  # mitad que restar y la cuota íntegra queda íntegra.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,075.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Half_One_Cent:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Half_One_Cent:
  # E3. Un céntimo de deducciones: medio céntimo de mitad. 0,01 x 50 % = 0,005 y el
  # `money` redondea alejándose de cero -> 0,01; la cuota baja a 2.075,00 - 0,01 =
  # 2.074,99. Arrastrar la mitad en `decimal` daría 2.074,995 y la cuota caería del lado
  # del redondeo final: el caso fija que la mitad es un importe legal en `money`
  # (ADR 004 §9).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,074.99

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Half_Three_Cents:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Half_Three_Cents:
  # E4. 0,03 x 50 % = 0,015 -> 0,02 (medio céntimo al alza); 2.075,00 - 0,02 = 2.074,98.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,074.98

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Half_Cent_With_Cents:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Half_Cent_With_Cents:
  # E5. El medio céntimo con céntimos en el importe: 100,01 x 50 % = 50,005 -> 50,01;
  # 2.075,00 - 50,01 = 2.024,99. Truncar daría 50,00 y 2.025,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $100.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,024.99

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Half_Odd_Total:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Half_Odd_Total:
  # E6. Agregado impar de céntimos: 1.001,00 x 50 % = 500,50 exacto, sin redondeo;
  # 2.075,00 - 500,50 = 1.574,50.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,001.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,574.50

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Half_Negative_Deductions:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Half_Negative_Deductions:
  # E7. Clase de entrada `negative_money`: un importe de deducciones fuera de dominio no
  # puede aumentar la cuota. La mitad se acota en $0 (ADR 003 §4.1) y la cuota queda en
  # 2.075,00; sin el acotado, -1.000,00 x 50 % = -500,00 la subiría a 2.575,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,075.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Half_Leaves_One_Cent:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Half_Leaves_One_Cent:
  # E8. u - 0,01 del umbral $0 sobre la cuota antes del suelo: 4.149,98 x 50 % =
  # 2.074,99 y 2.075,00 - 2.074,99 = 0,01, que no se acota.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $4,149.98
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Half_Exhausts_Liability:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Half_Exhausts_Liability:
  # E9. u del umbral $0: la mitad tiene que valer 2.075,00, de modo que el agregado es
  # 4.150,00 (4.150,00 x 50 % = 2.075,00). Cuota antes del suelo 0,00 y con el suelo 0,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $4,150.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Half_Exceeds_Liability_By_Cent:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Half_Exceeds_Liability_By_Cent:
  # E10. u + 0,01: 4.150,02 x 50 % = 2.075,01, cuota antes del suelo -0,01 y el art. 77.2
  # la deja en 0,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $4,150.02
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Half_Far_Above_Liability:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Half_Far_Above_Liability:
  # E11. Deducciones muy por encima de la cuota: 10.000,00 x 50 % = 5.000,00; cuota antes
  # del suelo 2.075,00 - 5.000,00 = -2.925,00 y el art. 77.2 la deja en 0,00. Las
  # deducciones no generan devolución en la cuota líquida autonómica.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $10,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00
```

## 9. Art. 77.1.b) — la lista de deducciones autonómicas

La misma liquidación aislada del §8 (cuota íntegra de `$2,075.00`, sin mitad del art. 68) sirve aquí para
probar la suma de la lista, el suelo por sumando y las dos clases de entrada de la lista.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Regional_Empty_List:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Regional_Empty_List:
  # F1. Clase de entrada `empty_and_singleton_list`, lista vacía: el contribuyente no
  # aplica ninguna deducción autonómica y la cuota líquida es la íntegra.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,075.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Regional_Singleton_List:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Regional_Singleton_List:
  # F2. Clase de entrada `empty_and_singleton_list`, lista de un solo elemento: una
  # deducción de 500,00 y la cuota 2.075,00 - 500,00 = 1.575,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$500.00]
  assertion result.regional_net_tax_liability = $1,575.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Regional_Several_Deductions:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Regional_Several_Deductions:
  # F3. Tres deducciones autonómicas: 250,00 + 300,00 + 105,00 = 655,00;
  # 2.075,00 - 655,00 = 1.420,00. La suma de la lista es exacta y el orden no altera el
  # resultado.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$250.00; $300.00; $105.00]
  assertion result.regional_net_tax_liability = $1,420.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Regional_Negative_Deduction_Clamped:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Regional_Negative_Deduction_Clamped:
  # F4. Clase de entrada `negative_money`: una deducción autonómica fuera de dominio
  # (-250,00) se acota en $0 (ADR 003 §4.1) y la cuota queda en 2.075,00; sin el acotado
  # la resta de -250,00 la subiría a 2.325,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00]
  assertion result.regional_net_tax_liability = $2,075.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Regional_Mixed_List_Clamped_Per_Item:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Regional_Mixed_List_Clamped_Per_Item:
  # F5. El acotado es por sumando y no por el total: -250,00 aporta 0,00 y 100,00 aporta
  # 100,00, así que se restan 100,00 y la cuota es 1.975,00. Acotar la suma daría
  # 100,00 - 250,00 = -150,00 -> 0,00 y la cuota quedaría en 2.075,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00; $100.00]
  assertion result.regional_net_tax_liability = $1,975.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Regional_Leaves_One_Cent:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Regional_Leaves_One_Cent:
  # F6. u - 0,01 del umbral $0: deducciones de 2.074,99 y cuota 0,01.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$2,074.99]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Regional_Exhausts_Liability:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Regional_Exhausts_Liability:
  # F7. u del umbral $0: las deducciones agotan la cuota exactamente (2.075,00) y el
  # art. 77.2 no tiene nada que recortar.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$2,075.00]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Regional_Exceeds_Liability_By_Cent:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Regional_Exceeds_Liability_By_Cent:
  # F8. u + 0,01: 2.075,01 de deducciones dejan la cuota antes del suelo en -0,01, que el
  # art. 77.2 lleva a 0,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$2,075.01]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Andalucia_W2AN12_Both_Letters_Combined:
  output result scope Andalucia_tax_liability.AndaluciaTaxLiability

scope Test_Oracle_Andalucia_W2AN12_Both_Letters_Combined:
  # F9. Las dos letras del art. 77.1 a la vez: 500,00 de la letra a) (1.000,00 x 50 %) y
  # 500,00 de la b) (400,00 + 100,00); 2.075,00 - 500,00 - 500,00 = 1.075,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$400.00; $100.00]
  assertion result.regional_net_tax_liability = $1,075.00
```
