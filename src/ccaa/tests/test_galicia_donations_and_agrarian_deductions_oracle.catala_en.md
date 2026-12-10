> Using Galicia_donations_and_agrarian_deductions

# Tests (Oracle) — W2-GA-09 Deducción por donaciones para investigación e innovación y por inversión en empresas agrarias

Oracle ciego: todos los valores esperados de este fichero están deducidos a mano del texto fijado de
la Comunidad Autónoma de Galicia (`sources/ccaa/2026/galicia/BOE-A-2011-18161.md`, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), sin ejecutar el módulo. No se ha leído el código del
Coder ni sus tests. La spec que se prueba es la `catala-metadata` congelada por el Planner (huella
`1d9c72f9f73ca148f292fbf8ef2a95ac8fe170d972af20eae2199d7300803b0c`).

## Cuentas de partida

Texto de los artículos (cita literal):

- Art. 5.Doce.1: «Los contribuyentes podrán deducir de la cuota íntegra autonómica del impuesto el
  25 %, hasta el límite del 10 % de dicha cuota, de los donativos monetarios que hagan a favor de
  centros de investigación adscritos a universidades gallegas y de los promovidos o participados por
  la Comunidad Autónoma de Galicia que tengan por objeto el fomento de la investigación científica y
  el desarrollo y la innovación tecnológicos, así como de los realizados a favor de entidades sin
  ánimo de lucro acogidas a la Ley 49/2002 […]».
- Art. 5.Doce.2: «La deducción queda condicionada a la justificación documental adecuada y suficiente
  de los presupuestos de hecho y de los requisitos que determinan su aplicabilidad. En particular,
  las entidades beneficiarias de estos donativos deben enviar a la Agencia Tributaria de Galicia,
  dentro de los primeros veinte días de cada año, una relación de las personas físicas que efectuaron
  donativos durante el año anterior, con indicación de las cantidades donadas por cada una de estas
  personas».
- Art. 5.Quince.1: «Los contribuyentes podrán deducir en la cuota íntegra autonómica, y con un límite
  conjunto de 20.000 euros, el 20 % de las cantidades o, en caso de aportaciones no dinerarias, del
  valor de los bienes que destinen en el ejercicio a las siguientes inversiones: a) Adquisición de
  capital social a consecuencia de acuerdos de constitución de sociedades o de ampliación de capital,
  así como cualquier aportación a reservas en: 1.º Sociedades de fomento forestal reguladas en la Ley
  7/2012 […] y otro tipo de sociedades de gestión conjunta. 2.º Entidades agrarias, cooperativas
  agrarias o de explotación comunitaria de la tierra que tengan por objeto exclusivo actividades
  agrarias. 3.º Entidades que tengan por objeto la movilización o recuperación de las tierras agrarias
  de Galicia […] b) Préstamos realizados a favor de las mismas entidades citadas en la letra a)
  anterior, así como garantías que el contribuyente constituya personalmente a favor de estas
  entidades. c) Aportaciones que los socios capitalistas realicen a cuentas en participación
  constituidas para el desarrollo de actividades agrarias […]».
- Art. 5.Quince.2: «Para tener derecho a estas deducciones deberán cumplirse los siguientes
  requisitos: a) Las operaciones […] deben formalizarse en escritura pública […]. b) Las inversiones
  realizadas deben mantenerse en el patrimonio del contribuyente durante un período mínimo de cinco
  años, computado a partir del día siguiente a la fecha en que se formalice la operación en escritura
  pública. En caso de operaciones de financiación, el plazo de vencimiento deberá ser superior o igual
  a cinco años, sin que se pueda amortizar una cantidad superior al 20 % anual del importe de la
  principal. Durante ese mismo plazo de cinco años deben mantenerse las garantías constituidas.
  c) El contribuyente puede formar parte del consejo de administración de la sociedad en que
  materializó la inversión, pero en ningún caso puede llevar a cabo funciones ejecutivas ni de
  dirección durante un plazo de diez años, ni puede mantener una relación laboral con la entidad
  objeto de la inversión durante ese mismo plazo, excepto en el caso de sociedades laborales o
  sociedades cooperativas».
