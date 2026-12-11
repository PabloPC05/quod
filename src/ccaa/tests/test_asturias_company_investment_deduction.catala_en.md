> Using Asturias_company_investment_deduction

# Tests de frontera — W2-AS-19. Deducción por inversión en acciones y participaciones sociales de nuevas entidades o de reciente creación (art. 14 octodecies)

La deducción del art. 14 octodecies es `min(30 % × inversión; 6.000,00)`, arrastrada en `decimal` y
convertida a `money` una sola vez (notas 1 y 2 del módulo). Los dos umbrales que el `scope` sí compara
se prueban así:

- **`$6,000.00`** (apartado 2), que corta el importe por arriba. El tope se alcanza con una inversión
  de 20.000,00 euros, de modo que sus tres puntos se prueban sobre esa inversión: `u-0.01` da
  5.999,99, `u` da exactamente 6.000,00 y `u+0.01` no es alcanzable como resultado —el límite
  devuelve el importe legal—, así que se comprueba con la inversión de un céntimo por encima y con
  una inversión que supera el tope con holgura.
- **`30 %`** (apartado 1), que es un tipo y no una comparación: sus puntos de frontera son los del
  redondeo al céntimo. Con 0,01 euros invertidos el 30 por ciento son 0,003 y no hay céntimo; con
  0,02 son 0,006 y sí lo hay. Se añaden dos inversiones cuya fracción de céntimo sube y baja el
  céntimo del resultado.
- **`$0`**, probado en `$0` y en `$0.01`.

Los otros dos umbrales del backlog, el **40 %** del capital o de los derechos de voto del apartado 3.a)
y el mantenimiento «un mínimo de **tres años**» del apartado 3.b), no se comparan en el módulo: el
contrato congelado no recibe el porcentaje poseído ni las fechas de adquisición y de mantenimiento, y
los dos viajan dentro del hecho acreditado `company_investment_requirements_met` (ADR 003 §4.2 y
§4.4). Se cubren con las dos ramas del booleano: con el hecho cumplido y con el hecho incumplido a
propósito por esas dos letras.

La clase de entrada `negative_money` se cubre con una inversión negativa: el suelo en `$0` del
ADR 003 §4.1 no puede dejar una deducción negativa.

Los importes esperados están calculados a mano desde el art. 14 octodecies, sin ejecutar el módulo.

## Inversión en `$0` y en `$0.01`

```catala
#[test]
declaration scope Test_W2AS19_Inversion_Cero_Sin_Deduccion:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Inversion_Cero_Sin_Deduccion:
  definition result.investment_amount equals $0
  definition result.company_investment_requirements_met equals true
  # Sin cantidades invertidas no hay base para el 30 por ciento del apartado 1.
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS19_Inversion_De_Un_Centimo_Sin_Deduccion:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Inversion_De_Un_Centimo_Sin_Deduccion:
  definition result.investment_amount equals $0.01
  definition result.company_investment_requirements_met equals true
  # El 30 por ciento de un céntimo son 0,003 euros: no llega al céntimo y la deducción es cero.
  assertion result.company_investment_deduction = $0.00
```

## El 30 % del apartado 1: frontera del redondeo al céntimo

```catala
#[test]
declaration scope Test_W2AS19_Treinta_Por_Ciento_De_Dos_Centimos:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Treinta_Por_Ciento_De_Dos_Centimos:
  definition result.investment_amount equals $0.02
  definition result.company_investment_requirements_met equals true
  # El 30 por ciento de dos céntimos son 0,006 euros: el primer importe con un céntimo de deducción.
  assertion result.company_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2AS19_Treinta_Por_Ciento_Exacto:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Treinta_Por_Ciento_Exacto:
  definition result.investment_amount equals $5,000.00
  definition result.company_investment_requirements_met equals true
  # El 30 por ciento de 5.000,00 son 1.500,00 exactos, muy por debajo del tope del apartado 2.
  assertion result.company_investment_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2AS19_Treinta_Por_Ciento_Baja_Al_Centimo:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Treinta_Por_Ciento_Baja_Al_Centimo:
  definition result.investment_amount equals $1,000.01
  definition result.company_investment_requirements_met equals true
  # El 30 por ciento de 1.000,01 son 300,003: la fracción de céntimo no llega y la deducción es
  # 300,00.
  assertion result.company_investment_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS19_Treinta_Por_Ciento_Sube_Al_Centimo:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Treinta_Por_Ciento_Sube_Al_Centimo:
  definition result.investment_amount equals $1,000.03
  definition result.company_investment_requirements_met equals true
  # El 30 por ciento de 1.000,03 son 300,009: la fracción de céntimo supera el medio céntimo y la
  # deducción es 300,01. Es el redondeo único de la cadena (ADR 003 §3.d.1).
  assertion result.company_investment_deduction = $300.01
```

