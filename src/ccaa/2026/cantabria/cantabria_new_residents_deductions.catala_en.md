> Module Cantabria_new_residents_deductions
> Using Fiscal_types

# W2-CB-16 — Deducción por inversiones de nuevos contribuyentes procedentes del extranjero y deducción para compensar los gastos de desplazamiento y permanencia de nuevos residentes (arts. 2.15 y 2.16)

Las dos deducciones cántabras de la cuota íntegra autonómica que premian la llegada de patrimonio y
de residencia a la comunidad: la del art. 2.15, que abona el 20 % del valor de adquisición de
determinados bienes a quien se convierte en contribuyente del Impuesto sobre la Renta de las
Personas Físicas en Cantabria procedente del extranjero, y la del art. 2.16, que abona el 10 % —el
25 % si el traslado es por motivos laborales— de los gastos que genera el cambio de domicilio
fiscal, con un tope anual de 1.000 y de 1.500 euros. Cada `scope` calcula y publica su propio
importe; los requisitos acreditados, el orden de aplicación —«minorará la cuota íntegra autonómica
en primer lugar»—, la compensación del exceso en ejercicios futuros y la incompatibilidad del
art. 2.15.5 con la deducción del art. 2.6 son del llamador.

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (norma
`CCAA_CANTABRIA` del `sources/MANIFEST.json`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), líneas 368 a 403 para el art. 2.15 y 404 a 431 para el
art. 2.16. Se omiten las notas `<small>` de consolidación (historial de reformas), que no forman
parte del texto articulado (`sources/README.md`). El art. 2.15 está en la redacción del art. 2.Cinco
de la Ley de Cantabria 5/2026, adaptada por el acuerdo de la Comisión Bilateral de Cooperación
publicado en el BOC de 23 de julio de 2025, y el Manual práctico de Renta 2025 ya describe el 20 %
y la enumeración de los bienes inmuebles admitidos y excluidos.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los requisitos de los dos preceptos son derecho a la deducción, no datos del importe.** El
   art. 2.15.2 exige que el inmueble esté situado en Cantabria o que la entidad tenga su domicilio
   social y fiscal en Cantabria y desarrolle una actividad económica —sin que lo sea la gestión de
   un patrimonio mobiliario o inmobiliario—, que la participación directa o indirecta, con la del
   cónyuge y la de los parientes hasta el segundo grado, no supere el 40 % del capital social o de
   los derechos de voto y que el contribuyente no ejerza funciones ejecutivas ni de dirección ni
   mantenga una relación laboral; el art. 2.15.2.c) y el 2.15.4 añaden el ejercicio de la inversión
   y el mantenimiento de la inversión y de la condición de contribuyente; el art. 2.16.1 pide el
   traslado desde otra Comunidad Autónoma, cuatro años sin residencia habitual en Cantabria y tres
   años de mantenimiento. Todo ello llega depurado en `requirements_met` (ADR 003 §4.2) y el
   `scope` no reconstruye ningún plazo ni porcentaje de participación: los cinco años sin residencia
   previa en España, los seis años de mantenimiento de la inversión, los cuatro y los tres años del
   art. 2.16 y el 40 % son hechos acreditados del llamador, y el contrato de la entrada fija cada
   umbral con su cita.
2. **Sin los requisitos acreditados no hay deducción, y se declara con `label` y `exception`.** Una
   sola regla general de `$0` y una sola excepción encadenada, sin condiciones negativas en la regla
   general (`AGENTS.md` §1.2 y ADR 003 §4.3): hay un único supuesto de hecho —los requisitos
   cumplidos— y no dos supuestos alternativos que, al concurrir, hicieran saltar un `Conflict`.
3. **Los tres tipos son enteros de porcentaje y se aplican sobre su base.** El 20 % del valor de
   adquisición (art. 2.15.1) y el 10 % y el 25 % de los gastos (art. 2.16.4) son fracciones exactas,
   así que no hay tipo expresado con dos decimales que redondear antes de aplicarlo (ADR 003
   §3.e.2). La cadena se compone en `decimal` y se convierte a `money` una sola vez, al final (ADR
   003 §3.c.1 y §3.d.1).
