> Module Extremadura_veterinary_expenses_deduction
> Using Fiscal_types

# W2-EX-14 — Deducción por gastos veterinarios de animales de compañía y perros de asistencia

Decreto Legislativo 1/2018, de 10 de abril, por el que se aprueba el texto refundido de las
disposiciones legales de la Comunidad Autónoma de Extremadura en materia de tributos cedidos por el
Estado. El art. 11 nonies se copia sin modificar de
`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (`BOE-A-2018-8159`, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`, fijado en `sources/MANIFEST.json`), líneas 661–692: es
la redacción vigente en 2026, añadida por la disposición final 2.14 de la Ley 2/2026, de 3 de agosto,
con efectos desde el 1 de enero de 2026 según su disposición final 7. Las dos notas de consolidación
`<small>` que cierran el precepto se copian como elementos de lista y sin el `>` inicial: fuera de las
directivas Catala un `>` inicial se lee como directiva de módulo y rompe el `typecheck` global.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-14`, huella
`2c66de3ae3e509c2cfa6aadb5a296963ae655b4b9b078659efc6d7d8c0c0d73d`) y se reproduce aquí sin
cambios:

```catala-metadata
declaration scope ExtremaduraVeterinaryExpensesDeduction:
  # Art. 11 nonies.1 y 4: 30 % de las cantidades satisfechas en el período impositivo en concepto
  # de gastos por servicios veterinarios derivados de la tenencia de animales de compañía.
  input companion_animal_veterinary_expenses content money
  # Art. 11 nonies.1 y 2.b): los mismos gastos cuando están vinculados a la tenencia de perros de
  # asistencia o de perros de aviso de víctimas de violencia de género.
  input assistance_dog_veterinary_expenses content money
  # Art. 11 nonies.3, último guión: suma de la base imponible general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal coefficient content decimal
  internal income_limit_met content boolean
  internal veterinary_expenses_total content money
  # Art. 11 nonies.1: 100 euros por declaración, que se incrementan hasta un máximo de 200 euros
  # cuando los gastos estén vinculados a la tenencia de perros de asistencia.
  internal maximum_deduction content money
  output veterinary_expenses_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Un único tope, el del apartado 1, aplicado a la deducción del 30 % de la suma (ADR 007 §2).**
   El sujeto de «El importe máximo de la deducción … incrementándose hasta un máximo de 200 euros» es
   un solo importe y el verbo es «se incrementa»: la norma eleva el techo del mismo importe, no crea
   un segundo tramo sumable. Con gastos de animal de compañía y de perro de asistencia no hay 300
   euros de tope, sino 200 sobre el total. Un tramo adicional habría dicho «adicionales» o habría
   descrito dos deducciones; aquí la única deducción es el 30 % de las cantidades satisfechas. El
   Manual práctico de Renta 2025 de la AEAT no tiene página para este precepto —es nuevo del
   ejercicio 2026—, así que la lectura se apoya en la letra y en la decisión del Planner.

2. **La base es la suma de los dos bloques de gasto, y todos los hechos de calificación son del
   llamador (ADR 003 §4.2).** El apartado 4 exige que los importes estén efectivamente abonados y
   justificados con factura a nombre del contribuyente; el apartado 2.c) acota qué es gasto
   veterinario y excluye los de carácter estético, recreativo o accesorio; el apartado 3 exige la
   titularidad del animal, la pertenencia a la unidad de vinculación del perro de asistencia —o la
   representación legal de la persona usuaria— y la consideración de perro de aviso de víctima de
   violencia de género. Nada de eso se reconstruye en el módulo: las dos entradas llegan ya
   calificadas y atribuidas, y el *scope* no reparte importes ni comprueba facturas.

3. **La condición del tope es tener gasto del bloque de perros de asistencia, no la mera tenencia del
   perro.** El texto dice «cuando los gastos estén vinculados a la tenencia de perros de
   asistencia», de modo que con `$0.00` en ese bloque el máximo es 100,00 y con `$0.01` ya es 200,00.
   La condición se mide sobre el importe y no sobre un booleano de tenencia, que la spec congelada no
   recibe.

4. **«Por declaración» impide prorratear entre cónyuges.** El tope del apartado 1 se aplica una vez
   por declaración y la spec congelada no recibe el número de declarantes con derecho, así que el
   llamador entrega los gastos atribuidos a la declaración y el módulo no divide la cuantía.

