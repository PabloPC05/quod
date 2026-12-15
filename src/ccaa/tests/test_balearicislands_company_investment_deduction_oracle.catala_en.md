> Using BalearicIslands_company_investment_deduction

# Tests (Oracle) — W2-IB-13 Deducción autonómica por inversión en la adquisición de acciones o de participaciones sociales o aportaciones sociales de nuevas entidades o de reciente creación (art. 7 de la Ley 14/2014 de Illes Balears)

Oracle ciego del ticket `W2-IB-13`. Los valores esperados de este fichero están deducidos **a
mano** del texto fijado, con la aritmética escrita junto a cada caso, y no proceden de ninguna
ejecución del módulo (`AGENTS.md` §5.2). Texto fijado:
`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` líneas 808–851 (BOE-A-2014-6925, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), artículo 7 completo. La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave2_backlog/illes_balears.json`, con huella
`7ed6fab806a4f69017a8dde93fc46e5cd7d4095cdda2a110fbaa616a5e54bb5c`.

No se ha leído ni ejecutado el módulo del Coder ni sus tests: si algún caso falla, el hallazgo es
que la implementación o la `catala-metadata` congelada no reproducen el BOE, y se escala con el
cierre JSON sin tocar el caso.

## 1. El texto que fija la deducción

Artículo 7, copiado del texto fijado:

#### Artículo 7. Deducción autonómica en concepto de inversión en la adquisición de acciones o de participaciones sociales o aportaciones sociales de nuevas entidades o de reciente creación.

1\. Se establece una deducción del 30 % de las cuantías invertidas durante el ejercicio en la adquisición de acciones, de participaciones sociales o de aportaciones obligatorias o voluntarias efectuadas por los socios como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades a que se refiere el apartado 2 siguiente. El importe máximo de esta deducción es de 6.000 euros por ejercicio. En el caso de declaración conjunta, el importe máximo de deducción es de 6.000 euros por cada contribuyente de la unidad familiar que haya efectuado la inversión. Esta deducción se aplicará en el ejercicio en que se materialice la inversión y en los dos siguientes con el límite de 6.000 euros anuales.

Cuando las inversiones se lleven a cabo en sociedades participadas por centros de investigación o universidades la deducción será del 50 % con un importe máximo de 12.000 euros por ejercicio y por contribuyente.

2\. Para que se pueda aplicar esta deducción será necesario cumplir los requisitos y las condiciones siguientes:

a) La participación conseguida por el contribuyente, computada juntamente con la del cónyuge o las personas unidas por razón de parentesco en línea directa o colateral, por consanguinidad o afinidad, hasta el tercer grado incluido, no podrá ser superior al 40 % del capital social de la sociedad objeto de la inversión o de los derechos de voto de la sociedad.

b) La entidad en que se materializará la inversión debe cumplir los siguientes requisitos:

1.º Debe tener naturaleza de sociedad anónima, sociedad limitada, sociedad anónima laboral, sociedad limitada laboral o sociedad cooperativa.

2.º Debe tener el domicilio social y fiscal en las Illes Balears.

3.º Debe desarrollar una actividad económica. A este efecto, no debe tener por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo previsto en el artículo 4, apartado 8, número Dos.a), de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio, ni dedicarse a la actividad de arrendamiento de inmuebles.

4.º Como mínimo, debe ocupar una persona domiciliada fiscalmente en las Illes Balears con un contrato laboral a jornada completa, dada de alta en el régimen general de la Seguridad Social y que no sea socia ni partícipe de la sociedad.

5.º En caso de que la inversión se haya realizado mediante una ampliación de capital, la sociedad debe haberse constituido en los dos años anteriores a la fecha de esta ampliación, a no ser que se trate de una empresa innovadora en materia de investigación y desarrollo que, de acuerdo con lo que establece la Orden ECC/1087/2015, de 5 de junio, por la que se regula la obtención del sello de pequeña y mediana empresa innovadora y se crea y regula el Registro de la Pequeña y Mediana Empresa Innovadora, tenga vigente este sello y esté inscrita en el citado registro.

6.º Debe mantener los puestos de trabajo. A este efecto, se considera que se mantienen los puestos de trabajo cuando se conserva la plantilla media total, en términos de personas por año que regula la normativa laboral, calculada así como prevé el artículo 102 de la Ley 27/2014, de 27 de noviembre, del impuesto sobre sociedades.

7.º La cifra anual de negocio de la entidad no puede superar el límite de 2.000.000 de euros, calculada así como prevé el artículo 101 de la Ley del impuesto sobre sociedades.

c) El contribuyente puede formar parte del consejo de administración de la sociedad en la que se ha materializado la inversión, pero, en ningún caso, puede llevar a cabo funciones ejecutivas ni de dirección en la misma. Tampoco puede mantener una relación laboral con la entidad objeto de la inversión.

d) Las operaciones en que sea aplicable la deducción se formalizarán en escritura pública, en la que se especificarán la identidad de los inversores y el importe de la inversión respectiva.

e) Las participaciones adquiridas se mantendrán en el patrimonio del contribuyente durante un período mínimo de cuatro años.

f) Los requisitos que establecen los puntos 2.º, 3.º, 4.º, 6.º y 7.º de la letra b) anterior, y el límite máximo de participación que establece la letra a), así como también la prohibición que contiene la letra c), deben cumplirse durante un período mínimo de cuatro años a contar desde la fecha de efectividad del acuerdo de ampliación de capital o de constitución de la entidad que origina el derecho a la deducción.

3\. El incumplimiento de los requisitos y las condiciones que establecen las letras a), c), e) y f) del apartado 2 anterior, comporta la pérdida del beneficio fiscal, y el contribuyente incluirá en la declaración del impuesto correspondiente al ejercicio en el que se ha producido el incumplimiento la parte del impuesto que se ha dejado de pagar como consecuencia de la deducción practicada, junto con los intereses de demora devengados.

Las cuatro notas de consolidación que acompañan al precepto en el texto fijado se citan sin
transcribir (no son texto del artículo): se modifica por la disposición final 3 de la Ley 5/2023,
por la disposición final 4.15 de la Ley 11/2022, por la disposición final 2.7 y 8 de la Ley
13/2017 y por la disposición final 2.7 de la Ley 12/2015.

## 2. La deducción que se deduce de ese texto

El precepto tiene dos tipos y un solo tope por ejercicio:

| Párrafo | Supuesto | Tipo | Tope |
| :--- | :--- | ---: | ---: |
| 7.1, primero | acciones, participaciones o aportaciones en constitución o ampliación de capital | 30 % | 6.000 euros por ejercicio y contribuyente |
| 7.1, cuarto | sociedades participadas por centros de investigación o universidades | 50 % | 12.000 euros por ejercicio y contribuyente |

Y una regla de agregación, que es la que decide el ticket (decisión **D-IB-04** del Planner, nota
tercera del fragmento congelado, con el Manual de la AEAT): el tope de 12.000 euros **no es
independiente** del de 6.000. Cuando el contribuyente hace las dos clases de inversión, el límite
máximo de la deducción es de 12.000 euros, no de 18.000. La `catala-metadata` lo dice con un solo
interno, `annual_cap content decimal`.

Con `I` la lista de inversiones, `r_i = 0,50` si la inversión participada es universitaria y
`r_i = 0,30` en otro caso, `A_i` el importe invertido y `P_i` la deducción ya aplicada en
ejercicios anteriores de esa misma inversión, el importe del ejercicio es

`D = money( min( Σ_i max(0, A_i × r_i − P_i) ; tope ) )` con `tope = $12,000.00` si alguna de las
inversiones del ejercicio es universitaria y `$6,000.00` si ninguna lo es,

y `D = $0.00` para la lista vacía. La suma y el tope se componen en `decimal` y se convierten a
`money` una sola vez (ADR 003 §3.d.1: el tope se aplica sobre la suma ya compuesta, no sobre cada
sumando), y cada sumando se acota en `$0` por separado (ADR 003 §4.1 y nota de redondeo segunda del
fragmento congelado: «si el llamador entrega más deducción aplicada que la que corresponde, el
pendiente es cero y nunca negativo»).

Dos precisiones que el texto impone y que la mayoría de los casos prueba:

1. **`P_i` es una deducción, no una base.** «El importe máximo de esta deducción es de 6.000 euros
   por ejercicio» y el pendiente es lo que resta de la deducción de esa inversión, de modo que
   `P_i` se resta del 30 % o del 50 % ya calculado: `A_i × r_i − P_i`. Restarlo de la base
   (`(A_i − P_i) × r_i`) daría otro importe (caso `T26`, 0,00 frente a 210,00).
2. **La deducción caduca.** «Esta deducción se aplicará en el ejercicio en que se materialice la
   inversión y en los dos siguientes»: una inversión de `tax_year − 3` o anterior ya no aporta nada
   al ejercicio, y una inversión de un ejercicio posterior a `tax_year` tampoco (no se deduce antes
   de materializarse). `investment_year` es el único campo de la estructura que sirve para eso.

### Tabla de casos

`G` = inversión no universitaria (30 %), `U` = inversión con participación universitaria (50 %).
`year` es `investment_year`; `tax_year` vale 2026 en todos los casos salvo donde se indique.

| # | Caso | Inversiones (`year`, importe, tipo, `P`) | Suma en `decimal` | Tope | Esperado | Artículo |
| :-- | :--- | :--- | ---: | ---: | ---: | :--- |
| T01 | Lista vacía | — | 0,000 | 6.000 | 0,00 | 7.1 |
| T02 | Lista de un elemento, G | 2026, 1.000,00, G, 0 | 300,000 | 6.000 | 300,00 | 7.1 |
| T03 | Lista de un elemento, U | 2026, 1.000,00, U, 0 | 500,000 | 12.000 | 500,00 | 7.1 |
| T04 | Tipo general | 2026, 10.000,00, G, 0 | 3.000,000 | 6.000 | 3.000,00 | 7.1 |
| T05 | Tipo universitario | 2026, 10.000,00, U, 0 | 5.000,000 | 12.000 | 5.000,00 | 7.1 |
| T06 | Tipo general con céntimos | 2026, 1.000,10, G, 0 | 300,030 | 6.000 | 300,03 | 7.1 |
| T07 | Inversión a cero | 2026, 0,00, G, 0 | 0,000 | 6.000 | 0,00 | 7.1 |
| T08 | Inversión de un céntimo | 2026, 0,01, G, 0 | 0,003 | 6.000 | 0,00 | 7.1 |
| T09 | Tope 6.000, `u − 0,01` | 2026, 19.999,97, G, 0 | 5.999,991 | 6.000 | 5.999,99 | 7.1 |
| T10 | Tope 6.000, `u − 0,01` vía pendiente | 2026, 20.000,00, G, 0,01 | 5.999,990 | 6.000 | 5.999,99 | 7.1 |
| T11 | Tope 6.000, `u` | 2026, 20.000,00, G, 0 | 6.000,000 | 6.000 | 6.000,00 | 7.1 |
| T12 | Tope 6.000, `u + 0,01` | 2026, 20.000,01, G, 0 | 6.000,003 → tope | 6.000 | 6.000,00 | 7.1 |
| T13 | Tope 6.000, muy por encima | 2026, 1.000.000,00, G, 0 | 300.000 → tope | 6.000 | 6.000,00 | 7.1 |
| T14 | Tope 12.000, `u − 0,01` | 2026, 23.999,98, U, 0 | 11.999,990 | 12.000 | 11.999,99 | 7.1 |
| T15 | Tope 12.000, `u − 0,01` vía pendiente | 2026, 24.000,00, U, 0,01 | 11.999,990 | 12.000 | 11.999,99 | 7.1 |
| T16 | Tope 12.000, `u` | 2026, 24.000,00, U, 0 | 12.000,000 | 12.000 | 12.000,00 | 7.1 |
| T17 | Tope 12.000, `u + 0,01` | 2026, 24.000,01, U, 0 | 12.000,005 → tope | 12.000 | 12.000,00 | 7.1 |
| T18 | Tope 12.000, muy por encima | 2026, 500.000,00, U, 0 | 250.000 → tope | 12.000 | 12.000,00 | 7.1 |
| T19 | **Control D-IB-04** | 2026, 30.000,00, G, 0 **y** 2026, 30.000,00, U, 0 | 9.000 + 15.000 = 24.000 → tope | 12.000 | 12.000,00 | 7.1 y Manual |
| T20 | Solo G por encima de 6.000 | 2026, 30.000,00, G, 0 | 9.000 → tope | 6.000 | 6.000,00 | 7.1 |
| T21 | Solo U por encima de 12.000 | 2026, 30.000,00, U, 0 | 15.000 → tope | 12.000 | 12.000,00 | 7.1 |
| T22 | Las dos clases, por debajo del tope | 2026, 10.000,00, G, 0 **y** 2026, 17.000,00, U, 0 | 3.000 + 8.500 = 11.500 | 12.000 | 11.500,00 | 7.1 |
| T23 | Las dos clases, un céntimo por encima | 2026, 10.000,00, G, 0 **y** 2026, 18.000,02, U, 0 | 3.000 + 9.000,01 = 12.000,01 → tope | 12.000 | 12.000,00 | 7.1 |
| T24 | Tope sobre la suma, no por sumando | 2026, 20.000,00, G, 0 **y** 2026, 100,00, G, 0 | 6.000 + 30 = 6.030 → tope | 6.000 | 6.000,00 | 7.1 |
| T25 | Las dos clases, cada una con su tipo | 2026, 1.000,00, G, 0 **y** 2026, 1.000,00, U, 0 | 300 + 500 = 800 | 12.000 | 800,00 | 7.1 |
| T26 | Pendiente igual a la deducción | 2026, 1.000,00, G, 300,00 | max(0; 300 − 300) = 0 | 6.000 | 0,00 | 7.1 y ADR 003 §4.1 |
| T27 | Pendiente por encima de la deducción | 2026, 1.000,00, G, 1.000,00 | max(0; 300 − 1.000) = 0 | 6.000 | 0,00 | 7.1 y ADR 003 §4.1 |
| T28 | Pendiente un céntimo por debajo | 2026, 1.000,00, G, 299,99 | 300 − 299,99 = 0,01 | 6.000 | 0,01 | 7.1 |
| T29 | Importe negativo | 2026, −5.000,00, G, 0 | max(0; −1.500) = 0 | 6.000 | 0,00 | ADR 003 §4.1 |
| T30 | Importe negativo con pendiente | 2026, −5.000,00, G, 100,00 | max(0; −1.500 − 100) = 0 | 6.000 | 0,00 | ADR 003 §4.1 |
| T31 | Negativo junto a positivo | 2026, −5.000,00, G, 0 **y** 2026, 1.000,00, G, 0 | 0 + 300 = 300 | 6.000 | 300,00 | ADR 003 §4.1 |
| T32 | Suelo por sumando, no sobre la suma | 2026, −1.000,00, G, 0 **y** 2026, 1.000,00, G, 0 | 0 + 300 = 300 | 6.000 | 300,00 | ADR 003 §4.1 |
| T33 | Ventana, ejercicio de la inversión | 2026, 1.000,00, G, 0 | 300,000 | 6.000 | 300,00 | 7.1 |
| T34 | Ventana, ejercicio siguiente | 2025, 1.000,00, G, 0 | 300,000 | 6.000 | 300,00 | 7.1 |
| T35 | Ventana, segundo ejercicio siguiente | 2024, 1.000,00, G, 0 | 300,000 | 6.000 | 300,00 | 7.1 |
| T36 | Ventana cerrada, cuarto ejercicio | 2023, 1.000,00, G, 0 | 0 | 6.000 | 0,00 | 7.1 |
| T37 | Inversión posterior al ejercicio | 2027, 1.000,00, G, 0 | 0 | 6.000 | 0,00 | 7.1 |
| T38 | Ventana mixta | 2023, 10.000,00, G, 0 **y** 2024, 1.000,00, G, 0 | 0 + 300 = 300 | 6.000 | 300,00 | 7.1 |
| T39 | Cifra de negocio, `u − 0,01` | 2026, 1.999.999,99, U, 0 | → tope | 12.000 | 12.000,00 | 7.2.b).7.º (fuera del scope) |
| T40 | Cifra de negocio, `u` | 2026, 2.000.000,00, U, 0 | → tope | 12.000 | 12.000,00 | 7.2.b).7.º (fuera del scope) |
| T41 | Cifra de negocio, `u + 0,01` | 2026, 2.000.000,01, U, 0 | → tope | 12.000 | 12.000,00 | 7.2.b).7.º (fuera del scope) |
| T42 | Redondeo único, cuatro sumandos | 4 × (2026, 1.000,01, G, 0) | 4 × 300,003 = 1.200,012 | 6.000 | 1.200,01 | 7.1 y ADR 003 §3.d.1 |
| T43 | Redondeo único, tipos mezclados | 2026, 1.000,01, G, 0 **y** 2026, 1.000,00, U, 0 | 300,003 + 500 = 800,003 | 12.000 | 800,00 | 7.1 y ADR 003 §3.d.1 |
| T44 | Cota superior del tope en la suma convertible | 2026, 20.000,04, G, 0 | 6.000,012 → tope | 6.000 | 6.000,00 | 7.1 |
| T45 | Tope 6.000, `u + 0,01` medido en el importe previo | 2026, 20.000,03, G, 0 | 6.000,009 → 6.000,01 previo → tope | 6.000 | 6.000,00 | 7.1 |
| T46 | Tope 12.000, `u + 0,01` medido en el importe previo | 2026, 24.000,02, U, 0 | 12.000,01 exacto → tope | 12.000 | 12.000,00 | 7.1 |

Cada frontera `u` de los dos topes se prueba en `u − 0,01`, `u` y `u + 0,01` (T09–T12, T45 y
T14–T17, T46),
con el punto superior medido **en el importe previo al tope**: T45 deja la deducción compuesta en
`$6,000.01` (6.000,009 con una sola conversión a `money`, ADR 003 §3.d.1) y T46 en `$12,000.01`
exacto, de modo que sin tope la salida sería `u + 0,01` y con tope es `u`; es la convención de las
fronteras de un tope (AGENTS.md §3 y `docs/WAVE2C_SAFETY_NET.md` §7) y el caso discrimina porque el
resultado cambia al mover el tope un céntimo. Por dos vías distintas en el punto inferior: un importe
invertido que deja el producto justo por debajo del tope (T09, T14) y un pendiente que deja la
deducción justo por debajo (T10, T15). El
punto inferior del intervalo de una deducción es `$0`, probado en `$0` (T07) y en `$0.01` (T08,
T28), y también con el suelo por sumando (T26, T27, T29–T32).

## 3. Lista vacía y lista de un solo elemento (`empty_and_singleton_list`)

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T01_Empty_List:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T01_Empty_List:
  # T01. Lista vacía: sin inversión no hay base de deducción y la salida es $0,00 (art. 7.1 «las
  # cuantías invertidas durante el ejercicio» y ADR 003 §4.1). El recorrido de una lista vacía no
  # puede dejar un pendiente sin inicializar.
  definition result.investments equals []
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T02_Singleton_General:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T02_Singleton_General:
  # T02. Un solo elemento, inversión general: 1.000,00 × 30 % = 300,000 → $300,00 (art. 7.1,
  # «una deducción del 30 % de las cuantías invertidas durante el ejercicio»).
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T03_Singleton_University:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T03_Singleton_University:
  # T03. Un solo elemento, inversión en sociedad participada por universidad: 1.000,00 × 50 % =
  # 500,000 → $500,00 (art. 7.1, párrafo cuarto: «la deducción será del 50 %»).
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $500.00
```