- Art. 5.Quince, último párrafo: «Esta deducción es incompatible con las recogidas en los números
  nueve, diez y once de este artículo».

Contraste con el Manual práctico de Renta 2025 de la AEAT (deducciones autonómicas de Galicia):

- «Por donaciones con finalidad en investigación y desarrollo científico e innovación tecnológica»: la
  AEAT describe la deducción como el 25 por 100 de los donativos monetarios «hasta el límite del
  10 por 100 de la cuota íntegra autonómica», sin ningún otro tope ni prorrateo. No hay, por tanto,
  un límite adicional que este fichero deba probar por encima de los dos del texto.
- «Por inversión en empresas que desarrollen actividades agrarias»: «El límite máximo conjunto de la
  deducción es de 20.000 euros, con independencia del número de miembros de la unidad familiar que
  satisfagan los importes que dan derecho a ella». Confirma dos cosas que se prueban aquí: el tope
  acota **la deducción** y no la base, y no se prorratea entre los miembros de la unidad familiar
  (a diferencia del art. 5.Dos.3 o del art. 5.Tres.3 de la misma ley, que sí lo prorratean).

### Art. 5.Doce: el 25 % es un tipo y el 10 % es un tope sobre la deducción

El número 1 tiene dos magnitudes y no tres: `0,25 × donativos`, acotado por `0,10 × cuota íntegra
autonómica`. Las dos se calculan en `decimal` y se convierten a `money` una sola vez cada una —el
límite del 10 % es él mismo un importe legal, que la spec congelada publica como `internal
donation_limit`— y después se aplica `Money.min` sobre los dos importes ya redondeados (ADR 003 §3.c
y §3.d.1). El tope **no** se aplica sobre el 25 %: un caso lo distingue expresamente, porque aplicar
el 25 % al límite (0,25 × 0,10 × cuota = 2,5 % de la cuota) es la lectura equivocada más probable de
esta redacción.

«Dicha cuota» es la cuota íntegra autonómica completa del art. 73 LIRPF (general más ahorro), la que
publica `GaliciaGrossTax` y que el backlog de este ticket declara en `consumes`. No es la cuota de
una sola base ni la cuota líquida: el art. 5 encabeza todas sus deducciones como deducciones «en la
cuota íntegra autonómica».

Frontera del tope: `0,25 × B = 0,10 × Q` ⟺ `B = 0,4 × Q`. Con una cuota de 100.000,00 la donación que
iguala el tope es 40.000,00 y las dos ramas dan 10.000,00.

Granularidad de las dos ramas (importa para saber qué céntimo es la frontera):

- El 25 % de una base en céntimos avanza de 0,25 en 0,25 céntimos, de modo que hay **empates
  exactos** en el tercer decimal cada cuatro céntimos de base: `$0.02` → 0,005 → `$0.01` y `$0.10` →
  0,025 → `$0.03`, con la mitad alejándose de cero.
- El 10 % de la cuota avanza de céntimo en céntimo cada 10 céntimos de cuota, así que la frontera del
  tope se mueve en pasos de `$0.10` de cuota y no en pasos de `$0.01`: `$19,999.99` de cuota ya da un
  límite de `$2,000.00` porque 1.999,999 redondea hacia arriba.

### Art. 5.Quince: un solo 20 % con un solo tope conjunto

El número 1 enumera tres destinos —capital social y aportaciones a reservas (letra a), préstamos y
garantías (letra b) y cuentas en participación (letra c)— bajo «un límite conjunto de 20.000 euros».
El scope recibe una sola `investment_deduction_base`, así que la magnitud legal es
`0,20 × base` con un único tope de 20.000,00 y un único redondeo; el llamador agrega las tres letras
antes de entrar. Se prueba con una base de 120.000,00 que representa 60.000,00 de capital, 40.000,00
de préstamo y 20.000,00 de cuentas en participación: los tres conceptos comparten el tope y la
deducción se queda en 20.000,00, no en tres topes de 20.000,00.

En las aportaciones no dinerarias la base es «el valor de los bienes» ya determinado por el llamador;
el tipo y el tope son los mismos, así que se prueba con una valoración con céntimos.

