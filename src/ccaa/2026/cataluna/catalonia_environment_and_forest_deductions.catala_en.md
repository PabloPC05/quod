> Module Catalonia_environment_and_forest_deductions
> Using Fiscal_types

# W2-CT-09 — Donaciones ambientales e inversiones forestales: 15 % con el límite del 5 % de la cuota íntegra autonómica (arts. 612-8 y 612-14)

Las dos deducciones catalanas de la cuota íntegra autonómica que reúne este módulo tienen la misma
estructura numérica: un 15 % de una base que entrega el llamador ya calificada —las cantidades
donadas a entidades ambientales del censo, en el art. 612-8, y las cantidades invertidas en
inversiones no productivas y en prevención de incendios por titulares de terrenos forestales con
instrumento de ordenación forestal, en el art. 612-14—, con el límite máximo del 5 % de la cuota
íntegra autonómica. Cada una tiene su `scope` y su salida propia; el módulo no las suma ni las
relaciona entre sí, porque esa agregación corresponde al integrador autonómico.

Texto literal copiado sin modificar de `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (norma
`CCAA_CATALUNA` del `sources/MANIFEST.json`, commit `af00db0c3136bc6b6758ca2cd20807994b70f6c2`),
líneas 338 a 344 para el art. 612-8 y 434 a 440 para el art. 612-14: los dos artículos enteros, con
sus tres y dos apartados. Se transcribe también la nota `<small>` que el BOE intercala al final del
art. 612-14 (`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:440`), que es historial de reformas y no
texto articulado (`sources/README.md`): la adición por el art. 37.2 de la Ley 11/2026, de 9 de julio,
entró en el cuerpo del fichero fijado con efectos desde el 14 de julio de 2026, de modo que el
artículo ya es texto vigente en el ejercicio y no una redacción de 2027 (`AGENTS.md` §5.10). La
instantánea `pre2027` de la comunidad solo corrige el art. 684-2 y no alcanza a los arts. 612-8 y
612-14.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El porcentaje y el tope se componen en `decimal` y se convierten a `money` una sola vez
   (ADR 003 §3.d.1).** «Una deducción del 15 % de las cantidades donadas» y «el límite máximo del
   5 % de la cuota íntegra autonómica» son dos productos independientes; cada uno se arrastra en
   `decimal` en su `internal` —`deduction_before_cap` y `maximum_deduction`— y la única conversión a
   `money` es la del menor de los dos, `$1.00 * (Decimal.min of …)`. Encadenar los dos productos
   sobre `money` redondearía dos veces y desplazaría el céntimo en el que el tope empieza a morder.
2. **El tope del 5 % acota la deducción, no la base de la deducción.** El texto concede «una
   deducción del 15 % de las cantidades donadas, con el límite máximo del 5 % de la cuota íntegra
   autonómica»: la preposición «con el límite máximo» cierra el importe de la deducción. La lectura
   alternativa —aplicar el 5 % como tope de la base— daría otra cifra en cuanto el tope muerde: con
   una cuota de 90.000,00 euros y 30.000,07 euros donados, este módulo da 4.500,00 euros (el tope de
   la deducción) y aquella lectura daría 6.750,01 euros (el 15 % de un tope de base de 45.000,00).
   Los tests `Test_W2CT09_Ambiente_Limite_Cinco_U_Mas` y `Test_W2CT09_Forestal_Limite_Cinco_U_Mas`
   fijan esta lectura.
3. **«La cuota íntegra autonómica» es la cuota íntegra autonómica completa (art. 73 LIRPF).** Es la
   suma de las cuantías que resultan de aplicar los tipos de los arts. 74 y 76 a la base liquidable
   general y del ahorro, y no una base liquidable, ni la cuota líquida —concepto posterior a la
   deducción—, ni una de las dos cuotas por separado. Entra como `regional_gross_tax`, la salida del
   *scope* `CataloniaGrossTax` de W2-CT-01.
4. **Cada producto es un importe legal con su propio redondeo al céntimo (ADR 003 §3.c.2).** El 15 %
   de las donaciones y el 5 % de la cuota son dos importes que la ley manda calcular por separado, de
   modo que el céntimo del tope y el del producto se redondean cada uno una sola vez y el tope se
   aplica después, ya en `decimal`, sobre los dos importes exactos. Los tests de redondeo fijan los
   dos: `1.000,04 × 15 % = 150,006 → 150,01` y `100.000,14 × 5 % = 5.000,007 → 5.000,01`.
5. **Suelo en `$0` en cada importe y en la salida (ADR 003 §4.1).** Una donación, una inversión o una
   cuota íntegra autonómica negativas son datos fuera del dominio de quien llama (ADR 003 §4.4), y
   una deducción en cuota es una minoración que no puede valer menos que cero: los dos `internal` se
   acotan con `Decimal.max of 0.0, (…)` y la salida hereda ese suelo. El recorte alcanza a la
   deducción y no a las entradas, que el módulo no toca.
6. **El módulo no divide: no hay divisor que proteger.** Ninguno de los dos artículos prorratea la
   deducción entre cotitulares, no la reparte por meses ni por miembros de una unidad familiar, así
   que no hace falta la guarda `Integer.max of (…, 1)` y la clase `zero_divisor` no se ejercita. Los
   ceros que pueden colapsar los productos son el de la base de la deducción y el de la cuota de la
   que sale el límite, y los dos se prueban en `$0` y en `$0.01`.
7. **La calificación de la entidad beneficiaria y del terreno forestal son datos del llamador
   (ADR 003 §4.2).** La inscripción en el censo de entidades ambientales del departamento competente
   en materia de medio ambiente (art. 612-8.1), la condición de titular de un terreno forestal con un
   instrumento de ordenación forestal aprobado y vigente (art. 612-14.1) y los requisitos documentales
   de los apartados 2 de los dos artículos —la lista de personas físicas donantes que las entidades
   remiten a la Agencia Tributaria de Cataluña y el certificado del Centro de la Propiedad
   Forestal— son condiciones del expediente, no importes: el llamador declara en
   `environment_donations_paid` y en `forest_investment_paid` solo las cantidades que las cumplen y
   el módulo no las revisa.
8. **Sin `label` ni `exception`.** Cada `scope` tiene una sola regla de cálculo y ninguna hipótesis
   alternativa que pueda concurrir sobre la misma salida: no hay excepciones que encadenar ni
   condición negativa alguna que silencie un `Conflict` (`AGENTS.md` §1.2).
9. **La reducción porcentual estatal no la minora.** Los dos apartados 1 ordenan aplicar la deducción
   «junto con la reducción porcentual que corresponda sobre el importe total de las deducciones de la
   cuota establecidas por la Ley del Estado reguladora del impuesto»: esa reducción es una regla de
   articulación entre la cuota estatal y la autonómica que se aplica una sola vez sobre el total de
   las deducciones de la cuota, no dentro de cada deducción. El `scope` calcula solo el importe
   autonómico y la articulación entre deducciones es del ticket de cierre de la comunidad, como en
   el resto de los módulos autonómicos de la Oleada 2.
10. **Los dos artículos no se suman entre sí.** Cada uno tiene su `scope` y su salida propia y ninguno
    consume la salida del otro: la suma de las deducciones de la comunidad y su aplicación a la cuota
    líquida autonómica corresponden al integrador.
11. **Ninguno de los apartados de ADR que nombran Cataluña resuelve estos artículos.** El ADR 005
    dedica sus apartados §4 a §7 al art. 612-11 (alquiler), §8 al art. 612-7 (donativos de
    investigación), §9 al art. 612-13 (ayudas públicas), §10 al art. 612-15 (enfermedad celiaca) y §11
    a los arts. 612-1 y 57.2 LIRPF: son preceptos distintos. Los arts. 612-8 y 612-14 no tienen
    ambigüedad propia y se modelan con la letra del BOE y las convenciones del ADR 003.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cataluna.json`, ticket
