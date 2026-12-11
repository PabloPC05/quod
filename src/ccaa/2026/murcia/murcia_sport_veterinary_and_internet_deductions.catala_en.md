> Module Murcia_sport_veterinary_and_internet_deductions
> Using Fiscal_types

# W2-MU-17 — Deducciones por acceso a internet en municipios pequeños, práctica deportiva y gastos
# veterinarios

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md`
(`BOE-A-2011-10542`, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 5 de noviembre, por el que se aprueba el
Texto Refundido de las Disposiciones Legales vigentes en la Región de Murcia en materia de Tributos
Cedidos. Se copia la redacción vigente en 2026 y las notas `<small>` de consolidación se transcriben
sin el `>` inicial, para que Catala no las lea como directiva de módulo.

Los tres *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-17`, huella
`48ae91c784dc54ddd612ff2cede2b97d34aa00dd8929a01d966a73696fd5ba2b`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope MurciaInternetAccessDeduction:
  # Art. 1.Dieciocho.1: «pueden deducir el 30 % de las cantidades satisfechas, en concepto de
  # cuota de alta y cuotas mensuales, con un límite máximo de 300 euros».
  input internet_access_amounts content money
  # Art. 1.Dieciocho.1.a): residencia habitual en un municipio cuya «población de derecho a
  # 31 de diciembre sea inferior a 15.000 habitantes».
  input municipality_population content integer
  # Art. 1.Dieciocho.2 y 3: el límite se aplica a todas las cantidades del ejercicio y se
  # prorratea a partes iguales entre los contribuyentes con derecho.
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction content money
  internal coefficient content decimal
  output internet_access_deduction content money

declaration scope MurciaSportAndHealthyActivitiesDeduction:
  # Art. 1.Veintidós.1: «podrán deducir un 30 % de las cantidades satisfechas en el periodo
  # impositivo en gastos asociados a los servicios relativos al ejercicio físico y a la
  # práctica deportiva»; «En el caso de mayores de sesenta y cinco años la deducción
  # ascenderá al 100 % de estas cantidades».
  input sport_expenses content money
  # Art. 1.Veintidós.1 y ADR 002: la edad se mide en años cumplidos a la fecha de devengo
  # (65 o más).
  input taxpayer_age content integer
  # Art. 1.Veintidós.2: la suma de las bases imponibles no puede superar 25.000 euros en
  # individual ni 40.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Veintidós.1, párrafo cuarto: «Esta deducción tendrá un límite máximo anual de 150
  # euros. El límite de deducción se establecerá por contribuyente».
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output sport_and_healthy_activities_deduction content money

declaration scope MurciaVeterinaryExpensesDeduction:
  # Art. 1.Veinticinco.1: «una deducción del 30 % de las cantidades satisfechas en el período
  # impositivo en concepto de gastos por servicios veterinarios prestados a sus animales
  # domésticos. El importe máximo de la deducción será de 100 euros».
  input veterinary_expenses content money
  # Art. 1.Veinticinco.2: la suma de las bases imponibles no puede superar 25.000 euros en
  # individual ni 40.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output veterinary_expenses_deduction content money
