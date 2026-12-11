> Using BalearicIslands_selfemployment_and_hard_to_fill_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-IB-14 Deducción para el fomento de la autoocupación (art. 7 bis) y por ocupación de puestos de trabajo de difícil cobertura (art. 7 ter)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (BOE-A-2014-6925, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), artículo **7 bis** (líneas 852-865) y artículo **7 ter**
(líneas 866-885). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/illes_balears.json`, con huella
`67d7e4c456b3f2e45e99d55dd8903a1faa795622ae7c81d852524034bc4c252e`: dos `scopes`
(`BalearicIslandsSelfEmploymentStartupDeduction` y `BalearicIslandsHardToFillPostDeduction`).

## 0. Texto literal de los dos artículos (cita del BOE, sin resumir)

### Artículo 7 bis — Deducción para el fomento de la autoocupación (líneas 852-865)

```text
###### Artículo 7 bis. Deducción para el fomento de la autoocupación.

Los contribuyentes que causen alta por primera vez en el Censo de Empresarios, Profesionales y Retenedores, previsto en el Real decreto 1065/2007, de 27 de julio, por el que se aprueba el Reglamento General de las actuaciones y los procedimientos de gestión e inspección tributaria y de desarrollo de las normas comunes de los procedimientos de aplicación de los tributos, podrán aplicar una deducción en la cuota íntegra del impuesto sobre la renta de las personas físicas de 1.000 euros.

La deducción se practicará en el período impositivo en que se produzca el alta en el citado censo y serán requisitos necesarios para su aplicación que la actividad se desarrolle principalmente en el territorio de la comunidad autónoma de las Illes Balears y que el contribuyente se mantenga en este censo durante al menos un año desde el alta.

En caso de tributación conjunta, la deducción mencionada en el párrafo anterior se aplicará íntegramente por cada uno de los miembros de la unidad familiar que, en su caso, generen el derecho en el mismo periodo impositivo.

Para poder aplicarse esta deducción, la base imponible total del contribuyente no puede superar el importe de 33.000 euros en el caso de tributación individual y de 52.800 euros en el de tributación conjunta.

```

### Artículo 7 ter — Deducción por ocupación de puestos de trabajo de difícil cobertura (líneas 866-885)

```text
###### Artículo 7 ter. Deducción por ocupación de puestos de trabajo de difícil cobertura en las Illes Balears.

1\. Se establece una deducción en la cuota íntegra autonómica por la cuantía correspondiente al 40 % de los gastos satisfechos durante el ejercicio en concepto de adquisición o construcción o alquiler de la vivienda en las Illes Balears o del transporte aéreo o marítimo interinsular de los contribuyentes que, de acuerdo con la legislación vigente aplicable en el ámbito del sector público de la Administración de la comunidad autónoma de las Illes Balears, perciban el complemento de difícil o de muy difícil cobertura durante todo el periodo impositivo o más de la mitad de este periodo.

2\. Esta deducción es aplicable también a los contribuyentes que ocupen puestos de trabajo de la Policía Nacional o de la Guardia Civil con destino efectivo en las Illes Balears durante todo el periodo impositivo o más de la mitad de este periodo, que se entenderán a estos efectos como de difícil cobertura.

3\. Cuando la base imponible total del contribuyente no supere el importe de 33.000 euros en el caso de tributación individual y de 52.800 euros en el de tributación conjunta, el límite máximo de la deducción es de 2.000 euros.

Cuando la base imponible total del contribuyente no supere el importe de 52.800 euros en el caso de tributación individual y de 84.480 euros en el de tributación conjunta, el límite máximo de la deducción es de 1.000 euros.

4\. En el supuesto de adquisición o construcción de la vivienda, el inmueble constituirá la vivienda habitual del contribuyente y los gastos deducibles son, únicamente, los intereses inherentes a los préstamos con garantía hipotecaria de la vivienda construida o adquirida.

5\. En cuanto a los contribuyentes mencionados en el apartado 2 con destino efectivo en la isla de Mallorca o en la isla de Formentera, los límites máximos de la deducción a que hace referencia el apartado 3 se reducirán un 30 % o se incrementarán un 30 %, respectivamente.

En casos de destino en diferentes islas en un mismo periodo impositivo, los límites máximos de la deducción se prorratearán en función de los días de destino en cada una de las islas.

