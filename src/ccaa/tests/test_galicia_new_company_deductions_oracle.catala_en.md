> Using Galicia_new_company_deductions

# Tests (Oracle) — W2-GA-07 Deducción por inversión en entidades nuevas o de reciente creación y por su financiación

Oracle ciego: todos los valores esperados de este fichero están deducidos a mano del texto fijado de
la Comunidad Autónoma de Galicia (`sources/ccaa/2026/galicia/BOE-A-2011-18161.md`, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), sin ejecutar el módulo. No se ha leído el código del
Coder ni sus tests. La spec que se prueba es la `catala-metadata` congelada por el Planner (huella
`c92f9527c6a1c7878a7f70aa9f6a6d98cc64759dcba7b526650b8b0f365c056c`).

## Cuentas de partida

Texto de los artículos (cita literal):

- Art. 5.Nueve.1: «Los contribuyentes podrán deducir en la cuota íntegra autonómica, y con límite de
  6.000 euros, el 30 % de las cantidades invertidas durante el ejercicio en la adquisición de
  acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o
  de ampliación de capital en sociedades anónimas, limitadas, sociedades laborales y cooperativas».
- Art. 5.Nueve.2: «La deducción regulada en el número 1 podrá incrementarse en un 15 % adicional, con
  límite de 9.000 euros, cuando, además de cumplir los requisitos de dicho número, se diese una de
  las siguientes circunstancias», y sus letras a), b) y c): pyme innovadora (Orden ECC/1087/2015),
  sociedad promotora de un proyecto con calificación de iniciativa de empleo de base tecnológica
  (Decreto 56/2007) o participación de universidades u organismos de investigación.
- Art. 5.Diez.1: «Los contribuyentes podrán deducir en la cuota íntegra autonómica, y con límite
  conjunto de 20.000 euros, las siguientes cantidades: a) El 30 % de las cantidades invertidas
  durante el ejercicio en la adquisición de capital social como consecuencia de acuerdos de
  constitución de sociedades o de ampliación de capital […]; b) Con respecto a las mismas entidades,
  podrá deducirse el 30 % de las cantidades prestadas durante el ejercicio, así como de las
  cantidades garantizadas personalmente por el contribuyente».
- Art. 5.Diez.2: «Las deducciones reguladas en el número anterior podrán incrementarse en un 15 %
  adicional, con límite de 35.000 euros, cuando, además de cumplirse los requisitos de dicho número,
  se diese una de las siguientes circunstancias», con las mismas tres letras a), b) y c) del art. 5.

### Naturaleza de los tres topes: se aplican a la deducción, no a la base

Los tres importes del artículo acotan la **cuantía deducible**: el número 1 dice «con límite de
6.000 euros, el 30 % de las cantidades invertidas» y el número 2 «con límite de 9.000 euros» el 15 %
adicional. Por eso una base igual a 6.000,01 € no topa en nada: su 30 % es 1.800,003 → $1,800.00.
Se prueba expresamente, porque la lectura contraria (tope sobre la base) es el error de moldeado más
probable de este artículo.

### El 15 % del art. 5.Nueve.2 se calcula sobre las cantidades invertidas

«Incrementarse en un 15 % adicional, con límite de 9.000 euros» solo tiene sentido si el 15 % se
aplica al importe invertido: si se aplicara al importe ya deducido, el máximo posible sería el 15 %
de 6.000 = 900 euros y el tope de 9.000 euros sería inalcanzable, de modo que la propia letra
declararía un límite muerto. Se prueba, en consecuencia, `0,15 × base` con tope de $9,000.00.

Los dos conceptos se suman en un solo `output`: la base del número 1 topada en $6,000.00 y el
incremento topado en $9,000.00, cada uno convertido a `money` una sola vez por ser él mismo un
importe legal (ADR 003 §3.c.2), y la suma en `money` sin redondeo adicional. Máximo legal de la
deducción: 6.000 + 9.000 = $15,000.00.

### Art. 5.Diez: una sola base, un solo producto y un solo tope

El número 1 enumera «las siguientes cantidades» con «límite conjunto de 20.000 euros»: los dos
treinta por ciento (inversión y préstamo o garantía) comparten tope, así que la magnitud legal es una
sola —`0,30 × (invertido + prestado)`— con un único redondeo (ADR 003 §3.d.1). Esa es la lectura que
se prueba y la que hace visible el caso del céntimo: con 1.000,01 + 1.000,01 la suma es 2.000,02 y su
30 % es 600,006 → $600.01; redondear cada treinta por ciento por separado daría 300,00 + 300,00 =
$600.00 y se apartaría del céntimo.

