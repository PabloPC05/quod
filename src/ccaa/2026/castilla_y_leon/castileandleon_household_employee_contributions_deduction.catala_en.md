> Module CastileAndLeon_household_employee_contributions_deduction
> Using Fiscal_types

# Decreto Legislativo 1/2013 (Castilla y León) — Artículo 5.2: deducción por cuotas a la Seguridad Social de personas empleadas del hogar

Deducción de la cuota íntegra autonómica castellano-leonesa que devuelve el 15 % de las cuotas a la
Seguridad Social satisfechas por un trabajador incluido en el Sistema Especial de Empleados de Hogar
del Régimen General, con el límite máximo de 300 euros, para los contribuyentes que a la fecha de
devengo tengan un hijo menor de cuatro años al que sea de aplicación el mínimo por descendiente
(art. 5.2 del Decreto Legislativo 1/2013, de 12 de septiembre, por el que se aprueba el texto
refundido de las disposiciones legales de la Comunidad de Castilla y León en materia de tributos
propios y cedidos).

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(norma `CCAA_CASTILLA_Y_LEON` del `sources/MANIFEST.json`, `BOCL-h-2013-90254`, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`, líneas 292 a 294, que son las que declara `source_lines`
del ticket; la nota de consolidación se reproduce tal cual y no forma parte del texto articulado).
Las normas comunes que fijan el perímetro de renta y el reparto —art. 10.1, art. 10.3.a) y
art. 10.3.c)— se copian también literales, cada una con su bloque de `sources/`, porque el `scope`
las aplica y el texto no se parafrasea.

Decisiones de modelado que la letra del precepto no cierra y que se aplican aquí:

1. **El art. 5.2 está sujeto al límite de renta del art. 10.1.** El apartado 1 excluye de ese límite
   las deducciones de los artículos 3, 4, 7 (apartados 2 y 3), 8 y 9 [letras f) y g)] y no menciona
   el artículo 5, de modo que la deducción de este módulo sí se condiciona a la base imponible. El
   límite se mide sobre la base imponible total —general más ahorro, que es la definición de la
   letra h) del apartado 2— menos el mínimo personal y familiar estatal (letra i) del mismo
   apartado), y no sobre la base liquidable ni el mínimo autonómico del art. 1 bis.
2. **Los dos umbrales de renta son `<=` y dependen de la modalidad (art. 10.1).** «Supere la cuantía
   de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta» quita
   el derecho, así que el límite se cumple con `<=` según la tabla del ADR 003 §1.1: 18.900,00 euros
   exactos en individual y 31.500,00 en conjunta deducen, y un céntimo más no. Se aplica el umbral de
   `filing_mode` y no se sustituye por uno solo de los dos. Las bases conservan su signo al sumarse
   (ADR 003 §4.1): una base general negativa no se recorta para comparar, porque el precepto no manda
   acotarla.
3. **El hijo menor de cuatro años y el mínimo por descendiente son hechos del llamador (ADR 003
   §1.3 y §4.2).** «A la fecha de devengo del impuesto tengan un hijo menor de 4 años, al que sea de
   aplicación el mínimo por descendiente» se resuelve fuera del módulo: el llamador entrega
   `child_under_four_at_accrual_date` ya calificado, con «menor de 4 años» medido como
   `completed_age < 4` a la fecha de devengo (ADR 002, integrado en el ADR 003 §1.3) y con el mínimo
   por descendiente de los arts. 58 y 61 LIRPF acreditado. El módulo no recibe fechas de nacimiento ni
   edades y no reclasifica a nadie; el umbral de los cuatro años no se compara aquí.
4. **La exclusión por ayudas análogas es literal y no un atajo anti-conflicto (art. 10.3.c).** La
   segunda frase del precepto dice que, si se optó por las ayudas y prestaciones de la Junta de
   análoga naturaleza y se concedieron, «no se tendrá derecho a la aplicación de estas deducciones».
   `analogous_public_aid_received` entra como hecho positivo del llamador y la negación se escribe
   `not (…)` dentro de `requirements_met`, con paréntesis. No silencia ningún `Conflict`: el `scope`
   no tiene dos supuestos concurrentes que elegir, sino un requisito más del derecho (AGENTS.md §1.2 y
   ADR 003 §4.3), y la única `exception` del módulo lleva una condición positiva.
5. **El reparto del art. 10.3.a) es por partes iguales y alcanza a las cantidades satisfechas.** El
   precepto manda prorratear «el importe» de las deducciones de los artículos 3 a 5 «en la
   declaración de cada uno» de los contribuyentes con derecho y no fija cuota distinta de la del resto
   de deducciones análogas, de modo que el reparto es a partes iguales, que es la lectura del Manual
   de Renta 2025 y la que usan los demás módulos autonómicos. La spec congelada publica
   `prorated_contributions` como `decimal`, así que la parte que entra en el cálculo es la de las
   cantidades satisfechas: cada contribuyente aplica el 15 % y el tope sobre su propia parte.
6. **El tope de 300 euros se aplica después del 15 % y no se prorratea (art. 5.2).** Es la nota de
   redondeo del backlog: la cadena del 15 % y del reparto se compone en `decimal` y el tope de los
   300 euros llega al final, con `Money.min` sobre dos importes en `money` (ADR 003 §3.b). El tope es
   un importe legal que la letra pone a la deducción de cada declaración, no una cifra a repartir
   entre los contribuyentes; por eso dos contribuyentes con 5.000,00 euros de cuotas deducen 300,00
   cada uno y no 150,00. La lectura contraria —topar el total y repartirlo— queda anotada como duda
   del ticket en el cierre JSON.
7. **Redondeo único (ADR 003 §3.a, §3.c.1, §3.d.1 y `AGENTS.md` §5.4).** El 15 % se aplica en
   `decimal`, igual que el reparto entre contribuyentes, y la conversión a `money` es una sola, en el
   producto final `$1.00 * (…)`. Ni el porcentaje ni la división se hacen sobre `money`, que
   redondearía dos veces: 1.234,50 euros de cuotas dan 185,18 y no los 185,17 de un cálculo truncado,
   y 10.000,00 euros de cuotas entre tres contribuyentes dan 500,00 cada uno (1.000,00 × 15 % ÷ 3)
   sin pasar por un céntimo intermedio.
8. **Sin derecho, importe cero: regla base y excepción positiva.** El módulo se modela como el resto
   de la comunidad: una regla base de importe cero para el supuesto en que no se cumplen los
   requisitos y la concesión como `exception` de la anterior bajo condición positiva, de modo que ni
   el exceso de base imponible ni la falta del hijo menor de cuatro años ni las ayudas concedidas se
   expresan con una condición negativa en la regla general (AGENTS.md §1.2 y ADR 003 §4.3).
9. **Suelo en `$0` (ADR 003 §4.1).** Una deducción en cuota es una minoración y su importe nunca es
   negativo: unas cuotas satisfechas negativas son un dato fuera de dominio y la deducción se acota en
   `$0`, no se devuelve como importe negativo. La acotación se hace en `decimal`, antes de la única
   conversión a `money`.
10. **Precondiciones del llamador (ADR 003 §4.4).** `taxpayers_sharing_deduction` es un entero mayor o
    igual que 1; un cero fuera de contrato no debe llegar al denominador y se acota con `Integer.max`
    (clase `zero_divisor` del ticket). El llamador tampoco entrega cuotas negativas ni bases que
    contradigan los arts. 48 y 50 LIRPF: el módulo no inventa un resultado para esos datos, solo evita
    que un signo imposible convierta la deducción en una suma.

## Contrato de las entradas

- `household_employee_social_security_contributions`: cuotas a la Seguridad Social del trabajador
  incluido en el Sistema Especial de Empleados de Hogar del Régimen General satisfechas en el período
  impositivo (art. 5.2). Importe legal en `money`, no negativo.
- `child_under_four_at_accrual_date`: el contribuyente tiene a la fecha de devengo un hijo menor de
  cuatro años al que es de aplicación el mínimo por descendiente (art. 5.2 y arts. 58 y 61 LIRPF). El
  llamador lo califica con `Fiscal_types.CompletedAge` a la fecha de devengo.
- `analogous_public_aid_received`: se optó por las ayudas y prestaciones públicas de análoga naturaleza
  de la Junta de Castilla y León y se concedieron (art. 10.3.c).
- `general_tax_base` y `savings_tax_base`: base imponible general y del ahorro (arts. 10.1 y 10.2.h),
  publicadas por `Tax_bases_integration` (W1-13). Conservan su signo.
- `state_personal_and_family_allowance`: mínimo personal y familiar estatal (art. 10.2.i y art. 56
  LIRPF), publicado por `Minimo_personal` (W1-11).
- `filing_mode`: modalidad de tributación, individual o conjunta (arts. 83 y 84 LIRPF), dato del
  llamador.
- `taxpayers_sharing_deduction`: número de contribuyentes con derecho a la deducción, entero >= 1
  (art. 10.3.a).

## El `scope` del ticket

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_y_leon.json`, ticket
`W2-CL-07`, huella
`9bd31713f5e3ea7d41ddfd4b6ba68dbbe5544df9dba9708cca4ce8d0116d3774`), sin cambios:

```catala-metadata
declaration scope CastileAndLeonHouseholdEmployeeContributionsDeduction:
  # Art. 5.2: 15 % de las cuotas a la Seguridad Social de un trabajador incluido en el
  # Sistema Especial de Empleados de Hogar del Régimen General, con el límite máximo de 300
  # euros, para los contribuyentes que a la fecha de devengo tengan un hijo menor de cuatro
  # años al que sea de aplicación el mínimo por descendiente.
  input household_employee_social_security_contributions content money
  input child_under_four_at_accrual_date content boolean
  # Art. 10.3.c): no hay derecho si se optó por las ayudas análogas de la Junta y se
  # concedieron.
  input analogous_public_aid_received content boolean
  # Art. 10.1: límite de renta.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 10.3.a) y Manual de Renta 2025: prorrateo de las cantidades satisfechas entre los
  # contribuyentes con derecho, respetando el límite máximo.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal sharing_share content decimal
  internal prorated_contributions content decimal
  internal maximum_deduction content money
  output household_employee_contributions_deduction content money
```

## Reglas del `scope`

El art. 5.2 fija el hecho (un hijo menor de cuatro años a la fecha de devengo), la base (las cuotas a
la Seguridad Social de la persona empleada del hogar), el porcentaje (15 %) y el tope (300 euros); el
art. 10.1 pone el límite de renta, el art. 10.3.a) el reparto entre contribuyentes con derecho y el
art. 10.3.c) la exclusión por ayudas análogas concedidas.

