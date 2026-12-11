> Module Catalonia_widowhood_and_celiac_deductions
> Using Fiscal_types

# W2-CT-04 — Deducción por viudedad y deducción por enfermedad celiaca (arts. 612-2 y 612-15)

Las dos deducciones catalanas de la cuota íntegra autonómica que reúne este módulo solo comparten la
forma: la del art. 612-2 es una cuantía fija que depende de una ventana de ejercicios y de si el
contribuyente viudo tiene descendientes a su cargo, y la del art. 612-15 es una cuantía fija por
persona celiaca de la unidad familiar que se reparte por partes iguales entre los contribuyentes con
derecho por razón de la misma persona. Cada una tiene su `scope` y su salida propia; el módulo no las
suma ni las relaciona entre sí, porque esa agregación corresponde al integrador autonómico.

Texto literal copiado sin modificar de `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (norma
`CCAA_CATALUNA` del `sources/MANIFEST.json`, commit `af00db0c3136bc6b6758ca2cd20807994b70f6c2`),
líneas 268 a 272 para el art. 612-2 y 442 a 454 para el art. 612-15: los dos artículos enteros, con el
apartado 1 del art. 612-2 (150 euros y la ventana de los dos ejercicios posteriores), el apartado 2
(300 euros con descendientes a cargo) y los cuatro apartados del art. 612-15 (cuantía por persona
celiaca, unidad familiar a estos efectos, reparto por partes iguales y acreditación mediante
certificado médico). Se omiten las notas `<small>` de consolidación —la del art. 3.2 del Decreto-ley
5/2025, de 25 de marzo, y las del art. 37.3 de la Ley 11/2026, de 9 de julio—, que son historial de
reformas y no texto articulado; la nota «Téngase en cuenta» del art. 612-15 se cita en el apartado que
le corresponde y se explica allí por qué el módulo la modela como dato del llamador y no como
redacción vigente. Ninguno de los dos artículos cambia entre el fichero fijado y la instantánea
`pre2027` de la comunidad (`sources/README.md`: el único precepto catalán con redacción de 2027 en el
cuerpo es el art. 684-2).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **La ventana del art. 612-2 es un umbral de ejercicios, no de dinero.** «Esta deducción es
   aplicable en la declaración correspondiente al ejercicio en que los contribuyentes queden viudos y
   a los dos ejercicios inmediatamente posteriores»: `years_since_widowhood` cuenta los ejercicios
   transcurridos desde el de la viudedad, de modo que el ejercicio en que se queda viudo es `0`, el
   siguiente `1` y el último con derecho `2`. La ventana se cierra con `<= 2` (ADR 003 §1.1, «hasta» y
   «y a los dos ejercicios inmediatamente posteriores» como `<=`) y el valor `3` queda fuera. Un valor
   negativo está fuera de dominio y no entra en la ventana.
2. **El apartado 2 es una excepción del apartado 1.** Cuando el viudo tiene a su cargo descendientes
   que computan en el mínimo por descendientes, la cuantía es de 300 euros y no de 150: se encadena
   con `label`/`exception` y no como regla hermana, porque los dos supuestos pueden concurrir sobre la
   misma definición (ADR 003 §4.3 y `AGENTS.md` §1.2). Una `exception` tiene prioridad sobre la regla
   que exceptúa pero no hereda su condición, así que el apartado 2 repite la ventana de ejercicios del
   apartado 1 y fuera de ella no paga nada. La regla base es el `$0` fuera de la ventana: deja la
   salida definida en todo el dominio sin ninguna condición negativa.
3. **El mantenimiento de los requisitos y la condición de descendiente a cargo son datos del
   llamador.** El art. 612-2.2 exige que los descendientes computen a efectos del mínimo por
   descendientes y que mantengan los requisitos durante el período: el módulo no reclasifica personas
   ni recalcula el mínimo (ADR 003 §4.2 y §4.4), recibe el hecho ya resuelto en la entrada
   `dependent_descendants_computing_for_allowance`.
4. **Las cuantías son importes fijos, no umbrales de comparación.** Los 150, 300 y 250 euros son
   sumandos de la deducción y no cotas contra las que se compare una base, así que no hay operador de
   desigualdad de la tabla §1.1 del ADR 003 que elegir. Los tests fijan el importe exacto de cada
   supuesto con sus dos céntimos vecinos —`$149.99`, `$150.00` y `$150.01`; `$299.99`, `$300.00` y
   `$300.01`; `$249.99`, `$250.00` y `$250.01`—, más el suelo `$0` con su vecino `$0.01`.
5. **El art. 612-15.1 es por cada persona celiaca de la unidad familiar.** «250 euros por cada persona
   integrante de su unidad familiar que tenga enfermedad celiaca diagnosticada»: la cuantía es un
   producto por el número de personas con derecho y no un importe único por declaración.
6. **La unidad familiar del art. 612-15.2 la cuenta el llamador.** El apartado 2 fija a estos efectos
   exclusivos quiénes son integrantes —el contribuyente, su cónyuge y las personas que den derecho al
   mínimo por ascendientes o descendientes de la normativa estatal—, y esa lista se resuelve fuera del
   módulo: la entrada `celiac_family_members` ya trae el número de personas celiacas con derecho
   (ADR 003 §4.2 y §4.4).
7. **El reparto del art. 612-15.3 se arrastra en `decimal` y se redondea una sola vez.**
   `total_amount` es la cuantía legal en `money` (250 euros por persona, un producto exacto con las
   cuantías del texto), `prorated_amount` es la división en `decimal` —el reparto por partes iguales no
   es un importe que la ley mande redondear antes de aplicarlo— y la conversión a `money` se hace una
   única vez con `$1.00 * prorated_amount` (ADR 003 §3.c.1 y §3.d.1). Con dos contribuyentes con
   derecho y una persona celiaca el importe es 125,00 euros; con tres, 83,33.
8. **El divisor del apartado 3 es una precondición (entero ≥ 1) y se blinda a 1.**
   `taxpayers_sharing_deduction` vale al menos uno por contrato, y un valor fuera de contrato se acota
   con `Integer.max of (…, 1)` —igual que `Andalucia_birth_and_adoption_deductions` y
   `Galicia_birth_deduction`— para que no divida por cero (clase `zero_divisor` del ticket); el módulo
   no inventa un resultado para el cero.
9. **La vigencia del art. 612-15 entra como dato (ADR 005 §10).** La disposición final 8.2 de la Ley
   11/2026, de 9 de julio, condiciona la entrada en vigor del artículo a que el Gobierno no haya
   aprobado el 31 de diciembre de 2026 el sistema específico de ayudas destinado a compensar el
   sobrecoste alimentario que comporta la enfermedad celiaca. No es una redacción de 2027
   (`AGENTS.md` §5.10) sino una condición de vigencia: el `scope` recibe `celiac_deduction_in_force` y
   devuelve `$0` si es falso, en lugar de confiar en que el llamador entregue `$0`. Así una deducción
   nula por la condición de vigencia se distingue en la entrada de una deducción nula por falta de
   personas celiacas. El hecho no se puede fijar desde `sources/`.
10. **Un contador negativo no puede generar una deducción negativa.** El número de personas celiacas es
    un dato del llamador (entero ≥ 0) y un valor negativo es un error de quien llama (ADR 003 §4.4),
    pero el importe de una deducción en cuota nunca es negativo (ADR 003 §4.1), así que se acota en 0
    con `Integer.max of (…, 0)` y la salida no hereda el signo.
11. **Nada más entra como dato.** El certificado médico del art. 612-15.4 y la condición de descendiente
    que computa en el mínimo del art. 612-2.2 son requisitos de acreditación documental: el llamador
    aporta el hecho ya calificado y el módulo no lo revisa (ADR 003 §4.2). Ninguno de los dos artículos
    somete la deducción a un límite de base imponible ni de renta, así que el `scope` no recibe bases,
    cuotas ni índices.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cataluna.json`, ticket
