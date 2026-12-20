> Module BalearicIslands_birth_and_adoption_deductions
> Using Fiscal_types

# W2-IB-12 — Deducción por nacimiento y deducción por adopción (arts. 6 ter y 6 quater)

Las dos deducciones de la cuota íntegra autonómica de las Illes Balears que premian la ampliación
de la familia: la del art. 6 ter por cada nacimiento y la del art. 6 quater por cada adopción del
periodo impositivo. Las dos giran sobre el mismo cuadro de cuantías por número de orden del hijo
—900, 1.200, 1.500 y 1.800 euros—, pero no comparten los límites de renta ni el tratamiento de
quien los supera: el nacimiento reduce la deducción a la mitad, la adopción no la concede. Cada
`scope` calcula y publica su propio importe; la aplicación a la cuota líquida autonómica, el orden
de prelación del art. 6 ter.7 y del art. 6 quater.6 y la suma de las dos son del ticket de cierre de
la comunidad (`W2-IB-15`).

Texto literal copiado sin modificar de `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (norma
`CCAA_ILLES_BALEARS` del `sources/MANIFEST.json`, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), líneas 660 a 715 para el art. 6 ter y 716 a 759 para
el art. 6 quater, los dos bloques que el backlog del ticket fija como `source_lines`. Se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado y
que `sources/README.md` declara ajenas al Derecho aplicable; los dos bloques se copian sin tocar una
palabra del articulado. La redacción del apartado 1 de los dos artículos es la de las disposiciones
finales 67.11 y 67.12 de la Ley 4/2026, de 11 de junio, y la de los apartados 4 y 5 del art. 6 ter
la de la disposición final 2.4 de la Ley 6/2025, de 23 de julio.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El número de orden del hijo llega resuelto por el llamador.** El apartado 2 de los dos
   artículos manda determinarlo con los hijos que convivan con el contribuyente y para los que se
   pueda aplicar el mínimo por descendientes del art. 58 LIRPF en la fecha de devengo, contando
   tanto los naturales como los adoptivos; nada de eso está en `sources/` como dato del *scope* y la
   spec congelada lo recibe como el entero `newborn_child_order` / `adopted_child_order` (ADR 003
   §4.2). Por debajo del primer hijo no hay cuantía legal: el cero deja la deducción en `$0` y
   documenta la precondición (ADR 003 §4.4).
2. **Las cuantías son las de la redacción de 2026, no las del Manual.** Los 900, 1.200, 1.500 y
   1.800 euros del apartado 1 son los de las disposiciones finales 67.11 y 67.12 de la Ley 4/2026;
   la página del Manual práctico de Renta 2025 sigue publicando 800, 1.000, 1.200 y 1.400 euros, que
   es la redacción anterior. Manda el texto fijado y la discrepancia se anota como duda documental.
3. **La «base imponible total» es la suma de la base general y la del ahorro, y la comparación se
   hace en `decimal`.** El límite se compone en `decimal` —la spec lo declara así— y la suma de las
   dos bases se convierte y se suma también en `decimal`, sin ningún redondeo de `money` intermedio
   que pueda desplazar el umbral hasta un céntimo (ADR 003 §3.a). «No supere» es `<=` (ADR 003
   §1.1): 52.800,00 euros exactos en tributación individual dan derecho.
4. **Una base imponible negativa se conserva con su signo y no impide cumplir el límite.** Son los
   arts. 48.a y 50.3 LIRPF (ADR 003 §4.1): el signo de una base no se recorta, y una base negativa
   deja la suma muy por debajo del límite, de modo que la deducción se aplica entera.
5. **El incremento del 20 % es exacto y produce las cuatro cifras del Manual.** 52.800 × 1,2 =
   63.360 y 84.480 × 1,2 = 101.376 en el nacimiento; 33.000 × 1,2 = 39.600 y 52.800 × 1,2 = 63.360
   en la adopción. Se compone en `decimal` sobre el límite de la modalidad de tributación y no altera
   ninguna otra magnitud.
6. **Superar el límite hace cosas distintas en cada artículo, y así se modela.** El art. 6 ter.3.b),
   párrafo tercero, dice que quien supere los límites «tendrá derecho a aplicar el 50 % de la
   deducción correspondiente»: la deducción no se anula, se reduce a la mitad. El art. 6 quater.5 no
   tiene ese párrafo, de modo que en la adopción quien supera el límite no tiene deducción. La
   asimetría es del texto y no se traslada de un artículo al otro.
7. **El 50 % del art. 6 ter.4 es una fracción legal fija, no un prorrateo por declarantes.** Cuando
   concurran dos progenitores con derecho y no opten por la conjunta, «el importe de la deducción
   que corresponda a cada uno … será del 50% de este importe». Se compone multiplicando por `0.5`
   sobre la deducción que ya ha pasado por el límite de renta, porque «la deducción correspondiente»
   a cada progenitor es su mitad, y el resultado no se divide por el número de declarantes: con dos
   progenitores en individual cada uno declara 450 euros por el primer hijo, no 900.
8. **El prorrateo «a partes iguales» del art. 6 quater.3 es un divisor y se blinda.** La fracción es
   `1 / Integer.max of (n, 1)`, con `Integer.max` sobre el número de contribuyentes con derecho
   (ADR 003 §4.4): un cero o un negativo del llamador —fuera de dominio— no dividen por cero y no
   inventan un reparto. La fracción queda en `(0, 1]`.
9. **La incompatibilidad con las ayudas autonómicas por nacimiento se declara como excepción
   positiva, sin ningún `not`.** Los apartados 8 de los dos artículos la hacen prevalecer sobre la
   concesión: la regla con `label` propio concede y una `exception` encadenada sobre ella devuelve
   `$0` cuando `regional_birth_public_aid_received` es cierto (`AGENTS.md` §1.2 y ADR 003 §4.3). El
   hecho —haber percibido la ayuda o la prestación— llega resuelto del llamador y el *scope* no
   reconstruye el catálogo autonómico de ayudas.
10. **Redondeo único y suelo en `$0`.** Toda la cadena —cuantía por orden, reducción a la mitad,
    prorrateo— se arrastra en `decimal` y se convierte a `money` una sola vez, con `$1.00 * …`, al
    final; el resultado se acota en `$0`, que es la regla de las deducciones en cuota (ADR 003
    §3.d.1 y §4.1).
11. **Lo que la letra deja al llamador y al ticket de cierre no se modela aquí.** El abono anticipado
    y el abono del importe no deducido por insuficiencia de cuota (arts. 6 ter.6 y 7 y 6 quater.6),
    la consideración de renta de esos importes (apartados 9 de los dos artículos y art. 7.h) LIRPF),
    el orden de prelación frente a las demás deducciones autonómicas (art. 6 ter.7 y art. 6
    quater.6) y los hechos de los arts. 6 quater.7 y 8 —inscripción de la adopción en el Registro
    Civil en el periodo y exclusión del hijo del cónyuge o de la pareja de hecho— son del llamador o
    del cierre `W2-IB-15`.

12. **El prorrateo de la adopción solo opera en la declaración individual.** El art. 6 quater.3 lo
    manda «cuando concurran dos contribuyentes con derecho a la deducción **y no opten por la
    tributación conjunta**», así que el reparto no depende solo de `taxpayers_sharing_deduction`: con
    `filing_mode = Joint` no hay prorrateo y el importe es el íntegro. Es la lectura que cierra,
    además, el art. 6 quater.4, párrafo segundo —la deducción conjunta «será la suma de la que
    correspondería a cada uno si la declaración fuera individual»—: con el mismo orden de hijo, dos
    contribuyentes en conjunta suman 2 × 450,00 = 900,00, que es la cuantía del apartado 1.
    **Lo que la interfaz no expresa** es el supuesto del art. 6 quater.4 y del art. 6 ter.5, párrafo
    segundo, cuando el número de hijos de cada progenitor da importes distintos: la suma de las dos
    mitades exige dos órdenes de hijo —o el importe ya resuelto por el llamador— y la
    `catala-metadata` congelada solo admite uno. No se modela con una aproximación: queda declarado
    como hueco de contrato, y por eso el ticket sigue `pendiente` (informe de la tanda, §4).

## Texto literal

###### Artículo 6 ter. Deducción por nacimiento.

1\. Por cada nacimiento de un hijo o una hija en el periodo impositivo que dé derecho a la aplicación del mínimo por descendientes previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, los contribuyentes podrán deducir de la cuota íntegra autonómica las siguientes cantidades:

a) Por el primer hijo o hija: 900 euros.

b) Por el segundo hijo o hija: 1.200 euros.

c) Por el tercer hijo o hija: 1.500 euros.

d) Por el cuarto hijo o hija y siguientes: 1.800 euros.

La aplicación de estas deducciones no puede dar como resultado una cuota líquida negativa, sin perjuicio de lo que prevén los apartados 6, 7 y 9 de este artículo.

2\. A efectos de determinar el derecho a esta deducción y el número de orden del hijo nacido, se tendrán en cuenta los hijos que convivan con el contribuyente y para los cuales se pueda aplicar el mínimo por descendientes mencionado en el apartado anterior en la fecha de devengo del impuesto, y se computarán tanto los hijos naturales como los adoptivos.

3\. La aplicación de esta deducción requiere que se verifiquen los siguientes requisitos:

a) Que el contribuyente haya sido residente fiscal en las Illes Balears el ejercicio anterior al del nacimiento.

b) Que la base imponible total no supere el importe de 52.800 euros en el caso de tributación individual y de 84.480 euros en el de tributación conjunta.

Sin embargo, en el caso de familias numerosas, o de las familias monoparentales previstas en el artículo 7.7 de la Ley 8/2018, de 31 de julio, de apoyo a las familias, los límites de renta a los que hace referencia la letra b) anterior se incrementarán un 20 %.

Asimismo, los contribuyentes que superen los límites de renta mencionados en esta letra b) tendrán derecho a aplicar el 50 % de la deducción correspondiente.

4\. Cuando concurran dos progenitores con derecho ambos o solo uno de ellos a la deducción, y no opten por la tributación conjunta entre ellos, el importe de la deducción que corresponda a cada uno de los que tienen derecho a la deducción será del 50% de este importe.

5\. De acuerdo con el apartado anterior, en caso de que el número de hijos de cada progenitor dé lugar a la aplicación de un importe diferente, cada uno se aplicará la mitad de la deducción que le corresponda en función del número de hijos preexistente.

Si se verifica la circunstancia prevista en el párrafo anterior de este apartado y la declaración es conjunta, la deducción será la suma de la que correspondería a cada progenitor si la declaración fuera individual.

6\. Los contribuyentes con derecho a la aplicación de esta deducción pueden solicitar a la consejería competente en materia de hacienda, en los términos que se establezcan mediante una orden de la persona titular de dicha consejería, el abono anticipado de esta deducción, que será, en su caso, objeto de regularización en el momento de presentar la declaración del impuesto.

El eventual exceso del importe del pago anticipado respecto del límite a la deducción que prevé el último párrafo del apartado 1 tiene la consideración de renta a los efectos de lo que dispone el apartado 9, ambos de este artículo.

7\. En el caso de que esta deducción concurra con otras deducciones autonómicas, esta se aplicará en primer lugar.

Si hay insuficiencia de cuota, de manera que no se pueda aplicar esta deducción en la cuantía total, el contribuyente puede solicitar a la consejería competente en materia de hacienda, en los términos que se fijen mediante una orden de la persona titular de la citada consejería, el abono del importe que no se haya podido deducir, que tiene la consideración de renta a los efectos de lo que dispone el apartado 9 de este artículo.

8\. Esta deducción será incompatible con la percepción de ayudas y prestaciones públicas concedidas u otorgadas por la Comunidad Autónoma de las Illes Balears por causa de nacimiento.

9\. La renta imputable al contribuyente que pueda resultar de lo que prevén los apartados 6 y 7 de este artículo tiene la consideración de prestación pública por nacimiento a los efectos del artículo 7.h) de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas.

###### Artículo 6 quater. Deducción por adopción.

1\. Por cada adopción en el periodo impositivo de un hijo o una hija que dé derecho a la aplicación del mínimo por descendientes previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, los contribuyentes podrán deducir de la cuota íntegra autonómica las siguientes cantidades:

a) Por el primer hijo o hija: 900 euros.

b) Por el segundo hijo o hija: 1.200 euros.

c) Por el tercer hijo o hija: 1.500 euros.

d) Por el cuarto hijo o hija y siguientes: 1.800 euros.

La aplicación de estas deducciones no puede dar como resultado una cuota líquida negativa, sin perjuicio de lo que prevén los apartados 6 y 9 de este artículo.

2\. A efectos de determinar el derecho a esta deducción y el número de orden del hijo adoptado, se tendrán en cuenta los hijos que convivan con el contribuyente y para los cuales se pueda aplicar el mínimo por descendentes mencionado en el apartado anterior en la fecha de devengo del impuesto, y se computarán tanto los hijos naturales como los adoptivos.

3\. Cuando concurran dos contribuyentes con derecho a la deducción y no opten por la tributación conjunta, el importe se prorrateará entre estos a partes iguales.

4\. De acuerdo con el apartado anterior, en caso de que el número de hijos de cada contribuyente dé lugar a la aplicación de un importe diferente, cada uno se aplicará la mitad de la deducción que les corresponda en función del número de hijos preexistente.

Si se da esta circunstancia y la declaración es conjunta, la deducción será la suma de la que correspondería a cada uno si la declaración fuera individual.

5\. La aplicación de esta deducción exigirá que la base imponible total no supere el importe de 33.000 euros en el caso de tributación individual y de 52.800 euros en el caso de tributación conjunta.

No obstante, en el caso de las familias numerosas, o de las familias monoparentales previstas en el artículo 7.7 de la Ley 8/2018, de 31 de julio, de apoyo a las familias, los límites de renta a que hace referencia el párrafo anterior tendrán que incrementarse en un 20 %.

6\. En caso de que esta deducción concurra con otras deducciones autonómicas, esta se aplicará en primer lugar.

Si hay insuficiencia de cuota, de manera que no se pueda aplicar esta deducción en la cuantía total, el contribuyente puede solicitar a la consejería competente en materia de hacienda, en los términos que se fijen mediante una orden de la persona titular de la citada consejería, el abono del importe que no se haya podido deducir, que tiene la consideración de renta a los efectos de lo que dispone el apartado 9.

7\. La deducción solo se aplicará en el periodo impositivo en que se haya inscrito la adopción en el Registro Civil.

8\. Esta deducción no es aplicable en el caso de la adopción del hijo del cónyuge o de la pareja de hecho.

Asimismo, esta deducción es incompatible con la percepción de ayudas y prestaciones públicas concedidas u otorgadas por la comunidad autónoma de las Illes Balears por causa de nacimiento.

9\. La renta imputable al contribuyente que pueda resultar de lo que prevé el apartado 6 de este artículo tiene la consideración de prestación pública por adopción a los efectos del artículo 7.h) de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/illes_balears.json`, ticket
`W2-IB-12`, huella `a3eb9ebb90ef4c896c2c74ad6efb48d1b7ed9536e916b046504c4762d8651676`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope BalearicIslandsBirthDeduction:
  # Art. 6 ter.1, en la redacción de la disposición final 67.11 de la Ley 4/2026: 900 euros por
  # el primer hijo o hija, 1.200 por el segundo, 1.500 por el tercero y 1.800 por el cuarto y
  # siguientes. El número de orden se determina con los hijos que convivan con el contribuyente
  # y den derecho al mínimo por descendientes en la fecha de devengo (apartado 2).
  input newborn_child_order content integer
  # Art. 6 ter.4 y 5: «el importe de la deducción que corresponda a cada uno de los que tienen
  # derecho a la deducción será del 50% de este importe» cuando concurran dos progenitores y no
  # opten por la conjunta. Es una fracción legal fija, no un prorrateo por número de
  # declarantes.
  input both_parents_entitled_and_separate_filing content boolean
  # Art. 6 ter.3.a): residencia fiscal en las Illes Balears el ejercicio anterior al del
  # nacimiento (hecho del llamador).
  # Art. 6 ter.3.b): «la base imponible total no supere el importe de 52.800 euros en el caso de
  # tributación individual y de 84.480 euros en el de tributación conjunta», incrementados en un
  # 20 % para familias numerosas o monoparentales del art. 7.7 de la Ley 8/2018. Por encima de
  # esos límites «tendrán derecho a aplicar el 50 % de la deducción correspondiente».
  input large_family_or_single_parent_category content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 6 ter.8: la deducción es incompatible con la percepción de ayudas y prestaciones
  # públicas de la comunidad autónoma por causa de nacimiento (hecho del llamador).
  input regional_birth_public_aid_received content boolean
  internal income_limit content decimal
  internal income_limit_met content boolean
  internal full_deduction content decimal
  internal applicable_deduction content decimal
  output birth_deduction content money

