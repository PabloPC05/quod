> Using CastileAndLeon_entrepreneurship_deduction

# Tests (Oracle) — W2-CL-11 Deducción para el fomento del emprendimiento: inversión en acciones y participaciones (art. 8)

Oracle ciego del ticket `W2-CL-11` (artículo 8 del texto refundido de las disposiciones legales de la
Comunidad de Castilla y León en materia de tributos propios y cedidos, aprobado por Decreto
Legislativo 1/2013). Los valores esperados de este fichero están deducidos **a mano** del texto
fijado, con la aritmética escrita junto a cada caso, y no proceden de ninguna ejecución del módulo
(`AGENTS.md` §5.2). Texto fijado: `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(BOCL-h-2013-90254, commit `fc8b325b6bc25f43f1be19f97fd7af0dec512274`), artículos 8 y 10.3.d). La
interfaz que se prueba es la `catala-metadata` congelada en `docs/wave2_backlog/castilla_y_leon.json`,
con huella `647c53899a05db86fdfcd48dfd047372e074b126e4ac1c071438f06a3fe472bf`.

## 1. El texto que fija la deducción

Artículo 8, apartados 1 a 5, copiado literalmente del texto fijado:

```text
1\. Los contribuyentes podrán deducirse el 20% de las cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones como consecuencia de acuerdos de constitución de sociedades o de ampliación del capital en sociedades anónimas, limitadas o laborales cuando la sociedad destine la financiación recibida a proyectos de inversión realizados en el territorio de Castilla y León.

2\. Darán derecho a aplicarse esta deducción las adquisiciones de acciones o participaciones por importe mínimo del 0,5 % y máximo del 45 % del capital de la sociedad, que se mantengan en el patrimonio del adquirente al menos tres años. El importe máximo de la deducción será de 10.000 euros.

3\. La aplicación de esta deducción requerirá que las sociedades respecto de las que se adquieran acciones o participaciones incrementen en el año en que se realice la inversión o en el ejercicio siguiente y respecto del año anterior:

– Su plantilla global de trabajadores, en términos de personas/año regulados en la normativa laboral, y mantengan esta plantilla al menos tres años, y/o

– El número de contratos suscritos con trabajadores autónomos económicamente dependientes de la sociedad, y mantengan estos contratos al menos tres años, y/o

– El número de personas que se incorporen al régimen de trabajadores por cuenta propia que tengan el carácter de familiares colaboradores de titulares de acciones o participaciones, y se mantengan estas altas al menos tres años.

La inversión máxima del proyecto de inversión al que se refiere el apartado 1 de este artículo que es computable para la aplicación de la deducción será la que resulte de sumar los siguientes importes:

– 100.000 euros por cada incremento de una persona/año en la plantilla.

– 50.000 euros por cada contrato con trabajadores autónomos económicamente dependientes de la sociedad.

– 50.000 euros por cada alta de trabajadores por cuenta propia que tengan el carácter de familiares colaboradores.

El concepto de familiar colaborador es el recogido en el artículo 35 de la Ley 20/2007, de 11 de julio, del Estatuto del trabajo autónomo, o norma que lo sustituya.

4\. La deducción prevista en el apartado 1 anterior también será de aplicación a las adquisiciones de acciones o participaciones de sociedades cuyo único objeto social sea la aportación de capital a sociedades anónimas, limitadas o laborales cuyo domicilio social y fiscal se encuentre en Castilla y León, siempre que se cumplan las siguientes condiciones:

a) Que la sociedad cuyas acciones y participaciones se adquieran utilice en el plazo de seis meses la financiación recibida para aportar capital a una sociedad anónima, limitada o laboral cuyo domicilio social y fiscal se encuentre en Castilla y León. A estos efectos, los porcentajes establecidos en el apartado 2 anterior se computarán respecto del conjunto de la aportación de capital.

b) Que la sociedad anónima, limitada o laboral citada en el apartado anterior cumpla el requisito de generación de empleo recogido en el apartado 3 anterior y no reduzca su plantilla de trabajadores en Castilla y León.

5\. Para la práctica de la deducción regulada en este artículo será necesario obtener una certificación expedida por la entidad cuyas acciones o participaciones se hayan adquirido en la que se recoja el cumplimiento, en el periodo impositivo en el que se produjo la adquisición, de los requisitos relativos a:

– el destino de la inversión y, en su caso, la localización del domicilio social y fiscal, recogidos en los apartados 1 y 4,

– el porcentaje de capital adquirido y creación de empleo, recogidos en los apartados 2 y 3 y, en su caso,

