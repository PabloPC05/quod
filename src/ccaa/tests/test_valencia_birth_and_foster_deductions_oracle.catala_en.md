> Using Valencia_birth_and_foster_deductions

# Tests (Oracle) — W2-CV-04 Deducciones por nacimiento, adopción, acogimiento y delegación de guarda (art. 4.Uno.a)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído ni ejecutado el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que la implementación (o la especificación congelada) no reproduce el BOE, y se escala con el cierre
JSON del ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letra a)** (líneas 270-298),
con los apartados **Cuatro** (línea 812) y **Cinco** (línea 816) como preceptos de la minoración por
renta. La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/comunitat_valenciana.json`, con huella
`e0804731bcd070e143f397b44e896531f87a2cee1b325e9bbe272932dcebc77f`.

## 0. Texto de partida (cita literal)

**4.Uno.a), encabezamiento:** «Por nacimiento, adopción, delegación de guarda con fines de adopción o
acogimiento familiar, las siguientes deducciones:».

**4.Uno.a).1:** «Por nacimiento o adopción durante el período impositivo por cada hijo o hija nacido o
adoptado, siempre que el mismo cumpla, a su vez, los demás requisitos que den derecho a la aplicación
del correspondiente mínimo por descendientes establecido por la normativa estatal reguladora del
impuesto, y que la suma de la base liquidable general y de la base liquidable del ahorro del
contribuyente no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de
este artículo: a. 600 euros si se trata del primero. b. 750 euros si se trata del segundo. c. 900
euros si se trata del tercero y sucesivos. Esta deducción podrá ser aplicada también en los dos
ejercicios posteriores al del nacimiento o adopción.»

**4.Uno.a).2:** «Por acogimiento familiar en cualquiera de sus modalidades, así como por la delegación
de guarda con fines de adopción, previstas en los artículos 127 y 149 de la Ley 26/2018, de 21 de
diciembre, de derechos y garantías de la infancia y la adolescencia, cuando tal situación comprenda la
totalidad del periodo impositivo, las siguientes cantidades: a. 600 euros si se trata del primer niño,
niña o adolescente en régimen de acogimiento familiar o delegación de guarda con fines de adopción.
b. 750 euros si se trata del segundo. c. 900 euros si se trata del tercero o sucesivos.

En el supuesto de que la duración del acogimiento o delegación sea inferior a la duración del período
impositivo, se prorrateará dicha cantidad en función del número de días de duración dentro del período
impositivo.

Para que puedan aplicarse los importes de las letras b) y c) anteriores será necesario que la primera y
sucesivas personas computadas hayan permanecido acogidas o guardadas por el contribuyente durante más
de ciento ochenta y tres días del período impositivo. En ningún caso, se computarán aquellas que hayan
sido adoptadas durante dicho período impositivo por el contribuyente, sin perjuicio de la aplicación de
la deducción establecida en el número 1 del artículo cuarto, apartado uno, letra a) de esta ley.

Para la aplicación de esta deducción se exige que la persona acogida o guardada cumpla, a su vez, los
demás requisitos que den derecho a la aplicación del correspondiente mínimo por descendientes
establecido por la normativa estatal reguladora del impuesto, y que la suma de la base liquidable
general y de la base liquidable del ahorro del contribuyente no sea superior a los límites establecidos
en el párrafo primero del apartado cuatro de este artículo.

Cuando más de un contribuyente declarante tenga derecho a la aplicación de las deducciones a las que se
refiere esta letra a), su importe respectivo se prorrateará entre ellos por partes iguales.

La aplicación de estas deducciones resultará compatible con la de las recogidas en las letras b), c) y
d) de este apartado uno.»

**4.Cuatro, párrafo primero** (el que invoca el 4.Uno.a): «la suma de la base liquidable general y de
la base liquidable del ahorro no podrá ser superior a los 30.000 euros, en tributación individual, o a
47.000 euros, en tributación conjunta». **4.Cinco.1**, primera parte: «los importes y límites de
deducción se aplicarán a los contribuyentes cuya suma de la base liquidable general y de la base
liquidable del ahorro sea inferior a 27.000 euros, en tributación individual, o inferior a 44.000 euros,
en tributación conjunta»; segunda parte: entre 27.000 y 30.000 euros (44.000 y 47.000 en conjunta) «los
importes y límites de deducción serán» el resultado de multiplicar «el importe o límite de deducción
por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente
resultante de dividir por 3.000 la diferencia entre la suma de la base liquidable general y del ahorro
del contribuyente y 27.000)».

## 1. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud del texto | Entrada del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| a).1, párrafos 1.º y 2.º | «600 euros si se trata del primero», «750 … segundo», «900 … tercero y sucesivos» | `child_position_among_qualifying_children` | ordinal del hijo entre los que dan derecho; 1 → 600, 2 → 750, 3 y más → 900 |
| a).1, último párrafo | «podrá ser aplicada también en los dos ejercicios posteriores» | `periods_since_birth_or_adoption` | 0 = período del nacimiento o adopción, 1 y 2 = los dos siguientes; 3 o más queda fuera |
| a).2, párrafo 1.º | «600 … primer niño, niña o adolescente», «750 … segundo», «900 … tercero o sucesivos» | `fostered_minors[].position_among_fostered_minors` | ordinal del menor acogido; mismo escalón que a).1 |
| a).2, párrafo 2.º | «se prorrateará dicha cantidad en función del número de días de duración dentro del período impositivo» | `fostered_minors[].days_in_period` y `period_days` | factor `días / días del período`, arrastrado en `decimal` |
| a).2, párrafo 3.º, 1.ª frase | «más de ciento ochenta y tres días» | `fostered_minors[].kept_more_than_183_days` | hecho del llamador: `días > 183` (183 exactos no cumplen, ADR 003 §1.1) |
| a).2, párrafo 3.º, 2.ª frase | «En ningún caso, se computarán aquellas que hayan sido adoptadas durante dicho período impositivo» | `fostered_minors[].adopted_within_period` | el menor adoptado en el período no computa: aporta $0 |
| a).2, párrafo 4.º y 4.Cuatro | «no sea superior a los límites establecidos en el párrafo primero del apartado cuatro» | `general_income_limit_met` | booleano ya resuelto por W2-CV-03 (`consumes` del backlog) |
| 4.Cinco.1 | «los importes y límites de deducción serán» el importe multiplicado por el porcentaje | `deduction_amount_coefficient` | multiplica el **importe** de las letras de cuantía fija (ADR 005 §12) |
| a), párrafo 5.º | «su importe respectivo se prorrateará entre ellos por partes iguales» | `taxpayers_sharing_deduction` | divide el importe; precondición `>= 1` |

Las dos deducciones son minoraciones de la cuota íntegra autonómica (art. 3 de la Ley 13/1997) y
ninguna puede ser negativa (ADR 003 §4.1, regla de las deducciones en cuota). La compatibilidad con las
letras b), c) y d) (último párrafo de la letra a) y «sin perjuicio de la aplicación de la deducción
establecida en el número 1») no es materia de este `scope`: aquí se calcula el importe de la letra a)
por separado.

## 2. Fórmulas que se contrastan, con el cálculo a la vista

Escritas como las describe el texto, sin mirar la implementación:

```
# ValenciaBirthOrAdoptionDeduction (a).1)
importe            = 900 si posición >= 3
                     750 si posición == 2
                     600 si posición == 1