## 4. Los dos tipos del art. 7.1 y el importe cero

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T04_Rate_30_10000:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T04_Rate_30_10000:
  # T04. Tipo general con una base holgada por debajo del tope: 10.000,00 × 30 % = 3.000,000 →
  # $3.000,00. Si el módulo aplicara el 50 % a toda inversión, daría 5.000,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $10,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T05_Rate_50_10000:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T05_Rate_50_10000:
  # T05. Tipo universitario con la misma base: 10.000,00 × 50 % = 5.000,000 → $5.000,00, por
  # debajo del tope de 12.000 euros, que no actúa (art. 7.1, párrafo cuarto).
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $10,000.00
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T06_Rate_30_Cents:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T06_Rate_30_Cents:
  # T06. El tipo se aplica al céntimo: 1.000,10 × 30 % = 300,030 → $300,03 (art. 7.1). Un módulo
  # que redondeara la base a euros daría 300,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.10
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $300.03
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T07_Zero_Investment:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T07_Zero_Investment:
  # T07. El extremo inferior de una deducción es $0: inversión de 0,00 × 30 % = 0,000 → $0,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $0.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T08_One_Cent_Investment:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T08_One_Cent_Investment:
  # T08. Un céntimo invertido: 0,01 × 30 % = 0,003, que no llega al céntimo de deducción → $0,00
  # (ADR 003 §3.d: la conversión a `money` redondea alejándose de cero, y 0,003 < 0,005).
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $0.01
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```

## 5. Frontera del tope de 6.000 euros (art. 7.1, párrafos primero y tercero)

El tope de 6.000 euros es el de la deducción cuando ninguna inversión del ejercicio es
universitaria: «El importe máximo de esta deducción es de 6.000 euros por ejercicio».

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T09_Cap_6000_Below:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T09_Cap_6000_Below:
  # T09. `u − 0,01` del tope: 19.999,97 × 30 % = 5.999,991 → $5.999,99. El producto se compone en
  # `decimal` y se convierte una sola vez; truncar el producto a euros daría 5.999,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $19,999.97
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $5,999.99
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T10_Cap_6000_Below_Prior:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T10_Cap_6000_Below_Prior:
  # T10. `u − 0,01` del tope por la vía del pendiente: 20.000,00 × 30 % = 6.000,000 y ya se aplicó
  # 0,01 en ejercicios anteriores → 6.000,00 − 0,01 = 5.999,99. Separa la lectura de la `P_i` como
  # deducción (art. 7.1) de la lectura como base: (20.000,00 − 0,01) × 30 % daría 6.000,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $20,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.01 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $5,999.99
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T11_Cap_6000_At:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T11_Cap_6000_At:
  # T11. `u` del tope: 20.000,00 × 30 % = 6.000,000, exactamente el máximo de 6.000 euros por
  # ejercicio del art. 7.1, párrafo primero.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $20,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $6,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T12_Cap_6000_Above:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T12_Cap_6000_Above:
  # T12. `u + 0,01` del tope: 20.000,01 × 30 % = 6.000,003 y el tope absorbe los 0,003 → $6.000,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $20,000.01
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $6,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T13_Cap_6000_Far_Above:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T13_Cap_6000_Far_Above:
  # T13. Muy por encima del tope: 1.000.000,00 × 30 % = 300.000,00 → el máximo de 6.000 euros deja
  # $6.000,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $6,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T44_Cap_6000_Sum_Above:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T44_Cap_6000_Sum_Above:
  # T44. La suma queda 0,012 por encima del tope: 20.000,04 × 30 % = 6.000,012 → $6.000,00. Si el
  # módulo convirtiera a `money` antes de acotar, 6.000,01 seguiría topado a 6.000,00: el caso fija
  # que el tope y la conversión no se encadenan dos veces (ADR 003 §3.d.1).
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $20,000.04
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $6,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T45_Cap_6000_Above_Exact:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T45_Cap_6000_Above_Exact:
  # T45. `u + 0,01` del tope de 6.000 euros, medido en el importe PREVIO al tope. Art. 7.1, párrafo
  # primero: «El importe máximo de esta deducción es de 6.000 euros por ejercicio.» Derivación:
  # 20.000,03 × 30 % = 6.000,009 y, con una sola conversión a `money` al final (ADR 003 §3.d.1,
  # medio céntimo al alza), el importe previo es $6,000.01 = 6.000,00 + 0,01. Sin tope la salida
  # sería $6,000.01; con el tope de 6.000 euros la salida es $6,000.00, que es lo que se asevera.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $20,000.03
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $6,000.00
```