– el destino de la inversión y el cumplimiento de las condiciones específicas, recogidos en el apartado 4.
```

Y el artículo 10.3.d), que fija qué ocurre cuando el derecho se pierde en un ejercicio posterior (no
es una salida de este *scope*: es una obligación del contribuyente que el llamador arrastra a la cuota
líquida autonómica del ejercicio en que incumple):

```text
d) Cuando en períodos impositivos posteriores al de su aplicación se pierda el derecho, en todo o en parte, a las deducciones practicadas en aplicación de lo dispuesto en los apartados uno, dos y tres del artículo 7 y en el artículo 8, o se incumplan los requisitos para la aplicación de la deducción regulada en la letra g) del artículo 9, el contribuyente estará obligado a sumar a la cuota líquida autonómica devengada en el ejercicio en que se hayan incumplido los requisitos las cantidades indebidamente deducidas, más los intereses de demora a que se refiere el artículo 26.6 de la Ley 58/2003, de 17 de diciembre, General Tributaria.
```

## 2. La deducción que se deduce de ese texto

El artículo encadena cuatro operaciones, en este orden:

1. **La inversión máxima computable** (art. 8.3): 100.000 euros por cada persona/año de incremento de
   plantilla, 50.000 euros por cada contrato con autónomo económicamente dependiente y 50.000 euros
   por cada alta de familiar colaborador.
2. **La inversión deducible**: la cantidad invertida, pero nunca más que esa inversión máxima
   computable («la inversión máxima del proyecto … *que es computable* para la aplicación de la
   deducción»).
3. **El 20 %** de la inversión deducible (art. 8.1).
4. **El tope de 10.000 euros** (art. 8.2: «El importe máximo de la deducción será de 10.000 euros»).

Con `P` = `payroll_increment_person_years`, `C` = `dependent_self_employed_contracts`,
`F` = `family_collaborator_registrations`, `pct` = `acquired_capital_percentage` y `V` =
`investment_amount`, la deducción del *scope* es

- `MCI = money( 100.000 × P + 50.000 × C + 50.000 × F )`
- `DI  = min( V , MCI )`
- `D   = money( max( 0 , min( 0,20 × DI ; 10.000,00 ) ) )`

y `D = $0.00` cuando no se cumple alguna de las puertas: `0,005 ≤ pct ≤ 0,45` (art. 8.2), `años ≥ 3`
(art. 8.2), certificación de la entidad (art. 8.5) y condiciones del apartado 4 (art. 8.4). La suma de
los tres componentes de `MCI` y el producto del 20 % se arrastran en `decimal` y la conversión a
`money` es única (ADR 003 §3.c.1 y §3.d.1, `AGENTS.md` §5.4).

El porcentaje de capital adquirido entra como **fracción en `[0, 1]`**, que es la convención del
repositorio para un `decimal` que representa un porcentaje (ADR 003 §3.e.2: «Un tipo es una fracción
en `[0, 1]` … `19,25 %` = `0.1925`»; ADR 003 §3.a: «los porcentajes se escriben con el literal `%`,
que es `0.75`»; y §3.e.2 acota los porcentajes en `[0, 1]`, lo que solo tiene sentido si el dato es
una fracción). Así, el 0,5 % del art. 8.2 es `0.005`, el 45 % es `0.45` y el 10 % es `0.10`. La
columna `pct` de la tabla va en esa unidad.

Tabla de casos, con la aritmética a la vista y las dos puertas booleanas a `true` salvo donde se
indique:

| # | Caso | `V` | `pct` | años | `P` | `C` | `F` | `MCI` | `DI` | 20 % × `DI` | Esperado | Artículo |
| :-- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 1 | Inversión cero | 0,00 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 0,00 | 0,000 | 0,00 | 8.1 |
| 2 | Inversión de un céntimo | 0,01 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 0,01 | 0,002 | 0,00 | 8.1 |
| 3 | Porcentaje por debajo del mínimo | 5.000,00 | 0,0049 | 3 | 1,0 | 1 | 0 | 150.000,00 | puerta | — | 0,00 | 8.2 |
| 4 | Porcentaje en el mínimo | 5.000,00 | 0,005 | 3 | 1,0 | 1 | 0 | 150.000,00 | 5.000,00 | 1.000,000 | 1.000,00 | 8.2 |
| 5 | Porcentaje por encima del mínimo | 5.000,00 | 0,0051 | 3 | 1,0 | 1 | 0 | 150.000,00 | 5.000,00 | 1.000,000 | 1.000,00 | 8.2 |
| 6 | Porcentaje por debajo del máximo | 5.000,00 | 0,4499 | 3 | 1,0 | 1 | 0 | 150.000,00 | 5.000,00 | 1.000,000 | 1.000,00 | 8.2 |
| 7 | Porcentaje en el máximo | 5.000,00 | 0,45 | 3 | 1,0 | 1 | 0 | 150.000,00 | 5.000,00 | 1.000,000 | 1.000,00 | 8.2 |
| 8 | Porcentaje por encima del máximo | 5.000,00 | 0,4501 | 3 | 1,0 | 1 | 0 | 150.000,00 | puerta | — | 0,00 | 8.2 |
| 9 | Porcentaje cero | 5.000,00 | 0,00 | 3 | 1,0 | 1 | 0 | 150.000,00 | puerta | — | 0,00 | 8.2 |
| 10 | Porcentaje del 100 % | 5.000,00 | 1,00 | 3 | 1,0 | 1 | 0 | 150.000,00 | puerta | — | 0,00 | 8.2 |
| 11 | Porcentaje negativo | 5.000,00 | −0,005 | 3 | 1,0 | 1 | 0 | 150.000,00 | puerta | — | 0,00 | 8.2 |
| 12 | Cero años | 5.000,00 | 0,10 | 0 | 1,0 | 1 | 0 | 150.000,00 | puerta | — | 0,00 | 8.2 |
| 13 | Dos años | 5.000,00 | 0,10 | 2 | 1,0 | 1 | 0 | 150.000,00 | puerta | — | 0,00 | 8.2 |
| 14 | Tres años | 5.000,00 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 5.000,00 | 1.000,000 | 1.000,00 | 8.2 |
| 15 | Cuatro años | 5.000,00 | 0,10 | 4 | 1,0 | 1 | 0 | 150.000,00 | 5.000,00 | 1.000,000 | 1.000,00 | 8.2 |
| 16 | Años negativos | 5.000,00 | 0,10 | −1 | 1,0 | 1 | 0 | 150.000,00 | puerta | — | 0,00 | 8.2 |
| 17 | Solo personas/año | 40.000,00 | 0,10 | 3 | 1,0 | 0 | 0 | 100.000,00 | 40.000,00 | 8.000,000 | 8.000,00 | 8.3 |
| 18 | Solo autónomos dependientes | 40.000,00 | 0,10 | 3 | 0,0 | 1 | 0 | 50.000,00 | 40.000,00 | 8.000,000 | 8.000,00 | 8.3 |
| 19 | Solo familiares colaboradores | 40.000,00 | 0,10 | 3 | 0,0 | 0 | 1 | 50.000,00 | 40.000,00 | 8.000,000 | 8.000,00 | 8.3 |
| 20 | Los tres componentes | 30.000,00 | 0,10 | 3 | 1,5 | 2 | 3 | 400.000,00 | 30.000,00 | 6.000,000 | 6.000,00 | 8.3 |
| 21 | Personas/año fraccionarias | 40.000,00 | 0,10 | 3 | 0,33 | 0 | 0 | 33.000,00 | 33.000,00 | 6.600,000 | 6.600,00 | 8.3 |
| 22 | Sin creación de empleo | 40.000,00 | 0,10 | 3 | 0,0 | 0 | 0 | 0,00 | 0,00 | 0,000 | 0,00 | 8.3 |
| 23 | Por debajo de la inversión computable | 12.500,00 | 0,10 | 3 | 0,25 | 0 | 0 | 25.000,00 | 12.500,00 | 2.500,000 | 2.500,00 | 8.3 |
| 24 | Computable `u − 0,01` | 24.999,99 | 0,10 | 3 | 0,25 | 0 | 0 | 25.000,00 | 24.999,99 | 4.999,998 | 5.000,00 | 8.3 |
| 25 | Computable `u` | 25.000,00 | 0,10 | 3 | 0,25 | 0 | 0 | 25.000,00 | 25.000,00 | 5.000,000 | 5.000,00 | 8.3 |
| 26 | Computable `u + 0,01` | 25.000,01 | 0,10 | 3 | 0,25 | 0 | 0 | 25.000,00 | 25.000,00 | 5.000,000 | 5.000,00 | 8.3 |
| 27 | El tope computable muerde antes que el 20 % | 100.000,00 | 0,10 | 3 | 0,1 | 0 | 0 | 10.000,00 | 10.000,00 | 2.000,000 | 2.000,00 | 8.3 |
| 28 | Media persona/año | 60.000,00 | 0,10 | 3 | 0,5 | 0 | 0 | 50.000,00 | 50.000,00 | 10.000,000 | 10.000,00 | 8.3 |
| 29 | Tope de 10.000, `u − 0,01` | 49.999,95 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 49.999,95 | 9.999,990 | 9.999,99 | 8.2 |
| 30 | Tope de 10.000, `u` | 50.000,00 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 50.000,00 | 10.000,000 | 10.000,00 | 8.2 |
| 31 | Tope de 10.000, `u + 0,01` | 50.000,01 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 50.000,00 | 10.000,002 → tope | 10.000,00 | 8.2 |
| 32 | Tope de 10.000, muy por encima | 500.000,00 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 150.000,00 | 30.000 → tope | 10.000,00 | 8.2 |
| 33 | El 20 % sobre 5.000 | 5.000,00 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 5.000,00 | 1.000,000 | 1.000,00 | 8.1 |
| 34 | Un céntimo invertido | 0,01 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 0,01 | 0,002 | 0,00 | 8.1 |
| 35 | Dos céntimos invertidos | 0,02 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 0,02 | 0,004 | 0,00 | 8.1 |
| 36 | Tres céntimos invertidos | 0,03 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 0,03 | 0,006 | 0,01 | 8.1 |
| 37 | Cinco céntimos invertidos | 0,05 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 0,05 | 0,010 | 0,01 | 8.1 |
| 38 | El redondeo cruza el euro | 999,99 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 999,99 | 199,998 | 200,00 | 8.1 |
| 39 | Milésima que sube | 3.333,33 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 3.333,33 | 666,666 | 666,67 | 8.1 |
| 40 | Milésima que baja | 12.345,67 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 12.345,67 | 2.469,134 | 2.469,13 | 8.1 |
| 41 | Milésima que sube por dos | 12.345,68 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | 12.345,68 | 2.469,136 | 2.469,14 | 8.1 |
| 42 | Sin certificación | 5.000,00 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | puerta | — | 0,00 | 8.5 |
| 43 | Sin certificación, con inversión ya topada | 500.000,00 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | puerta | — | 0,00 | 8.5 |
| 44 | Condiciones del 8.4 no cumplidas | 5.000,00 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | puerta | — | 0,00 | 8.4 |
| 45 | Inversión negativa | −5.000,00 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | −5.000,00 | −1.000,000 | 0,00 | 8.1 y ADR 003 §4.1 |
| 46 | Inversión de un céntimo negativo | −0,01 | 0,10 | 3 | 1,0 | 1 | 0 | 150.000,00 | −0,01 | −0,002 | 0,00 | 8.1 y ADR 003 §4.1 |
| 47 | Personas/año negativas | 5.000,00 | 0,10 | 3 | −1,0 | 0 | 0 | −100.000,00 | −100.000,00 | −20.000 → suelo | 0,00 | 8.3 y ADR 003 §4.1 |
| 48 | Las dos entradas negativas | −5.000,00 | 0,10 | 3 | −1,0 | 0 | 0 | −100.000,00 | −100.000,00 | −20.000 → suelo | 0,00 | 8.3 y ADR 003 §4.1 |
| 49 | Porcentaje en escala 0–100 (unidad) | 5.000,00 | 45,00 | 3 | 1,0 | 1 | 0 | 150.000,00 | puerta | — | 0,00 | 8.2 y ADR 003 §3.e.2 |

## 3. Convenciones con las que se calculan los esperados

- **Los dos extremos del porcentaje son inclusivos.** El art. 8.2 dice «por importe **mínimo** del
  0,5 % y **máximo** del 45 % del capital de la sociedad», no «superior» ni «inferior»: poseer
  exactamente el 0,50 % y exactamente el 45,00 % dan derecho a la deducción, y son los dos únicos
  puntos del intervalo que separan la lectura inclusiva de la estricta. Los casos 3 a 8 recorren
  `u − 0,01`, `u` y `u + 0,01` de los dos extremos, y los casos 9 a 11 añaden el 0, el 100 % y un
  porcentaje negativo, que quedan fuera del intervalo por los dos lados. El porcentaje entra como
  fracción en `[0, 1]` (ADR 003 §3.e.2 y §3.a): `0,49 %` es `0.0049`, `0,50 %` es `0.005`, `0,51 %`
  es `0.0051`, `44,99 %` es `0.4499`, `45,00 %` es `0.45` y `45,01 %` es `0.4501`. El caso 49 fija
  además la unidad por el otro lado: un llamador que entregue el porcentaje en escala 0–100 (`45.0`)
  queda fuera del intervalo y la salida es `$0.00`, no 1.000,00.
- **«Al menos tres años» es `años ≥ 3`, no `años > 3`.** Con un `integer` de años cumplidos la
  frontera no tiene céntimos: los casos 12 a 16 prueban 0, 2, 3, 4 y −1, y solo 3 y 4 pasan.
- **La inversión máxima computable es un tope de la base, no de la deducción.** El art. 8.3 dice que
  la inversión máxima del proyecto «que es computable para la aplicación de la deducción» es la suma
  de los tres importes: el 20 % se aplica **después**, sobre la cantidad ya acotada. El caso 27 es el
  que separa las dos lecturas: con `V = 100.000,00` y `MCI = 10.000,00`, acotar la base da
  `20 % × 10.000,00 = 2.000,00`, mientras que aplicar el 20 % primero y acotar después daría
  `min(20.000,00 ; 10.000,00) = 10.000,00`.
- **Los tres componentes se suman en `decimal` y se convierten a `money` una sola vez** (ADR 003
  §3.d.1 y nota de redondeo de la especificación congelada). El caso 21 usa una entrada decimal
  (`0,33` personas/año) porque la ley habla de «personas/año regulados en la normativa laboral», que
  no es un número entero: `0,33 × 100.000 = 33.000,00`.
- **Cada componente tiene su propia cuantía y no hay tope por componente**: 100.000 euros por
  persona/año, 50.000 por contrato con autónomo económicamente dependiente y 50.000 por alta de
  familiar colaborador (art. 8.3). Los casos 17, 18 y 19 aíslan cada uno con la misma base de
  40.000,00, y el caso 20 da los tres a la vez (`400.000,00`).
- **Sin creación de empleo no hay inversión computable.** El art. 8.3 abre con «La aplicación de
  esta deducción **requerirá** que las sociedades … incrementen … la plantilla …, y/o … el número de
  contratos …, y/o … el número de personas que se incorporen …»: si los tres incrementos son cero no
  se cumple el requisito y, además, la inversión máxima computable suma cero. El caso 22 fija el
  resultado `$0.00` con una inversión de 40.000,00, que es el resultado que dan las dos lecturas a la
  vez, y por eso no distingue entre «puerta» y «tope»: el BOE las hace coincidir.
- **Frontera del tope de 10.000 euros traducida a la base que lo produce.** Como el tope no es un
  tramo sino el techo del producto, sus tres puntos se escriben en la inversión: `10.000 ÷ 0,20 =
  50.000,00`. Con importes de dos decimales, `u − 0,01` es `49.999,95` (da 9.999,99), `u` es
  `50.000,00` (da 10.000,00) y `u + 0,01` es `50.000,01`, cuyo producto exacto `10.000,002` el tope
  absorbe en 10.000,00. El caso 32 añade un valor muy por encima. El tope se aplica sobre el producto
  exacto en `decimal` (`Decimal.min`), no sobre un producto ya redondeado a `money`: de ahí que el
  caso 31 dé 10.000,00 y no 10.000,01.
- **Un solo redondeo, al céntimo más próximo y mitad alejándose de cero**
  (`src/core/fiscal_types.catala_en.md` §4). El 20 % de un importe de dos decimales nunca cae en el
  medio céntimo exacto —el tercer decimal de `0,20 × céntimos` es siempre par, porque `2n` es par—,
  así que lo que se prueba es el tercer decimal: baja con 4 (`12.345,67 × 0,20 = 2.469,134` →
  **2.469,13**, caso 40) y sube con 6 (`12.345,68 × 0,20 = 2.469,136` → **2.469,14**, caso 41;
  `999,99 × 0,20 = 199,998` → **200,00**, caso 38; `3.333,33 × 0,20 = 666,666` → **666,67**, caso
  39). Los casos 34 a 37 fijan el suelo de los céntimos sueltos: `0,01 × 0,20 = 0,002` → 0,00,
  `0,02 × 0,20 = 0,004` → 0,00, `0,03 × 0,20 = 0,006` → 0,01 y `0,05 × 0,20 = 0,010` → 0,01.
- **El suelo de `$0` es de la deducción, no de la base.** Una cantidad invertida negativa es un dato
  fuera de dominio del llamador (ADR 003 §4.4) y el *scope* se limita a no devolver una deducción
  negativa (ADR 003 §4.1). Los casos 45 y 46 lo fijan con importes negativos literales; los casos 47
  y 48 lo fijan por el lado de la inversión computable, que también puede salir negativa
  (`−1,0 × 100.000 = −100.000,00`) y deja el `$0.00` en la salida.
- **La certificación del art. 8.5 es una puerta.** «Para la práctica de la deducción … **será
  necesario** obtener una certificación expedida por la entidad»: sin ella no hay deducción aunque la
  inversión y los incrementos de empleo sean correctos. Los casos 42 y 43 lo prueban con una
  inversión pequeña y con una ya topada, para que el `$0.00` no dependa del importe.
- **El artículo no tiene escala, ni cadena de excepciones, ni divisores, ni listas, ni fechas.** No
  hay tabla de tramos autonómicos ni columna «Cuota íntegra» que cerrar (las fronteras de la escala
  de Castilla y León son de `castileandleon_scale`), ni dos `label` que se hagan prevalecer sobre
  otro, ni un divisor que proteger con `Integer.max of (n, 1)`, ni listas de contribuyentes o hijos,
  ni fechas. Por eso los puntos del encargo sobre los tramos de la escala, la coherencia de la columna
  de cuota y la cadena de excepciones no tienen objeto en este ticket, y de las cuatro clases de
  entrada de `scripts/check_boundaries.py` solo se declara y se cubre `negative_money`
  (`zero_divisor_fields` está vacío en el backlog).

## 4. Frontera del porcentaje de capital adquirido (art. 8.2): 0,5 % y 45 %

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Below_Minimum:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Below_Minimum:
  # Art. 8.2: «por importe mínimo del 0,5 % … del capital de la sociedad». Con 0,49 % no se alcanza
  # el mínimo y no hay deducción, aunque la inversión y el empleo sean correctos.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.0049
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_At_Minimum:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_At_Minimum:
  # Frontera inferior inclusiva: exactamente el 0,5 % sí da derecho. 5.000,00 × 20 % = 1.000,00.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.005
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Above_Minimum:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Above_Minimum:
  # 0,51 %: por encima del mínimo. 5.000,00 × 20 % = 1.000,00, igual que en el mínimo.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.0051
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Below_Maximum:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Below_Maximum:
  # 44,99 %: por debajo del máximo del 45 %. 5.000,00 × 20 % = 1.000,00.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.4499
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_At_Maximum:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_At_Maximum:
  # Frontera superior inclusiva: «máximo del 45 %» admite exactamente el 45,00 %.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.45
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Above_Maximum:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Above_Maximum:
  # 45,01 % supera el máximo del art. 8.2 y anula la deducción.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.4501
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Zero:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Zero:
  # El 0 % no llega al mínimo del 0,5 %: es el primer punto del intervalo por el lado bajo.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.0
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_One_Hundred:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_One_Hundred:
  # El 100 % del capital queda muy por encima del 45 % del art. 8.2.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 1.0
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Negative:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Negative:
  # Un porcentaje negativo es un dato fuera de dominio del llamador y queda fuera del intervalo
  # [0,5 ; 45] por el lado bajo.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals -0.005
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Zero_To_Hundred_Scale:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Pct_Zero_To_Hundred_Scale:
  # Calibración de unidades (ADR 003 §3.e.2 y §3.a): el porcentaje es una fracción en [0, 1], así
  # que `45.0` no es el 45 % sino 4.500 %. Queda por encima del máximo del art. 8.2 y la salida es
  # $0.00; si alguien leyera la entrada en escala 0-100, este caso daría 1.000,00 y sería el aviso
  # de que los dos lados del contrato no hablan de la misma unidad.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 45.0
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
## 5. Frontera del período de mantenimiento (art. 8.2): «al menos tres años»

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Years_Zero:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Years_Zero:
  # Art. 8.2: «que se mantengan en el patrimonio del adquirente al menos tres años». Cero años no
  # llega al mínimo.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 0
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Years_Two:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Years_Two:
  # Dos años, el año inmediatamente anterior a la frontera: sin deducción.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 2
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Years_Three:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Years_Three:
  # «Al menos tres años» incluye exactamente tres: 5.000,00 × 20 % = 1.000,00.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Years_Four:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Years_Four:
  # Cuatro años, por encima de la frontera: la deducción no varía con el exceso.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 4
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Years_Negative:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Years_Negative:
  # Un período de mantenimiento negativo es un dato fuera de dominio: no acredita los tres años.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals -1
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```