4. **El tope del art. 2.16.4 se aplica después del producto y en `money`.** El porcentaje arrastra
   la cifra exacta en `decimal` y el tope legal —1.000 o 1.500 euros— se compara con
   `Money.min` sobre el importe ya convertido (ADR 003 §3.b); encadenar el tope sobre `money` antes
   de la conversión sería el segundo redondeo que el ADR prohíbe.
5. **El 25 % sustituye al 10 %, no se le suma.** La letra b) del art. 2.16.4 es una cuantía
   alternativa a la letra a) para el mismo traslado: el llamador entrega ya resuelto si el traslado
   es por motivos laborales, acreditados «por cualquier medio de prueba admisible en derecho», y el
   `scope` elige el par de porcentaje y tope que corresponde, sin acumular los dos.
6. **El tope del art. 2.16.4 es un importe legal por contribuyente, no por declaración.** El Manual
   práctico de Renta 2025 lo precisa («con un máximo anual de 1.000 euros por contribuyente» y «con
   un máximo anual de 1.500 euros por contribuyente») y advierte que en tributación conjunta cada
   contribuyente aplica el porcentaje y el límite que le corresponden: la unidad del importe es la
   persona, de modo que el `scope` recibe los gastos de un contribuyente y no reparte nada entre
   declarantes.
7. **La base del art. 2.15 es el valor de adquisición con gastos y tributos y sin intereses.** «El
   valor de adquisición, incluyendo los gastos y tributos inherentes a la adquisición, excluidos los
   intereses, que hubieran sido satisfechos por el adquirente»: el llamador entrega el importe ya
   compuesto y el `scope` no le suma ni le resta nada.
8. **Suelo en `$0` en cada deducción (ADR 003 §4.1).** Un valor de adquisición o unos gastos
   negativos son un dato fuera de dominio del llamador: la deducción en cuota no puede minorar más
   que cero, así que se acota el resultado y no la base.
9. **La incompatibilidad del art. 2.15.5, el orden del art. 2.16.3 y la compensación del exceso son
   del llamador.** «Esta deducción resultará incompatible, para las mismas inversiones, con la
   deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas
   entidades o de reciente creación establecida en apartado 6 de este artículo» y «minorará la cuota
   íntegra autonómica en primer lugar»: la elección del contribuyente y la prelación entre
   deducciones se resuelven fuera, con el resultado de los dos `scope` en la mano, porque cada uno
   publica su importe y ninguno condiciona al otro.

## Texto literal

### Artículo 2. Deducciones sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas. Apartado 15. Deducción por inversiones de nuevos contribuyentes procedentes del extranjero.

15\. Deducción por inversiones de nuevos contribuyentes procedentes del extranjero.

1\. Las personas físicas no residentes en España que se conviertan en contribuyentes del Impuesto sobre la Renta de las Personas Físicas en Cantabria, podrán aplicar una deducción del 20 % del valor de adquisición, incluyendo los gastos y tributos inherentes a la adquisición, excluidos los intereses, que hubieran sido satisfechos por el adquirente, en los siguientes elementos patrimoniales:

a) Bienes inmuebles que no estén destinados a vivienda o vivienda turística y no estén afectos a una actividad económica.

b) Valores representativos de la cesión a terceros de capitales propios, negociados o no, en mercados organizados.

c) Valores representativos de la participación en fondos propios de cualquier tipo de entidad, negociados o no, en mercados organizados.

2\. Para la aplicación de la presente deducción será necesario que se cumplan los siguientes requisitos:

a) En el caso de inversión en inmuebles, estos deberán estar situados en Cantabria.

b) En el caso de los valores representativos definidos en las letras b) y c) del apartado anterior la entidad deberá tener su domicilio social y fiscal en Cantabria y desarrollar una actividad económica. No se considerará que se desarrolla una actividad económica cuando se tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4. Ocho dos. A) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

La participación directa o indirecta del contribuyente, junto con la que posean en la misma entidad su cónyuge o cualquier persona unida al contribuyente por parentesco, en línea recta o colateral, por consanguinidad o afinidad, hasta el segundo grado incluido, no puede ser, durante ningún día de los años naturales de mantenimiento de la participación, superior al 40 por ciento del capital social de la entidad o de sus derechos de voto, no pudiendo el contribuyente en ningún caso llevar a cabo funciones ejecutivas ni de dirección ni mantener una relación laboral en la entidad objeto de la inversión.