5. **El límite de bases del apartado 3 se compara en `money` con `<=`, y la modalidad elige el
   umbral (ADR 003 §1.1 y §3.b).** «No sea superior a» deja dentro el importe exacto: 30.000,00 euros
   en individual y 55.000,00 en conjunta conservan el derecho, y el céntimo siguiente lo retira. El
   art. 12 bis no menciona esta deducción, así que no hay exclusión por límite de renta distinta de
   la del propio apartado 3.

6. **Un solo redondeo (ADR 003 §3.d.1 y §4.1).** El 30 % se compone en `decimal` sobre el total de
   gastos y se convierte a `money` una sola vez con `$1.00 * (…)`; no hay dos productos ni dos
   divisiones encadenados sobre `money`, y el tope del apartado 1 —ya en `money`— entra después del
   producto. Cada sumando de la base y la deducción final se acotan en `$0` por separado, y una base
   imponible general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF).

7. **Las excepciones legales se encadenan, no se hermanan (AGENTS.md §1.2).** La regla base del
   importe es `$0` bajo la etiqueta del requisito del apartado 3 y el derecho a la deducción es su
   única `exception`, con la condición positiva `income_limit_met`. No aparece ningún `not` en un
   `under condition`.

## Artículo 11 nonies. Deducción en la cuota íntegra autonómica por gastos veterinarios.

El apartado 1 fija la magnitud —el 30 % de las cantidades satisfechas por servicios veterinarios— y
el techo por declaración, con el incremento cuando hay gastos de perros de asistencia; el apartado 2
define los animales y los gastos cubiertos; el apartado 3 enumera los requisitos, el último de ellos
la suma de las dos bases imponibles; y el apartado 4 exige la factura a favor del contribuyente como
base de la deducción.

1\. Los contribuyentes podrán aplicar una deducción del 30 % de las cantidades satisfechas en el período impositivo en concepto de gastos por servicios veterinarios derivados de la tenencia de animales de compañía o de perros de asistencia.

El importe máximo de la deducción será de 100 euros por declaración, incrementándose hasta un máximo de 200 euros cuando los gastos estén vinculados a la tenencia de perros de asistencia.

2\. A los efectos de este artículo, se entenderá por:

a) Animales de compañía, los definidos en el párrafo a) del artículo 3 de la Ley 7/2023, de 28 de marzo, de protección de los derechos y el bienestar de los animales o norma que la sustituya.

b) Perros de asistencia, los definidos en el párrafo cc) del artículo 3 de la Ley 7/2023, de 28 de marzo, y en su normativa reglamentaria de desarrollo.

Asimismo, se entenderán comprendidos en esta definición los perros de aviso que, cumpliendo los requisitos establecidos en la normativa estatal que regule la actividad y bienestar de los perros de asistencia, se destinen a la protección y acompañamiento de las personas víctimas de violencia de género, siempre que tengan dicha consideración conforme a lo previsto en la Ley Orgánica 1/2004, de 28 de diciembre, de Medidas de Protección Integral con la Violencia de Género, o en las normas que las sustituyan.

c) Gastos por servicios veterinarios: los correspondientes a consultas veterinarias, vacunaciones, desparasitaciones, pruebas diagnósticas, intervenciones quirúrgicas, tratamientos farmacológicos, hospitalización, servicios de urgencias, atención especializada, así como cualquier otro servicio profesional prestado por personal veterinario legalmente habilitado.

Quedan excluidos los gastos de carácter meramente estético, recreativo o accesorio que no respondan a una necesidad sanitaria del animal.

3\. Serán requisitos para la aplicación de la deducción:

– Que en el caso de animales de compañía se ostente la titularidad en los términos establecidos en el apartado dd) del artículo 3 de la Ley 7/2023, de 28 de marzo, de protección de los derechos y el bienestar de los animales o norma que la sustituya.

– Que en el caso de perros de asistencia el contribuyente forme parte de la unidad de vinculación, o sea el representante legal de la persona usuaria cuando aquella carezca de capacidad de obrar, en los términos establecidos en el Real Decreto 409/2025, de 27 de mayo, por el que se regula la actividad y bienestar de los perros de asistencia o norma que la sustituya.

– Que, en todo caso, la suma de la base imponible general y del ahorro del contribuyente no sea superior a 30.000 euros en tributación individual o 55.000 euros en caso de tributación conjunta.