### Fronteras de los tres topes

Como el tope se aplica a la deducción y no a la base, la frontera se calcula desde dentro: el importe
en que el producto iguala el tope.

| Tope | Base en que el producto iguala el tope | u − 0,01 (producto → deducción) | u (producto) | u + 0,01 (producto → deducción) |
| ---: | :--- | :--- | :--- | :--- |
| $6,000.00 (5.Nueve.1) | 6.000 ÷ 0,30 = 20.000,00 | B = 19.999,97 → 5.999,991 → $5,999.99 | B = 20.000,00 → 6.000,00 → $6,000.00 | B = 20.000,01 → 6.000,003 → tope $6,000.00 |
| $9,000.00 (5.Nueve.2) | 9.000 ÷ 0,15 = 60.000,00 | B = 59.999,93 → 8.999,9895 → $8,999.99 | B = 60.000,00 → 9.000,00 → $9,000.00 | B = 60.000,01 → 9.000,0015 → tope $9,000.00 |
| $20,000.00 (5.Diez.1) | 20.000 ÷ 0,30 = 66.666,666… | I + P = 66.666,63 → 19.999,989 → $19,999.99 | I + P = 66.666,66 → 19.999,998 → $20,000.00 | I + P = 66.666,67 → 20.000,001 → tope $20,000.00 |

El tope conjunto del art. 5.Diez no tiene frontera exacta en céntimos, porque 20.000 ÷ 0,30 no es un
número entero de céntimos: 66.666,66 ya da $20,000.00 sin que el tope muerda y 66.666,67 es el primer
céntimo en que el producto (20.000,001) supera el tope y queda recortado. Para que el tope muerda de
forma inequívoca se prueba además una suma de $100,000.00, cuyo treinta por ciento es $30,000.00 y se
queda en $20,000.00.

### Cálculo a mano: art. 5.Nueve (`GaliciaNewCompanyInvestmentDeduction`)

`30 % de B` y `15 % de B` se calculan en `decimal` y se convierten a `money` una sola vez cada uno
(redondeo al céntimo más próximo, mitad alejándose de cero); después se aplican los topes y se suma.

| Caso | B | Requisitos | Innovadora | 30 % de B | Tope 6.000 | 15 % de B | Tope 9.000 | Esperado |
| :--- | ---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: |
| Base cero | $0.00 | sí | no | 0,00 | — | — | — | $0.00 |
| Base cero e incremento | $0.00 | sí | sí | 0,00 | — | 0,00 | — | $0.00 |
| Base cero sin requisitos | $0.00 | no | no | 0,00 | — | — | — | $0.00 |
| Base negativa | -$1,000.00 | sí | no | -300,00 | — | — | — | $0.00 |
| Base negativa sin requisitos | -$1,000.00 | no | no | -300,00 | — | — | — | $0.00 |
| Sin requisitos | $20,000.00 | no | no | 6.000,00 | — | — | — | $0.00 |
| Sin requisitos, con incremento | $50,000.00 | no | sí | 15.000,00 | — | 7.500,00 | — | $0.00 |
| Base igual al tope nominal | $6,000.01 | sí | no | 1.800,003 → 1.800,00 | no llega | — | — | $1,800.00 |
| Base del tope del incremento | $9,000.01 | sí | sí | 2.700,003 → 2.700,00 | no llega | 1.350,0015 → 1.350,00 | no llega | $4,050.00 |
| Mitad del tope | $10,000.00 | sí | no | 3.000,00 | no llega | — | — | $3,000.00 |
| Mitad del tope, innovadora | $10,000.00 | sí | sí | 3.000,00 | no llega | 1.500,00 | no llega | $4,500.00 |
| u − 0,01 del tope | $19,999.97 | sí | no | 5.999,991 → 5.999,99 | no llega | — | — | $5,999.99 |
| u − 0,01, innovadora | $19,999.98 | sí | sí | 5.999,994 → 5.999,99 | no llega | 2.999,997 → 3.000,00 | no llega | $8,999.99 |
| u del tope | $20,000.00 | sí | no | 6.000,00 | igual | — | — | $6,000.00 |
| u del tope, innovadora | $20,000.00 | sí | sí | 6.000,00 | igual | 3.000,00 | no llega | $9,000.00 |
| u + 0,01 del tope | $20,000.01 | sí | no | 6.000,003 → 6.000,00 | muerde | — | — | $6,000.00 |
| Tope muy superado | $50,000.00 | sí | no | 15.000,00 | muerde | — | — | $6,000.00 |
| u − 0,01 del tope del incremento | $59,999.93 | sí | sí | 17.999,979 → 17.999,98 | muerde | 8.999,9895 → 8.999,99 | no llega | $14,999.99 |
| u del tope del incremento | $60,000.00 | sí | sí | 18.000,00 | muerde | 9.000,00 | igual | $15,000.00 |
| u + 0,01 del tope del incremento | $60,000.01 | sí | sí | 18.000,003 → 18.000,00 | muerde | 9.000,0015 → 9.000,00 | muerde | $15,000.00 |
| Doble tope | $100,000.00 | sí | sí | 30.000,00 | muerde | 15.000,00 | muerde | $15,000.00 |