## 6. La inversión máxima computable (art. 8.3)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Person_Year_Only:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Person_Year_Only:
  # Art. 8.3: «100.000 euros por cada incremento de una persona/año en la plantilla».
  # MCI = 100.000 × 1,0 = 100.000,00 > 40.000,00 invertidos → DI = 40.000,00 → 8.000,00.
  definition result.investment_amount equals $40,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $8,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Dependent_Contracts_Only:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Dependent_Contracts_Only:
  # «50.000 euros por cada contrato con trabajadores autónomos económicamente dependientes».
  # MCI = 50.000 × 1 = 50.000,00 > 40.000,00 → DI = 40.000,00 → 8.000,00. La misma base que el
  # caso anterior con otro componente: las tres cuantías son independientes.
  definition result.investment_amount equals $40,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $8,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Family_Collaborators_Only:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Family_Collaborators_Only:
  # «50.000 euros por cada alta de trabajadores por cuenta propia que tengan el carácter de
  # familiares colaboradores». MCI = 50.000 × 1 = 50.000,00 → DI = 40.000,00 → 8.000,00.
  definition result.investment_amount equals $40,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 1
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $8,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Sum_Of_Three:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Sum_Of_Three:
  # «será la que resulte de sumar los siguientes importes»:
  # 100.000 × 1,5 = 150.000,00; 50.000 × 2 = 100.000,00; 50.000 × 3 = 150.000,00;
  # MCI = 150.000,00 + 100.000,00 + 150.000,00 = 400.000,00 > 30.000,00 → DI = 30.000,00 →
  # 30.000,00 × 20 % = 6.000,00.
  definition result.investment_amount equals $30,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.5
  definition result.dependent_self_employed_contracts equals 2
  definition result.family_collaborator_registrations equals 3
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $6,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Fractional_Person_Years:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Fractional_Person_Years:
  # Las personas/año son decimales («en términos de personas/año regulados en la normativa
  # laboral»): MCI = 100.000 × 0,33 = 33.000,00 < 40.000,00 → DI = 33.000,00 →
  # 33.000,00 × 20 % = 6.600,00.
  definition result.investment_amount equals $40,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.33
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $6,600.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Zero_No_Employment:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Zero_No_Employment:
  # Art. 8.3: «La aplicación de esta deducción requerirá que las sociedades … incrementen …».
  # Sin ninguno de los tres incrementos no hay inversión computable (0 + 0 + 0 = 0,00) y tampoco
  # se cumple el requisito de creación de empleo: la deducción es $0.00 con 40.000,00 invertidos.
  definition result.investment_amount equals $40,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Below:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Below:
  # Inversión por debajo de lo computable: con MCI = 100.000 × 0,25 = 25.000,00 y una inversión de
  # 12.500,00 manda la inversión → 12.500,00 × 20 % = 2.500,00.
  definition result.investment_amount equals $12,500.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.25
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Boundary_Below:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Boundary_Below:
  # MCI = 100.000 × 0,25 = 25.000,00. Con 24.999,99 invertidos (u − 0,01) manda la inversión:
  # 24.999,99 × 20 % = 4.999,998 → 5.000,00 en el único redondeo de la salida.
  definition result.investment_amount equals $24,999.99
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.25
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Boundary_At:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Boundary_At:
  # En la frontera exacta, inversión = MCI = 25.000,00: 25.000,00 × 20 % = 5.000,00.
  definition result.investment_amount equals $25,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.25
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Boundary_Above:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Boundary_Above:
  # Por encima de la frontera (u + 0,01 = 25.000,01) el exceso no computa: DI = 25.000,00 y la
  # salida es la misma que en `u`, 5.000,00, pese a los 0,01 de más.
  definition result.investment_amount equals $25,000.01
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.25
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Bites_Before_Rate:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Bites_Before_Rate:
  # Caso que separa las dos lecturas del art. 8.3. Con 0,1 personas/año, MCI = 10.000,00 y la
  # inversión es 100.000,00. Acotar la base antes del tipo da 10.000,00 × 20 % = 2.000,00; aplicar
  # el 20 % primero y acotar después daría min(20.000,00 ; 10.000,00) = 10.000,00. El texto dice
  # «la inversión máxima … que es computable», así que el tope es de la base: 2.000,00.
  definition result.investment_amount equals $100,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.1
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Half_Person_Year:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Max_Computable_Half_Person_Year:
  # MCI = 100.000 × 0,5 = 50.000,00 y la inversión es 60.000,00 → DI = 50.000,00 →
  # 50.000,00 × 20 % = 10.000,00, que coincide con el tope del art. 8.2 sin superarlo.
  definition result.investment_amount equals $60,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.5
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $10,000.00
```

## 7. Frontera del tope de 10.000 euros (art. 8.2)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Cap_Below:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Cap_Below:
  # «El importe máximo de la deducción será de 10.000 euros». En la base que produce el tope,
  # 10.000 ÷ 0,20 = 50.000,00, el punto u − 0,01 es 49.999,95 → 9.999,990 → 9.999,99.
  definition result.investment_amount equals $49,999.95
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $9,999.99
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Cap_At:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Cap_At:
  # u = 50.000,00 invertidos → 50.000,00 × 20 % = 10.000,000, exactamente el tope.
  definition result.investment_amount equals $50,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Cap_Above:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Cap_Above:
  # u + 0,01 = 50.000,01 → 10.000,002, que el tope absorbe en 10.000,00. El tope se compara con
  # el producto exacto en `decimal` y no con un producto redondeado antes: si se redondeara
  # primero saldría 10.000,01 y se estaría dando una deducción por encima del máximo legal.
  definition result.investment_amount equals $50,000.01
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Cap_Way_Above:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Cap_Way_Above:
  # Muy por encima: MCI = 150.000,00 acota la base, 150.000,00 × 20 % = 30.000,00 y el tope lo
  # deja en 10.000,00.
  definition result.investment_amount equals $500,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $10,000.00
```

