> Using Valencia_deduction_limits
> Using Fiscal_types

# Tests (Coder) — W2-CV-03 Límites de base liquidable y minoración proporcional de las deducciones (art. 4.Cuatro, Cinco y art. 7)

Cubren los once umbrales del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`, y los dos puntos del
importe cero (`$0` y `$0.01`):

- escalón general del art. 4.Cuatro, párrafo primero: **27.000** y **30.000** euros en tributación
  individual, **44.000** y **47.000** en conjunta;
- escalón de la familia numerosa o monoparental de categoría especial del párrafo segundo:
  **31.000** y **35.000** en individual, **54.000** y **58.000** en conjunta;
- escalón propio de las letras ac), ad) y ae): **54.000** y **60.000** en individual, **72.000** y
  **78.000** en conjunta.

En cada frontera se comprueba el booleano del límite y el coeficiente de minoración: en el suelo de
un tramo el coeficiente es exactamente `1.0` —la ley aplica los importes y límites íntegros por
debajo de ese importe y la fórmula da también el 100 % en el importe exacto—, en el techo es
exactamente `0.0` y por encima el límite deja de cumplirse. Los coeficientes con fracción de
céntimo se afirman con desigualdades, porque `1/3.000` no tiene expresión decimal finita; los
valores redondos se afirman al decimal exacto.

Casos de control:

- **Coeficiente 0,5.** El caso del ADR 005 §12 —base liquidable general más ahorro de 28.500 euros en
  individual— da exactamente `0.5`, que es el coeficiente con el que la letra e) pasa de 297 euros a
  148,50. Los otros dos escalones se prueban en su punto medio: 45.500 en conjunta, 33.000 en la
  categoría especial individual y 57.000 y 75.000 en las letras ac), ad) y ae).
- **Art. 7: los umbrales no se multiplican en conjunta.** La modalidad conjunta mueve los umbrales a
  su propia cifra (44.000 y 47.000, no 27.000 y 30.000 por el número de miembros de la unidad
  familiar) y sus coeficientes divisiones son las mismas: el caso conjunto de 47.000,01 euros pierde
  el derecho igual que lo pierde el individual de 30.000,01.

La clase `negative_money` del ticket se cubre con bases liquidables negativas —arts. 48.a y 50.3
LIRPF, que conservan el signo—: una suma negativa queda por debajo de todos los suelos, de modo que
los tres límites se cumplen y los tres coeficientes valen `1.0`, y una base general negativa
compensada por una base del ahorro alta no se recorta a `$0` ni falsea el cociente.

## 1. Escalón general en tributación individual — 27.000 y 30.000 euros

El art. 4.Cinco.1 aplica los importes y límites íntegros por debajo de 27.000 euros y el
art. 4.Cuatro, párrafo primero, los pierde por encima de 30.000.

```catala
#[test]
declaration scope Test_ValenciaDeductionLimits_Individual_One_Cent_Below_27_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Individual_One_Cent_Below_27_000:
  # Frontera `u - 0,01` del suelo del escalón general: 26.999,99 euros están por debajo
  # de los 27.000 y el coeficiente es el íntegro.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $26,999.99
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Individual_At_27_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Individual_At_27_000:
  # Frontera `u` del suelo: en los 27.000 euros exactos el texto ya no aplica la regla del
  # importe íntegro, pero la fórmula da el 100 % (diferencia cero), de modo que el
  # coeficiente sigue siendo 1.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $27,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Individual_One_Cent_Above_27_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Individual_One_Cent_Above_27_000:
  # Frontera `u + 0,01`: un céntimo de diferencia sobre el suelo ya minora, con el cociente
  # 1/3.000.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $27,000.01
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient < 1.0
  assertion result.deduction_amount_coefficient > 0.999

#[test]
declaration scope Test_ValenciaDeductionLimits_Individual_At_28_500_Coefficient_One_Half:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Individual_At_28_500_Coefficient_One_Half:
  # Caso de control del ADR 005 §12: 28.500 euros son el punto medio del tramo y el
  # coeficiente es exactamente 0,5.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $28,500.00
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 0.5

