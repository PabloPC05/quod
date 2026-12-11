> Using Aragon_depopulation_residence_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-AR-13 Deducción por residencia en determinados municipios (art. 160-2.8)

Casos del **Oracle ciego** del ticket `W2-AR-13` (Aragón 160-1 y 160-2; módulo
`Aragon_depopulation_residence_deduction`). Cada valor esperado está calculado **a mano** desde el
texto legal fijado y desde la `catala-metadata` congelada por el Planner
(huella `5ebf92aeb459b079c66bee4093b88136a4fb0adc17f8ea4a3a850c4a287a9684`). No se ha leído ni
ejecutado el módulo ni los tests del Coder (`AGENTS.md` §5.2): si una aserción de este fichero
falla, el hallazgo es que el módulo o la spec están mal y se escala con el cierre JSON.

Texto fijado: `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (BOA-d-2005-90006, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`), artículos 160-1 y 160-2 completos.

## 1. El texto que fija la deducción

### Artículo 160-1. Régimen especial de fiscalidad diferenciada.

1\. Se establece un régimen de fiscalidad diferenciada en los impuestos sobre la Renta de las Personas Físicas, sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados y sobre Sucesiones y Donaciones en consideración del sistema de asentamientos de Aragón y el índice sintético de desarrollo territorial, al objeto de contribuir a la dinamización de la economía rural y a la fijación de la población en el medio rural de la Comunidad Autónoma de Aragón.

2\. Con carácter general, los beneficios del régimen especial de fiscalidad diferenciada establecidos en los artículos siguientes se aplicarán a personas y bienes que residan o se hallen radicados en alguna de las dos categorías siguientes y siempre que les corresponda un valor inferior a 100 en el Índice Sintético de Desarrollo Territorial elaborado conforme a la Estrategia de Ordenación Territorial de Aragón:

– Asentamientos rurales con alto riesgo de despoblación, que incluyen a los asentamientos que pertenecen a los Rangos VIII y IX de la estructura del sistema de asentamientos de Aragón.

– Asentamientos rurales con riesgo extremo de despoblación, que incluyen a los asentamientos que pertenecen al Rango X de la estructura del sistema de asentamientos de Aragón.

No obstante, el beneficio establecido en el apartado 8 del artículo 160-2 se aplicará a quienes, durante el tiempo establecido en el apartado 3 de este artículo, residan en asentamientos rurales con riesgo extremo de despoblación, que incluyen a los asentamientos que pertenecen al Rango X de la estructura del sistema de asentamientos de Aragón.

3\. Podrá acogerse a este régimen especial quien tenga su residencia habitual, durante el año natural en que se devengue la correspondiente obligación tributaria y en los cuatro siguientes, en alguno de los asentamientos rurales contemplados en el apartado 2 de este artículo. En el supuesto de un matrimonio que opte por la tributación conjunta, este requisito se entenderá cumplido cuando esta circunstancia concurra en cualquiera de los cónyuges.

Además de lo previsto en el párrafo anterior, deberán cumplirse las condiciones que se establecen a continuación en los siguientes supuestos:

1.º Cuando el beneficio fiscal se reconozca en función de la adquisición o mantenimiento de un determinado bien, si se trata de un inmueble, el mismo deberá radicar asimismo en alguno de los citados asentamientos rurales. Si la adquisición o mantenimiento se refiriese a bienes afectos a una actividad empresarial o profesional, la mayor parte del inmovilizado material de la misma deberá radicar en dichos asentamientos.

2.º Cuando el beneficio fiscal se reconozca en función de su destino al inicio de una actividad empresarial o profesional, la mayor parte del inmovilizado material de dicha actividad deberá radicar en uno de los asentamientos rurales contemplados en este artículo.

4\. Con carácter exclusivo respecto de los beneficios que se reconozcan en función de la adquisición de inmuebles o que atiendan a que los bienes adquiridos se destinen al inicio de una actividad empresarial o profesional, podrán igualmente acogerse a este régimen especial quienes, además de las condiciones del apartado anterior referidas a la ubicación de los inmuebles o del inmovilizado material, trasladen su residencia habitual a alguno de los asentamientos rurales contemplados en el apartado 2 de este artículo y la mantengan durante un plazo de cuatro años, contados a partir del momento de la adquisición del inmueble o de aquel en que se destine lo obtenido a la adquisición de activos afectos a la actividad económica respectivamente.