`W2-CT-09`, huella `c24ac03f5a00a5b1bbb8a52532edd215aa31da6f4401989a166612baca6ec47e`). No se modifica
sin pasar por el Planner, y el Coder la reproduce completa y sin cambios.

```catala-metadata
declaration scope CataloniaEnvironmentDonationsDeduction:
  # Art. 612-8.1 del Decreto Legislativo 1/2024: 15 % de las cantidades donadas a favor de
  # fundaciones o asociaciones del censo de entidades ambientales del departamento
  # competente en materia de medio ambiente, «con el límite máximo del 5 % de la cuota
  # íntegra autonómica».
  input environment_donations_paid content money
  # Art. 73 LIRPF: cuota íntegra autonómica sobre la que se mide el límite.
  input regional_gross_tax content money
  internal deduction_before_cap content decimal
  internal maximum_deduction content decimal
  output environment_donations_deduction content money

declaration scope CataloniaForestInvestmentDeduction:
  # Art. 612-14.1: 15 % de las cantidades invertidas en inversiones no productivas y en
  # prevención de incendios por titulares de terrenos forestales con un instrumento de
  # ordenación forestal aprobado y vigente, «con el límite máximo del 5% de la cuota íntegra
  # autonómica».
  input forest_investment_paid content money
  # Art. 73 LIRPF: cuota íntegra autonómica sobre la que se mide el límite.
  input regional_gross_tax content money
  internal deduction_before_cap content decimal
  internal maximum_deduction content decimal
  output forest_investment_deduction content money
```

