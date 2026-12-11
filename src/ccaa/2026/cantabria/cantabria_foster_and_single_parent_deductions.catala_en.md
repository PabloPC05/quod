> Module Cantabria_foster_and_single_parent_deductions
> Using Fiscal_types

# Decreto Legislativo 62/2008, de 19 de junio (Cantabria) — Artículos 2.5 y 2.9: deducción por acogimiento familiar de menores y deducción para familias monoparentales

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md`
(`BOCT-c-2008-90028`, commit `b0a707d5bcda0b0fbd8c44276ecee5cce047b603`, SHA-256
`bc3ead9ddbddba3de0dd7755da6a441487168d07151cd5c370ffd9ceb02d3a1a`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 62/2008, de 19 de junio, por el que se aprueba el
texto refundido de la Ley de Medidas Fiscales en materia de Tributos cedidos por el Estado. Se
copian el apartado 5 del art. 2 (líneas 174-175) y el apartado 9 del art. 2 (líneas 240-249). El
fichero está consolidado con fecha de efectos 2026-05-01 y `sources/README.md` no registra para
esta norma redacción con efectos 1 de enero de 2027, así que lo transcrito es lo vigente en el
período impositivo de 2026.

## Artículo 2.5 — por acogimiento familiar de menores

###### Artículo 2.5, apartado 5. Por acogimiento familiar de menores.

5\. Por acogimiento familiar de menores. Los contribuyentes que reciban a menores en régimen de acogimiento familiar, siempre que hayan sido previamente seleccionados al efecto por una entidad pública de protección de menores y que no tengan relación de parentesco alguna, ni adopten durante el periodo impositivo al menor acogido, podrán deducir: a) 240 euros con carácter general, o b) el resultado de multiplicar 240 euros por el número máximo de menores que haya acogido de forma simultánea en el periodo impositivo. En todo caso, la cuantía de la deducción no podrá superar 1.200 euros. En el supuesto de acogimiento de menores por matrimonios, parejas de hecho o parejas que convivan de forma permanente en análoga relación de afectividad a las anteriores sin haber registrado su unión, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos si optaran por tributación individual. Esta deducción será igualmente aplicable a las personas exacogedoras con las que conviva una persona mayor de edad que se hubiera tenido acogida hasta la mayoría de edad, siempre que la convivencia no se haya interrumpido y que la convivencia se dé bajo la aprobación y la supervisión de la entidad pública de protección de menores. En este último caso, la deducción está sujeta a los mismos requisitos que permiten la aplicación del mínimo por descendientes por los/las hijos/as mayores de edad que conviven en el domicilio familiar.

Del apartado se usan la letra a) y la letra b) con su tope y el párrafo del prorrateo. Los
requisitos del supuesto —selección previa por una entidad pública de protección de menores,
ausencia de parentesco con el menor acogido y no adopción del menor durante el período— y el
régimen de las personas exacogedoras son hechos que el llamador acredita: la `catala-metadata`
congelada por el Planner no les da entrada y el módulo, por tanto, no los reexamina.

## Artículo 2.9 — familias monoparentales

###### Artículo 2.9, apartado 9. Deducción para familias monoparentales.

9\. Deducción para familias monoparentales.

El titular de familia monoparental podrá deducirse 200 euros anuales en su declaración del IRPF, siempre que la base liquidable del periodo impositivo después de las reducciones por mínimo personal y familiar sea inferior a 31.485 euros.

A los efectos de esta Ley, en los casos de separación legal o cuando no existiera vínculo matrimonial, tendrá la consideración de familia monoparental la formada por la madre o el padre y los hijos que convivan con una u otro y que reúnan alguno de los siguientes requisitos:

a) Hijos menores de edad, con excepción de los que, con el consentimiento de los padres, vivan independientes de estos.

b) Hijos mayores de edad incapacitados judicialmente sujetos a patria potestad prorrogada o rehabilitada.

Se usa el párrafo que fija la cuantía y el requisito de renta. Los dos párrafos sobre la
consideración de familia monoparental describen quién es el titular y entran resueltos en el
booleano del llamador.

## Decisiones de modelado

1. **Las letras a) y b) del art. 2.5 son una sola cuantía.** Con un solo menor acogido, «240 euros
   con carácter general» (letra a) y «el resultado de multiplicar 240 euros por el número máximo de
   menores que haya acogido de forma simultánea» (letra b) dan la misma cifra, de modo que el
   módulo aplica 240,00 euros por menor simultáneo y el tope del párrafo siguiente. Modelar las dos
   letras como reglas alternativas habría necesitado una prelación que el texto no establece.
2. **El tope de 1.200 euros es una cuantía legal y se aplica antes del prorrateo.** El precepto
   fija el límite sobre «la cuantía de la deducción» y solo después ordena prorratear «el importe de
   la deducción», de modo que el `Decimal.min` con 1.200,00 actúa sobre el producto de 240,00 por
   los menores y la fracción de reparto se aplica al resultado ya acotado. El tope se alcanza con
   cinco menores simultáneos (240,00 × 5 = 1.200,00) y un sexto no lo supera.
3. **La fracción de reparto se acota en `[0, 1]`.** `prorated_share` llega del llamador —«se
   prorrateará por partes iguales», es decir 0,5 en tributación individual de una pareja— y se
   acota con `Decimal.max` y `Decimal.min` antes de multiplicar, como exige el ADR 003 §3.e.2 para
   toda fracción que prorratea.
4. **Un solo redondeo (ADR 003 §3.d.1).** El producto de 240,00 por los menores, el tope y la
   multiplicación por la fracción de reparto se arrastran en `decimal` —`deduction_amount` es
   `decimal`, no `money`— y la conversión a `money` es única, al final del `scope`. Es la regla que
   fija `rounding_notes` del ticket.
5. **Suelo en `$0` (ADR 003 §4.1).** La deducción es una minoración de la cuota y su importe nunca
   es negativo: una fracción negativa fuera de dominio —que la acotación deja en 0,0— y un número
   negativo de menores —que `Integer.max` deja en 0— dan `$0.00` en lugar de un importe negativo.
   El suelo se aplica sobre el único sumando del cálculo.
6. **«Sea inferior a 31.485 euros» es `<`, no `<=` (ADR 003 §1.1).** Una renta de exactamente
   31.485,00 euros tras el mínimo personal y familiar no da derecho a los 200 euros del art. 2.9, y
   el céntimo anterior sí. La frontera se prueba en 31.484,99, 31.485,00 y 31.485,01.
7. **El límite del art. 2.9 es único y no se dobla en tributación conjunta.** La
   `catala-metadata` congelada da una sola entrada de renta y una sola salida, sin modalidad de
   declaración, que es la lectura del Manual 2025 recogida en las notas del ticket. El módulo no
   recalcula la base liquidable ni el mínimo: `taxpayer_income_minus_allowance` entra ya resuelta
   desde el cierre de la Oleada 1 (ADR 003 §4.2 y §4.4) y su contrato está documentado junto al
   `scope`.
8. **La regla general de cada `scope` es el caso sin derecho y el derecho es su `exception`, con
   condición positiva** (AGENTS.md §1.2). En el art. 2.5 no hay regla que niegue a otra y el
   producto acotado es la única definición de la salida; en el art. 2.9 el `$0` es la regla base y
   los 200 euros la excepción bajo `single_parent_family_holder and income_limit_met`, sin ninguna
   condición negativa que silencie un `Conflict`.
9. **Clase de entrada `negative_money` del ticket.** Se cubre por los dos lados: una renta negativa
   tras el mínimo cumple el límite del art. 2.9 —no se recorta para comparar (ADR 003 §4.1)— y una
   fracción de reparto negativa se acota en 0, de modo que la deducción no crece ni se vuelve
   negativa.

## La `catala-metadata` congelada

Es la del Planner (`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-05`, artículos Cantabria 2.5
y Cantabria 2.9; huella
`87b4e79671b41897d4eb898ce311fd2edac98f3e003a58760dd571eded56daa0`) y se reproduce sin cambios:

```catala-metadata
declaration scope CantabriaFosterCareDeduction:
  # Art. 2.5: «podrán deducir: a) 240 euros con carácter general, o b) el resultado de multiplicar
  # 240 euros por el número máximo de menores que haya acogido de forma simultánea en el periodo
  # impositivo. En todo caso, la cuantía de la deducción no podrá superar 1.200 euros». La letra
  # b) con un solo menor coincide con la letra a), así que la cuantía es 240 euros por menor
  # simultáneo con el tope de 1.200.
  input maximum_simultaneous_fostered_minors content integer
  # Art. 2.5: «el importe de la deducción se prorrateará por partes iguales en la declaración de
  # cada uno de ellos si optaran por tributación individual». Fracción acotada en [0, 1].
  input prorated_share content decimal
  internal deduction_amount content decimal
  output foster_care_deduction content money

