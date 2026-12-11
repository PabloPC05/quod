> Using Madrid_education_deductions

# Tests (Oracle) — W2-M-11 Deducción por gastos educativos y por cuidado de hijos menores de tres años, mayores dependientes y personas con discapacidad (arts. 11 y 11 bis)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, norma
`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), artículos 11, 11 bis y
18.2. No se ha leído ni ejecutado el módulo del Coder ni sus tests: si algún caso falla, el
hallazgo es que la implementación (o la `catala-metadata` congelada) no reproduce el BOE, y se
escala con el cierre JSON.

## Texto de partida (cita literal)

- Art. 11.1: «Los contribuyentes podrán deducir los porcentajes que se indican en el apartado 3 de
  los gastos educativos a que se refiere el apartado siguiente, originados durante el período
  impositivo por los hijos o descendientes por los que tengan derecho al mínimo por descendientes
  regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de
  las Personas Físicas, y de modificación parcial de las leyes de los Impuestos sobre Sociedades,
  sobre la Renta de No Residentes y sobre el Patrimonio.»
- Art. 11.2, párrafo primero: «La base de deducción estará constituida por las cantidades
  satisfechas por los conceptos de escolaridad y adquisición de vestuario de uso exclusivo escolar
  de los hijos o descendientes durante las etapas correspondientes a la Educación Infantil, la
  Educación Básica Obligatoria y la Formación Profesional Básica, a que se refieren los artículos
  3.3, 3.10, 4 y 14.1 de la Ley Orgánica 2/2006, de 3 de mayo, de Educación, así como por la
  enseñanza de idiomas, tanto si esta se imparte como actividad extraescolar como si tiene el
  carácter de educación de régimen especial.»
- Art. 11.2, párrafo primero, última frase: «En el caso de hijos o descendientes que estén
  escolarizados en el primer ciclo de Educación Infantil a que se refiere el artículo 14.1 de la
  Ley Orgánica 2/2006, de 3 de mayo, de Educación, la base de deducción estará constituida
  exclusivamente por las cantidades satisfechas por el concepto de escolaridad que no se abonen
  mediante precios públicos ni mediante precios privados autorizados por la Administración.»
- Art. 11.2, párrafo segundo: «La base de deducción se minorará en el importe de las becas y ayudas
  obtenidas de la Comunidad de Madrid o de cualquier otra Administración Pública que cubran todos o
  parte de los gastos citados.»
- Art. 11.3: «Los porcentajes de deducción aplicables serán los siguientes: a) El 15 por ciento de
  los gastos de escolaridad y de enseñanza de idiomas. b) El 5 por ciento de los gastos de
  adquisición de vestuario de uso exclusivo escolar.»
- Art. 11.4, párrafo primero: «La cantidad a deducir no excederá de 412,40 euros por cada uno de los
  hijos o descendientes que generen el derecho a la deducción. En el caso de que el contribuyente
  tuviese derecho a practicar deducción por gastos de escolaridad, el límite anterior se elevará a
  927,90 euros por cada uno de los hijos o descendientes.»
- Art. 11.4, párrafo segundo: «En el caso de hijos o descendientes que cursen durante el ejercicio
  estudios del primer ciclo de Educación Infantil el límite al que se refiere el párrafo anterior
  será de 1.031 euros por cada uno de ellos.»
- Art. 11.5: «Solo tendrán derecho a practicar la deducción los padres o ascendientes que convivan
  con sus hijos o descendientes escolarizados. Cuando un hijo o descendiente conviva con ambos
  padres o ascendientes, el importe de la deducción se prorrateará por partes iguales en la
  declaración de cada uno de ellos, en caso de que optaran por tributación individual.»
- Art. 11 bis.1, párrafo primero: «Los contribuyentes que tengan contratada a una persona por la que
  se efectúen cotizaciones por el Sistema Especial de Empleados de Hogar del Régimen General de la
  Seguridad Social podrán deducir, en las condiciones establecidas en el presente artículo, el 25
  por ciento de las cuotas ingresadas por tales cotizaciones, con el límite de deducción de 463,95
  euros anuales.»
- Art. 11 bis.1, párrafo segundo: «En el caso de contribuyentes que sean titulares de una familia
  numerosa la deducción será del 40 por ciento de las cuotas ingresadas, con el límite de deducción
  de 618,60 euros anuales.»
- Art. 18.2: «Solo tendrán derecho a la aplicación de las deducciones establecidas en los artículos
  10, 10 bis, 10 ter, 11, 11 bis, 13, y 13 bis aquellos contribuyentes cuya base imponible,
  entendiendo como tal la suma de la base imponible general y la del ahorro, junto con la
  correspondiente al resto de miembros de su unidad familiar, no supere la cantidad en euros
  resultante de multiplicar por 30.930 el número de miembros de dicha unidad familiar.»

Contraste con el Manual práctico de Renta 2025 (ADR 004 §6), apartado de deducciones autonómicas de
la Comunidad de Madrid, «Por gastos educativos»: el Manual formula los tres topes por hijo como
«412,40 € por cada hijo o descendiente cuando la deducción se aplique por gastos de enseñanza de
idiomas y/o por adquisición de vestuario de uso exclusivo escolar; 927,90 € por cada hijo o
descendiente cuando exista derecho a deducir, además de por los gastos anteriores o exclusivamente,
por gastos de escolaridad; 1.031 € por cada hijo o descendiente que curse durante el ejercicio
estudios del primer ciclo de Educación Infantil y cuyos gastos den derecho a esta deducción». El
Manual confirma así que los tres topes se eligen por hijo y que el de 1.031 euros **sustituye** a
los otros dos en el primer ciclo, que es la lectura de «el límite al que se refiere el párrafo
anterior será de 1.031 euros». No añade ningún tope ni porcentaje adicional a los del BOE.

## Cuentas a mano

Todo el cálculo es una cadena de productos y una división, así que se arrastra en `decimal` y se
convierte a `money` una sola vez, en el último paso (ADR 003 §3.d.1: al céntimo más próximo, mitad
al alza; ADR 004 §7). Los topes son importes legales y se comparan en `decimal` sobre el importe
exacto, nunca después de redondear.

### Art. 11 — composición de la base por hijo

La deducción por hijo es `15 % × escolaridad e idiomas + 5 % × vestuario`, con dos precisiones del
art. 11.2:

1. **Primer ciclo de Educación Infantil:** la base es «exclusivamente» la escolaridad, de modo que
   el vestuario y la enseñanza de idiomas quedan fuera de la base de ese hijo y el 5 % no se aplica
   (`5 % × $0`). El contrato congelado tiene un solo campo para
   escolaridad e idiomas, así que el llamador pasa ahí solo la escolaridad del hijo de primer ciclo;
   un importe de idiomas mezclado no es distinguible y el módulo lo trataría como escolaridad.
2. **Becas y ayudas:** minoran la base. El contrato congelado tiene un solo importe de becas para
   todo el hijo y el art. 11.2 no reparte esa minoración entre los dos conceptos; el Oracle adopta
   la lectura del Manual (ejemplo de beca parcial: «si se pagan 2.000 € de escolaridad y se recibe
   una ayuda pública de 500 € para ese gasto, la base se reduce a 1.500 €»), es decir, la beca
   consume primero la escolaridad y, si la supera, el exceso consume el vestuario. Queda como duda
   abierta en el cierre porque el texto no lo dice expresamente.

| Caso | Cadena exacta | `money` |
| :--- | :--- | ---: |
| escolaridad 1.000,00, sin vestuario | 0,15 × 1.000,00 = 150,00 | $150.00 |
| solo vestuario 1.000,00 | 0,05 × 1.000,00 = 50,00 (no 150,00) | $50.00 |
| 1.000,00 + 1.000,00 | 150,00 + 50,00 = 200,00 | $200.00 |
| beca 400,00 sobre escolaridad 1.000,00 | 0,15 × 600,00 = 90,00 | $90.00 |
| beca 1.500,00 sobre 1.000,00 + 1.000,00 | escolaridad 0; vestuario 1.000,00 − 500,00 = 500,00; 0,05 × 500,00 = 25,00 | $25.00 |
| beca 2.000,00 sobre 1.000,00 + 1.000,00 | base 0 por los dos conceptos | $0.00 |
| primer ciclo, 1.000,00 + 1.000,00 | 0,15 × 1.000,00 = 150,00 (vestuario fuera) | $150.00 |
| primer ciclo, solo vestuario 5.000,00 | base 0 (vestuario fuera) | $0.00 |
| primer ciclo, 2.000,00 con beca 500,00 | 0,15 × 1.500,00 = 225,00 | $225.00 |

### Art. 11.4 — los tres topes por hijo

El tope se aplica al importe del hijo **antes** del prorrateo del art. 11.5: el art. 11.4 habla de
«la cantidad a deducir … por cada uno de los hijos» y el 11.5 dice que «el importe de la deducción
se prorrateará». Un módulo que prorratee primero y tope después duplica el máximo por hijo.

**Tope de 412,40 (hijo sin gastos de escolaridad).** Se alcanza cuando el 5 % del vestuario llega a
412,40, es decir con 412,40 ÷ 0,05 = **8.248,00 euros exactos**.

| Vestuario | 5 % exacto | `money` | Efecto del tope |
| ---: | ---: | ---: | :--- |
| 8.247,80 | 412,390 | $412.39 | **un céntimo por debajo del tope** |
| 8.248,00 | 412,400 | $412.40 | **tope exacto** |
| 8.248,01 | 412,4005 | $412.40 | el tope recorta 0,0005 |
| 8.248,20 | 412,410 | $412.40 | el tope recorta 0,010 (teórico 412,41) |
| 20.000,00 | 1.000,000 | $412.40 | el tope recorta 587,60 |

**Tope de 927,90 (hijo con gastos de escolaridad).** Se alcanza con 927,90 ÷ 0,15 = **6.186,00
euros exactos**.

| Escolaridad | 15 % exacto | `money` | Efecto del tope |
| ---: | ---: | ---: | :--- |
| 3.000,00 | 450,000 | $450.00 | el tope no aplica (y con el de 412,40 sí aplicaría) |
| 6.185,90 | 927,885 | $927.89 | **un céntimo por debajo del tope por el lado del redondeo** |
| 6.186,00 | 927,900 | $927.90 | **tope exacto** |
| 6.186,01 | 927,9015 | $927.90 | el tope recorta 0,0015 |
| 6.186,07 | 927,9105 | $927.90 | el tope recorta 0,0105 (teórico 927,91) |
| 10.000,00 | 1.500,000 | $927.90 | el tope recorta 572,10 |

**Tope de 1.031,00 (primer ciclo de Educación Infantil).** 1.031,00 ÷ 0,15 = 6.873,333… no es un
importe con dos decimales, así que el tope y el redondeo se cruzan: el primer importe cuyo 15 %
redondea a 1.031,00 es 6.873,30 (1.030,995) y el primero que el tope recorta de verdad es 6.873,34
(1.031,001).

| Escolaridad (primer ciclo) | 15 % exacto | `money` | Efecto del tope |
| ---: | ---: | ---: | :--- |
| 6.873,29 | 1.030,9935 | $1,030.99 | **un céntimo por debajo del tope** |
| 6.873,30 | 1.030,995 | $1,031.00 | el redondeo ya llega al tope |
| 6.873,34 | 1.031,001 | $1,031.00 | el tope recorta 0,001 |
| 6.873,40 | 1.031,010 | $1,031.00 | el tope recorta 0,010 (teórico 1.031,01) |
| 10.000,00 | 1.500,000 | $1,031.00 | el tope recorta 469,00 |

### Art. 11.5 — prorrateo

El reparto es `importe del hijo ÷ contribuyentes` en `decimal`, y la suma de los hijos se redondea
una sola vez al final (ADR 003 §3.c.1 y §3.d.1). La fracción de céntimo aparece al dividir por 3, 7
u otro divisor que no corte el céntimo, o cuando el producto del 15 % y el 5 % deja cola.

| Caso | Cadena exacta | Un solo redondeo (correcto) | Redondeo por hijo (prohibido) |
| :--- | :--- | ---: | ---: |
| 1.000,00 entre 2 | 150,00 ÷ 2 = 75,00 | $75.00 | $75.00 |
| 1.000,00 entre 3 | 150,00 ÷ 3 = 50,00 | $50.00 | $50.00 |
| 1.000,00 entre 7 | 150,00 ÷ 7 = 21,428571… | $21.43 | $21.43 |
| 1,10 entre 2 | 0,165 ÷ 2 = 0,0825 | **$0.08** | **$0.09** (0,165 → 0,17 → ÷ 2) |
| 10.000,00 entre 2 | tope 927,90 ÷ 2 = 463,95 | **$463.95** | **$750.00** si se reparte antes del tope |
| 10.000,00 (1 cotitular) + 10.000,00 (3) | 927,90 + 309,30 | $1,237.20 | $1,237.20 |
| 0,03 + 0,03 (dos hijos) | 0,0045 + 0,0045 = 0,009 | **$0.01** | **$0.00** (0,0045 → 0,00 cada uno) |

`taxpayers_sharing_deduction = 0` no es un supuesto regulado (el art. 11.5 reparte entre «ambos
padres o ascendientes», es decir, entre uno o más), pero es el divisor que hay que blindar antes de
dividir: el repositorio lo resuelve con `Integer.max of (…, 1)` —como `Minimo_personal`,
`Galicia_birth_deduction` y `Madrid_birth_and_adoption_deductions`— y por eso el importe con
divisor 0 (o negativo) es el íntegro del hijo.

### Art. 11 bis.1 — 25 % y 40 % con sus dos límites

**25 %, límite 463,95.** Se alcanza con 463,95 ÷ 0,25 = **1.855,80 euros exactos**.

| Cuotas ingresadas | 25 % exacto | `money` | Efecto del límite |
| ---: | ---: | ---: | :--- |
| 0,00 | 0 | $0.00 | nada que deducir |
| 0,01 | 0,0025 | $0.00 | por debajo del céntimo |
| 0,02 | 0,0050 | $0.01 | mitad exacta, al alza |
| 0,10 | 0,0250 | $0.03 | mitad exacta, al alza |
| 1.000,00 | 250,00 | $250.00 | límite no aplica |
| 1.855,75 | 463,9375 | $463.94 | **un céntimo por debajo del límite** |
| 1.855,79 | 463,9475 | $463.95 | el redondeo ya llega al límite |
| 1.855,80 | 463,9500 | $463.95 | **límite exacto** |
| 1.855,81 | 463,9525 | $463.95 | el límite recorta 0,0025 |
| 1.855,84 | 463,9600 | $463.95 | el límite recorta 0,010 (teórico 463,96) |
| 10.000,00 | 2.500,00 | $463.95 | el límite recorta 2.036,05 |

**40 %, límite 618,60 (titular de familia numerosa).** Se alcanza con 618,60 ÷ 0,40 = **1.546,50
euros exactos**.

| Cuotas ingresadas | 40 % exacto | `money` | Efecto del límite |
| ---: | ---: | ---: | :--- |
| 0,00 | 0 | $0.00 | nada que deducir |
| 0,01 | 0,004 | $0.00 | por debajo del céntimo |
| 0,02 | 0,008 | $0.01 | al alza por exceso de 0,002 |
| 0,03 | 0,012 | $0.01 | a la baja por defecto de 0,002 |
| 1.000,00 | 400,00 | $400.00 | límite no aplica |
| 1.546,40 | 618,560 | $618.56 | **cuatro céntimos por debajo del límite** |
| 1.546,47 | 618,588 | $618.59 | un céntimo por debajo del límite |
| 1.546,49 | 618,596 | $618.60 | el redondeo ya llega al límite |
| 1.546,50 | 618,600 | $618.60 | **límite exacto** |
| 1.546,52 | 618,608 | $618.60 | el límite recorta 0,008 (teórico 618,61) |
| 10.000,00 | 4.000,00 | $618.60 | el límite recorta 3.381,40 |

El 40 % no puede caer exactamente en medio céntimo con una entrada de dos decimales: 0,40 × n
céntimos = 0,4n céntimos, cuya parte fraccionaria es siempre 0, 0,2, 0,4, 0,6 u 0,8. Por eso sus
fronteras de redondeo se prueban con un céntimo a cada lado (0,02 → $0.01 y 0,01 → $0.00) y no con
una mitad exacta, a diferencia del 25 %, del 15 % y del 5 % (0,02 → 0,005; 0,10 → 0,015 y
0,10 → 0,005, todas alcanzables).

## Fronteras de los umbrales del backlog

| Umbral | `u−0,01` | `u` | `u+0,01` |
| :--- | :--- | :--- | :--- |
| $412.40 | vestuario 8.247,80 → 412,390 → $412.39 | vestuario 8.248,00 → 412,400 → $412.40 | vestuario 8.248,20 → 412,410 → $412.40 (teórico 412,41) |
| $927.90 | escolaridad 6.185,90 → 927,885 → $927.89 | escolaridad 6.186,00 → 927,900 → $927.90 | escolaridad 6.186,07 → 927,9105 → $927.90 (teórico 927,91) |
| $1,031.00 | primer ciclo 6.873,29 → 1.030,9935 → $1,030.99 | primer ciclo 6.873,30 → 1.030,995 → $1,031.00 | primer ciclo 6.873,40 → 1.031,010 → $1,031.00 (teórico 1.031,01) |
| $463.95 | cuotas 1.855,75 → 463,9375 → $463.94 | cuotas 1.855,80 → 463,9500 → $463.95 | cuotas 1.855,84 → 463,9600 → $463.95 (teórico 463,96) |
| $618.60 | cuotas 1.546,47 → 618,588 → $618.59 | cuotas 1.546,50 → 618,600 → $618.60 | cuotas 1.546,52 → 618,608 → $618.60 (teórico 618,61) |
| $0 | importe 0,00 → $0.00 (sin base) | — | importe 0,01 → $0.00 en el 11 bis (0,0025) y $0.00 en el 11 (0,0015) |
| 15 % | escolaridad 0,09 → 0,0135 → $0.01 | escolaridad 0,10 → 0,0150 → $0.02 (mitad exacta, al alza) | escolaridad 0,11 → 0,0165 → $0.02 |
| 5 % | vestuario 0,09 → 0,0045 → $0.00 | vestuario 0,10 → 0,0050 → $0.01 (mitad exacta, al alza) | vestuario 0,11 → 0,0055 → $0.01 |
| 25 % | cuotas 0,01 → 0,0025 → $0.00 | cuotas 0,02 → 0,0050 → $0.01 (mitad exacta, al alza) | cuotas 0,03 → 0,0075 → $0.01 |
| 40 % | cuotas 0,01 → 0,004 → $0.00 | cuotas 0,02 → 0,008 → $0.01 (el 40 % no da mitades exactas) | cuotas 0,03 → 0,012 → $0.01 |

Los tres topes del art. 11 y los dos límites del art. 11 bis son los `boundary_thresholds` en euros
del ticket; los porcentajes 15 %, 5 %, 25 % y 40 % no son umbrales en euros y se prueban en el
céntimo donde el producto cambia de valor redondeado, que es su frontera real.

## Clases de entrada del ticket

| Clase declarada | Evidencia en este fichero |
| :--- | :--- |
| `zero_divisor` | `taxpayers_sharing_deduction: 0` y `: -1` en el art. 11 (el divisor del 11.5, blindado a 1: importe íntegro del hijo). El art. 11 bis no divide y no tiene divisor propio. |
| `empty_and_singleton_list` | `students equals []` y varias listas de un solo hijo (`[Madrid_education_deductions.MadridStudentEducationExpenses { … }]`), además de listas de dos hijos. |

`negative_money` y `boundary_dates` no son clases declaradas por el ticket, así que no se inventan
casos con esa etiqueta; `boundary_dates` además no tiene dónde aplicarse, porque el contrato
congelado no recibe ninguna fecha. Aun así se prueban importes negativos y el suelo en $0
(ADR 003 §4.1) en `Schooling_Negative`, `Uniform_Negative`,
`Negative_Schooling_Positive_Uniform`, `Contributions_Negative` y `Large_Family_Negative`, porque
los cuatro importes del contrato son `money` y una deducción en cuota nunca puede aumentar la cuota.

## Cadena de excepciones

La `catala-metadata` congelada no declara ningún `label`: el art. 11 y el art. 11 bis no tienen
supuestos excluyentes entre sí, sino condiciones acumulativas y topes que se aplican en un orden. El
orden que impone el texto, y que los casos fijan, es este:

1. **Art. 18.2 (la puerta de fuera):** sin derecho a las deducciones de los arts. 10 a 13 bis, la
   salida es $0 aunque el hijo genere base. Se prueba en los dos `scope` y con base positiva.
2. **Art. 11.2, última frase (primer ciclo):** el supuesto del primer ciclo de Educación Infantil
   **reduce** la base del hijo a la escolaridad; prevalece sobre la composición general del párrafo
   primero (vestuario al 5 % e idiomas al 15 %), no se suma a ella.
3. **Art. 11.4 (los tres topes):** el de 1.031 euros del párrafo segundo sustituye —no incrementa—
   los dos del párrafo primero cuando el hijo cursa el primer ciclo; y entre 412,40 y 927,90 decide
   la existencia de gastos de escolaridad, no el importe total.
4. **Art. 11.5 (prorrateo):** se aplica al importe ya topado, por hijo.
5. **Suelo en $0 (ADR 003 §4.1):** se aplica al final, sobre la deducción ya compuesta; una base
   negativa o una cuota ingresada negativa dan $0, nunca un importe negativo que aumentaría la
   cuota.

En el art. 11 bis el orden es el mismo con dos escalones: art. 18.2, después art. 11 bis.1 —el
párrafo segundo del titular de familia numerosa prevalece sobre el primero: 40 % y 618,60 en lugar
de 25 % y 463,95— y al final el suelo en $0.

## Escala autonómica y columna «cuota íntegra»

El prompt del rol pide además los tramos de la escala autonómica en sus límites y la coherencia de
la columna «cuota íntegra» del cuadro del BOE, pero los arts. 11 y 11 bis de este ticket no
contienen escala ni cuota íntegra: la escala de Madrid es el art. 1 y su ticket es W2-M-01
(`Madrid_regional_gross_tax`), ya cubierto en `test_madrid_regional_gross_tax_oracle.catala_en.md`.
Aquí no se duplica ni se inventa.

Los dos `internal` de la spec (`amount_per_student` y `deduction_amount`) no son aseverables desde
un scope de test: `clerk typecheck` responde que no son salidas declaradas del `scope`. Por eso los
topes, los porcentajes y el prorrateo se fijan por la **salida** de cada escenario.

## Casos — Art. 11 (MadridEducationExpensesDeduction)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Students_Empty_List:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Students_Empty_List:
  # empty_and_singleton_list: sin hijos no hay base, ni tope, ni reparto que aplicar.
  definition result.students equals
      []
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Students_Singleton_Zero_Amounts:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Students_Singleton_Zero_Amounts:
  # empty_and_singleton_list: lista de un solo hijo con los dos importes a $0; 15 % de 0 + 5 % de 0.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Schooling_Only_Fifteen_Percent:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Schooling_Only_Fifteen_Percent:
  # Art. 11.3 a): 15 % de 1.000,00 de escolaridad = 150,00. Tope de 927,90 (hay escolaridad).
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Uniform_Only_Five_Percent:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Uniform_Only_Five_Percent:
  # Art. 11.3 b): el vestuario va al 5 %, no al 15 %. 0,05 × 1.000,00 = 50,00. Un módulo que
  # aplique el 15 % a la base entera devuelve 150,00.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0 -- school_uniform_amount: $1,000.00 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Mixed_Both_Percentages:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Mixed_Both_Percentages:
  # Los dos conceptos en el mismo hijo: 0,15 × 1.000,00 + 0,05 × 1.000,00 = 150,00 + 50,00.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $1,000.00 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_412_40_Below:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_412_40_Below:
  # u−0,01 del tope de 412,40: vestuario 8.247,80 × 5 % = 412,390 → $412.39. El tope no aplica.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0 -- school_uniform_amount: $8,247.80 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $412.39
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_412_40_Exact:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_412_40_Exact:
  # u exacto del tope: 8.248,00 × 5 % = 412,400 = 412,40 (412,40 ÷ 0,05 = 8.248,00).
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0 -- school_uniform_amount: $8,248.00 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $412.40
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_412_40_Above:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_412_40_Above:
  # u+0,01 del tope: vestuario 8.248,01 × 5 % = 412,4005 y el tope recorta a $412.40.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0 -- school_uniform_amount: $8,248.01 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $412.40
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_412_40_Wide:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_412_40_Wide:
  # Muy por encima del tope: 20.000,00 × 5 % = 1.000,00, recortado a $412.40 (recorta 587,60).
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0 -- school_uniform_amount: $20,000.00 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $412.40
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_927_90_Below:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_927_90_Below:
  # u−0,01 del tope de 927,90 por el lado del redondeo: 6.185,90 × 15 % = 927,885 → $927.89.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $6,185.90 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $927.89
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_927_90_Exact:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_927_90_Exact:
  # u exacto del tope: 6.186,00 × 15 % = 927,900 = 927,90 (927,90 ÷ 0,15 = 6.186,00).
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $6,186.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $927.90
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_927_90_Above:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_927_90_Above:
  # u+0,01 del tope: 6.186,01 × 15 % = 927,9015, ya por encima de 927,90; recortado a $927.90.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $6,186.01 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $927.90
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_927_90_Wide:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_927_90_Wide:
  # 10.000,00 × 15 % = 1.500,00, recortado a $927.90 (recorta 572,10).
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $10,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $927.90
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Schooling_Below_412_Picks_927_90:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Schooling_Below_412_Picks_927_90:
  # El tope alto no exige acercarse a él: basta tener derecho a deducir por escolaridad. Con
  # 3.000,00 × 15 % = 450,00 el tope es 927,90; con el de 412,40 el resultado sería $412.40.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $3,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_1031_Below:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_1031_Below:
  # u−0,01 del tope del primer ciclo: 6.873,29 × 15 % = 1.030,9935 → $1,030.99.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $6,873.29 -- school_uniform_amount: $0 -- first_cycle_infant_education: true -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $1,030.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_1031_Exact:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_1031_Exact:
  # 1.031,00 ÷ 0,15 = 6.873,333… no es importe de dos decimales: el primer punto de entrada cuyo
  # 15 % redondea a 1.031,00 es 6.873,30 (1.030,995, mitad exacta al alza). Sale $1,031.00.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $6,873.30 -- school_uniform_amount: $0 -- first_cycle_infant_education: true -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_1031_Above:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_1031_Above:
  # Primer importe que el tope recorta de verdad: 6.873,34 × 15 % = 1.031,001 → $1,031.00.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $6,873.34 -- school_uniform_amount: $0 -- first_cycle_infant_education: true -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_1031_Wide:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_1031_Wide:
  # 10.000,00 × 15 % = 1.500,00, recortado a $1,031.00 (recorta 469,00).
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $10,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: true -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_1031_Not_927_90:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_1031_Not_927_90:
  # El tope de 1.031 sustituye al de 927,90 en el primer ciclo: 7.000,00 × 15 % = 1.050,00. Con el
  # tope de la escolaridad ordinaria el resultado sería $927.90.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $7,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: true -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_First_Cycle_Excludes_Uniform:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_First_Cycle_Excludes_Uniform:
  # Art. 11.2, última frase: en el primer ciclo la base es «exclusivamente» la escolaridad, así
  # que el vestuario de ese hijo no computa. 0,15 × 1.000,00 = 150,00; si computara, 200,00.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $1,000.00 -- first_cycle_infant_education: true -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_First_Cycle_Uniform_Only:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_First_Cycle_Uniform_Only:
  # Primer ciclo sin escolaridad: la base es 0 aunque haya 5.000,00 de vestuario. Con el 5 %
  # general el resultado sería $250.00; con el tope, $412.40. Aquí $0.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0 -- school_uniform_amount: $5,000.00 -- first_cycle_infant_education: true -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_First_Cycle_With_Grants:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_First_Cycle_With_Grants:
  # Art. 11.2, párrafo segundo, sobre la base restringida del primer ciclo: 2.000,00 − 500,00 =
  # 1.500,00; 0,15 × 1.500,00 = 225,00. El tope de 1.031,00 no aplica.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $2,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: true -- grants_covering_expenses: $500.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Fifteen_Percent_Cent_Up:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Fifteen_Percent_Cent_Up:
  # Frontera del 15 %: 0,15 × 0,10 = 0,015, mitad exacta de céntimo y redondeo al alza (ADR 003
  # §3.d.1) → $0.02. Con truncamiento saldría $0.01.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0.10 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Fifteen_Percent_Cent_Down:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Fifteen_Percent_Cent_Down:
  # u−0,01 del 15 %: 0,15 × 0,09 = 0,0135 → $0.01 (el céntimo de arriba baja).
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0.09 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Fifteen_Percent_Cent_Zero:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Fifteen_Percent_Cent_Zero:
  # Por debajo del céntimo: 0,15 × 0,03 = 0,0045 → $0.00. Es la frontera inferior del porcentaje,
  # no la del tope.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0.03 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Five_Percent_Cent_Up:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Five_Percent_Cent_Up:
  # Frontera del 5 %: 0,05 × 0,10 = 0,005, mitad exacta al alza → $0.01.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0 -- school_uniform_amount: $0.10 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Five_Percent_Cent_Down:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Five_Percent_Cent_Down:
  # u−0,01 del 5 %: 0,05 × 0,09 = 0,0045 → $0.00.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0 -- school_uniform_amount: $0.09 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Five_Percent_Cent_Mid:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Five_Percent_Cent_Mid:
  # u+0,01 del 5 %: 0,05 × 0,30 = 0,015, mitad exacta al alza → $0.02. La mitad ya no está en el
  # primer céntimo, así que el caso prueba que el redondeo no depende del tamaño del importe.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0 -- school_uniform_amount: $0.30 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Fifteen_Percent_Half_Up:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Fifteen_Percent_Half_Up:
  # 0,15 × 3,30 = 0,495: la tercera cifra es 5 y se redondea al alza → $0.50.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $3.30 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Fifteen_Percent_Half_Down:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Fifteen_Percent_Half_Down:
  # 0,15 × 3,29 = 0,4935 → $0.49. El par 3,29/3,30 es el céntimo que separa las dos lecturas.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $3.29 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0.49
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Grants_Partial:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Grants_Partial:
  # Art. 11.2, párrafo segundo: la beca minora la base. (1.000,00 − 400,00) × 15 % = 90,00.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $400.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $90.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Grants_Reach_Uniform:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Grants_Reach_Uniform:
  # La beca (1.500,00) consume toda la escolaridad (1.000,00) y 500,00 del vestuario: queda
  # 0,05 × 500,00 = 25,00. Lectura del Manual (beca ligada al gasto de escolaridad) y única que
  # no deja componentes negativas. Un reparto pro rata de la beca daría $50.00.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $1,000.00 -- first_cycle_infant_education: false -- grants_covering_expenses: $1,500.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Grants_Exceed_Total:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Grants_Exceed_Total:
  # «que cubran todos o parte de los gastos citados»: con beca 2.000,00 sobre 2.000,00 de gasto la
  # base es cero y no puede ser negativa. $0.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $1,000.00 -- first_cycle_infant_education: false -- grants_covering_expenses: $2,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Grants_Equal_Gross:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Grants_Equal_Gross:
  # Frontera exacta de la minoración: beca = gasto → base 0 → $0.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Grants_Cancel_Schooling_Cap_Drops:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Grants_Cancel_Schooling_Cap_Drops:
  # La beca deja la escolaridad en cero, así que ya no hay «derecho a practicar deducción por
  # gastos de escolaridad» (art. 11.4) y el tope baja a 412,40: 0,05 × 10.000,00 = 500,00
  # recortado a $412.40. Si el tope se eligiera por la escolaridad bruta, saldría $500.00.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $10,000.00 -- first_cycle_infant_education: false -- grants_covering_expenses: $1,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $412.40
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Schooling_Negative:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Schooling_Negative:
  # Un importe negativo no es una «cantidad satisfecha»: base 0 y deducción $0 (ADR 003 §4.1, suelo
  # de toda deducción en cuota). Sin el suelo, −1.000,00 × 15 % devolvería −$150.00.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: -$1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Uniform_Negative:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Uniform_Negative:
  # Vestuario negativo y escolaridad cero: la base de cada concepto se acota por separado → $0.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0 -- school_uniform_amount: -$1,000.00 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Negative_Schooling_Positive_Uniform:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Negative_Schooling_Positive_Uniform:
  # El suelo es por concepto, no sobre el total: escolaridad −1.000,00 → 0 y vestuario 1.000,00 al
  # 5 % → $50.00. Un suelo solo sobre la suma final daría $0; sin suelo, −$100.00.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: -$1,000.00 -- school_uniform_amount: $1,000.00 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Income_Limit_Not_Met:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Income_Limit_Not_Met:
  # Art. 18.2: superar 30.930 euros por miembro de la unidad familiar excluye la deducción del
  # art. 11. Con la base del escenario base (150,00) el resultado cae a $0.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals false
  assertion result.education_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Sharing_Two:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Sharing_Two:
  # Art. 11.5: 150,00 ÷ 2 = 75,00 por progenitor en tributación individual.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 2 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Sharing_Three:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Sharing_Three:
  # 150,00 ÷ 3 = 50,00 exactos: el reparto no introduce fracción de céntimo.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 3 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Sharing_Seven:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Sharing_Seven:
  # 150,00 ÷ 7 = 21,428571… → $21.43, con un solo redondeo final.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 7 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $21.43
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Sharing_Zero:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Sharing_Zero:
  # zero_divisor: cero cotitulares. El art. 11.5 reparte entre uno o más, así que 0 es un dato
  # fuera de dominio; el divisor se blinda a 1 (Integer.max) y el importe del hijo es el íntegro.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 0 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Sharing_Negative:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Sharing_Negative:
  # zero_divisor por el lado negativo: −1 cotitulares no existe y el mismo blindaje da el íntegro.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: -1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Single_Rounding_With_Share:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Single_Rounding_With_Share:
  # ADR 003 §3.d.1 y ADR 004 §7: 0,15 × 1,10 = 0,165 y 0,165 ÷ 2 = 0,0825 → $0.08. Redondear el
  # producto antes de dividir (0,165 → 0,17) da 0,085 → $0.09: este céntimo discrimina.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1.10 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 2 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0.08
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_Before_Prorateo:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Cap_Before_Prorateo:
  # El tope del art. 11.4 es «por cada uno de los hijos» y el reparto del 11.5 va después:
  # 0,15 × 10.000,00 = 1.500,00 → tope 927,90 → ÷ 2 = 463,95. Prorratear antes de topar daría
  # 750,00, el doble del máximo legal por hijo.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $10,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 2 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $463.95
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Two_Students_Same_Share:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Two_Students_Same_Share:
  # Dos hijos, cada uno con 1.000,00 de escolaridad y dos contribuyentes: 75,00 + 75,00 = 150,00.
  # El reparto es por hijo; el caso que distingue las lecturas es Cap_Before_Prorateo.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 2 }
      ; Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 2 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Two_Students:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Two_Students:
  # «por cada uno de los hijos o descendientes»: 150,00 + 300,00 = 450,00.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }
      ; Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $2,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Two_Students_Sum_Round_Once:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Two_Students_Sum_Round_Once:
  # La deducción es una sola magnitud (ADR 003 §3.d.1): 0,0045 + 0,0045 = 0,009 → $0.01. Si el
  # módulo redondea cada hijo a céntimos antes de sumar, 0,0045 → 0,00 y sale $0.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0.03 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }
      ; Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0.03 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Two_Students_Different_Caps:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Two_Students_Different_Caps:
  # El tope se elige por hijo: el primero con escolaridad (927,90) y el segundo solo con vestuario
  # (412,40). 927,90 + 412,40 = 1.340,30. Un tope único para la lista daría $927.90 o $824.80.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $10,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }
      ; Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $0 -- school_uniform_amount: $10,000.00 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $1,340.30
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_First_Cycle_And_Standard:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_First_Cycle_And_Standard:
  # Los tres topes conviven en la misma lista: primer ciclo 1.031,00 (0,15 × 10.000,00 = 1.500,00)
  # más escolaridad ordinaria 150,00. Total $1,181.00.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $10,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: true -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }
      ; Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $1,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $1,181.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Two_Students_Different_Shares:
  output result scope Madrid_education_deductions.MadridEducationExpensesDeduction
scope Test_Oracle_Madrid_W2M11_Two_Students_Different_Shares:
  # Cada hijo lleva su propio divisor: 927,90 (sin reparto) + 927,90 ÷ 3 = 309,30 → $1,237.20.
  # Aplicar el divisor del primer hijo al segundo daría $927.90 y el 3 a los dos, $618.60.
  definition result.students equals
      [Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $10,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 1 }
      ; Madrid_education_deductions.MadridStudentEducationExpenses { -- schooling_and_languages_amount: $10,000.00 -- school_uniform_amount: $0 -- first_cycle_infant_education: false -- grants_covering_expenses: $0 -- taxpayers_sharing_deduction: 3 }]
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.education_expenses_deduction = $1,237.20
```


