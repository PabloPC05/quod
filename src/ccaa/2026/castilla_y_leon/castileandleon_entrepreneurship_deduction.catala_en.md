> Module CastileAndLeon_entrepreneurship_deduction
> Using Fiscal_types

# W2-CL-11 — Deducción para el fomento del emprendimiento: inversión en acciones y participaciones

La deducción del art. 8 de Castilla y León: el 20 % de las cantidades invertidas en la adquisición de
acciones o participaciones por constitución o ampliación de capital, con la horquilla de participación
del art. 8.2, la permanencia de tres años, el tope de 10.000 euros del mismo apartado, la inversión
máxima computable del proyecto del art. 8.3, la extensión a las sociedades de aportación del art. 8.4
y la certificación de la entidad del art. 8.5. El `scope` publica el importe de la deducción; su
aplicación a la cuota líquida autonómica y la devolución de lo deducido cuando se pierde el derecho
(art. 10.3.d, transcrito abajo) son del ticket de cierre.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(norma `CCAA_CASTILLA_Y_LEON` del `sources/MANIFEST.json`, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), líneas 384 a 410 para el art. 8 (apartados 1 a 4), 412 a
422 para su apartado 5, 424 para la nota de consolidación que lo modifica y 506 para la letra d) del
art. 10.3. Las dos notas `<small>` del apartado 5 se transcriben tal cual porque son el historial de
reforma que el propio manifiesto cita en esa línea.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **La inversión computable se acota antes de aplicar el porcentaje, no después.** El art. 8.3 dice
   que la inversión máxima del proyecto «que es computable para la aplicación de la deducción» es la
   suma de los tres importes que enumera, de modo que la base de la deducción es la menor de la
   cantidad efectivamente invertida y ese máximo: `min(inversión, máximo computable)` en `money`, no
   una minoración de la deducción ya calculada. Con 200.000 euros invertidos y media persona/año de
   incremento, la base son 50.000 euros y no 200.000.
2. **Los tres sumandos del art. 8.3 se acumulan y cada uno lleva su suelo en cero.** El precepto une
   los tres incrementos con «y/o»: son alternativos en cuanto a la elegibilidad —basta uno para que la
   sociedad esté en el supuesto del art. 8.3— pero los tres importes se suman cuando concurren. Un
   incremento de plantilla negativo no es un «incremento» y no puede restar de los otros dos, así que
   cada sumando se acota en `0.0` por separado antes de la suma (ADR 003 §4.1) y el resultado global
   tampoco puede ser negativo.
3. **La creación de empleo del art. 8.3 es requisito de la deducción y va en `requirements_met`.** «La
   aplicación de esta deducción requerirá que las sociedades … incrementen»: si ninguno de los tres
   incrementos es positivo, no hay derecho. El módulo lo declara aunque el resultado numérico fuera ya
   cero por el máximo computable vacío, porque la condición es de la ley y no del cálculo, y deja el
   suelo en `$0` como contrato de la salida (ADR 003 §4.1).
4. **La horquilla del 0,5 % al 45 % es cerrada por los dos extremos.** «Por importe mínimo del 0,5 % y
   máximo del 45 % del capital de la sociedad»: los dos extremos entran, de modo que un 0,5 % exacto
   deducible y un 45 % exacto también (ADR 003 §1.1 y §1.2). El porcentaje llega como fracción en
   `[0, 1]` (0,5 % = `0.005`, 45 % = `0.45`), coherente con ADR 003 §3.e.2.
5. **La permanencia es de años enteros: «al menos tres años» es `>= 3`.** El número de años llega ya
   contado por el llamador y el umbral es entero, de modo que su frontera se prueba en 2, 3 y 4 (ADR
   003 §1.2, punto 4).
6. **La comprobación de la participación y de la permanencia se hace aquí; su cumplimiento efectivo,
   no.** El art. 8.2 exige que las acciones «se mantengan en el patrimonio del adquirente al menos tres
   años» y el art. 10.3.d) obliga a devolver lo deducido si el derecho se pierde después. El `scope`
   recibe la permanencia ya acreditada —el plazo puede vencer después del devengo— y la devolución con
   intereses es una obligación de la liquidación del ejercicio del incumplimiento, no de este cálculo.