### Cálculo a mano: art. 5.Diez (`GaliciaNewCompanyFinancingDeduction`)

| Caso | Invertido | Prestado o garantizado | Requisitos | Suma | 30 % de la suma | Tope 20.000 | Esperado |
| :--- | ---: | ---: | :---: | ---: | ---: | ---: | ---: |
| Base cero | $0.00 | $0.00 | sí | 0,00 | 0,00 | — | $0.00 |
| Base cero sin requisitos | $0.00 | $0.00 | no | 0,00 | 0,00 | — | $0.00 |
| Solo inversión | $10,000.00 | $0.00 | sí | 10.000,00 | 3.000,00 | — | $3,000.00 |
| Solo préstamo | $0.00 | $10,000.00 | sí | 10.000,00 | 3.000,00 | — | $3,000.00 |
| Inversión y préstamo | $10,000.00 | $10,000.00 | sí | 20.000,00 | 6.000,00 | — | $6,000.00 |
| Redondeo único de la suma | $1,000.01 | $1,000.01 | sí | 2.000,02 | 600,006 → 600,01 | — | $600.01 |
| Redondeo al alza del producto | $19,999.99 | $0.00 | sí | 19.999,99 | 5.999,997 → 6.000,00 | — | $6,000.00 |
| Redondeo a la baja del producto | $20,000.01 | $0.00 | sí | 20.000,01 | 6.000,003 → 6.000,00 | — | $6,000.00 |
| Inversión negativa | -$1,000.00 | $0.00 | sí | -1.000,00 | -300,00 | — | $0.00 |
| Por debajo del tope | $40,000.00 | $0.00 | sí | 40.000,00 | 12.000,00 | no llega | $12,000.00 |
| Sin requisitos | $50,000.00 | $50,000.00 | no | 100.000,00 | 30.000,00 | — | $0.00 |
| u − 0,01 del tope conjunto | $33,333.31 | $33,333.32 | sí | 66.666,63 | 19.999,989 → 19.999,99 | no llega | $19,999.99 |
| u del tope conjunto | $33,333.33 | $33,333.33 | sí | 66.666,66 | 19.999,998 → 20.000,00 | igual | $20,000.00 |
| u + 0,01 del tope conjunto | $33,333.33 | $33,333.34 | sí | 66.666,67 | 20.000,001 → 20.000,00 | muerde | $20,000.00 |
| Tope conjunto muy superado | $50,000.00 | $50,000.00 | sí | 100.000,00 | 30.000,00 | muerde | $20,000.00 |

### Los umbrales de participación (1 % y 40 %) no son representables en la `catala-metadata` congelada

El art. 5.Nueve.1.a) exige que la participación, «computada junto con las del cónyuge o personas unidas
por razón de parentesco, en línea directa o colateral, por consanguinidad o afinidad hasta el tercer
grado incluido», «no puede ser superior al 40 % ni inferior al 1 % del capital social […] o de sus
derechos de voto en ningún momento y durante los tres años siguientes a la constitución o ampliación»,
con excepción del límite máximo en «sociedades laborales o cooperativas compuestas únicamente por dos
personas socias». El art. 5.Diez.1.a) repite el 1 %–40 % y añade dos desigualdades propias: en préstamo
o garantía la participación no es necesaria pero, si existe, no puede superar el 40 %, y «el importe
prestado o garantizado por el contribuyente tiene que ser superior al 1 % del patrimonio neto de la
sociedad». Son, por tanto, tres umbrales con tres formas distintas: `1 % ≤ p ≤ 40 %` (rango cerrado,
el 1 % y el 40 % incluidos), `p ≤ 40 %` en préstamos y garantías, e importe **estrictamente** superior
al 1 % (el 1 % exacto queda fuera) del patrimonio neto.

Los dos `scopes` congelados reciben esas condiciones como un único hecho del llamador
(`participation_and_entity_requirements_met`, ADR 003 §4.2), así que la frontera numérica no se puede
probar contra la `catala-metadata` congelada: se prueban los dos lados del booleano (cumplido y no
cumplido) y la frontera queda como duda abierta del cierre para el llamador que lo rellene.