## Artículo 612-8. Deducción por donaciones a determinadas entidades en beneficio del medio ambiente, la conservación del patrimonio natural y de custodia del territorio.

1\. Los contribuyentes se pueden aplicar, junto con la reducción porcentual que corresponda sobre el importe total de las deducciones de la cuota establecidas por la Ley del Estado reguladora del impuesto, una deducción del 15 % de las cantidades donadas, con el límite máximo del 5 % de la cuota íntegra autonómica, a favor de fundaciones o asociaciones que figuren en el censo de entidades ambientales vinculadas a la ecología y a la protección y mejora del medio ambiente del departamento competente en esta materia.

2\. La deducción queda condicionada a la justificación documental adecuada y suficiente de los presupuestos de hecho y de los requisitos que determinen su aplicabilidad. En particular, las entidades beneficiarias de estos donativos han de enviar a la Agencia Tributaria de Cataluña, dentro de los primeros veinte días de cada año, una lista de las personas físicas que han efectuado donativos durante el año anterior, con la indicación de las cantidades donadas para cada una de estas personas.

3\. Mediante una orden de la persona titular del departamento competente en materia de hacienda se regula el procedimiento y el modelo de envío de la información a que hace referencia el apartado 2.

El apartado 1 fija el 15 % de las cantidades donadas; el apartado 2 condiciona la deducción a la
justificación documental —con la obligación de las entidades beneficiarias de remitir a la Agencia
Tributaria de Cataluña la lista de personas donantes— y el apartado 3 remite a una orden del
departamento competente en materia de hacienda el procedimiento de envío de esa información. Los
apartados 2 y 3 no contienen importes ni umbrales: son requisitos de acreditación que el llamador
aporta ya resueltos (nota 7). La salida `environment_donations_deduction` es el menor de los dos
importes del apartado 1 —el 15 % de las cantidades donadas y el 5 % de la cuota íntegra
autonómica—, con suelo en `$0` (notas 1, 2 y 5).