```

## Notas de modelado

1. **Cada porcentaje se aplica una sola vez y el único redondeo es la conversión a `money`.** Las
   tres deducciones son un producto en `decimal` —`base × coeficiente`, más la parte del reparto en
   la de internet— convertido una única vez con `$1.00 * (…)`, y el tope legal se aplica dentro de
   esa misma cadena con `Decimal.min` (ADR 003 §3.c.1 y §3.d.1, AGENTS.md §5.4). No hay dos productos
   ni dos divisiones encadenados sobre `money`.
2. **Los topes de 300, 150 y 100 euros son cuantías legales en `money`, no umbrales de comparación.**
   Por debajo se cobra el porcentaje exacto del gasto y a partir de ellos la deducción es la cuantía
   legal; el `u + 0,01` del tope no es alcanzable como resultado y se prueba sobre el producto sin
   tope.
3. **«Población de derecho a 31 de diciembre inferior a 15.000 habitantes» es
   `municipality_population < 15000`** (ADR 003 §1.1, «inferior a» excluye el umbral): el municipio
   de 15.000 habitantes exactos queda fuera y sus cantidades no dan derecho a la deducción. La
   población es un dato censal que aporta el llamador, no se recalcula.
4. **El prorrateo del art. 1.Dieciocho.3 va en `decimal` y el divisor se blinda.** «La misma se
   prorrateará entre todos ellos a partes iguales» es una fracción en `[0, 1]` que se compone antes
   del único redondeo (ADR 003 §3.e.2) y el número de contribuyentes se acota con
   `Integer.max of (taxpayers_sharing_deduction, 1)`, de modo que un `0` fuera de contrato no divide
   por cero (clase `zero_divisor` del ticket y ADR 003 §4.4). El apartado 2 aclara que el tope se
   aplica «respecto a todas las cantidades satisfechas durante el ejercicio», así que se topa el
   importe del contribuyente y no cada contrato por separado.
5. **«No supere» es `<=` (ADR 003 §1.1).** En los arts. 1.Veintidós.2 y 1.Veinticinco.2 la suma de
   la base imponible general y la del ahorro no puede superar 25.000 euros en tributación individual
   ni 40.000 en conjunta: el valor exacto del umbral da derecho a la deducción y el céntimo siguiente
   lo quita. Las bases se suman con el signo que traigan (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1).
6. **«Mayores de sesenta y cinco años» es `taxpayer_age >= 65` (ADR 002).** La edad llega en años
   cumplidos a la fecha de devengo, como fija la fila «mayor de / edad superior a N años» del ADR 003
   §1.3: quien ha cumplido 65 años ya es mayor de sesenta y cinco y la deducción del art. 1.Veintidós
   asciende al 100 % de las cantidades.
7. **Suelo en `$0` en las tres deducciones y en cada sumando por separado (ADR 003 §4.1).** Una
   cantidad satisfecha negativa o una base imponible negativa —datos fuera de dominio del llamador
   (ADR 003 §4.4)— dejan la deducción en cero, nunca la convierten en una resta de la cuota ni
   vencen el tope positivo.
8. **Los requisitos que no son magnitudes llegan ya calificados del llamador (ADR 003 §4.2).** Del
   art. 1.Dieciocho.1 son hechos acreditados el ejercicio en que se celebra el contrato (letra b),
   el uso exclusivo en la vivienda habitual y la no vinculación a actividad empresarial o
   profesional (letra c), y las dos exclusiones de la letra d) —cambio de compañía con contrato
   anterior en otro ejercicio y mantenimiento simultáneo de otras líneas contratadas en ejercicios
   anteriores—; del art. 1.Veintidós.1 lo es la exclusión de «las cuotas estatutarias periódicas
   abonadas a entidades o clubes sociales o entidades deportivas sin ánimo de lucro»; y del
   art. 1.Veinticinco.3, la factura. El módulo no los comprueba ni los recalcula.

## Artículo 1.Dieciocho. Deducción por gastos por acceso a internet.

Dieciocho. Deducción por gastos por acceso a internet.

1\. Los contribuyentes que durante el ejercicio accedan a Internet mediante la contratación de líneas de alta velocidad pueden deducir el 30 % de las cantidades satisfechas, en concepto de cuota de alta y cuotas mensuales, con un límite máximo de 300 euros y según los siguientes requisitos:

a) El contribuyente deberá tener su residencia habitual en alguno de los municipios de la Región de Murcia cuya población de derecho a 31 de diciembre sea inferior a 15.000 habitantes.

b) Solo puede aplicarse en el ejercicio en que se celebre el contrato de conexión.

c) La línea de alta velocidad contratada debe estar destinada a uso exclusivo en la vivienda habitual del contribuyente y no vinculada al ejercicio de cualquier actividad empresarial o profesional.

d) No resulta de aplicación si el contrato de conexión supone simplemente un cambio de compañía prestadora del servicio y el contrato con la compañía anterior se ha realizado en otro ejercicio. Tampoco resulta de aplicación cuando se contrate la conexión a una línea de alta velocidad y el contribuyente mantenga, simultáneamente, otras líneas contratadas en ejercicios anteriores.

2\. El límite máximo de la deducción se aplica respecto a todas las cantidades satisfechas durante el ejercicio, ya correspondan a un solo contrato de conexión o a varios que se mantengan simultáneamente.

3\. Si en la misma vivienda habitual convive más de un contribuyente con derecho a la deducción, la misma se prorrateará entre todos ellos a partes iguales.

Esta deducción solo puede aplicarse una única vez por vivienda y por contribuyente, independientemente del régimen de ocupación de la citada vivienda.

Esta deducción solo puede aplicarse una única vez por vivienda y por contribuyente, independientemente del régimen de ocupación de la citada vivienda.

4\. El contribuyente deberá disponer de los justificantes acreditativos de la contratación de la línea y del pago de las cuotas del servicio.

El apartado 1 concede el 30 % de las cantidades satisfechas con el tope de 300 euros a quien resida
en un municipio de menos de 15.000 habitantes; el apartado 2 extiende ese tope a todas las cantidades
del ejercicio; el apartado 3 reparte la deducción por partes iguales entre los contribuyentes que
convivan en la misma vivienda habitual; y el apartado 4 es la obligación formal de conservar los
justificantes.

```catala
scope MurciaInternetAccessDeduction:
  # Art. 1.Dieciocho.1: «pueden deducir el 30 % de las cantidades satisfechas, en concepto de cuota de
  # alta y cuotas mensuales». Fracción en `decimal` (ADR 003 §3.a), aplicada una sola vez.
  definition coefficient equals 30%

  # Art. 1.Dieciocho.1 y 1.Dieciocho.2: «con un límite máximo de 300 euros», que «se aplica respecto a
  # todas las cantidades satisfechas durante el ejercicio» (nota 3).
  definition maximum_deduction equals $300.00

  # Arts. 1.Dieciocho.1, 2 y 3: el 30 % de las cantidades del ejercicio, topado en 300 euros y
  # prorrateado a partes iguales. Los tres factores —el porcentaje, el tope y la parte del reparto—
  # se componen en `decimal` y la conversión a `money` es única (nota 1 y ADR 003 §3.d.1). El suelo
  # en `0.0` impide que una cantidad negativa reste de la cuota (nota 7) y el divisor se acota con
  # `Integer.max` para no dividir por cero (nota 4). La letra a) es `municipality_population < 15000`
  # (nota 3): sin ese requisito no hay deducción.
  definition internet_access_deduction equals
    if municipality_population < 15000 then
      $1.00 * (Decimal.max of
                 (0.0, Decimal.min of
                         ((decimal of maximum_deduction)
                          * (1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1))))),
                         ((decimal of internet_access_amounts) * coefficient
                          * (1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))))
    else $0.00
