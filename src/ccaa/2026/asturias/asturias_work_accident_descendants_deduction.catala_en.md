> Module Asturias_work_accident_descendants_deduction
> Using Fiscal_types

# W2-AS-18 — Descendientes en caso de fallecimiento de progenitor por accidente laboral (art. 14 septendecies)

Deducción de la cuota íntegra autonómica asturiana que premia al progenitor superviviente: 1.000
euros por cada descendiente que genere derecho al mínimo por descendientes del art. 58 LIRPF, cuando
el otro progenitor haya fallecido como consecuencia de un accidente laboral.

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md`
(`BOE-A-2015-945`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`, fijado en
`sources/MANIFEST.json`), líneas 793 a 799: Decreto Legislativo 2/2014, de 22 de octubre, por el que
se aprueba el texto refundido de las disposiciones legales del Principado de Asturias en materia de
tributos cedidos por el Estado, en la redacción del apartado 39.7 de la Ley 8/2024, de 27 de
diciembre (efectos 1 de enero de 2026). La nota de consolidación que cierra el artículo —la que
declara la adición por el apartado 39.7 de la Ley 8/2024 y cita la referencia BOE-A-2025-3124— se
omite, como en el resto de módulos autonómicos, porque no forma parte del texto articulado.

El *scope* del módulo es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/asturias.json`,
ticket `W2-AS-18`, huella `41068e051e4b87204bb293064ad61a2651cf4feb9c3d3af222249dc1a5fe192a`) y se
reproduce aquí sin cambios:

```catala-metadata
declaration scope AsturiasWorkAccidentDescendantsDeduction:
  # Art. 14 septendecies.1: 1.000 euros por cada descendiente que genere derecho a la
  # aplicación del mínimo por descendientes del art. 58 LIRPF, cuando se haya producido el
  # fallecimiento del otro progenitor como consecuencia de un accidente laboral.
  # Art. 14 septendecies.2: la deducción se aplica hasta la fecha en que el descendiente deje
  # de generar ese derecho. El Manual práctico de Renta 2025 precisa que solo se computan los
  # descendientes comunes con el progenitor difunto; el llamador entrega el número ya
  # filtrado por esa circunstancia y por el fallecimiento accidental.
  input entitled_descendants content integer
  input other_parent_death_by_work_accident content boolean
  output work_accident_descendants_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **La deducción es un importe por descendiente, sin umbral de base imponible ni prorrateo.** El
   art. 14 septendecies no fija límite de base imponible —a diferencia del art. 11.1, párrafo
   segundo, de la misma norma— ni manda distribuir la deducción entre varios contribuyentes: el
   derecho nace en el progenitor superviviente y se mide por cada descendiente. El contrato
   congelado no recibe ni bases imponibles ni número de contribuyentes, y añadirlos sería inventar
   una condición que el precepto no tiene (`AGENTS.md` §1.1 y §1.2).
2. **Los 1.000 euros son una cuantía legal en `money`, no un umbral.** Se multiplican por el número
   de descendientes con derecho y la suma de cuantías legales es exacta en céntimos (un entero por
   1.000,00, sin fracción), de modo que hay un solo redondeo y ningún importe intermedio que el
   texto nombre (ADR 003 §3.b y §3.c.2). Las fronteras del ticket se prueban, por eso, en el
   contador de descendientes: 0, 1, 2 y 3, además del caso fuera de contrato (−1).
3. **El número de descendientes llega ya filtrado por el llamador (ADR 003 §4.2).** El art. 14
   septendecies.1 no cuenta hijos: cuenta «descendientes que generen derecho a la aplicación del
   mínimo por descendientes regulado en el artículo 58 de la Ley del Impuesto». Esa calificación —y
   las precisiones del Manual práctico de Renta 2025, «Por descendientes en caso de fallecimiento de
   progenitor como consecuencia de accidentes laborales», según las cuales solo computan los
   descendientes comunes con el progenitor difunto, el nasciturus genera derecho desde su nacimiento
   y la deducción se aplica aunque el fallecimiento sea anterior al ejercicio— son hechos
   acreditados que el módulo recibe resueltos en `entitled_descendants`. El contador se acota en 0
   con `Integer.max` para que un valor fuera de contrato no devuelva una deducción negativa (clase
   `negative_money` del ticket y ADR 003 §4.1); el módulo no corrige el dato ni le inventa un
   resultado.