Lo mismo ocurre con los umbrales en años y plazos, que son hechos acreditados y no entradas del
módulo: tres años de mantenimiento de la participación (5.Nueve.1.d y 5.Diez.1.e), tres años de
domicilio, actividad y persona ocupada (5.Nueve.1.b.1.º a 3.º; 5.Diez.1.b.1.º a 3.º), contrato de
duración mínima de un año formalizado dentro de los dos años siguientes a la constitución o ampliación
(5.Diez.1.b.3.º), incremento de plantilla a mantener «durante los veinticuatro meses siguientes […] y
[…] durante un periodo adicional de otros veinticuatro meses» en el art. 5.Nueve.1.b.4.º frente a «un
periodo adicional de otros doce meses» en el art. 5.Diez.1.b.4.º (asimetría literal entre los dos
números), préstamos con plazo superior a cinco años y amortización no superior al 20 % anual del
principal, garantías no inferiores a cinco años (5.Diez.1.e), y prohibición de funciones ejecutivas o
de dirección y de relación laboral durante diez años (5.Diez.1.c).

### Cadena de excepciones

No hay ninguna: ni el art. 5.Nueve ni el art. 5.Diez encadenan `label` y `exception` dentro de su
propio número, y la `catala-metadata` congelada no declara ningún `label`. Las incompatibilidades del
artículo son **entre números** y se declaran cada una en su número: «La deducción contenida en este
número resultará incompatible, para las mismas inversiones, con las deducciones previstas en los
números 9 y 11 de este artículo» (5.Diez, último párrafo), «La deducción contenida en este apartado
resultará incompatible, para las mismas inversiones, con las deducciones previstas en los apartados 9
y 10 anteriores» (5.Once.4) y «Esta deducción es incompatible con las recogidas en los números nueve,
diez y once de este artículo» (5.Quince). Por eso los dos `scopes` calculan su importe sin mirar a los
otros y el llamador aplica uno solo (art. 77.1.b): no hay conflicto que silenciar aquí, y ningún caso
de este fichero espera `Conflict`.

### Tramos de escala

Este ticket no toca ninguna escala autonómica: el art. 5.Nueve y el art. 5.Diez son deducciones sobre
la cuota íntegra autonómica y no declaran tipos por tramos. La comprobación de «el límite pertenece al
tramo inferior» (ADR 003 §1.2) y de la coherencia de la columna «cuota íntegra» corresponde al ticket
de la escala (W2-GA-01) y no se duplica aquí; en este fichero la regla §1.2 se aplica donde sí hay
frontera: el importe exactamente igual a cada tope pertenece al lado sin recorte ($6,000.00 con
$6,000.00 de producto, $9,000.00 con $9,000.00 y $20,000.00 con $20,000.00), porque el texto dice «con
límite de» y no «inferior a».

### Clases de entrada

El ticket declara una sola clase, `zero_divisor`, con `zero_divisor_fields` vacío. La evidencia son
las dos bases a `$0.00` (`investment_deduction_base` y `loaned_or_guaranteed_deduction_base`), que son
los divisores que el módulo tendría que blindar si algún día reparte la base entre conceptos; hoy no
hay división, así que la clase se cubre por equivalencia: base cero con requisitos cumplidos y sin
ellos, e incremento del 15 % con base cero (0 × 15 % = 0: el incremento no crea derecho por sí solo).
Se añade además un importe negativo literal (-$1,000.00) en los dos `scopes` como valor fuera de
contrato, que devuelve `$0.00` porque el importe de una deducción en cuota no puede ser negativo
(ADR 003 §4.1). Las otras tres clases cerradas de `scripts/check_boundaries.py` no son representables
contra esta `catala-metadata`: no hay listas en las entradas (`empty_and_singleton_list`) ni fechas de
devengo, alta o baja (`boundary_dates`), y `negative_money` no es clase declarada del ticket (se cubre,
no obstante, por equivalencia, incluidos el préstamo negativo con inversión positiva y las dos bases
negativas).

### Saneamiento de la tanda 2B: la deducción en cuota nunca es negativa

Las tres cuantías de los arts. 5.Nueve y 5.Diez son deducciones **en la cuota íntegra autonómica**: un
importe negativo no minoraría la cuota, la aumentaría, y además vencería al tope positivo del precepto
(6.000, 9.000, 20.000 y 35.000 euros). Por eso las dos bases se acotan por abajo con `Money.max of $0`
antes de multiplicarse y cada sumando del art. 5.Diez se acota por separado: una base de préstamo o
garantía negativa no puede restar de la inversión en acciones, ni en la rama general ni en la del
número 2. Las tablas de §«Cálculo a mano» conservan el producto negativo como aritmética de partida y
fijan como esperado `$0.00`.