`W2-CT-04`, huella `4bb8f5a6ecccecb24acd164a151f04327c89a1532485f94670061a96e104db1c`). No se modifica
sin pasar por el Planner, y el Coder la reproduce completa y sin cambios.

```catala-metadata
declaration scope CataloniaWidowhoodDeduction:
  # Art. 612-2.1 del Decreto Legislativo 1/2024: 150 euros para quien queda viudo durante
  # el ejercicio, aplicables en ese ejercicio y en los dos inmediatamente posteriores.
  # Art. 612-2.2: 300 euros si tiene a su cargo uno o más descendientes que computen a
  # efectos del mínimo por descendientes, siempre que mantengan los requisitos.
  input years_since_widowhood content integer
  input dependent_descendants_computing_for_allowance content boolean
  internal deduction_applies content boolean
  internal general_amount content money
  internal with_dependent_descendants_amount content money
  output widowhood_deduction content money

declaration scope CataloniaCeliacDeduction:
  # Art. 612-15.1: 250 euros «por cada persona integrante de su unidad familiar que tenga
  # enfermedad celiaca diagnosticada». Art. 612-15.2: la unidad familiar a estos efectos
  # son el contribuyente, su cónyuge y las personas que den derecho al mínimo por
  # ascendientes o descendientes de la normativa estatal, que el llamador ya cuenta.
  # Vigencia (ADR 005 §10): la disposición final 8.2 de la Ley 11/2026 condiciona la entrada
  # en vigor del art. 612-15 a que el Gobierno no haya aprobado el 31 de diciembre de 2026 el
  # sistema específico de ayudas que compense el sobrecoste alimentario de la enfermedad
  # celiaca. El llamador entrega el hecho y, si es falso, la deducción es $0: así una
  # deducción nula por vigencia se distingue de una deducción nula por falta de personas
  # celiacas.
  input celiac_deduction_in_force content boolean
  input celiac_family_members content integer
  # Art. 612-15.3: «su importe se distribuirá por partes iguales» entre los contribuyentes
  # con derecho por razón de una misma persona. Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal total_amount content money
  # El reparto se arrastra en `decimal` y se redondea una sola vez (ADR 003 §3.c.1).
  internal prorated_amount content decimal
  output celiac_deduction content money
```