## 6. Frontera del tope de 12.000 euros (art. 7.1, párrafo cuarto)

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T14_Cap_12000_Below:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T14_Cap_12000_Below:
  # T14. `u − 0,01` del tope universitario: 23.999,98 × 50 % = 11.999,990 → $11.999,99, un céntimo
  # por debajo de los 12.000 euros del art. 7.1, párrafo cuarto.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $23,999.98
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $11,999.99
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T15_Cap_12000_Below_Prior:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T15_Cap_12000_Below_Prior:
  # T15. `u − 0,01` por la vía del pendiente: 24.000,00 × 50 % = 12.000,000 menos 0,01 ya aplicado
  # → $11.999,99 («Esta deducción se aplicará en el ejercicio en que se materialice la inversión y
  # en los dos siguientes», art. 7.1).
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $24,000.00
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.01 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $11,999.99
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T16_Cap_12000_At:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T16_Cap_12000_At:
  # T16. `u` del tope universitario: 24.000,00 × 50 % = 12.000,000, exactamente el «importe máximo
  # de 12.000 euros por ejercicio y por contribuyente» del art. 7.1, párrafo cuarto.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $24,000.00
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T17_Cap_12000_Above:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T17_Cap_12000_Above:
  # T17. `u + 0,01` del tope universitario: 24.000,01 × 50 % = 12.000,005, que el tope absorbe → el
  # medio céntimo no se redondea a 12.000,01. El tope se aplica en `decimal` sobre la suma y después
  # hay una única conversión a `money` (ADR 003 §3.d.1).
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $24,000.01
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T18_Cap_12000_Far_Above:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T18_Cap_12000_Far_Above:
  # T18. Muy por encima del tope universitario: 500.000,00 × 50 % = 250.000,00 → $12.000,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $500,000.00
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T46_Cap_12000_Above_Exact:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T46_Cap_12000_Above_Exact:
  # T46. `u + 0,01` del tope de 12.000 euros, medido en el importe PREVIO al tope. Art. 7.1,
  # párrafo cuarto: «la deducción será del 50 % con un importe máximo de 12.000 euros por ejercicio y
  # por contribuyente». Derivación: 24.000,02 × 50 % = 12.000,01 exacto, sin fracción de céntimo; sin
  # tope la salida sería $12,000.01 = 12.000,00 + 0,01 y con el tope de 12.000 euros la salida es
  # $12,000.00, que es lo que se asevera.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $24,000.02
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```

## 7. Un solo tope por ejercicio: los 12.000 euros no son independientes de los 6.000 (decisión D-IB-04)

Estos casos son el núcleo de la lectura congelada y el único que separa las dos lecturas posibles
del art. 7.1: el tope de 12.000 euros del párrafo cuarto «no es independiente del límite general de
6.000 euros» y, cuando el contribuyente hace las dos clases de inversión, «el límite máximo de
deducción será de 12.000 euros» (Manual de la AEAT, nota tercera del fragmento congelado).

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T19_Control_DIB04_Both_Classes:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T19_Control_DIB04_Both_Classes:
  # T19. Caso de control de la decisión D-IB-04 (art. 7.1, párrafos primero y cuarto, y Manual de
  # la AEAT): 30.000,00 × 30 % = 9.000,000 y 30.000,00 × 50 % = 15.000,000; la suma es 24.000,000 y
  # el tope único de 12.000 euros deja $12.000,00.
  # La lectura de topes independientes (min(9.000; 6.000) + min(15.000; 12.000)) daría 18.000,00 y
  # es exactamente lo que este caso descarta.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $30,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 };
     BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $30,000.00
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T20_General_Only_Above_6000:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T20_General_Only_Above_6000:
  # T20. Sin ninguna inversión universitaria el tope es el general: 30.000,00 × 30 % = 9.000,000 →
  # tope de 6.000 → $6.000,00 (art. 7.1, párrafo primero). Un módulo que dejara el tope en 12.000
  # siempre daría 9.000,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $30,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $6,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T21_University_Only_Above_12000:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T21_University_Only_Above_12000:
  # T21. Con una sola inversión universitaria el tope es el del párrafo cuarto:
  # 30.000,00 × 50 % = 15.000,000 → tope de 12.000 → $12.000,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $30,000.00
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T22_Both_Classes_Under_Cap:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T22_Both_Classes_Under_Cap:
  # T22. Las dos clases de inversión sin que el tope actúe: 10.000,00 × 30 % = 3.000,000 y
  # 17.000,00 × 50 % = 8.500,000; suma 11.500,000 < 12.000 → $11.500,00. Prueba que el tope único se
  # aplica al conjunto y no a la parte general por separado: con un tope de 6.000 sobre las
  # inversiones generales el resultado sería el mismo aquí, y por eso el caso que separa las dos
  # lecturas es T19 (24.000,000 de suma topados a 12.000,00, no a 18.000,00).
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $10,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 };
     BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $17,000.00
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $11,500.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T23_Both_Classes_Just_Over:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T23_Both_Classes_Just_Over:
  # T23. Las dos clases un céntimo por encima del tope: 10.000,00 × 30 % = 3.000,000 y
  # 18.000,02 × 50 % = 9.000,010; suma 12.000,010 → tope de 12.000 → $12.000,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $10,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 };
     BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $18,000.02
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T24_Cap_On_Sum_Not_Per_Addend:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T24_Cap_On_Sum_Not_Per_Addend:
  # T24. El tope se aplica sobre la suma, no sobre cada sumando (nota de redondeo primera del
  # fragmento congelado): 20.000,00 × 30 % = 6.000,000 y 100,00 × 30 % = 30,000; suma 6.030,000, y
  # el máximo de 6.000 euros deja $6.000,00. Un módulo que topara cada sumando devolvería 6.030,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $20,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 };
     BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $100.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $6,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T25_Both_Classes_Each_Rate:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T25_Both_Classes_Each_Rate:
  # T25. La presencia de una inversión universitaria eleva el tope pero no cambia el tipo de las
  # demás: 1.000,00 × 30 % = 300,000 y 1.000,00 × 50 % = 500,000; suma 800,000 → $800,00. Un módulo
  # que aplicara el 50 % a toda la lista daría 1.000,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 };
     BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $800.00
```