## Casos — Art. 11 bis (MadridHouseholdEmployeeContributionsDeduction)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Contributions_Zero:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Contributions_Zero:
  # Frontera 0 del umbral: 0,25 × 0,00 = 0 → $0.
  definition result.household_employee_contributions equals $0
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Contributions_One_Cent:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Contributions_One_Cent:
  # El céntimo más pequeño: 0,25 × 0,01 = 0,0025 → $0.00.
  definition result.household_employee_contributions equals $0.01
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Contributions_Two_Cents:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Contributions_Two_Cents:
  # Frontera del 25 %: 0,25 × 0,02 = 0,005, mitad exacta al alza → $0.01.
  definition result.household_employee_contributions equals $0.02
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Contributions_Ten_Cents:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Contributions_Ten_Cents:
  # 0,25 × 0,10 = 0,025, mitad exacta al alza → $0.03.
  definition result.household_employee_contributions equals $0.10
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Contributions_Thousand:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Contributions_Thousand:
  # 0,25 × 1.000,00 = 250,00, muy por debajo del límite de 463,95.
  definition result.household_employee_contributions equals $1,000.00
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_463_95_Below:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Cap_463_95_Below:
  # u−0,01 del límite de 463,95: 0,25 × 1.855,75 = 463,9375 → $463.94.
  definition result.household_employee_contributions equals $1,855.75
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $463.94
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_463_95_Exact:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Cap_463_95_Exact:
  # u exacto del límite: 1.855,80 × 25 % = 463,950 = 463,95 (463,95 ÷ 0,25 = 1.855,80).
  definition result.household_employee_contributions equals $1,855.80
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $463.95
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_463_95_Above:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Cap_463_95_Above:
  # u+0,01 del límite: 1.855,81 × 25 % = 463,9525, recortado a $463.95.
  definition result.household_employee_contributions equals $1,855.81
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $463.95
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Cap_463_95_Wide:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Cap_463_95_Wide:
  # Cotizaciones altas: 0,25 × 10.000,00 = 2.500,00, recortado a $463.95.
  definition result.household_employee_contributions equals $10,000.00
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $463.95
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Contributions_Negative:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Contributions_Negative:
  # Una cuota ingresada negativa no existe y la deducción en cuota no puede ser negativa: suelo
  # en $0 (ADR 003 §4.1). Sin el suelo, 0,25 × −100,00 = −$25.00.
  definition result.household_employee_contributions equals -$100.00
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Contributions_Income_Limit_Not_Met:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Contributions_Income_Limit_Not_Met:
  # Art. 18.2 nombra expresamente el art. 11 bis: sin derecho, la deducción es $0 aunque haya
  # 1.000,00 de cuotas.
  definition result.household_employee_contributions equals $1,000.00
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals false
  assertion result.household_employee_contributions_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Large_Family_Thousand:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Large_Family_Thousand:
  # Art. 11 bis.1, párrafo segundo: titular de familia numerosa → 40 %, no 25 %. 0,40 × 1.000,00 =
  # 400,00. Con el 25 % saldría $250.00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Large_Family_Cap_Below:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Large_Family_Cap_Below:
  # Cuatro céntimos por debajo del límite de 618,60: 0,40 × 1.546,40 = 618,560 → $618.56.
  definition result.household_employee_contributions equals $1,546.40
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $618.56
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Large_Family_Cap_Redondeo:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Large_Family_Cap_Redondeo:
  # Un céntimo por debajo del límite, ya en el redondeo: 0,40 × 1.546,47 = 618,588 → $618.59.
  definition result.household_employee_contributions equals $1,546.47
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $618.59
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Large_Family_Cap_Exact:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Large_Family_Cap_Exact:
  # u exacto del límite: 1.546,50 × 40 % = 618,600 = 618,60 (618,60 ÷ 0,40 = 1.546,50).
  definition result.household_employee_contributions equals $1,546.50
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $618.60
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Large_Family_Cap_Above:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Large_Family_Cap_Above:
  # u+0,01 del límite: 1.546,51 × 40 % = 618,604 y el límite recorta a $618.60.
  definition result.household_employee_contributions equals $1,546.51
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $618.60
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Large_Family_Cap_Wide:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Large_Family_Cap_Wide:
  # 0,40 × 10.000,00 = 4.000,00, recortado a $618.60 (recorta 3.381,40).
  definition result.household_employee_contributions equals $10,000.00
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $618.60
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Large_Family_Cents:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Large_Family_Cents:
  # El 40 % no da mitades exactas: 0,40 × 0,02 = 0,008 → $0.01. Extremo inferior del porcentaje.
  definition result.household_employee_contributions equals $0.02
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Large_Family_Cents_Above:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Large_Family_Cents_Above:
  # 0,40 × 0,03 = 0,012 → $0.01: el céntimo siguiente no cambia el resultado, que es lo que se
  # espera de un porcentaje sin mitades exactas.
  definition result.household_employee_contributions equals $0.03
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Large_Family_Negative:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Large_Family_Negative:
  # Suelo en $0 también con el 40 %: 0,40 × −100,00 = −$40.00 sin el recorte.
  definition result.household_employee_contributions equals -$100.00
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Large_Family_Income_Limit_Not_Met:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Large_Family_Income_Limit_Not_Met:
  # El art. 18.2 es una puerta común a los dos párrafos del art. 11 bis.1: 2.000,00 de cuotas con
  # familia numerosa darían 618,60, pero sin derecho al límite de base imponible son $0.
  definition result.household_employee_contributions equals $2,000.00
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals false
  assertion result.household_employee_contributions_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Large_Family_Cap_Swaps:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Large_Family_Cap_Swaps:
  # Con 2.000,00 de cuotas el límite ya muerde: 0,40 × 2.000,00 = 800,00 → $618.60, que es el
  # límite del párrafo segundo y no el de 463,95 del primero.
  definition result.household_employee_contributions equals $2,000.00
  definition result.large_family_titleholder equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $618.60
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M11_Not_Large_Family_Does_Not_Switch:
  output result scope Madrid_education_deductions.MadridHouseholdEmployeeContributionsDeduction