resultado          = 0 si (no se cumple el límite de renta) o (períodos ∉ {0, 1, 2})
                     importe × coeficiente ÷ declarantes      ← un solo redondeo a céntimos

# ValenciaFosterCareDeduction (a).2)
importe_menor(k)   = 0 si el menor fue adoptado en el período
                     900 si posición_k >= 3 y los menores computados anteriores tienen > 183 días
                     750 si posición_k == 2 y el menor computado anterior tiene > 183 días
                     600 en los demás casos (incluido siempre el de posición 1)
importe_menor(k)  *= días_k ÷ días del período              (prorrateo del párrafo 2.º)
resultado          = 0 si no se cumple el límite de renta
                     (Σ_k importe_menor(k)) × coeficiente ÷ declarantes   ← un solo redondeo
```

Las tres decisiones que este fichero discrimina y que no son obvias:

1. **El coeficiente del 4.Cinco multiplica el importe, no el resultado ya redondeado**, y el reparto
   entre declarantes tampoco lo redondea antes (ADR 003 §3.d.1 y ADR 005 §12, que incluye la letra a)
   entre las deducciones de cuantía fija). Los casos que lo separan son
   `Birth_Sharing_Four_Single_Rounding` (62,49 frente a los 62,50 de la cadena con dos redondeos) y
   `Foster_Coefficient_Half_Single_Rounding` (369,86 frente a 369,87).
2. **El prorrateo por días se arrastra en `decimal` y no se redondea por menor**: en
   `Foster_Two_Minors_1350` y `Foster_Second_Minor_Prorated` la suma exacta se convierte a `money` una
   sola vez (ADR 003 §3.d.2 y `rounding_notes` del backlog).
3. **El tope de 183 días condiciona solo los importes de las letras b) y c)** y se juzga sobre los
   menores computados **anteriores** (nota del Planner y párrafo 3.º: «la primera y sucesivas personas
   computadas»). El primer menor acogido nunca lo necesita: `Foster_Singleton_Twenty_Days_32_88` le da
   600 prorrateado con 20 días. El caso que hace visible la lectura es
   `Foster_Second_Position_Gate_Judged_On_Earlier_Person`: el segundo menor lleva 100 días y el primero
   365, así que el 750 se aplica y se prorratea. **Queda como duda abierta del cierre JSON** porque el
   texto no dice qué importe procede cuando el menor anterior no llega a los 183 días, y por eso aquí
   no se escribe ningún caso de ese lado (ver §9).

## 3. Cuentas a mano

### 3.1 Escalón de la letra a).1 — un solo hijo, sin minoración

| Posición | Importe legal | `money` esperado |
| ---: | ---: | ---: |
| 1 | 600,00 | $600.00 |
| 2 | 750,00 | $750.00 |
| 3 | 900,00 | $900.00 |
| 4 | 900,00 | $900.00 |

La ventana temporal del último párrafo (umbrales «1 año» y «2 años» del backlog): períodos 0, 1 y 2
dan derecho; el 3 queda fuera.

| `periods_since_birth_or_adoption` | Lectura | Esperado |
| ---: | :--- | ---: |
| 0 | período del nacimiento o adopción | $600.00 |
| 1 | primer ejercicio posterior | $600.00 |
| 2 | segundo ejercicio posterior | $600.00 |
| 3 | tercero: fuera de la ventana | $0.00 |

### 3.2 Coeficiente del art. 4.Cinco.1 — de la base liquidable al coeficiente y al importe

El módulo recibe el coeficiente ya resuelto por W2-CV-03, pero el valor se deduce de la fórmula del
4.Cinco.1 para poder comprobarlo: `coeficiente = 1 − (base − 27.000) ÷ 3.000`, con el importe en euros.

| Base liquidable general + ahorro | Coeficiente exacto | Caso | Cuenta | Esperado |
| ---: | ---: | :--- | :--- | ---: |
| 27.000,00 | 1,0000 | `Birth_Period_Zero_First_Child` | 600 × 1 | $600.00 |
| 27.003,30 | 1 − 3,30/3.000 = 0,9989 | `Birth_Coefficient_Near_One` | 600 × 0,9989 = 599,34 | $599.34 |
| 27.750,00 | 1 − 750/3.000 = 0,7500 | `Birth_Coefficient_Three_Quarters` | 600 × 0,75 = 450,00 | $450.00 |
| 28.500,00 | 1 − 1.500/3.000 = 0,5000 | `Birth_Coefficient_Half_Third_Child` | 900 × 0,5 = 450,00 | $450.00 |
| 29.000,10 | 1 − 2.000,10/3.000 = 0,3333 | `Birth_Coefficient_Third_Half_Cent` | 750 × 0,3333 = 249,975 | $249.98 |
| 29.997,00 | 1 − 2.997/3.000 = 0,0010 | `Birth_Coefficient_One_Thousandth` | 600 × 0,001 = 0,60 | $0.60 |
| 30.000,00 | 1 − 3.000/3.000 = 0,0000 | `Birth_Coefficient_Zero_At_Thirty_Thousand` | 600 × 0 = 0 | $0.00 |
| 30.000,01 | límite del 4.Cuatro incumplido | `Birth_Income_Limit_Not_Met` | — | $0.00 |

La fila de 0,3333 es la mitad exacta de céntimo (249,975) y fija el redondeo del proyecto: `money`
redondea alejándose de cero (ADR 003 §3.e), así que 249,975 → 249,98 y no 249,97.

### 3.3 Prorrateo entre declarantes — a).1

| Caso | Importe × coeficiente | Declarantes | Cociente exacto | Un solo redondeo | Redondeo intermedio (prohibido) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Birth_Sharing_Two` | 600 × 1 = 600,00 | 2 | 300,00 | $300.00 | $300.00 |
| `Birth_Sharing_Seven` | 600 × 1 = 600,00 | 7 | 85,714285… | $85.71 | $85.71 |
| `Birth_Sharing_Four_Single_Rounding` | 750 × 0,3333 = 249,975 | 4 | 62,49375 | **$62.49** | **$62.50** |
| `Birth_Sharing_Zero_No_Prorate` | 900 × 1 = 900,00 | 0 | 900,00 (convención) | $900.00 | $900.00 |