### Artículo 160-2. Beneficios fiscales en el Impuesto sobre la Renta de las Personas Físicas.

1\. Deducción de la cuota íntegra autonómica del impuesto por nacimiento o adopción del tercer hijo o sucesivos.

La deducción prevista en el artículo 110-2 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

2\. Deducción de la cuota íntegra autonómica del impuesto en atención al grado de discapacidad de alguno de los hijos.

La deducción prevista en el artículo 110-3 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

3\. Deducción de la cuota íntegra autonómica para las adopciones internacionales.

La deducción prevista en el artículo 110-4 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

4\. Deducción de la cuota íntegra autonómica del impuesto por el cuidado de personas dependientes.

La deducción prevista en el artículo 110-5 de este texto refundido será de 300 euros cuando resulte aplicable el régimen de fiscalidad diferenciada.

5\. Deducción de la cuota íntegra autonómica del impuesto por adquisición o rehabilitación de vivienda habitual en núcleos rurales o análogos.

La deducción prevista en el artículo 110-10 de este texto refundido será del 7,5 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

6\. Deducción de la cuota íntegra autonómica del impuesto por adquisición de libros de texto y material escolar.

6.1 La deducción prevista en el punto 2.1 del artículo 110-11 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

6.2 La deducción prevista en el punto 2.2 del artículo 110-11 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

7\. Deducción de la cuota íntegra autonómica del impuesto por gastos de guardería de hijos menores de 3 años.

Los límites establecidos en el artículo 110-17 de este texto refundido se incrementarán un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

8\. Deducción de la cuota íntegra autonómica del impuesto por residencia en determinados municipios.

Los contribuyentes a los que se refiere el último párrafo del apartado 2 del artículo 160-1 de este texto refundido podrán deducir 600 euros de la cuota íntegra autonómica del impuesto si la suma de su base liquidable general y de la base liquidable del ahorro es inferior a 35.000 euros en declaraciones individuales, e inferior a 50.000 euros en declaraciones conjuntas, siempre que la base imponible del ahorro, sea cual sea la modalidad de declaración, no supere los 4.000 euros. En el supuesto de tributación conjunta, la cuantía de la deducción será aplicable por cada uno de los contribuyentes que cumpla los requisitos establecidos.

9\. Las medidas contenidas en este artículo serán de aplicación desde el 1 de enero de 2023.

## 2. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud del texto | Entrada del `scope` | Operador (ADR 003 §1.1) |
| :--- | :--- | :--- | :--- |
| 160-2.8, requisito subjetivo | «Los contribuyentes a los que se refiere el último párrafo del apartado 2 del artículo 160-1» | `contributors_meeting_requirements` | no se calcula: lo acredita el llamador (ADR 003 §4.2) |
| 160-2.8, límite de renta individual | «la suma de su base liquidable general y de la base liquidable del ahorro es inferior a 35.000 euros en declaraciones individuales» | `general_taxable_base` + `savings_taxable_base`, `filing_mode = Individual` | «inferior a» → `<` |
| 160-2.8, límite de renta conjunta | «e inferior a 50.000 euros en declaraciones conjuntas» | ídem, `filing_mode = Joint` | «inferior a» → `<` |
| 160-2.8, límite de la base del ahorro | «siempre que la base imponible del ahorro … no supere los 4.000 euros» | `savings_tax_base` | «no supere» → `<=` |
| 160-2.8, cuantía | «podrán deducir 600 euros» | `deduction_per_contributor` (interno) | importe fijo, sin producto |
| 160-2.8, párrafo segundo | «En el supuesto de tributación conjunta, la cuantía … será aplicable por cada uno de los contribuyentes que cumpla los requisitos» | `contributors_meeting_requirements` | multiplicación por un entero |

