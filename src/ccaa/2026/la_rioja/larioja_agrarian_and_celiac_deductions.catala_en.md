> Module LaRioja_agrarian_and_celiac_deductions
> Using Fiscal_types

# W2-LR-13 — Deducción por cuotas a organizaciones profesionales agrarias y por enfermedad celíaca diagnosticada (art. 32.19 y 32.20)

Las dos deducciones riojanas de la cuota íntegra autonómica que reúne este módulo no comparten nada
más que la forma: la del art. 32.19 es el 100 % de las cuotas abonadas a una organización profesional
agraria con un tope de 100 euros anuales por contribuyente que cumpla los requisitos, y la del
art. 32.20 es una cuantía fija de 250 euros por cada persona integrante de la unidad familiar con
enfermedad celíaca diagnosticada, repartida «por partes iguales» entre los contribuyentes con derecho
por razón de una misma persona. Cada una tiene su `scope` y su salida propia; el módulo no las suma
ni las condiciona entre sí, porque esa agregación corresponde al integrador autonómico.

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (norma
`CCAA_LA_RIOJA` del `sources/MANIFEST.json`, commit `6342b51e829deabc0e0147bf848b84ec08e7c152`),
líneas 779 a 786 para el art. 32.19 y 787 a 800 para el art. 32.20: los dos apartados enteros, con el
tope de 100 euros y su aplicación «por cada uno de los contribuyentes» en tributación conjunta, la
justificación documental mediante certificación, la cuantía de 250 euros por persona, la definición de
la unidad familiar a estos exclusivos efectos, el reparto por partes iguales y la acreditación mediante
certificado médico. Las dos notas `<small>` que el BOE acumula al final del art. 32.20 se transcriben
sangradas —no como cita `>`— porque son historial de consolidación y no texto articulado: la que
declara la inconstitucionalidad del apartado 8 por la STC 63/2026 y la que deja constancia de que la
Ley 9/2025 añadió el apartado 20. El art. 32.20 tiene efectos retroactivos desde el 1 de enero de 2025
(nota «Téngase en cuenta» de la disposición final única.2 de la Ley 9/2025), de modo que en 2026 está
plenamente vigente y no hay nada que aislar.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los 100 euros del art. 32.19 son un tope por contribuyente, no un tope único por declaración.**
   «En el supuesto de tributación conjunta, la cuantía de 100 euros de deducción podrá aplicarse por
   cada uno de los contribuyentes que cumplan los requisitos establecidos en este artículo para su
   disfrute»: el límite del `scope` es 100 euros multiplicados por el número de contribuyentes que
   cumplen los requisitos, que entrega el llamador ya contado. El Manual práctico de Renta 2025 lo
   confirma al describir la deducción como «el 100 por 100 de las cantidades abonadas» con «un límite
   máximo de 100 euros anuales por cada contribuyente que cumpla los requisitos establecidos para su
   disfrute», sin reparto entre cónyuges.
2. **La deducción del art. 32.19 es el 100 % de las cuotas, acotado por el tope.** El texto no fija
   porcentaje: «las cantidades abonadas [...] podrán ser deducidas de la cuota íntegra autonómica del
   impuesto con el límite de 100 euros anuales». El `scope` compara dos importes legales en `money`
   —las cuotas satisfechas y el límite— sin ninguna conversión intermedia, así que el único redondeo
   posible es el de las entradas (ADR 003 §3.b y §3.c.2: el tope es él mismo un importe legal).
3. **El contador de contribuyentes es una precondición (entero ≥ 1) que el `scope` no corrige.** El
   tope es `100,00 × n`, un producto y no un divisor: multiplicar por cero no divide, así que no hay
   ningún divisor que blindar y el `scope` no inventa un tope de 100 euros para un valor fuera de
   contrato (ADR 003 §4.4). Con `n = 0` no hay «contribuyentes que cumplan los requisitos» por los
   que aplicar la cuantía, el tope es 0,00 y la deducción se queda en el suelo de 0,00; el suelo de
   ADR 003 §4.1 cubre además el valor negativo, que no puede convertir la deducción en un importe
   negativo.
4. **El art. 32.20 es una cuantía fija por persona, no un umbral.** Los 250 euros se multiplican por el
   número de personas con derecho y se dividen por los contribuyentes que comparten la deducción por
   razón de una misma persona; no hay base, renta ni límite de cuota que comparar, así que no hay
   operador de desigualdad de la tabla §1.1 del ADR 003 que elegir.
5. **La unidad familiar del art. 32.20.b) la cuenta el llamador.** El apartado fija a estos exclusivos
   efectos quiénes son integrantes —el propio contribuyente, su cónyuge y las personas que den derecho
   al mínimo por ascendientes o descendientes de la normativa estatal—, y esa lista se resuelve fuera
   del módulo: la entrada `family_members` ya trae una entrada por persona con derecho, con el número
   de contribuyentes que comparten su cuantía (ADR 003 §4.2 y §4.4).