```

## 1. Convenciones con las que se fijan los valores esperados

1. **«no puede superar» y «no supere»** → `<=` (ADR 003 §1.1, fila «no supere U»): **33.000,00 €
   cumple** el límite de renta del art. 7 bis y el del primer tramo del art. 7 ter.3; 33.000,01 € no.
   Lo mismo con 52.800,00 y 84.480,00.
2. **Base imponible total = base general + base del ahorro.** El art. 7 bis y el art. 7 ter.3 hablan
   de «la base imponible **total** del contribuyente» y la interfaz congelada recibe las dos bases
   por separado (`general_tax_base` y `savings_tax_base`), de modo que el umbral se compara con la
   suma. Los casos con una de las dos bases a cero prueban la suma: si el módulo comparara sólo una,
   `Art7bis_Individual_Base_Is_The_Sum` y `Art7ter_Individual_Base_Is_The_Sum` fallarían.
3. **La modalidad la elige `filing_mode`.** En individual los umbrales son 33.000 / 52.800; en
   conjunta 52.800 / 84.480. Los umbrales **no se cruzan**: 52.800,00 € en individual no da derecho
   al tramo alto y 33.000,01 € en conjunta sí está en el primer tramo.
4. **Art. 7 bis, importe fijo.** La deducción es de 1.000 euros exactos cuando concurren los tres
   requisitos y el límite de renta; en cualquier otro caso es `$0.00` (ADR 003 §4.1: es una
   minoración de cuota y nunca resta). No hay prorrateo: el párrafo tercero manda aplicarla
   «íntegramente por cada uno de los miembros», así que el `scope` devuelve 1.000,00 por contribuyente
   y no reparte nada.
5. **Art. 7 ter, una sola cadena en `decimal` y un solo redondeo** (ADR 003 §3.c.1 y §3.d.1, y
   `rounding_notes` del ticket):

```text
base del tope  = 2.000 o 1.000 euros según la base imponible total (art. 7 ter.3)
tope anual     = base del tope × coeficiente de isla × días de destino ÷ periodo
deducción      = min(40 % × gastos deducibles, tope anual)
salida         = money(max(0, deducción))
```

   El ajuste del 30 % y el prorrateo por días **se aplican al tope, no al gasto**: es la lectura que
   fija el `rounding_notes` del ticket («`min(40 % × gasto, tope × 1,3 o 0,7 × días / periodo)`») y
   los casos de §16 están elegidos para que las dos lecturas den importes distintos (280,00 frente a
   56,00; 520,00 frente a 208,00), de modo que un módulo que prorratee la deducción en lugar del tope
   se vea en el acto.
6. **Coeficiente de isla.** «se reducirán un 30 %» → `× 0,7`; «se incrementarán un 30 %» → `× 1,3`
   (art. 7 ter.5, párrafo primero); las demás islas (Mallorca y Formentera son las dos únicas
   nombradas) → `× 1` (ADR 003 §1.1: no se inventan coeficientes). Los importes del backlog lo
   confirman: `2.000 × 0,7 = 1.400`, `1.000 × 0,7 = 700`, `2.000 × 1,3 = 2.600` y
   `1.000 × 1,3 = 1.300`.
7. **Prorrateo por días** (art. 7 ter.5, párrafo segundo): `días de destino ÷ días del periodo`. El
   periodo completo de 2026 son **365 días** (año no bisiesto); el caso con 366 días prueba que el
   denominador es el que entrega el llamador y no una constante del módulo.
8. **Divisores a salvo de cero** (ADR 003 §3.e.2 y `rounding_notes` del ticket): con
   `period_days = 0` el cociente usa `1` como denominador (`Integer.max of (period_days, 1)`), no se
   inventa un 0 ni se corta la cadena. §17 fija los dos valores.
9. **Redondeo de `money`**: al céntimo más próximo, mitad alejándose de cero
   (`src/core/fiscal_types.catala_en.md` §4). Los casos marcados como «redondeo» lo son de verdad:
   `1.234,56 × 40 % = 493,824` → `$493.82`; `1.000,00 × 182 ÷ 365 = 498,6301369…` → `$498.63`.
10. **Suelo en `$0`** en las dos deducciones (ADR 003 §4.1, regla de las deducciones de la Oleada 2):
    un gasto negativo devuelve `$0.00` y nunca un importe que reste de la cuota (§18).
11. **Los `internal` no se asertan.** La spec congelada declara `income_limit_met`,
    `island_adjustment_coefficient`, `annual_cap` y `deduction_amount` como `internal`: un test de
    Catala no puede definirlos ni leerlos desde el subscope, así que los umbrales y los topes se
    prueban **por la salida**, que es la única magnitud observable del contrato.
12. **No hay escala autonómica en este ticket.** Los dos artículos son «importe fijo» y «porcentaje
    con tope»; la escala del art. 7 y la coherencia de su columna «cuota íntegra» son de otro ticket
    (`test_balearicislands_scale_oracle.catala_en.md`).

## 2. Aritmética a mano: los tramos y los topes del art. 7 ter

### 2.1 Tramos del apartado 3 (base imponible total = general + ahorro)

| Base imponible total | Individual | Conjunta |
| :--- | ---: | ---: |
| hasta 33.000,00 (individual) / 52.800,00 (conjunta) | `$2,000.00` | `$2,000.00` |
| hasta 52.800,00 (individual) / 84.480,00 (conjunta) | `$1,000.00` | `$1,000.00` |
| por encima | `$0.00` | `$0.00` |

Los tres umbrales se prueban en `u − 0,01`, `u` y `u + 0,01` en las dos modalidades (§7 y §8): doce
casos, con el gasto en 10.000,00 € (40 % = 4.000,00, por encima de cualquier tope) para que la salida
**sea** el tope y el tramo se lea directamente.

### 2.2 Topes tras el apartado 5 (isla de destino, periodo completo de 365 días)

| Tope del apartado 3 | Otra isla (`OtherIsland`) | Mallorca (`× 0,7`) | Formentera (`× 1,3`) |
| ---: | ---: | ---: | ---: |
| `$2,000.00` | `$2,000.00` | `$1,400.00` | `$2,600.00` |
| `$1,000.00` | `$1,000.00` | `$700.00` | `$1,300.00` |

El mismo gasto de 10.000,00 € con la misma base de 30.000,00 € da `$2,000.00` (§9.4), `$1,400.00`
(§11.4) y `$2,600.00` (§13.4) según la isla: esos tres casos son los que discriminan el coeficiente.

### 2.3 Gastos que agotan cada tope (40 % del gasto = tope)

| Tope | Gasto que lo agota | `u − 0,01` (gasto) | Importe | `u + 0,01` (gasto) | Importe |
| ---: | ---: | ---: | ---: | ---: | ---: |
| `$2,000.00` | 2.000 ÷ 0,40 = `$5,000.00` | `$4,999.98` → 1.999,992 | `$1,999.99` | `$5,000.02` → 2.000,008 | `$2,000.00` |
| `$1,000.00` | 1.000 ÷ 0,40 = `$2,500.00` | `$2,499.98` → 999,992 | `$999.99` | `$2,500.02` → 1.000,008 | `$1,000.00` |
| `$1,400.00` | 1.400 ÷ 0,40 = `$3,500.00` | `$3,499.98` → 1.399,992 | `$1,399.99` | `$3,500.02` → 1.400,008 | `$1,400.00` |
| `$700.00` | 700 ÷ 0,40 = `$1,750.00` | `$1,749.98` → 699,992 | `$699.99` | `$1,750.02` → 700,008 | `$700.00` |
| `$2,600.00` | 2.600 ÷ 0,40 = `$6,500.00` | `$6,499.98` → 2.599,992 | `$2,599.99` | `$6,500.02` → 2.600,008 | `$2,600.00` |
| `$1,300.00` | 1.300 ÷ 0,40 = `$3,250.00` | `$3,249.98` → 1.299,992 | `$1,299.99` | `$3,250.02` → 1.300,008 | `$1,300.00` |

En los seis «u» el producto coincide exactamente con el tope; en los seis «u + 0,01» el producto
excede el tope en 8 milésimas y el tope lo recorta.

## 3. Art. 7 bis — los tres requisitos del párrafo segundo

Los tres requisitos son **copulativos** (el texto dice «serán requisitos necesarios para su
aplicación que … y que …»): si falta uno, no hay deducción. Cada caso de requisito fallido falla en
solitario, con el resto cumplido y con una base imponible total de 20.000,00 €, muy por debajo del
umbral, para que el `$0.00` no pueda venir del límite de renta.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_All_Requirements_Met:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_All_Requirements_Met:
  # Art. 7 bis, párrafo primero: alta por primera vez en el censo → 1.000 euros.
  # Base imponible total 20.000,00 + 0,00 = 20.000,00 <= 33.000,00 (individual).
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Not_First_Time:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Not_First_Time:
  # No es un alta «por primera vez» en el Censo de Empresarios, Profesionales y
  # Retenedores: falta el supuesto de hecho del párrafo primero y no hay
  # deducción.
  definition result.first_time_census_registration equals false
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Activity_Not_Mainly_In_Islands:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Activity_Not_Mainly_In_Islands:
  # «serán requisitos necesarios ... que la actividad se desarrolle
  # principalmente en el territorio de la comunidad autónoma de las Illes
  # Balears»: no se cumple.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals false
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Not_One_Year_In_Census:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Not_One_Year_In_Census:
  # «que el contribuyente se mantenga en este censo durante al menos un año
  # desde el alta»: el llamador dice que no se mantuvo el año completo, así que
  # la deducción del período del alta no procede.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_No_Requirement_Met:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_No_Requirement_Met:
  # Ninguno de los tres requisitos se cumple: $0.00. No hay ponderación parcial
  # de requisitos, y la base imponible total (0,00) está dentro del umbral.
  definition result.first_time_census_registration equals false
  definition result.activity_mainly_in_the_balearic_islands equals false
  definition result.remains_in_census_at_least_one_year equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $0.00
```