declaration scope BalearicIslandsAdoptionDeduction:
  # Art. 6 quater.1, en la redacción de la disposición final 67.12 de la Ley 4/2026: 900 euros
  # por el primer hijo o hija, 1.200 por el segundo, 1.500 por el tercero y 1.800 por el cuarto
  # y siguientes, por cada adopción del periodo impositivo que dé derecho al mínimo por
  # descendientes.
  input adopted_child_order content integer
  # Art. 6 quater.3: «cuando concurran dos contribuyentes con derecho a la deducción y no opten
  # por la tributación conjunta, el importe se prorrateará entre estos a partes iguales».
  input taxpayers_sharing_deduction content integer
  # Art. 6 quater.5: límite de renta de 33.000 / 52.800 euros, incrementado en un 20 % para
  # familias numerosas o monoparentales del art. 7.7 de la Ley 8/2018.
  input large_family_or_single_parent_category content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 6 quater.7 y 8: la deducción se aplica en el periodo en que se inscribe la adopción en
  # el Registro Civil, no alcanza al hijo del cónyuge o de la pareja de hecho y es incompatible
  # con las ayudas autonómicas por causa de nacimiento (hechos del llamador).
  input regional_birth_public_aid_received content boolean
  internal income_limit content decimal
  internal income_limit_met content boolean
  internal full_deduction content decimal
  output adoption_deduction content money
