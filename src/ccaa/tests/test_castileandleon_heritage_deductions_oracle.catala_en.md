> Using CastileAndLeon_heritage_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CL-12 Deducciones por inversión en el patrimonio histórico, cultural y natural y por donaciones para su recuperación

Oracle ciego del ticket `W2-CL-12` (arts. 9.a), 9.b) y 9.c) del Decreto Legislativo 1/2013 de
Castilla y León, con las normas comunes del art. 10.1, 10.2.h), 10.2.i) y 10.4.b)). Los valores
esperados de este fichero están deducidos **a mano** del texto fijado, con la aritmética escrita
junto a cada caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Texto fijado:
`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (BOCL-h-2013-90254, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), artículos 9 y 10. La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave2_backlog/castilla_y_leon.json`, con huella
`65f0fb6b5ed9b7892acca1c742a9cf8f670b6655827f85028f05c491407df213`.

## 0. El cálculo, a la vista

Con las siete entradas del scope de inversión —`M` = `heritage_investment_amounts`, `R` =
`property_registered_or_declared`, `W` = `works_authorised_by_competent_body`, `G` =
`general_tax_base`, `S` = `savings_tax_base`, `A` = `state_personal_and_family_allowance`, `F` =
`filing_mode`— y las seis del de donaciones (`D` = `donated_amounts`, `J` =
`donation_requirements_met` en lugar de `R` y `W`), la salida es una sola en cada scope:

| Scope | Salida | Fórmula | Precepto |
| :--- | :--- | :--- | :--- |
| `CastileAndLeonHeritageInvestmentDeduction` | `heritage_investment_deduction` | `max($0, 15 % × M)` si `R` y `W` y límite de renta; `$0` si no | arts. 9 (párrafo introductorio), 9.a), 9.b) y 10.1 |
| `CastileAndLeonHeritageDonationDeduction` | `heritage_donation_deduction` | `max($0, 15 % × D)` si `J` y límite de renta; `$0` si no | arts. 9 (párrafo introductorio), 9.c) y 10.1 |

y el límite de renta del art. 10.1, con `total = G + S` por el art. 10.2.h), es el booleano

| Condición | Lectura | Precepto |
| :--- | :--- | :--- |
| `G + S − A <= $18,900.00` | individual | art. 10.1, «supere la cuantía de 18.900 euros en tributación individual» |
| `G + S − A <= $31,500.00` | conjunta | art. 10.1, «o 31.500 euros en el caso de tributación conjunta» |

El umbral pertenece al lado que **sí** deduce: el precepto excluye a quien «supere» la cuantía, y
`ADR 003` §1.1 traduce «exceda de U» como `> U`, de modo que `G + S − A = $18,900.00` exactos
conservan el derecho y `$18,900.01` lo pierden.

## 1. El texto que fija las deducciones

Párrafo introductorio del artículo 9, copiado literalmente del texto fijado
(`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`, línea 428), del que sale el 15 %:

Los contribuyentes podrán deducirse el 15 % de las siguientes cantidades:

Artículo 9.a), copiado literalmente del texto fijado (`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`, líneas 430 a 434):

a) Las cantidades destinadas por los titulares de bienes inmuebles ubicados en Castilla y León a la restauración, rehabilitación o reparación de los mismos, siempre que concurran las siguientes condiciones:

– Que estén inscritos en el Registro de Bienes de Interés Cultural de Castilla y León o afectados por la declaración de Bien de Interés Cultural, o incluidos de acuerdo con la Ley de Patrimonio Cultural de Castilla y León, siendo necesario que los inmuebles reúnan las condiciones determinadas en el artículo 61 del Real Decreto 111/1986, de 10 de enero, de desarrollo parcial de la Ley de Patrimonio Histórico Español o las determinadas en la Ley de Patrimonio Cultural de Castilla y León.

– Que las obras de restauración, rehabilitación o reparación hayan sido autorizadas por el órgano competente de la Comunidad, de la Administración del Estado o, en su caso, por el Ayuntamiento correspondiente.

Artículo 9.b), copiado literalmente del texto fijado (`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`, línea 436):

b) Las cantidades destinadas por los titulares de bienes naturales ubicados en espacios naturales y lugares integrados en la Red Natura 2000 sitos en el territorio de Castilla y León, siempre que estas actuaciones hayan sido autorizadas o informadas favorablemente por el órgano competente de la Comunidad.