```

## Artículo 1.Veintidós. Deducción por gastos asociados a la práctica del deporte y actividades saludables.

Veintidós. Deducción por gastos asociados a la práctica del deporte y actividades saludables.

1\. Los contribuyentes podrán deducir un 30 % de las cantidades satisfechas en el periodo impositivo en gastos asociados a los servicios relativos al ejercicio físico y a la práctica deportiva siguientes: los prestados en gimnasios y centros deportivos, por las cuotas de pertenencia a las federaciones deportivas, por servicios de entrenamiento prestados por técnicos y entrenadores deportivos y por la práctica de pilates y yoga.

En el caso de mayores de sesenta y cinco años la deducción ascenderá al 100 % de estas cantidades.

En ningún caso se integrarán en la base de esta deducción las cuotas estatutarias periódicas abonadas a entidades o clubes sociales o entidades deportivas sin ánimo de lucro.

Esta deducción tendrá un límite máximo anual de 150 euros. El límite de deducción se establecerá por contribuyente y los desembolsos podrán ir destinados a actividades desarrolladas por el contribuyente, su cónyuge y aquellas personas que den derecho a la aplicación de los mínimos familiares por descendientes y ascendientes.

2\. Será requisito para la aplicación de la deducción que la cantidad resultante de la suma de la base imponible general y del ahorro no supere la cantidad de 25.000 euros en declaraciones individuales y 40.000 euros en declaraciones conjuntas.

3\. La base de esta deducción estará constituida por las cantidades justificadas con factura, que deberá cumplir las condiciones establecidas en el Reglamento por el que se regulan las obligaciones de facturación aprobado por el Real Decreto 1619/2012, de 30 de noviembre. La factura recibida por el contribuyente deberá conservarse durante el plazo de prescripción.

El apartado 1 concede el 30 % de los gastos de ejercicio físico y práctica deportiva —el 100 % para
los mayores de sesenta y cinco años—, con el tope anual de 150 euros por contribuyente, y excluye de
la base las cuotas estatutarias periódicas de clubes sociales y entidades deportivas sin ánimo de
lucro; el apartado 2 condiciona la deducción a que la suma de las bases imponibles no supere 25.000
euros en individual ni 40.000 en conjunta; y el apartado 3 exige factura, que es la obligación formal
de conservación.

```catala
scope MurciaSportAndHealthyActivitiesDeduction:
  # Art. 1.Veintidós.1: «podrán deducir un 30 % de las cantidades satisfechas» y «En el caso de
  # mayores de sesenta y cinco años la deducción ascenderá al 100 % de estas cantidades». La edad se
  # mide en años cumplidos a la fecha de devengo y «mayores de» es `>= 65` (ADR 002, nota 6).
  definition coefficient equals
    if taxpayer_age >= 65 then 100% else 30%

  # Art. 1.Veintidós.1, párrafo cuarto: «Esta deducción tendrá un límite máximo anual de 150 euros.
  # El límite de deducción se establecerá por contribuyente» (nota 2).
  definition maximum_deduction equals $150.00

  # Art. 1.Veintidós.2: «la cantidad resultante de la suma de la base imponible general y del ahorro
  # no supere la cantidad de 25.000 euros en declaraciones individuales y 40.000 euros en
  # declaraciones conjuntas». «No supere» es `<=` y las bases se suman con su signo (nota 5).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $25,000.00
    else (general_tax_base + savings_tax_base) <= $40,000.00

  # Art. 1.Veintidós.1: el porcentaje de las cantidades satisfechas —100 % para los mayores de
  # sesenta y cinco años, del que el tope de 150 euros sigue recortando el resultado—, en una sola
  # cadena en `decimal` con una única conversión a `money` (nota 1). El suelo en `0.0` y el
  # requisito del apartado 2 (notas 7 y 5) cierran la deducción: sin él, la salida es cero y el
  # límite de bases no se sustituye por un tope progresivo que el precepto no prevé.
  definition sport_and_healthy_activities_deduction equals
    if income_limit_met then
      $1.00 * (Decimal.max of
                 (0.0, Decimal.min of
                         ((decimal of maximum_deduction),
                          ((decimal of sport_expenses) * coefficient))))
    else $0.00