```

## Implementación

```catala
scope BalearicIslandsBirthDeduction:
  # Art. 6 ter.3.b): «la base imponible total no supere el importe de 52.800 euros en el caso de
  # tributación individual y de 84.480 euros en el de tributación conjunta», y «en el caso de
  # familias numerosas, o de las familias monoparentales previstas en el artículo 7.7 de la Ley
  # 8/2018, … los límites de renta … se incrementarán un 20 %». El incremento es exacto en
  # `decimal` y da las cuatro cifras del Manual: 52.800, 63.360, 84.480 y 101.376 euros.
  definition income_limit equals
    (if filing_mode = Individual then (decimal of $52,800.00) else (decimal of $84,480.00))
    * (if large_family_or_single_parent_category then 1.2 else 1.0)

  # Art. 6 ter.3.b): «no supere» es `<=` (ADR 003 §1.1). La suma de la base imponible general y la
  # del ahorro se hace en `decimal` para que ningún redondeo de `money` desplace el umbral (ADR 003
  # §3.a), y una base negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF; ADR 003 §4.1):
  # no impide cumplir el límite ni se recorta.
  definition income_limit_met equals
    ((decimal of general_tax_base) + (decimal of savings_tax_base)) <= income_limit

  # Art. 6 ter.1, letras a) a d): «Por el primer hijo o hija: 900 euros. … Por el segundo …: 1.200
  # euros. … Por el tercero …: 1.500 euros. … Por el cuarto … y siguientes: 1.800 euros». El orden
  # llega del llamador, ya depurado con el apartado 2 (decisión 1); por debajo del primer hijo no
  # hay cuantía legal y el cero documenta la precondición (ADR 003 §4.4).
  definition full_deduction equals
    if newborn_child_order >= 4 then decimal of $1,800.00
    else if newborn_child_order = 3 then decimal of $1,500.00
    else if newborn_child_order = 2 then decimal of $1,200.00
    else if newborn_child_order = 1 then decimal of $900.00
    else 0.0

  # Art. 6 ter.3.b), párrafo tercero: quien supera los límites de renta «tendrá derecho a aplicar el
  # 50 % de la deducción correspondiente», y art. 6 ter.4: «el importe de la deducción que
  # corresponda a cada uno de los que tienen derecho a la deducción será del 50% de este importe»
  # cuando concurran dos progenitores y no opten por la conjunta. Son dos fracciones legales fijas
  # que se componen en `decimal` sobre la misma magnitud, sin redondeo intermedio (ADR 003 §3.d.1).
  definition applicable_deduction equals
    full_deduction
    * (if income_limit_met then 1.0 else 0.5)
    * (if both_parents_entitled_and_separate_filing then 0.5 else 1.0)

  # Art. 6 ter.1: los contribuyentes «podrán deducir de la cuota íntegra autonómica» la cuantía de
  # la letra que corresponda al orden del hijo. La conversión a `money` es única, al final (ADR 003
  # §3.d.1), y el suelo en `$0` es la regla de las deducciones en cuota (ADR 003 §4.1).
  label birth_deduction_art_6_ter
  definition birth_deduction equals
    Money.max of ($0, ($1.00 * applicable_deduction))

  # Art. 6 ter.8: «Esta deducción será incompatible con la percepción de ayudas y prestaciones
  # públicas concedidas u otorgadas por la Comunidad Autónoma de las Illes Balears por causa de
  # nacimiento». La incompatibilidad prevalece sobre la concesión, que es el `label` anterior, y se
  # declara con una condición positiva encadenada: ningún `not` esconde el conflicto (AGENTS.md
  # §1.2 y ADR 003 §4.3). El hecho llega resuelto del llamador (decisión 9).
  label regional_birth_aid_incompatibility_art_6_ter_8
  exception birth_deduction_art_6_ter
  definition birth_deduction
  under condition regional_birth_public_aid_received
  consequence equals $0