Artículo 9.c), copiado literalmente del texto fijado (`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`, líneas 438 a 444):

c) Las cantidades donadas para la rehabilitación o conservación de bienes que se encuentren en el territorio de Castilla y León, que formen parte del Patrimonio Histórico Español, o del Patrimonio Cultural de Castilla y León y que estén inscritos en el Registro General de Bienes de Interés Cultural o incluidos en el Inventario General a que se refiere la Ley 16/1985, de Patrimonio Histórico Español o en los registros o inventarios equivalentes previstos en la Ley 12/2002, de 11 de julio, de Patrimonio Cultural de Castilla y León, cuando se realicen a favor de las siguientes entidades:

– Las administraciones públicas, así como las entidades e instituciones dependientes de las mismas.

– La Iglesia Católica y las iglesias, confesiones o comunidades religiosas que tengan acuerdos de cooperación con el Estado Español.

– Las fundaciones o asociaciones que, reuniendo los requisitos establecidos en la Ley 49/2002, de 23 de diciembre, de Régimen Fiscal de Entidades sin Fines Lucrativos y de los Incentivos Fiscales al Mecenazgo, incluyan entre sus fines específicos, la reparación, conservación o restauración del patrimonio histórico.

Artículo 10.1, copiado literalmente del texto fijado (`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`, línea 474):

1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.

Artículo 10.2.h) y 10.2.i), copiados literalmente del texto fijado (`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`, líneas 492 y 494), que dicen qué es la base imponible total y cuál es el mínimo que se resta:

h) La base imponible total es igual a la base imponible general más la base imponible del ahorro.

i) El mínimo personal y familiar será el establecido por la normativa estatal del Impuesto sobre la Renta de las Personas Físicas.

Artículo 10.4.b), copiado literalmente del texto fijado (`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`, línea 512), que es la justificación documental de la letra c):

b) El contribuyente que se aplique las deducciones reguladas en las letras c), d) y e) del artículo 9 deberá estar en posesión de la justificación documental a que se refiere la Ley 49/2002, de 23 de diciembre, de Régimen Fiscal de las Entidades sin Fines Lucrativos y de los Incentivos Fiscales al Mecenazgo.

## 2. Los dos scopes que se prueban

| Scope | Entradas | Salidas |
| :--- | :--- | :--- |
| `CastileAndLeonHeritageInvestmentDeduction` | `heritage_investment_amounts`, `property_registered_or_declared`, `works_authorised_by_competent_body`, `general_tax_base`, `savings_tax_base`, `state_personal_and_family_allowance`, `filing_mode` | `heritage_investment_deduction` |
| `CastileAndLeonHeritageDonationDeduction` | `donated_amounts`, `donation_requirements_met`, `general_tax_base`, `savings_tax_base`, `state_personal_and_family_allowance`, `filing_mode` | `heritage_donation_deduction` |

Los `internal` (`income_limit_met`, `requirements_met`, `coefficient`) no se asertan: son privados
del scope y la única magnitud del contrato que el llamador ve es la salida en `money`. Todos los
casos definen **las siete** (o las seis) entradas, aunque alguna no module el resultado, para que
ningún caso dependa de si la implementación cortocircuita antes o después de mirar el límite de
renta.

## 3. Convenciones con las que se calculan los esperados

- **El 15 % se compone en `decimal` y se convierte a `money` una sola vez**, antes de acotar en
  `$0` (ADR 003 §3.d.1 y la nota de redondeo del backlog: «`$1.00 * (decimal of base * 15%)` con un
  único redondeo y acotación en `$0`»). Prohibido redondear un producto parcial y volver a operar
  sobre él.
- **Redondeo al céntimo más próximo, mitad alejándose de cero** (`src/core/fiscal_types.catala_en.md`
  §4). La sección 8 lo aísla en los medios céntimos exactos que produce el 15 %:
  `0,05 × 15 % = 0,0075` → **0,01** y `1.000,05 × 15 % = 150,0075` → **150,01**, que descartan a la
  vez el truncamiento y el redondeo al par.
- **El límite de renta es un requisito de aplicación, no un tope del importe.** Art. 10.1: la
  deducción «no será de aplicación» a quien supere la cuantía, de modo que por encima del umbral la
  salida es `$0.00`, no una deducción recortada ni prorrateada.