Dos magnitudes distintas del ahorro conviven en el precepto y **las dos tienen entrada propia**: la
base **liquidable** del ahorro (`savings_taxable_base`) entra en la suma que se compara con 35.000 /
50.000, y la base **imponible** del ahorro (`savings_tax_base`) es la que se compara con 4.000. El
caso `Savings_Tax_Base_High_With_Low_Liquidable_Base` es el que separa las dos: suma cómodamente por
debajo del límite de renta y base imponible del ahorro por encima de 4.000.

## 3. Convenciones con las que se calculan los esperados

- **«Inferior a U» es `< U`, y el valor exacto queda fuera** (ADR 003 §1.1, fila «inferior a U»). Por
  eso `$35,000.00` y `$50,000.00` **no** dan derecho y el último importe con derecho es `$34,999.99`
  y `$49,999.99`. No entra aquí la regla de que «el límite pertenece al tramo inferior» (ADR 003
  §1.2): esa regla resuelve a quién pertenece un límite cuando hay **dos tramos contiguos**, y aquí
  el tramo de arriba no es otro importe sino la ausencia de deducción, además de que el texto dice
  expresamente «inferior a».
- **«No supere U» es `<= U`** (ADR 003 §1.1, fila «no supere»): `$4,000.00` de base imponible del
  ahorro **sí** da derecho y `$4,000.01` no. El mismo artículo usa `<` para 35.000 y 50.000 y `<=`
  para 4.000; el operador se elige por la fórmula, nunca por el número (ADR 003 §1.2, nota final).
- **Las dos condiciones son acumulativas**: el límite de renta va introducido por «si» y el de la
  base del ahorro por «siempre que», sin prelación entre ellos. Los cuatro casos de la tabla de
  verdad (§4) fijan que fallar una basta para que la deducción sea `$0`, y que cumplir una no salva
  a la otra.
- **La cuantía es fija**: «podrán deducir 600 euros», sin porcentaje ni tramo. No hay magnitud que
  redondear, porque `600 × n` con `n` entero es exacto en céntimos (ADR 003 §3.b): el `decimal` y el
  redondeo único de ADR 003 §3.d no intervienen en ningún caso de este fichero.
- **La multiplicación por contribuyente** se prueba en 1, 2 y 3 (600,00 / 1.200,00 / 1.800,00) y en
  el borde del entero: `0` y `-1` dan `$0`.
- **Suelo `$0`** (ADR 003 §4.1, regla de las deducciones de la Oleada 2): el importe de una
  deducción en cuota nunca es negativo. Un número de contribuyentes negativo (fuera del dominio del
  llamador) se acota en `$0` en lugar de producir `-$600.00`.
- **Bases negativas**: los arts. 48.a y 50.3 LIRPF permiten bases liquidables negativas y ADR 003
  §4.1 manda conservar el signo en las bases. `general_taxable_base` y `savings_taxable_base`
  negativas suman con su signo y la comparación se hace sobre la suma: `-$20,000.00 + -$5,000.00 =
  -$25,000.00` es «inferior a 35.000» y la deducción es `$600.00`.
- **Ningún caso divide**: el `scope` no tiene divisores (`zero_divisor_fields` vacío en el backlog) y
  todas sus operaciones son una suma de `money`, dos comparaciones y un producto por un entero.

## 4. Tabla de fronteras y de verdad

| Umbral | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| 35.000,00 (individual) | `$34,999.99` cumple | `$35,000.00` **no** cumple | `$35,000.01` no cumple |
| 50.000,00 (conjunta) | `$49,999.99` cumple | `$50,000.00` **no** cumple | `$50,000.01` no cumple |
| 4.000,00 (base imponible del ahorro) | `$3,999.99` cumple | `$4,000.00` **sí** cumple | `$4,000.01` no cumple |
| 600,00 (cuantía) | — | 1 contribuyente → `$600.00` | 2 contribuyentes → `$1,200.00` |

Tabla de verdad de la conjunción (persona que cumple los requisitos del art. 160-1 ya acreditada por
el llamador):