Frontera del tope en la base: `0,20 × B = 20.000,00` ⟺ `B = 100.000,00`. El 20 % de una base en
céntimos avanza de 0,2 en 0,2 céntimos, de modo que en esta rama **no hay empates exactos** en el
tercer decimal (el tercer decimal del producto solo puede ser 0, 2, 4, 6 u 8) y la frontera se alcanza
en pasos de 5 céntimos de base: `$99,999.93` → 19.999,986 → `$19,999.99`; `$99,999.98` → 19.999,996 →
`$20,000.00`; `$100,000.03` → 20.000,006 → `$20,000.01`, que es el primer céntimo de deducción que el
tope recorta.

### El requisito del art. 5.Quince.2 es una sola condición del llamador

Las letras a) a c) del número 2 (escritura pública, mantenimiento de cinco años con sus plazos de
vencimiento y amortización, y ausencia de funciones ejecutivas, de dirección y de relación laboral
durante diez años) son hechos acreditados que la spec congelada agrupa en un único
`requirements_met` (ADR 003 §4.2). Se prueban los dos lados del booleano, con y sin importe, también
con base negativa y con base de 50.000,00 (que daría 10.000,00 si los requisitos se cumplieran).

Aviso de redacción: el «20 % anual» de la letra b) del número 2 es el tope de amortización de las
operaciones de financiación, no un segundo tipo de deducción. Coincide numéricamente con el 20 % del
número 1 y no debe confundirse con él; como el llamador lo acredita, aquí no se prueba, pero un caso
con base de 10.000,00 y otro con 30.000,00 dejan claro que el tipo del número 1 se aplica una sola
vez sobre la base agregada.

### Cálculo a mano: art. 5.Doce (`GaliciaResearchDonationsDeduction`)

`0,25 × B` se calcula en `decimal` y se convierte a `money` una sola vez; `0,10 × Q` igual; después
`Money.min`. «no llega» = la rama del 25 % es la menor; «muerde» = la menor es el límite del 10 %.

| Caso | Donativos B | Cuota Q | 25 % de B | 10 % de Q | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Base cero | $0.00 | $100,000.00 | 0,00 | 10.000,00 | $0.00 |
| Base cero y cuota cero | $0.00 | $0.00 | 0,00 | 0,00 | $0.00 |
| Cuota cero con donativo | $1,000.00 | $0.00 | 250,00 | 0,00 | $0.00 |
| Donativo negativo | -$1,000.00 | $100,000.00 | -250,00 | 10.000,00 | -$250.00 |
| Donativo pequeño | $1,000.00 | $50,000.00 | 250,00 | 5.000,00 | $250.00 |
| Empate de redondeo al alza | $0.02 | $100,000.00 | 0,005 → 0,01 | 10.000,00 | $0.01 |
| Empate de redondeo a la baja | $0.01 | $100,000.00 | 0,0025 → 0,00 | 10.000,00 | $0.00 |
| Empate de redondeo, mitad exacta | $0.10 | $100,000.00 | 0,025 → 0,03 | 10.000,00 | $0.03 |
| Donativo con céntimos | $12,345.67 | $100,000.00 | 3.086,4175 → 3.086,42 | 10.000,00 | $3,086.42 |
| Tope exacto | $40,000.00 | $100,000.00 | 10.000,00 | 10.000,00 | $10,000.00 |
| Tope − 0,01 | $39,999.96 | $100,000.00 | 9.999,99 | 10.000,00 | $9,999.99 |
| Tope + 0,01, aún sin morder | $40,000.01 | $100,000.00 | 10.000,0025 → 10.000,00 | 10.000,00 | $10,000.00 |
| Tope + 0,01, primer céntimo que muerde | $40,000.04 | $100,000.00 | 10.000,01 | 10.000,00 | $10,000.00 |
| Tope sobre la deducción, no sobre el 25 % | $41,000.00 | $100,000.00 | 10.250,00 | 10.000,00 | $10,000.00 |
| Tope por la cuota: límite − 0,01 | $8,000.00 | $19,999.90 | 2.000,00 | 1.999,99 | $1,999.99 |
| Tope por la cuota: exacto | $8,000.00 | $20,000.00 | 2.000,00 | 2.000,00 | $2,000.00 |
| Tope por la cuota: cuota − 0,01, límite ya redondeado | $8,000.00 | $19,999.99 | 2.000,00 | 1.999,999 → 2.000,00 | $2,000.00 |
| Tope por la cuota: límite + 0,01 | $8,000.00 | $20,000.10 | 2.000,00 | 2.000,01 | $2,000.00 |
| Tope muy superado | $400,000.00 | $100,000.00 | 100.000,00 | 10.000,00 | $10,000.00 |
| Cuota irrisoria | $1,000.00 | $900.00 | 250,00 | 90,00 | $90.00 |
| Donativo por debajo, cuota holgada | $1,000.00 | $3,000.00 | 250,00 | 300,00 | $250.00 |

