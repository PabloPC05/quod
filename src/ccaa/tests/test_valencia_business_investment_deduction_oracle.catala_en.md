> Using Valencia_business_investment_deduction

# Tests (Oracle) — W2-CV-20 Deducción por inversión en acciones o participaciones de entidades nuevas (art. 4.Uno.z)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md` §5.2).
No se ha leído ni ejecutado el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que la
implementación (o la especificación congelada) no reproduce el BOE, y se escala con el cierre JSON del
ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letra z)**, números 1, 2 y 3
(líneas 638-668), con el **artículo 4, apartado Seis** (línea 832) como definición del «municipio en
riesgo de despoblamiento» que usa el número 2. La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/comunitat_valenciana.json`, con huella
`bbbf0a1a9de08ce97b38c3e31a489ed24edc7b0a88a72f84c26ecc57ab65ae5d`.

## 0. Texto de partida (cita literal)

**4.Uno.z).1, encabezamiento (línea 638):** «z) 1. Los contribuyentes podrán deducir en la cuota
íntegra autonómica, y con límite de 6.600 euros, el 30 % de las cantidades invertidas durante el
ejercicio en la suscripción y desembolso de acciones o participaciones sociales como consecuencia de
acuerdos de constitución o de ampliación de capital de sociedades anónimas, de responsabilidad limitada
y sociedades laborales o de aportaciones voluntarias u obligatorias efectuadas por los socios a las
sociedades cooperativas, siempre que se cumplan los siguientes requisitos:».

**4.Uno.z).2 (línea 660):** «2. La deducción regulada en el número 1 podrá incrementarse en un 15 %
adicional, con límite de 15.000 euros, cuando, además de cumplir los requisitos anteriores, las
entidades receptoras de fondos cumplan alguna de las siguientes condiciones:».
Sus tres guiones (líneas 662, 664 y 666): «Acrediten ser pequeñas y medianas empresas innovadoras a los
efectos del Real decreto 475/2014, de 13 de junio, sobre bonificaciones en la cotización a la Seguridad
Social del personal investigador, o estén participadas por universidades u organismos de
investigación.», «Tengan su domicilio fiscal en algún municipio en riesgo de despoblamiento.» y «Sean
calificados como Empresas Emergentes de la Comunitat Valenciana.»

**4.Uno.z).3 (línea 668):** «3. En el supuesto de que el contribuyente carezca de cuota íntegra
autonómica suficiente para aplicarse la totalidad o parte de la presente deducción en el periodo en que
se genere el derecho a su aplicación, el importe no deducido podrá aplicarse en los tres períodos
impositivos siguientes hasta agotar, en su caso, su importe total.»

**4.Sexto (línea 832):** «Seis. A los efectos de esta ley, para que un municipio sea considerado en
riesgo de despoblamiento deberá ser beneficiario del Fondo de Cooperación Municipal para la lucha
contra el despoblamiento de los municipios de la Comunitat Valenciana en el ejercicio presupuestario en
el que se produzca el devengo del impuesto, o en el anterior, por cumplir los requisitos establecidos
en la Ley 5/2023, de 13 de abril, integral de medidas contra el despoblamiento y por la equidad
territorial de la Comunitat Valenciana.»

Los requisitos de la entidad (números 1 a 4 de la letra b), la escritura pública de la letra c) y el
mantenimiento de las participaciones de la letra d) son hechos del llamador y no entran en el contrato
congelado: la nota del ticket lo dice expresamente y este fichero no los reintroduce.

## 1. Convenciones con las que se fijan los valores esperados

1. **La inversión deducible es la inversión menos la parte subvencionada, con suelo en cero.**
   `deductible_investment = max(0; investment_amount − public_subsidy_amount)`. El suelo es el de
   ADR 003 §4.1 y se aplica a la diferencia, no al resultado final: `10.000,00` invertidos y
   `12.000,00` de subvención dan base `0,00` y deducción `0,00` (§4, caso 20).
2. **Dos porcentajes sobre la misma base, dos topes independientes, una sola conversión a `money`**
   (`rounding_notes` del ticket y ADR 003 §3.d.1):
   `deducción = min(0,30 × D; 6.600,00) + (si condiciones: min(0,15 × D; 15.000,00); si no: 0,00)`,
   con `D = deductible_investment` y una única conversión a `money` al final. El tope de `6.600,00` es
   del número 1 y el de `15.000,00` del incremento del número 2: «podrá incrementarse en un 15 %
   adicional, con límite de 15.000 euros» topa el incremento, no la suma (§3, casos 12 a 17).
3. **El tope de `6.600,00` es un tope sobre la CUOTA, no sobre la base.** El encabezamiento dice
   «podrán deducir en la cuota íntegra autonómica, y con límite de 6.600 euros, el 30 % de las
   cantidades invertidas», de modo que el 30 % se aplica antes y el límite recorta el resultado. El
   límite se alcanza con una inversión de `22.000,00` (30 % × 22.000,00 = 6.600,00 exactos) y el
   incremento del número 2 con `100.000,00` (15 % × 100.000,00 = 15.000,00 exactos).
4. **Contraste del §12 de ADR 005 (Comunitat Valenciana):** el coeficiente de la base liquidable no
   interviene aquí, porque el art. 4.Cuatro (línea 812) **no** incluye la letra z) en la lista de
   letras sujetas al límite de 30.000 / 47.000 euros. En consecuencia el contrato congelado no recibe
   base liquidable ni coeficiente, y este fichero no los inventa.
5. **Redondeo del céntimo:** `money` redondea a dos decimales **alejándose de cero** en la conversión
   única (ADR 003 §3.d, fijado en `src/core/fiscal_types.catala_en.md` §4). De ahí 0,003 → `0,00`,
   0,006 → `0,01` y 9.899,964 → `9.899,96`.
6. **Suelo `$0` en la deducción y en cada sumando** (ADR 003 §4.1): `6.600,00 + 15.000,00` nunca baja
   de cero, y con la inversión negativa del §5 el resultado es `0,00`.
7. **Caso base del fichero:** `investment_amount = $10,000.00`, `public_subsidy_amount = $0.00` y
   `additional_increment_conditions_met = false`. Aritmética a mano: D = 10.000,00; 0,30 × 10.000,00 =
   3.000,00, muy por debajo del tope; sin incremento → **3.000,00** (§2, caso 1).
8. **Las fronteras de los porcentajes no son entradas.** El 30 % y el 15 % son constantes del precepto
   y no campos del contrato: sus puntos «exactos» se prueban con la base que los produce al céntimo
   (casos 1 y 7 para el 30 %, casos 12 y 15 para el 15 %), no con un porcentaje de entrada que el
   llamador pudiera mover. El umbral en dinero del backlog (`$6.600,00`, `$15.000,00`) se prueba en tres
   puntos —`u−0,01`, `u` y `u+0,01`— y el tope hace **inaccesible** el cuarto valor por arriba:
   `$6,600.01` y `$15,000.01` son importes que la deducción no puede alcanzar nunca, y los casos 5, 8,
   16 y 18 lo documentan atacando el punto por el lado de la inversión (`22.000,01`, `22.000,03`,
   `100.000,07`, `99.999,99`).
9. **Las condiciones del número 2 llegan atestadas.** El contrato recibe un único booleano que resume
   los tres guiones de las líneas 662 a 666; la definición del guion segundo está en el art. 4.Sexto.
10. **El arrastre del número 3 es del llamador** (nota del ticket): el «importe no deducido» se aplica
    en los tres períodos siguientes, fuera de este *scope*, y ningún caso lo simula.

## 2. El 30 % y las fronteras del límite de 6.600 euros

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Base_Thirty_Percent:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Base_Thirty_Percent:
  # Caso base: D = 10.000,00 − 0,00 = 10.000,00. 0,30 × 10.000,00 = 3.000,00, por debajo del tope.
  # Sin condiciones del número 2 → 3.000,00 + 0,00 = $3,000.00.
  definition result.investment_amount equals $10,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Investment_Zero:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Investment_Zero:
  # Suelo de la frontera inferior: D = 0,00 → 0,30 × 0,00 = 0,00 → $0.00.
  definition result.investment_amount equals $0.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Investment_One_Cent:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Investment_One_Cent:
  # Un céntimo: 0,30 × 0,01 = 0,003 → redondeo a dos decimales hacia fuera de cero → 0,00.
  definition result.investment_amount equals $0.01
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Investment_Two_Cents:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Investment_Two_Cents:
  # Dos céntimos: 0,30 × 0,02 = 0,006 → redondeo → 0,01. Es el primer importe que devenga deducción.
  definition result.investment_amount equals $0.02
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Cap_Minus_One_Cent:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Cap_Minus_One_Cent:
  # u−0,01 del límite del número 1 por el lado de la cuota: 0,30 × 21.999,97 = 6.599,991 → 6.599,99,
  # todavía por debajo del tope de 6.600,00. La inversión que produce 6.599,99 exactos es 21.999,97.
  definition result.investment_amount equals $21,999.97
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $6,599.99
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Cap_Exactly:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Cap_Exactly:
  # u del límite del número 1: 0,30 × 22.000,00 = 6.600,00 exactos, que es el «límite de 6.600 euros».
  # A partir de aquí el tope y el producto coinciden → $6,600.00.
  definition result.investment_amount equals $22,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $6,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Investment_Plus_One_Cent:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Investment_Plus_One_Cent:
  # u+0,01 del umbral por el lado de la inversión: 0,30 × 22.000,01 = 6.600,003, que ya supera el tope;
  # el tope lo deja en 6.600,00. El valor $6,600.01 no es alcanzable: el tope lo impide.
  definition result.investment_amount equals $22,000.01
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $6,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Cap_Bites_Without_Rounding_Help:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Cap_Bites_Without_Rounding_Help:
  # Caso que separa el tope del redondeo: 0,30 × 22.000,03 = 6.600,009, que redondeado daría 6.600,01
  # ($6,600.01) si el tope no existiera. Con «límite de 6.600 euros» → $6,600.00.
  definition result.investment_amount equals $22,000.03
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $6,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Cap_Far_Above:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Cap_Far_Above:
  # Muy por encima del tope: 0,30 × 30.000,00 = 9.000,00 → recortado a $6,600.00.
  definition result.investment_amount equals $30,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $6,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Cap_Extreme_Without_Increment:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Cap_Extreme_Without_Increment:
  # Un millón invertido sin cumplir el número 2: 0,30 × 1.000.000,00 = 300.000,00, recortado al tope
  # del número 1. El tope del incremento no se aplica porque el incremento no se devenga → $6,600.00.
  definition result.investment_amount equals $1,000,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $6,600.00
```