## 4. Art. 7 bis — límite de renta de `$33,000.00` en tributación individual

«la base imponible total del contribuyente no puede superar el importe de 33.000 euros en el caso de
tributación individual».

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Individual_Limit_Under:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Individual_Limit_Under:
  # u - 0,01 del umbral de 33.000: 20.000,00 + 12.999,99 = 32.999,99 no supera.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $12,999.99
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Individual_Limit_At:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Individual_Limit_At:
  # u del umbral de 33.000: 20.000,00 + 13.000,00 = 33.000,00. «no puede
  # superar» es <= (ADR 003 §1.1): el valor exacto queda dentro.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Individual_Limit_Over:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Individual_Limit_Over:
  # u + 0,01 del umbral de 33.000: 20.000,00 + 13.000,01 = 33.000,01 supera el
  # límite del párrafo cuarto y la deducción es $0.00 aunque se cumplan los tres
  # requisitos del párrafo segundo.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Individual_Base_Is_The_Sum:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Individual_Base_Is_The_Sum:
  # La base imponible TOTAL es la suma de las dos: 0,00 + 33.000,01 = 33.000,01
  # supera el umbral. Con la base general a cero, el caso falla si el módulo
  # compara sólo `general_tax_base`.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $33,000.01
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Individual_Base_Is_The_Sum_At_Limit:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Individual_Base_Is_The_Sum_At_Limit:
  # Complemento del caso anterior en el punto exacto: 0,00 + 33.000,00 =
  # 33.000,00, que no supera el límite: 1.000,00.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $33,000.00
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $1,000.00
```

## 5. Art. 7 bis — límite de renta de `$52,800.00` en tributación conjunta

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Joint_Above_Individual_Threshold:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Joint_Above_Individual_Threshold:
  # 40.000,00 € en conjunta: por encima del umbral individual (33.000) y por
  # debajo del de la conjunta (52.800), así que la deducción procede. Es el caso
  # que prueba que la rama usa el umbral de 52.800 cuando `filing_mode` es Joint.
  # Párrafo tercero: «se aplicará íntegramente», sin prorrateo → 1.000,00.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Joint_Limit_Under:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Joint_Limit_Under:
  # u - 0,01 del umbral de 52.800 en conjunta: 40.000,00 + 12.799,99 =
  # 52.799,99.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,799.99
  definition result.filing_mode equals Joint
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Joint_Limit_At:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Joint_Limit_At:
  # u del umbral de 52.800 en conjunta: 40.000,00 + 12.800,00 = 52.800,00, que
  # «no puede superar»: queda dentro.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.00
  definition result.filing_mode equals Joint
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Joint_Limit_Over:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Joint_Limit_Over:
  # u + 0,01 del umbral de 52.800 en conjunta: 40.000,00 + 12.800,01 =
  # 52.800,01.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.01
  definition result.filing_mode equals Joint
  assertion result.selfemployment_startup_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Individual_At_Joint_Threshold:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Individual_At_Joint_Threshold:
  # 52.800,00 € en tributación INDIVIDUAL: el umbral de la conjunta no se
  # extiende a la individual (el párrafo cuarto dice «en el caso de tributación
  # individual» 33.000), así que no hay deducción.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.00
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $0.00
```