c) La inversión debe ser realizada en el propio ejercicio de la adquisición de la residencia fiscal en Cantabria, conforme a la normativa del Impuesto sobre la Renta de las Personas Físicas, o en el ejercicio siguiente. En el caso de inversión en valores representativos de la cesión a terceros de capitales propios emitidos por entidades españolas y de valores representativos de la participación en fondos propios de entidades españolas, la inversión también podrá realizarse en el ejercicio anterior al de la adquisición de la citada residencia.

El contribuyente deberá mantener la inversión adquirida durante un plazo de seis años, siendo válidas las transmisiones onerosas de los elementos patrimoniales adquiridos con reinversión total del importe obtenido con la trasmisión, en el plazo de un mes desde las mismas.

d) Que el contribuyente no haya sido residente en España durante los cinco años anteriores al cambio de residencia al territorio de Cantabria.

3\. La deducción podrá ser aplicada en el ejercicio en el que se produzca la inversión y en los cinco ejercicios siguientes inmediatos y sucesivos en caso de insuficiencia de cuota íntegra.

En el caso de que la inversión se haya realizado en el ejercicio anterior al de la adquisición de la condición de contribuyente del Impuesto sobre la Renta de las Personas Físicas en Cantabria, para los bienes respecto de los cuales se prevé esta posibilidad en el apartado 2.c), la deducción podrá ser aplicada en el ejercicio en el que se adquiera la citada residencia fiscal o en los cinco ejercicios siguientes inmediatos y sucesivos, en caso de insuficiencia de cuota íntegra.

4\. Esta deducción podrá ser de aplicación a todas aquellas personas que se conviertan en contribuyentes del Impuesto sobre la Renta de las Personas Físicas en Cantabria a partir del 1 de enero de 2025 aun cuando las inversiones se hayan realizado durante el ejercicio anterior, en los supuestos recogidos en el apartado 2.c).

Además, deberá mantener la condición de contribuyente del Impuesto sobre la Renta de las Personas Físicas en Cantabria hasta el último ejercicio del periodo de mantenimiento de la inversión.

La pérdida de la residencia en Cantabria en el período de obligación de mantenimiento de la inversión o el incumplimiento de la obligación de mantenimiento de la inversión realizada, incluyendo el supuesto de transmisión sin reinversión total, originarán la pérdida de la deducción aplicada.

5\. Esta deducción resultará incompatible, para las mismas inversiones, con la deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación establecida en apartado 6 de este artículo.

### Artículo 2. Apartado 16. Deducción para compensar los gastos de desplazamiento y permanencia de nuevos residentes en Cantabria.

16\. Deducción para compensar los gastos de desplazamiento y permanencia de nuevos residentes en Cantabria.

1\. Los contribuyentes que trasladen su residencia habitual a Cantabria desde otra Comunidad Autónoma, para compensar los gastos de desplazamiento y permanencia que se generan por cambiar de vivienda habitual, podrán beneficiarse de una deducción en la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas siempre que se cumplan las siguientes condiciones:

a) Que el contribuyente no haya tenido su residencia habitual en Cantabria durante los cuatro años anteriores a la fecha del traslado.

b) Que el contribuyente mantenga su residencia habitual en Cantabria durante, al menos, los tres años inmediatamente posteriores al de la adquisición de la condición de residente.

2\. Esta deducción se aplicará en el período impositivo en el que se adquiera la condición de residente habitual en el territorio de Cantabria y durante los tres posteriores. En el supuesto de que se carezca de cuota íntegra autonómica suficiente para aplicar la totalidad de la deducción generada en cada periodo, el importe no deducido podrá compensarse exclusivamente en los cuatro ejercicios siguientes.

3\. Esta deducción, así como los importes que queden pendientes de compensación en ejercicios futuros, minorará la cuota íntegra autonómica en primer lugar.

4\. La cuantía de la deducción será:

a) Con carácter general, el 10 por 100 de los gastos que se generen para el contribuyente como consecuencia del traslado de su domicilio fiscal a Cantabria con un máximo anual de 1000 euros.

b) Cuando el traslado sea por motivos laborales, lo que se acreditará por cualquier medio de prueba admisible en derecho, el 25 por 100 % de los gastos que se generen para el contribuyente como consecuencia del traslado de su domicilio fiscal a Cantabria hasta un máximo de 1500 euros.

5\. A los efectos de la presente deducción, se considerarán gastos generados como consecuencia del traslado de domicilio los siguientes:

a) Gastos de viaje y mudanza necesarios para el establecimiento del contribuyente y los miembros de su unidad familiar en Cantabria.

b) Gastos derivados de la escolarización en Cantabria de los descendientes del contribuyente durante las etapas correspondientes a la enseñanza obligatoria y bachillerato.

c) Gastos por arrendamiento de vivienda habitual del contribuyente en Cantabria, así como los gastos originados por la contratación de servicios o suministros vinculados a la misma, no incluyéndose el coste del servicio o suministro.

6\. La pérdida de la residencia en Cantabria en el período de obligación de mantenimiento de la residencia originará la pérdida de la deducción aplicada.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cantabria.json`, ticket
`W2-CB-16`, huella `7dd29a1d6e09319f3fb325339242b5f0e682eccfbf741c7e492ad391843f585d`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CantabriaForeignNewTaxpayerInvestmentDeduction:
  # Art. 2.15.1: «podrán aplicar una deducción del 20 % del valor de adquisición, incluyendo los
  # gastos y tributos inherentes a la adquisición, excluidos los intereses, que hubieran sido
  # satisfechos por el adquirente», en bienes inmuebles no destinados a vivienda o vivienda
  # turística y en determinados valores. Redacción del art. 2.Cinco de la Ley 5/2026.
  input acquired_assets_value content money
  # Art. 2.15.2 y 2.15.4: requisitos del contribuyente —no residente que adquiere la condición de
  # contribuyente del IRPF en Cantabria desde el 1 de enero de 2025, sin residencia en España en
  # los cinco años anteriores, con mantenimiento de la condición y de la inversión durante seis
  # años— y de la inversión, acreditados.
  input requirements_met content boolean
  internal deduction_amount content decimal
  output foreign_new_taxpayer_investment_deduction content money

declaration scope CantabriaNewResidentRelocationDeduction:
  # Art. 2.16.4.a): «Con carácter general, el 10 por 100 de los gastos que se generen para el
  # contribuyente como consecuencia del traslado de su domicilio fiscal a Cantabria con un máximo
  # anual de 1000 euros»; letra b): «Cuando el traslado sea por motivos laborales [...] el 25 por
  # 100 % de los gastos [...] hasta un máximo de 1500 euros».
  input relocation_expenses_paid content money
  input relocation_for_employment_reasons content boolean
  # Art. 2.16.1: traslado desde otra Comunidad Autónoma —o desde Ceuta y Melilla, no desde el
  # extranjero—, sin residencia en Cantabria en los cuatro años anteriores y con mantenimiento de
  # la residencia tres años, acreditados.
  input requirements_met content boolean
  internal applicable_percentage content decimal
  internal applicable_cap content money
  internal deduction_before_cap content decimal
  output new_resident_relocation_deduction content money
```

## Implementación

