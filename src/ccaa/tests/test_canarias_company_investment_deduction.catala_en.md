> Using Canarias_company_investment_deduction

# Tests (Coder) — W2-CA-15. Deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación

Los umbrales del ticket se prueban en los tres puntos de su frontera. Los importes esperados están
calculados a mano desde los apartados 1, 2, 4 y 5 del art. 9 y el redondeo de `money` a céntimos de
`src/core/fiscal_types.catala_en.md` §4 (mitad alejándose de cero), sin ejecutar el módulo.

- **Tope de 4.000,00 euros (art. 9.2).** Es un tope de la **deducción**, así que la frontera se mueve
  en la base con la que se compara: el 20 por 100 llega a 4.000,00 euros con 20.000,00 de base, da
  3.999,99 con 19.999,95 (`u − 0,01`, que no recorta) y 4.000,01 con 20.000,05 (`u + 0,01`, que el
  tope sí recorta a 4.000,00). El caso de `u + 0,01` es el que separa esta lectura de una deducción
  sin tope.
- **Tope de 6.000,00 euros (art. 9.4 y 9.5).** Es el tope del apartado 4, que el apartado 5 repite
  para sociedades laborales y cooperativas. Se prueba en el sumando universitario: 20.000,00 de base
  dan los 6.000,00 exactos (`u`), 19.999,96 dan 5.999,99 (`u − 0,01` una vez redondeado el producto
  de 5.999,988) y 20.000,04 dan 6.000,01 antes del tope, que lo deja en 6.000,00 (`u + 0,01`).
- **Tipo del 20 por 100 (art. 9.1).** Se prueba en el espacio del producto: 19,99 / 20,00 / 20,01
  euros de deducción con bases de 99,95 / 100,00 / 100,05 euros.
- **Tipo del 30 por 100 (art. 9.4 y 9.5).** Lo mismo en el sumando laboral y cooperativo:
  29,97 / 30,00 / 30,03 euros de deducción con bases de 99,90 / 100,00 / 100,10 euros.
- **Umbral del 40 por 100 (art. 9.3.a).** Es un requisito de la inversión y no una magnitud de esta
  salida: la `catala-metadata` congelada no recibe el porcentaje de participación, la participación
  no superior al 40 por 100 del capital social o de los derechos de voto es un hecho acreditado que
  aporta el llamador (ADR 003 §4.4) y el módulo no lo reconstruye. El umbral queda documentado en el
  módulo (decisión 5) y no tiene caso aquí porque inventar una entrada fuera de la spec congelada
  sería peor que no probarlo.
- **Tres topes independientes (decisión 1 del módulo).** Con las tres bases al tope —20.000,05,
  20.000,04 y 20.000,00— la salida es 4.000,00 + 6.000,00 + 6.000,00 = 16.000,00 euros, no los
  6.000,00 de un tope único: es el caso de control del apunte del backlog y del Manual de Renta 2025.
- **Un solo redondeo (ADR 003 §3.d.1).** Bases de 1.000,03, 30,01 y 0,05 euros dan 200,006 + 9,003 +
  0,015 = 209,024, que redondeado una sola vez son 209,02 euros; redondear cada sumando daría 209,03.
- **Clase `negative_money` (ADR 003 §4.1).** Una cantidad invertida negativa no resta de las demás ni
  deja la salida por debajo de cero: cada sumando se acota en `0.0` y la salida en `$0`. Se prueba con
  las tres en negativo y con una negativa junto a otra positiva, que es el caso en el que un suelo
  tardío se vería.
- **Suelo `$0`.** Una inversión de `$0.00` y otra de `$0.01` no generan deducción: el 20 por 100 de un
  céntimo son 0,002 euros y el 30 por 100 son 0,003, que no llegan al céntimo de la salida.