## GaliciaNewCompanyInvestmentDeduction — art. 5.Nueve

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Cero:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Cero:
  # Clase `zero_divisor`: la base a $0 es el divisor que el módulo blindaría si repartiera la base.
  # Con los requisitos cumplidos el 30 % de 0 es 0 y no hay derecho: 0,00. Art. 5.Nueve.1.
  definition result.investment_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Cero_Con_Incremento:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Cero_Con_Incremento:
  # Con base cero el incremento del art. 5.Nueve.2 tampoco crea derecho: 0 × 15 % = 0,00. La
  # circunstancia de la letra a) no aporta importe propio.
  definition result.investment_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Cero_Sin_Requisitos:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Cero_Sin_Requisitos:
  # Base cero y requisitos del art. 5.Nueve.1.a) a d) incumplidos: 0,00 por los dos lados.
  definition result.investment_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals false
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Negativa:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Negativa:
  # Importe fuera de contrato: la ley no regula «cantidades invertidas» negativas. La deducción se
  # aplica en la cuota y no puede aumentarla (ADR 003 §4.1), así que el suelo en $0 devuelve 0,00 en
  # lugar de los -300,00 del 30 % de (-1.000). El tope de 6.000 no llega a morder.
  definition result.investment_deduction_base equals -$1,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Negativa_Sin_Requisitos:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Negativa_Sin_Requisitos:
  # Sin los requisitos del número 1 no hay «contribuyentes podrán deducir» que aplicar: 0,00 sobre
  # una base negativa.
  definition result.investment_deduction_base equals -$1,000.00
  definition result.participation_and_entity_requirements_met equals false
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Sin_Requisitos:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Sin_Requisitos:
  # Cualquiera de las letras a) a d) incumplida deja la deducción a 0,00 aunque el importe invertido
  # llegue justo al tope del número 1: 0,00.
  definition result.investment_deduction_base equals $20,000.00
  definition result.participation_and_entity_requirements_met equals false
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Sin_Requisitos_Con_Incremento:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Sin_Requisitos_Con_Incremento:
  # El art. 5.Nueve.2 exige «además de cumplir los requisitos de dicho número»: con la letra a)
  # cumplida pero los requisitos del número 1 incumplidos no hay 15 % que sumar. 0,00.
  definition result.investment_deduction_base equals $50,000.00
  definition result.participation_and_entity_requirements_met equals false
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Igual_Al_Tope_Nominal:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Igual_Al_Tope_Nominal:
  # El tope de 6.000 euros del número 1 acota la deducción, no la base: con B = 6.000,01 el 30 % es
  # 1.800,003 → 1.800,00 y el tope no se toca.
  definition result.investment_deduction_base equals $6,000.01
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Igual_Al_Tope_Del_Incremento:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Igual_Al_Tope_Del_Incremento:
  # El tope de 9.000 euros del número 2 también acota la deducción y no la base: con B = 9.000,01
  # valen 30 % = 2.700,003 → 2.700,00 y 15 % = 1.350,0015 → 1.350,00; 2.700,00 + 1.350,00 = 4.050,00.
  definition result.investment_deduction_base equals $9,000.01
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $4,050.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Mitad_Del_Tope:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Mitad_Del_Tope:
  # Punto intermedio sin tope: 30 % × 10.000,00 = 3.000,00 y sin circunstancia de las letras a) a c)
  # del número 2 no hay incremento.
  definition result.investment_deduction_base equals $10,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Mitad_Del_Tope_Innovadora:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Mitad_Del_Tope_Innovadora:
  # Pyme innovadora (art. 5.Nueve.2.a): 30 % × 10.000 = 3.000,00 más el 15 % adicional sobre el
  # importe invertido, 1.500,00; total 4.500,00.
  definition result.investment_deduction_base equals $10,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $4,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Menos_Un_Centimo:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Menos_Un_Centimo:
  # u − 0,01 del tope de 6.000: B = 19.999,97 da 0,30 × 19.999,97 = 5.999,991 → 5.999,99 y el tope
  # no muerde todavía.
  definition result.investment_deduction_base equals $19,999.97
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $5,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Menos_Un_Centimo_Innovadora:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Menos_Un_Centimo_Innovadora:
  # Con B = 19.999,98 el 30 % es 5.999,994 → 5.999,99 y el 15 % es 2.999,997 → 3.000,00 (el único
  # redondeo de cada importe legal se hace antes de aplicar los topes); 5.999,99 + 3.000,00 =
  # 8.999,99, un céntimo por debajo del tope del incremento.
  definition result.investment_deduction_base equals $19,999.98
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $8,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Exacto:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Exacto:
  # u del tope: B = 20.000,00 → 0,30 × 20.000,00 = 6.000,00. El texto dice «con límite de 6.000
  # euros», así que el importe exactamente igual al límite cabe entero (ADR 003 §1.2).
  definition result.investment_deduction_base equals $20,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Exacto_Innovadora:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Exacto_Innovadora:
  # Con B = 20.000,00 la deducción general llega justo a 6.000,00 y el incremento del número 2 vale
  # 0,15 × 20.000,00 = 3.000,00, muy por debajo de su propio tope; total 9.000,00.
  definition result.investment_deduction_base equals $20,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Mas_Un_Centimo:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Mas_Un_Centimo:
  # u + 0,01 del tope: B = 20.000,01 da 0,30 × 20.000,01 = 6.000,003 → 6.000,00 y el tope lo deja en
  # 6.000,00. La deducción no crece ni un céntimo por encima de 20.000,00 de base.
  definition result.investment_deduction_base equals $20,000.01
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Muy_Superado:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Muy_Superado:
  # El tope del número 1 mordiendo sin ambigüedad de redondeo: 0,30 × 50.000,00 = 15.000,00 → el
  # tope deja la deducción en 6.000,00 y no en 15.000,00.
  definition result.investment_deduction_base equals $50,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals false
  assertion result.new_company_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Incremento_Menos_Un_Centimo:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Incremento_Menos_Un_Centimo:
  # Auditoría tanda 2: con las circunstancias del art. 5.Nueve.2 la deducción es
  # min(45 % × base, 9.000) (Manual de ayuda Renta 2025, Galicia 10.11.9); frontera en base 20.000.
  # u − 0,01 del tope del incremento: B = 59.999,93 → 30 % = 17.999,979 → 17.999,98 recortado a
  # 6.000,00; 15 % = 8.999,9895 → 8.999,99, un céntimo por debajo de 9.000,00; total 14.999,99.
  definition result.investment_deduction_base equals $19,999.97
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $8,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Incremento_Exacto:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Incremento_Exacto:
  # Auditoría tanda 2: con las circunstancias del art. 5.Nueve.2 la deducción es
  # min(45 % × base, 9.000) (Manual de ayuda Renta 2025, Galicia 10.11.9); frontera en base 20.000.
  # u del tope del incremento: B = 60.000,00 → 0,15 × 60.000,00 = 9.000,00 exacto, que cabe entero
  # («con límite de 9.000 euros»), más los 6.000,00 del número 1: 15.000,00.
  definition result.investment_deduction_base equals $20,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Incremento_Mas_Un_Centimo:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Tope_Incremento_Mas_Un_Centimo:
  # Auditoría tanda 2: con las circunstancias del art. 5.Nueve.2 la deducción es
  # min(45 % × base, 9.000) (Manual de ayuda Renta 2025, Galicia 10.11.9); frontera en base 20.000.
  # u + 0,01 del tope del incremento: B = 60.000,01 → 0,15 × 60.000,01 = 9.000,0015 → 9.000,00,
  # que el tope vuelve a dejar en 9.000,00; total 6.000,00 + 9.000,00 = 15.000,00.
  definition result.investment_deduction_base equals $20,000.03
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Doble_Tope:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Doble_Tope:
  # Auditoría tanda 2: con las circunstancias del art. 5.Nueve.2 la deducción es
  # min(45 % × base, 9.000) (Manual de ayuda Renta 2025, Galicia 10.11.9); frontera en base 20.000.
  # Máximo legal del artículo: los dos topes mordiendo a la vez. 30 % × 100.000,00 = 30.000,00 →
  # 6.000,00 y 15 % × 100.000,00 = 15.000,00 → 9.000,00; total 6.000 + 9.000 = 15.000,00.
  definition result.investment_deduction_base equals $100,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $9,000.00