### Cálculo a mano: art. 5.Quince (`GaliciaAgrarianCompanyInvestmentDeduction`)

`0,20 × B` en `decimal`, una sola conversión a `money`, y el tope de 20.000,00 encima. Con
`requirements_met` en `false` no hay deducción aunque el producto dé 10.000,00.

| Caso | Base B | Requisitos | 20 % de B | Tope 20.000 | Esperado |
| :--- | ---: | :---: | ---: | :---: | ---: |
| Base cero, requisitos cumplidos | $0.00 | sí | 0,00 | no llega | $0.00 |
| Base cero, sin requisitos | $0.00 | no | 0,00 | — | $0.00 |
| Base negativa, requisitos cumplidos | -$1,000.00 | sí | -200,00 | no llega | -$200.00 |
| Base negativa, sin requisitos | -$1,000.00 | no | -200,00 | — | $0.00 |
| Base alta sin requisitos | $50,000.00 | no | 10.000,00 | — | $0.00 |
| Inversión sencilla | $10,000.00 | sí | 2.000,00 | no llega | $2,000.00 |
| Aportación no dineraria valorada | $12,345.67 | sí | 2.469,134 → 2.469,13 | no llega | $2,469.13 |
| Redondeo al alza | $0.03 | sí | 0,006 → 0,01 | no llega | $0.01 |
| Redondeo a la baja | $0.02 | sí | 0,004 → 0,00 | no llega | $0.00 |
| Base de un céntimo | $0.01 | sí | 0,002 → 0,00 | no llega | $0.00 |
| Tres letras del número 1 con tope común | $120,000.00 | sí | 24.000,00 | muerde | $20,000.00 |
| Préstamo o garantía sola | $30,000.00 | sí | 6.000,00 | no llega | $6,000.00 |
| Tope − 0,01 | $99,999.93 | sí | 19.999,986 → 19.999,99 | no llega | $19,999.99 |
| Tope exacto antes de morder | $99,999.98 | sí | 19.999,996 → 20.000,00 | igual | $20,000.00 |
| Tope alcanzado con base redonda | $100,000.00 | sí | 20.000,00 | igual | $20,000.00 |
| Tope + 0,01: primer céntimo que muerde | $100,000.03 | sí | 20.000,006 → 20.000,01 | muerde | $20,000.00 |
| Tope muy superado | $250,000.00 | sí | 50.000,00 | muerde | $20,000.00 |

### Clases de entrada

El ticket declara una sola clase, `zero_divisor`, con `zero_divisor_fields` vacío. La evidencia son
las dos bases a `$0.00` —`donation_deduction_base` e `investment_deduction_base`, que son los nombres
con «base» que `check_boundaries.py` reconoce como divisores a blindar— en los dos scopes, con y sin
el booleano de requisitos, más una cuota íntegra a `$0.00`. Ninguno de los dos scopes divide, así que
la clase se cubre por equivalencia: el cero como base y como divisor hipotético.

Se añade además un importe negativo literal en los dos scopes (`-$1,000.00`) como valor fuera de
contrato, y una cuota íntegra irrisoria ($900.00) que deja el tope del 10 % en 90,00. Las clases
`empty_and_singleton_list` y `boundary_dates` no son representables contra esta `catala-metadata`: no
hay listas ni fechas entre las entradas de los dos scopes; `negative_money` no es clase declarada del
ticket y se cubre, no obstante, por equivalencia.