- **Las letras a), b) y c) del art. 9 no están en la lista de excepciones del art. 10.1.** El
  precepto exceptúa únicamente los arts. 3, 4, 7.2 y 7.3, 8 y el art. 9 [letras f) y g)], así que
  el límite de renta se aplica a las tres letras de este ticket (secciones 4 a 7 y 11).
- **La base imponible total es `G + S`** por el art. 10.2.h), y el mínimo que se resta es el
  **estatal** por el art. 10.2.i) — de ahí el nombre del campo, `state_personal_and_family_allowance`,
  y no el autonómico del art. 1 bis. La resta se prueba en la sección 6.
- **`money` compara exacto**: la diferencia se mide con tres operandos `money` y la resta de `money`
  es exacta al céntimo, así que comparar con `$18,900.00` no desplaza el umbral.
- **Suelo en `$0` de cada deducción** (ADR 003 §4.1: una deducción en cuota es una minoración y su
  importe nunca es negativo). Un importe destinado o donado negativo es un dato fuera de dominio
  del llamador (ADR 003 §4.4) y el scope solo se compromete a no devolver una deducción negativa.
- **Los requisitos de las letras a) a c) son hechos acreditados del llamador** (ADR 003 §4.2):
  inscripción y autorización en 9.a), autorización o informe favorable en 9.b), la condición del
  bien y del donatario más la justificación del art. 24 de la Ley 49/2002 en 9.c). No son aritmética
  y los casos los introducen como booleanos, sin traducirlos a dinero.
- **No hay escala ni columna «Cuota íntegra» que cerrar.** Los arts. 9 y 10.1 no traen cuadro de
  tramos: las dos deducciones son minoraciones de la cuota íntegra autonómica ya calculada en
  `CastileAndLeon_scale` y `CastileAndLeon_tax_liability`, que tienen su propio ticket.

## 4. Art. 10.1 — el límite de renta en tributación individual (frontera de $18,900.00)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Individual_Zero_Excess:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Individual_Zero_Excess:
  # M = 1.000,00; R = W = true; G = S = A = 0,00; Individual.
  # Art. 10.1: total = G + S = 0,00; 0,00 − 0,00 = 0,00 <= 18.900,00 → límite cumplido.
  # Art. 9: 15 % × 1.000,00 = 150,000 → 150,00.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Individual_Excess_One_Cent_Below:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Individual_Excess_One_Cent_Below:
  # G = 18.899,99 = u − 0,01; S = A = 0,00; Individual.
  # Art. 10.1: 18.899,99 − 0,00 = 18.899,99 no supera 18.900,00 → límite cumplido.
  # Art. 9: 15 % × 1.000,00 = 150,00.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $18,899.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Individual_Excess_At_Threshold:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Individual_Excess_At_Threshold:
  # G = 18.900,00 = u exacto; S = A = 0,00; Individual.
  # Art. 10.1: «supere la cuantía de 18.900 euros» es > y no >= (ADR 003 §1.1), así que el valor
  # exacto conserva el derecho → límite cumplido; 15 % × 1.000,00 = 150,00.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Individual_Excess_One_Cent_Above:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Individual_Excess_One_Cent_Above:
  # G = 18.900,01 = u + 0,01; S = A = 0,00; Individual.
  # Art. 10.1: 18.900,01 sí supera 18.900,00 → la deducción «no será de aplicación» → $0.00,
  # aunque R = W = true y M = 1.000,00 (que daría 150,00).
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Individual_Excess_Far_Above:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Individual_Excess_Far_Above:
  # G = 45.000,00, muy por encima del umbral; S = A = 0,00; Individual.
  # Art. 10.1: el límite no prorratea la deducción, la deja en cero → $0.00 (no 150,00 ni 72,00).
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```

## 5. Art. 10.1 — el límite de renta en tributación conjunta (frontera de $31,500.00)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Excess_One_Cent_Below:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Excess_One_Cent_Below:
  # G = 31.499,99 = u − 0,01 del umbral conjunto; S = A = 0,00; Joint.
  # Art. 10.1: 31.499,99 <= 31.500,00 → límite cumplido; 15 % × 1.000,00 = 150,00.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $31,499.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Excess_At_Threshold:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Excess_At_Threshold:
  # G = 31.500,00 = u exacto; S = A = 0,00; Joint.
  # Art. 10.1: el valor exacto no «supere» → límite cumplido; 15 % × 1.000,00 = 150,00.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $31,500.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Excess_One_Cent_Above:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Excess_One_Cent_Above:
  # G = 31.500,01 = u + 0,01; S = A = 0,00; Joint.
  # Art. 10.1: supera el umbral conjunto → $0.00 (y no 150,00).
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $31,500.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Excess_With_Savings_At_Threshold:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Excess_With_Savings_At_Threshold:
  # G = 20.000,00, S = 11.500,00, A = 0,00; Joint.
  # Art. 10.2.h): la base imponible total es G + S = 31.500,00, no solo la general; − 0,00 =
  # 31.500,00, que no supera 31.500,00 → límite cumplido; 15 % × 1.000,00 = 150,00.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $11,500.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Excess_With_Savings_One_Cent_Above:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Excess_With_Savings_One_Cent_Above:
  # G = 20.000,00, S = 11.500,01, A = 0,00; Joint.
  # Art. 10.2.h) y 10.1: G + S = 31.500,01, un céntimo por encima del umbral conjunto → $0.00.
  # Si el límite se midiera solo sobre la base general (20.000,00) daría 150,00: este caso fija
  # que la base del ahorro suma.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $11,500.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Individual_Mode_With_Joint_Level_Excess:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Individual_Mode_With_Joint_Level_Excess:
  # Las mismas bases del caso anterior (G + S = 31.500,00) en tributación Individual.
  # Art. 10.1: el umbral que se aplica es el individual, 18.900,00, y 31.500,00 lo supera → $0.00.
  # Fija que `filing_mode` selecciona el umbral y que las dos cuantías no se aplican a la vez.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $11,500.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Mode_Above_Individual_Threshold:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Mode_Above_Individual_Threshold:
  # G = 18.950,00, S = A = 0,00; Joint.
  # Art. 10.1: 18.950,00 supera el umbral individual (18.900,00) pero no el conjunto
  # (31.500,00) → límite cumplido; 15 % × 1.000,00 = 150,00. Con Individual este caso daría 0,00.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $18,950.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_investment_deduction = $150.00
```