```

## GaliciaNewCompanyFinancingDeduction — art. 5.Diez

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Base_Cero:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Base_Cero:
  definition result.innovative_technology_or_university_entity equals false
  # Clase `zero_divisor` en las dos bases: 0,00 invertido y 0,00 prestado o garantizado con los
  # requisitos del art. 5.Diez.1.a) a e) cumplidos dan 0,00.
  definition result.investment_deduction_base equals $0.00
  definition result.loaned_or_guaranteed_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Base_Cero_Sin_Requisitos:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Base_Cero_Sin_Requisitos:
  definition result.innovative_technology_or_university_entity equals false
  # Las dos bases a cero y los requisitos incumplidos: 0,00 por los dos lados.
  definition result.investment_deduction_base equals $0.00
  definition result.loaned_or_guaranteed_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals false
  assertion result.new_company_financing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Solo_Inversion:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Solo_Inversion:
  definition result.innovative_technology_or_university_entity equals false
  # Art. 5.Diez.1.a): 30 % × 10.000,00 invertidos = 3.000,00, sin préstamo; el 30 % de la base
  # prestada vacía no aporta nada.
  definition result.investment_deduction_base equals $10,000.00
  definition result.loaned_or_guaranteed_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Solo_Prestamo:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Solo_Prestamo:
  definition result.innovative_technology_or_university_entity equals false
  # Art. 5.Diez.1.b): 30 % × 10.000,00 prestados o garantizados = 3.000,00, sin inversión en capital.
  definition result.investment_deduction_base equals $0.00
  definition result.loaned_or_guaranteed_deduction_base equals $10,000.00
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Inversion_Y_Prestamo:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Inversion_Y_Prestamo:
  definition result.innovative_technology_or_university_entity equals false
  # Los dos conceptos del número 1 suman la misma base con límite conjunto: 30 % × (10.000,00 +
  # 10.000,00) = 30 % × 20.000,00 = 6.000,00, por debajo del tope de 20.000,00.
  definition result.investment_deduction_base equals $10,000.00
  definition result.loaned_or_guaranteed_deduction_base equals $10,000.00
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Redondeo_Unico_De_La_Suma:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Redondeo_Unico_De_La_Suma:
  definition result.innovative_technology_or_university_entity equals false
  # Un solo producto y un solo redondeo sobre la base conjunta (ADR 003 §3.d.1): 30 % × 2.000,02 =
  # 600,006 → 600,01. Redondear cada treinta por ciento por separado daría 300,00 + 300,00 = 600,00,
  # que es la cifra que este caso descarta.
  definition result.investment_deduction_base equals $1,000.01
  definition result.loaned_or_guaranteed_deduction_base equals $1,000.01
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $600.01
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Redondeo_Al_Alza:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Redondeo_Al_Alza:
  definition result.innovative_technology_or_university_entity equals false
  # Tercer decimal 7: 0,30 × 19.999,99 = 5.999,997 → 6.000,00 (al céntimo más próximo, mitad
  # alejándose de cero). No es el tope de 6.000 del art. 5.Nueve, que no existe en el art. 5.Diez:
  # aquí el único tope es el conjunto de 20.000,00 y no muerde.
  definition result.investment_deduction_base equals $19,999.99
  definition result.loaned_or_guaranteed_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Redondeo_A_La_Baja:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Redondeo_A_La_Baja:
  definition result.innovative_technology_or_university_entity equals false
  # Tercer decimal 3: 0,30 × 20.000,01 = 6.000,003 → 6.000,00. Confirma que el redondeo de la base
  # se hace sobre la base conjunta y no sobre cada concepto por separado.
  definition result.investment_deduction_base equals $20,000.01
  definition result.loaned_or_guaranteed_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Inversion_Negativa:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Inversion_Negativa:
  definition result.innovative_technology_or_university_entity equals false
  # Importe negativo fuera de contrato: el art. 5.Diez habla de «cantidades invertidas» y la
  # deducción se aplica en la cuota, que no puede aumentar (ADR 003 §4.1). La base se acota a $0 y el
  # resultado es 0,00 en lugar de los -300,00 del 30 % de (-1.000,00).
  definition result.investment_deduction_base equals -$1,000.00
  definition result.loaned_or_guaranteed_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Por_Debajo_Del_Tope:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Por_Debajo_Del_Tope:
  definition result.innovative_technology_or_university_entity equals false
  # 30 % × 40.000,00 = 12.000,00, todavía por debajo del límite conjunto de 20.000,00.
  definition result.investment_deduction_base equals $40,000.00
  definition result.loaned_or_guaranteed_deduction_base equals $0.00
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $12,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Sin_Requisitos:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Sin_Requisitos:
  definition result.innovative_technology_or_university_entity equals false
  # «Para tener derecho a estas deducciones habrán de cumplirse los siguientes requisitos»: con las
  # letras a) a e) del art. 5.Diez.1 incumplidas no hay deducción aunque el 30 % dé 30.000,00. 0,00.
  definition result.investment_deduction_base equals $50,000.00
  definition result.loaned_or_guaranteed_deduction_base equals $50,000.00
  definition result.participation_and_entity_requirements_met equals false
  assertion result.new_company_financing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Tope_Menos_Un_Centimo:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Tope_Menos_Un_Centimo:
  definition result.innovative_technology_or_university_entity equals false
  # u − 0,01 del límite conjunto: la base es 33.333,31 + 33.333,32 = 66.666,63 y su 30 % es
  # 19.999,989 → 19.999,99, un céntimo por debajo de 20.000,00.
  definition result.investment_deduction_base equals $33,333.31
  definition result.loaned_or_guaranteed_deduction_base equals $33,333.32
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $19,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Tope_Exacto:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Tope_Exacto:
  definition result.innovative_technology_or_university_entity equals false
  # u del límite conjunto: 33.333,33 + 33.333,33 = 66.666,66 y su 30 % es 19.999,998 → 20.000,00;
  # el importe exactamente igual al límite cabe entero (ADR 003 §1.2).
  definition result.investment_deduction_base equals $33,333.33
  definition result.loaned_or_guaranteed_deduction_base equals $33,333.33
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $20,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Tope_Mas_Un_Centimo:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Tope_Mas_Un_Centimo:
  definition result.innovative_technology_or_university_entity equals false
  # u + 0,01 del límite conjunto: 33.333,33 + 33.333,34 = 66.666,67 y su 30 % es 20.000,001 →
  # 20.000,00, que el «límite conjunto de 20.000 euros» no deja superar.
  definition result.investment_deduction_base equals $33,333.33
  definition result.loaned_or_guaranteed_deduction_base equals $33,333.34
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $20,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Tope_Muy_Superado:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Tope_Muy_Superado:
  definition result.innovative_technology_or_university_entity equals false
  # El límite conjunto mordiendo sin ambigüedad de redondeo: 30 % × 100.000,00 = 30.000,00 deja la
  # deducción en 20.000,00 y no en 30.000,00.
  definition result.investment_deduction_base equals $50,000.00
  definition result.loaned_or_guaranteed_deduction_base equals $50,000.00
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $20,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Prestamo_Negativo_Inversion_Positiva:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Prestamo_Negativo_Inversion_Positiva:
  definition result.innovative_technology_or_university_entity equals false
  # Un préstamo negativo fuera de contrato no resta de la inversión en acciones: la base del
  # préstamo se acota a 0,00 antes de sumarse (ADR 003 §4.1) y el 30 % de 10.000,00 son 3.000,00,
  # no el 30 % de (10.000,00 − 5.000,00) = 1.500,00.
  definition result.investment_deduction_base equals $10,000.00
  definition result.loaned_or_guaranteed_deduction_base equals -$5,000.00
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Ambas_Bases_Negativas:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Ambas_Bases_Negativas:
  definition result.innovative_technology_or_university_entity equals false
  # Las dos bases negativas: 30 % de (-1.000,00 − 2.000,00) daría -900,00; con las dos acotadas a
  # 0,00 el resultado es 0,00.
  definition result.investment_deduction_base equals -$1,000.00
  definition result.loaned_or_guaranteed_deduction_base equals -$2,000.00
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Innovadora_Prestamo_Negativo:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Innovadora_Prestamo_Negativo:
  definition result.innovative_technology_or_university_entity equals true
  # Art. 5.Diez.2: la inversión va al 45 % con tope de 35.000 (10.000,00 × 45 % = 4.500,00) y el
  # préstamo, al 30 % con el límite general, aporta 0,00 porque su base negativa se acota a $0.
  definition result.investment_deduction_base equals $10,000.00
  definition result.loaned_or_guaranteed_deduction_base equals -$5,000.00
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $4,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Financiacion_Innovadora_Ambas_Bases_Negativas:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyFinancingDeduction
scope Test_Oracle_Galicia_W2GA07_Financiacion_Innovadora_Ambas_Bases_Negativas:
  definition result.innovative_technology_or_university_entity equals true
  # Los dos sumandos de la rama del número 2 se acotan por separado: 0,00 + 0,00 = 0,00.
  definition result.investment_deduction_base equals -$1,000.00
  definition result.loaned_or_guaranteed_deduction_base equals -$2,000.00
  definition result.participation_and_entity_requirements_met equals true
  assertion result.new_company_financing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Negativa_Innovadora:
  output result scope Galicia_new_company_deductions.GaliciaNewCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA07_Inversion_Base_Negativa_Innovadora:
  # La rama del número 2 (45 % con tope de 9.000) también se acota por abajo: 0,45 × (-1.000,00) =
  # -450,00, que el suelo devuelve a 0,00.
  definition result.investment_deduction_base equals -$1,000.00
  definition result.participation_and_entity_requirements_met equals true
  definition result.innovative_technology_or_university_entity equals true
  assertion result.new_company_investment_deduction = $0.00
```