## 6. Art. 7 bis — frontera de `$0.00` de la base imponible total y `negative_money`

La deducción de 1.000 euros no depende de una base positiva: el texto solo pone un techo de renta. Se
prueban `$0.00`, `$0.01` y una base general negativa, que la ley admite (arts. 48 y 49 LIRPF).

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Zero_Income:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Zero_Income:
  # Base imponible total 0,00: cumple el límite de renta con holgura y la
  # deducción del párrafo primero es el importe fijo de 1.000 euros.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_One_Cent_Income:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_One_Cent_Income:
  # Base imponible total 0,01: misma respuesta que en 0,00 (1.000,00).
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Negative_General_Base:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Negative_General_Base:
  # negative_money: base imponible general negativa (-5.000,00), que la ley
  # admite (arts. 48 y 49 LIRPF). La base imponible total es -5.000,00 +
  # 3.000,00 = -2.000,00, muy por debajo del techo de 33.000, así que la
  # deducción del art. 7 bis sigue siendo el importe fijo de 1.000,00: una base
  # negativa no puede minorar la deducción (ADR 003 §4.1).
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $1,000.00
```

## 7. Art. 7 ter.3 — umbral de `$33,000.00` en tributación individual

Tope `$2,000.00` hasta 33.000,00 y `$1,000.00` desde 33.000,01 hasta 52.800,00. Gasto de
10.000,00 € en todos los casos (40 % = 4.000,00 €, por encima de los dos topes), isla distinta de
Mallorca y Formentera (`OtherIsland`, coeficiente 1) y periodo completo (365 de 365 días), de modo
que la salida es exactamente el tope del tramo.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Individual_Under_33k:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Individual_Under_33k:
  # u - 0,01 del umbral de 33.000: 20.000,00 + 12.999,99 = 32.999,99, primer
  # tramo. 40 % de 10.000,00 = 4.000,00; tope 2.000,00 → $2,000.00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $12,999.99
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Individual_At_33k:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Individual_At_33k:
  # u del umbral de 33.000: 20.000,00 + 13.000,00 = 33.000,00. «no supere» es <=
  # (ADR 003 §1.1): sigue en el primer tramo → $2,000.00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Individual_Over_33k:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Individual_Over_33k:
  # u + 0,01 del umbral de 33.000: 33.000,01 cae al segundo tramo, que admite
  # hasta 52.800 en individual → tope 1.000,00 para el mismo gasto.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Individual_Under_52_8k:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Individual_Under_52_8k:
  # u - 0,01 del techo del segundo tramo en individual: 20.000,00 + 32.799,99 =
  # 52.799,99 → tope 1.000,00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $32,799.99
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Individual_At_52_8k:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Individual_At_52_8k:
  # u del techo del segundo tramo: 20.000,00 + 32.800,00 = 52.800,00 «no supera»
  # → tope 1.000,00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $32,800.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Individual_Over_52_8k:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Individual_Over_52_8k:
  # u + 0,01 del techo en individual: 52.800,01. El art. 7 ter.3 no fija tope
  # para una base superior en tributación individual, así que no hay deducción.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $32,800.01
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Individual_Base_Is_The_Sum:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Individual_Base_Is_The_Sum:
  # La base imponible total es la suma de las dos bases: 0,00 + 33.000,01 =
  # 33.000,01, segundo tramo → 1.000,00. Con la base general a cero, el caso
  # falla si el módulo compara sólo `general_tax_base` y daría 2.000,00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $33,000.01
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,000.00
```

## 8. Art. 7 ter.3 — umbrales de `$52,800.00` y `$84,480.00` en tributación conjunta

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Joint_Above_Individual_33k:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Joint_Above_Individual_33k:
  # 33.000,01 € en conjunta: en el primer tramo porque el umbral del primer
  # párrafo del apartado 3 es 52.800 para la conjunta. Tope 2.000,00, no 1.000,00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Joint_Under_52_8k:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Joint_Under_52_8k:
  # u - 0,01 del umbral de 52.800 en conjunta: 40.000,00 + 12.799,99 = 52.799,99
  # → primer tramo, tope 2.000,00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,799.99
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Joint_At_52_8k:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Joint_At_52_8k:
  # u del umbral en conjunta: 52.800,00 «no supere» → primer tramo, 2.000,00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.00
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Joint_Over_52_8k:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Joint_Over_52_8k:
  # u + 0,01 del umbral en conjunta: 52.800,01 cae al segundo tramo (hasta
  # 84.480) → tope 1.000,00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.01
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Joint_Under_84_480:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Joint_Under_84_480:
  # u - 0,01 del techo del segundo tramo en conjunta: 84.479,99 → 1.000,00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,479.99
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Joint_At_84_480:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Joint_At_84_480:
  # u del techo del segundo tramo en conjunta: 70.000,00 + 14.480,00 = 84.480,00
  # → 1.000,00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,480.00
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Joint_Over_84_480:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Joint_Over_84_480:
  # u + 0,01 del techo en conjunta: 84.480,01. El apartado 3 no fija tope por
  # encima → $0.00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,480.01
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Individual_At_84_480:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Individual_At_84_480:
  # 84.480,00 € en tributación INDIVIDUAL: el techo de 84.480 solo existe en la
  # conjunta; en individual por encima de 52.800 no hay tope ni deducción.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,480.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $0.00
