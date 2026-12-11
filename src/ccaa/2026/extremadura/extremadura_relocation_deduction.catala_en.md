> Module Extremadura_relocation_deduction
> Using Fiscal_types

# W2-EX-12 — Deducción para los contribuyentes que trasladen su residencia habitual a Extremadura

La deducción de la cuota íntegra autonómica de Extremadura que premia el traslado de la residencia
habitual a la comunidad: el 50 % de la cuota íntegra autonómica en el período impositivo en el que
se produce el traslado y en los dos siguientes, que se eleva al 75 % cuando el contribuyente tiene
menos de 36 años a la fecha del devengo. Exige que el traslado obedezca a causas familiares,
personales o profesionales o implique un gasto o una inversión de naturaleza no empresarial, y que la
residencia se mantenga de manera continuada durante al menos tres años. El `scope` publica el importe
de la deducción del ejercicio; su aplicación a la cuota líquida autonómica y su suma con el resto de
deducciones de la comunidad son del ticket de cierre.

Texto literal copiado sin modificar de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (norma
`CCAA_EXTREMADURA` del `sources/MANIFEST.json`, `BOE-A-2018-8159`, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), líneas 593 a 620. Las siete notas `<small>` de
consolidación que caen dentro de ese bloque se copian sin el `>` inicial de la cita, porque el
intérprete de Catala 1.3.2 lee cualquier `>` inicial como directiva de módulo (`AGENTS.md` §5 y la
chuleta del ticket) y no forman parte del texto articulado.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **La edad se mide a la fecha de devengo de cada ejercicio y con `Fiscal_types.CompletedAge`.**
   El art. 11 sexies.2 habla de «contribuyentes que tengan menos de 36 años a la fecha del devengo»,
   y el art. 61.3.ª LIRPF sitúa las circunstancias personales en la fecha de devengo del Impuesto. El
   llamador entrega la fecha de nacimiento y la fecha de devengo, no la edad, y el `scope` la
   recalcula en cada uno de los tres ejercicios de la ventana. El Manual práctico de Renta 2025
   precisa además que el requisito de edad debe cumplirse «en cada uno de los ejercicios en que se
   practique la deducción».
2. **«Menos de 36 años» es `completed_age < 36` (ADR 003 §1.1).** La fila «menor de N años» de la
   tabla de desigualdades deja el valor exacto fuera: quien tiene 36 años cumplidos a la fecha de
   devengo aplica el 50 %, y solo 35 años o menos llevan al 75 %. La frontera se prueba en los
   enteros contiguos —35, 36 y 37— porque la edad cumplida es un `integer` y en él no existe el
   céntimo.
3. **El porcentaje se aplica sobre la totalidad de la cuota íntegra autonómica de la declaración y
   el `scope` no prorratea.** El art. 11 sexies.1, párrafo tercero, resuelve qué miembro de la unidad
   familiar debe trasladar su residencia en tributación conjunta —el de mayor base liquidable—, pero
   no reparte la deducción; el Manual práctico de Renta 2025 lo confirma cuando explica que «procederá
   aplicar el porcentaje de deducción del 75 por 100 sobre la totalidad de la cuota íntegra autonómica
   de la declaración conjunta». La spec congelada no recibe contador ni fracción de reparto y la
   deducción es única por declaración.
4. **El traslado y la permanencia entran como un hecho acreditado del llamador.** El art. 11 sexies.1
   exige que el traslado obedezca a causas familiares, personales o profesionales o implique un gasto
   o una inversión de naturaleza no empresarial, y que la residencia se mantenga de forma continuada
   durante al menos tres años; el art. 11 sexies.1, párrafo segundo, remite además al art. 72 LIRPF
   para saber cuándo se entiende producido el traslado. Ninguno de esos juicios se reconstruye en el
   `scope`: llegan ya resueltos en `relocation_requirements_met` (ADR 003 §4.2), que es `false` con un
   traslado que no cumple y deja la deducción en 0,00 sin condición negativa artificial que silencie
   un `Conflict` (`AGENTS.md` §1.2).
5. **La ventana temporal la controla el llamador.** «En el periodo impositivo en el que se produzca
   el traslado y en los dos ejercicios siguientes» son tres devengos del mismo derecho: el `scope` no
   recibe la fecha del traslado y no comprueba en qué ejercicio de la ventana está, así que quien
   llama lo invoca en los tres y no lo invoca después.
6. **Un solo redondeo y suelo en `$0` (ADR 003 §3.d y §4.1).** El porcentaje es un coeficiente
   `decimal` de `[0, 1]` —`50 %` es `0.5` y `75 %` es `0.75`— y el producto se hace una sola vez
   sobre `money`, de modo que la única conversión a céntimos es la del resultado. La deducción es una
   minoración y nunca es negativa: una cuota íntegra autonómica negativa es un dato fuera de dominio
   del llamador y el importe se acota en `$0`.
7. **La regularización del art. 11 sexies.3 no condiciona el importe del ejercicio.** El
   incumplimiento posterior de los requisitos obliga a regularizar las deducciones ya practicadas «en
   los términos establecidos en la normativa vigente del Impuesto sobre la Renta de las Personas
   Físicas», es decir, sobre una liquidación cerrada y con los intereses de demora que este módulo no
   calcula ni tiene fijados en `sources/`; la norma no reduce la cuantía del ejercicio del devengo y
   el `scope` no la modela.

## Texto literal

###### Artículo 11 sexies. Deducción autonómica para contribuyentes que trasladen su residencia habitual a Extremadura.