`Birth_Sharing_Four_Single_Rounding` es el caso que separa las dos cadenas: redondear primero el
producto (249,98) y dividir después da 62,495 → 62,50; el cociente exacto 62,49375 → **62,49**.

### 3.4 Prorrateo por días — a).2, con el período de 365 días

| Menor | Días | Importe legal | Producto | Cociente exacto | `money` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| posición 1 | 0 | 600 | 0 | 0 | $0.00 |
| posición 1 | 1 | 600 | 600 | 1,643835616… | $1.64 |
| posición 1 | 20 | 600 | 12.000 | 32,8767123… | $32.88 |
| posición 1 | 182 | 600 | 109.200 | 299,1780821… | $299.18 |
| posición 1 | 183 | 600 | 109.800 | 300,8219178… | $300.82 |
| posición 1 | 184 | 600 | 110.400 | 302,4657534… | $302.47 |
| posición 1 | 200 | 600 | 120.000 | 328,7671232… | $328.77 |
| posición 1 | 365 | 600 | 219.000 | 600,00 | $600.00 |
| posición 2 | 100 | 750 | 75.000 | 205,4794520… | $205.48 |
| posición 2 | 183 | 750 | 137.250 | 376,0273972… | $376.03 |
| posición 2 | 200 | 750 | 150.000 | 410,9589041… | $410.96 |
| posición 2 | 365 | 750 | 273.750 | 750,00 | $750.00 |
| posición 3 | 365 | 900 | 328.500 | 900,00 | $900.00 |
| posición 4 | 365 | 900 | 328.500 | 900,00 | $900.00 |

Y con el período de 366 días (período con 29 de febrero: el llamador aporta el recuento, que es lo que
la interfaz recibe):

| Menor | Días | Período | Cociente exacto | `money` |
| :--- | ---: | ---: | ---: | ---: |
| posición 1 | 366 | 366 | 600,00 | $600.00 |
| posición 1 | 183 | 366 | 300,00 | $300.00 |

### 3.5 Suma de la lista y un único redondeo — a).2