declaration scope CantabriaSingleParentFamilyDeduction:
  # Art. 2.9: «El titular de familia monoparental podrá deducirse 200 euros anuales en su
  # declaración del IRPF, siempre que la base liquidable del periodo impositivo después de las
  # reducciones por mínimo personal y familiar sea inferior a 31.485 euros».
  input single_parent_family_holder content boolean
  # Art. 2.9 y Manual 2025: base liquidable general más base liquidable del ahorro menos el mínimo
  # personal y familiar. El límite es único: no se dobla en tributación conjunta.
  input taxpayer_income_minus_allowance content money
  internal income_limit_met content boolean
  output single_parent_family_deduction content money
```

## Reglas de los `scope`

Las dos salidas son cuantías de la cuota íntegra autonómica y ninguna es negativa. Los dos `scope`
tienen la misma forma: una cadena en `decimal` y una sola conversión a `money`.

```catala
scope CantabriaFosterCareDeduction:
  # Art. 2.5, letras a) y b): «podrán deducir: a) 240 euros con carácter general, o b) el
  # resultado de multiplicar 240 euros por el número máximo de menores que haya acogido de forma
  # simultánea en el periodo impositivo». Con un solo menor las dos letras coinciden, así que una
  # sola regla sirve para las dos: 240,00 euros por menor simultáneo. El párrafo siguiente añade el
  # tope —«En todo caso, la cuantía de la deducción no podrá superar 1.200 euros»— y ese tope se
  # aplica aquí, sobre el producto, porque el precepto acota «la cuantía de la deducción» antes de
  # ordenar el prorrateo. El número de menores es una precondición del llamador (entero >= 0) y se
  # acota con `Integer.max` para que un valor negativo fuera de contrato no reste: cero menores
  # simultáneos no devenga nada (240,00 × 0 = 0,00). La cadena va en `decimal`, sin redondear, para
  # que la conversión a `money` sea única al final (ADR 003 §3.d.1); el tope de 1.200,00 es él
  # mismo una cuantía legal y por eso se compara con `Decimal.min` y no con un `if`.
  definition deduction_amount equals
    Decimal.min of
      (240.00
       * (decimal of (Integer.max of (maximum_simultaneous_fostered_minors, 0)))),
      (1200.00)

  # Art. 2.5, párrafo sobre el prorrateo: «el importe de la deducción se prorrateará por partes
  # iguales en la declaración de cada uno de ellos si optaran por tributación individual». La
  # fracción llega del llamador y se acota en [0, 1] (ADR 003 §3.e.2), de modo que un 0,5 de una
  # pareja da 120,00 euros por un menor y una fracción negativa fuera de dominio no suma. El
  # producto y el suelo se hacen en `decimal` y la deducción se convierte a `money` una sola vez
  # (ADR 003 §3.d.1); el suelo en `$0` es obligatorio en toda deducción en cuota (ADR 003 §4.1).
  definition foster_care_deduction equals
    $1.00 *
      (Decimal.max of 0.0,
       (deduction_amount
        * (Decimal.max of 0.0, (Decimal.min of 1.0, prorated_share))))