7. **El art. 8.4 entra como un booleano que el llamador acredita.** Sus letras a) y b) remiten a un
   plazo de seis meses, al cómputo del porcentaje sobre el conjunto de la aportación de capital y a que
   la sociedad destinataria no reduzca plantilla en Castilla y León; son hechos que el módulo no puede
   observar y que la certificación del art. 8.5 recoge. El llamador entrega `true` cuando la sociedad
   adquirente no es una sociedad de aportación del art. 8.4 —el apartado no se aplica— o cuando lo es y
   cumple sus dos letras, y `false` cuando lo es y no las cumple. Esa es la semántica que ADR 007 §11
   fija para un booleano que reúne requisitos exigibles solo en uno de los supuestos del precepto
   («se cumplen los requisitos …, o no son exigibles porque …», con `true` cuando el supuesto no se
   aplica, `false` → 0,00 y sin cambio de la `catala-metadata` congelada), y la que hace que el art.
   8.1 no quede condicionado por el 8.4, que «también será de aplicación» y no restringe.
8. **La certificación del art. 8.5 condiciona la práctica de la deducción.** «Para la práctica de la
   deducción regulada en este artículo será necesario obtener una certificación expedida por la entidad
   cuyas acciones o participaciones se hayan adquirido»: sin ella la salida es 0,00, con independencia
   de los demás requisitos.
9. **El art. 10.1 no se modela porque su propio texto exceptúa este artículo.** El límite de base
   imponible del art. 10.1 excluye expresamente las deducciones de los artículos 3, 4, 7 (apartados 2
   y 3), 8 y 9 [letras f) y g)], y el art. 8 está en la lista: la deducción se aplica sin mirar la
   renta y el `scope` no recibe ninguna magnitud de base imponible.
10. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** Los tres sumandos del art. 8.3 se componen en
    `decimal` —100.000 × personas/año, 50.000 × contratos, 50.000 × altas— y se convierten a `money` una
    sola vez con `$1.00 * (…)`; el 20 % se aplica después en `decimal` sobre la base ya acotada y el
    tope de 10.000 euros se compara en `money` con `Money.min`, que es exacto entre dos importes en
    céntimos (ADR 003 §3.b). No hay dos productos ni dos divisiones encadenados sobre `money`.
11. **El tope de 10.000 euros es un importe legal que no se multiplica en tributación conjunta.** El
    Manual práctico de Renta 2025 lo precisa («tanto en tributación individual como en conjunta») y el
    `scope` no recibe el número de declarantes: el tope es único por declaración.

## Texto literal

### Artículo 8. Deducción para el fomento de emprendimiento. Apartados 1 a 4.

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

### Artículo 8. Apartado 5. Certificación de la entidad.

5\. Para la práctica de la deducción regulada en este artículo será necesario obtener una certificación expedida por la entidad cuyas acciones o participaciones se hayan adquirido en la que se recoja el cumplimiento, en el periodo impositivo en el que se produjo la adquisición, de los requisitos relativos a:

– el destino de la inversión y, en su caso, la localización del domicilio social y fiscal, recogidos en los apartados 1 y 4,

– el porcentaje de capital adquirido y creación de empleo, recogidos en los apartados 2 y 3 y, en su caso,

– el destino de la inversión y el cumplimiento de las condiciones específicas, recogidos en el apartado 4.