#[test]
declaration scope Test_ValenciaDeductionLimits_Individual_One_Cent_Below_30_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Individual_One_Cent_Below_30_000:
  # Frontera `u - 0,01` del techo: 29.999,99 euros conservan el derecho con un coeficiente
  # residual de 1/300.000.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $29,999.99
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient > 0.0
  assertion result.deduction_amount_coefficient < 0.001

#[test]
declaration scope Test_ValenciaDeductionLimits_Individual_At_30_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Individual_At_30_000:
  # Frontera `u` del techo: «no podrá ser superior a los 30.000 euros» incluye el importe
  # exacto, así que el derecho se conserva, pero la diferencia iguala la anchura y el
  # coeficiente es 0.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 0.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Individual_One_Cent_Above_30_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Individual_One_Cent_Above_30_000:
  # Frontera `u + 0,01`: 30.000,01 euros superan el límite del párrafo primero del apartado
  # cuatro y no hay deducción.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $30,000.01
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Individual_Sum_Of_Both_Bases_At_27_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Individual_Sum_Of_Both_Bases_At_27_000:
  # Lo que se compara es la suma: 20.000 de base general y 7.000 de base del ahorro son
  # exactamente el suelo de 27.000.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $7,000.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Individual_Sum_Of_Both_Bases_One_Cent_Above_27_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Individual_Sum_Of_Both_Bases_One_Cent_Above_27_000:
  # La misma base general con un céntimo más en la del ahorro entra en la minoración: la
  # frontera se cruza sumando.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $7,000.01
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient < 1.0
  assertion result.deduction_amount_coefficient > 0.999
```

## 2. Escalón general en tributación conjunta — 44.000 y 47.000 euros

Los mismos dos umbrales en la modalidad conjunta, con su propia cifra: el art. 7 no permite
multiplicarlos por el número de miembros de la unidad familiar.

```catala
#[test]
declaration scope Test_ValenciaDeductionLimits_Joint_One_Cent_Below_44_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Joint_One_Cent_Below_44_000:
  # Frontera `u - 0,01` del suelo conjunto: 43.999,99 euros.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $43,999.99
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Joint_At_44_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Joint_At_44_000:
  # Frontera `u` del suelo conjunto: 44.000 euros exactos, con coeficiente 1.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $44,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Joint_One_Cent_Above_44_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Joint_One_Cent_Above_44_000:
  # Frontera `u + 0,01` del suelo conjunto: el cociente es 1/3.000, el mismo que en
  # individual.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $44,000.01
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient < 1.0
  assertion result.deduction_amount_coefficient > 0.999

#[test]
declaration scope Test_ValenciaDeductionLimits_Joint_At_45_500_Coefficient_One_Half:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Joint_At_45_500_Coefficient_One_Half:
  # Punto medio del tramo conjunto: 45.500 euros dan 0,5.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $45,500.00
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 0.5

#[test]
declaration scope Test_ValenciaDeductionLimits_Joint_At_47_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Joint_At_47_000:
  # Frontera `u` del techo conjunto: el art. 7 no multiplica el umbral por el número de
  # miembros de la unidad familiar, así que son 47.000 y no 30.000 por miembro.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $47,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 0.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Joint_One_Cent_Above_47_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Joint_One_Cent_Above_47_000:
  # Frontera `u + 0,01` del techo conjunto: 47.000,01 euros pierden el derecho.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $47,000.01
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Joint_Sum_Of_Both_Bases_One_Cent_Above_47_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Joint_Sum_Of_Both_Bases_One_Cent_Above_47_000:
  # La suma de 40.000 y 7.000,01 euros supera el techo conjunto en un céntimo, sin que el
  # umbral se eleve por la modalidad.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $7,000.01
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
```

## 3. Categoría especial — 31.000 y 35.000 euros en individual, 54.000 y 58.000 en conjunta

El párrafo segundo del art. 4.Cuatro y el apartado Cinco.2 fijan un escalón propio para la
letra d) cuando el contribuyente pertenece a una familia numerosa o monoparental de categoría
especial.

```catala
#[test]
declaration scope Test_ValenciaDeductionLimits_Special_Category_Individual_One_Cent_Below_31_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Special_Category_Individual_One_Cent_Below_31_000:
  # Frontera `u - 0,01` del suelo de la categoría especial en individual: 30.999,99 euros.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $30,999.99
  definition result.savings_taxable_base equals $0.00
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Special_Category_Individual_At_31_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Special_Category_Individual_At_31_000:
  # Frontera `u` del suelo de la categoría especial: 31.000 euros exactos, coeficiente 1.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $31,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Special_Category_Individual_One_Cent_Above_31_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Special_Category_Individual_One_Cent_Above_31_000:
  # Frontera `u + 0,01` del suelo de la categoría especial: el cociente es 1/4.000.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $31,000.01
  definition result.savings_taxable_base equals $0.00
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient < 1.0
  assertion result.special_category_deduction_coefficient > 0.999