| Caso | Menores (posición : días) | Suma exacta en `decimal` | ×coef ÷declarantes | Esperado |
| :--- | :--- | ---: | :--- | ---: |
| `Foster_Two_Minors_1350` | 1:365, 2:365 | 600 + 750 = 1.350,00 | ×1 ÷1 | $1,350.00 |
| `Foster_Three_Minors_2250` | 1:365, 2:365, 3:365 | 1.350 + 900 = 2.250,00 | ×1 ÷1 | $2,250.00 |
| `Foster_Four_Minors_3150` | 1:365, 2:365, 3:365, 4:365 | 2.250 + 900 = 3.150,00 | ×1 ÷1 | $3,150.00 |
| `Foster_Second_Minor_Prorated` | 1:365, 2:200 | 600 + 410,9589041 = 1.010,9589041 | ×1 ÷1 | $1,010.96 |
| `Foster_Coefficient_Half_Single_Rounding` | 1:200, 2:200 | 328,7671232 + 410,9589041 = 739,7260273 | ×0,5 ÷1 = 369,8630137 | **$369.86** |
| `Foster_Coefficient_One_Thousandth` | 1:365, 2:365, 3:365 | 2.250,00 | ×0,001 ÷1 = 2,25 | $2.25 |
| `Foster_First_And_Second_Over_183` | 1:200, 2:184 | 328,7671232 + 378,0821917 = 706,8493149 | ×1 ÷1 | $706.85 |
| `Foster_Second_Position_Gate_Judged_On_Earlier_Person` | 1:365, 2:100 | 600 + 205,4794520 = 805,4794520 | ×1 ÷1 | $805.48 |

`Foster_Coefficient_Half_Single_Rounding` separa las dos cadenas: redondear la suma antes de aplicar el
coeficiente da 739,73 × 0,5 = 369,865 → 369,87; la cadena exacta da **369,86**.

### 3.6 Prorrateo entre declarantes — a).2

| Caso | Suma | Declarantes | Cociente exacto | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| `Foster_Sharing_Two` | 2.250,00 | 2 | 1.125,00 | $1,125.00 |
| `Foster_Sharing_Seven` | 2.250,00 | 7 | 321,4285714… | $321.43 |
| `Foster_Sharing_Eight` | 2.250,00 | 8 | 281,25 | $281.25 |
| `Foster_Sharing_Zero_No_Prorate` | 2.250,00 | 0 | 2.250,00 (convención) | $2,250.00 |

## 4. Clases de entrada declaradas

### 4.1 `negative_money`

La interfaz congelada **no tiene ninguna entrada de tipo `money`**: sus entradas son dos enteros de
recuento, un entero de días, cuatro booleanos, un `decimal`, un entero de declarantes y una lista de
cuatro campos (`integer`, `boolean`, `boolean`, `integer`). La evidencia de la clase se da, por tanto,
con los dos únicos importes negativos construibles desde el contrato, y ambos tienen que devolver `$0`
por la regla de las deducciones en cuota (ADR 003 §4.1: «si una entrada fuera de dominio … diera un
resultado negativo, la salida se acota en `$0`»):

| Caso | Entrada negativa | Resultado sin el suelo | Esperado |
| :--- | :--- | ---: | ---: |
| `Foster_Negative_Days_Floor_At_Zero` | `days_in_period = -10` | 600 × (−10)/365 = −16,44 | $0.00 |
| `Foster_Negative_Coefficient_Floor_At_Zero` | `deduction_amount_coefficient = -0.5` | 2.250 × (−0,5) = −1.125,00 | $0.00 |
| `Birth_Negative_Coefficient_Floor_At_Zero` | `deduction_amount_coefficient = -0.5` | 750 × (−0,5) = −375,00 | $0.00 |

### 4.2 `zero_divisor`

Los dos divisores del ticket (`zero_divisor_fields` del backlog) son `period_days` y
`taxpayers_sharing_deduction`. La convención que ya usan W2-CV-08, W2-GA-05 y W2-M-17 para el reparto
es que **un divisor nulo no reparte, no anula**:

| Caso | Divisor | Lectura | Esperado |
| :--- | :--- | :--- | ---: |
| `Birth_Sharing_Zero_No_Prorate` | `taxpayers_sharing_deduction = 0` | el importe queda íntegro | $900.00 |
| `Foster_Sharing_Zero_No_Prorate` | `taxpayers_sharing_deduction = 0` | la suma queda íntegra | $2,250.00 |
| `Foster_Period_One_Day_Single_Day` | `period_days = 1` con 1 día | `1/1 = 1`: no prorratea | $600.00 |

`period_days = 0` **no se prueba como caso**: la `catala-metadata` congelada declara la precondición
«> 0» y un período impositivo de cero días no existe en el art. 4.Uno.a).2; el cociente no está
definido por el texto y no es un resultado legal que se pueda aseverar (ADR 003 §4.4). El valor mínimo
del dominio, 1, sí se prueba y está en la tabla. Queda anotado en el cierre JSON junto con la duda del
reparto.

### 4.3 `empty_and_singleton_list`

| Caso | Lista | Esperado |
| :--- | :--- | ---: |
| `Foster_Empty_List` | `[]` | $0.00 |
| `Foster_Singleton_Full_Period` | un menor, posición 1, 365 días | $600.00 |

La lista vacía devuelve `$0` porque el art. 4.Uno.a).2 da la deducción «por cada niño, niña o
adolescente» en acogimiento: sin ninguno no hay importe que sumar, y el `$0` no es un suelo sino la suma
vacía.

### 4.4 `boundary_dates`: no aplica

La interfaz no recibe ninguna fecha, duración ni `Period`: recibe el número de días ya contado por el
llamador (`days_in_period`, `period_days`). El caso del 29 de febrero se cubre con el período de 366
días (`Foster_Leap_Period_366_Days`, `Foster_Leap_Period_183_Of_366`), que es la forma en que ese
calendario llega al `scope`.

## 5. Escala autonómica y cadena de excepciones

