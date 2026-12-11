> Using Asturias_rent_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AS-07 Arrendamiento de la vivienda habitual (art. 7) y gastos derivados del arrendamiento de viviendas (art. 14 quindecies)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §2, fase 4). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que el módulo o la especificación congelada están mal, y se escala con el cierre JSON
del ticket.

Texto fijado: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (BOE-A-2015-945, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), artículo **7** (líneas 323-347) y artículo **14
quindecies** (líneas 757-763). Para la comprobación del cuadro de la escala autonómica, el artículo
**2** (líneas 172-187). La interfaz que se prueba es la `catala-metadata` congelada por el Planner
en `docs/wave2_backlog/asturias.json`, con huella
`5959f33fbe8f0aad19a8b3c487422e479f4efa7ce12b2071ead9f055e43b1c95`.

## 0. Texto de los dos artículos (cita literal)

### Artículo 7. Deducción por arrendamiento de vivienda habitual.

1\. El contribuyente podrá deducirse el 10 por ciento de las cantidades satisfechas en el período impositivo por arrendamiento de la vivienda habitual, con un máximo de 500 euros y siempre que la base imponible no exceda de 35.000 euros en tributación individual ni de 45.000 euros en tributación conjunta.

2\. Siempre que la base imponible no exceda de 35.000 euros en tributación individual ni de 45.000 euros en tributación conjunta, el porcentaje de deducción será del 30 por ciento con el límite de 1.500 euros en caso de arrendamiento de vivienda habitual por contribuyentes con residencia en concejos en riesgo de despoblamiento o en crisis demográfica, así clasificados según lo dispuesto en el Decreto 83/2025, de 23 de junio, por el que establece la zonificación demográfica y se regula el Indicador Sintético de Estado Demográfico del Principado de Asturias.

3\. El porcentaje de deducción será del 30 por ciento con el límite de 1.500 euros en caso de arrendamiento de vivienda habitual por jóvenes de hasta 35 años, familias numerosas, familias monoparentales y mujeres víctimas de violencia de género, cualquiera que sea la ubicación del inmueble, siempre que la base imponible no exceda de 35.000 euros en tributación individual ni de 45.000 euros en tributación conjunta.

4\. **(Suprimido)**

5\. Las condiciones necesarias para la consideración de familia numerosa y su clasificación por categorías se determinarán con arreglo a lo establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

6\. A los efectos de la presente deducción, se consideran miembros de familias monoparentales a las unidades familiares que cumplan los requisitos previstos en el artículo 12.

7\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto de los mismos bienes para un mismo período impositivo, el importe máximo de la deducción se prorrateará entre ellos por partes iguales, aplicándose el beneficio fiscal únicamente en la declaración de aquéllos que cumplan las condiciones establecidas para ser beneficiarios de la misma.

### Artículo 14 quindecies. Deducción por gastos derivados del arrendamiento de viviendas.

Los contribuyentes que obtengan rendimientos del capital inmobiliario por el arrendamiento de viviendas, cuando su destino sea el de vivienda habitual del arrendatario, siempre y cuando correspondan a arrendamientos retribuidos a precios con sostenibilidad social, podrán deducirse el importe de las cantidades satisfechas en el ejercicio por gastos de conservación y reparación, la formalización de contratos de arrendamiento, primas de seguros por daños e impagos y la obtención de certificados de eficiencia energética vinculados con tales arrendamientos, con un límite de deducción de 500 euros anuales.

Se considerará que el arrendamiento de vivienda habitual se retribuye a precios con sostenibilidad en virtud de lo previsto en la normativa del Principado de Asturias a estos efectos.

## 1. Convenciones con las que se fijan los valores esperados

1. **«no exceda de» U** → `suma <= U` (ADR 003 §1.1, fila «no supere / no exceda»). Así, 35.000,00 €
   en individual y 45.000,00 € en conjunta **sí** cumplen el requisito, y 35.000,01 / 45.000,01 no.
2. **La base imponible es la suma de las dos bases.** El art. 7 la nombra sin descomponerla y la
   metadata congelada recibe `general_tax_base` y `savings_tax_base`: se compara la **suma**, igual
   que el Manual de la AEAT hace con las casillas [0435] y [0460] para las demás deducciones
   asturianas (ADR 007 §7). Una base del ahorro negativa resta, porque su signo se conserva
   (ADR 003 §4.1).
3. **Un solo redondeo al céntimo, mitad al alza** (ADR 003 §3.d.1). La cadena
   `porcentaje × cantidades ÷ contribuyentes` se arrastra exacta y se convierte a `money` una sola
   vez; no se redondea el producto antes de prorratear. Por eso el tope se compara con el importe
   **sin redondear**: 4.999,99 × 10 % = 499,999 se compara con 500,00 y da 500,00, no 499,99.