## Artículo 612-2. Deducción para los contribuyentes que queden viudos.

1\. Los contribuyentes que queden viudos durante el ejercicio se pueden aplicar una deducción de 150 euros. Esta deducción es aplicable en la declaración correspondiente al ejercicio en que los contribuyentes queden viudos y a los dos ejercicios inmediatamente posteriores.

2\. Si la persona contribuyente que queda viuda tiene a su cargo uno o más descendientes que, de conformidad con la normativa reguladora del impuesto sobre la renta de las personas físicas, computen al efecto de aplicar el mínimo por descendientes, puede aplicarse una deducción de 300 euros en la declaración correspondiente al ejercicio en que queda viuda y en los dos ejercicios inmediatamente posteriores, siempre que los descendientes mantengan los requisitos para computar al efecto de aplicar el mínimo citado.

El apartado 1 fija la cuantía general en 150 euros y, sobre todo, la ventana temporal: el ejercicio en
que se produce la viudedad y los dos inmediatamente posteriores. El apartado 2 eleva la cuantía a 300
euros cuando el viudo tiene a su cargo descendientes que computan en el mínimo por descendientes, con
una condición añadida —que mantengan los requisitos durante ese período— que el módulo recibe ya
resuelta. La salida `widowhood_deduction` es `$0` fuera de la ventana y en ella toma la cuantía del
apartado que corresponda.

```catala
scope CataloniaWidowhoodDeduction:
  # Art. 612-2.1: «se pueden aplicar una deducción de 150 euros».
  definition general_amount equals $150

  # Art. 612-2.2: «puede aplicarse una deducción de 300 euros».
  definition with_dependent_descendants_amount equals $300

  # Art. 612-2.1: «en la declaración correspondiente al ejercicio en que los contribuyentes
  # queden viudos y a los dos ejercicios inmediatamente posteriores». `years_since_widowhood`
  # cuenta los ejercicios transcurridos desde el de la viudedad, así que la ventana son los
  # valores 0, 1 y 2 y el 3 queda fuera de ella («y a los dos ejercicios inmediatamente
  # posteriores» se cierra con `<=`, ADR 003 §1.1). Un valor negativo es un error de quien
  # llama y no entra en la ventana (ADR 003 §4.4).
  definition deduction_applies equals
    years_since_widowhood >= 0 and years_since_widowhood <= 2

  # Art. 612-2.1: fuera de la ventana no hay derecho a la deducción. Es la regla base de la
  # salida y la deja definida en todo el dominio sin ninguna condición negativa
  # (AGENTS.md §1.2).
  label outside_widowhood_window_art_612_2_1
  definition widowhood_deduction equals $0

  # Art. 612-2.1: 150 euros en el ejercicio de la viudedad y en los dos inmediatamente
  # posteriores.
  label general_amount_art_612_2_1
  exception outside_widowhood_window_art_612_2_1
  definition widowhood_deduction
  under condition deduction_applies
  consequence equals general_amount

  # Art. 612-2.2: «Si la persona contribuyente que queda viuda tiene a su cargo uno o más
  # descendientes que […] computen al efecto de aplicar el mínimo por descendientes, puede
  # aplicarse una deducción de 300 euros […] siempre que los descendientes mantengan los
  # requisitos». Es una excepción del apartado 1, encadenada en el orden del texto y sin
  # condición negativa sobre la regla general (AGENTS.md §1.2 y ADR 003 §4.3); el
  # mantenimiento de los requisitos y el cómputo en el mínimo entran ya resueltos en la
  # entrada. El apartado 2 se aplica «en la declaración correspondiente al ejercicio en que
  # queda viuda y en los dos ejercicios inmediatamente posteriores», así que repite la
  # ventana: una `exception` de Catala 1.3.2 tiene prioridad sobre la regla que exceptúa pero
  # no hereda su condición, y sin la ventana el apartado 2 seguiría dando 300 euros en el
  # tercer ejercicio posterior (lo fija el test `Dependents_Out_Of_Window`).
  label dependent_descendants_art_612_2_2
  exception general_amount_art_612_2_1
  definition widowhood_deduction
  under condition deduction_applies and dependent_descendants_computing_for_allowance
  consequence equals with_dependent_descendants_amount
```