## 6. Art. 10.1 — la resta del mínimo personal y familiar estatal

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Allowance_Brings_Excess_To_Threshold:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Allowance_Brings_Excess_To_Threshold:
  # G = 25.000,00, S = 0,00, A = 6.100,00; Individual.
  # Art. 10.2.i): el mínimo es el estatal; art. 10.1: 25.000,00 + 0,00 − 6.100,00 = 18.900,00,
  # que no supera el umbral → límite cumplido; 15 % × 1.000,00 = 150,00.
  # Sin restar el mínimo serían 25.000,00 y la salida sería 0,00: este caso es el que prueba la resta.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $6,100.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Allowance_One_Cent_Less:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Allowance_One_Cent_Less:
  # G = 25.000,00, S = 0,00, A = 6.099,99; Individual.
  # Art. 10.1: 25.000,00 − 6.099,99 = 18.900,01 = u + 0,01 → supera el umbral → $0.00.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $6,099.99
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Allowance_One_Cent_More:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Allowance_One_Cent_More:
  # G = 25.000,00, S = 0,00, A = 6.100,01; Individual.
  # Art. 10.1: 25.000,00 − 6.100,01 = 18.899,99 = u − 0,01 → límite cumplido; 150,00.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $6,100.01
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Allowance_Above_Bases:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Allowance_Above_Bases:
  # G = 10.000,00, S = 0,00, A = 12.500,00; Individual.
  # Art. 10.1: 10.000,00 − 12.500,00 = −2.500,00, que no supera 18.900,00 (una diferencia negativa
  # tampoco «supere» la cuantía) → límite cumplido; 15 % × 1.000,00 = 150,00.
  # Atraparía a quien acote la diferencia en $0 y luego compare mal, o la trate como fuera de dominio.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $12,500.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Allowance_At_Threshold:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art10_1_Joint_Allowance_At_Threshold:
  # G = 50.000,00, S = 0,00, A = 18.500,00; Joint.
  # Art. 10.1: 50.000,00 − 18.500,00 = 31.500,00, el umbral conjunto exacto → límite cumplido;
  # 15 % × 1.000,00 = 150,00. Confirma que la resta y el umbral conjunto se componen igual.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $18,500.00
  definition result.filing_mode equals Joint
  assertion result.heritage_investment_deduction = $150.00