4. **El tope del art. 7 se aplica antes de prorratear.** El apartado 7 manda prorratear «el importe
   máximo de la deducción»: `min(porcentaje × cantidades, tope) ÷ contribuyentes`, no
   `min(porcentaje × cantidades ÷ contribuyentes, tope)`. Los casos de §9 lo discriminan.
5. **Los importes intermedios son importes legales y viven en `money`**: las cantidades satisfechas
   y los dos topes (500,00 y 1.500,00). El porcentaje y el prorrateo son `decimal`, de modo que el
   único redondeo del resultado es el final (ADR 003 §3.c.1).
6. **Suelo en `$0.00` en toda deducción.** Una cantidad satisfecha o un gasto negativos son datos
   fuera de dominio del llamador y la deducción, que minora la cuota, no puede ser negativa
   (ADR 003 §4.1).
7. **Divisor a salvo de cero.** `taxpayers_sharing_deduction` se acota en `Integer.max of (n, 1)`:
   un cero o un negativo se comportan como un solo contribuyente con derecho. La convención ya está
   fijada en los Oracle de la Oleada 2 (p. ej.
   `test_andalucia_birth_and_adoption_deductions_oracle.catala_en.md:486-487`, donde `0` da el
   importe entero).
8. **Los hechos que la metadata no recibe son del llamador** (ADR 003 §4.2): la residencia en
   concejo en riesgo de despoblamiento la clasifica el Decreto 83/2025, la edad o el colectivo del
   art. 7.3 los resuelve el art. 9 LIRPF con el Manual de Renta 2025 (el año en que se cumplen los
   36 años entra en `enhanced_rate_condition_met`), y el precio con sostenibilidad social lo fija la
   normativa del Principado. Este fichero no puede probar esas condiciones, solo su efecto, que es
   lo que afirman las dos entradas booleanas.

## 2. Comprobaciones del cuadro legal, hechas a mano

### 2.1 Los tres supuestos del art. 7 y el tope de cada uno

| Supuesto | Porcentaje | Tope | Casos |
| :--- | ---: | ---: | :--- |
| art. 7.1, regla general | 10 % | `$500.00` | §3, §4 y §12 |
| art. 7.2, concejo en riesgo de despoblamiento | 30 % | `$1,500.00` | §5, §6 y §9 |
| art. 7.3, edad o colectivo | 30 % | `$1,500.00` | §5, §6 y §9 |

Los tres exigen la misma base imponible (35.000,00 / 45.000,00), luego el módulo tiene **una**
condición de renta y **dos** consecuencias (porcentaje y tope) encadenadas. Que el 10 % y el 30 %
se distingan en el importe, no solo en el nombre: 4.000,00 de cantidades dan 400,00 por el art. 7.1
y 1.200,00 por el art. 7.2 o el 7.3.

### 2.2 Fronteras de los topes, calculadas a mano

| Tope | Se alcanza con | u − 0,01 de esa cantidad | u | u + 0,01 |
| ---: | ---: | ---: | ---: | ---: |
| `$500.00` al 10 % | 5.000,00 | 4.999,99 → 499,999 → `$500.00` | 5.000,00 → 500,000 → `$500.00` | 5.000,01 → acotado → `$500.00` |
| `$1,500.00` al 30 % | 5.000,00 | 4.999,99 → 1.499,997 → `$1,500.00` | 5.000,00 → 1.500,000 → `$1,500.00` | 5.000,01 → acotado → `$1,500.00` |

La frontera que discrimina el producto de las dos filas está en 4.999,90 (499,99 y 1.499,97) frente
a 4.999,99: ese céntimo lo produce el redondeo, no la acotación, y por eso los dos casos están en el
fichero (§4 y §6).

### 2.3 Fronteras de los umbrales de base imponible

| Umbral | Modo | u − 0,01 | u | u + 0,01 |
| ---: | :--- | ---: | ---: | ---: |
| `$35,000.00` | Individual | 34.999,99 → aplica | 35.000,00 → aplica | 35.000,01 → no aplica |
| `$45,000.00` | Joint | 44.999,99 → aplica | 45.000,00 → aplica | 45.000,01 → no aplica |

Los umbrales son exclusivos por modo: 40.000,00 en individual no da derecho (§7.6) y 35.000,01 en
conjunta sí (§8.4). La suma se prueba repartida entre las dos bases (§7.4, §7.5) y concentrada en
una (§7.1 a §7.3), para que una implementación que compare una sola base falle.

### 2.4 Coherencia de la columna «Cuota íntegra» del art. 2 (ADR 007 §5)

La escala autonómica de la base liquidable general es la del art. 2 del Decreto Legislativo 2/2014,
transcrita en `sources/ccaa/2026/asturias/BOE-A-2015-945.md:176-186`. El límite pertenece al tramo
inferior (ADR 003 §1.2) y cada fila de la columna «Cuota íntegra» se comprueba acumulando el
producto exacto del tramo anterior:

| Base liquidable — Hasta | Cuota íntegra del BOE | Comprobación acumulada exacta | Cierra |
| ---: | ---: | :--- | :--- |
| 12.450,00 | 1.120,50 | 12.450,00 × 9,00 % = 1.120,50 | sí |
| 17.707,20 | 1.751,36 | 1.120,50 + 5.257,20 × 12,00 % = 1.120,50 + 630,864 = 1.751,364 → 1.751,36 | sí |
| 33.007,20 | 3.893,36 | 1.751,364 + 15.300,00 × 14,00 % = 1.751,364 + 2.142,00 = 3.893,364 → 3.893,36 | sí |
| 53.407,20 | 7.810,16 | 3.893,364 + 20.400,00 × 19,20 % = 3.893,364 + 3.916,80 = 7.810,164 → 7.810,16 | sí |
| 70.000,00 | 11.377,62 | 7.810,164 + 16.592,80 × 21,50 % = 7.810,164 + 3.567,452 = 11.377,616 → 11.377,62 | sí, con **un** redondeo del acumulado |
| 90.000,00 | 15.877,62 | 11.377,616 + 20.000,00 × 22,50 % = 11.377,616 + 4.500,00 = 15.877,616 → 15.877,62 | sí |
| 175.000,00 | 37.127,62 | 15.877,616 + 85.000,00 × 25,00 % = 15.877,616 + 21.250,00 = 37.127,616 → 37.127,62 | sí |

**Divergencia de redondeo decidida en el ADR 007 §5, que manda sobre este fichero.** La cuota de la
escala se calcula con `Fiscal_math.ProgressiveScale`, que suma los productos **ya redondeados** por
tramo (ADR 003 §3.c.2: el producto de un tramo es él mismo un importe legal). Con
`general_taxable_base = $70,000.00` la suma es 1.120,50 + 630,86 + 2.142,00 + 3.916,80 + 3.567,45 =
**11.377,61**, un céntimo por debajo de la columna del BOE (11.377,62). Los casos que lo fijan, y que
este Oracle **no puede deducir de la columna publicada**, son:

| Base liquidable general | Modelo (`ProgressiveScale`) | Columna del BOE | Diferencia |
| ---: | ---: | ---: | ---: |
| 12.450,00 | 1.120,50 | 1.120,50 | 0,00 |
| 17.707,20 | 1.120,50 + 630,86 = 1.751,36 | 1.751,36 | 0,00 |
| 33.007,20 | 1.751,36 + 2.142,00 = 3.893,36 | 3.893,36 | 0,00 |
| 53.407,20 | 3.893,36 + 3.916,80 = 7.810,16 | 7.810,16 | 0,00 |
| 70.000,00 | 11.377,61 | 11.377,62 | −0,01 |
| 90.000,00 | 11.377,61 + 4.500,00 = 15.877,61 | 15.877,62 | −0,01 |
| 175.000,00 | 15.877,61 + 21.250,00 = 37.127,61 | 37.127,62 | −0,01 |
| 20.000,00 | 1.120,50 + 630,86 + 320,99 = 2.072,35 | acumulado exacto 2.072,356 → 2.072,36 | −0,01 |

**Por qué estos casos no se ejecutan aquí.** Ninguno de los dos *scopes* de este ticket recibe una
cuota íntegra ni una base liquidable: el art. 7 compara **base imponible** con un umbral y el art. 14
quindecies acota un gasto, de modo que la escala del art. 2 no está en la cadena de ninguno de los
dos. La escala es del ticket `W2-AS-01` (`Asturias_scale.AsturiasGeneralScale`), y en esta base su
módulo es todavía el esqueleto congelado —declara los `output` y no tiene ni una `definition`—, así
que asentar aquí una aserción sobre él ataría este fichero a un ticket que se cierra en paralelo y
lo pondría en rojo por una razón ajena: el valor esperado correcto (11.377,61) queda fijado en la
tabla de arriba y es caso obligatorio del Oracle de `W2-AS-01`, no de este.

## 3. Art. 7.1 — regla general del 10 %, sin que muerda el tope

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_General_Ten_Percent:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_General_Ten_Percent:
  # Art. 7.1, regla general: 10 % de 1.000,00 = 100,00. Base imponible 0,00 + 0,00
  # = 0,00, muy por debajo de 35.000,00. No hay tope ni prorrateo.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_General_Small:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_General_Small:
  # Art. 7.1: 10 % de 300,00 = 30,00.
  definition result.rent_paid equals $300.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $30.00