```catala
scope CastileAndLeonHouseholdEmployeeContributionsDeduction:
  # Art. 10.1 y 10.2.h): «la base imponible total es igual a la base imponible general más la base
  # imponible del ahorro», y de ella se resta el mínimo personal y familiar del apartado 2.i), que es
  # el estatal del art. 56 LIRPF y llega en `state_personal_and_family_allowance`. «Supere la cuantía
  # de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta» quita
  # el derecho, de modo que el límite se cumple con `<=` (ADR 003 §1.1): 18.900,00 y 31.500,00 exactos
  # deducen y un céntimo más no. Las bases conservan su signo al sumarse (ADR 003 §4.1) y no se
  # recortan para comparar.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base - state_personal_and_family_allowance) <= $18,900.00
    else (general_tax_base + savings_tax_base - state_personal_and_family_allowance) <= $31,500.00

  # Art. 5.2, primera mitad: el derecho exige un hijo menor de cuatro años a la fecha de devengo al que
  # sea de aplicación el mínimo por descendiente; el hecho llega ya calificado por el llamador (ADR 003
  # §1.3 y §4.2), que lo mide con `CompletedAge` a la fecha de devengo. Art. 10.3.c): si se optó por las
  # ayudas análogas de la Junta y se concedieron, no hay derecho. La negación es la letra del precepto y
  # no un atajo para silenciar un `Conflict` (AGENTS.md §1.2): el `scope` no elige entre dos supuestos
  # que puedan concurrir, añade un requisito.
  definition requirements_met equals
    child_under_four_at_accrual_date and not (analogous_public_aid_received)

  # Art. 10.3.a): el importe de las deducciones de los artículos 3 a 5 «se prorrateará en la
  # declaración de cada uno» de los contribuyentes con derecho, por partes iguales, que es la lectura
  # del Manual de Renta 2025 y la del resto de módulos autonómicos. El número de contribuyentes es una
  # precondición (entero >= 1) y se acota a 1 con `Integer.max` para que un valor fuera de contrato no
  # llegue al denominador (ADR 003 §4.4 y clase `zero_divisor` del ticket).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 10.3.a) y art. 5.2: el reparto se aplica a las cantidades satisfechas y la parte de cada
  # contribuyente se arrastra en `decimal` para que el reparto y el porcentaje se compongan sin
  # redondear dos veces (ADR 003 §3.c.1 y §3.d.1).
  definition prorated_contributions equals
    (decimal of household_employee_social_security_contributions) * sharing_share

  # Art. 5.2: «el 15 por 100 de las cantidades … con el límite máximo de 300 euros». El porcentaje se
  # aplica en `decimal` (ADR 003 §3.a) y la conversión a `money` es una sola, en el producto final; el
  # tope es un importe legal y se pone después con `Money.min` sobre dos `money` (ADR 003 §3.b), sin
  # volver a redondear. La acotación en 0,0 cubre unas cuotas satisfechas negativas, dato fuera de
  # dominio: una deducción en cuota nunca es negativa (ADR 003 §4.1).
  definition maximum_deduction equals
    Money.min of $300.00, ($1.00 * (Decimal.max of 0.0, (15% * prorated_contributions)))

  # Arts. 5.2, 10.1 y 10.3.c): sin hijo menor de cuatro años a la fecha de devengo, con las ayudas
  # análogas de la Junta concedidas o con la base imponible total menos el mínimo por encima del umbral
  # de la modalidad, no hay deducción. Es la regla base del `scope`, con importe cero, y el derecho es
  # su única `exception`, con condición positiva (AGENTS.md §1.2 y ADR 003 §4.3).
  label no_right_to_household_employee_contributions_deduction
  definition household_employee_contributions_deduction equals $0

  # Art. 5.2 con los límites del art. 10: el 15 % de las cuotas ya prorrateadas, con el tope de 300
  # euros que `maximum_deduction` incorpora.
  label household_employee_contributions_deduction_art_5_2
  exception no_right_to_household_employee_contributions_deduction
  definition household_employee_contributions_deduction
  under condition requirements_met and income_limit_met
  consequence equals maximum_deduction
```