4. **El fallecimiento por accidente laboral es un hecho positivo del llamador.** El supuesto de
   hecho del art. 14 septendecies.1 —«se haya producido el fallecimiento del otro progenitor como
   consecuencia de un accidente laboral»— entra en `other_parent_death_by_work_accident` ya
   calificado. No se modela la fecha del fallecimiento: el texto no la acota al ejercicio y el
   Manual confirma que la deducción se aplica aunque el siniestro sea anterior, de modo que no hay
   clase `boundary_dates` que cubrir y el contrato no recibe ninguna fecha.
5. **Sin derecho, importe cero: regla base y excepción positiva, nunca `not`.** La deducción se
   modela con una regla base de importe cero y la concesión como excepción encadenada de esa regla
   bajo una condición positiva, como el resto de deducciones de la comunidad. Así ni la falta de
   descendientes con derecho ni la ausencia del fallecimiento accidental se expresan con una
   condición negativa (`AGENTS.md` §1.2 y ADR 003 §4.3), y una deducción en cuota nunca resulta
   negativa (ADR 003 §4.1: el suelo `$0` va en la propia salida).
6. **El ámbito temporal del apartado 2 no es una fecha del módulo.** «Hasta la fecha en que el
   descendiente deje de generar el derecho a la aplicación del mínimo por descendientes» decide si
   el descendiente entra en el contador, y esa comprobación la hace el llamador a la fecha de
   devengo (ADR 003 §1.3 y §4.2); el módulo recibe el número ya resuelto y no recibe fechas.

## Artículo 14 septendecies. Deducción por descendientes en caso de fallecimiento de progenitor como consecuencia de accidentes laborales.

###### Artículo 14 septendecies. Deducción por descendientes en caso de fallecimiento de progenitor como consecuencia de accidentes laborales.

1\. Los contribuyentes con descendientes que generen derecho a la aplicación del mínimo por descendientes regulado en el artículo 58 de la Ley del Impuesto, podrán aplicar una deducción de 1.000 euros por cada uno de los citados descendientes en los supuestos en que se haya producido el fallecimiento del otro progenitor como consecuencia de un accidente laboral.

2\. La deducción resultará de aplicación hasta la fecha en que el descendiente deje de generar el derecho a la aplicación del mínimo por descendientes.

El apartado 1 fija la cuantía —1.000 euros por cada descendiente que genere derecho al mínimo por
descendientes del art. 58 LIRPF— y el supuesto de hecho, el fallecimiento del otro progenitor como
consecuencia de un accidente laboral; el apartado 2 solo delimita el período en que el descendiente
computa. No hay umbral de base imponible, ni límite de cuantía total, ni regla de prorrateo.

```catala
scope AsturiasWorkAccidentDescendantsDeduction:
  # Art. 14 septendecies.1: sin descendientes que generen derecho al mínimo por descendientes del
  # art. 58 LIRPF, o sin el fallecimiento del otro progenitor como consecuencia de un accidente
  # laboral, no nace la deducción. Es la regla base de importe cero —no una condición negativa— y el
  # importe de una deducción en cuota nunca es negativo (AGENTS.md §1.2 y ADR 003 §4.1).
  label no_work_accident_descendants_deduction_art_14_septendecies
  definition work_accident_descendants_deduction equals $0

  # Art. 14 septendecies.1: «podrán aplicar una deducción de 1.000 euros por cada uno de los citados
  # descendientes en los supuestos en que se haya producido el fallecimiento del otro progenitor como
  # consecuencia de un accidente laboral». La concesión es una excepción encadenada de la regla base
  # bajo una condición positiva: los dos hechos del supuesto —descendientes con derecho al mínimo del
  # art. 58 LIRPF y fallecimiento accidental del otro progenitor— los acredita el llamador (nota 3 y
  # nota 4) y el texto no admite ninguna otra rama.
  # La cuantía es un importe legal en `money` que se multiplica por el número de descendientes; el
  # producto de un entero por 1.000,00 no tiene fracción de céntimo, así que hay un solo redondeo y el
  # único importe es la salida (ADR 003 §3.b, §3.c.2 y §3.d.1). El contador se acota en 0 para que un
  # valor fuera de contrato no devuelva una deducción negativa (clase `negative_money` del ticket y
  # ADR 003 §4.1), y `Money.max of $0, …` mantiene el suelo del artículo.
  label work_accident_descendants_deduction_art_14_septendecies_1
  exception no_work_accident_descendants_deduction_art_14_septendecies
  definition work_accident_descendants_deduction
  under condition entitled_descendants >= 1 and other_parent_death_by_work_accident
  consequence equals
    Money.max of $0,
      ($1,000.00 * (decimal of (Integer.max of (entitled_descendants, 0))))
```