## 8. Pendiente por inversión: la deducción ya aplicada se resta de la deducción, no de la base (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T26_Prior_Equals_Entitlement:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T26_Prior_Equals_Entitlement:
  # T26. La deducción de esa inversión ya está agotada: 1.000,00 × 30 % = 300,000 y se aplicaron
  # 300,00 → pendiente 0 → $0,00 (art. 7.1: la deducción no se aplica dos veces por la misma
  # inversión). La lectura de `P` como base, (1.000,00 − 300,00) × 30 %, daría 210,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $300.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T27_Prior_Above_Entitlement:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T27_Prior_Above_Entitlement:
  # T27. Entrada fuera de dominio: se aplicaron 1.000,00 cuando la deducción de esa inversión es
  # 300,000. El pendiente se acota en $0 y no se convierte en negativo (ADR 003 §4.1 y nota de
  # redondeo segunda del fragmento congelado) → $0,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $1,000.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T28_Prior_Just_Below:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T28_Prior_Just_Below:
  # T28. Un céntimo pendiente: 1.000,00 × 30 % = 300,000 − 299,99 aplicados = 0,010 → $0,01.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $299.99 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.01
```

## 9. Importes negativos (`negative_money`) y suelo por sumando

Una deducción en cuota nunca es negativa (ADR 003 §4.1, «regla de las deducciones» de la Oleada 2)
y el suelo se aplica a cada sumando antes de sumar, no sobre el total.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T29_Negative_Investment:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T29_Negative_Investment:
  # T29. Importe invertido negativo: −5.000,00 × 30 % = −1.500,000. Una cuantía invertida negativa
  # no está en el supuesto del art. 7.1 («las cuantías invertidas»), de modo que el pendiente se
  # acota en $0 y la deducción publicada es $0,00, nunca negativa (ADR 003 §4.1).
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: -$5,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T30_Negative_With_Prior:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T30_Negative_With_Prior:
  # T30. Importe negativo y pendiente ya aplicado: −5.000,00 × 30 % = −1.500,000, menos 100,00 de
  # deducción previa = −1.600,000 → acotado en $0 → $0,00 (ADR 003 §4.1).
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: -$5,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $100.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T31_Negative_Plus_Positive:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T31_Negative_Plus_Positive:
  # T31. Un elemento negativo no resta de los demás: max(0; −1.500) + max(0; 300) = 0 + 300 =
  # 300,000 → $300,00 (suelo por sumando, ADR 003 §4.1). Sumar antes de acotar daría 0,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: -$5,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 };
     BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T32_Floor_Per_Addend:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T32_Floor_Per_Addend:
  # T32. Mismo suelo con las cuantías igualadas: max(0; −300) + max(0; 300) = 300,000 → $300,00.
  # Es el caso que separa el suelo por sumando del suelo sobre la suma (este último daría 0,00).
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: -$1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 };
     BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $300.00
```