```

```catala
scope CantabriaSingleParentFamilyDeduction:
  # Art. 2.9: «siempre que la base liquidable del periodo impositivo después de las reducciones
  # por mínimo personal y familiar sea inferior a 31.485 euros». «Inferior a» es `<` (ADR 003
  # §1.1): 31.485,00 euros exactos quedan fuera y dan cero. La renta entra ya resuelta desde el
  # cierre de la Oleada 1 y el módulo no la recalcula (ADR 003 §4.2); una renta negativa después
  # del mínimo cumple el límite sin recortarse (ADR 003 §4.1) y es la clase `negative_money` del
  # ticket. El umbral es único: la `catala-metadata` congelada no recibe modalidad de declaración y
  # el límite no se dobla en tributación conjunta (notas del ticket, Manual 2025).
  definition income_limit_met equals
    taxpayer_income_minus_allowance < $31,485.00

  # Art. 2.9: sin titular de familia monoparental, o con una renta que alcanza el umbral, no hay
  # deducción. Es la regla general del `scope` y el derecho es su única `exception`, con condición
  # positiva (AGENTS.md §1.2): no se niega aquí ninguna otra regla ni se silencia un `Conflict`.
  label no_right_to_single_parent_family_deduction_art_2_9
  definition single_parent_family_deduction equals $0

  # Art. 2.9: «El titular de familia monoparental podrá deducirse 200 euros anuales en su
  # declaración del IRPF». Es una cuantía fija del texto, en `money` y sin cadena que redondear.
  # El titular es el que la ley describe en los dos párrafos siguientes del apartado y el
  # llamador lo acredita.
  label single_parent_family_deduction_art_2_9
  exception no_right_to_single_parent_family_deduction_art_2_9
  definition single_parent_family_deduction
  under condition single_parent_family_holder and income_limit_met
  consequence equals $200.00
```