| Límite de renta | Límite de la base del ahorro | Deducción | Casos |
| :--- | :--- | :--- | :--- |
| cumple | cumple | 600 × contribuyentes | `Zero_Bases_Individual`, `Individual_Threshold_Below_By_One_Cent`, `Joint_Threshold_Below_By_One_Cent`, `Savings_Tax_Base_Exact` |
| cumple | no cumple | `$0` | `Savings_Tax_Base_Above_By_One_Cent`, `Savings_Tax_Base_Above_By_One_Cent_Joint`, `Negative_Sum_With_High_Savings_Tax_Base` |
| no cumple | cumple | `$0` | `Individual_Threshold_Exact`, `Joint_Limit_Not_Available_To_Individual`, `Joint_Threshold_Exact` |
| no cumple | no cumple | `$0` | `Both_Conditions_Fail_Joint`, `Negative_General_Base_With_Large_Savings_Base` |

## 5. Cuentas a mano de cada caso

| Caso | Contribuyentes | Base general | Base ahorro (liquidable) | Suma | Límite | Base imponible ahorro | Deducción |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Zero_Bases_Individual` | 1 | $0.00 | $0.00 | $0.00 | < 35.000 ✔ | $0.00 ✔ | **$600.00** |
| `Base_One_Cent_Individual` | 1 | $0.01 | $0.00 | $0.01 | ✔ | $0.00 ✔ | **$600.00** |
| `Individual_Threshold_Below_By_One_Cent` | 1 | $20,000.00 | $14,999.99 | $34,999.99 | ✔ | $2,000.00 ✔ | **$600.00** |
| `Individual_Threshold_Exact` | 1 | $20,000.00 | $15,000.00 | $35,000.00 | ✘ | $2,000.00 ✔ | **$0.00** |
| `Individual_Threshold_Above_By_One_Cent` | 1 | $20,000.00 | $15,000.01 | $35,000.01 | ✘ | $2,000.00 ✔ | **$0.00** |
| `Joint_Limit_Not_Available_To_Individual` | 1 | $30,000.00 | $19,999.99 | $49,999.99 | ✘ (individual) | $3,000.00 ✔ | **$0.00** |
| `Joint_Threshold_Below_By_One_Cent` | 2 | $30,000.00 | $19,999.99 | $49,999.99 | ✔ (conjunta) | $3,000.00 ✔ | **$1,200.00** |
| `Joint_Threshold_Exact` | 2 | $30,000.00 | $20,000.00 | $50,000.00 | ✘ | $3,000.00 ✔ | **$0.00** |
| `Joint_Threshold_Above_By_One_Cent` | 2 | $30,000.00 | $20,000.01 | $50,000.01 | ✘ | $3,000.00 ✔ | **$0.00** |
| `Joint_Ignores_Individual_Threshold` | 2 | $20,000.00 | $15,000.00 | $35,000.00 | ✔ (conjunta) | $2,000.00 ✔ | **$1,200.00** |
| `Savings_Tax_Base_Below_By_One_Cent` | 1 | $5,000.00 | $5,000.00 | $10,000.00 | ✔ | $3,999.99 ✔ | **$600.00** |
| `Savings_Tax_Base_Exact` | 1 | $5,000.00 | $5,000.00 | $10,000.00 | ✔ | $4,000.00 ✔ | **$600.00** |
| `Savings_Tax_Base_Above_By_One_Cent` | 1 | $5,000.00 | $5,000.00 | $10,000.00 | ✔ | $4,000.01 ✘ | **$0.00** |
| `Savings_Tax_Base_Exact_Joint` | 2 | $10,000.00 | $10,000.00 | $20,000.00 | ✔ | $4,000.00 ✔ | **$1,200.00** |
| `Savings_Tax_Base_Above_By_One_Cent_Joint` | 2 | $10,000.00 | $10,000.00 | $20,000.00 | ✔ | $4,000.01 ✘ | **$0.00** |
| `Savings_Tax_Base_Zero` | 1 | $10,000.00 | $0.00 | $10,000.00 | ✔ | $0.00 ✔ | **$600.00** |
| `Savings_Tax_Base_Negative` | 1 | $10,000.00 | $0.00 | $10,000.00 | ✔ | -$1,000.00 ✔ | **$600.00** |
| `Savings_Tax_Base_High_With_Low_Liquidable_Base` | 1 | $0.00 | $1,000.00 | $1,000.00 | ✔ | $4,500.00 ✘ | **$0.00** |
| `Fixed_Amount_One_Contributor` | 1 | $5,000.00 | $5,000.00 | $10,000.00 | ✔ | $1,000.00 ✔ | **$600.00** |
| `Fixed_Amount_Two_Contributors_Joint` | 2 | $5,000.00 | $5,000.00 | $10,000.00 | ✔ | $1,000.00 ✔ | **$1,200.00** |
| `Fixed_Amount_Three_Contributors_Joint` | 3 | $5,000.00 | $5,000.00 | $10,000.00 | ✔ | $1,000.00 ✔ | **$1,800.00** |
| `Zero_Contributors` | 0 | $5,000.00 | $5,000.00 | $10,000.00 | ✔ | $1,000.00 ✔ | **$0.00** |
| `Negative_Contributors_Count` | -1 | $5,000.00 | $5,000.00 | $10,000.00 | ✔ | $1,000.00 ✔ | **$0.00** |
| `Individual_Two_Contributors` | 2 | $5,000.00 | $5,000.00 | $10,000.00 | ✔ (individual) | $1,000.00 ✔ | **$1,200.00** |
| `General_Base_Negative` | 1 | -$5,000.00 | $10,000.00 | $5,000.00 | ✔ | $2,000.00 ✔ | **$600.00** |
| `Both_Bases_Negative` | 1 | -$20,000.00 | -$5,000.00 | -$25,000.00 | ✔ | -$1,000.00 ✔ | **$600.00** |
| `Negative_Sum_With_High_Savings_Tax_Base` | 1 | -$1,000.00 | $0.00 | -$1,000.00 | ✔ | $5,000.00 ✘ | **$0.00** |
| `Negative_General_Base_With_Large_Savings_Base` | 1 | -$100,000.00 | $141,000.00 | $41,000.00 | ✘ | -$1,500.00 ✔ | **$0.00** |
| `Both_Conditions_Fail_Joint` | 2 | $40,000.00 | $21,000.00 | $61,000.00 | ✘ (conjunta) | $6,000.00 ✘ | **$0.00** |

`Zero_Bases_Individual` y `Individual_Threshold_Below_By_One_Cent` dan los mismos `$600.00` con
sumas de `$0.00` y de `$34,999.99`: la cuantía no es proporcional a la base, es fija. Y
`Fixed_Amount_One_Contributor` frente a `Base_One_Cent_Individual` prueba el punto `$0.01` de la
base frente al `$0` de `Zero_Bases_Individual`.

## 6. Lo que este artículo no tiene, y por qué no se prueba

- **No hay escala ni tramos** (la lista de comprobación del backlog pide las fronteras de la escala
  autonómica): el art. 160-2.8 no remite a ninguna escala ni transcribe ninguna columna «Cuota
  íntegra»; la cuantía es un importe fijo de 600 euros. La coherencia de una columna «cuota íntegra»
  del BOE no tiene objeto aquí, y la escala de Aragón es el objeto del ticket `W2-AR-01`.
- **No hay cadena de excepciones `label` / `exception`**: el artículo no hace prevalecer un supuesto
  sobre otro, acumula los dos límites («si … siempre que …»). Modelarlos como excepciones hermanas
  sería un `Conflict` inventado y con condiciones negativas sería el atajo que prohíbe `AGENTS.md`
  §1.2. Lo que se prueba es la conjunción: tabla de verdad de §4.
- **No hay listas**: la `catala-metadata` congelada no declara ninguna entrada de tipo lista, así que
  no existen lista vacía ni de un solo elemento que probar. En su lugar se prueba el extremo del
  único entero, `contributors_meeting_requirements`, en `0` y `-1` (`Zero_Contributors`,
  `Negative_Contributors_Count`).
- **No hay fechas ni duraciones**: el requisito temporal del art. 160-1.3 («durante el año natural en
  que se devengue … y en los cuatro siguientes») y la residencia en el Rango X del último párrafo del
  art. 160-1.2 son hechos que el llamador acredita con el entero
  `contributors_meeting_requirements` (ADR 003 §4.2: nada que no esté en `sources/` se modela); el
  `scope` no recibe ni una fecha, así que no hay fin de mes ni 29 de febrero que probar.
- **No hay divisor**: `zero_divisor_fields` está vacío en el backlog y el `scope` no divide por
  ninguna entrada. La clase declarada por el ticket es solo `negative_money`, y su evidencia son los
  importes negativos literales de los casos `General_Base_Negative`, `Both_Bases_Negative`,
  `Negative_Sum_With_High_Savings_Tax_Base`, `Negative_General_Base_With_Large_Savings_Base` y
  `Savings_Tax_Base_Negative`.

## 7. Los casos

### 7.1 Importe `$0` y `$0.01` de base, y la cuantía fija

```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Zero_Bases_Individual:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Zero_Bases_Individual:
  # Punto $0 de los tres importes: 0,00 + 0,00 = 0,00 < 35.000,00 ✔; 0,00 <= 4.000,00 ✔ → 600,00.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Base_One_Cent_Individual:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Base_One_Cent_Individual:
  # Punto $0,01: 0,01 + 0,00 = 0,01 < 35.000,00 ✔ → 600,00 (la cuantía no es proporcional).
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Fixed_Amount_One_Contributor:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Fixed_Amount_One_Contributor:
  # «podrán deducir 600 euros»: 5.000,00 + 5.000,00 = 10.000,00 < 35.000,00 ✔; 1.000,00 <= 4.000,00
  # ✔; un contribuyente → 600,00 × 1 = 600,00.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $5,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $600.00