```

## 9. Art. 7 ter.1 y 7 ter.3 — tope de `$2,000.00` (40 % del gasto)

Base imponible total 30.000,00 € (individual, primer tramo), `OtherIsland`, 365 de 365 días: el tope
es 2.000,00 € y el gasto decide. El gasto que lo agota exactamente es 2.000 ÷ 0,40 = `$5,000.00`.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Cap_2000_Under:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Cap_2000_Under:
  # u - 0,01 en gasto: 4.999,98 × 40 % = 1.999,992 → $1,999.99.
  definition result.eligible_expenses equals $4,999.98
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,999.99
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Cap_2000_At:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Cap_2000_At:
  # u en gasto: 5.000,00 × 40 % = 2.000,00, exactamente el tope → $2,000.00.
  definition result.eligible_expenses equals $5,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Cap_2000_Over:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Cap_2000_Over:
  # u + 0,01 en gasto: 5.000,02 × 40 % = 2.000,008, que en `money` es
  # $2,000.01 — el primer céntimo por encima del tope — y el tope recorta a
  # $2,000.00.
  definition result.eligible_expenses equals $5,000.02
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Cap_2000_Biting:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Cap_2000_Biting:
  # Tope mordiendo de verdad: 10.000,00 × 40 % = 4.000,00 se queda en el tope de
  # 2.000,00. Es uno de los tres casos que discriminan la isla de destino (§11.4
  # Mallorca 1.400,00 y §13.4 Formentera 2.600,00).
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,000.00
```

## 10. Art. 7 ter.3 — tope de `$1,000.00` (40 % del gasto)

Base imponible total 40.000,00 € (individual, segundo tramo), `OtherIsland`, 365 de 365 días: tope
1.000,00 €, que se agota con 1.000 ÷ 0,40 = `$2,500.00` de gasto.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Cap_1000_Under:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Cap_1000_Under:
  # u - 0,01 en gasto: 2.499,98 × 40 % = 999,992 → $999.99.
  definition result.eligible_expenses equals $2,499.98
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $999.99
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Cap_1000_At:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Cap_1000_At:
  # u en gasto: 2.500,00 × 40 % = 1.000,00 → $1,000.00.
  definition result.eligible_expenses equals $2,500.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Cap_1000_Over:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Cap_1000_Over:
  # u + 0,01 en gasto: 2.500,02 × 40 % = 1.000,008, que en `money` es
  # $1,000.01 — el primer céntimo por encima del tope — y el tope recorta a
  # $1,000.00.
  definition result.eligible_expenses equals $2,500.02
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Cap_1000_Biting:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Cap_1000_Biting:
  # 10.000,00 × 40 % = 4.000,00 con el tope del segundo tramo: $1,000.00. Mismo
  # gasto que §9.4 y distinto importe: lo que cambia es la base imponible.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,000.00
```

## 11. Art. 7 ter.5 — Mallorca: tope de `$1,400.00` (2.000 reducido un 30 %)

2.000 × 0,7 = 1.400,00 €, con base imponible total de 30.000,00 € (primer tramo) y periodo completo.
El gasto que lo agota es 1.400 ÷ 0,40 = `$3,500.00`.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_1400_Under:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_1400_Under:
  # u - 0,01 en gasto: 3.499,98 × 40 % = 1.399,992 → $1,399.99.
  definition result.eligible_expenses equals $3,499.98
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,399.99
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_1400_At:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_1400_At:
  # u en gasto: 3.500,00 × 40 % = 1.400,00 = 2.000 × 0,7 → $1,400.00.
  definition result.eligible_expenses equals $3,500.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,400.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_1400_Over:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_1400_Over:
  # u + 0,01 en gasto: 3.500,02 × 40 % = 1.400,008, que en `money` es
  # $1,400.01 — el primer céntimo por encima del tope — y el tope lo deja en
  # $1,400.00.
  definition result.eligible_expenses equals $3,500.02
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,400.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_1400_Biting:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_1400_Biting:
  # Mismo gasto (10.000,00) y misma base (30.000,00) que §9.4: allí 2.000,00 y
  # aquí 1.400,00. Es el caso que aísla el coeficiente 0,7 de Mallorca.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,400.00
```

## 12. Art. 7 ter.5 — Mallorca: tope de `$700.00` (1.000 reducido un 30 %)