## 10. Ventana de los dos ejercicios siguientes (art. 7.1, párrafo primero)

«Esta deducción se aplicará en el ejercicio en que se materialice la inversión y en los dos
siguientes»: con `tax_year = 2026` siguen aportando las inversiones de 2026, 2025 y 2024, y ya no
aportan las de 2023 ni las de ejercicios posteriores a 2026.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T33_Window_Current_Year:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T33_Window_Current_Year:
  # T33. Ejercicio de la inversión: 1.000,00 × 30 % = 300,000 → $300,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T34_Window_Second_Year:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T34_Window_Second_Year:
  # T34. Primer ejercicio siguiente: inversión de 2025 → 1.000,00 × 30 % = 300,000 → $300,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2025
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T35_Window_Third_Year:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T35_Window_Third_Year:
  # T35. Segundo y último ejercicio siguiente: inversión de 2024 → 300,000 → $300,00. Es el límite
  # del plazo «y en los dos siguientes» y entra.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2024
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T36_Window_Closed:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T36_Window_Closed:
  # T36. Inversión de 2023, cuatro ejercicios antes: el plazo del art. 7.1 está agotado y aporta
  # 0,000 → $0,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2023
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T37_Window_Future:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T37_Window_Future:
  # T37. Inversión de 2027, posterior al ejercicio: todavía no se ha materializado y no se deduce
  # antes (art. 7.1, «en el ejercicio en que se materialice la inversión») → $0,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2027
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T38_Window_Mixed:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T38_Window_Mixed:
  # T38. La inversión caducada no se suma a la vigente: 10.000,00 × 30 % = 3.000,000 en 2023 (no
  # aporta) y 1.000,00 × 30 % = 300,000 en 2024 → $300,00. Sin el filtro de ejercicio saldría
  # 3.300,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2023
      -- invested_amount: $10,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 };
     BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2024
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $300.00
```

## 11. Redondeo único en la cadena (ADR 003 §3.d.1)

Los porcentajes se componen en `decimal`, el tope se aplica en `decimal` y hay una sola conversión
a `money`. Redondear cada sumando por separado a céntimos da otro resultado en los dos casos
siguientes.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T42_Single_Rounding_Four_Addends:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T42_Single_Rounding_Four_Addends:
  # T42. Cuatro inversiones de 1.000,01 al 30 %: cada producto es 300,003 y la suma exacta es
  # 1.200,012 → $1.200,01. Redondear cada sumando a 300,00 y sumar en `money` daría 1.200,00: es
  # doble redondeo y encadena cuatro productos sobre `money` (ADR 003 §3.d.1).
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.01
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 };
     BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.01
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 };
     BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.01
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 };
     BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.01
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $1,200.01
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T43_Single_Rounding_Mixed_Rates:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T43_Single_Rounding_Mixed_Rates:
  # T43. Los dos tipos en la misma suma: 1.000,01 × 30 % = 300,003 y 1.000,00 × 50 % = 500,000;
  # suma exacta 800,003 → $800,00. Redondear por sumando daría 300,00 + 500,00 = 800,00 en este
  # caso, así que además fija que la marca universitaria no arrastra el tipo: si las dos
  # inversiones fueran al 50 %, la suma sería 500,005 + 500,000 = 1.000,005 y el resultado
  # 1.000,01, no 800,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.01
      -- university_or_research_center_participated: false
      -- deduction_applied_in_prior_years: $0.00 };
     BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,000.00
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $800.00
```