```
## 7. Arts. 9.a) y 9.b) — los dos hechos acreditados

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_A_B_All_Requirements_Met:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_A_B_All_Requirements_Met:
  # Bien inscrito o declarado (R = true, viñeta primera del 9.a), que para un bien natural se
  # satisface con estar en la Red Natura 2000) y obras autorizadas o informadas favorablemente
  # (W = true, viñeta segunda del 9.a) y condición del 9.b)); G = 5.000,00; Individual.
  # Art. 10.1: 5.000,00 − 0,00 <= 18.900,00 → cumplido. 15 % × 2.000,00 = 300,000 → 300,00.
  definition result.heritage_investment_amounts equals $2,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_A_Property_Not_Registered:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_A_Property_Not_Registered:
  # R = false: el inmueble no está inscrito en el Registro de Bienes de Interés Cultural, ni
  # afectado por declaración, ni incluido en los registros de la Ley de Patrimonio Cultural
  # (viñeta primera del 9.a). W = true y el límite de renta se cumple, pero falta una condición
  # concurrente → $0.00 (y no 150,00).
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals false
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_A_Works_Not_Authorised:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_A_Works_Not_Authorised:
  # W = false: las obras no fueron autorizadas por el órgano competente de la Comunidad, del Estado
  # ni del Ayuntamiento (viñeta segunda del 9.a; el 9.b) pide lo mismo como «autorizadas o
  # informadas favorablemente»). R = true y límite cumplido, pero faltan las obras autorizadas →
  # $0.00.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals false
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_A_Neither_Requirement_Met:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_A_Neither_Requirement_Met:
  # R = W = false con M = 10.000,00 (que daría 1.500,00) y sin límite de renta de por medio.
  # Art. 9.a): no concurre ninguna de las dos condiciones → $0.00. Ningún `Conflict`: las dos
  # condiciones son concurrentes, no alternativas.
  definition result.heritage_investment_amounts equals $10,000.00
  definition result.property_registered_or_declared equals false
  definition result.works_authorised_by_competent_body equals false
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```

## 8. Art. 9 — el 15 % y la dirección del redondeo

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_One_Thousand:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_One_Thousand:
  # M = 1.000,00; requisitos cumplidos y límite de renta cumplido (G = 0,00).
  # Art. 9: 15 % × 1.000,00 = 150,000 → $150.00 exactos.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Two_Thousand:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Two_Thousand:
  # M = 2.000,00; requisitos y límite cumplidos.
  # Art. 9: 15 % × 2.000,00 = 300,000 → $300.00.
  definition result.heritage_investment_amounts equals $2,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_One_Cent:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_One_Cent:
  # M = 0,01 (el primer céntimo positivo); requisitos y límite cumplidos.
  # Art. 9: 15 % × 0,01 = 0,0015 → por debajo del medio céntimo → $0.00.
  definition result.heritage_investment_amounts equals $0.01
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Half_Cent_Exact:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Half_Cent_Exact:
  # M = 0,05; requisitos y límite cumplidos.
  # Art. 9: 15 % × 0,05 = 0,0075, medio céntimo superado → redondeo alejándose de cero → $0.01.
  # Descarta el truncamiento (0,00) y el redondeo al par (0,00).
  definition result.heritage_investment_amounts equals $0.05
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Round_Half_Up_Cent:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Round_Half_Up_Cent:
  # M = 1.000,05; requisitos y límite cumplidos.
  # Art. 9: 15 % × 1.000,05 = 150,0075 → $150.01 (y no 150,00).
  definition result.heritage_investment_amounts equals $1,000.05
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.01
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Round_Up_Third_Decimal:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Round_Up_Third_Decimal:
  # M = 1.234,57; requisitos y límite cumplidos.
  # Art. 9: 15 % × 1.234,57 = 185,1855 → cuarta decimal ≥ 5 → $185.19.
  definition result.heritage_investment_amounts equals $1,234.57
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $185.19
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Round_Down_Third_Decimal:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Round_Down_Third_Decimal:
  # M = 1.234,53; requisitos y límite cumplidos.
  # Art. 9: 15 % × 1.234,53 = 185,1795 → por debajo del medio céntimo → $185.18.
  definition result.heritage_investment_amounts equals $1,234.53
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $185.18
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Round_Up_To_Integer:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Round_Up_To_Integer:
  # M = 999,99; requisitos y límite cumplidos.
  # Art. 9: 15 % × 999,99 = 149,9985 → sube a la unidad → $150.00.
  definition result.heritage_investment_amounts equals $999.99
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Single_Conversion_Not_Truncation:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Single_Conversion_Not_Truncation:
  # M = 1.000,01; requisitos y límite cumplidos.
  # Art. 9: 15 % × 1.000,01 = 150,0015 → $150.00. Una sola conversión a `money` (ADR 003 §3.d.1):
  # ni 150,0015 truncado a un céntimo de más (150,01) ni un producto intermedio redondeado.
  definition result.heritage_investment_amounts equals $1,000.01
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Ten_Thousand_No_Cap:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Rate_Ten_Thousand_No_Cap:
  # M = 10.000,00; requisitos y límite cumplidos.
  # Art. 9: 15 % × 10.000,00 = 1.500,00 → $1,500.00. El art. 9 no tiene tope propio de importe:
  # el límite conjunto del 10 % del art. 10.3.b) grava la suma de las bases de las deducciones
  # (fragmento, `global_caps`) y no es una entrada de este scope, así que aquí no recorta nada.
  definition result.heritage_investment_amounts equals $10,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $1,500.00