1.000 × 0,7 = 700,00 €, con base imponible total de 40.000,00 € (segundo tramo). El gasto que lo
agota es 700 ÷ 0,40 = `$1,750.00`.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_700_Under:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_700_Under:
  # u - 0,01 en gasto: 1.749,98 × 40 % = 699,992 → $699.99.
  definition result.eligible_expenses equals $1,749.98
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $699.99
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_700_At:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_700_At:
  # u en gasto: 1.750,00 × 40 % = 700,00 = 1.000 × 0,7 → $700.00.
  definition result.eligible_expenses equals $1,750.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $700.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_700_Over:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_700_Over:
  # u + 0,01 en gasto: 1.750,02 × 40 % = 700,008, que en `money` es $700.01 —
  # el primer céntimo por encima de los 1.000 × 0,7 de Mallorca — y el tope lo
  # deja en $700.00.
  definition result.eligible_expenses equals $1,750.02
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $700.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_700_Biting:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Mallorca_Cap_700_Biting:
  # 10.000,00 × 40 % = 4.000,00 → tope de 700,00 en el segundo tramo de Mallorca.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $700.00
```

## 13. Art. 7 ter.5 — Formentera: tope de `$2,600.00` (2.000 incrementado un 30 %)

2.000 × 1,3 = 2.600,00 €, con base imponible total de 30.000,00 € (primer tramo). El gasto que lo
agota es 2.600 ÷ 0,40 = `$6,500.00`.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_2600_Under:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_2600_Under:
  # u - 0,01 en gasto: 6.499,98 × 40 % = 2.599,992 → $2,599.99.
  definition result.eligible_expenses equals $6,499.98
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,599.99
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_2600_At:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_2600_At:
  # u en gasto: 6.500,00 × 40 % = 2.600,00 = 2.000 × 1,3 → $2,600.00.
  definition result.eligible_expenses equals $6,500.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,600.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_2600_Over:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_2600_Over:
  # u + 0,01 en gasto: 6.500,02 × 40 % = 2.600,008, que en `money` es
  # $2,600.01 — el primer céntimo por encima de los 2.000 × 1,3 de Formentera —
  # y el tope lo deja en $2,600.00.
  definition result.eligible_expenses equals $6,500.02
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,600.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_2600_Biting:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_2600_Biting:
  # Mismo gasto (10.000,00) y misma base (30.000,00) que §9.4 y §11.4: allí
  # 2.000,00 y 1.400,00; aquí 2.600,00. Aísla el coeficiente 1,3 de Formentera.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,600.00
```

## 14. Art. 7 ter.5 — Formentera: tope de `$1,300.00` (1.000 incrementado un 30 %)

1.000 × 1,3 = 1.300,00 €, con base imponible total de 40.000,00 € (segundo tramo). El gasto que lo
agota es 1.300 ÷ 0,40 = `$3,250.00`.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_1300_Under:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_1300_Under:
  # u - 0,01 en gasto: 3.249,98 × 40 % = 1.299,992 → $1,299.99.
  definition result.eligible_expenses equals $3,249.98
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,299.99
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_1300_At:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_1300_At:
  # u en gasto: 3.250,00 × 40 % = 1.300,00 = 1.000 × 1,3 → $1,300.00.
  definition result.eligible_expenses equals $3,250.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,300.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_1300_Over:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_1300_Over:
  # u + 0,01 en gasto: 3.250,02 × 40 % = 1.300,008, que en `money` es
  # $1,300.01 — el primer céntimo por encima de los 1.000 × 1,3 de Formentera —
  # y el tope lo deja en $1,300.00.
  definition result.eligible_expenses equals $3,250.02
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,300.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_1300_Biting:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Formentera_Cap_1300_Biting:
  # 10.000,00 × 40 % = 4.000,00 → tope de 1.300,00 en el segundo tramo de
  # Formentera.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,300.00
```

## 15. Art. 7 ter.1 — el 40 % de los gastos y su frontera de `$0.00`

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Forty_Percent_Exact:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Forty_Percent_Exact:
  # «el 40 % de los gastos»: 1.000,00 × 40 % = 400,00, muy por debajo del tope
  # de 2.000,00, así que la salida es el 40 % exacto.
  definition result.eligible_expenses equals $1,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Forty_Percent_Rounding:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Forty_Percent_Rounding:
  # Un solo redondeo al céntimo más próximo (ADR 003 §3.d): 1.234,56 × 40 % =
  # 493,824 → $493.82.
  definition result.eligible_expenses equals $1,234.56
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $493.82
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Forty_Percent_Third_Decimal:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Forty_Percent_Third_Decimal:
  # 3.333,33 × 40 % = 1.333,332 → $1.333.33 (el tercer decimal no llega a medio
  # céntimo): tampoco se trunca, se redondea.
  definition result.eligible_expenses equals $3,333.33
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,333.33
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Zero_Expenses:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Zero_Expenses:
  # Gasto 0,00: 40 % de 0,00 = 0,00.
  definition result.eligible_expenses equals $0.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_One_Cent_Expenses:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_One_Cent_Expenses:
  # Gasto 0,01: 40 % = 0,004 → $0.00 al céntimo más próximo. Es el otro punto de
  # la frontera de cero de la deducción.
  definition result.eligible_expenses equals $0.01
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Other_Island_No_Adjustment:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Other_Island_No_Adjustment:
  # Ibiza o Menorca no están nombradas en el apartado 5: coeficiente 1, límites
  # del apartado 3 sin tocar (2.000,00 y 1.000,00). Con 30.000,00 de base y
  # 5.000,00 de gasto, 40 % = 2.000,00 = tope → $2,000.00.
  definition result.eligible_expenses equals $5,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,000.00
```

## 16. Art. 7 ter.5, párrafo segundo — el prorrateo por días de destino

«En casos de destino en diferentes islas en un mismo periodo impositivo, los límites máximos de la
deducción se prorratearán en función de los días de destino en cada una de las islas.»