```catala
scope CantabriaForeignNewTaxpayerInvestmentDeduction:
  # Art. 2.15.1: «una deducción del 20 % del valor de adquisición, incluyendo los gastos y tributos
  # inherentes a la adquisición, excluidos los intereses, que hubieran sido satisfechos por el
  # adquirente». El tipo es un entero de porcentaje, sin redondeo previo que aplicar (ADR 003
  # §3.e.2), y el producto se arrastra en `decimal` hasta la conversión única a `money` (ADR 003
  # §3.c.1 y §3.d.1).
  definition deduction_amount equals
    (decimal of acquired_assets_value) * 20%

  # Arts. 2.15.2 y 2.15.4: sin los requisitos del contribuyente y de la inversión acreditados —el
  # inmueble en Cantabria o la entidad con domicilio social y fiscal en Cantabria y actividad
  # económica, la participación no superior al 40 % del capital social o de los derechos de voto,
  # sin funciones ejecutivas ni de dirección ni relación laboral, la inversión en el ejercicio de la
  # adquisición de la residencia o en el siguiente, su mantenimiento durante seis años, los cinco
  # años sin residencia en España y la condición de contribuyente desde el 1 de enero de 2025— no
  # hay derecho a la deducción. Se declara con `label` y una única `exception` encadenada, sin
  # condiciones negativas en la regla general (`AGENTS.md` §1.2 y ADR 003 §4.3): un solo supuesto de
  # hecho, no dos alternativos que pudieran concurrir.
  label no_right_to_foreign_new_taxpayer_investment_deduction_art_2_15
  definition foreign_new_taxpayer_investment_deduction equals $0

  # Art. 2.15.1: el 20 % del valor de adquisición, con el suelo en `$0` para un valor negativo fuera
  # de dominio (ADR 003 §4.1: la deducción en cuota nunca es negativa). La conversión desde el
  # `decimal` es la única de la cadena.
  label foreign_new_taxpayer_investment_deduction_art_2_15
  exception no_right_to_foreign_new_taxpayer_investment_deduction_art_2_15
  definition foreign_new_taxpayer_investment_deduction
  under condition requirements_met
  consequence equals
    Money.max of ($0, ($1.00 * deduction_amount))
```

```catala
scope CantabriaNewResidentRelocationDeduction:
  # Art. 2.16.4: «Con carácter general, el 10 por 100 de los gastos» y, «cuando el traslado sea por
  # motivos laborales [...], el 25 por 100 % de los gastos». La letra b) sustituye el tipo de la
  # letra a) para el mismo traslado —no se suman—, y el llamador entrega ya acreditado, «por
  # cualquier medio de prueba admisible en derecho», si el traslado es laboral. Ninguno de los dos
  # tipos necesita redondeo previo (ADR 003 §3.e.2).
  definition applicable_percentage equals
    if relocation_for_employment_reasons then 25% else 10%

  # Art. 2.16.4: «con un máximo anual de 1000 euros» en la letra a) y «hasta un máximo de 1500
  # euros» en la letra b). El tope es un importe legal en `money` (ADR 003 §3.b) y su unidad es la
  # persona: el Manual 2025 lo lee «por contribuyente» y advierte que en tributación conjunta cada
  # uno aplica su propio límite, así que no se reparte entre declarantes.
  definition applicable_cap equals
    if relocation_for_employment_reasons then $1,500 else $1,000

  # Art. 2.16.4: el porcentaje sobre los gastos, arrastrado en `decimal` hasta la conversión única a
  # `money` (ADR 003 §3.c.1 y §3.d.1): el tope se aplica después y sobre el importe ya redondeado,
  # que es el orden que pide el ADR 003 §3.b.
  definition deduction_before_cap equals
    (decimal of relocation_expenses_paid) * applicable_percentage

  # Art. 2.16.1: sin el traslado desde otra Comunidad Autónoma —o desde Ceuta y Melilla, nunca desde
  # el extranjero—, sin residencia habitual en Cantabria durante los cuatro años anteriores y sin el
  # mantenimiento de la residencia durante los tres años inmediatamente posteriores, no hay derecho
  # a la deducción. `label` y `exception` encadenadas, sin condiciones negativas en la regla general
  # (`AGENTS.md` §1.2 y ADR 003 §4.3).
  label no_right_to_new_resident_relocation_deduction_art_2_16
  definition new_resident_relocation_deduction equals $0

  # Art. 2.16.4: el porcentaje sobre los gastos con su tope, y el suelo en `$0` para unos gastos
  # negativos fuera de dominio (ADR 003 §4.1). El tope es `Money.min` sobre `money` (ADR 003 §3.b)
  # y la conversión desde el `decimal` es la única de la cadena.
  label new_resident_relocation_deduction_art_2_16
  exception no_right_to_new_resident_relocation_deduction_art_2_16
  definition new_resident_relocation_deduction
  under condition requirements_met
  consequence equals
    Money.max of ($0, (Money.min of (applicable_cap, ($1.00 * deduction_before_cap))))
```