```

## 9. Arts. 9.a) y 9.b) — suelo en $0 e importes negativos (`negative_money`)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Amount_Zero:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Amount_Zero:
  # M = 0,00 con R = W = true y límite de renta cumplido (frontera inferior del importe).
  # Art. 9: 15 % × 0,00 = 0,00 → $0.00, sin que la ausencia de importe invente una deducción.
  definition result.heritage_investment_amounts equals $0.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Negative_One_Cent:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Negative_One_Cent:
  # M = −0,01 (importe negativo literal mínimo); requisitos y límite cumplidos.
  # Art. 9 y ADR 003 §4.1: 15 % × (−0,01) = −0,0015 y la deducción no puede ser negativa → $0.00.
  definition result.heritage_investment_amounts equals -$0.01
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Negative_Ordinary:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Negative_Ordinary:
  # M = −1.000,00 (una rectificación mal signada); requisitos y límite cumplidos.
  # Art. 9: 15 % × (−1.000,00) = −150,00 → ADR 003 §4.1, suelo en $0 → $0.00.
  definition result.heritage_investment_amounts equals -$1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_Negative_Far:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_Negative_Far:
  # M = −100.000,00, negativo y de signo contrario a cualquier deducción posible; requisitos y
  # límite cumplidos.
  # Art. 9 y ADR 003 §4.1: 15 % × (−100.000,00) = −15.000,00; el suelo en $0 manda → $0.00.
  # (Una implementación que solo acotara por arriba devolvería −15.000,00 y este caso la caza.)
  definition result.heritage_investment_amounts equals -$100,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```

## 10. Art. 9.c) — el 15 % de las cantidades donadas y sus requisitos

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Zero:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Zero:
  # D = 0,00 con J = true y límite de renta cumplido (G = 0,00, Individual).
  # Art. 9.c): 15 % × 0,00 = 0,00 → $0.00.
  definition result.donated_amounts equals $0.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_One_Cent:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_One_Cent:
  # D = 0,01; J = true y límite cumplido.
  # Art. 9.c): 15 % × 0,01 = 0,0015 → $0.00 (el 15 % de un céntimo no llega al medio céntimo).
  definition result.donated_amounts equals $0.01
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Half_Cent_Exact:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Half_Cent_Exact:
  # D = 0,05; J = true y límite cumplido.
  # Art. 9.c): 15 % × 0,05 = 0,0075 → medio céntimo superado → redondeo alejándose de cero → $0.01.
  definition result.donated_amounts equals $0.05
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_One_Thousand:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_One_Thousand:
  # D = 1.000,00 (donación corriente); J = true y límite cumplido.
  # Art. 9.c): 15 % × 1.000,00 = 150,000 → $150.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Round_Up_Third_Decimal:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Round_Up_Third_Decimal:
  # D = 1.234,57; J = true y límite cumplido.
  # Art. 9.c): 15 % × 1.234,57 = 185,1855 → $185.19.
  definition result.donated_amounts equals $1,234.57
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $185.19
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Round_Half_Up_Cent:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Round_Half_Up_Cent:
  # D = 1.000,05; J = true y límite cumplido.
  # Art. 9.c): 15 % × 1.000,05 = 150,0075 → $150.01.
  definition result.donated_amounts equals $1,000.05
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $150.01
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Ten_Thousand:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Ten_Thousand:
  # D = 10.000,00; J = true y límite cumplido.
  # Art. 9.c): 15 % × 10.000,00 = 1.500,00 → $1,500.00. La letra c) no trae tope de importe
  # propio: el 10 % del art. 10.3.b) limita la suma de bases en la composición del fragmento.
  definition result.donated_amounts equals $10,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Requirements_Not_Met:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Requirements_Not_Met:
  # J = false con D = 10.000,00 (que daría 1.500,00) y el límite de renta cumplido.
  # Art. 9.c) y 10.4.b): la donación no va a favor de las administraciones públicas, la Iglesia o
  # las confesiones con acuerdo ni las fundaciones o asociaciones del tercer guion, o el bien no
  # forma parte del patrimonio protegido, o falta la justificación del art. 24 de la Ley 49/2002
  # → $0.00.
  definition result.donated_amounts equals $10,000.00
  definition result.donation_requirements_met equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Requirements_Not_Met_Above_Limit:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Requirements_Not_Met_Above_Limit:
  # J = false y G = 40.000,00 (por encima del umbral individual): fallan a la vez los requisitos
  # del art. 9.c) y el límite del art. 10.1.
  # Resultado único $0.00: son dos motivos independientes que llevan al mismo importe, sin
  # `Conflict` y sin que un supuesto tenga que prevalecer sobre el otro.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.00