- <small>Se modifican los apartados 2 y 3 por el art. 1.2 de la Ley 2/2017, de 4 de julio. [Ref. BOE-A-2017-9778](https://www.boe.es/buscar/doc.php?id=BOE-A-2017-9778)</small>

- <small>Esta modificación será de aplicación a los hechos imponibles producidos a partir del 1 de enero de 2017, según establece la disposición transitoria primera de la citada ley.</small>

- <small>Se modifica por el art. 1.2 de la Ley 11/2013, de 23 de diciembre. [Ref. BOE-A-2014-839](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-839).</small>

### Artículo 10. Apartado 3. Letra d). Pérdida del derecho a la deducción.

d) Cuando en períodos impositivos posteriores al de su aplicación se pierda el derecho, en todo o en parte, a las deducciones practicadas en aplicación de lo dispuesto en los apartados uno, dos y tres del artículo 7 y en el artículo 8, o se incumplan los requisitos para la aplicación de la deducción regulada en la letra g) del artículo 9, el contribuyente estará obligado a sumar a la cuota líquida autonómica devengada en el ejercicio en que se hayan incumplido los requisitos las cantidades indebidamente deducidas, más los intereses de demora a que se refiere el artículo 26.6 de la Ley 58/2003, de 17 de diciembre, General Tributaria.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_y_leon.json`, ticket
`W2-CL-11`, huella `647c53899a05db86fdfcd48dfd047372e074b126e4ac1c071438f06a3fe472bf`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileAndLeonEntrepreneurshipDeduction:
  # Art. 8.1: 20 % de las cantidades invertidas durante el ejercicio en la adquisición de
  # acciones o participaciones como consecuencia de acuerdos de constitución de sociedades o
  # de ampliación del capital en sociedades anónimas, limitadas o laborales que destinen la
  # financiación a proyectos de inversión realizados en Castilla y León.
  input investment_amount content money
  # Art. 8.2: adquisiciones por importe mínimo del 0,5 % y máximo del 45 % del capital de la
  # sociedad, mantenidas en el patrimonio del adquirente al menos tres años. El cumplimiento
  # posterior se acredita por el llamador; su incumplimiento obliga a sumar lo deducido a la
  # cuota líquida autonómica (art. 10.3.d).
  input acquired_capital_percentage content decimal
  input holding_period_years content integer
  # Art. 8.3: inversión máxima computable del proyecto = 100.000 euros por cada incremento de
  # una persona/año en la plantilla global, 50.000 euros por cada contrato con trabajadores
  # autónomos económicamente dependientes y 50.000 euros por cada alta de familiar colaborador.
  input payroll_increment_person_years content decimal
  input dependent_self_employed_contracts content integer
  input family_collaborator_registrations content integer
  # Art. 8.4: también las sociedades cuyo único objeto social sea la aportación de capital a
  # sociedades anónimas, limitadas o laborales con domicilio social y fiscal en Castilla y
  # León, con las condiciones de sus letras a) y b).
  input holding_company_requirements_met content boolean
  # Art. 8.5: certificación expedida por la entidad cuyas acciones o participaciones se hayan
  # adquirido (hecho acreditado del llamador, art. 10.4).
  input entity_certificate_provided content boolean
  internal maximum_computable_investment content money
  internal deductible_investment content money
  internal maximum_deduction content money
  internal coefficient content decimal
  internal requirements_met content boolean
  output entrepreneurship_deduction content money
```

## Contrato de las entradas

Cada entrada se documenta con lo que entrega el llamador y con qué cita; el módulo no recalcula
ninguna de ellas.

| Entrada | Qué entrega el llamador | Cita |
| :--- | :--- | :--- |
| `investment_amount` | Cantidades invertidas en el ejercicio en la adquisición de acciones o participaciones por constitución de sociedades o ampliación de capital, con el destino de la financiación a proyectos de inversión en Castilla y León ya acreditado. Una cantidad negativa es un dato fuera de dominio del llamador (ADR 003 §4.4) y se acota en `$0` | Art. 8.1 |
| `acquired_capital_percentage` | Fracción del capital adquirida, en `[0, 1]` (0,5 % = `0.005`; 45 % = `0.45`) | Art. 8.2 |
| `holding_period_years` | Años enteros que las acciones o participaciones se han mantenido en el patrimonio del adquirente, acreditados al devengo o previstos por el llamador; su incumplimiento posterior obliga a la devolución del art. 10.3.d) | Art. 8.2 |
| `payroll_increment_person_years` | Incremento de la plantilla global en personas/año respecto del año anterior, computado en el año de la inversión o en el siguiente | Art. 8.3, primer guion |
| `dependent_self_employed_contracts` | Número de contratos suscritos con trabajadores autónomos económicamente dependientes de la sociedad | Art. 8.3, segundo guion |
| `family_collaborator_registrations` | Número de altas de trabajadores por cuenta propia con el carácter de familiares colaboradores de los titulares, conforme al art. 35 de la Ley 20/2007 | Art. 8.3, tercer guion |
| `holding_company_requirements_met` | `true` si la sociedad cuyas participaciones se adquieren no es una sociedad de aportación del art. 8.4 o, siéndolo, cumple sus letras a) y b); `false` si lo es y no las cumple | Art. 8.4, letras a) y b), con ADR 007 §11 |
| `entity_certificate_provided` | Existencia de la certificación de la entidad con el cumplimiento de los requisitos del periodo impositivo de la adquisición | Art. 8.5, con el art. 10.4 |

## Implementación