- **Escala autonómica: no aplica.** El art. 4.Uno.a) no contiene ningún tipo de gravamen ni tramo de
  escala: las cantidades 600, 750 y 900 son importes fijos de deducción que se restan de la cuota
  íntegra autonómica ya calculada (la escala es W2-CV-01/W2-CV-02). No hay columna «cuota íntegra» que
  contrastar ni límite que pertenezca al tramo inferior (ADR 003 §1.2 no tiene objeto aquí). El papel de
  «tramos» lo hacen los escalones de posición (1 → 600, 2 → 750, 3 y sucesivos → 900), y se prueban en
  sus tres puntos y en el cuarto.
- **Cadena de excepciones que el texto hace prevalecer sobre la cuantía:**
  1. **Límite de renta del 4.Cuatro con la minoración del 4.Cinco** (a).1, párrafo 1.º, y a).2, párrafo
     4.º): sin derecho a la deducción por la base liquidable, el importe es $0 aunque la posición sea la
     tercera. `Birth_Income_Limit_Not_Met` y `Foster_Income_Limit_Not_Met`.
  2. **Exclusión del menor adoptado en el período** (a).2, párrafo 3.º, 2.ª frase): prevalece sobre el
     escalón de posición y deja el importe de ese menor en $0.
     `Foster_Adopted_Minor_Does_Not_Compute`.
  3. **Tope de 183 días** (a).2, párrafo 3.º, 1.ª frase): prevalece sobre los importes de las letras b)
     y c), no sobre el de la letra a). `Foster_Second_Position_Gate_Judged_On_Earlier_Person` y
     `Foster_Singleton_Twenty_Days`.
  4. **La ventana de dos ejercicios** (a).1, último párrafo): prevalece sobre el escalón de posición.
     `Birth_Period_Three_Out_Of_Window`.
- **Lo que este fichero no puede probar:** los requisitos de hecho que la letra remite al llamador —que
  el hijo o la persona acogida cumpla los requisitos del mínimo por descendientes estatal, que el
  acogimiento o la delegación de guarda sean de los arts. 127 y 149 de la Ley 26/2018 y que la situación
  comprenda la totalidad del período— no tienen entrada en la spec congelada (ADR 003 §4.2). Se
  documentan en el cierre JSON, no se prueban aquí. La compatibilidad con las letras b), c) y d) tampoco
  es de este `scope`.

## 6. Fronteras cubiertas

| Umbral del backlog | Lectura | `0` / inferior | valor exacto | superior |
| :--- | :--- | :--- | :--- | :--- |
| **183 días** (a).2, párrafo 3.º) | `días > 183` | 182 días → `false` | 183 días → `false` | 184 días → `true` |
| **1 año** (a).1, último párrafo) | el período 1 también deduce | 0 → deduce | 1 → deduce | 2 → deduce |
| **2 años** (a).1, último párrafo) | el período 2 también deduce | 1 → deduce | 2 → deduce | 3 → $0.00 |
| Escalón 600 (a).1.a y a).2.a) | posición 1 | posición 1 → 600,00 | 600,00 | 750,00 |
| Escalón 750 (a).1.b y a).2.b) | posición 2 | 600,00 | 750,00 | 900,00 |
| Escalón 900 (a).1.c y a).2.c) | posición 3 y sucesivos | 750,00 | 900,00 | 900,00 (posición 4) |
| Coeficiente 1 (4.Cinco.1) | base 27.000,00 | 0,9989 → 599,34 | 1,0000 → 600,00 | 0,9999… |
| Coeficiente 0 (4.Cinco.1) | base 30.000,00 | 0,0010 → 0,60 | 0,0000 → 0,00 | límite incumplido (30.000,01) → 0,00 |
| Límite de renta (4.Cuatro) | `general_income_limit_met` | — | `true` → deduce | `false` → $0.00 |

Los umbrales de importe del 4.Cinco no son puntos de la escala de la deducción sino del coeficiente: el
`scope` los recibe ya resueltos y este fichero comprueba el producto con el coeficiente deducido de la
fórmula del precepto (§3.2), no el cálculo del coeficiente, que es de W2-CV-03.