### Cadena de excepciones

No hay ninguna: ni el art. 5.Doce ni el art. 5.Quince encadenan `label` y `exception` dentro de su
propio número, y la `catala-metadata` congelada no declara ningún `label`. La única incompatibilidad
del ticket es la del último párrafo del art. 5.Quince («Esta deducción es incompatible con las
recogidas en los números nueve, diez y once de este artículo»), que es **entre números** y no dentro
del scope: la spec congelada lo resuelve dejando que el scope calcule su importe y «el llamador
decide cuál aplica», que es lo mismo que hace el art. 5.Diez con los números 9 y 11 (ADR 004 §2). Por
eso ningún caso de este fichero espera `Conflict`, y el único corte interno que se prueba es el del
booleano `requirements_met`, que no es una excepción sino un requisito de la norma.

### Tramos de escala

Este ticket no toca ninguna escala autonómica: el art. 5.Doce y el art. 5.Quince son deducciones
sobre la cuota íntegra autonómica y no declaran tipos por tramos. La comprobación de «el límite
pertenece al tramo inferior» (ADR 003 §1.2) y la coherencia de la columna «cuota íntegra» del cuadro
del BOE corresponden al ticket de la escala (W2-GA-01) y no se duplican aquí; en este fichero la regla
§1.2 se aplica donde sí hay frontera: el importe exactamente igual a cada tope pertenece al lado sin
recorte ($10,000.00 de 25 % frente a $10,000.00 de límite y $20,000.00 de 20 % frente a $20,000.00 de
tope), porque el texto dice «hasta el límite del 10 %» y «con un límite conjunto de 20.000 euros», y
no «inferior a».