```

## 4. Art. 7.1 — tope de `$500.00` en el 10 %

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Cap500_Below_One_Cent:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Cap500_Below_One_Cent:
  # u - 0,01 de la cantidad que alcanza el tope: 4.999,99 × 10 % = 499,999, que
  # redondea al alza a 500,00. El tope no llega a morder: el céntimo sale del
  # redondeo, y por eso el caso siguiente (4.999,90 → 499,99) también está.
  definition result.rent_paid equals $4,999.99
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Cap500_Last_Cent_Of_Product:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Cap500_Last_Cent_Of_Product:
  # Un céntimo más abajo: 4.999,90 × 10 % = 499,990 → 499,99. Es el caso que
  # prueba que la frontera del producto está un céntimo por debajo del tope.
  definition result.rent_paid equals $4,999.90
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $499.99
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Cap500_At:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Cap500_At:
  # u del tope: 5.000,00 × 10 % = 500,00 exacto, igual al máximo del art. 7.1.
  definition result.rent_paid equals $5,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Cap500_Over_One_Cent:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Cap500_Over_One_Cent:
  # u + 0,01: 5.000,01 × 10 % = 500,001, acotado por el máximo de 500 euros.
  definition result.rent_paid equals $5,000.01
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Cap500_Bites:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Cap500_Bites:
  # El tope mordiendo de verdad: 20.000,00 × 10 % = 2.000,00 → 500,00.
  definition result.rent_paid equals $20,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $500.00
```

## 5. Arts. 7.2 y 7.3 — el 30 % y sus dos hechos habilitantes

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Enhanced_By_Condition:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Enhanced_By_Condition:
  # Art. 7.3 (joven de hasta 35 años, familia numerosa, monoparental o mujer
  # víctima de violencia de género: es lo que afirma la entrada). 30 % de
  # 3.000,00 = 900,00; la misma cantidad por el art. 7.1 daría 300,00.
  definition result.rent_paid equals $3,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Depopulation_Branch:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Depopulation_Branch:
  # Art. 7.2 (concejo en riesgo de despoblamiento o en crisis demográfica):
  # 30 % de 4.000,00 = 1.200,00.
  definition result.rent_paid equals $4,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Enhanced_Branch_Same_Rate:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Enhanced_Branch_Same_Rate:
  # Art. 7.3 con las mismas cantidades que el caso anterior: los dos supuestos
  # dan el mismo porcentaje y el mismo límite, luego 30 % de 4.000,00 = 1.200,00.
  definition result.rent_paid equals $4,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Both_Facts_Same_Amount:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Both_Facts_Same_Amount:
  # Los dos hechos a la vez no acumulan nada: el art. 7.2 y el 7.3 dan el mismo
  # 30 % con el mismo límite de 1.500 euros. 30 % de 1.000,00 = 300,00.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_General_Rate_Contrast:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_General_Rate_Contrast:
  # Mismos 4.000,00 que los dos casos del 30 %, sin ningún hecho habilitante:
  # art. 7.1, 10 % de 4.000,00 = 400,00. Prueba que el porcentaje es 10 y no 30
  # cuando no concurre el art. 7.2 ni el art. 7.3.
  definition result.rent_paid equals $4,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Enhanced_Tiny:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Enhanced_Tiny:
  # El 30 % sobre una cantidad mínima: 30 % de 1,00 = 0,30, sin tope.
  definition result.rent_paid equals $1.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.30
```

## 6. Arts. 7.2 y 7.3 — tope de `$1,500.00` en el 30 %

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Cap1500_Last_Cent_Of_Product:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Cap1500_Last_Cent_Of_Product:
  # Art. 7.3: 4.999,90 × 30 % = 1.499,970 → 1.499,97. El tope no muerde: es la
  # frontera del producto, un céntimo por debajo de 1.500,00.
  definition result.rent_paid equals $4,999.90
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,499.97
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Cap1500_Below_One_Cent:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Cap1500_Below_One_Cent:
  # u - 0,01 de la cantidad que alcanza el tope: 4.999,99 × 30 % = 1.499,997,
  # que redondea a 1.500,00 sin que el tope llegue a morder.
  definition result.rent_paid equals $4,999.99
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Cap1500_At:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Cap1500_At:
  # u del tope: 5.000,00 × 30 % = 1.500,00 exacto, el límite del art. 7.2 y 7.3.
  definition result.rent_paid equals $5,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Cap1500_Over_One_Cent:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Cap1500_Over_One_Cent:
  # u + 0,01: 5.000,01 × 30 % = 1.500,003, acotado en 1.500,00.
  definition result.rent_paid equals $5,000.01
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Cap1500_Bites_Depopulation_Branch:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Cap1500_Bites_Depopulation_Branch:
  # El tope mordiendo por la rama del art. 7.2: 12.000,00 × 30 % = 3.600,00 →
  # 1.500,00.
  definition result.rent_paid equals $12,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,500.00
```