```

## Artículo 1.Veinticinco. Deducción por gastos veterinarios.

Veinticinco. Deducción por gastos veterinarios.

1\. Los contribuyentes podrán aplicar una deducción del 30 % de las cantidades satisfechas en el período impositivo en concepto de gastos por servicios veterinarios prestados a sus animales domésticos. El importe máximo de la deducción será de 100 euros.

2\. Será requisito para la aplicación de la deducción que la cantidad resultante de la suma de la base imponible general y del ahorro no supere la cantidad de 25.000 euros en declaraciones individuales y 40.000 euros en declaraciones conjuntas.

3\. La base de esta deducción estará constituida por las cantidades justificadas mediante la correspondiente factura.

<small>Se modifican los apartados 5, 10, 11, 13, 17, 18 y se añaden los apartados 19 a 25, con efectos de 1 de enero de 2025, por el art. 55.1 a 13 de la Ley 3/2025, de 23 de julio. [Ref. BOE-A-2025-16147](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-16147)</small>

<small>Se modifican los apartados 1, 5, 11, 12, 13, 15, 16 y se añaden los apartados 17 y 18, con efectos desde el 1 de enero de 2024, por el art. 55.1 a 10 de la Ley 4/2023, de 28 de diciembre. [Ref. BOE-A-2024-2045](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-2045)</small>

El apartado 1 concede el 30 % de los gastos por servicios veterinarios prestados a los animales
domésticos, con el tope de 100 euros; el apartado 2 condiciona la deducción al mismo límite de bases
imponibles de los arts. 1.Veintidós.2; y el apartado 3 exige factura. Las dos notas de consolidación
del BOE se transcriben sin el `>` inicial del extracto fijado, para que Catala no las lea como
directiva de módulo.

```catala
scope MurciaVeterinaryExpensesDeduction:
  # Art. 1.Veinticinco.1: «una deducción del 30 % de las cantidades satisfechas en el período
  # impositivo en concepto de gastos por servicios veterinarios». Fracción en `decimal`.
  definition coefficient equals 30%

  # Art. 1.Veinticinco.1: «El importe máximo de la deducción será de 100 euros» (nota 2).
  definition maximum_deduction equals $100.00

  # Art. 1.Veinticinco.2: el mismo requisito de bases que el art. 1.Veintidós.2, con «no supere» en
  # `<=` (nota 5).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $25,000.00
    else (general_tax_base + savings_tax_base) <= $40,000.00

  # Art. 1.Veinticinco.1: el 30 % de los gastos veterinarios, con el tope de 100 euros, en una sola
  # cadena en `decimal` y una única conversión a `money` (nota 1). El suelo en `0.0` y el requisito
  # del apartado 2 dejan la deducción en cero cuando no concurren (notas 7 y 5).
  definition veterinary_expenses_deduction equals
    if income_limit_met then
      $1.00 * (Decimal.max of
                 (0.0, Decimal.min of
                         ((decimal of maximum_deduction),
                          ((decimal of veterinary_expenses) * coefficient))))
    else $0.00
```