## 3. El 15 % adicional y las fronteras del límite de 15.000 euros

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Increment_Fifteen_Percent:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Increment_Fifteen_Percent:
  # Condiciones del número 2 cumplidas: 0,30 × 1.000,00 = 300,00 y 0,15 × 1.000,00 = 150,00.
  # Suma en decimal 450,00, una sola conversión a money → $450.00.
  definition result.investment_amount equals $1,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Increment_Ten_Thousand:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Increment_Ten_Thousand:
  # 0,30 × 10.000,00 = 3.000,00 y 0,15 × 10.000,00 = 1.500,00 → 4.500,00 = $4,500.00.
  definition result.investment_amount equals $10,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $4,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_No_Increment_Without_Conditions:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_No_Increment_Without_Conditions:
  # Contraprueba del caso anterior con el mismo importe: sin las condiciones del número 2 no hay 15 %
  # («cuando ... las entidades receptoras de fondos cumplan alguna de las siguientes condiciones»).
  # 0,30 × 10.000,00 = 3.000,00 → $3,000.00, no 4.500,00.
  definition result.investment_amount equals $10,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Two_Caps_Together:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Two_Caps_Together:
  # En el punto donde el número 1 topa: 0,30 × 22.000,00 = 6.600,00 y 0,15 × 22.000,00 = 3.300,00.
  # Los dos topes son independientes → 6.600,00 + 3.300,00 = $9,900.00.
  definition result.investment_amount equals $22,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $9,900.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Additional_Cap_Minus_One_Cent:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Additional_Cap_Minus_One_Cent:
  # u−0,01 del límite del número 2 por el lado de la cuota: 0,15 × 99.999,93 = 14.999,9895 → 14.999,99,
  # y el 30 % (29.999,979) queda recortado en 6.600,00. Total 21.599,99 → $21,599.99.
  definition result.investment_amount equals $99,999.93
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $21,599.99
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Additional_Cap_Exactly:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Additional_Cap_Exactly:
  # u del límite del número 2: 0,15 × 100.000,00 = 15.000,00 exactos («con límite de 15.000 euros»),
  # más 6.600,00 del número 1 → $21,600.00. Si el límite de 15.000 se leyera sobre el total y no sobre
  # el incremento, este caso daría 15.000,00 y el caso 15 del §3 sería indistinguible del 17.
  definition result.investment_amount equals $100,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $21,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Investment_Plus_One_Cent_Limit:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Investment_Plus_One_Cent_Limit:
  # u+0,01 del umbral por el lado de la inversión: 0,15 × 100.000,01 = 15.000,0015, ya por encima del
  # tope, que lo deja en 15.000,00; 6.600,00 + 15.000,00 → $21,600.00. El valor $15,000.01 no es
  # alcanzable con el tope del número 2.
  definition result.investment_amount equals $100,000.01
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $21,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Additional_Cap_Bites:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Additional_Cap_Bites:
  # Caso que separa el tope del redondeo en el incremento: 0,15 × 100.000,07 = 15.000,0105, que
  # redondeado daría 15.000,01 ($15,000.01) sin tope. Con el tope → 6.600,00 + 15.000,00 = $21,600.00.
  definition result.investment_amount equals $100,000.07
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $21,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Single_Rounding_Touches_Cap:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Single_Rounding_Touches_Cap:
  # 0,15 × 99.999,99 = 14.999,9985, que por sí solo redondea a 15.000,00 (el tope); el 30 % queda en
  # 6.600,00. La suma en decimal es 21.599,9985 → una sola conversión → $21,600.00.
  definition result.investment_amount equals $99,999.99
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $21,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Both_Caps_Far_Above:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Both_Caps_Far_Above:
  # Los dos topes muerden: 0,30 × 200.000,00 = 60.000,00 → 6.600,00 y 0,15 × 200.000,00 = 30.000,00 →
  # 15.000,00 → $21,600.00, que es la deducción máxima del precepto (6.600,00 + 15.000,00).
  definition result.investment_amount equals $200,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $21,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Increment_Mid_Range:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Increment_Mid_Range:
  # 0,30 × 50.000,00 = 15.000,00 → tope 6.600,00; 0,15 × 50.000,00 = 7.500,00 sin tocar su límite →
  # $14,100.00.
  definition result.investment_amount equals $50,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $14,100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Increment_Zero_Investment:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Increment_Zero_Investment:
  # Condiciones cumplidas pero nada invertido: 0,30 × 0,00 = 0,00 y 0,15 × 0,00 = 0,00 → $0.00.
  definition result.investment_amount equals $0.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Single_Rounding_Discriminator:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Single_Rounding_Discriminator:
  # Caso que separa el redondeo único de los dos redondeos (ADR 003 §3.d.1 y rounding_notes):
  # 0,30 × 21.999,92 = 6.599,976 y 0,15 × 21.999,92 = 3.299,988. Suma en decimal = 9.899,964, que se
  # convierte una sola vez → $9,899.96. Redondeando cada sumando saldría 6.599,98 + 3.299,99 = 9.899,97.
  definition result.investment_amount equals $21,999.92
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $9,899.96
```

## 4. La parte subvencionada de la inversión

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Subsidy_Partial:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Subsidy_Partial:
  # D = 10.000,00 − 4.000,00 = 6.000,00; 0,30 × 6.000,00 = 1.800,00 → $1,800.00.
  definition result.investment_amount equals $10,000.00
  definition result.public_subsidy_amount equals $4,000.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Subsidy_Equals_Investment:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Subsidy_Equals_Investment:
  # D = 10.000,00 − 10.000,00 = 0,00; 0,30 × 0,00 = 0,00 → $0.00.
  definition result.investment_amount equals $10,000.00
  definition result.public_subsidy_amount equals $10,000.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Subsidy_Exceeds_Investment:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Subsidy_Exceeds_Investment:
  # D = 10.000,00 − 12.000,00 = −2.000,00. El suelo de ADR 003 §4.1 deja la base en 0,00 y la deducción
  # en $0.00: la subvención que sobra no genera una deducción negativa.
  definition result.investment_amount equals $10,000.00
  definition result.public_subsidy_amount equals $12,000.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Subsidy_At_Cap_Investment:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Subsidy_At_Cap_Investment:
  # D = 22.000,00 − 2.000,00 = 20.000,00; 0,30 × 20.000,00 = 6.000,00, dentro del tope → $6,000.00.
  definition result.investment_amount equals $22,000.00
  definition result.public_subsidy_amount equals $2,000.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Subsidy_With_Increment:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Subsidy_With_Increment:
  # D = 100.000,00 − 10.000,00 = 90.000,00; 0,30 × 90.000,00 = 27.000,00 → 6.600,00 y
  # 0,15 × 90.000,00 = 13.500,00 → total 20.100,00 = $20,100.00.
  definition result.investment_amount equals $100,000.00
  definition result.public_subsidy_amount equals $10,000.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $20,100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Subsidy_Cancels_With_Increment:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Subsidy_Cancels_With_Increment:
  # D = 10.000,00 − 10.000,00 = 0,00 con las condiciones del número 2 cumplidas: 0,00 + 0,00 → $0.00.
  definition result.investment_amount equals $10,000.00
  definition result.public_subsidy_amount equals $10,000.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $0.00
```