Aritmética a mano (§1.5: el prorrateo va sobre el tope):

| Caso | Tope | Días | Cociente | Tope prorrateado | 40 % del gasto | Importe |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 365 de 365, `OtherIsland` | 2.000,00 | 365 ÷ 365 | 1 | 2.000,00 | 10.000,00 → 4.000,00 | `$2,000.00` |
| 183 de 366, `OtherIsland` | 2.000,00 | 183 ÷ 366 | 0,5 | 1.000,00 | 10.000,00 → 4.000,00 | `$1,000.00` |
| 182 de 365, `OtherIsland` | 1.000,00 | 182 ÷ 365 | 0,4986301369… | 498,6301369… | 2.000,00 → 800,00 | `$498.63` |
| 183 de 365, `OtherIsland` | 1.000,00 | 183 ÷ 365 | 0,5013698630… | 501,3698630… | 2.000,00 → 800,00 | `$501.37` |
| 0 de 365 | 1.000,00 | 0 ÷ 365 | 0 | 0,00 | 2.000,00 → 800,00 | `$0.00` |
| 73 de 365, Mallorca | 2.000,00 × 0,7 | 73 ÷ 365 | 0,2 | 280,00 | 1.000,00 → 400,00 | `$280.00` |
| 73 de 365, Formentera | 2.000,00 × 1,3 | 73 ÷ 365 | 0,2 | 520,00 | 2.000,00 → 800,00 | `$520.00` |

Los dos últimos casos discriminan la lectura: si el módulo prorrateara la **deducción** en lugar del
**tope**, darían 400,00 × 0,7 × 0,2 = 56,00 y 800,00 × 1,3 × 0,2 = 208,00.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Days_Full_365:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Days_Full_365:
  # 365 días de destino sobre un periodo de 365: el tope no se reduce.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Days_Half_Of_366:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Days_Half_Of_366:
  # Periodo de 366 días (año bisiesto, que el llamador entrega así) con 183 días
  # de destino: 183 / 366 = 0,5 → tope 2.000,00 × 0,5 = 1.000,00; el 40 % del
  # gasto (4.000,00) no manda → $1,000.00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 183
  definition result.period_days equals 366
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Days_182_Of_365_Rounding:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Days_182_Of_365_Rounding:
  # Tope de 1.000,00 (base 40.000,00 en individual) × 182 / 365 =
  # 1.000 × 0,4986301369863… = 498,6301369863… → $498.63. El 40 % del gasto
  # (800,00) es mayor y no manda: lo que se prorratea es el tope.
  definition result.eligible_expenses equals $2,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 182
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $498.63
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Days_183_Of_365_Rounding:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Days_183_Of_365_Rounding:
  # Justo por encima de la mitad del periodo: 1.000 × 183 / 365 =
  # 501,3698630… → $501.37. Con 182 días era $498.63: la frontera de la mitad
  # del periodo está entre los dos casos.
  definition result.eligible_expenses equals $2,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 183
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $501.37
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Days_Zero:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Days_Zero:
  # Cero días de destino en la isla: el tope prorrateado es 1.000 × 0 / 365 =
  # 0,00 y no hay deducción, aunque el gasto sea de 2.000,00.
  definition result.eligible_expenses equals $2,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 0
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Days_Mallorca_73_Of_365:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Days_Mallorca_73_Of_365:
  # Mallorca un quinto del periodo: 2.000,00 × 0,7 × (73 / 365 = 0,2) = 280,00.
  # El 40 % del gasto (400,00) es mayor, así que manda el tope prorrateado:
  # $280.00. Prorratear la deducción daría 56,00.
  definition result.eligible_expenses equals $1,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 73
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $280.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Days_Formentera_73_Of_365:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Days_Formentera_73_Of_365:
  # Formentera un quinto del periodo: 2.000,00 × 1,3 × (73 / 365 = 0,2) = 520,00
  # frente al 40 % de 2.000,00 (800,00) → $520.00. Prorratear la deducción
  # daría 208,00.
  definition result.eligible_expenses equals $2,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 73
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $520.00
```

## 17. `zero_divisor` — `period_days` en `0`

`period_days` es el denominador del prorrateo del art. 7 ter.5, párrafo segundo, y el único divisor de
la cadena (`rounding_notes` del ticket: `Integer.max of (period_days, 1)`). Con cero no se inventa un
resultado ni se corta la cadena: el cociente usa `1`.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Zero_Divisor:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Zero_Divisor:
  # zero_divisor: periodo 0 con 365 días de destino. El cociente se protege con
  # Integer.max of (0, 1) = 1 → tope 2.000,00 × 1 = 2.000,00; el 40 % de
  # 1.000,00 = 400,00 manda → $400.00.
  definition result.eligible_expenses equals $1,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 0
  assertion result.hard_to_fill_post_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Zero_Divisor_No_Days:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Zero_Divisor_No_Days:
  # zero_divisor con cero días también: 0 / 1 = 0 → tope 0,00 y deducción
  # $0.00. El caso fija que el módulo no divide por cero y que un tope nulo no
  # produce un importe negativo.
  definition result.eligible_expenses equals $5,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 0
  definition result.period_days equals 0
  assertion result.hard_to_fill_post_deduction = $0.00
```

## 18. `negative_money` — gastos y bases en negativo

Un gasto satisfecho negativo no es un supuesto que el art. 7 ter regule: es un dato fuera de dominio
(ADR 003 §4.4). Lo que el modelo no puede hacer es devolver una deducción negativa, que restaría euros
de la cuota íntegra autonómica: la salida se acota en `$0` (ADR 003 §4.1, regla de las deducciones).