## GaliciaResearchDonationsDeduction — art. 5.Doce

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Base_Cero:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Base_Cero:
  # Clase `zero_divisor`: la base de donativos a $0.00 es el divisor que el módulo blindaría si
  # repartiera la base. El 25 % de 0 es 0 y el tope del 10 % (10.000,00) no llega a morder. 0,00.
  definition result.donation_deduction_base equals $0.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Base_Cero_Cuota_Cero:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Base_Cero_Cuota_Cero:
  # Los dos ceros: 0,25 × 0,00 = 0,00 y 0,10 × 0,00 = 0,00. Sin donativo no hay «donativos
  # monetarios» que deducir. 0,00.
  definition result.donation_deduction_base equals $0.00
  definition result.regional_gross_tax equals $0.00
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Cuota_Cero:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Cuota_Cero:
  # «hasta el límite del 10 % de dicha cuota» con la cuota a cero: el límite es 0,00 y el 25 % de
  # 1.000,00 (250,00) queda íntegramente recortado. 0,00.
  definition result.donation_deduction_base equals $1,000.00
  definition result.regional_gross_tax equals $0.00
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Base_Negativa:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Base_Negativa:
  # Importe fuera de contrato: la ley no regula «donativos monetarios» negativos. El 25 % daría
  # -250,00, pero ADR 003 §4.1 (regla de las deducciones) fija que el importe de una deducción en
  # cuota nunca es negativo y se acota en $0.00. Recálculo de auditoría (2026-12-11).
  definition result.donation_deduction_base equals -$1,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Donativo_Sencillo:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Donativo_Sencillo:
  # Caso corriente: 0,25 × 1.000,00 = 250,00 frente a un límite de 0,10 × 50.000,00 = 5.000,00.
  # La rama menor es la del 25 %. $250.00.
  definition result.donation_deduction_base equals $1,000.00
  definition result.regional_gross_tax equals $50,000.00
  assertion result.research_donations_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Donativo_Pequeno_Cuota_Holgada:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Donativo_Pequeno_Cuota_Holgada:
  # El tope no muerde por muy pequeña que sea la donación: 250,00 frente a 300,00. $250.00.
  definition result.donation_deduction_base equals $1,000.00
  definition result.regional_gross_tax equals $3,000.00
  assertion result.research_donations_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Cuota_Irrisoria:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Cuota_Irrisoria:
  # El tope del 10 % mordiendo sin ambigüedad: 0,10 × 900,00 = 90,00 recorta los 250,00 del 25 %.
  # $90.00.
  definition result.donation_deduction_base equals $1,000.00
  definition result.regional_gross_tax equals $900.00
  assertion result.research_donations_deduction = $90.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Redondeo_Empate_Al_Alza:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Redondeo_Empate_Al_Alza:
  # Empate exacto del 25 %: 0,25 × 0,02 = 0,005 y la mitad se aleja de cero → 0,01. El límite
  # (10.000,00) no interviene. $0.01.
  definition result.donation_deduction_base equals $0.02
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Redondeo_Empate_A_La_Baja:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Redondeo_Empate_A_La_Baja:
  # 0,25 × 0,01 = 0,0025: el tercer decimal es 2 y el redondeo al céntimo lo lleva a 0,00. Un
  # donativo de un céntimo no genera deducción. $0.00.
  definition result.donation_deduction_base equals $0.01
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Redondeo_Mitad_Exacta:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Redondeo_Mitad_Exacta:
  # Segundo empate exacto del 25 %: 0,25 × 0,10 = 0,025 → 0,03 (mitad alejándose de cero, ADR 003
  # §3). Si se truncara saldría 0,02. $0.03.
  definition result.donation_deduction_base equals $0.10
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Donativo_Con_Centimos:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Donativo_Con_Centimos:
  # Un solo redondeo sobre el producto: 0,25 × 12.345,67 = 3.086,4175 → 3.086,42. El límite
  # (10.000,00) no muerde. $3,086.42.
  definition result.donation_deduction_base equals $12,345.67
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $3,086.42
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Menos_Un_Centimo:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Menos_Un_Centimo:
  # u − 0,01 del tope: 0,25 × 39.999,96 = 9.999,99 frente a un límite de 10.000,00; muerde el 25 %.
  # $9,999.99.
  definition result.donation_deduction_base equals $39,999.96
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $9,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Exacto:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Exacto:
  # u del tope: 0,25 × 40.000,00 = 10.000,00 y 0,10 × 100.000,00 = 10.000,00. El importe igual al
  # límite cabe entero («hasta el límite del 10 %», ADR 003 §1.2). $10,000.00.
  definition result.donation_deduction_base equals $40,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Mas_Un_Centimo_Sin_Morder:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Mas_Un_Centimo_Sin_Morder:
  # u + 0,01 en la base todavía no muerde: 0,25 × 40.000,01 = 10.000,0025 → 10.000,00, exactamente
  # el límite. La frontera no está en el céntimo de base, porque el 25 % avanza de 0,25 en 0,25
  # céntimos. $10,000.00.
  definition result.donation_deduction_base equals $40,000.01
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Primer_Centimo_Que_Muerde:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Primer_Centimo_Que_Muerde:
  # Primer céntimo de deducción por encima del límite: 0,25 × 40.000,04 = 10.000,01 > 10.000,00, y
  # el tope lo recorta a 10.000,00. $10,000.00.
  definition result.donation_deduction_base equals $40,000.04
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Sobre_La_Deduccion:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Sobre_La_Deduccion:
  # El tope acota la deducción, no el tipo: 0,25 × 41.000,00 = 10.250,00 y el límite lo deja en
  # 10.000,00. La lectura equivocada (aplicar el 25 % al límite del 10 %: 0,25 × 10.000,00 =
  # 2.500,00) daría la mitad de la cuota autonómica como tope y no la décima parte. $10,000.00.
  definition result.donation_deduction_base equals $41,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Muy_Superado:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Muy_Superado:
  # 0,25 × 400.000,00 = 100.000,00 frente a un límite de 10.000,00: el tope muerde sin ambigüedad
  # de redondeo. $10,000.00.
  definition result.donation_deduction_base equals $400,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Por_La_Cuota_Menos_Un_Centimo:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Por_La_Cuota_Menos_Un_Centimo:
  # Frontera por el lado de la cuota: 0,10 × 19.999,90 = 1.999,99 muerde los 2.000,00 del 25 % de
  # 8.000,00. La frontera se mueve en pasos de $0.10 de cuota porque el 10 % de una cuota en
  # céntimos avanza de 0,1 en 0,1 céntimos. $1,999.99.
  definition result.donation_deduction_base equals $8,000.00
  definition result.regional_gross_tax equals $19,999.90
  assertion result.research_donations_deduction = $1,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Por_La_Cuota_Exacto:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Por_La_Cuota_Exacto:
  # u por el lado de la cuota: 0,10 × 20.000,00 = 2.000,00 = 0,25 × 8.000,00. Igualdad exacta de
  # las dos ramas, que cabe entera. $2,000.00.
  definition result.donation_deduction_base equals $8,000.00
  definition result.regional_gross_tax equals $20,000.00
  assertion result.research_donations_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Por_La_Cuota_Cuota_Menos_Un_Centimo:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Por_La_Cuota_Cuota_Menos_Un_Centimo:
  # Una cuota de 19.999,99 —un céntimo por debajo de 20.000,00— ya da el límite íntegro de
  # 2.000,00, porque 0,10 × 19.999,99 = 1.999,999 redondea hacia arriba y el límite es él mismo un
  # importe redondeado a céntimos (ADR 003 §3.c.2). $2,000.00.
  definition result.donation_deduction_base equals $8,000.00
  definition result.regional_gross_tax equals $19,999.99
  assertion result.research_donations_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Por_La_Cuota_Mas_Un_Centimo:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_Oracle_Galicia_W2GA09_Donaciones_Tope_Por_La_Cuota_Mas_Un_Centimo:
  # u + 0,01 del límite por el lado de la cuota: 0,10 × 20.000,10 = 2.000,01, que deja de morder
  # porque el 25 % de 8.000,00 son 2.000,00. $2,000.00.
  definition result.donation_deduction_base equals $8,000.00
  definition result.regional_gross_tax equals $20,000.10
  assertion result.research_donations_deduction = $2,000.00