6. **El reparto del art. 32.20.c) se arrastra en `decimal` y se redondea una sola vez.** Cada 250 euros
   se divide en `decimal` —el reparto por partes iguales no es un importe que la ley mande redondear
   antes de aplicarlo— y la conversión a `money` se hace una única vez sobre la suma de la lista
   (ADR 003 §3.c.1 y §3.d.1). Con una persona y tres contribuyentes el importe es 83,33 euros; con dos
   personas y tres contribuyentes, 166,67 (no 166,66, que es lo que saldría redondeando cada parte
   antes de sumar).
7. **El certificado médico del art. 32.20.d) es un dato del llamador.** El precepto exige «certificado
   médico que recoja el diagnóstico definitivo conforme a los criterios reconocidos por la comunidad
   científica», emitido «por médico en activo» con número de colegiado, especialidad y fechas: el
   módulo recibe la condición ya acreditada en `celiac_condition_certified` y no revisa el documento
   (ADR 003 §4.2). La certificación de las cuotas del art. 32.19 es igualmente del llamador.
8. **Cada sumando lleva su suelo en 0 y la deducción también.** Una persona sin el certificado de la
   letra d) no aporta nada y no puede restar del resto de la lista, y un importe fuera de dominio
   negativo no puede convertir una deducción en cuota en un importe negativo (ADR 003 §4.1).

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/la_rioja.json`, ticket
`W2-LR-13`, huella `a3feeffc6709dc127a31546a29ee91d14b64be13aea5261976f19d2402fb866a`). No se
modifica sin pasar por el Planner, y el Coder la reproduce completa y sin cambios.

```catala-metadata
declaration structure LaRiojaCeliacFamilyMember:
  # Art. 32.20.a) y b): una entrada por cada persona integrante de la unidad familiar con
  # enfermedad celíaca diagnosticada, con la condición acreditada por el certificado médico de la
  # letra d).
  data celiac_condition_certified content boolean
  # Art. 32.20.c): «Cuando dos o más contribuyentes tengan derecho a la aplicación de la deducción
  # por razón de una misma persona, su importe se distribuirá por partes iguales». Precondición:
  # >= 1.
  data taxpayers_sharing_deduction content integer

declaration scope LaRiojaAgrarianFeesDeduction:
  # Art. 32.19 de la Ley 10/2017: «las cantidades abonadas ... en concepto de cuotas, ya sean de
  # inscripción, periódicas o extraordinarias, podrán ser deducidas de la cuota íntegra
  # autonómica del impuesto con el límite de 100 euros anuales».
  input fees_paid content money
  # «En el supuesto de tributación conjunta, la cuantía de 100 euros de deducción podrá aplicarse
  # por cada uno de los contribuyentes que cumplan los requisitos establecidos en este artículo
  # para su disfrute». Precondición: >= 1.
  input contributors_meeting_requirements content integer
  internal deduction_limit content money
  output agrarian_fees_deduction content money

declaration scope LaRiojaCeliacDeduction:
  # Art. 32.20.a): «una deducción de 250 euros por cada persona integrante de su unidad familiar
  # que tenga enfermedad celiaca diagnosticada».
  input family_members content list of LaRiojaCeliacFamilyMember
  internal member_amounts content list of decimal
  output celiac_deduction content money