Aritmética a mano: `-$2,000.00 × 40 % = -800,00`, que el suelo devuelve a `$0.00`. Y una base
imponible general negativa (`-$50,000.00`, que la ley admite en los arts. 48 y 49 LIRPF) sumada a una
base del ahorro de `$0.00` da `-50.000,00`, muy por debajo de cualquier umbral: no cambia el tramo y
la deducción sigue siendo la del art. 7 ter.3.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Negative_Expenses:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Negative_Expenses:
  # negative_money: -2.000,00 × 40 % = -800,00 → suelo en $0.00.
  definition result.eligible_expenses equals -$2,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Negative_Expenses_Mallorca:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Negative_Expenses_Mallorca:
  # El suelo no depende de la isla: -2.000,00 × 40 % = -800,00 con el tope de
  # Mallorca (1.400,00) tampoco produce un importe negativo → $0.00.
  definition result.eligible_expenses equals -$2,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Negative_General_Base:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Negative_General_Base:
  # negative_money en la base: -50.000,00 + 0,00 = -50.000,00, primer tramo; el
  # gasto de 10.000,00 da 4.000,00 y el tope lo deja en $2,000.00. Una base
  # negativa no resta de la deducción.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals -$50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $2,000.00
```

## 19. Los céntimos vecinos de los topes y de los límites de renta

Cada tope del art. 7 ter.3 y 7 ter.5 es un máximo, así que el `u + 0,01` de un tope no puede salir
como deducción: lo que se prueba es el gasto cuyo 40 % ya lo rebasa (`2,5 × u + 0,02` euros, cuyo
40 % son `u` + 0,008, es decir `u` + 0,01 en `money`) y que la salida siga clavada en el tope. Esos
casos ya están, con su `u - 0,01`, su `u` y su `u + 0,01` documentados, en §9 a §14 (los topes de
2.000,00, 1.000,00, 1.400,00, 700,00, 2.600,00 y 1.300,00 euros). Aquí quedan los tres límites de
renta, que se prueban en el céntimo que aún cabe dentro del límite (32.999,99 y 52.799,99), en el
que ya no (84.480,01) y en el que adelanta un escalón (52.800,01).

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Limit_Individual_Minus_One_Cent:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Limit_Individual_Minus_One_Cent:
  # u - 0,01 del límite individual del art. 7 bis: 32.999,99 todavía no lo
  # supera, así que la deducción fija se practica entera.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7bis_Limit_Joint_Minus_One_Cent:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_Oracle_BalearicIslands_Art7bis_Limit_Joint_Minus_One_Cent:
  # u - 0,01 del límite conjunto: 52.799,99 cabe bajo los 52.800,00 euros.
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Limit_Joint_Tier_Plus_One_Cent:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Limit_Joint_Tier_Plus_One_Cent:
  # u + 0,01 del primer escalón en conjunta: 52.800,01 supera los 52.800,00 y
  # baja el tope a 1.000,00, pero sigue bajo los 84.480,00 del segundo.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Limit_Joint_Minus_One_Cent:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Limit_Joint_Minus_One_Cent:
  # u - 0,01 del segundo escalón en conjunta: 84.479,99 aún no supera los
  # 84.480,00 y el tope de 1.000,00 sigue vigente frente al 40 % de 10.000,00.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $84,479.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Art7ter_Limit_Joint_Plus_One_Cent:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_Oracle_BalearicIslands_Art7ter_Limit_Joint_Plus_One_Cent:
  # u + 0,01 del segundo escalón: 84.480,01 ya no tiene tope en el apartado 3 y
  # la deducción se queda en $0.00, ni siquiera el 40 % del gasto.
  definition result.eligible_expenses equals $10,000.00
  definition result.general_tax_base equals $84,480.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  assertion result.hard_to_fill_post_deduction = $0.00
```

## 20. Qué queda fuera de este fichero y por qué

1. **Los `internal` de la spec congelada** (`income_limit_met`, `island_adjustment_coefficient`,
   `annual_cap`, `deduction_amount`) no se asertan ni se definen: un test de Catala no puede
   escribir un `internal` del subscope. Se prueban por la salida (§1.11).
2. **Los requisitos de hecho** —que el alta sea efectivamente la primera, que la actividad se
   desarrolle «principalmente» en las islas, que el contribuyente se mantenga un año en el censo, que
   se perciba el complemento de difícil cobertura durante todo el periodo o más de la mitad, que el
   gasto sea de vivienda o de transporte interinsular, y que en la adquisición o construcción solo se
   deduzcan los intereses hipotecarios (art. 7 ter.4)— llegan al módulo como hecho acreditado en un
   `boolean` o como gasto ya separado por el llamador: el módulo no puede comprobarlos (ADR 003
   §4.2). El «al menos un año» del art. 7 bis y el «más de la mitad de este periodo» del art. 7 ter.1
   se prueban por su booleano, no por fechas, porque la interfaz congelada no recibe fechas.
3. **La escala autonómica del art. 7 y la coherencia de su columna «cuota íntegra»** son del ticket
   de escala de la comunidad, no de éste (§1.12).
4. **El orden del coeficiente de isla y del prorrateo por días**: el art. 7 ter.5 no lo dice. Se
   modela según el `rounding_notes` del ticket (los dos sobre el tope) y así se prueban los casos de
   §16; la duda queda abierta en el cierre JSON del ticket.