## 7. Escenarios — ValenciaBirthOrAdoptionDeduction (art. 4.Uno.a).1)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Period_Zero_First_Child:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Period_Zero_First_Child:
  # Período del nacimiento (0), primer hijo, base 27.000,00 (coeficiente 1) y un declarante:
  # 600 × 1,0000 ÷ 1 = 600,00.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Period_One_First_Child:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Period_One_First_Child:
  # Umbral «1 año», valor exacto: «podrá ser aplicada también en los dos ejercicios posteriores»;
  # el primer ejercicio posterior deduce igual: 600 × 1 ÷ 1 = 600,00.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Period_Two_First_Child:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Period_Two_First_Child:
  # Umbral «2 años», valor exacto: el segundo ejercicio posterior sigue dentro de la ventana.
  definition result.periods_since_birth_or_adoption equals 2
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Period_Three_Out_Of_Window:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Period_Three_Out_Of_Window:
  # u+1 del umbral «2 años»: el tercer ejercicio posterior ya no está entre «los dos ejercicios
  # posteriores» → $0,00 aunque la posición y el coeficiente sean los del primer hijo.
  definition result.periods_since_birth_or_adoption equals 3
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Second_Child:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Second_Child:
  # a).1.b) «750 euros si se trata del segundo»: 750 × 1 ÷ 1 = 750,00.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Third_Child:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Third_Child:
  # a).1.c) «900 euros si se trata del tercero y sucesivos»: 900 × 1 ÷ 1 = 900,00.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Fourth_Child:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Fourth_Child:
  # u+1 del escalón 900: el cuarto hijo sigue en «el tercero y sucesivos» → 900,00 y no 1.500,00
  # ni 900 × 2.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 4
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Income_Limit_Not_Met:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Income_Limit_Not_Met:
  # a).1, párrafo 1.º, remite al 4.Cuatro: con la base liquidable por encima del límite no hay
  # deducción; el booleano llega resuelto por W2-CV-03 y aquí vale $0,00 aunque la posición sea 3.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 3
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Coefficient_Half_Third_Child:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Coefficient_Half_Third_Child:
  # 4.Cinco.1 con base 28.500,00: coeficiente 1 − 1.500/3.000 = 0,5. El coeficiente multiplica el
  # importe de cuantía fija (ADR 005 §12): 900 × 0,5 ÷ 1 = 450,00.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Coefficient_Three_Quarters:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Coefficient_Three_Quarters:
  # Coeficiente 0,75 (base 27.750,00): 600 × 0,75 = 450,00. Mismo resultado que el caso anterior
  # por otro camino: lo único que cambia es el coeficiente.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.75
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Coefficient_Near_One:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Coefficient_Near_One:
  # Frontera inferior del intervalo del 4.Cinco.1 casi intacta: base 27.003,30 → coeficiente
  # 1 − 3,30/3.000 = 0,9989; 600 × 0,9989 = 599,34, es decir 0,66 por debajo del importe legal.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.9989
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $599.34
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Coefficient_One_Thousandth:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Coefficient_One_Thousandth:
  # Base 29.997,00 → coeficiente 1 − 2.997/3.000 = 0,001. 600 × 0,001 = 0,60: el importe no se
  # anula, se reduce a sesenta céntimos.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.60
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Coefficient_Zero_At_Thirty_Thousand:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Coefficient_Zero_At_Thirty_Thousand:
  # Frontera superior del 4.Cinco.1: con base 30.000,00 el coeficiente es 0 (el límite del 4.Cuatro
  # se cumple —«no podrá ser superior a 30.000»—, pero el importe se anula): 600 × 0 = $0,00.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Coefficient_Third_Half_Cent:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Coefficient_Third_Half_Cent:
  # Mitad exacta de céntimo: base 29.000,10 → coeficiente 0,3333; 750 × 0,3333 = 249,975, que
  # `money` redondea alejándose de cero (ADR 003 §3.e) → 249,98 y no 249,97.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.3333
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $249.98
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Sharing_Four_Single_Rounding:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Sharing_Four_Single_Rounding:
  # Un solo redondeo (ADR 003 §3.d.1): 750 × 0,3333 ÷ 4 = 249,975 ÷ 4 = 62,49375 → 62,49.
  # La cadena con dos redondeos daría 249,98 ÷ 4 = 62,495 → 62,50.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.3333
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.birth_or_adoption_deduction = $62.49
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Sharing_Two:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Sharing_Two:
  # «su importe respectivo se prorrateará entre ellos por partes iguales» con dos declarantes:
  # 600 × 1 ÷ 2 = 300,00.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Sharing_Seven:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Sharing_Seven:
  # Reparto no exacto entre siete: 600 ÷ 7 = 85,714285… → 85,71.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.birth_or_adoption_deduction = $85.71
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Sharing_Zero_No_Prorate:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Sharing_Zero_No_Prorate:
  # zero_divisor: cero declarantes. La precondición congelada es >= 1 y el reparto «por partes
  # iguales» sin nadie entre quien repartir no reduce la cuantía legal → 900,00 (convención de
  # W2-CV-08, W2-GA-05 y W2-M-17; duda del cierre JSON).
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.birth_or_adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Birth_Negative_Coefficient_Floor_At_Zero:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction
scope Test_Oracle_Valencia_W2CV04_Birth_Negative_Coefficient_Floor_At_Zero:
  # negative_money: la interfaz no tiene entradas `money`; el importe negativo construible es el
  # coeficiente, que fuera de dominio no puede producir una minoración negativa de cuota
  # (ADR 003 §4.1): 750 × (−0,5) = −375,00 → $0,00.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

## 8. Escenarios — ValenciaFosterCareDeduction (art. 4.Uno.a).2)

### 8.1 Lista vacía, un solo menor y prorrateo por días

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Empty_List:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Empty_List:
  # empty_and_singleton_list: «por cada niño, niña o adolescente» en acogimiento; sin ninguno, la
  # suma es vacía → $0,00.
  definition result.fostered_minors equals []
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_Full_Period:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_Full_Period:
  # Un solo menor, posición 1, la totalidad de los 365 días del período: 600 × 365/365 = 600,00.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_Zero_Days:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_Zero_Days:
  # Punto 0 de la magnitud de días: la situación no dura ningún día del período → 600 × 0/365 = 0.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 0 -- kept_more_than_183_days: false -- adopted_within_period: false -- position_among_fostered_minors: 1 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_One_Day:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_One_Day:
  # Prorrateo mínimo: 600 × 1/365 = 1,643835616… → 1,64.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 1 -- kept_more_than_183_days: false -- adopted_within_period: false -- position_among_fostered_minors: 1 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $1.64
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_Twenty_Days:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_Twenty_Days:
  # El primer menor acogido NO necesita los 183 días (el párrafo 3.º solo alcanza a las letras b y
  # c): 600 × 20/365 = 32,8767123… → 32,88, no $0,00.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 20 -- kept_more_than_183_days: false -- adopted_within_period: false -- position_among_fostered_minors: 1 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $32.88
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_182_Days:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_182_Days:
  # u−1 del umbral de 183 días: 182 días → `kept_more_than_183_days = false`.
  # 600 × 182/365 = 299,1780821… → 299,18.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 182 -- kept_more_than_183_days: false -- adopted_within_period: false -- position_among_fostered_minors: 1 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $299.18
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_183_Days:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_183_Days:
  # u del umbral de 183 días: «más de ciento ochenta y tres» no se cumple con 183 exactos
  # (ADR 003 §1.1), así que el hecho llega en `false`; el importe sigue siendo el del primer
  # menor, prorrateado: 600 × 183/365 = 300,8219178… → 300,82.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 183 -- kept_more_than_183_days: false -- adopted_within_period: false -- position_among_fostered_minors: 1 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.82
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_184_Days:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Singleton_184_Days:
  # u+1 del umbral: 184 días → `kept_more_than_183_days = true`.
  # 600 × 184/365 = 302,4657534… → 302,47.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 184 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $302.47