## 1. Art. 9.2 — tope de 4.000 euros (u − 0,01)

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tope_4000_u_menos_0_01:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tope_4000_u_menos_0_01:
  # u − 0,01 del tope: 19.999,95 × 20 % = 3.999,99 euros, por debajo de los 4.000,00 y sin recorte.
  definition result.general_investment_amount equals $19,999.95
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tope_4000_u:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tope_4000_u:
  # u del tope: 20.000,00 × 20 % = 4.000,00 euros, exactamente el límite del art. 9.2.
  definition result.general_investment_amount equals $20,000.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tope_4000_u_mas_0_01:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tope_4000_u_mas_0_01:
  # u + 0,01 del tope: 20.000,05 × 20 % = 4.000,01 euros —el producto de un céntimo por encima del
  # límite—, que el tope de 4.000,00 recorta. Sin tope la salida sería $4,000.01 y no $4,000.00.
  definition result.general_investment_amount equals $20,000.05
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tope_4000_No_Se_Agota_Con_Base_Baja:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tope_4000_No_Se_Agota_Con_Base_Baja:
  # El tope es de la deducción y no de la base: 10.000,00 × 20 % = 2.000,00 euros, muy por debajo de
  # los 4.000,00, así que el importe completo llega a la salida.
  definition result.general_investment_amount equals $10,000.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $2,000.00
```

## 2. Art. 9.4 y 9.5 — tope de 6.000 euros (u − 0,01)

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tope_6000_u_menos_0_01:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tope_6000_u_menos_0_01:
  # u − 0,01 del tope: 19.999,96 × 30 % = 5.999,988, que redondeado una sola vez es 5.999,99 euros.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $19,999.96
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $5,999.99
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tope_6000_u:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tope_6000_u:
  # u del tope: 20.000,00 × 30 % = 6.000,00 euros, exactamente el límite del apartado 4.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $20,000.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tope_6000_u_mas_0_01:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tope_6000_u_mas_0_01:
  # u + 0,01 del tope: 20.000,04 × 30 % = 6.000,012, que redondeado sería $6,000.01 y el tope deja
  # en 6.000,00.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $20,000.04
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tope_6000_Apartado_5:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tope_6000_Apartado_5:
  # Art. 9.5: «en el porcentaje y límite establecidos en el apartado 4» para sociedades anónimas
  # laborales, de responsabilidad limitada laborales y cooperativas. 30.000,00 × 30 % = 9.000,00, que
  # su propio tope de 6.000,00 deja en el límite.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $30,000.00
  assertion result.company_investment_deduction = $6,000.00
```

## 3. Art. 9.1 — tipo del 20 por 100 en el céntimo

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tipo_20_u_menos_0_01:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tipo_20_u_menos_0_01:
  # 99,95 × 20 % = 19,99 euros exactos: el céntimo anterior al 20,00.
  definition result.general_investment_amount equals $99.95
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $19.99
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tipo_20_u:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tipo_20_u:
  # 100,00 × 20 % = 20,00 euros exactos.
  definition result.general_investment_amount equals $100.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $20.00
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tipo_20_u_mas_0_01:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tipo_20_u_mas_0_01:
  # 100,05 × 20 % = 20,01 euros exactos.
  definition result.general_investment_amount equals $100.05
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $20.01
```

## 4. Art. 9.4 y 9.5 — tipo del 30 por 100 en el céntimo

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tipo_30_u_menos_0_01:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tipo_30_u_menos_0_01:
  # 99,90 × 30 % = 29,97 euros exactos: el céntimo anterior al 30,00.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $99.90
  assertion result.company_investment_deduction = $29.97
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tipo_30_u:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tipo_30_u:
  # 100,00 × 30 % = 30,00 euros exactos.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $100.00
  assertion result.company_investment_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tipo_30_u_mas_0_01:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tipo_30_u_mas_0_01:
  # 100,10 × 30 % = 30,03 euros exactos.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $100.10
  assertion result.company_investment_deduction = $30.03
```

