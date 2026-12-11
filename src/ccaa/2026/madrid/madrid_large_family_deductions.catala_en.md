> Module Madrid_large_family_deductions
> Using Fiscal_types

# W2-M-14 — Deducción por la obtención de la condición de familia numerosa y para familias con dos o más descendientes e ingresos reducidos (arts. 13 bis y 14)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas) que siguen a cada precepto, que no forman
parte del texto articulado: el art. 13 bis lo añadió, con efectos desde el 1 de enero de 2023, el
art. único.8 de la Ley 3/2023, de 16 de marzo, y lo modificó el art. único.17 de la Ley 13/2023, de
15 de diciembre, con efectos para los períodos impositivos que se inicien a partir del 1 de enero de
2023; el art. 14 lo modificó el art. único.18 de la misma Ley 13/2023. El fichero fijado no contiene
redacción posterior de ninguno de los dos en el cuerpo (`sources/README.md`).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-14`, huella
`b6cf3042923bb9e89d930895a791b30df1ac17ef5a4c74f38e4523e62f6c7b1b`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration enumeration MadridLargeFamilyCategory:
  -- General
  -- Special

declaration scope MadridLargeFamilyDeduction:
  # Art. 13 bis: 50 % de la cuota íntegra autonómica en la categoría general,
  # con el límite de 6.186 euros individuales y 12.372 conjuntos, y 100 % en la
  # especial, con el límite de 12.372 euros individuales y 24.744 conjuntos.
  input regional_gross_tax content money
  input large_family_category content MadridLargeFamilyCategory
  input filing_mode content Fiscal_types.FilingMode
  internal deduction_amount content decimal
  internal annual_cap content money
  output large_family_deduction content money

declaration scope MadridLowIncomeLargeFamilyDeduction:
  # Art. 14: 10 % de la cuota íntegra autonómica minorada en el resto de
  # deducciones autonómicas y en la parte estatal aplicada sobre ella, si la
  # suma de bases imponibles no supera 24.744 euros.
  input regional_gross_tax content money
  input other_regional_deductions content money
  input state_deductions_against_regional_gross_tax content money
  input general_tax_base content money
  input savings_tax_base content money
  input entitled_descendants_count content integer
  internal remaining_regional_gross_tax content decimal
  internal deduction_amount content decimal
  output low_income_large_family_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **El tope del art. 13 bis recae sobre la deducción, no sobre la cuota.** El apartado 1 concede «el
   50 por ciento de la cuota íntegra autonómica, con el límite de 6.186 euros en tributación
   individual y de 12.372 euros en tributación conjunta» y, para la categoría especial, «el 100 por
   ciento de la cuota íntegra, con el límite de 12.372 euros en tributación individual y de 24.744
   euros en tributación conjunta». El límite acompaña al importe que se deduce, así que la regla es
   `min(porcentaje × cuota, tope)` y el interno `annual_cap` guarda ese tope; el Manual práctico de
   Renta 2025 de la AEAT (Parte 2, Deducciones autonómicas, Comunidad de Madrid, «Por la obtención
   de la condición de familia numerosa de categoría general o especial») también los presenta como
   «límites máximos» de la deducción. La otra lectura —topar la cuota antes de aplicar el
   porcentaje— daría 3.093 euros en la categoría general individual, la mitad de los 6.186 que fija
   la ley, y convertiría el tope de la categoría especial conjunta en una deducción máxima de 12.372
   euros, justo la mitad de los 24.744 del texto.
2. **La categoría y la modalidad de tributación eligen porcentaje y tope; no son excepciones legales
   encadenadas.** La enumeración congelada `MadridLargeFamilyCategory` es cerrada y
   `Fiscal_types.FilingMode` tiene dos constructores que se excluyen, de modo que las cuatro
   combinaciones no pueden concurrir sobre el mismo contribuyente y no hay `Conflict` que resolver
   con `label`/`exception` (`AGENTS.md` §1.2 y ADR 003 §4.3): la elección se escribe con `if` sobre
   los dos enumerados. La tabla del apartado 1 queda así: (general, individual) 50 % con tope
   6.186,00 euros; (general, conjunta) 50 % con tope 12.372,00 euros; (especial, individual) 100 %
   con tope 12.372,00 euros; (especial, conjunta) 100 % con tope 24.744,00 euros.
3. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** El porcentaje se aplica en `decimal` sobre
   `decimal of regional_gross_tax` —el interno `deduction_amount`—, la conversión a `money` se hace
   una sola vez con `$1.00 * deduction_amount` y el tope se compara después, entre un importe ya
   exacto al céntimo y otro que lo es por definición (ADR 003 §3.b). El `money` intermedio
   `annual_cap` es legítimo porque es él mismo un importe legal con nombre propio (ADR 003 §3.c.2).
   Encadenar el porcentaje y el tope sobre `money` redondearía dos veces y se apartaría del céntimo
   de la AEAT: con una cuota de 12.371,98 euros el 50 % es 6.185,99 exacto, y con 12.372,02 el
   resultado sin tope sería 6.186,01, que el límite devuelve a 6.186,00.
4. **El art. 14 es la última deducción y su base es la cuota íntegra autonómica minorada en el resto
   (ADR 004 §3).** El apartado único describe «el importe resultante de minorar la cuota íntegra
   autonómica en el resto de deducciones autonómicas aplicables en la Comunidad de Madrid y la parte
   de deducciones estatales que se apliquen sobre dicha cuota íntegra autonómica», de modo que el
   *scope* recibe las tres magnitudes ya formadas —`regional_gross_tax`,
   `other_regional_deductions` y `state_deductions_against_regional_gross_tax`— y no reconstruye
   ninguna de las deducciones que las componen. El Manual de ayuda de Renta 2025 de la AEAT (Modelo
   100, epígrafe 10.12.7, «Para familias con dos o más descendientes e ingresos reducidos») precisa
   que del «resto de deducciones autonómicas» se excluye la deducción «Por inversiones de nuevos
   contribuyentes procedentes del extranjero», «que se aplicará en el último lugar»: el llamador no
   la incluye en `other_regional_deductions` y la resta después de esta, en el integrador autonómico.
   La parte estatal es el 50 % de las deducciones de los arts. 68.2 a 68.5 que el art. 77.1.a) de la
   LIRPF imputa a la cuota autonómica, también ya calculada.
5. **La minoración del art. 14 se acota en cero y la deducción en `$0`.** El interno
   `remaining_regional_gross_tax` es `decimal` por la `catala-metadata` congelada y se acota con
   `Decimal.max of 0.0, (…)` antes de aplicar el 10 por ciento, que es lo que manda el ADR 004 §3
   («se acota en $0 si esa diferencia es negativa»): una cuota íntegra ya consumida por el resto de
   deducciones no genera una base negativa. Sobre la salida se aplica además la regla de las
   deducciones en cuota de la Oleada 2, `Money.max of $0, (…)` (ADR 003 §4.1), para que un dato
   fuera de dominio del llamador —una cuota íntegra autonómica negativa— no devuelva un importe
   negativo; es la clase de entrada `negative_money` del ticket. El acotado no convierte el dato
   fuera de dominio en una minoración (ADR 003 §4.4).
6. **«dos o más descendientes» es `entitled_descendants_count >= 2`.** El requisito del art. 14 es
   que los descendientes «generen a su favor el derecho a la aplicación del correspondiente mínimo
   establecido por la normativa reguladora del impuesto», y el número de esos descendientes entra ya
   determinado por el llamador —es el mismo dato del mínimo por descendientes y no se reconstruye
   aquí (ADR 003 §4.2)—. El umbral es de números enteros y ambos extremos son cerrados (ADR 003
   §1.2.4): dos descendientes con derecho abren la deducción y uno la deja fuera. El contador es una
   precondición del llamador (entero ≥ 0) y no hay ningún divisor que proteger con
   `Integer.max of (…, 1)`, porque el *scope* no divide por él.
7. **«cuya suma de bases imponibles no sea superior a 24.744 euros» es `<=` (ADR 003 §1.1).** «No sea
   superior a» incluye el valor exacto, así que 24.744,00 euros dan derecho a la deducción y
   24.744,01 no; la frontera se prueba en 24.743,99, 24.744,00 y 24.744,01 euros. La comparación es
   entre dos importes en `money`, exacta al céntimo, y no entre porcentajes: el ADR 003 §3.a no
   interviene y no hay redondeo que desplace el umbral.
8. **La suma de bases del párrafo segundo: contrato del llamador y hueco del contrato congelado.** El
   párrafo tercero del art. 14 fija que «para cada contribuyente, se considerará como base imponible
   a la suma de la base imponible general y del ahorro», y por eso el *scope* suma `general_tax_base`
   y `savings_tax_base`. El párrafo segundo manda adicionar también «las de los contribuyentes que
   tengan derecho, por los mismos descendientes, a la aplicación del mínimo correspondiente» y «las
   de los propios descendientes que dan derecho al citado mínimo», y esas bases no están en la
   `catala-metadata` congelada: en tributación conjunta las dos entradas son las bases de la unidad
   familiar del art. 84 y la suma ya las comprende, pero en tributación individual con otro
   progenitor o con descendientes que presenten su propia declaración el *scope* solo ve las del
   contribuyente. Es un límite del contrato congelado y queda como duda 1 del cierre; el *scope* no
   reinventa la magnitud ni la reparte (ADR 003 §4.2).
9. **El límite de base imponible del art. 18.2 y la ventana de tres ejercicios del art. 13 bis.2 los
   aporta el llamador.** El art. 18.2 —en la redacción que cita el Manual práctico de Renta 2025 para
   esta deducción— exige que la suma de bases imponibles del contribuyente y del resto de miembros de
   su unidad familiar no supere 30.930 euros por miembro, y el art. 13 bis.2 permite aplicar la
   deducción «en el período impositivo en que surta efectos el reconocimiento de la condición de
   familia numerosa … y en los dos siguientes». Ninguna de las dos cosas está en la
   `catala-metadata` congelada: el límite lo resuelve
   `Madrid_deduction_limits.MadridDeductionsIncomeLimits` (ticket W2-M-17) y el llamador solo
   invoca el *scope* en un ejercicio de la ventana y con el límite cumplido. El *scope* calcula el
   importe del ejercicio y no reconstruye la serie ni el reconocimiento (ADR 003 §4.2 y §4.4).
10. **Ninguna condición negativa en las reglas generales (AGENTS.md §1.2).** El art. 14 se modela con
    una regla general de `$0` y una sola excepción encadenada que es el supuesto con derecho
    completo —dos o más descendientes con derecho al mínimo **y** suma de bases dentro del umbral—,
    tal como el precepto lo escribe en una sola frase con dos requisitos. No hay dos supuestos
    legales que puedan concurrir sobre la misma salida ni, por tanto, ningún `Conflict` que
    silenciar, y `check_legal_text.py` no encuentra aquí ninguna condición `not`.

## Artículo 13 bis. Deducción por la obtención de la condición de familia numerosa de categoría general o especial.

1\. Los contribuyentes que obtengan la condición de titulares de una familia numerosa de categoría general podrán deducir el 50 por ciento de la cuota íntegra autonómica, con el límite de 6.186 euros en tributación individual y de 12.372 euros en tributación conjunta. La deducción será del 100 por ciento de la cuota íntegra, con el límite de 12.372 euros en tributación individual y de 24.744 euros en tributación conjunta, para los que obtengan la condición de titulares de una familia numerosa de categoría especial.

A tal efecto, se considerará que se obtiene la condición de titular de una familia numerosa cuando tenga efectos el reconocimiento de dicha condición de acuerdo con la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

2\. La deducción establecida en este artículo podrá aplicarse en el período impositivo en que surta efectos el reconocimiento de la condición de familia numerosa de categoría general o especial y en los dos siguientes.

El apartado 1 describe una sola operación —un porcentaje de la cuota íntegra autonómica, acotado por
un límite máximo— que depende de dos datos del contribuyente: la categoría del título de familia
numerosa y la modalidad de tributación (decisiones 1 a 3). El apartado 2 fija la condición de titular
por remisión al reconocimiento de la Ley 40/2003 y la ventana de tres ejercicios, que son contrato
del llamador (decisión 9), y el límite de base imponible de los arts. 10 a 13 bis está en el art.
18.2, también fuera de este *scope*.

```catala
scope MadridLargeFamilyDeduction:
  # Art. 13 bis.1: «el 50 por ciento de la cuota íntegra autonómica» en la categoría general y «el
  # 100 por ciento de la cuota íntegra» en la especial. El porcentaje se aplica en `decimal` sobre
  # la cuota y no hay ningún redondeo en este paso (ADR 003 §3.a y §3.c.1).
  label deduction_amount_art_13_bis_1
  definition deduction_amount equals
    (decimal of regional_gross_tax)
    * (if large_family_category = General then 50% else 100%)

  # Art. 13 bis.1: los límites máximos son 6.186 euros individuales y 12.372 conjuntos en la
  # categoría general, y 12.372 individuales y 24.744 conjuntos en la especial. La categoría y la
  # modalidad de tributación son enumerados cerrados y excluyentes, así que se eligen con `if` y no
  # con excepciones encadenadas (decisión 2; AGENTS.md §1.2 y ADR 003 §4.3). El tope es un importe
  # legal con nombre propio, de modo que el `money` intermedio es legítimo (ADR 003 §3.c.2).
  label annual_cap_art_13_bis_1
  definition annual_cap equals
    (if large_family_category = General
     then (if filing_mode = Individual then $6,186.00 else $12,372.00)
     else (if filing_mode = Individual then $12,372.00 else $24,744.00))

  # Art. 13 bis.1: la deducción es el porcentaje de la cuota acotado por el límite máximo (decisión
  # 1). La conversión de la cadena `decimal` a `money` se hace una sola vez, en este producto, y el
  # tope se aplica después entre importes exactos al céntimo (ADR 003 §3.b, §3.c.1 y §3.d.1). El
  # resultado se acota en `$0` porque una deducción en cuota nunca es negativa (ADR 003 §4.1):
  # `Money.min` y `Money.max` llevan el último argumento entre paréntesis por la precedencia de
  # `docs/CATALA_1X_SPEC.md` §6.
  label large_family_deduction_art_13_bis_1
  definition large_family_deduction equals
    Money.max of $0, (Money.min of annual_cap, ($1.00 * deduction_amount))