```

### 7.2 Frontera de 35.000,00 euros en declaración individual

```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Individual_Threshold_Below_By_One_Cent:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Individual_Threshold_Below_By_One_Cent:
  # u - 0,01: 20.000,00 + 14.999,99 = 34.999,99 < 35.000,00 ✔; 2.000,00 <= 4.000,00 ✔ → 600,00.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $14,999.99
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Individual_Threshold_Exact:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Individual_Threshold_Exact:
  # u: 20.000,00 + 15.000,00 = 35.000,00. «es inferior a 35.000 euros» → 35.000,00 no es inferior a
  # 35.000,00 (ADR 003 §1.1) → sin derecho → 0,00, aunque la base imponible del ahorro (2.000,00)
  # esté por debajo del límite de 4.000,00.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Individual_Threshold_Above_By_One_Cent:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Individual_Threshold_Above_By_One_Cent:
  # u + 0,01: 20.000,00 + 15.000,01 = 35.000,01 → no cumple → 0,00.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $15,000.01
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Joint_Limit_Not_Available_To_Individual:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Joint_Limit_Not_Available_To_Individual:
  # El límite de 50.000 euros es solo «en declaraciones conjuntas»: la misma suma de 49.999,99 con
  # `filing_mode = Individual` se mide contra 35.000,00 y no cumple → 0,00.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $19,999.99
  definition result.savings_tax_base equals $3,000.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $0.00