```

```catala
scope BalearicIslandsAdoptionDeduction:
  # Art. 6 quater.5: «la base imponible total no supere el importe de 33.000 euros en el caso de
  # tributación individual y de 52.800 euros en el caso de tributación conjunta» y, «en el caso de
  # las familias numerosas, o de las familias monoparentales previstas en el artículo 7.7 de la Ley
  # 8/2018, … los límites de renta … tendrán que incrementarse en un 20 %»: 39.600 y 63.360 euros.
  definition income_limit equals
    (if filing_mode = Individual then (decimal of $33,000.00) else (decimal of $52,800.00))
    * (if large_family_or_single_parent_category then 1.2 else 1.0)

  # Art. 6 quater.5: «no supere» es `<=` (ADR 003 §1.1) y la suma de las dos bases imponibles se
  # hace en `decimal`, sin redondeo de `money` intermedio (ADR 003 §3.a). El apartado 5 no prevé la
  # reducción a la mitad del art. 6 ter.3.b), párrafo tercero: quien supera el límite no tiene
  # deducción por adopción (decisión 6). Una base negativa se conserva con su signo (ADR 003 §4.1).
  definition income_limit_met equals
    ((decimal of general_tax_base) + (decimal of savings_tax_base)) <= income_limit

  # Art. 6 quater.1, letras a) a d): «Por el primer hijo o hija: 900 euros. … Por el segundo …:
  # 1.200 euros. … Por el tercero …: 1.500 euros. … Por el cuarto … y siguientes: 1.800 euros», por
  # cada adopción del periodo impositivo que dé derecho al mínimo por descendientes. El orden llega
  # del llamador, ya depurado con el apartado 2 (decisión 1).
  definition full_deduction equals
    if adopted_child_order >= 4 then decimal of $1,800.00
    else if adopted_child_order = 3 then decimal of $1,500.00
    else if adopted_child_order = 2 then decimal of $1,200.00
    else if adopted_child_order = 1 then decimal of $900.00
    else 0.0

  # Art. 6 quater.5: sin el límite de renta cumplido no hay deducción. La adopción no hereda la
  # reducción a la mitad que el art. 6 ter.3.b), párrafo tercero, concede al nacimiento: el apartado
  # 5 no la prevé (decisión 6). Es la regla base del importe y la concede la excepción positiva de
  # abajo, sin ningún `not` que esconda el supuesto (AGENTS.md §1.2).
  label no_right_to_adoption_deduction_art_6_quater_5
  definition adoption_deduction equals $0

  # Art. 6 quater.1: la cuantía de la letra que corresponda al orden del hijo adoptado, 900, 1.200,
  # 1.500 o 1.800 euros. Art. 6 quater.3: «Cuando concurran dos contribuyentes con derecho a la
  # deducción **y no opten por la tributación conjunta**, el importe se prorrateará entre estos a
  # partes iguales»: el reparto es de la declaración individual y no del número de contribuyentes, de
  # modo que en conjunta el importe no se divide (art. 6 quater.4, párrafo segundo: la deducción
  # conjunta es «la suma de la que correspondería a cada uno si la declaración fuera individual», y
  # con el mismo orden de hijo esa suma es el importe íntegro). La fracción de reparto se compone en
  # `decimal` con el divisor blindado por `Integer.max of (n, 1)` (ADR 003 §4.4) y queda en `(0, 1]`;
  # la conversión a `money` es única, al final (ADR 003 §3.d.1), y el suelo en `$0` es la regla de las
  # deducciones en cuota (ADR 003 §4.1).
  label adoption_deduction_art_6_quater_1_and_3
  exception no_right_to_adoption_deduction_art_6_quater_5
  definition adoption_deduction
  under condition income_limit_met
  consequence equals
    Money.max of ($0,
      ($1.00
       * (full_deduction
          * (if filing_mode = Individual
             then 1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))
             else 1.0))))

  # Art. 6 quater.8: «esta deducción es incompatible con la percepción de ayudas y prestaciones
  # públicas concedidas u otorgadas por la comunidad autónoma de las Illes Balears por causa de
  # nacimiento». Prevalece sobre la concesión, que es el `label` anterior, y se declara con una
  # condición positiva encadenada (AGENTS.md §1.2 y ADR 003 §4.3).
  label regional_birth_aid_incompatibility_art_6_quater_8
  exception adoption_deduction_art_6_quater_1_and_3
  definition adoption_deduction
  under condition regional_birth_public_aid_received
  consequence equals $0
```