## Artículo 612-15. Deducción por enfermedad celiaca.

1\. Los contribuyentes pueden aplicar una deducción de 250 euros por cada persona integrante de su unidad familiar que tenga enfermedad celiaca diagnosticada.

2\. A los efectos exclusivos de la deducción por enfermedad celiaca diagnosticada, se consideran personas integrantes de la unidad familiar del contribuyente el propio contribuyente, su cónyuge y las personas que den derecho a la aplicación del mínimo por ascendientes o descendentes regulado por la normativa estatal del impuesto sobre la renta de las personas físicas.

3\. Cuando dos o más contribuyentes tengan derecho a la aplicación de la deducción por enfermedad celiaca diagnosticada por razón de una misma persona, su importe se distribuirá por partes iguales.

4\. La condición de enfermedad celiaca debe acreditarse mediante un certificado médico que recoja el diagnóstico definitivo de acuerdo con los criterios reconocidos por la comunidad científica. Este certificado debe ser emitido por un médico en activo, y deben constar en él su identificación completa, incluido el número de colegiado y la especialidad, y la fecha de emisión y de diagnóstico.

La nota «Téngase en cuenta» que el BOE intercala al final del artículo no se transcribe aquí: es la
condición de vigencia de la disposición final 8.2 de la Ley 11/2026, de 9 de julio, que el módulo
recibe como dato booleano (ADR 005 §10 y `AGENTS.md` §5.10), y su texto completo queda en
`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:452`. El apartado 1 fija la cuantía por persona con
enfermedad celiaca diagnosticada; el apartado 2 resuelve quién integra la unidad familiar a estos
efectos; el apartado 3 reparte el importe por partes iguales cuando varios contribuyentes tienen
derecho por razón de una misma persona; y el apartado 4 exige certificado médico para acreditar el
diagnóstico, requisito que aporta el llamador y que el módulo no comprueba.

```catala
scope CataloniaCeliacDeduction:
  # Art. 612-15.1: 250 euros por cada persona integrante de la unidad familiar con enfermedad
  # celiaca diagnosticada. La unidad familiar del apartado 2 la cuenta el llamador. Un
  # contador negativo es un error de quien llama (ADR 003 §4.4) y el importe de una deducción
  # en cuota nunca es negativo (ADR 003 §4.1), así que se acota en 0.
  definition total_amount equals
    $250 * (decimal of (Integer.max of (celiac_family_members, 0)))

  # Art. 612-15.3: «su importe se distribuirá por partes iguales». El reparto se arrastra en
  # `decimal` y solo se convierte a `money` al final, para no redondear dos veces (ADR 003
  # §3.c.1 y §3.d.1). El número de contribuyentes con derecho por razón de la misma persona es
  # una precondición (entero >= 1) y se acota a 1 para que un valor fuera de contrato no divida
  # por cero (ADR 003 §4.4 y clase `zero_divisor` del ticket).
  definition prorated_amount equals
    (decimal of total_amount)
      / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # ADR 005 §10: la disposición final 8.2 de la Ley 11/2026 condiciona la entrada en vigor del
  # artículo a que el Gobierno no haya aprobado el 31 de diciembre de 2026 el sistema
  # específico de ayudas. Si el hecho es falso, la deducción es $0 y no un importe que el
  # llamador deba anular después: la regla base de la salida es ese cero.
  label celiac_deduction_not_in_force_ley_11_2026_df_8_2
  definition celiac_deduction equals $0

  # Art. 612-15.1 y 612-15.3: 250 euros por persona celiaca con derecho, repartidos por partes
  # iguales entre los contribuyentes que lo tengan por razón de esa misma persona. La
  # conversión de la cadena en `decimal` a `money` es el único redondeo (ADR 003 §3.c.1).
  label celiac_deduction_art_612_15_1
  exception celiac_deduction_not_in_force_ley_11_2026_df_8_2
  definition celiac_deduction
  under condition celiac_deduction_in_force
  consequence equals $1.00 * prorated_amount
```