1\. Los contribuyentes que trasladen su residencia habitual a Extremadura y la mantengan de manera continuada durante al menos tres años desde que se produzca el cambio, podrán deducirse el 50 % de la cuota íntegra autonómica en el periodo impositivo en el que se produzca el traslado y en los dos ejercicios siguientes siempre que el traslado obedezca a causas familiares, personales o profesionales o impliquen la realización de un gasto o una inversión de naturaleza no empresarial.

A estos efectos, se entenderá que se produce el traslado de la residencia habitual cuando el contribuyente pase a tener su residencia habitual en Extremadura en los términos previstos en el artículo 72 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, o norma que la sustituya.

En caso de tributación conjunta, cuando los contribuyentes integrados en una unidad familiar tuvieran su residencia habitual en Comunidades Autónomas distintas, podrán aplicarse esta deducción siempre que se traslade a Extremadura el miembro de dicha unidad familiar con mayor base liquidable de acuerdo con las reglas de individualización de impuesto.

2\. Con el cumplimiento de los requisitos previstos en el apartado anterior, la deducción se elevará al 75 % de la cuota íntegra autonómica en el caso de contribuyentes que tengan menos de 36 años a la fecha del devengo.

En el caso de tributación conjunta, el requisito de edad deberá cumplirlo el contribuyente que traslade la residencia a Extremadura.

3\. En caso de incumplimiento de los requisitos establecidos, el contribuyente deberá proceder a la regularización de las deducciones previamente practicadas en los términos establecidos en la normativa vigente del Impuesto sobre la Renta de las Personas Físicas.

<small>Se modifica el apartado 1 por la disposición final 2.12 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

<small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

<small>Se añade por el art. único.1 de la Ley 1/2025, de 3 de abril. [Ref. BOE-A-2025-7444](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-7444)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 3 de la citada Ley.</small>

<small>Téngase en cuenta que este artículo ya fue añadido por el Decreto-ley 1/2025, de 23 de enero.</small>

<small>Se añade por el art. único.1 del Decreto-ley 1/2025, de 23 de enero. [Ref. BOE-A-2025-5113](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-5113)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 2 del citado Decreto-ley.</small>

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/extremadura.json`, ticket
`W2-EX-12`, huella `69a44a9772fbda619c0ef1fe33a2c1562a6bd28029d890c8e942e5bc572f420e`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope ExtremaduraRelocationDeduction:
  # Art. 11 sexies.1: 50 % de la cuota íntegra autonómica en el período impositivo en el que se
  # produce el traslado de la residencia habitual a Extremadura y en los dos ejercicios
  # siguientes. Art. 11 sexies.2: el porcentaje se eleva al 75 % si el contribuyente tiene menos
  # de 36 años a la fecha del devengo.
  input regional_gross_tax content money
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 11 sexies.1: el traslado obedece a causas familiares, personales o profesionales o
  # implica la realización de un gasto o una inversión de naturaleza no empresarial, y la
  # residencia se mantiene de manera continuada durante al menos tres años. En tributación
  # conjunta el porcentaje se aplica sobre la totalidad de la cuota íntegra autonómica de la
  # declaración (Manual práctico de Renta 2025): el scope no prorratea.
  input relocation_requirements_met content boolean
  internal taxpayer_age content integer
  internal age_requirement_met content boolean
  internal coefficient content decimal
  output relocation_deduction content money
```

## Implementación

```catala
scope ExtremaduraRelocationDeduction:
  # Art. 11 sexies.2: «contribuyentes que tengan menos de 36 años a la fecha del devengo». La edad
  # se computa a la fecha de devengo, que es la que el art. 61.3.ª LIRPF toma para las
  # circunstancias personales, con `Fiscal_types.CompletedAge` (nota 1 y ADR 003 §1.3): el llamador
  # entrega las dos fechas y el `scope` no recibe la edad ya calculada.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 11 sexies.2: «menos de 36 años» es `<` (ADR 003 §1.1), de modo que los 36 años cumplidos a
  # la fecha de devengo ya quedan fuera del incremento y el contribuyente aplica el 50 % (nota 2).
  definition age_requirement_met equals
    taxpayer_age < 36

  # Arts. 11 sexies.1 y 11 sexies.2: el 50 % de la cuota íntegra autonómica, que se eleva al 75 %
  # cuando concurre el requisito de edad. Los dos porcentajes son el mismo coeficiente `decimal` de
  # `[0, 1]` (ADR 003 §3.e.2) y se aplican una sola vez sobre la cuota (nota 6 y ADR 003 §3.d).
  definition coefficient equals
    if age_requirement_met then 75% else 50%

  # Art. 11 sexies.1: sin el traslado por las causas del precepto y sin la permanencia de tres años
  # no hay supuesto de hecho, y con el traslado la deducción es el porcentaje de la cuota íntegra
  # autonómica. Es la regla base del `scope` y la concesión es su excepción, de modo que el
  # requisito no se escribe como una condición negativa del llamador (nota 4 y AGENTS.md §1.2).
  label relocation_deduction_without_requirements_art_11_sexies_1
  definition relocation_deduction equals $0.00

  # Arts. 11 sexies.1 y 11 sexies.2: con los requisitos cumplidos, la deducción es el producto de
  # la cuota íntegra autonómica por el coeficiente, en una sola operación sobre `money` —el
  # coeficiente es `decimal`, así que no hay dos redondeos que arrastrar— y acotada por abajo en
  # `$0` porque la deducción es una minoración y nunca es negativa (nota 6 y ADR 003 §4.1). En
  # tributación conjunta la cuota que se minora es la totalidad de la cuota íntegra autonómica de la
  # declaración, sin prorrateo (nota 3).
  label relocation_deduction_art_11_sexies_1
  exception relocation_deduction_without_requirements_art_11_sexies_1
  definition relocation_deduction
  under condition relocation_requirements_met
  consequence equals
    Money.max of $0.00, (regional_gross_tax * coefficient)
```