#[test]
declaration scope Test_ValenciaDeductionLimits_Special_Category_Individual_At_33_000_Coefficient_One_Half:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Special_Category_Individual_At_33_000_Coefficient_One_Half:
  # Punto medio del escalón de la categoría especial: 33.000 euros dan 0,5.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $33,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 0.5

#[test]
declaration scope Test_ValenciaDeductionLimits_Special_Category_Individual_At_35_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Special_Category_Individual_At_35_000:
  # Frontera `u` del techo de la categoría especial en individual: el derecho se conserva
  # y el coeficiente es 0.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $35,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 0.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Special_Category_Individual_One_Cent_Above_35_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Special_Category_Individual_One_Cent_Above_35_000:
  # Frontera `u + 0,01` del techo de la categoría especial: 35.000,01 euros no tienen
  # deducción.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $35,000.01
  definition result.savings_taxable_base equals $0.00
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Special_Category_Joint_One_Cent_Below_54_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Special_Category_Joint_One_Cent_Below_54_000:
  # Frontera `u - 0,01` del suelo de la categoría especial en conjunta: 53.999,99 euros.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $53,999.99
  definition result.savings_taxable_base equals $0.00
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Special_Category_Joint_At_54_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Special_Category_Joint_At_54_000:
  # Frontera `u` del suelo conjunto de la categoría especial: 54.000 euros exactos. En
  # individual ese mismo importe es el suelo de las letras ac), ad) y ae), y los dos
  # coeficientes valen 1: son dos escalones distintos con la misma cifra.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $54,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Special_Category_Joint_One_Cent_Above_54_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Special_Category_Joint_One_Cent_Above_54_000:
  # Frontera `u + 0,01` del suelo conjunto de la categoría especial: cociente 1/4.000.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $54,000.01
  definition result.savings_taxable_base equals $0.00
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient < 1.0
  assertion result.special_category_deduction_coefficient > 0.999

#[test]
declaration scope Test_ValenciaDeductionLimits_Special_Category_Joint_At_56_000_Coefficient_One_Half:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Special_Category_Joint_At_56_000_Coefficient_One_Half:
  # Punto medio del escalón conjunto de la categoría especial: 56.000 euros dan 0,5.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $56,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 0.5

#[test]
declaration scope Test_ValenciaDeductionLimits_Special_Category_Joint_At_58_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Special_Category_Joint_At_58_000:
  # Frontera `u` del techo conjunto de la categoría especial: 58.000 euros conservan el
  # derecho con coeficiente 0.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $58,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 0.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Special_Category_Joint_One_Cent_Above_58_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Special_Category_Joint_One_Cent_Above_58_000:
  # Frontera `u + 0,01` del techo conjunto de la categoría especial: sin deducción.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $58,000.01
  definition result.savings_taxable_base equals $0.00
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
```

## 4. Letras ac), ad) y ae) — 54.000 y 60.000 euros en individual, 72.000 y 78.000 en conjunta

Estas tres letras del apartado uno no figuran en la lista del apartado Cuatro y llevan su
propio perímetro, con el divisor 6.000 en la fórmula.

```catala
#[test]
declaration scope Test_ValenciaDeductionLimits_High_Income_Individual_One_Cent_Below_54_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_High_Income_Individual_One_Cent_Below_54_000:
  # Frontera `u - 0,01` del suelo de las letras ac), ad) y ae) en individual: 53.999,99
  # euros.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $53,999.99
  definition result.savings_taxable_base equals $0.00
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_High_Income_Individual_At_54_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_High_Income_Individual_At_54_000:
  # Frontera `u` del suelo de las letras ac), ad) y ae): 54.000 euros, coeficiente 1.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $54,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_High_Income_Individual_One_Cent_Above_54_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_High_Income_Individual_One_Cent_Above_54_000:
  # Frontera `u + 0,01` del suelo de las letras ac), ad) y ae): cociente 1/6.000.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $54,000.01
  definition result.savings_taxable_base equals $0.00
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient < 1.0
  assertion result.high_income_deduction_coefficient > 0.999