```

### 7.3 Frontera de 50.000,00 euros en declaración conjunta

```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Joint_Threshold_Below_By_One_Cent:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Joint_Threshold_Below_By_One_Cent:
  # u - 0,01 en conjunta: 30.000,00 + 19.999,99 = 49.999,99 < 50.000,00 ✔; 3.000,00 <= 4.000,00 ✔.
  # Dos contribuyentes con los requisitos (art. 160-2.8, párrafo segundo): 600,00 × 2 = 1.200,00.
  definition result.contributors_meeting_requirements equals 2
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $19,999.99
  definition result.savings_tax_base equals $3,000.00
  definition result.filing_mode equals Joint
  assertion result.depopulation_residence_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Joint_Threshold_Exact:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Joint_Threshold_Exact:
  # u: 30.000,00 + 20.000,00 = 50.000,00. «e inferior a 50.000 euros en declaraciones conjuntas»
  # → el valor exacto queda fuera → 0,00 · 2 = 0,00.
  definition result.contributors_meeting_requirements equals 2
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.filing_mode equals Joint
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Joint_Threshold_Above_By_One_Cent:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Joint_Threshold_Above_By_One_Cent:
  # u + 0,01: 30.000,00 + 20.000,01 = 50.000,01 → no cumple → 0,00.
  definition result.contributors_meeting_requirements equals 2
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.01
  definition result.savings_tax_base equals $3,000.00
  definition result.filing_mode equals Joint
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Joint_Ignores_Individual_Threshold:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Joint_Ignores_Individual_Threshold:
  # La suma es exactamente 35.000,00, que en individual no daría derecho (caso
  # `Individual_Threshold_Exact`), pero en conjunta el único límite es 50.000,00 y 35.000,00 <
  # 50.000,00 ✔ → 600,00 × 2 = 1.200,00. Es el par que prueba que cada modalidad usa su umbral.
  definition result.contributors_meeting_requirements equals 2
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Joint
  assertion result.depopulation_residence_deduction = $1,200.00