## 5. Clase de entrada `negative_money`: importes negativos literales

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Negative_Investment:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Negative_Investment:
  # Importe negativo literal en la inversión: D = max(0; −5.000,00) = 0,00 → $0.00. El suelo del §4.1
  # impide que un dato imposible produzca una deducción negativa.
  definition result.investment_amount equals -$5,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Negative_Both:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Negative_Both:
  # Los dos importes negativos literales: D = max(0; −1.000,00 − (−500,00)) = max(0; −500,00) = 0,00 →
  # $0.00, con las condiciones del número 2 cumplidas.
  definition result.investment_amount equals -$1,000.00
  definition result.public_subsidy_amount equals -$500.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Business_Investment_Art4Z_Negative_Subsidy_Raises_Base:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction
scope Test_Oracle_Valencia_Business_Investment_Art4Z_Negative_Subsidy_Raises_Base:
  # Subvención negativa literal: D = max(0; 1.000,00 − (−500,00)) = 1.500,00; 0,30 × 1.500,00 = 450,00
  # → $450.00. El suelo del §4.1 se aplica a la diferencia, no al recorte (caso 20 lo prueba en el otro
  # sentido), y no se acota por arriba un recorte negativo.
  definition result.investment_amount equals $1,000.00
  definition result.public_subsidy_amount equals -$500.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $450.00