```

## GaliciaAgrarianCompanyInvestmentDeduction — art. 5.Quince

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Base_Cero:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Base_Cero:
  # Clase `zero_divisor`: base a $0.00 con los requisitos del art. 5.Quince.2 cumplidos. 0,20 × 0
  # es 0,00 y no hay derecho a nada. $0.00.
  definition result.investment_deduction_base equals $0.00
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Base_Cero_Sin_Requisitos:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Base_Cero_Sin_Requisitos:
  # Base cero y requisitos incumplidos: 0,00 por los dos lados. $0.00.
  definition result.investment_deduction_base equals $0.00
  definition result.requirements_met equals false
  assertion result.agrarian_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Base_Negativa:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Base_Negativa:
  # Valor fuera de contrato: 0,20 × (-1.000,00) = -200,00, que ADR 003 §4.1 acota en $0.00 porque
  # una deducción en cuota es una minoración y su importe nunca es negativo. El tope de 20.000,00 no
  # muerde. Recálculo de auditoría (2026-12-11).
  definition result.investment_deduction_base equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Base_Negativa_Sin_Requisitos:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Base_Negativa_Sin_Requisitos:
  # «Para tener derecho a estas deducciones deberán cumplirse los siguientes requisitos»: sin las
  # letras a) a c) no hay deducción ni sobre una base negativa. $0.00.
  definition result.investment_deduction_base equals -$1,000.00
  definition result.requirements_met equals false
  assertion result.agrarian_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Sin_Requisitos:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Sin_Requisitos:
  # Cualquiera de las letras a) a c) incumplida —sin escritura pública, sin mantener cinco años o
  # con funciones ejecutivas— deja la deducción a 0,00 aunque el 20 % dé 10.000,00. $0.00.
  definition result.investment_deduction_base equals $50,000.00
  definition result.requirements_met equals false
  assertion result.agrarian_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Inversion_Sencilla:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Inversion_Sencilla:
  # Caso corriente del art. 5.Quince.1.a).1.º: 0,20 × 10.000,00 = 2.000,00, muy por debajo del
  # tope. $2,000.00.
  definition result.investment_deduction_base equals $10,000.00
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Prestamo_o_Garantia:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Prestamo_o_Garantia:
  # Letra b) del número 1 (préstamos y garantías) con el mismo tipo: 0,20 × 30.000,00 = 6.000,00.
  # La base la aporta el llamador ya valorada. $6,000.00.
  definition result.investment_deduction_base equals $30,000.00
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Aportacion_No_Dineraria:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Aportacion_No_Dineraria:
  # «o, en caso de aportaciones no dinerarias, del valor de los bienes»: la base es la valoración
  # de los bienes y el tipo sigue siendo el 20 %. 0,20 × 12.345,67 = 2.469,134 → 2.469,13, un solo
  # redondeo. $2,469.13.
  definition result.investment_deduction_base equals $12,345.67
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $2,469.13
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Redondeo_Al_Alza:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Redondeo_Al_Alza:
  # 0,20 × 0,03 = 0,006 → 0,01. Con el 20 % no hay empates exactos en el tercer decimal (solo
  # puede ser 0, 2, 4, 6 u 8), de modo que este es el borde de subida del céntimo. $0.01.
  definition result.investment_deduction_base equals $0.03
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Redondeo_A_La_Baja:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Redondeo_A_La_Baja:
  # 0,20 × 0,02 = 0,004 → 0,00: dos céntimos de inversión no generan deducción. $0.00.
  definition result.investment_deduction_base equals $0.02
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Base_De_Un_Centimo:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Base_De_Un_Centimo:
  # El mínimo representable: 0,20 × 0,01 = 0,002 → 0,00. $0.00.
  definition result.investment_deduction_base equals $0.01
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Tope_Comun_De_Las_Tres_Letras:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Tope_Comun_De_Las_Tres_Letras:
  # «con un límite conjunto de 20.000 euros»: una base de 120.000,00 que agrega 60.000,00 de
  # capital (letra a), 40.000,00 de préstamo (letra b) y 20.000,00 de cuentas en participación
  # (letra c) da 0,20 × 120.000,00 = 24.000,00 y se queda en 20.000,00, no en 20.000,00 por
  # concepto. $20,000.00.
  definition result.investment_deduction_base equals $120,000.00
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $20,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Tope_Menos_Un_Centimo:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Tope_Menos_Un_Centimo:
  # u − 0,01 del tope: 0,20 × 99.999,93 = 19.999,986 → 19.999,99, un céntimo por debajo del
  # límite. La frontera se mueve en pasos de 5 céntimos de base. $19,999.99.
  definition result.investment_deduction_base equals $99,999.93
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $19,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Tope_Exacto_Antes_De_Morder:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Tope_Exacto_Antes_De_Morder:
  # La base más alta cuyo 20 % ya redondea al límite sin que el tope muerda: 0,20 × 99.999,98 =
  # 19.999,996 → 20.000,00. $20,000.00.
  definition result.investment_deduction_base equals $99,999.98
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $20,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Tope_Exacto:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Tope_Exacto:
  # u del tope con la base redonda: 0,20 × 100.000,00 = 20.000,00. El importe exactamente igual al
  # «límite conjunto de 20.000 euros» cabe entero (ADR 003 §1.2). $20,000.00.
  definition result.investment_deduction_base equals $100,000.00
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $20,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Tope_Primer_Centimo_Que_Muerde:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Tope_Primer_Centimo_Que_Muerde:
  # u + 0,01 de la deducción: 0,20 × 100.000,03 = 20.000,006 → 20.000,01, el primer céntimo que el
  # tope recorta (con 100.000,01 y 100.000,02 el producto todavía redondea a 20.000,00 y no muerde).
  # La deducción se queda en el límite: $20,000.00.
  definition result.investment_deduction_base equals $100,000.03
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $20,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA09_Agrarias_Tope_Muy_Superado:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_Oracle_Galicia_W2GA09_Agrarias_Tope_Muy_Superado:
  # El tope mordiendo sin ambigüedad de redondeo: 0,20 × 250.000,00 = 50.000,00 deja la deducción
  # en 20.000,00. $20,000.00.
  definition result.investment_deduction_base equals $250,000.00
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $20,000.00
```