```

### 7.4 Frontera de 4.000,00 euros de base imponible del ahorro

```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Below_By_One_Cent:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Below_By_One_Cent:
  # u - 0,01: base imponible del ahorro 3.999,99 <= 4.000,00 ✔; suma 5.000,00 + 5.000,00 = 10.000,00
  # < 35.000,00 ✔ → 600,00.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $5,000.00
  definition result.savings_tax_base equals $3,999.99
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Exact:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Exact:
  # u: 4.000,00. «no supere los 4.000 euros» → <= (ADR 003 §1.1), así que 4.000,00 sí cumple → 600,00.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $5,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Above_By_One_Cent:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Above_By_One_Cent:
  # u + 0,01: 4.000,01 > 4.000,00 ✘ → 0,00 aunque la suma (10.000,00) esté muy por debajo del
  # límite de renta: «siempre que» es una segunda condición acumulativa.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $5,000.00
  definition result.savings_tax_base equals $4,000.01
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Exact_Joint:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Exact_Joint:
  # El límite de 4.000 euros es el mismo «sea cual sea la modalidad de declaración»: 4.000,00 ✔ en
  # conjunta; suma 10.000,00 + 10.000,00 = 20.000,00 < 50.000,00 ✔ → 600,00 × 2 = 1.200,00.
  definition result.contributors_meeting_requirements equals 2
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Joint
  assertion result.depopulation_residence_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Above_By_One_Cent_Joint:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Above_By_One_Cent_Joint:
  # 4.000,01 ✘ en conjunta con la suma muy por debajo de 50.000,00 → 0,00 · 2 = 0,00.
  definition result.contributors_meeting_requirements equals 2
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.savings_tax_base equals $4,000.01
  definition result.filing_mode equals Joint
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Zero:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Zero:
  # Punto $0 de la base imponible del ahorro: 0,00 <= 4.000,00 ✔; suma 10.000,00 < 35.000,00 ✔ → 600,00.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_High_With_Low_Liquidable_Base:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_High_With_Low_Liquidable_Base:
  # El precepto mide la base LIQUIDABLE del ahorro en la suma (0,00 + 1.000,00 = 1.000,00 < 35.000,00
  # ✔) y la base IMPONIBLE del ahorro en el límite de 4.000 (4.500,00 ✘) → 0,00. Es el caso que
  # separa `savings_taxable_base` de `savings_tax_base`.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.savings_tax_base equals $4,500.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $0.00