scope Test_Oracle_Madrid_W2M11_Not_Large_Family_Does_Not_Switch:
  # El mismo importe que Large_Family_Cap_Swaps sin el título de familia numerosa: 0,25 × 2.000,00
  # = 500,00, recortado al límite del párrafo primero, $463.95. El par de escenarios fija que el
  # 40 % solo entra con `large_family_titleholder = true`.
  definition result.household_employee_contributions equals $2,000.00
  definition result.large_family_titleholder equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.household_employee_contributions_deduction = $463.95
```


## Cierre del Oracle

Cobertura de las clases de entrada: `zero_divisor` con `taxpayers_sharing_deduction` a `0` y a `-1`
(`Sharing_Zero`, `Sharing_Negative`), y `empty_and_singleton_list` con `students equals []`
(`Students_Empty_List`) y con listas de uno y de dos hijos. `negative_money` y `boundary_dates` no
las declara el ticket y el contrato no recibe fechas; los importes negativos sí se prueban
(`Schooling_Negative`, `Uniform_Negative`, `Negative_Schooling_Positive_Uniform`,
`Contributions_Negative`, `Large_Family_Negative`), porque el suelo en $0 del ADR 003 §4.1 y el
signo de la base son justo donde el céntimo discrimina.

Los cinco importes del backlog (412,40, 927,90, 1.031,00, 463,95 y 618,60 euros) se prueban en
`u−0,01`, `u`, `u+0,01` y muy por encima del tope; los cuatro porcentajes (15 %, 5 %, 25 % y 40 %)
en el céntimo donde su producto cambia de valor redondeado. Los dos topes del art. 11 se eligen por
hijo y el del primer ciclo sustituye a los dos; el tope se aplica antes del prorrateo del art. 11.5,
y el prorrateo antes del redondeo final.