## 12. Lo que este scope no puede probar (y por qué se prueban igual esos importes)

Cuatro umbrales del ticket **no están en la interfaz congelada** y, por tanto, no son casos del
*scope*: son hechos acreditados que el llamador entrega ya resueltos. Se dejan aquí escritos para
que la auditoría *streaming* no los busque en los tests y para que el Planner decida si alguno
debe subir a la `catala-metadata`.

| Umbral | Precepto | Por qué no se puede probar |
| :--- | :--- | :--- |
| $2.000.000,00 | art. 7.2.b).7.º «La cifra anual de negocio de la entidad no puede superar el límite de 2.000.000 de euros» | `BalearicIslandsCompanyInvestment` no lleva la cifra de negocio de la entidad: solo el importe invertido, el ejercicio, la marca universitaria y la deducción previa |
| 40 % | art. 7.2.a) «no podrá ser superior al 40 % del capital social (…) o de los derechos de voto» | no hay campo de participación en el capital ni de derechos de voto |
| cuatro años | art. 7.2.e) y f) mantenimiento de las participaciones y de los requisitos «durante un período mínimo de cuatro años» | no hay fecha del acuerdo de ampliación ni de constitución, ni fecha de devengo |
| dos años | art. 7.2.b).5.º constitución de la sociedad «en los dos años anteriores a la fecha de esta ampliación» | no hay fecha de constitución de la entidad; los «dos años» que sí se prueban son los del plazo de aplicación del art. 7.1 (T33–T38) |