```

## 11. Art. 9.c) — el límite de renta del art. 10.1 en la donación

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Income_Limit_One_Cent_Below:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Income_Limit_One_Cent_Below:
  # G = 18.899,99 = u − 0,01, S = A = 0,00; Individual; D = 1.000,00 con J = true.
  # Art. 10.1: 18.899,99 no supera 18.900,00 → límite cumplido; art. 9.c): 150,00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $18,899.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Income_Limit_At_Threshold:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Income_Limit_At_Threshold:
  # G = 18.900,00 = u exacto; S = A = 0,00; Individual; D = 1.000,00 con J = true.
  # Art. 10.1: el valor exacto no «supere» → límite cumplido; art. 9.c): 150,00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Income_Limit_One_Cent_Above:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Income_Limit_One_Cent_Above:
  # G = 18.900,01 = u + 0,01; S = A = 0,00; Individual; D = 1.000,00 con J = true.
  # Art. 10.1: supera el umbral → $0.00, aunque la donación y su justificación sean correctas.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Income_Limit_Joint_At_Threshold:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Income_Limit_Joint_At_Threshold:
  # G = 20.000,00, S = 11.500,00, A = 0,00; Joint; D = 1.000,00 con J = true.
  # Art. 10.2.h) y 10.1: G + S = 31.500,00 = u conjunto exacto → límite cumplido; 150,00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $11,500.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_donation_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Income_Limit_Joint_One_Cent_Above:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Income_Limit_Joint_One_Cent_Above:
  # G = 20.000,00, S = 11.500,01, A = 0,00; Joint; D = 1.000,00 con J = true.
  # Art. 10.1: G + S = 31.500,01 supera el umbral conjunto → $0.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $11,500.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_donation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Income_Limit_Allowance_Subtracted:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Income_Limit_Allowance_Subtracted:
  # G = 25.000,00, S = 0,00, A = 6.100,00; Individual; D = 1.000,00 con J = true.
  # Art. 10.1 y 10.2.i): 25.000,00 − 6.100,00 = 18.900,00 = u exacto → límite cumplido; 150,00.
  # Sin restar el mínimo serían 25.000,00 y la salida sería 0,00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $6,100.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $150.00
```

## 12. Art. 9.c) — suelo en $0 e importes negativos (`negative_money`)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Negative_One_Cent:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Negative_One_Cent:
  # D = −0,01 (importe negativo literal mínimo); J = true y límite cumplido.
  # Art. 9.c) y ADR 003 §4.1: 15 % × (−0,01) = −0,0015 y la deducción no puede ser negativa → $0.00.
  definition result.donated_amounts equals -$0.01
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Negative_Far:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Art9_C_Donation_Negative_Far:
  # D = −50.000,00; J = true y límite cumplido.
  # Art. 9.c) y ADR 003 §4.1: 15 % × (−50.000,00) = −7.500,00; el suelo en $0 manda → $0.00
  # (una implementación sin suelo devolvería −7.500,00 y este caso la caza).
  definition result.donated_amounts equals -$50,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.00