```catala
scope CastileAndLeonEntrepreneurshipDeduction:
  # Contrato de las entradas (art. 8): las ocho entradas llegan ya acreditadas por el llamador con
  # la cita que figura en la tabla de arriba. `investment_amount` puede ser negativa (dato fuera de
  # dominio, ADR 003 §4.4) y se acota en la base; `acquired_capital_percentage` es una fracción en
  # `[0, 1]`; `holding_period_years`, los contratos y las altas son enteros; los dos booleanos son
  # hechos acreditados (arts. 8.4 y 8.5).

  # Art. 8.3, párrafo segundo: «La inversión máxima del proyecto de inversión al que se refiere el
  # apartado 1 de este artículo que es computable para la aplicación de la deducción será la que
  # resulte de sumar los siguientes importes: – 100.000 euros por cada incremento de una persona/año
  # en la plantilla. – 50.000 euros por cada contrato … – 50.000 euros por cada alta …». La cadena se
  # compone íntegra en `decimal` y se convierte a `money` una sola vez con `$1.00 * (…)`, como exige
  # ADR 003 §3.c.1, de modo que el producto por una personas/año fraccionaria no redondea dos veces.
  # Cada sumando lleva su suelo en `0.0` por separado: un incremento de plantilla negativo no es un
  # «incremento» del precepto y no puede restar de los otros dos (ADR 003 §4.1), y el total tampoco
  # puede ser negativo (decisión 2).
  definition maximum_computable_investment equals
    $1.00 *
      ((Decimal.max of 0.0, (100000.0 * payroll_increment_person_years))
       + (Decimal.max of 0.0, (50000.0 * (decimal of dependent_self_employed_contracts)))
       + (Decimal.max of 0.0, (50000.0 * (decimal of family_collaborator_registrations))))

  # Art. 8.3, párrafo primero: la inversión computable acota la base de la deducción antes de aplicar
  # el porcentaje (decisión 1): la base es la menor de la cantidad invertida y el máximo computable,
  # y nunca negativa. `Money.min` y `Money.max` comparan dos importes en céntimos de forma exacta
  # (ADR 003 §3.b) y el suelo en `$0` es simultáneamente el contrato de la salida (ADR 003 §4.1).
  definition deductible_investment equals
    Money.max of $0, (Money.min of investment_amount, maximum_computable_investment)

  # Art. 8.2, último inciso: «El importe máximo de la deducción será de 10.000 euros». Es un importe
  # legal en `money`, único por declaración: el Manual práctico de Renta 2025 precisa que opera tanto
  # en tributación individual como en conjunta, y el llamador no entrega el número de declarantes
  # (decisión 11).
  definition maximum_deduction equals $10,000.00

  # Art. 8.1: «podrán deducirse el 20% de las cantidades invertidas». El tipo se guarda como fracción
  # en `[0, 1]` (ADR 003 §3.e.2) y se aplica en `decimal`, nunca como producto sobre `money`.
  definition coefficient equals 20%

  # Arts. 8.2, 8.3, 8.4 y 8.5: los requisitos de la práctica de la deducción. La horquilla del 0,5 % al
  # 45 % es cerrada por los dos extremos —«mínimo» y «máximo»— (ADR 003 §1.1 y §1.2; decisión 4) y se
  # compara en `decimal`, que es el tipo de la entrada. «Al menos tres años» es `>= 3` sobre años
  # enteros (decisión 5). La creación de empleo del art. 8.3 exige que al menos uno de los tres
  # incrementos sea positivo —«y/o»— (decisión 3) y la certificación del art. 8.5 la condiciona
  # (decisión 8); el booleano del art. 8.4 trae acreditadas sus letras a) y b) (decisión 7).
  definition requirements_met equals
    entity_certificate_provided
    and holding_company_requirements_met
    and acquired_capital_percentage >= 0.005
    and acquired_capital_percentage <= 0.45
    and holding_period_years >= 3
    and (payroll_increment_person_years > 0.0
         or dependent_self_employed_contracts > 0
         or family_collaborator_registrations > 0)

  # Arts. 8.1 a 8.5: la deducción es el 20 % de la inversión computable, con el tope de 10.000 euros.
  # El porcentaje se aplica en `decimal` sobre `decimal of` la base ya acotada y la conversión a
  # `money` es única (`$1.00 * (…)`); el tope se compara después con `Money.min`, que es exacto entre
  # dos importes en céntimos, así que la cadena tiene un solo redondeo (ADR 003 §3.c.1 y §3.d.1). El
  # suelo en `$0` deja escrito que una deducción en cuota nunca es negativa y cubre una cantidad
  # invertida negativa del llamador (ADR 003 §4.1 y §4.4). Sin los requisitos de los arts. 8.2 a 8.5
  # no hay derecho a la deducción y la salida es 0,00.
  definition entrepreneurship_deduction equals
    if requirements_met then
      Money.max of $0, (Money.min of maximum_deduction, ($1.00 * ((decimal of deductible_investment) * coefficient)))
    else $0.00
```