```

### 7.5 Cuantía fija por contribuyente y borde del entero

```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Fixed_Amount_Two_Contributors_Joint:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Fixed_Amount_Two_Contributors_Joint:
  # «la cuantía de la deducción será aplicable por cada uno de los contribuyentes que cumpla los
  # requisitos»: 600,00 × 2 = 1.200,00.
  definition result.contributors_meeting_requirements equals 2
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $5,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Joint
  assertion result.depopulation_residence_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Fixed_Amount_Three_Contributors_Joint:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Fixed_Amount_Three_Contributors_Joint:
  # Tres contribuyentes con los requisitos: 600,00 × 3 = 1.800,00 (no hay tope conjunto ni prorrateo).
  definition result.contributors_meeting_requirements equals 3
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $5,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Joint
  assertion result.depopulation_residence_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Zero_Contributors:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Zero_Contributors:
  # Ningún contribuyente cumple el requisito subjetivo aunque la renta lo permita: 600,00 × 0 = 0,00.
  definition result.contributors_meeting_requirements equals 0
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $5,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Joint
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Negative_Contributors_Count:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Negative_Contributors_Count:
  # Un número de contribuyentes negativo está fuera del dominio del llamador (ADR 003 §4.4), y el
  # importe de una deducción en cuota nunca es negativo: 600,00 × (-1) = -600,00 se acota en $0
  # (ADR 003 §4.1, regla de las deducciones de la Oleada 2).
  definition result.contributors_meeting_requirements equals -1
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $5,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Joint
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Individual_Two_Contributors:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Individual_Two_Contributors:
  # Combinación que no puede darse en una declaración individual real (solo hay un contribuyente) y
  # que se fija para que la multiplicación no dependa de la modalidad: con renta cumplida la cuantía
  # es 600,00 × 2 = 1.200,00. Ver la duda abierta del cierre JSON sobre si el párrafo segundo debe
  # limitarse a la tributación conjunta.
  definition result.contributors_meeting_requirements equals 2
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $5,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $1,200.00
```

### 7.6 Clase `negative_money`: bases e importes negativos literales

```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_General_Base_Negative:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_General_Base_Negative:
  # Base liquidable general negativa (arts. 48.a y 50.3 LIRPF; ADR 003 §4.1 conserva el signo):
  # -5.000,00 + 10.000,00 = 5.000,00 < 35.000,00 ✔; 2.000,00 <= 4.000,00 ✔ → 600,00.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Both_Bases_Negative:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Both_Bases_Negative:
  # Las dos bases liquidables negativas: -20.000,00 + -5.000,00 = -25.000,00 < 35.000,00 ✔ y la base
  # imponible del ahorro negativa (-1.000,00) no supera 4.000,00 ✔ → 600,00. La suma negativa no
  # recorta la deducción: el importe es fijo.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals -$20,000.00
  definition result.savings_taxable_base equals -$5,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Negative:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Savings_Tax_Base_Negative:
  # Base imponible del ahorro negativa: -1.000,00 <= 4.000,00 ✔; suma 10.000,00 < 35.000,00 ✔ → 600,00.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Negative_Sum_With_High_Savings_Tax_Base:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Negative_Sum_With_High_Savings_Tax_Base:
  # -1.000,00 + 0,00 = -1.000,00 < 35.000,00 ✔, pero la base imponible del ahorro 5.000,00 > 4.000,00
  # ✘ → 0,00: una suma negativa no rescata la segunda condición.
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Negative_General_Base_With_Large_Savings_Base:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Negative_General_Base_With_Large_Savings_Base:
  # Una base general negativa no cancela la del ahorro en la comparación: -100.000,00 + 141.000,00 =
  # 41.000,00, que no es inferior a 35.000,00 ✘ → 0,00 (la base imponible del ahorro -1.500,00 sí
  # cabría, pero las dos condiciones son acumulativas).
  definition result.contributors_meeting_requirements equals 1
  definition result.general_taxable_base equals -$100,000.00
  definition result.savings_taxable_base equals $141,000.00
  definition result.savings_tax_base equals -$1,500.00
  definition result.filing_mode equals Individual
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Depopulation_Both_Conditions_Fail_Joint:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_Oracle_Aragon_Depopulation_Both_Conditions_Fail_Joint:
  # Cuarta fila de la tabla de verdad: 40.000,00 + 21.000,00 = 61.000,00 no es inferior a 50.000,00
  # ✘ y la base imponible del ahorro 6.000,00 > 4.000,00 ✘ → 0,00 · 2 = 0,00.
  definition result.contributors_meeting_requirements equals 2
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $21,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  assertion result.depopulation_residence_deduction = $0.00
```