```

## 13. Casos de control de las lecturas prohibidas

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Not_A_Ten_Percent_Investment:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Not_A_Ten_Percent_Investment:
  # M = 1.000,00; requisitos y límite cumplidos.
  # Art. 9: el tipo es el 15 % del párrafo introductorio → $150.00. Quien leyera el 10 % del
  # art. 10.3.b) (que es un límite conjunto sobre la suma de bases, no un tipo) daría 100,00 y
  # este caso lo rechaza.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Not_A_Ten_Percent_Donation:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Not_A_Ten_Percent_Donation:
  # D = 1.000,00; J = true y límite cumplido.
  # Art. 9.c): el tipo es el 15 % del párrafo introductorio del artículo 9 → $150.00, no el 10 %
  # del límite estatal de donativos ni el 10 % del art. 10.3.b) (que darían 100,00).
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Heritage_Not_Exempt_From_The_Income_Limit:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction
scope Test_Oracle_CastileAndLeon_Heritage_Not_Exempt_From_The_Income_Limit:
  # G = 25.000,00, S = A = 0,00; Individual; M = 1.000,00 con R = W = true.
  # Art. 10.1 exceptúa del límite los arts. 3, 4, 7.2 y 7.3, 8 y el art. 9 [letras f) y g)];
  # las letras a), b) y c) no están en esa lista, así que la deducción no se aplica → $0.00.
  # Tratar el artículo 9 entero como exceptuado daría 150,00 y este caso lo rechaza.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```

## 14. Lo que este ticket no puede probar

- **Escala autonómica y columna «Cuota íntegra».** Los arts. 9 y 10.1 no traen cuadro de tramos,
  así que la comprobación de que el límite pertenece al tramo inferior (ADR 003 §1.2) no tiene
  objeto aquí: las dos deducciones son minoraciones de la cuota íntegra autonómica ya calculada en
  `CastileAndLeon_scale` y `CastileAndLeon_tax_liability`, que tienen su propio ticket.
- **Cadena de excepciones.** Ninguno de los tres artículos hace prevalecer un supuesto sobre otro
  con `label`: 9.a) y 9.b) son condiciones **concurrentes** de un mismo derecho (sección 7) y 9.c)
  es una deducción independiente con su propio hecho. El art. 10.1 tampoco es una excepción que
  haya que encadenar: es un requisito de aplicación que deja la deducción en `$0.00` y no un
  `Conflict` que alguien pudiera silenciar con una condición negativa.
- **El límite conjunto del 10 % del art. 10.3.b).** «La suma de las bases de las deducciones
  previstas en las letras a) a f) del artículo 9 no podrá exceder del 10 por 100 de la base
  liquidable del contribuyente» afecta a las letras a) a f) —los dos tickets de la tanda— y se
  declara en el `global_caps` del fragmento, no en la `catala-metadata` de este scope; por eso
  ningún caso de este fichero lo prueba, y las secciones 8 y 10 fijan importes que lo superarían
  con una base liquidable pequeña a propósito, para que la composición lo aplique una sola vez.
- **Clases de entrada `zero_divisor`, `empty_and_singleton_list` y `boundary_dates`.** La interfaz
  congelada no tiene divisores (`zero_divisor_fields` está vacío en el backlog), ni listas, ni
  fechas: son importes `money`, dos o un booleano y una enumeración. La única clase declarada por
  el ticket, `negative_money`, queda cubierta en las secciones 9 y 12.
- **Cotitularidad y prorrateo.** Ni el art. 9 ni el 10.1 reparten la deducción entre declarantes:
  el art. 10.3.a) prorratea solo las deducciones de los arts. 3 a 5, y la `catala-metadata`
  congelada no tiene campo de porcentaje de titularidad.
- **La condición de bien natural del 9.b).** El scope de inversión comparte
  `property_registered_or_declared` entre las letras a) y b); para un bien natural la condición se
  satisface con estar en la Red Natura 2000, que es el presupuesto del propio 9.b), y por eso los
  casos de la sección 7 pasan `true` cuando describen ese supuesto. Queda abierto en el cierre del
  ticket (duda D-12-1).
- **La justificación documental.** El art. 10.4.b) exige estar en posesión de la justificación del
  art. 24 de la Ley 49/2002 para las letras c), d) y e): es un hecho acreditado del llamador
  (ADR 003 §4.2), viaja en `donation_requirements_met` y ningún caso lo traduce a dinero.