```

## Artículo 14. Deducción para familias con dos o más descendientes e ingresos reducidos.

Los contribuyentes que tengan dos o más descendientes que generen a su favor el derecho a la aplicación del correspondiente mínimo establecido por la normativa reguladora del impuesto y cuya suma de bases imponibles no sea superior a 24.744 euros podrán aplicar una deducción del 10 por 100 del importe resultante de minorar la cuota íntegra autonómica en el resto de deducciones autonómicas aplicables en la Comunidad de Madrid y la parte de deducciones estatales que se apliquen sobre dicha cuota íntegra autonómica.

Para calcular la suma de bases imponibles se adicionarán las siguientes:

a) Las de los contribuyentes que tengan derecho, por los mismos descendientes, a la aplicación del mínimo correspondiente tanto si declaran individual como conjuntamente.

b) Las de los propios descendientes que dan derecho al citado mínimo.

A estos efectos, para cada contribuyente, se considerará como base imponible a la suma de la base imponible general y del ahorro.

El precepto tiene dos requisitos —dos o más descendientes con derecho al mínimo por descendientes y
una suma de bases imponibles dentro del umbral— y una sola operación: el 10 por 100 del importe que
resulta de minorar la cuota íntegra autonómica en el resto de las deducciones autonómicas y en la
parte estatal aplicada sobre ella (decisiones 4 a 7). La deducción es la última de la cadena
autonómica y su base se acota en cero si las demás deducciones la consumen (decisión 5), mientras
que la suma de bases del párrafo segundo solo la ve el *scope* en la parte que el contrato congelado
le entrega (decisión 8).

```catala
scope MadridLowIncomeLargeFamilyDeduction:
  # Art. 14: «el importe resultante de minorar la cuota íntegra autonómica en el resto de
  # deducciones autonómicas aplicables en la Comunidad de Madrid y la parte de deducciones estatales
  # que se apliquen sobre dicha cuota íntegra autonómica». Las tres magnitudes llegan ya formadas y
  # la resta se arrastra en `decimal`, sin redondeo antes del porcentaje (ADR 003 §3.c.1). El
  # resultado se acota en cero porque el ADR 004 §3 lo manda: una cuota ya consumida no genera una
  # base negativa (decisión 5).
  # Wave Gate 2A: las dos deducciones que minoran la cuota llegan de fuera de dominio y se acotan
  # en `$0` por separado, de modo que un importe negativo no aumente la base del 10 % por encima del
  # límite legal (ADR 003 §4.1).
  label remaining_regional_gross_tax_art_14
  definition remaining_regional_gross_tax equals
    Decimal.max of 0.0,
      ((decimal of regional_gross_tax)
       - (decimal of (Money.max of $0, other_regional_deductions))
       - (decimal of (Money.max of $0, state_deductions_against_regional_gross_tax)))

  # Art. 14: «una deducción del 10 por 100 del importe resultante». El porcentaje se aplica en
  # `decimal` y la conversión a `money` se hará una sola vez en la consecuencia (ADR 003 §3.a y
  # §3.d.1).
  label deduction_amount_art_14
  definition deduction_amount equals
    remaining_regional_gross_tax * 10%

  # Art. 14: sin los dos requisitos del precepto no hay deducción. Es la regla general y no niega
  # nada: el supuesto con derecho va como excepción en el orden del texto (decisión 10).
  label no_right_to_low_income_large_family_deduction_art_14
  definition low_income_large_family_deduction equals $0

  # Art. 14: el supuesto con derecho pide «dos o más descendientes que generen … el derecho a la
  # aplicación del correspondiente mínimo» (umbral de enteros cerrado por los dos extremos, ADR 003
  # §1.2.4) y «cuya suma de bases imponibles no sea superior a 24.744 euros» —desigualdad no
  # estricta, ADR 003 §1.1—, con la base imponible de cada contribuyente formada por «la suma de la
  # base imponible general y del ahorro» (decisión 8). La conversión a `money` es única y la salida
  # se acota en `$0` porque una deducción en cuota nunca es negativa (ADR 003 §3.d.1 y §4.1).
  label low_income_large_family_deduction_art_14
  exception no_right_to_low_income_large_family_deduction_art_14
  definition low_income_large_family_deduction
  under condition
    entitled_descendants_count >= 2
    and (general_tax_base + savings_tax_base) <= $24,744.00
  consequence equals
    Money.max of $0, ($1.00 * deduction_amount)
```