```

### 8.2 Escalón de posiciones y prorrateo parcial

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Two_Minors:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Two_Minors:
  # Posiciones 1 y 2, período completo y ambos por encima de 183 días: 600 + 750 = 1.350,00.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Three_Minors:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Three_Minors:
  # Posiciones 1 a 3: 600 + 750 + 900 = 2.250,00.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 3 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $2,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Four_Minors:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Four_Minors:
  # «el tercero o sucesivos»: el cuarto vuelve a 900 → 2.250 + 900 = 3.150,00.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 3 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 4 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $3,150.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Second_Minor_Prorated:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Second_Minor_Prorated:
  # El primero cubre el período (600) y el segundo solo 200 días:
  # 600 + 750 × 200/365 = 600 + 410,9589041 = 1.010,9589041 → 1.010,96.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 200 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $1,010.96
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_First_And_Second_Over_183:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_First_And_Second_Over_183:
  # Los dos por encima de los 183 días (200 y 184) con prorrateo parcial:
  # 600 × 200/365 = 328,7671232; 750 × 184/365 = 378,0821917; suma 706,8493149 → 706,85.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 200 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 184 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $706.85
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Second_Position_Gate_Judged_On_Earlier_Person:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Second_Position_Gate_Judged_On_Earlier_Person:
  # Lectura del tope de 183 días que este fichero adopta (duda D1 del cierre JSON): el párrafo 3.º,
  # «la primera y sucesivas personas computadas», se juzga sobre los menores computados ANTERIORES.
  # Aquí el primero lleva 365 días, así que el 750 de la letra b) se aplica y se prorratea por los
  # 100 días del segundo: 600 + 750 × 100/365 = 600 + 205,4794520 = 805,4794520 → 805,48.
  # Bajo la lectura alternativa (el propio menor de la posición 2 también tendría que superar los
  # 183 días) el 750 no se aplicaría y este caso lo delata.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 100 -- kept_more_than_183_days: false -- adopted_within_period: false -- position_among_fostered_minors: 2 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  # [Corregido por el Integrador en el cruce, ADR 005 §17: el requisito de los 183 días alcanza
  # también al propio menor de la posición 2; con 100 días no devenga importe: 600,00 + 0,00.]
  assertion result.foster_care_deduction = $600.00
```

### 8.3 Fronteras del divisor y del calendario

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Period_One_Day_Single_Day:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Period_One_Day_Single_Day:
  # zero_divisor por el lado del dominio: el valor mínimo de `period_days` es 1 (precondición
  # «> 0»). Con 1 día de período y 1 día de situación el factor es 1/1 → 600,00.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 1 -- kept_more_than_183_days: false -- adopted_within_period: false -- position_among_fostered_minors: 1 }]
  definition result.period_days equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Leap_Period_366_Days:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Leap_Period_366_Days:
  # Período con 29 de febrero: el llamador aporta 366 días y la situación cubre los 366.
  # 600 × 366/366 = 600,00: el prorrateo se mide sobre los días del período, no sobre 365.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 366 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }]
  definition result.period_days equals 366
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Leap_Period_183_Of_366:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Leap_Period_183_Of_366:
  # Medio período de 366 días: 600 × 183/366 = 300,00 exactos. El umbral de 183 días sigue sin
  # cumplirse («más de»), pero el primer menor no lo necesita.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 183 -- kept_more_than_183_days: false -- adopted_within_period: false -- position_among_fostered_minors: 1 }]
  definition result.period_days equals 366
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
```

### 8.4 Menor adoptado en el período

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Adopted_Minor_Does_Not_Compute:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Adopted_Minor_Does_Not_Compute:
  # Párrafo 3.º, 2.ª frase: «En ningún caso, se computarán aquellas que hayan sido adoptadas durante
  # dicho período impositivo». El segundo de la lista, con el período completo, fue adoptado en el
  # ejercicio y aporta 0; el primero aporta 600 → 600,00. (La posición es dato del llamador y aquí se
  # deja la de la lista solo para aislar el efecto del campo.) La adopción tiene su propia deducción
  # en el número 1, que es el otro scope de este ticket.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: true -- position_among_fostered_minors: 2 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $600.00
```