```catala
scope CataloniaEnvironmentDonationsDeduction:
  # Art. 612-8.1: «una deducción del 15 % de las cantidades donadas». Un solo producto sobre
  # `decimal`, con el porcentaje como literal `%` (nota 1). Una donación negativa es un dato fuera
  # de dominio del llamador (ADR 003 §4.4) y una deducción en cuota nunca es negativa (ADR 003
  # §4.1), así que el importe se acota en 0.
  definition deduction_before_cap equals
    Decimal.max of 0.0, ((decimal of environment_donations_paid) * 15%)

  # Art. 612-8.1: «con el límite máximo del 5 % de la cuota íntegra autonómica». «La cuota íntegra
  # autonómica» es la completa del art. 73 LIRPF (nota 3), y el 5 % se compone en `decimal` con el
  # mismo suelo que el producto de la nota 5.
  definition maximum_deduction equals
    Decimal.max of 0.0, ((decimal of regional_gross_tax) * 5%)

  # Art. 612-8.1: «con el límite máximo», es decir el menor de los dos importes legales de las
  # notas 1 y 4, cada uno ya redondeado en su único producto y convertido a `money` una sola vez
  # (ADR 003 §3.d.1). Sin divisor que proteger y sin excepciones que encadenar (notas 6 y 8).
  definition environment_donations_deduction equals
    $1.00 * (Decimal.min of (deduction_before_cap, maximum_deduction))
```

## Artículo 612-14. Deducción por inversiones no productivas y por prevención de incendios a titulares de terrenos forestales con un instrumento de ordenación forestal aprobado y vigente.

1\. Los contribuyentes pueden aplicarse, junto con la reducción porcentual que corresponda sobre el importe total de las deducciones de la cuota establecidas por la ley del Estado reguladora del impuesto, una deducción del 15%, con el límite máximo del 5% de la cuota íntegra autonómica, de las cantidades invertidas por inversiones no productivas y por prevención de incendios a titulares de terrenos forestales con un instrumento de ordenación forestal aprobado y vigente.

2\. Esta deducción queda condicionada a la justificación documental adecuada y suficiente de los presupuestos de hecho y de los requisitos que determinen su aplicabilidad. En particular, las personas interesadas en esta deducción deben solicitar al Centro de la Propiedad Forestal, dentro de los primeros veinte días de cada año, un certificado que acredite las inversiones para remitirlo a la Agencia Tributaria de Cataluña.

- <small>Se añade por el art. 37.2 de la Ley 11/2026, de 9 de julio. [Ref. BOE-A-2026-24007](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-24007)</small>

El apartado 1 tiene la misma estructura numérica que el art. 612-8.1 —el 15 % de las cantidades
invertidas con el límite máximo del 5 % de la cuota íntegra autonómica—, con el 15 % y el 5 %
escritos sin espacio antes del signo, tal como figuran en el texto fijado. El apartado 2, como el del
art. 612-8, condiciona la deducción a la justificación documental y añade el certificado del Centro
de la Propiedad Forestal, que es un hecho acreditado del llamador y no una entrada del cálculo
(nota 7). La salida `forest_investment_deduction` aplica las mismas reglas de composición en
`decimal`, tope y suelo en `$0` que el art. 612-8 (notas 1 a 5).

```catala
scope CataloniaForestInvestmentDeduction:
  # Art. 612-14.1: «una deducción del 15%, con el límite máximo del 5% de la cuota íntegra
  # autonómica, de las cantidades invertidas». Un solo producto sobre `decimal`, con el suelo en 0
  # para que una inversión negativa no reste de la cuota (ADR 003 §4.1 y §4.4, nota 5).
  definition deduction_before_cap equals
    Decimal.max of 0.0, ((decimal of forest_investment_paid) * 15%)

  # Art. 612-14.1: «con el límite máximo del 5% de la cuota íntegra autonómica», la misma cuota
  # íntegra autonómica completa del art. 73 LIRPF que en el art. 612-8 (nota 3).
  definition maximum_deduction equals
    Decimal.max of 0.0, ((decimal of regional_gross_tax) * 5%)

  # Art. 612-14.1: el menor de los dos importes legales, convertido a `money` una sola vez
  # (ADR 003 §3.d.1). Sin divisor y sin excepciones (notas 6 y 8).
  definition forest_investment_deduction equals
    $1.00 * (Decimal.min of (deduction_before_cap, maximum_deduction))
```