## 8. El tipo del 20 % (art. 8.1) y el redondeo único

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Plain:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Plain:
  # Art. 8.1: «podrán deducirse el 20% de las cantidades invertidas durante el ejercicio».
  # 5.000,00 × 20 % = 1.000,00, sin topes ni redondeo apreciable.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_One_Cent:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_One_Cent:
  # Frontera baja del importe: 0,01 × 20 % = 0,002 → 0,00.
  definition result.investment_amount equals $0.01
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Two_Cents:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Two_Cents:
  # 0,02 × 20 % = 0,004 → 0,00: por debajo del medio céntimo.
  definition result.investment_amount equals $0.02
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Three_Cents:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Three_Cents:
  # 0,03 × 20 % = 0,006 → 0,01: por encima del medio céntimo sube a un céntimo.
  definition result.investment_amount equals $0.03
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Five_Cents:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Five_Cents:
  # 0,05 × 20 % = 0,010 exacto: un céntimo sin redondeo.
  definition result.investment_amount equals $0.05
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Crosses_Euro:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Crosses_Euro:
  # 999,99 × 20 % = 199,998 → 200,00: el redondeo cruza el euro entero.
  definition result.investment_amount equals $999.99
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Thousandth_Up:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Thousandth_Up:
  # 3.333,33 × 20 % = 666,666 → 666,67 (tercer decimal 6, sube).
  definition result.investment_amount equals $3,333.33
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $666.67
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Thousandth_Down:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Thousandth_Down:
  # 12.345,67 × 20 % = 2.469,134 → 2.469,13 (tercer decimal 4, baja). Truncar a céntimos daría lo
  # mismo aquí, pero no en el caso siguiente.
  definition result.investment_amount equals $12,345.67
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $2,469.13
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Thousandth_Up_Two:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Rate_Thousandth_Up_Two:
  # 12.345,68 × 20 % = 2.469,136 → 2.469,14. Un truncamiento daría 2.469,13: este caso separa el
  # redondeo al céntimo más próximo del truncamiento.
  definition result.investment_amount equals $12,345.68
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $2,469.14
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Zero_Investment_Zero:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Zero_Investment_Zero:
  # Frontera inferior del importe con todas las puertas abiertas: 0,00 × 20 % = 0,00.
  definition result.investment_amount equals $0.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```

## 9. Las puertas booleanas: certificación (art. 8.5) y condiciones del apartado 4 (art. 8.4)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Certificate_Missing:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Certificate_Missing:
  # Art. 8.5: «será necesario obtener una certificación expedida por la entidad». Sin ella, la
  # inversión de 5.000,00 que daría 1.000,00 no produce deducción.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals false
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Certificate_Missing_Capped_Investment:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Certificate_Missing_Capped_Investment:
  # La certificación cierra la deducción también cuando la base ya está topada: con 500.000,00
  # invertidos, que sin la puerta darían el máximo de 10.000,00, la salida es $0.00.
  definition result.investment_amount equals $500,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals false
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Holding_Company_Requirements_Not_Met:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Holding_Company_Requirements_Not_Met:
  # Art. 8.4 y su letra b), que remite al 8.3: la adquisición en una sociedad cuyo único objeto
  # social es aportar capital solo da derecho si se cumplen las condiciones de las letras a) y b).
  # La especificación congelada no trae entrada que distinga a la sociedad de aportación de la
  # sociedad operativa, así que este booleano es la única vía por la que el llamador acredita el
  # apartado 4, y con él a `false` la deducción es $0.00 aunque la inversión sea de 5.000,00. La
  # duda sobre las sociedades del apartado 1 está cerrada por ADR 007 §11 (el precedente de
  # `landlord_requirements_met`): el booleano significa «se cumplen las condiciones del 8.4, o no
  # son exigibles porque la sociedad no es de aportación de capital», el llamador entrega `true`
  # cuando el apartado 4 no se aplica y `false` solo cuando se aplica y se incumple; el caso, por
  # tanto, se queda como está.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals false
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```