### 8.5 Límite de renta, coeficiente, reparto y entradas fuera de dominio

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Income_Limit_Not_Met:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Income_Limit_Not_Met:
  # Párrafo 4.º con el 4.Cuatro: base por encima de los 30.000 euros → sin deducción, aunque
  # computen tres menores por el período completo → $0,00.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 3 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Coefficient_Half_Single_Rounding:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Coefficient_Half_Single_Rounding:
  # Un solo redondeo de toda la cadena (ADR 003 §3.d.1 y §3.d.2): dos menores de 200 días y
  # coeficiente 0,5 (base 28.500,00).
  # 600 × 200/365 = 328,7671232; 750 × 200/365 = 410,9589041; suma 739,7260273; × 0,5 =
  # 369,8630137 → 369,86. Redondear la suma antes daría 739,73 × 0,5 = 369,865 → 369,87.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 200 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 200 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $369.86
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Coefficient_One_Thousandth:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Coefficient_One_Thousandth:
  # Base 29.997,00 → coeficiente 0,001: 2.250 × 0,001 = 2,25.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 3 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $2.25
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Coefficient_Zero_At_Thirty_Thousand:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Coefficient_Zero_At_Thirty_Thousand:
  # Frontera superior del 4.Cinco.1: base 30.000,00 → coeficiente 0 → 2.250 × 0 = $0,00 con el
  # límite del 4.Cuatro todavía cumplido.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 3 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Sharing_Two:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Sharing_Two:
  # «su importe respectivo se prorrateará entre ellos por partes iguales»: 2.250 ÷ 2 = 1.125,00.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 3 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $1,125.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Sharing_Seven:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Sharing_Seven:
  # Reparto no exacto: 2.250 ÷ 7 = 321,4285714… → 321,43.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 3 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.foster_care_deduction = $321.43
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Sharing_Eight:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Sharing_Eight:
  # Reparto exacto: 2.250 ÷ 8 = 281,25.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 3 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 8
  assertion result.foster_care_deduction = $281.25
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Sharing_Zero_No_Prorate:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Sharing_Zero_No_Prorate:
  # zero_divisor: cero declarantes; la precondición congelada es >= 1 y el reparto «por partes
  # iguales» no reduce la suma si no hay nadie entre quien repartir → 2.250,00.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 3 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.foster_care_deduction = $2,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Negative_Days_Floor_At_Zero:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Negative_Days_Floor_At_Zero:
  # negative_money: no hay importes `money` en la interfaz; el importe negativo construible es un
  # recuento de días negativo, fuera de dominio. La deducción es una minoración de cuota y no puede
  # ser negativa (ADR 003 §4.1): 600 × (−10)/365 = −16,44 → $0,00.
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: -10 -- kept_more_than_183_days: false -- adopted_within_period: false -- position_among_fostered_minors: 1 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV04_Foster_Negative_Coefficient_Floor_At_Zero:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction
scope Test_Oracle_Valencia_W2CV04_Foster_Negative_Coefficient_Floor_At_Zero:
  # negative_money por el coeficiente: 2.250 × (−0,5) = −1.125,00 → $0,00 (ADR 003 §4.1).
  definition result.fostered_minors equals
      [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 1 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 2 }
      ; Valencia_birth_and_foster_deductions.ValenciaFosteredMinor { -- days_in_period: 365 -- kept_more_than_183_days: true -- adopted_within_period: false -- position_among_fostered_minors: 3 }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

## 9. Dudas abiertas que este fichero hace visibles

1. **D1 — alcance del tope de 183 días (severidad media, sin ADR exigido para fusionar).** El párrafo
   3.º condiciona los importes de las letras b) y c) a que «la primera y sucesivas personas computadas
   hayan permanecido acogidas o guardadas … durante más de ciento ochenta y tres días», y la nota del
   Planner aclara que la posición primera no lo necesita. Lo que el texto no dice es qué importe
   procede **cuando el menor anterior no llega a los 183 días**: no hay previsión de cuantía supletoria
   (¿600?, ¿0?) y por eso aquí no se escribe ningún caso de ese lado. La lectura adoptada —el tope se
   juzga sobre los menores computados anteriores— se fija en
   `Foster_Second_Position_Gate_Judged_On_Earlier_Person` (805,48 con 365 y 100 días). Si el módulo
   entiende que el propio menor de la posición 2 tiene que superar los 183 días, ese caso lo delata.
2. **D2 — orden entre la exclusión del adoptado y el ordinal (severidad baja).** La `catala-metadata`
   recibe la posición del menor como dato, así que el `scope` no puede reindexar los puestos cuando un
   menor acogido es adoptado en el período: solo puede anular su propio importe
   (`Foster_Adopted_Minor_Does_Not_Compute`). Que el llamador asigne las posiciones saltándose a los
   adoptados es una precondición del contrato que conviene dejar escrita en el comentario del módulo.
3. **D3 — divisor nulo (severidad baja).** La precondición congelada es `>= 1` en
   `taxpayers_sharing_deduction` y `> 0` en `period_days`. Este fichero espera, siguiendo a W2-CV-08,
   W2-GA-05 y W2-M-17, que un divisor de cero declarantes **no reparta** (importe íntegro) y no prueba
   `period_days = 0`. Si el módulo divide directamente entre el número de declarantes, el caso del
   reparto nulo fallará por una precondición sin proteger: la duda es si esa protección corresponde al
   módulo o al llamador (ADR 003 §4.4).
4. **D4 — la escala autonómica no existe en este ticket (severidad baja, documental).** La lista
   genérica de comprobaciones del rol menciona los tramos de la escala y la columna «cuota íntegra» del
   cuadro del BOE; el art. 4.Uno.a) no tiene escala ni tipos, así que no hay nada que contrastar ahí y
   el papel de «tramos» lo hacen las posiciones 1/2/3 del escalón de cuantías.