## 7. Umbral de `$35,000.00` en tributación individual

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Income_Individual_Below_One_Cent:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Income_Individual_Below_One_Cent:
  # u - 0,01 en una sola base: 34.999,99 + 0,00 = 34.999,99 no excede de
  # 35.000,00. 10 % de 1.000,00 = 100,00.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Income_Individual_At:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Income_Individual_At:
  # u: 35.000,00 + 0,00 = 35.000,00 exacto. «No exceda de» incluye el valor
  # exacto (ADR 003 §1.1). 10 % de 1.000,00 = 100,00.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Income_Individual_Over_One_Cent:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Income_Individual_Over_One_Cent:
  # u + 0,01: 35.000,01 excede el umbral de la individual y no hay deducción,
  # aunque las cantidades satisfechas sean las mismas de los dos casos previos.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Income_Individual_Sum_At:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Income_Individual_Sum_At:
  # La suma repartida entre las dos bases: 20.000,00 + 14.999,99 = 34.999,99.
  # 10 % de 1.000,00 = 100,00.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $14,999.99
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Income_Individual_Sum_Over_One_Cent:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Income_Individual_Sum_Over_One_Cent:
  # 20.000,00 + 15.000,01 = 35.000,01: ninguna de las dos bases excede por sí
  # sola los 35.000,00 y la suma sí. Sin deducción.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Individual_No_Joint_Extension:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Individual_No_Joint_Extension:
  # 40.000,00 + 0,00 en declaración INDIVIDUAL: por debajo del umbral de la
  # conjunta (45.000,00) y por encima del de la individual. El umbral de la
  # conjunta no se extiende a la individual: sin deducción.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Individual_Limit_Cuts_Thirty_Percent:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Individual_Limit_Cuts_Thirty_Percent:
  # El art. 7.3 repite la condición de base imponible: 40.000,00 en individual
  # no da derecho ni al 30 % ni a los 1.500,00. Sin deducción.
  definition result.rent_paid equals $3,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Income_Negative_Savings_At_Limit:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Income_Negative_Savings_At_Limit:
  # El signo de la base del ahorro se conserva (ADR 003 §4.1) y la suma es la
  # que se compara: 40.000,00 + (-5.000,00) = 35.000,00, justo en el umbral de
  # la individual → 10 % de 1.000,00 = 100,00.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $100.00
```

## 8. Umbral de `$45,000.00` en tributación conjunta

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Income_Joint_Below_One_Cent:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Income_Joint_Below_One_Cent:
  # u - 0,01 en conjunta: 30.000,00 + 14.999,99 = 44.999,99. 10 % de 1.000,00.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $14,999.99
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Income_Joint_At:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Income_Joint_At:
  # u: 30.000,00 + 15.000,00 = 45.000,00 exacto, que sí cumple.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Income_Joint_Over_One_Cent:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Income_Joint_Over_One_Cent:
  # u + 0,01: 30.000,00 + 15.000,01 = 45.000,01 excede el umbral de la conjunta.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Joint_Above_Individual_Limit:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Joint_Above_Individual_Limit:
  # 20.000,00 + 15.000,01 = 35.000,01: supera el umbral de la individual y está
  # muy por debajo del de la conjunta. Es el caso que prueba que la rama de la
  # conjunta usa 45.000,00: 10 % de 1.000,00 = 100,00.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Joint_Limit_Thirty_Percent_At:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Joint_Limit_Thirty_Percent_At:
  # El umbral de 45.000,00 vale también para el art. 7.3: 40.000,00 + 5.000,00 =
  # 45.000,00 exacto → 30 % de 3.000,00 = 900,00.
  definition result.rent_paid equals $3,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Joint_Limit_Thirty_Percent_Over:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Joint_Limit_Thirty_Percent_Over:
  # 40.000,00 + 5.000,01 = 45.000,01 en conjunta y con el art. 7.3: sin
  # deducción por la condición de base imponible.
  definition result.rent_paid equals $3,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Joint_Depopulation_Negative_Savings:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Joint_Depopulation_Negative_Savings:
  # 40.000,00 + (-5.000,00) = 35.000,00 en conjunta (el umbral es 45.000,00, así
  # que sobra margen) y por el art. 7.2: 30 % de 1.000,00 = 300,00.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $300.00
```

## 9. Art. 7.7 — prorrateo por partes iguales del importe máximo