#[test]
declaration scope Test_ValenciaDeductionLimits_High_Income_Individual_At_57_000_Coefficient_One_Half:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_High_Income_Individual_At_57_000_Coefficient_One_Half:
  # Punto medio del escalón de las letras ac), ad) y ae): 57.000 euros dan 0,5.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $57,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 0.5

#[test]
declaration scope Test_ValenciaDeductionLimits_High_Income_Individual_At_60_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_High_Income_Individual_At_60_000:
  # Frontera `u` del techo individual: «no sea superior a 60.000 euros» incluye el
  # importe exacto, que conserva el derecho con coeficiente 0.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 0.0

#[test]
declaration scope Test_ValenciaDeductionLimits_High_Income_Individual_One_Cent_Above_60_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_High_Income_Individual_One_Cent_Above_60_000:
  # Frontera `u + 0,01` del techo individual: 60.000,01 euros no tienen deducción.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $60,000.01
  definition result.savings_taxable_base equals $0.00
  assertion result.high_income_limit_met = false
  assertion result.high_income_deduction_coefficient = 0.0

#[test]
declaration scope Test_ValenciaDeductionLimits_High_Income_Joint_One_Cent_Below_72_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_High_Income_Joint_One_Cent_Below_72_000:
  # Frontera `u - 0,01` del suelo conjunto de las letras ac), ad) y ae): 71.999,99 euros.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $71,999.99
  definition result.savings_taxable_base equals $0.00
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_High_Income_Joint_At_72_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_High_Income_Joint_At_72_000:
  # Frontera `u` del suelo conjunto: 72.000 euros, coeficiente 1.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $72,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_High_Income_Joint_One_Cent_Above_72_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_High_Income_Joint_One_Cent_Above_72_000:
  # Frontera `u + 0,01` del suelo conjunto: cociente 1/6.000.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $72,000.01
  definition result.savings_taxable_base equals $0.00
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient < 1.0
  assertion result.high_income_deduction_coefficient > 0.999

#[test]
declaration scope Test_ValenciaDeductionLimits_High_Income_Joint_At_75_000_Coefficient_One_Half:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_High_Income_Joint_At_75_000_Coefficient_One_Half:
  # Punto medio del escalón conjunto: 75.000 euros dan 0,5.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $75,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 0.5

#[test]
declaration scope Test_ValenciaDeductionLimits_High_Income_Joint_At_78_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_High_Income_Joint_At_78_000:
  # Frontera `u` del techo conjunto: 78.000 euros conservan el derecho con coeficiente 0.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $78,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 0.0

#[test]
declaration scope Test_ValenciaDeductionLimits_High_Income_Joint_One_Cent_Above_78_000:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_High_Income_Joint_One_Cent_Above_78_000:
  # Frontera `u + 0,01` del techo conjunto: sin deducción.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals $78,000.01
  definition result.savings_taxable_base equals $0.00
  assertion result.high_income_limit_met = false
  assertion result.high_income_deduction_coefficient = 0.0