## Artículo 5.2 — texto literal

`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`, líneas 292 a 294:


2\. Los contribuyentes que a la fecha de devengo del impuesto tengan un hijo menor de 4 años, al que sea de aplicación el mínimo por descendiente, podrán deducirse el 15 por 100 de las cantidades que hayan satisfecho en el período impositivo por las cuotas a la Seguridad Social de un trabajador incluido en el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social, con el límite máximo de 300 euros.

- <small>Se modifica por el art. 1.1 de la Ley 1/2021, de 22 de febrero. [Ref. BOE-A-2021-4321](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-4321)</small>

## Artículo 10.1 — texto literal

`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`, línea 474. Es el que condiciona la
deducción del art. 5.2 al límite de base imponible: el apartado 1 no exime el artículo 5.


1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.

## Artículo 10.3.a) — texto literal

`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`, línea 500. Es el reparto entre los
contribuyentes con derecho que el `scope` recibe en `taxpayers_sharing_deduction`.


a) Cuando exista más de un contribuyente con derecho a practicar las deducciones establecidas en los artículos 3 a 5, ambos incluidos, el importe de las mismas se prorrateará en la declaración de cada uno de ellos.

## Artículo 10.3.c) — texto literal

`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`, línea 503. Es la exclusión que el `scope`
recibe en `analogous_public_aid_received`.


c) Las deducciones autonómicas reguladas en los artículos 4 y 5 son incompatibles con la percepción de ayudas y prestaciones públicas otorgadas por la Junta de Castilla y León de análoga naturaleza por causa de nacimiento o adopción, por cuidado de hijos menores o por conciliación. En el supuesto de que se hubiera optado por solicitar las mencionadas ayudas y prestaciones públicas otorgadas por la Junta de Castilla y León y se hubieran concedido, no se tendrá derecho a la aplicación de estas deducciones.