```

## 6. Clases de entrada que este contrato no puede ejercer

El ticket declara una sola clase de borde, `negative_money`, cubierta en el §5 con cuatro casos. Las
otras tres clases cerradas de `scripts/check_boundaries.py` no tienen evidencia posible en esta
interfaz congelada y no se simulan con datos inventados:

- `zero_divisor`: el art. 4.Uno.z) no contiene ningún prorrateo, ningún divisor y ninguna división. Los
  dos porcentajes son constantes (0,30 y 0,15) y no hay reparto entre declarantes: el precepto no lo
  prevé, a diferencia de las letras que sí lo dicen expresamente («Cuando dos contribuyentes
  declarantes tengan derecho a la aplicación de esta deducción, su importe se prorrateará entre ellos
  por partes iguales»).
- `empty_and_singleton_list`: el contrato congelado no recibe ninguna lista. Los requisitos de la
  entidad son atestaciones del llamador y el único booleano del número 2 resume los tres guiones.
- `boundary_dates`: no hay ninguna fecha en el contrato. Los plazos del precepto —«durante los tres
  años siguientes», «en los cinco años anteriores», «los siete años siguientes», «veinticuatro meses»,
  «los doce meses anteriores»— son requisitos de la entidad que el llamador acredita y que la nota del
  ticket deja fuera del *scope*; un 29 de febrero bisiesto o un fin de mes no cambian ningún importe de
  esta deducción porque ningún cómputo de días entra en el cálculo.

Tampoco hay escala autonómica en este ticket: el art. 4.Uno.z) no trae tramos ni «cuota íntegra» que
cerrar, y el límite de 6.600 euros del número 1 y el de 15.000 del número 2 son topes independientes,
no tramos de una escala.