4\. La base de esta deducción estará constituida por los importes efectivamente abonados por el contribuyente, siempre que se encuentren debidamente justificados mediante la correspondiente factura expedida a su favor por un profesional o centro veterinario legalmente autorizado.

- <small>Se añade por la disposición final 2.14 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

- <small>Téngase en cuenta que esta adición tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

```catala
scope ExtremaduraVeterinaryExpensesDeduction:
  # Art. 11 nonies.1: «una deducción del 30 % de las cantidades satisfechas en el período impositivo
  # en concepto de gastos por servicios veterinarios». El tipo se lleva en `decimal` (ADR 003 §3.a)
  # para que el producto no redondee antes de acotar ni de comparar.
  definition coefficient equals 30%

  # Art. 11 nonies.1 y 4: la base es la suma de los gastos por servicios veterinarios de animales de
  # compañía y de perros de asistencia, ya abonados y acreditados por el llamador. Cada sumando se
  # acota en `$0` por separado y el total vuelve a acotarse: un importe negativo está fuera de
  # dominio y no puede restar del otro bloque (ADR 003 §4.1).
  definition veterinary_expenses_total equals
    Money.max of $0,
      ((Money.max of $0, companion_animal_veterinary_expenses)
       + (Money.max of $0, assistance_dog_veterinary_expenses))

  # Art. 11 nonies.3, último guión: «que, en todo caso, la suma de la base imponible general y del
  # ahorro del contribuyente no sea superior a 30.000 euros en tributación individual o 55.000 euros
  # en caso de tributación conjunta». «No sea superior» es `<=` (ADR 003 §1.1): el importe exacto
  # conserva el derecho y el céntimo siguiente lo retira. La suma y la comparación son `money` contra
  # `money` (ADR 003 §3.b), y una base imponible general negativa se conserva con su signo (arts.
  # 48.a y 50.3 LIRPF, ADR 003 §4.1): el límite se cumple igual y no se recorta.
  definition income_limit_met equals
    if filing_mode = Individual then
      general_tax_base + savings_tax_base <= $30,000.00
    else general_tax_base + savings_tax_base <= $55,000.00

  # Art. 11 nonies.1: «El importe máximo de la deducción será de 100 euros por declaración,
  # incrementándose hasta un máximo de 200 euros cuando los gastos estén vinculados a la tenencia de
  # perros de asistencia». Un único tope (ADR 007 §2): el sujeto es «el importe máximo de la
  # deducción» y el verbo es «se incrementa», de modo que el techo vale 200,00 cuando existe algún
  # gasto del bloque de perros de asistencia y 100,00 en el resto; no se suma un segundo tramo. La
  # condición se mide sobre el importe —con `$0.01` ya es 200,00 y con `$0.00` sigue en 100,00— y no
  # sobre una tenencia del perro, que la spec congelada no recibe. «Por declaración» impide
  # prorratear entre cónyuges: el llamador entrega los gastos de la declaración completa.
  definition maximum_deduction equals
    if assistance_dog_veterinary_expenses > $0 then $200.00 else $100.00

  # Art. 11 nonies.3: sin la suma de las bases imponibles dentro del límite que corresponde a la
  # modalidad de declaración no hay derecho a la deducción. Es la regla base del importe y la concede
  # la excepción positiva de abajo, sin ningún `not` (AGENTS.md §1.2).
  label no_right_to_veterinary_expenses_deduction_art_11_nonies_3
  definition veterinary_expenses_deduction equals $0

  # Art. 11 nonies.1 y 4: la deducción es el 30 % de la base, acotado en el máximo del apartado 1 y
  # nunca por debajo de `$0`. El 30 % se compone en `decimal` y se convierte a `money` una sola vez
  # con `$1.00 * (…)` (ADR 003 §3.d.1): así 30 % × 333,33 = 99,999 redondea a 100,00 en un único
  # paso. El tope entra después del producto, ya en `money`, con `Money.min`, y el suelo del 30 % de
  # una base vacía deja la deducción en `$0` (ADR 003 §4.1).
  label veterinary_expenses_deduction_art_11_nonies_1
  exception no_right_to_veterinary_expenses_deduction_art_11_nonies_3
  definition veterinary_expenses_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      (Money.min of maximum_deduction,
        ($1.00 * (coefficient * (decimal of veterinary_expenses_total))))
```