```

## 5. Importe cero, base negativa y suma de las dos bases

El importe cero (`$0` y `$0.01`), la clase `negative_money` y los casos en que la frontera se
alcanza sumando una base general y una base del ahorro.

```catala
#[test]
declaration scope Test_ValenciaDeductionLimits_Zero_Base:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Zero_Base:
  # Frontera inferior `$0`: sin base liquidable los tres límites se cumplen y los tres
  # coeficientes son el íntegro.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Base_Of_One_Cent:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Base_Of_One_Cent:
  # Frontera `$0.01`: un céntimo de base no cambia nada, porque sigue por debajo de los
  # tres suelos.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $0.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Negative_Bases_Of_A_Loss:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Negative_Bases_Of_A_Loss:
  # Clase `negative_money`: una base liquidable general y una del ahorro negativas —arts.
  # 48.a y 50.3 LIRPF, que conservan el signo— quedan por debajo de todos los suelos.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals -$2,000.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Negative_Savings_Base_In_Joint_Filing:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Negative_Savings_Base_In_Joint_Filing:
  # Clase `negative_money` en la base del ahorro y en la modalidad conjunta.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals -$500.00
  definition result.savings_taxable_base equals -$1,000.00
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Negative_General_Base_Compensated_By_The_Savings_Base:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Negative_General_Base_Compensated_By_The_Savings_Base:
  # La base general negativa no se recorta a `$0`: la suma con la base del ahorro da
  # 29.500,01 euros, dentro del tramo general, con un coeficiente de 1 − 2.500,01/3.000.
  definition result.filing_mode equals Individual
  definition result.general_taxable_base equals -$500.00
  definition result.savings_taxable_base equals $30,000.01
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient > 0.16
  assertion result.deduction_amount_coefficient < 0.17
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0

#[test]
declaration scope Test_ValenciaDeductionLimits_Negative_General_Base_Compensated_By_The_Savings_Base_In_Joint_Filing:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_ValenciaDeductionLimits_Negative_General_Base_Compensated_By_The_Savings_Base_In_Joint_Filing:
  # La misma compensación en conjunta: 46.000,01 euros de suma, con un coeficiente de
  # 1 − 2.000,01/3.000.
  definition result.filing_mode equals Joint
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $47,000.01
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient > 0.33
  assertion result.deduction_amount_coefficient < 0.34
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

## Fronteras `u - 0,01` literales de los techos (añadidas por el Integrador)

```catala
#[test]
declaration scope Test_W2CV03_Integrador_Conjunta_General_Techo_Menos_Un_Centimo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_W2CV03_Integrador_Conjunta_General_Techo_Menos_Un_Centimo:
  # art. 4.Cuatro: 46.999,99 no supera el techo conjunto de 47.000.
  definition result.general_taxable_base equals $46,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = true
```

```catala
#[test]
declaration scope Test_W2CV03_Integrador_Individual_Especial_Techo_Menos_Un_Centimo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_W2CV03_Integrador_Individual_Especial_Techo_Menos_Un_Centimo:
  # art. 4.Cuatro, párrafo segundo: 34.999,99 no supera 35.000.
  definition result.general_taxable_base equals $34,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.special_category_income_limit_met = true
```

```catala
#[test]
declaration scope Test_W2CV03_Integrador_Conjunta_Especial_Techo_Menos_Un_Centimo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_W2CV03_Integrador_Conjunta_Especial_Techo_Menos_Un_Centimo:
  # art. 4.Cuatro, párrafo segundo: 57.999,99 no supera 58.000.
  definition result.general_taxable_base equals $57,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.special_category_income_limit_met = true
```

```catala
#[test]
declaration scope Test_W2CV03_Integrador_Individual_Renta_Alta_Techo_Menos_Un_Centimo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_W2CV03_Integrador_Individual_Renta_Alta_Techo_Menos_Un_Centimo:
  # letras ac) a ae): 59.999,99 no supera 60.000.
  definition result.general_taxable_base equals $59,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.high_income_limit_met = true
```

```catala
#[test]
declaration scope Test_W2CV03_Integrador_Conjunta_Renta_Alta_Techo_Menos_Un_Centimo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_W2CV03_Integrador_Conjunta_Renta_Alta_Techo_Menos_Un_Centimo:
  # letras ac) a ae): 77.999,99 no supera 78.000.
  definition result.general_taxable_base equals $77,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.high_income_limit_met = true
```