El apartado 7 prorratea **el importe máximo de la deducción**: primero se acota en el tope del
apartado 1, 2 o 3 y después se divide entre los contribuyentes con derecho. Los dos primeros casos
discriminan las dos lecturas: con 20.000,00 de cantidades y dos contribuyentes, acotar antes de
repartir da 250,00 por cabeza, y repartir antes de acotar daría 500,00.

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Sharing_Two_Taxpayers_Cap_First:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Sharing_Two_Taxpayers_Cap_First:
  # 20.000,00 × 10 % = 2.000,00 → tope 500,00 → ÷ 2 = 250,00 por contribuyente.
  # La suma de las dos declaraciones no supera el máximo legal del art. 7.1.
  definition result.rent_paid equals $20,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.rent_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Sharing_Three_Taxpayers_Cap_First:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Sharing_Three_Taxpayers_Cap_First:
  # 500,00 ÷ 3 = 166,6666… → 166,67 con un solo redondeo al céntimo.
  definition result.rent_paid equals $20,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.rent_deduction = $166.67
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Sharing_Seven_Taxpayers_Cap1500:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Sharing_Seven_Taxpayers_Cap1500:
  # Con el tope del 30 %: 12.000,00 × 30 % = 3.600,00 → 1.500,00 ÷ 7 =
  # 214,2857… → 214,29.
  definition result.rent_paid equals $12,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.rent_deduction = $214.29
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Sharing_Half_Cent_Up:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Sharing_Half_Cent_Up:
  # Mitad exacta de céntimo en el reparto: 500,00 ÷ 32 = 15,625, que redondea al
  # alza a 15,63 (ADR 003 §3.d.1). Si el módulo dividiera en `money` dos veces o
  # truncara, daría 15,62.
  definition result.rent_paid equals $20,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 32
  assertion result.rent_deduction = $15.63
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Sharing_Cap1500_Three_Taxpayers:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Sharing_Cap1500_Three_Taxpayers:
  # 1.500,00 ÷ 3 = 500,00 exacto: el reparto puede volver a dar el tope del
  # art. 7.1 sin superar el del art. 7.2.
  definition result.rent_paid equals $12,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Sharing_No_Cap_Four_Taxpayers:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Sharing_No_Cap_Four_Taxpayers:
  # Sin que muerda el tope: 2.000,00 × 10 % = 200,00 ÷ 4 = 50,00.
  definition result.rent_paid equals $2,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.rent_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Sharing_Thirty_Percent_Six_Taxpayers:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Sharing_Thirty_Percent_Six_Taxpayers:
  # 1.000,00 × 30 % = 300,00 ÷ 6 = 50,00.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 6
  assertion result.rent_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Sharing_Joint_Four_Taxpayers:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Sharing_Joint_Four_Taxpayers:
  # En tributación conjunta el prorrateo del art. 7.7 sigue siendo por partes
  # iguales y del importe máximo: 12.000,00 × 30 % = 3.600,00 → 1.500,00 ÷ 4 =
  # 375,00.
  definition result.rent_paid equals $12,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.rent_deduction = $375.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Sharing_One_Taxpayer_Explicit:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Sharing_One_Taxpayer_Explicit:
  # Un solo contribuyente con derecho: el reparto por 1 no cambia nada.
  # 3.000,00 × 30 % = 900,00.
  definition result.rent_paid equals $3,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $900.00
```

## 10. Clase `zero_divisor` — `taxpayers_sharing_deduction` en `0` y negativo

El único divisor del art. 7 es el número de contribuyentes con derecho. Se blinda con
`Integer.max of (n, 1)`: un cero es un dato fuera de dominio del llamador y se comporta como un
solo contribuyente, que es la convención ya fijada en los Oracle de la Oleada 2.

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Sharing_Zero_Divisor:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Sharing_Zero_Divisor:
  # zero_divisor: 0 contribuyentes se trata como 1 y no divide por cero.
  # 1.000,00 × 10 % = 100,00.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Sharing_Zero_Divisor_With_Cap:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Sharing_Zero_Divisor_With_Cap:
  # zero_divisor con el tope mordiendo: 20.000,00 × 10 % = 2.000,00 → 500,00 sin
  # dividir por cero.
  definition result.rent_paid equals $20,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Sharing_Zero_Divisor_Cap1500:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Sharing_Zero_Divisor_Cap1500:
  # zero_divisor con el tope de 1.500,00: 12.000,00 × 30 % → 1.500,00.
  definition result.rent_paid equals $12,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.rent_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Sharing_Negative_Count:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Sharing_Negative_Count:
  # Un número negativo de contribuyentes es un dato fuera de dominio: se acota
  # con Integer.max of (n, 1) y vale 1. 1.000,00 × 30 % = 300,00.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.rent_deduction = $300.00
```