Los tres importes de 2.000.000 se prueban como **cuantía invertida** en T39–T41 para dejar
constancia de que el scope no aplica ese umbral (la salida es el tope de 12.000 euros en los tres)
y de que el tope por sí solo absorbe cualquier base: si alguien trasladara el umbral de la cifra de
negocio al importe invertido, T39 seguiría pasando pero T41 fallaría.

Tampoco hay en este módulo escala autonómica ni columna «cuota íntegra» del BOE (el art. 7 es una
deducción en cuota, no un tramo de escala) y no hay ninguna excepción declarada: la
`catala-metadata` congelada no trae ningún `label` ni `exception`, de modo que no existe cadena de
excepciones que probar en este scope. El art. 7.3 —pérdida del beneficio fiscal e ingreso de la
parte dejada de pagar con intereses de demora cuando se incumplen las letras a), c), e) y f)— es
materia del llamador: no es una salida de `BalearicIslandsCompanyInvestmentDeduction`, y su
modelado (si algún día entra) exigiría un scope propio con la cuota del ejercicio del
incumplimiento.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T39_Business_Turnover_Below:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T39_Business_Turnover_Below:
  # T39. `u − 0,01` de los 2.000.000 de euros del art. 7.2.b).7.º, aquí como cuantía invertida: el
  # umbral no está en el scope, de modo que 1.999.999,99 × 50 % = 999.999,995 → tope de 12.000 →
  # $12.000,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $1,999,999.99
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T40_Business_Turnover_At:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T40_Business_Turnover_At:
  # T40. `u` de los 2.000.000 de euros: 2.000.000,00 × 50 % = 1.000.000,000 → tope → $12.000,00.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $2,000,000.00
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T41_Business_Turnover_Above:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_Oracle_BalearicIslands_Company_Investment_Deduction_T41_Business_Turnover_Above:
  # T41. `u + 0,01` de los 2.000.000 de euros: 2.000.000,01 × 50 % = 1.000.000,005 → tope →
  # $12.000,00. Que el umbral de la cifra de negocio no se aplique al importe invertido es lo único
  # que este caso puede fijar desde la interfaz congelada.
  definition result.investments equals
    [BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment {
      -- investment_year: 2026
      -- invested_amount: $2,000,000.01
      -- university_or_research_center_participated: true
      -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```