## 10. Clase de entrada `negative_money`: importes negativos literales

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Negative_Investment:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Negative_Investment:
  # Importe negativo literal en la cantidad invertida: −5.000,00 × 20 % = −1.000,00, y una
  # deducción en cuota no puede ser negativa (ADR 003 §4.1) → $0.00.
  definition result.investment_amount equals -$5,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Negative_Investment_Cent:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Negative_Investment_Cent:
  # Un solo céntimo negativo: −0,01 × 20 % = −0,002, que el suelo de la deducción deja en $0.00.
  definition result.investment_amount equals -$0.01
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Negative_Person_Years:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Negative_Person_Years:
  # Un incremento de plantilla negativo es un dato fuera de dominio: MCI = 100.000 × (−1,0) =
  # −100.000,00, la base computable queda por debajo de cero y la deducción se acota en $0.00.
  definition result.investment_amount equals $5,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals -1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Negative_Investment_And_Person_Years:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_Oracle_CastileAndLeon_Entrepreneurship_Deduction_Negative_Investment_And_Person_Years:
  # Las dos entradas negativas a la vez: DI = min(−5.000,00 ; −100.000,00) = −100.000,00 y el
  # suelo de la deducción deja la salida en $0.00, sin importe negativo ni `Conflict`.
  definition result.investment_amount equals -$5,000.00
  definition result.acquired_capital_percentage equals 0.10
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals -1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```

## 11. Lo que este artículo no tiene

- **No hay escala autonómica.** El artículo 8 no contiene tabla de tramos ni columna «Cuota
  íntegra»: las fronteras de la escala de Castilla y León y la coherencia de la columna de cuota del
  cuadro del BOE son del ticket `castileandleon_scale`, y aquí no hay nada que comprobar en ese
  sentido (ADR 003 §1.2 no tiene objeto).
- **No hay cadena de excepciones.** El único `label`/`exception` concebible en este bloque sería un
  conflicto entre el apartado 1 y el apartado 4, y el propio texto lo resuelve con un «también será
  de aplicación» que amplía el supuesto en lugar de excluirlo: no hay dos `label` en prelación que
  probar, y el módulo no debe necesitar `not (…)` para silenciar ningún `Conflict`
  (`AGENTS.md` §1.2).
- **No hay divisores, listas ni fechas** en la interfaz congelada, así que `zero_divisor` (el backlog
  deja `zero_divisor_fields` vacío), `empty_and_singleton_list` y `boundary_dates` no aplican a este
  ticket; la única clase declarada, `negative_money`, se cubre en la sección 10 con importes
  negativos literales.
- **La pérdida posterior del derecho no es una salida de este *scope*.** El art. 10.3.d) obliga a
  sumar a la cuota líquida autonómica del ejercicio en que se incumplen los requisitos las cantidades
  indebidamente deducidas más los intereses de demora del art. 26.6 de la Ley 58/2003. Que los tres
  años de mantenimiento o la plantilla se respeten es un hecho que el llamador acredita
  (`holding_period_years` y la certificación del 8.5); la reversión se modela fuera de aquí.
- **El límite de renta del art. 10.1 no entra.** La deducción por emprendimiento está exceptuada de
  ese límite y el *scope* no recibe base imponible ni renta del contribuyente: no hay caso que
  escribir.
