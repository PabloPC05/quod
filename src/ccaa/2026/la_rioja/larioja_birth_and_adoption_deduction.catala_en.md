> Module LaRioja_birth_and_adoption_deduction
> Using Fiscal_types

# Ley 10/2017, de 27 de octubre (La Rioja) — Artículo 32.1: deducción por nacimiento y adopción de hijos

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md`
(`BOE-A-2017-13750`, commit `6342b51e829deabc0e0147bf848b84ec08e7c152`, fijado en
`sources/MANIFEST.json`): Ley 10/2017, de 27 de octubre, por la que se consolidan las disposiciones
legales de la Comunidad Autónoma de La Rioja en materia de impuestos propios y tributos cedidos. Se
copia el art. 32.1 (líneas 449-462), párrafos primero a cuarto, sin las notas `<small>` de
consolidación que acompañan al precepto en la fuente: son comentarios del editor y no texto
articulado.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-04`, huella
`41371515364c97a0dd360ca5baadf165a1d0c7a1516a23135fbcd2630ae1bdb7`) y se reproduce aquí sin
cambios:

```catala-metadata
declaration structure LaRiojaBornOrAdoptedChild:
  # Art. 32.1: «Por cada hijo nacido o adoptado en el periodo impositivo, que conviva con el
  # contribuyente en la fecha de devengo del impuesto». El número de orden se cuenta como precisa el
  # Manual de Renta 2025: «para determinar número de orden de los hijos nacidos o adoptados en el año,
  # deben computarse todos los hijos del contribuyente, convivan o no con él, independientemente
  # de su edad, estado civil, lugar de residencia o cualquier otra circunstancia». Precondición:
  # >= 1.
  data child_order content integer
  # Art. 32.1, párrafo cuarto: «En caso de nacimientos o adopciones múltiples, la deducción que
  # corresponde a cada hijo se incrementará en 60 euros».
  data multiple_birth content boolean
  # Art. 32.1, párrafo tercero: «En el caso de que el número de hijos de cada progenitor dé
  # lugar a la aplicación de un importe diferente, ambos se aplicarán la deducción que
  # corresponda en función del número de hijos preexistente»: número de orden del mismo hijo
  # para el otro progenitor o adoptante. `Absent` cuando no convive con un segundo progenitor.
  data other_parent_child_order content optional of integer

declaration scope LaRiojaBirthOrAdoptionDeduction:
  # Art. 32.1.a), b) y c): 600 euros el primero, 750 el segundo y 900 el tercero y sucesivos.
  input born_or_adopted_children content list of LaRiojaBornOrAdoptedChild
  # Art. 32.1, párrafo segundo: «el importe de la deducción se practicará por mitad en la
  # declaración de cada uno de los progenitores o adoptantes, salvo que estos tributen
  # presentando una única declaración conjunta, en cuyo caso se aplicará en la misma la
  # totalidad del importe que corresponda por esta deducción».
  input filing_mode content Fiscal_types.FilingMode
  # Contribuyentes con derecho a la deducción que comparten al hijo: 2 en las declaraciones
  # individuales de los dos progenitores y 1 en la conjunta. Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  # Importe por hijo en `decimal`: la mitad corresponde a cada progenitor en la declaración
  # individual y, en la conjunta, se suman «lo que a cada uno correspondería si la declaración
  # fuera individual». Un único redondeo al convertir la lista a `money`.
  internal child_deduction_amounts content list of decimal
  output birth_or_adoption_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Las cuantías son las de las letras a), b) y c) y no se prorratean entre hijos.** El importe se
   decide por el número de orden de cada hijo —600,00 euros el primero, 750,00 el segundo y 900,00
   el tercero y sucesivos— y por cada hijo de la lista se aporta su cuantía. El orden es el número de
   orden entre los hijos del contribuyente, con la precisión del Manual de Renta 2025 que cita la
   spec congelada, y llega resuelto por el llamador: el *scope* no lo deduce de `Descendant`.

2. **El incremento por nacimientos o adopciones múltiples es de 60,00 euros por hijo y se suma antes
   del reparto.** El párrafo cuarto dice que «la deducción que corresponde a cada hijo se
   incrementará en 60 euros», así que el hijo múltiple aporta su cuantía de la escala más 60,00
   euros, y ese importe es el que se divide por mitad cuando procede. El incremento entra en las dos
   mitades del hijo, porque las dos describen la deducción del mismo hijo.

3. **El párrafo segundo separa dos regímenes de reparto y el párrafo tercero añade una precisión a la
   conjunta.** En las declaraciones individuales de los dos progenitores, cada uno aplica la mitad
   del importe del hijo (`taxpayers_sharing_deduction` = 2). En la conjunta, el párrafo segundo
   aplica «la totalidad del importe que corresponda por esta deducción»
   (`taxpayers_sharing_deduction` = 1); pero cuando el número de orden difiere entre los dos
   progenitores, el párrafo tercero sustituye esa totalidad por «la suma de lo que a cada uno
   correspondería si la declaración fuera individual», es decir, mitad del importe de este
   contribuyente más mitad del importe del otro. Con el ejemplo publicado del Manual de Renta 2025
   —un hijo previo de él y un nacimiento común— la declaración individual de ella deduce
   600 / 2 = 300,00 euros, la de él 750 / 2 = 375,00 y la conjunta 300,00 + 375,00 = 675,00 euros.
   Si los dos órdenes coinciden, la suma de las dos mitades devuelve la totalidad del párrafo
   segundo y el resultado es el mismo.

4. **En la declaración individual el número de orden del otro progenitor no cambia nada.** El párrafo
   tercero dice que «ambos se aplicarán la deducción que corresponda en función del número de hijos
   preexistente», esto es, cada contribuyente aplica la cuantía de su propio orden y la mitad. Por
   eso `other_parent_child_order` solo entra en la rama de la declaración conjunta.

5. **Redondeo único al final, con la cadena entera en `decimal`** (ADR 003 §3.d y `rounding_notes`
   del ticket). El importe de cada hijo, su mitad, la mitad del otro progenitor y la suma de la lista
   se arrastran en `decimal`, y la deducción total se convierte a `money` una sola vez, en el último
   paso: dos hijos de 600,00 y 750,00 euros compartidos por siete contribuyentes dan 192,86 euros
   (600 / 7 + 750 / 7 = 192,857…) y no los 192,85 de redondear cada mitad por separado, que es la
   misma regla que `Minimo_personal` aplica a los prorrateos del art. 61.1.ª

6. **Suelo en `$0` del total y de cada sumando** (ADR 003 §4.1): un dato fuera de dominio no puede
   producir una deducción negativa ni compensar el importe de otro hijo.

7. **El divisor se blinda con `Integer.max of (…, 1)`** (ADR 003 §3.e.2). `taxpayers_sharing_deduction`
   es una precondición de la spec (entero >= 1) y la clase `zero_divisor` del ticket exige que un
   valor fuera de contrato no divida por cero: el módulo no inventa un reparto para el cero, lo trata
   como un único contribuyente con derecho. El mismo blindaje protege las mitades de la conjunta, que
   se dividen por el 2 del párrafo segundo y nunca por un dato del llamador.

8. **Un orden fuera de contrato no aporta cuantía.** La spec fija `child_order >= 1` como
   precondición; un elemento con orden menor que 1 no es ninguno de los supuestos de las letras a),
   b) y c) y aporta 0,00 euros en lugar de una cuantía inventada.

9. **La convivencia a la fecha de devengo y el nacimiento o la adopción en el período son hechos del
   llamador.** El art. 32.1 exige que el hijo haya nacido o se haya adoptado «en el periodo
   impositivo» y que «conviva con el contribuyente en la fecha de devengo del impuesto» (31 de
   diciembre, `|2026-12-31|` para el ejercicio 2026, art. 61.3.ª LIRPF); la lista
   `born_or_adopted_children` llega ya filtrada con esos dos hechos acreditados.

10. **El art. 32.1 no declara ninguna incompatibilidad.** La deducción es compatible con las demás
    deducciones autonómicas que el llamador aplique sobre la misma cuota (ADR 004 §2): este *scope*
    calcula su importe y el llamador lo suma.

## Artículo 32. Deducciones autonómicas a aplicar sobre la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas.

###### Artículo 32. Deducciones autonómicas a aplicar sobre la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas.

1\. Deducción por nacimiento y adopción de hijos. Por cada hijo nacido o adoptado en el periodo impositivo, que conviva con el contribuyente en la fecha de devengo del impuesto:

a) 600 euros, cuando se trate del primero.

b) 750 euros, cuando se trate del segundo.

c) 900 euros, cuando se trate del tercero y sucesivos.

Cuando los hijos nacidos o adoptados en el periodo impositivo convivan con ambos progenitores o adoptantes, el importe de la deducción se practicará por mitad en la declaración de cada uno de los progenitores o adoptantes, salvo que estos tributen presentando una única declaración conjunta, en cuyo caso se aplicará en la misma la totalidad del importe que corresponda por esta deducción.

En el caso de que el número de hijos de cada progenitor dé lugar a la aplicación de un importe diferente, ambos se aplicarán la deducción que corresponda en función del número de hijos preexistente. Si dándose esta circunstancia la declaración fuere conjunta, la deducción será la suma de lo que a cada uno correspondería si la declaración fuera individual, según lo dispuesto en el párrafo anterior.

En caso de nacimientos o adopciones múltiples, la deducción que corresponde a cada hijo se incrementará en 60 euros.

```catala
scope LaRiojaBirthOrAdoptionDeduction:
  # Art. 32.1, párrafos primero a cuarto: importe de cada hijo en `decimal`. La cuantía de las letras
  # a), b) y c) —600,00, 750,00 y 900,00 euros— se decide por el número de orden y el párrafo cuarto
  # la incrementa en 60,00 euros cuando el nacimiento o la adopción es múltiple; el incremento entra
  # antes del reparto porque se predica del hijo, no de la declaración. El reparto sigue el párrafo
  # segundo —la mitad en la declaración individual de cada progenitor— y, cuando el hijo convive con
  # un segundo progenitor y la declaración es conjunta, el párrafo tercero: la mitad de este
  # contribuyente más la mitad del otro, que es «la suma de lo que a cada uno correspondería si la
  # declaración fuera individual» (Manual de Renta 2025: 300,00 de ella + 375,00 de él = 675,00 en la
  # conjunta). El divisor del párrafo segundo es el número de contribuyentes con derecho que comparten
  # al hijo —2 en las declaraciones individuales de los dos progenitores y 1 en la conjunta—, acotado
  # a 1 con `Integer.max` para que un valor fuera de la precondición no llegue al denominador
  # (ADR 003 §3.e.2 y §4.4; clase `zero_divisor` del ticket). Un orden fuera de contrato
  # (precondición >= 1) no aporta cuantía, y el suelo en cero se aplica a cada sumando por separado
  # (ADR 003 §4.1) para que un dato fuera de dominio no compense el importe de otro hijo.
  definition child_deduction_amounts equals
    map each child among born_or_adopted_children to
      (Decimal.max of 0.0,
       (match child.other_parent_child_order with pattern
        # Hijo que no convive con un segundo progenitor: el importe íntegro del hijo entre los
        # contribuyentes con derecho del contrato, que es 1 cuando no se comparte.
        -- Absent:
             ((if child.child_order = 1 then 600.00
               else if child.child_order = 2 then 750.00
               else if child.child_order >= 3 then 900.00
               else 0.00)
              + (if child.multiple_birth then 60.00 else 0.00))
             / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))
        # Hijo que convive con un segundo progenitor. En la declaración individual, la mitad del
        # importe de este contribuyente (divisor 2 del párrafo segundo). En la conjunta, la suma de
        # las dos mitades individuales del párrafo tercero; si los dos órdenes coinciden, esa suma
        # devuelve la totalidad del párrafo segundo.
        -- Present content other_parent_order:
             (if filing_mode = Joint
              then (((if child.child_order = 1 then 600.00
                      else if child.child_order = 2 then 750.00
                      else if child.child_order >= 3 then 900.00
                      else 0.00)
                     + (if child.multiple_birth then 60.00 else 0.00))
                    + ((if other_parent_order = 1 then 600.00
                        else if other_parent_order = 2 then 750.00
                        else if other_parent_order >= 3 then 900.00
                        else 0.00)
                       + (if child.multiple_birth then 60.00 else 0.00)))
                   / 2.0
              else ((if child.child_order = 1 then 600.00
                     else if child.child_order = 2 then 750.00
                     else if child.child_order >= 3 then 900.00
                     else 0.00)
                    + (if child.multiple_birth then 60.00 else 0.00))
                   / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1))))))

  # Art. 32.1: la deducción es la suma de los importes de los hijos, que se arrastran en `decimal` y
  # se convierten a `money` una sola vez (ADR 003 §3.d y `rounding_notes` del ticket), con el suelo en
  # `$0` del total (ADR 003 §4.1). Una lista vacía de hijos da `$0.00`.
  definition birth_or_adoption_deduction equals
    $1.00 * (Decimal.max of 0.0, (Decimal.sum of child_deduction_amounts))
```