## El tope de 6.000 euros del apartado 2

```catala
#[test]
declaration scope Test_W2AS19_Tope_Seis_Mil_U_Menos:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Tope_Seis_Mil_U_Menos:
  definition result.investment_amount equals $19,999.97
  definition result.company_investment_requirements_met equals true
  # u-0.01: el 30 por ciento de 19.999,97 son 5.999,991, un céntimo por debajo del límite del
  # apartado 2.
  assertion result.company_investment_deduction = $5,999.99
```

```catala
#[test]
declaration scope Test_W2AS19_Tope_Seis_Mil_U:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Tope_Seis_Mil_U:
  definition result.investment_amount equals $20,000.00
  definition result.company_investment_requirements_met equals true
  # u: el 30 por ciento de 20.000,00 son exactamente los 6.000 euros anuales del apartado 2.
  assertion result.company_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2AS19_Tope_Seis_Mil_U_Mas:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Tope_Seis_Mil_U_Mas:
  definition result.investment_amount equals $20,000.03
  definition result.company_investment_requirements_met equals true
  # u+0.01: el 30 por ciento de 20.000,03 son 6.000,009 sin tope y el límite del apartado 2 los
  # devuelve a 6.000,00. El punto u+0.01 de un tope no es alcanzable como resultado.
  assertion result.company_investment_deduction < $6,000.01
  assertion result.company_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2AS19_Tope_Seis_Mil_Corta_Con_Holgura:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Tope_Seis_Mil_Corta_Con_Holgura:
  definition result.investment_amount equals $40,000.00
  definition result.company_investment_requirements_met equals true
  # El 30 por ciento de 40.000,00 son 12.000,00 y el apartado 2 los acota en 6.000,00: el tope corta
  # el importe y la deducción no crece con la inversión.
  assertion result.company_investment_deduction = $6,000.00
```

## Art. 14 octodecies.3: los requisitos acreditados

```catala
#[test]
declaration scope Test_W2AS19_Requisitos_No_Cumplidos_Sin_Deduccion:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Requisitos_No_Cumplidos_Sin_Deduccion:
  definition result.investment_amount equals $10,000.00
  # «Para la aplicación de la deducción deberán cumplirse los siguientes requisitos»: aquí falla la
  # letra a) —se posee más del 40 por ciento del capital o de los derechos de voto— o la letra b) —la
  # participación no se mantiene tres años—, y sin el hecho acreditado no hay deducción.
  definition result.company_investment_requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS19_Requisitos_No_Cumplidos_Con_Tope_Alcanzado:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Requisitos_No_Cumplidos_Con_Tope_Alcanzado:
  definition result.investment_amount equals $40,000.00
  # Tampoco hay deducción cuando la inversión agota el tope: los requisitos del apartado 3 son
  # previos y el límite del apartado 2 no los suple.
  definition result.company_investment_requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS19_Requisitos_Cumplidos_Sin_Tope:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Requisitos_Cumplidos_Sin_Tope:
  definition result.investment_amount equals $2,000.00
  # Con el hecho acreditado cumplido —letras a), b) y c)— el 30 por ciento de 2.000,00 son 600,00,
  # por debajo del tope del apartado 2.
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $600.00
```

## Inversión negativa y suelo en `$0`

```catala
#[test]
declaration scope Test_W2AS19_Inversion_Negativa_Suelo_Cero:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Inversion_Negativa_Suelo_Cero:
  definition result.investment_amount equals -$1,234.56
  definition result.company_investment_requirements_met equals true
  # Una cantidad invertida negativa —dato fuera de dominio del llamador— no puede producir una
  # deducción negativa: el importe se acota en $0 (ADR 003 §4.1).
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS19_Inversion_Negativa_Sin_Requisitos:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_W2AS19_Inversion_Negativa_Sin_Requisitos:
  definition result.investment_amount equals -$1,234.56
  definition result.company_investment_requirements_met equals false
  # Los dos caminos —la regla general del apartado 3 y el suelo en $0 del ADR 003 §4.1— coinciden en
  # cero y no abren ningún conflicto de excepciones (AGENTS.md §1.2).
  assertion result.company_investment_deduction = $0.00
```