## 5. Tres topes independientes (apartados 2, 4 y 5)

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tres_Topes_Independientes:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tres_Topes_Independientes:
  # Cada base revienta su propio tope: 4.000,00 + 6.000,00 + 6.000,00 = 16.000,00 euros. Con un tope
  # único de 6.000,00 la salida sería 6.000,00 (decisión 1 del módulo).
  definition result.general_investment_amount equals $20,000.05
  definition result.university_or_research_company_investment_amount equals $20,000.04
  definition result.labour_company_or_cooperative_investment_amount equals $20,000.00
  assertion result.company_investment_deduction = $16,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Control_Manual_Universidad:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Control_Manual_Universidad:
  # Caso de control del backlog y del Manual de Renta 2025: 30.000,00 de inversión general (20 %,
  # tope 4.000,00) y 30.000,00 en una sociedad participada por una universidad (30 %, tope 6.000,00)
  # dan 10.000,00 euros, no los 6.000,00 de un tope único.
  definition result.general_investment_amount equals $30,000.00
  definition result.university_or_research_company_investment_amount equals $30,000.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Tope_General_Y_Tipo_Laboral:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Tope_General_Y_Tipo_Laboral:
  # El sumando general se agota en su tope (20.000,05 → 4.000,00) mientras el laboral va por su tipo
  # sin llegar al suyo (100,00 × 30 % = 30,00): 4.030,00 euros.
  definition result.general_investment_amount equals $20,000.05
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $100.00
  assertion result.company_investment_deduction = $4,030.00
```

## 6. Un solo redondeo (ADR 003 §3.d.1)

```catala
#[test]
declaration scope Test_W2CA15_Coder_Redondeo_Unico_De_La_Suma:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Redondeo_Unico_De_La_Suma:
  # Los tres sumandos tienen fracción de céntimo: 200,006 + 9,003 + 0,015 = 209,024, que redondeado
  # una sola vez es 209,02 euros. Redondear cada sumando antes de sumar daría 200,01 + 9,00 + 0,02 =
  # 209,03 (AGENTS.md §5.4).
  definition result.general_investment_amount equals $1,000.03
  definition result.university_or_research_company_investment_amount equals $30.01
  definition result.labour_company_or_cooperative_investment_amount equals $0.05
  assertion result.company_investment_deduction = $209.02
```

## 7. Suelo `$0` (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2CA15_Coder_Suelo_Cero:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Suelo_Cero:
  # Las tres bases en $0.00 no generan deducción.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Suelo_Un_Centimo:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Suelo_Un_Centimo:
  # Un céntimo de inversión general: 0,01 × 20 % = 0,002 euros, que no llega al céntimo de la salida
  # y se redondea a $0.00. El punto `u + 0,01` del umbral de cero no habilita deducción.
  definition result.general_investment_amount equals $0.01
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $0.00
```

## 8. Clase `negative_money` (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2CA15_Coder_Bases_Negativas_Suelo_Cero:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Bases_Negativas_Suelo_Cero:
  # Una cantidad invertida negativa —dato fuera de dominio del llamador— no puede producir una
  # deducción negativa: cada sumando se acota en 0.0 y la salida en $0.
  definition result.general_investment_amount equals -$1,234.56
  definition result.university_or_research_company_investment_amount equals -$1,234.56
  definition result.labour_company_or_cooperative_investment_amount equals -$1,234.56
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Base_Negativa_No_Resta_De_La_Otra:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Base_Negativa_No_Resta_De_La_Otra:
  # El suelo va en cada sumando y no en la suma: la base general de −1.000,00 euros no recorta los
  # 3.000,00 que genera la universitaria (10.000,00 × 30 %). La salida es 3.000,00 y no 2.800,00.
  definition result.general_investment_amount equals -$1,000.00
  definition result.university_or_research_company_investment_amount equals $10,000.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Coder_Base_Negativa_No_Recorta_El_Tope_De_Otra:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction

scope Test_W2CA15_Coder_Base_Negativa_No_Recorta_El_Tope_De_Otra:
  # Una base laboral negativa deja su sumando en cero y no toca el de la universidad, que se agota en
  # su tope: 6.000,00 euros, no 5.994,00.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $20,000.00
  definition result.labour_company_or_cooperative_investment_amount equals -$20.00
  assertion result.company_investment_deduction = $6,000.00
```