```

## Artículo 32.19. Deducción de cuotas satisfechas a organizaciones profesionales agrarias.

19\. Deducción de cuotas satisfechas a organizaciones profesionales agrarias.

Las cantidades abonadas a una organización profesional agraria, constituida al amparo de la Ley 19/1977, de 1 de abril, sobre regulación del derecho de asociación sindical, en concepto de cuotas, ya sean de inscripción, periódicas o extraordinarias, podrán ser deducidas de la cuota íntegra autonómica del impuesto con el límite de 100 euros anuales.

En el supuesto de tributación conjunta, la cuantía de 100 euros de deducción podrá aplicarse por cada uno de los contribuyentes que cumplan los requisitos establecidos en este artículo para su disfrute.

Esta deducción quedará condicionada a su justificación documental mediante certificación, emitida por la organización profesional agraria, de las cuotas satisfechas anualmente.

El primer párrafo fija la magnitud —el 100 % de las cuotas, con un tope de 100 euros anuales— y el
segundo convierte ese tope en un importe por contribuyente con derecho, que es lo que el `scope`
modela como límite. El tercer párrafo es una exigencia de justificación documental: la certificación la
aporta el llamador y el módulo no la revisa.

## Artículo 32.20. Deducción por enfermedad celiaca diagnosticada.

20\. Deducción por enfermedad celiaca diagnosticada.

a) Los contribuyentes podrán aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 250 euros por cada persona integrante de su unidad familiar que tenga enfermedad celiaca diagnosticada.

b) A los exclusivos efectos de esta deducción, se consideran personas integrantes de la unidad familiar del contribuyente al propio contribuyente, su cónyuge y aquellas personas que le den derecho a la aplicación del mínimo por ascendientes o descendientes regulado en la normativa estatal del impuesto sobre la renta de las personas físicas.

c) Cuando dos o más contribuyentes tengan derecho a la aplicación de la deducción por razón de una misma persona, su importe se distribuirá por partes iguales.

d) La condición de enfermedad celiaca deberá acreditarse mediante certificado médico que recoja el diagnóstico definitivo conforme a los criterios reconocidos por la comunidad científica. Dicho certificado deberá ser emitido por médico en activo en el que conste su identificación completa, incluido número de colegiado y especialidad, la fecha de emisión y de diagnóstico.

    <small>Se declara la inconstitucionalidad y nulidad del apartado 8, con el alcance previsto en el fundamento jurídico 4, en la redacción dada por el apartado 1 del artículo único de la Ley 5/2025, de 21 de julio, por Sentencia del TC 63/2026, de 22 de septiembre. [Ref. BOE-A-2026-22714](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-22714)</small>

    <small>Se modifican los apartados 7, 14 y se añade el 20 por el art. 1.2, 3 y 4 de la Ley 9/2025, de 29 de diciembre. [Ref. BOE-A-2026-991](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-991)</small>

Las dos notas `<small>` que el BOE intercala al final del apartado se transcriben sangradas, sin la cita
`>`, porque no son texto articulado sino historial de consolidación: la primera declara la
inconstitucionalidad del apartado 8, que no es de este ticket, y la segunda deja constancia de que el
apartado 20 entró con la Ley 9/2025, de 29 de diciembre. La letra a) fija la cuantía por persona; la
letra b) resuelve quién integra la unidad familiar a estos exclusivos efectos; la letra c) reparte el
importe por partes iguales cuando varios contribuyentes tienen derecho por razón de una misma persona;
y la letra d) exige certificado médico para acreditar el diagnóstico, requisito que aporta el llamador.

```catala
scope LaRiojaAgrarianFeesDeduction:
  # Art. 32.19, párrafo segundo: «la cuantía de 100 euros de deducción podrá aplicarse por cada uno
  # de los contribuyentes que cumplan los requisitos establecidos en este artículo para su
  # disfrute», de modo que el tope del `scope` es de 100 euros por contribuyente y no un tope único
  # por declaración; el Manual de Renta 2025 lo confirma: «un límite máximo de 100 euros anuales
  # por cada contribuyente que cumpla los requisitos». El contador es una precondición (entero
  # >= 1) y el `scope` no la corrige (ADR 003 §4.4): el tope es un producto y no un divisor, así
  # que multiplicar por cero no divide y no hay divisor que blindar. Con cero contribuyentes no
  # hay «contribuyentes que cumplan los requisitos» por los que aplicar la cuantía, el tope es
  # 0,00 y el suelo de ADR 003 §4.1 deja la deducción en 0,00, también con un contador negativo.
  definition deduction_limit equals
    $100.00 * (decimal of contributors_meeting_requirements)

  # Art. 32.19, párrafo primero: «las cantidades abonadas [...] podrán ser deducidas de la cuota
  # íntegra autonómica del impuesto con el límite de 100 euros anuales», es decir, el 100 % de las
  # cuotas acotado por el tope. Las dos magnitudes son importes legales en `money` y se comparan
  # directamente, sin conversión ni redondeo intermedio (ADR 003 §3.b y §3.c.2). El suelo en cero
  # cubre un importe fuera de dominio negativo, porque una deducción en cuota nunca es negativa
  # (ADR 003 §4.1).
  definition agrarian_fees_deduction equals
    Money.max of $0, (Money.min of fees_paid, deduction_limit)
```

```catala
scope LaRiojaCeliacDeduction:
  # Art. 32.20.a) y c): 250 euros por cada persona integrante de la unidad familiar que tenga
  # enfermedad celiaca diagnosticada, repartidos «por partes iguales» entre los contribuyentes con
  # derecho por razón de esa misma persona. El reparto se arrastra en `decimal` y no se redondea
  # hasta la suma final (ADR 003 §3.c.1 y §3.d.1), y el divisor se acota a 1 porque es una
  # precondición (entero >= 1) y un cero fuera de contrato no puede dividir (ADR 003 §4.4 y clase
  # `zero_divisor` del ticket). Cada sumando lleva su suelo en cero por separado (ADR 003 §4.1):
  # una persona sin el certificado de la letra d) aporta 0 y no resta del resto de la lista.
  definition member_amounts equals
    map each family_member among family_members to
      (if family_member.celiac_condition_certified then
         Decimal.max of 0.0,
           (250.00
              / (decimal of
                   (Integer.max of (family_member.taxpayers_sharing_deduction, 1))))
       else 0.0)

  # Art. 32.20.a): la suma de las cantidades de cada persona con derecho, convertida a `money` una
  # sola vez (ADR 003 §3.d.1), con el suelo en cero de la deducción (ADR 003 §4.1). Sin personas con
  # derecho la lista está vacía y la suma es 0,00, que es la regla base del `scope`.
  definition celiac_deduction equals
    $1.00 * (Decimal.max of 0.0, (Decimal.sum of member_amounts))
```