## 11. Clase `negative_money` y suelo en `$0.00`

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Negative_Rent_Paid:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Negative_Rent_Paid:
  # negative_money en las cantidades satisfechas: -1.000,00 × 10 % = -100,00, y
  # una deducción en cuota nunca es negativa (ADR 003 §4.1) → $0.00.
  definition result.rent_paid equals -$1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Negative_Rent_Paid_Enhanced:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Negative_Rent_Paid_Enhanced:
  # El mismo caso por la rama del 30 % y con dos contribuyentes:
  # -1.000,00 × 30 % = -300,00, ÷ 2 = -150,00 → acotado en $0.00.
  definition result.rent_paid equals -$1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Negative_General_Base:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Negative_General_Base:
  # Una base imponible general negativa no es superior al umbral: -5.000,00 +
  # 0,00 = -5.000,00 <= 35.000,00, así que la deducción se aplica entera:
  # 10 % de 1.000,00 = 100,00. El signo de la base se conserva y se compara con
  # el umbral, no se recorta a $0 (ADR 003 §4.1).
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Negative_Base_Large:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Negative_Base_Large:
  # Pérdida grande del ejercicio: -50.000,00 tampoco excede de 35.000,00.
  # 10 % de 1.000,00 = 100,00.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals -$50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $100.00
```

## 12. `$0`, `$0.01` y el valor exacto de los umbrales en la entrada

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Zero_Paid:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Zero_Paid:
  # $0 de cantidades satisfechas: 10 % de 0,00 = 0,00, sin base de deducción.
  definition result.rent_paid equals $0.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_One_Cent_Paid:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_One_Cent_Paid:
  # $0,01 de cantidades: 10 % de 0,01 = 0,001, que redondea a 0,00. El céntimo
  # mínimo del impuesto no llega a deducción.
  definition result.rent_paid equals $0.01
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_One_Cent_Paid_Enhanced:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_One_Cent_Paid_Enhanced:
  # $0,01 por la rama del 30 %: 30 % de 0,01 = 0,003 → 0,00.
  definition result.rent_paid equals $0.01
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Paid_499_99:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Paid_499_99:
  # u - 0,01 del importe 500,00 tomado en las cantidades satisfechas:
  # 10 % de 499,99 = 49,999 → 50,00 (mitad al alza).
  definition result.rent_paid equals $499.99
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Paid_500:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Paid_500:
  # 10 % de 500,00 = 50,00 exacto.
  definition result.rent_paid equals $500.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Paid_500_01:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Paid_500_01:
  # u + 0,01: 10 % de 500,01 = 50,001 → 50,00 (redondeo a la baja).
  definition result.rent_paid equals $500.01
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Paid_1499_99:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Paid_1499_99:
  # u - 0,01 del importe 1.500,00 en las cantidades satisfechas, por la rama del
  # 10 %, que es la que llega ahí sin tocar el tope: 10 % de 1.499,99 = 149,999
  # → 150,00.
  definition result.rent_paid equals $1,499.99
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Paid_1500:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Paid_1500:
  # 10 % de 1.500,00 = 150,00 exacto.
  definition result.rent_paid equals $1,500.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_07_Rent_Paid_1500_01:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction
scope Test_Oracle_Asturias_07_Rent_Paid_1500_01:
  # 10 % de 1.500,01 = 150,001 → 150,00.
  definition result.rent_paid equals $1,500.01
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $150.00
```

## 13. Art. 14 quindecies — gastos del arrendador con el límite de `$500.00`

El precepto no prorratea nada: «con un límite de deducción de 500 euros anuales» es un límite global
por contribuyente (Manual de Renta 2025, recogido en la nota del `scope` congelado), y el reparto de
gastos entre miembros de la unidad familiar lo hace el llamador. El único requisito material es que
el arrendamiento se retribuya a precios con sostenibilidad social, que es la entrada booleana.

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_Quindecies_Below_Cap:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction
scope Test_Oracle_Asturias_14_Quindecies_Below_Cap:
  # Por debajo del límite: se deduce el importe entero de los gastos, 300,00.
  definition result.eligible_lease_expenses equals $300.00
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_Quindecies_Cap_Below_One_Cent:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction
scope Test_Oracle_Asturias_14_Quindecies_Cap_Below_One_Cent:
  # u - 0,01 del límite: 499,99, que se deduce entero porque el importe de los
  # gastos ya está expresado en céntimos y no hay producto que redondear.
  definition result.eligible_lease_expenses equals $499.99
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $499.99
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_Quindecies_Cap_At:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction
scope Test_Oracle_Asturias_14_Quindecies_Cap_At:
  # u del límite: 500,00 exacto, que es el máximo del precepto.
  definition result.eligible_lease_expenses equals $500.00
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_Quindecies_Cap_Over_One_Cent:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction
scope Test_Oracle_Asturias_14_Quindecies_Cap_Over_One_Cent:
  # u + 0,01: 500,01 → acotado en 500,00.
  definition result.eligible_lease_expenses equals $500.01
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_Quindecies_Cap_Bites:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction
scope Test_Oracle_Asturias_14_Quindecies_Cap_Bites:
  # Límite global, independiente del número de inmuebles: 5.000,00 de gastos de
  # varios arrendamientos se acotan en 500,00.
  definition result.eligible_lease_expenses equals $5,000.00
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_Quindecies_Zero_Expenses:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction
scope Test_Oracle_Asturias_14_Quindecies_Zero_Expenses:
  # $0 de gastos: no hay importe que deducir.
  definition result.eligible_lease_expenses equals $0.00
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_Quindecies_One_Cent:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction
scope Test_Oracle_Asturias_14_Quindecies_One_Cent:
  # $0,01 de gastos: el importe se deduce tal cual, sin redondeo que lo anule.
  definition result.eligible_lease_expenses equals $0.01
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_Quindecies_Condition_Not_Met:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction
scope Test_Oracle_Asturias_14_Quindecies_Condition_Not_Met:
  # El arrendamiento no se retribuye a precios con sostenibilidad social: el
  # requisito del precepto no se cumple y no hay deducción, por muchos gastos
  # que haya (800,00).
  definition result.eligible_lease_expenses equals $800.00
  definition result.social_sustainability_price_lease equals false
  assertion result.lease_management_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_Quindecies_Condition_Not_Met_Large:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction
scope Test_Oracle_Asturias_14_Quindecies_Condition_Not_Met_Large:
  # Mismo supuesto con gastos por encima del límite: sin el requisito del
  # precepto, ni siquiera los 500,00 se deducen.
  definition result.eligible_lease_expenses equals $5,000.00
  definition result.social_sustainability_price_lease equals false
  assertion result.lease_management_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_Quindecies_Negative_Expenses:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction
scope Test_Oracle_Asturias_14_Quindecies_Negative_Expenses:
  # negative_money en los gastos: -1.000,00 no puede dar una deducción negativa
  # (ADR 003 §4.1) → $0.00.
  definition result.eligible_lease_expenses equals -$1,000.00
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_14_Quindecies_Negative_Expenses_No_Condition:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction
scope Test_Oracle_Asturias_14_Quindecies_Negative_Expenses_No_Condition:
  # Gastos negativos y además sin el requisito del precepto: $0.00.
  definition result.eligible_lease_expenses equals -$1,000.00
  definition result.social_sustainability_price_lease equals false
  assertion result.lease_management_expenses_deduction = $0.00
```

## 14. Resumen de cobertura

| Umbral del backlog | Artículo | u − 0,01 | u | u + 0,01 | Casos |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `$500.00` | 7.1, máximo (cantidades 5.000,00) | 4.999,99 → `$500.00` | 5.000,00 → `$500.00` | 5.000,01 → `$500.00` | §4 |
| `$500.00` | 14 quindecies, límite (gastos) | 499,99 → `$499.99` | 500,00 → `$500.00` | 500,01 → `$500.00` | §13 |
| `$1,500.00` | 7.2 y 7.3, límite (cantidades 5.000,00) | 4.999,99 → `$1,500.00` | 5.000,00 → `$1,500.00` | 5.000,01 → `$1,500.00` | §6 |
| `$35,000.00` | 7.1, 7.2 y 7.3, individual | 34.999,99 → aplica | 35.000,00 → aplica | 35.000,01 → no aplica | §7 |
| `$45,000.00` | 7.1, 7.2 y 7.3, conjunta | 44.999,99 → aplica | 45.000,00 → aplica | 45.000,01 → no aplica | §8 |
| `10 %` | 7.1 | — (porcentaje exacto) | 4.000,00 → `$400.00` y 1.000,00 → `$100.00` | — | §3 y §5 |
| `30 %` | 7.2 y 7.3 | — (porcentaje exacto) | 4.000,00 → `$1.200.00` y 1.000,00 → `$300.00` | — | §5 |

| Clase de entrada | Evidencia | Casos |
| :--- | :--- | :--- |
| `negative_money` | `rent_paid = -$1,000.00`, `general_tax_base = -$5,000.00` y `-$50,000.00`, `savings_tax_base = -$5,000.00`, `eligible_lease_expenses = -$1,000.00` | §7.8, §8.9, §11, §13.10, §13.11 |
| `zero_divisor` | `taxpayers_sharing_deduction = 0` (§10.1 a §10.3) y `-2` (§10.4); `general_tax_base = $0.00` y `savings_tax_base = $0.00` (§3.1 y §3.2) | §3, §10 |

Las clases `empty_and_singleton_list` y `boundary_dates` **no aplican** a este ticket: ningún
`scope` de la metadata congelada recibe una lista ni una fecha, y el backlog no las declara
(`edge_classes: ["negative_money", "zero_divisor"]`). El art. 7 mide la base imponible del período y
el art. 14 quindecies una anualidad de gastos: no hay cómputo de plazos que probar.

Total: **70 casos** de prueba, todos con el cálculo a mano escrito al lado del valor esperado.
